# 🔥 Roast My Code

An AI-powered code review app that roasts your code like a stand-up comedian — then gives you real, actionable feedback.

Built with **LLaMA 3.1** via Groq, **LangChain**, and **Streamlit**.

---

## What it does

Paste any code snippet → pick a roast intensity → get a savage (but helpful) review in seconds.

The app has two parts to every response:
- **🔥 The Roast** — brutal, funny, merciless commentary on your variable names, logic, and style
- **💡 The Real Feedback** — 3 genuine improvements you should actually make

---

## Demo

> **Input:**
> ```python
> def x(a,b,c):
>     if a == True:
>         return b+c
>     else:
>         if a == False:
>             return b-c
>         else:
>             return 0
> ```

> **🔥 The Roast:**
> Ah yes, `x`, `a`, `b`, `c` — the variable names of someone who gave up on communication entirely.
> Comparing `a == True` when `a` IS a boolean is like asking "is this fire hot?" before touching it.
> The nested `else: if a == False` is a philosophical journey nobody asked for — what exactly do you think
> happens between True and False? A quantum superposition of bad decisions?

> **💡 The Real Feedback:**
> 1. Use meaningful names — rename `x` to `calculate` and `a`, `b`, `c` to `is_addition`, `x`, `y`
> 2. Replace `if a == True` with just `if a` — comparing booleans to True/False is redundant
> 3. Collapse the nested if/else into a single ternary: `return b + c if a else b - c`

---

## Tech stack

| Tool | Purpose |
|---|---|
| [Groq API](https://console.groq.com) | Free, fast inference for LLaMA 3.1 |
| [LangChain](https://langchain.com) | LLM invocation and prompt management |
| [Streamlit](https://streamlit.io) | Interactive web UI |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Secure API key management |

> 100% free to run — no paid APIs, no credit card needed.

---

## How it works

The core of this project is a **structured prompt** that forces the LLM to do two things simultaneously:

```
1. Be creatively funny and roast the code
2. Drop the act and give real technical feedback
```

A configurable intensity system (Mild / Medium / Savage) injects tone instructions into the prompt dynamically, controlling how brutal the LLM's response is — demonstrating practical prompt engineering beyond basic API calls.

---

## Run it locally

**1. Clone the repo**
```bash
git clone https://github.com/your-username/roast-my-code.git
cd roast-my-code
```

**2. Install dependencies**
```bash
pip install streamlit langchain-groq python-dotenv
```

**3. Get a free Groq API key**

Sign up at [console.groq.com](https://console.groq.com) — it's free, just needs an email.

**4. Create a `.env` file**
```
GROQ_API_KEY=your_key_here
```

**5. Run the app**
```bash
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## Project structure

```
roast-my-code/
├── app.py        # Main Streamlit app + LangChain prompt logic
├── .env          # Your Groq API key (never commit this)
├── .gitignore    # Excludes .env from git
└── README.md     # This file
```

---

## Skills demonstrated

- **Prompt engineering** — structured output formatting, multi-tone control, instruction following
- **LLM integration** — LangChain + Groq API with LLaMA 3.1
- **Python** — clean, minimal single-file app
- **Streamlit** — interactive UI with real-time LLM responses

---
