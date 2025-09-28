# 🤖 KajiKode — AI-powered Code Review Assistant

KajiKode is a lightweight **AI-powered code review assistant** built with:
- **Frontend**: Next.js + TailwindCSS
- **Backend**: FastAPI (Python)
- **Communication**: REST API

---

## 🚀 Features
- Paste code (JavaScript, TypeScript, Python, etc.) to get an instant AI-powered review.
- Supports 2 input modes: **Code** and **Diff (PR Review)**.
- Select review **Tone** (Eli5 or Senior Developer).
- Select **Language** (English / Indonesian).
- Displays:
  - **Summary** of issues
  - **Findings** (per line, with severity level)
  - **Patch suggestion** (unified diff)

---

## 🗂️ Project Structure
ai-code-reviewer/
├── backend/ # FastAPI app (Python)
├── frontend/ # Next.js app (TypeScript + TailwindCSS)
├── .gitignore
└── README.md


---

## ⚙️ Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/USERNAME/ai-code-reviewer.git
cd ai-code-reviewer


cd backend
python -m venv .venv
source .venv/bin/activate   # Linux / Mac
.venv\Scripts\activate      # Windows

pip install -r requirements.txt
uvicorn main:app --reload --port 8011


Backend runs at:
👉 http://localhost:8011

cd frontend
npm install
npm run dev

Frontend runs at:
👉 http://localhost:3000

🔑 Environment Variables
Frontend (.env.local)
NEXT_PUBLIC_API_BASE=http://localhost:8011


Backend (.env)
APP_NAME=KajiKode


🛠️ Roadmap
Add authentication
Save review history to database
Deploy frontend on Vercel and backend on Render/Fly.io
Support more programming languages

👨‍💻 Author
Gabriel Hanny
AI & Automation Enthusiast | Developer