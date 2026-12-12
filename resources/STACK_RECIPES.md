# 🍳 Starter Stack Recipes

> **Beginner rule:** copy one recipe, do not mix three. Every tool below is in the
> [Resource Hub](../docs/RESOURCE_HUB.md) with its official link. Check current free-tier
> limits on the official site before you commit — free tiers change.

Pick by what you are building:

| You are building… | Recipe |
|---|---|
| A normal web app with login and data | [1. Full-stack web app](#1-full-stack-web-app-the-default) |
| A chatbot that answers from your documents | [2. RAG chatbot](#2-rag-chatbot-answers-from-your-documents) |
| An AI feature inside an existing app | [3. AI feature, minimal](#3-ai-feature-minimal) |
| A machine-learning demo for judges | [4. ML demo](#4-ml-demo-judge-friendly) |
| Automations between apps / background jobs | [5. Automation & workflows](#5-automation--workflows) |
| A Java backend (coursework / placements) | [6. Java + Spring Boot backend](#6-java--spring-boot-backend) |
| Just a landing page / portfolio | [7. Static site](#7-static-site-fastest-possible) |

---

## 1. Full-stack web app (the default)

| Layer | Pick | Why |
|---|---|---|
| Frontend | **React + Vite + Tailwind CSS + shadcn/ui** | Fast start, copyable components, looks polished quickly |
| Backend | **FastAPI** (Python) or **Express** (JavaScript) | Whichever language your team already knows |
| Database + login | **Supabase** | Postgres, auth, storage, and realtime in one place |
| Deploy | **Vercel** (frontend) + **Render** (backend) | Shareable links judges can open |
| Test | **Vitest** or **pytest** + **Playwright** | Unit tests plus one real browser journey |

*Swap:* Next.js instead of React+Vite if you want frontend and backend in one framework.
Neon instead of Supabase if you only need Postgres and will handle auth yourself (Clerk or Better Auth).

## 2. RAG chatbot (answers from your documents)

| Layer | Pick | Why |
|---|---|---|
| Frontend | **React + Vite + Tailwind CSS** | Simple chat UI |
| Backend | **FastAPI** | Python has the best RAG tooling |
| Embeddings + LLM | **Gemini API** or **Groq** (hosted) · **Ollama** (local/offline demo) | Start hosted; local is your no-internet fallback |
| Vector search | **Qdrant** or **Chroma** | Store document chunks, search by meaning |
| RAG framework | **LlamaIndex** — only if hand-rolled retrieval gets messy | Do not start with a framework you do not need |
| Evaluation | **Ragas** or **DeepEval** | Prove answers are grounded, do not just claim it |
| Tracing | **Langfuse** | See what the model actually did when it misbehaves |
| Deploy | **Render** or **Hugging Face Spaces** | One link for judges |

*Judge-proofing:* show the source chunk next to every answer. A citation beats a confident hallucination.

## 3. AI feature, minimal

You already have an app and need one AI capability (summarize, classify, extract, generate).

| Need | Pick |
|---|---|
| One model, simplest path | **Gemini API**, **OpenAI API**, or **Anthropic API** — official SDK, structured output |
| Try several models behind one API | **OpenRouter** (hosted gateway) or **LiteLLM** (self-hosted proxy) |
| Fast open models | **Groq**, **Cerebras**, **Together AI**, or **Fireworks AI** |
| No API key / offline | **Ollama** locally |
| Multi-step agent with tools | Provider SDK first; **LangGraph** when state, retries, or human approval matter |

*Always:* validate structured output, set a timeout, and ship a non-AI fallback so the demo survives an outage.

## 4. ML demo (judge-friendly)

| Layer | Pick | Why |
|---|---|---|
| UI | **Streamlit** or **Gradio** | A working demo in an afternoon, pure Python |
| Data | **Kaggle Datasets**, **Hugging Face Datasets**, **UCI ML Repository** | Real data with a license you can cite |
| Experiment tracking | **MLflow** | Show runs and metrics honestly |
| Host | **Hugging Face Spaces** | Built for ML demos, shareable link |
| Slides | **python-pptx** or **PptxGenJS** | Editable deck from your real results |

*Never* present accuracy without a held-out test set and the exact metric. Judges ask.

## 5. Automation & workflows

| Need | Pick |
|---|---|
| Connect SaaS apps visually | **n8n** or **Activepieces** (self-hostable) · **Make** / **Zapier** (hosted, fastest) |
| Background jobs in your own code | **Trigger.dev** or **Inngest** |
| Durable, fault-tolerant workflows | **Temporal** |
| Data / scheduled pipelines | **Kestra** or **Windmill** |
| IoT / event flows | **Node-RED** |

*Hackathon tip:* automation is a feature, not the product. Demo the user outcome, not the workflow canvas.

## 6. Java + Spring Boot backend

| Layer | Pick | Why |
|---|---|---|
| Backend | **Spring Boot** | Production-ready Java services, huge ecosystem |
| Database | **PostgreSQL** (hosted: **Neon** or **Supabase**) | Relational data, transactions |
| Cache / queue | **Redis** (hosted: **Upstash**) | Only when you have a real bottleneck |
| API docs | **OpenAPI** + **Postman** or **Bruno** | Judges and teammates can test endpoints |
| Container | **Docker** | Same run everywhere |
| Deploy | **Render** or **Railway** | Container-friendly hosting |
| Test | **pytest** is Python — for Java use your JUnit setup + **Playwright** for e2e | Honest test reporting |

## 7. Static site (fastest possible)

| Layer | Pick |
|---|---|
| Build | **Vite** + **Tailwind CSS**, or plain HTML/CSS |
| Design help | **Figma**, **v0**, **Lucide** icons, **Google Fonts** |
| Host | **GitHub Pages**, **Netlify**, **Vercel**, or **Cloudflare** |
| Diagrams | **Mermaid** or **Excalidraw** |
| Slides | **Marp** or **Slidev** (Markdown), **Canva** or **Gamma** (visual) |

---

## ✅ Before you lock a stack

- [ ] Every tool has an official link in the [Resource Hub](../docs/RESOURCE_HUB.md)
- [ ] Free-tier limits checked **today** on the official pricing page
- [ ] License checked for anything you will redistribute or use commercially
- [ ] API keys live in environment variables, never in git
- [ ] One fallback named for every external service (especially the AI provider)
- [ ] Decision and trade-offs written in `docs/DECISIONS.md`
