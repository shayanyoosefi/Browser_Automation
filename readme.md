# 🧠 Prompt-Driven Browser Automation Agent

Control a real web browser using **natural-language prompts**.
This project turns user instructions into **safe, structured browser actions** and executes them using **Playwright**, with a **FastAPI backend** and a **simple Web UI**.

---

## ✨ Features

* 🧠 **Natural language → browser actions**
* 🌐 **Real browser automation** (Playwright)
* 🔒 **Safe action schema** (no arbitrary code execution)
* ⚡ **FastAPI backend**
* 🖥️ **Simple Web UI** (no frontend build tools)
* 🧩 Easy to extend (UI, memory, approvals, vision, etc.)

---

## 🏗️ Architecture Overview

```
User Prompt (Web UI)
        ↓
FastAPI Backend
        ↓
LLM Planner (Prompt → JSON Actions)
        ↓
Action Executor (Playwright)
        ↓
Real Browser
```

---

## 📁 Project Structure

```
browser_agent_ui/
│
├── backend/
│   ├── main.py           # FastAPI server
│   ├── agent.py          # Agent runner
│   ├── planner.py        # LLM planner
│   ├── browser.py        # Playwright controller
│   ├── schema.py         # Action schema
│   ├── requirements.txt
│   └── .env              # API keys (NOT committed)
│
└── frontend/
    └── index.html        # Web UI
```

---

## 🔑 Requirements

* **Python 3.11 or 3.12** (recommended)
* **OpenAI API key**
* Windows / macOS / Linux

> ⚠️ Python 3.13 is not recommended yet due to dependency build issues.

---

## 🚀 Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/browser-agent-ui.git
cd browser-agent-ui/backend
```

---

### 2️⃣ Create a virtual environment (safe & isolated)

```bash
py -3.11 -m venv venv
venv\Scripts\activate
```

(macOS / Linux)

```bash
python3.11 -m venv venv
source venv/bin/activate
```

---

### 3️⃣ Install dependencies

```bash
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

---

### 4️⃣ Install Playwright browsers

```bash
playwright install
```

---

### 5️⃣ Set environment variables

Create a `.env` file inside `backend/`:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

❗ **Never commit `.env` to GitHub**

---

### 6️⃣ Run the backend

```bash
uvicorn main:app --reload
```

Backend runs at:

```
http://localhost:8000
```

---

### 7️⃣ Open the Web UI

Open this file directly in your browser:

```
frontend/index.html
```

---

## 🧪 Example Prompts

```
Go to wikipedia.org, search for Artificial Intelligence, scroll down and extract the first paragraph
```

```
Open google.com, search for OpenAI, click the first result and scroll down
```

---

## 🔒 Safety & Limitations

* Only **whitelisted actions** are allowed:

  * `goto`, `click`, `type`, `wait`, `scroll`, `extract_text`, `done`
* No file system access
* No OS commands
* No JavaScript injection
* Some websites may block automation (CAPTCHAs, Cloudflare)

---

## 🛠️ Tech Stack

* **Python**
* **FastAPI**
* **Playwright**
* **OpenAI API**
* **Pydantic**
* **HTML + Vanilla JS**

---

## 🚧 Roadmap / Ideas

* 🔁 Observe → Think → Act loop
* 🖥️ Live browser preview (screenshots / VNC)
* ✅ Step-by-step user approval
* 🧠 Session memory
* 🧩 React frontend
* 🔐 Authentication & multi-user support
* 🤖 Vision-based interaction (click by description)

---

## 📜 License

MIT License — feel free to use, modify, and build on top of this project.

---

## 🙌 Author

Built by **Shayan**
If you’re experimenting with browser agents, LLM automation, or AI operators — this is a solid foundation.