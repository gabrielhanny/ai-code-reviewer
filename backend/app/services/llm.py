import os, json
from dotenv import load_dotenv
from openai import OpenAI
from ..schemas.review import ReviewRequest, ReviewResponse, Finding

# --- load env & init client (once) ---
load_dotenv()
_OPENAI_KEY = os.getenv("OPENAI_API_KEY")
_client = OpenAI(api_key=_OPENAI_KEY) if _OPENAI_KEY else None
_MODEL = "gpt-4o-mini"  # bisa diganti nanti

# Patch contoh fallback jika LLM tidak mengembalikan patch
DUMMY_PATCH = """--- a/snippet.ts
+++ b/snippet.ts
@@ -1,3 +1,6 @@
-export function greet(name) {
-  return "Hello " + name
+export function greet(name: string) {
+  if (!name) {
+    return "Hello"
+  }
+  return `Hello ${name}`
 }
"""

def mock_review(request: ReviewRequest) -> ReviewResponse:
    """Fallback dummy review (tetap disimpan untuk testing)."""
    summary = [
        "[High] Missing type annotation & null-check",
        "[Med] Prefer template literals over concatenation",
    ]
    findings = [
        Finding(
            file_path="snippet.ts",
            line_start=1, line_end=3,
            severity="High",
            why="Parameter 'name' implicit any dan tidak dicek kosong.",
            suggestion="Tambahkan tipe eksplisit dan guard clause."
        ),
        Finding(
            file_path="snippet.ts",
            line_start=2, line_end=2,
            severity="Medium",
            why="Gunakan template literals dibanding concatenation.",
            suggestion="Ubah ke `Hello ${name}`."
        ),
    ]
    return ReviewResponse(summary=summary, findings=findings, patch_unified=DUMMY_PATCH)

def openai_review(request: ReviewRequest) -> ReviewResponse:
    """
    Panggil OpenAI untuk melakukan review.
    Mengembalikan ReviewResponse sesuai schema kita.
    """
    if _client is None:
        # Jika key belum ada, fallback ke dummy agar tidak error.
        return mock_review(request)

    # Prompt: minta output JSON agar mudah diparse
    system_msg = (
        "You are a strict, helpful code reviewer. Be diff-aware if input is a unified diff. "
        "Return JSON ONLY with keys: summary (array of strings), findings (array of objects "
        "with file_path, line_start, line_end, severity, why, suggestion), "
        "patch_unified (string or null). Keep patches minimal and valid unified diff."
    )

    user_context = f"""
Input type: {request.input_type}
Language hint: {request.language or "unknown"}
Tone: {"ELI5" if request.tone.value == "eli5" else "Senior"}

Content:
{request.content}

Return STRICT JSON with this shape:
{{
  "summary": ["..."],
  "findings": [
    {{
      "file_path": "string|null",
      "line_start": 1,
      "line_end": 1,
      "severity": "High|Medium|Low",
      "why": "string",
      "suggestion": "string|null"
    }}
  ],
  "patch_unified": "string|null"
}}
"""

    # panggil model
    resp = _client.chat.completions.create(
        model=_MODEL,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_context},
        ],
        temperature=0.2,
    )

    raw = resp.choices[0].message.content or "{}"

    # parse JSON & map ke Pydantic schemas
    try:
        data = json.loads(raw)
        summary = data.get("summary") or []
        findings_in = data.get("findings") or []
        patch = data.get("patch_unified") or None

        findings = []
        for f in findings_in:
            findings.append(
                Finding(
                    file_path=f.get("file_path"),
                    line_start=f.get("line_start"),
                    line_end=f.get("line_end"),
                    severity=f.get("severity") or "Medium",
                    why=f.get("why") or "",
                    suggestion=f.get("suggestion"),
                )
            )

        return ReviewResponse(summary=summary, findings=findings, patch_unified=patch)
    except Exception as e:
        # Jika parsing gagal, beri ringkasan error minimal + fallback patch
        return ReviewResponse(
            summary=[f"LLM response parse error: {e}", "Returned fallback suggestion."],
            findings=[
                Finding(
                    file_path=None,
                    line_start=None,
                    line_end=None,
                    severity="Low",
                    why="Could not parse strict JSON from the model.",
                    suggestion="Try a smaller snippet or check diff format."
                )
            ],
            patch_unified=DUMMY_PATCH
        )
