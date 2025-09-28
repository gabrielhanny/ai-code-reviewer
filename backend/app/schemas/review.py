from pydantic import BaseModel, Field
from enum import Enum

class InputType(str, Enum):
    code = "code"
    diff = "diff"

class Tone(str, Enum):
    eli5 = "eli5"
    senior = "senior"

class Lang(str, Enum):
    en = "en"
    id = "id"

class ReviewRequest(BaseModel):
    input_type: InputType = Field(..., description="code | diff")
    language: str | None = None
    content: str
    tone: Tone = Tone.senior

class Finding(BaseModel):
    file_path: str | None = None
    line_start: int | None = None
    line_end: int | None = None
    severity: str = "Medium"
    why: str
    suggestion: str | None = None

class ReviewResponse(BaseModel):
    summary: list[str]
    findings: list[Finding]
    patch_unified: str | None = None

    #KONTRAK DATA
