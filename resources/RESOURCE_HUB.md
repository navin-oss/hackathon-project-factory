<div align="center">

# 🧰 The Hackathon Builder Resource Hub

### 153 tools. 13 categories. Zero "which tool do I even use?" panic.

**New here? You do not need 153 tools.** You need about 5: one frontend, one backend,
one database, maybe one AI API, and one place to deploy. This page helps you pick those 5 in minutes.

![Resources](https://img.shields.io/badge/resources-153%20curated-2563eb)
![Categories](https://img.shields.io/badge/categories-13-0f766e)
![Catalog](https://img.shields.io/badge/catalog-machine--readable-7c3aed)
![Warning](https://img.shields.io/badge/always-verify%20plans%20%26%20licenses-f59e0b)

**[🍳 Starter stacks](#-starter-stacks-copy-one)** ·
**[📋 Tool-selection prompt](../prompts/09_RESOURCE_SELECTION.md)**

</div>

---

## ⚡ Start in 30 seconds

1. **Find your job in the table below** — "I need login", "I need an AI chatbot", "I need to deploy".
2. **Pick the first tool you already know.** Familiar beats fashionable in a hackathon.
3. **Open its official docs** (every link here is official) and check the current free tier / limits.
4. **Write down why you picked it** in `docs/DECISIONS.md`. Future-you, at 3 AM, says thanks.

> 🧭 **Browse by task, not hype.** Prefer the smallest set of tools that solves the project.
> One frontend framework, one backend, one database, one model provider, one deployment path —
> unless a real requirement justifies more.

## 🎯 "I need to…" — start here

| I need to… | Start by looking at… |
|---|---|
| 🎨 Build a frontend quickly | React, Vite, Next.js, Tailwind CSS, shadcn/ui |
| ⚙️ Build an API | FastAPI, Express, Spring Boot, NestJS, Hono |
| 🗄️ Add a database and login | Supabase, Neon, MongoDB Atlas, Firebase, Clerk |
| 🤖 Call an LLM | Gemini API, Groq, Mistral, OpenAI, Anthropic, DeepSeek |
| 🔀 Switch between model providers | OpenRouter or LiteLLM |
| 💻 Run a model locally | Ollama; consider vLLM for GPU-backed serving |
| 🧠 Build an agent or RAG system | Start with a provider SDK; add LangGraph, LlamaIndex, or another framework only when needed |
| 🔁 Automate external apps | n8n, Activepieces, Pipedream, Make, or Zapier |
| ⏳ Run durable background workflows | Trigger.dev, Inngest, Temporal, or Kestra |
| 🚀 Deploy a web app | Vercel, Netlify, Render, Cloudflare Workers, or Railway |
| 🧪 Test the application | Vitest/Jest/pytest plus Playwright |
| 📊 Create slides | PptxGenJS, python-pptx, Marp, Slidev, Canva, or Gamma |
| 🍳 Copy a whole proven stack | [Starter stacks below](#-starter-stacks-copy-one) |

## 🗂️ Browse by category

| Category | Tools | What is inside |
|---|---:|---|
| 🔁 **[Automation & Workflows](#-automation--workflows)** | 13 | Connect apps, run background jobs, automate repetitive work. |
| 🤖 **[LLM APIs, Models & Inference](#-llm-apis-models--inference)** | 17 | Call an AI model from your app, or run one on your own laptop. |
| 🧠 **[AI Agents, RAG & Model Tooling](#-ai-agents-rag--model-tooling)** | 11 | Build chatbots that use your data, and agents that use tools. |
| 🎨 **[Frontend, UI & Design](#-frontend-ui--design)** | 12 | Build the screens users see, and make them look good fast. |
| ⚙️ **[Backend, APIs & Developer Tools](#-backend-apis--developer-tools)** | 10 | Build the server and APIs behind your app. |
| 🗄️ **[Databases, Auth, Storage & Backend-as-a-Service](#-databases-auth-storage--backend-as-a-service)** | 13 | Store data, add login, save files. |
| 🚀 **[Hosting, Deployment & CI/CD](#-hosting-deployment--cicd)** | 11 | Put your project on the internet with a shareable link. |
| 🧪 **[Testing, Quality & Security](#-testing-quality--security)** | 14 | Prove it works and check you did not leak a secret. |
| 📈 **[Observability, Analytics & AI Evaluation](#-observability-analytics--ai-evaluation)** | 9 | See errors, usage, cost, and whether the AI answers well. |
| 📊 **[Datasets, APIs & Research](#-datasets-apis--research)** | 9 | Find real data and ready-made APIs for your idea. |
| 🖼️ **[Slides, Diagrams & Visual Assets](#-slides-diagrams--visual-assets)** | 15 | Make your pitch deck, diagrams, icons, and images. |
| 🔬 **[ML Demos, Vector Databases & Evaluation](#-ml-demos-vector-databases--evaluation)** | 7 | Demo a model quickly and search by meaning, not keywords. |
| 📚 **[Learning, Documentation & Open Source](#-learning-documentation--open-source)** | 12 | Learn the skill you are missing, from official sources. |

<details>
<summary><b>📌 The original 21 resources — all retained</b></summary>

The resources from the supplied Instagram list are all kept, reorganized by primary use.
**Supabase sits with databases/backend services** because it provides Postgres, authentication,
storage, realtime, and backend functions rather than acting as a general-purpose static host.

| Resource | Primary category |
|---|---|
| Huginn, Automatisch, Windmill, Node-RED, Activepieces, Kestra, Trigger.dev, Temporal | 🔁 Automation & Workflows |
| Gemini API, Mistral AI, Groq, Cerebras, Cloudflare Workers AI, Ollama, OpenRouter | 🤖 LLM APIs, Models & Inference |
| Supabase | 🗄️ Databases, Auth, Storage & Backend-as-a-Service |
| Cloudflare, GitHub Pages, Vercel, Netlify, Render | 🚀 Hosting, Deployment & CI/CD |

</details>

---

## 🔁 Automation & Workflows

*Connect apps, run background jobs, automate repetitive work.*

| Tool | Best for | Official site / docs | Access model (high-level) |
|---|---|---|---|
| **Huginn** | Build self-hosted agents that watch events and perform actions. | [Open ↗](https://github.com/huginn/huginn) | Open source / self-host |
| **Automatisch** | Connect SaaS applications with visual, self-hostable workflows. | [Open ↗](https://automatisch.io/) | Open source / hosted options |
| **Windmill** | Turn scripts and flows into internal tools, jobs, and APIs. | [Open ↗](https://www.windmill.dev/) | Open source / hosted options |
| **Node-RED** | Visual, event-driven automation; useful for IoT and API flows. | [Open ↗](https://nodered.org/) | Open source / self-host |
| **Activepieces** | Build no/low-code automations and AI workflows. | [Open ↗](https://www.activepieces.com/) | Open source components / hosted |
| **Kestra** | Orchestrate scheduled, event-driven, and data workflows. | [Open ↗](https://kestra.io/) | Open source / hosted |
| **Trigger.dev** | Build reliable background jobs and long-running tasks in code. | [Open ↗](https://trigger.dev/) | Open source components / hosted |
| **Temporal** | Run durable, fault-tolerant workflows in application code. | [Open ↗](https://temporal.io/) | Open source / hosted |
| **n8n** | Connect APIs and services with visual workflows; useful for hackathon automation. | [Open ↗](https://n8n.io/) | Self-host / hosted; license terms apply |
| **Pipedream** | Connect APIs and build event-driven integrations with code. | [Open ↗](https://pipedream.com/) | Hosted platform |
| **Make** | Visual automation for multi-step SaaS workflows. | [Open ↗](https://www.make.com/) | Hosted platform |
| **Zapier** | Quickly connect common business apps without maintaining a workflow server. | [Open ↗](https://zapier.com/) | Hosted platform |
| **Inngest** | Build event-driven functions, queues, and durable steps in code. | [Open ↗](https://www.inngest.com/) | Open source components / hosted |

## 🤖 LLM APIs, Models & Inference

*Call an AI model from your app, or run one on your own laptop.*

| Tool | Best for | Official site / docs | Access model (high-level) |
|---|---|---|---|
| **Gemini API** | Access Google Gemini models for text, multimodal, and structured-output applications. | [Open ↗](https://ai.google.dev/gemini-api/docs) | Hosted API |
| **Mistral AI** | Use Mistral models through hosted APIs or related deployment options. | [Open ↗](https://docs.mistral.ai/) | Hosted API / model options |
| **Groq** | Run supported open models through low-latency inference APIs. | [Open ↗](https://console.groq.com/docs) | Hosted inference API |
| **Cerebras** | Use Cerebras inference for supported language models. | [Open ↗](https://inference-docs.cerebras.ai/) | Hosted inference API |
| **Cloudflare Workers AI** | Run supported models from Cloudflare Workers and its edge platform. | [Open ↗](https://developers.cloudflare.com/workers-ai/) | Hosted / edge inference |
| **Ollama** | Run and manage LLMs locally for development and offline demos. | [Open ↗](https://ollama.com/) | Local runtime |
| **OpenRouter** | Route requests across multiple model providers through one API. | [Open ↗](https://openrouter.ai/docs) | Hosted model gateway |
| **OpenAI API** | Build applications using OpenAI models and APIs. | [Open ↗](https://platform.openai.com/docs) | Hosted API |
| **Anthropic API** | Build applications using Claude models and tools. | [Open ↗](https://docs.anthropic.com/) | Hosted API |
| **DeepSeek API** | Access DeepSeek models through the official API. | [Open ↗](https://api-docs.deepseek.com/) | Hosted API |
| **Together AI** | Access hosted open models and inference endpoints. | [Open ↗](https://docs.together.ai/) | Hosted inference API |
| **Fireworks AI** | Deploy and run open models through managed inference. | [Open ↗](https://docs.fireworks.ai/) | Hosted inference API |
| **Hugging Face** | Explore models, datasets, Spaces, libraries, and hosted inference options. | [Open ↗](https://huggingface.co/docs) | Hub / hosted tools |
| **Replicate** | Run packaged machine-learning models through APIs. | [Open ↗](https://replicate.com/docs) | Hosted model API |
| **NVIDIA NIM** | Deploy optimized inference microservices for supported models. | [Open ↗](https://docs.nvidia.com/nim/) | Self-host / cloud options |
| **vLLM** | Serve open models efficiently on supported GPU infrastructure. | [Open ↗](https://docs.vllm.ai/) | Open source / self-host |
| **LiteLLM** | Use a unified SDK/proxy interface for many LLM providers. | [Open ↗](https://docs.litellm.ai/) | Open source / self-host |

## 🧠 AI Agents, RAG & Model Tooling

*Build chatbots that use your data, and agents that use tools.*

| Tool | Best for | Official site / docs | Access model (high-level) |
|---|---|---|---|
| **LangChain** | Build LLM applications with model, tool, and data integrations. | [Open ↗](https://docs.langchain.com/) | Open source framework |
| **LangGraph** | Orchestrate stateful, multi-step agents with checkpoints and human approval. | [Open ↗](https://docs.langchain.com/oss/python/langgraph/overview) | Open source framework |
| **LlamaIndex** | Connect LLMs to private data and build retrieval-heavy applications. | [Open ↗](https://docs.llamaindex.ai/) | Open source framework |
| **CrewAI** | Build role-based agent teams and workflows. | [Open ↗](https://docs.crewai.com/) | Open source framework / hosted options |
| **Google Agent Development Kit** | Build, test, and deploy agents using Google ADK. | [Open ↗](https://google.github.io/adk-docs/) | Open source framework |
| **OpenAI Agents SDK** | Build tool-using agents with handoffs, guardrails, and tracing. | [Open ↗](https://openai.github.io/openai-agents-python/) | Open source SDK; model API may be paid |
| **PydanticAI** | Build typed, testable Python AI agents and structured outputs. | [Open ↗](https://ai.pydantic.dev/) | Open source framework |
| **Microsoft Agent Framework** | Build agents and workflow orchestration in supported Microsoft ecosystems. | [Open ↗](https://learn.microsoft.com/agent-framework/overview) | Open source framework; integrations vary |
| **Haystack** | Build search, RAG, and LLM pipelines. | [Open ↗](https://docs.haystack.deepset.ai/) | Open source framework |
| **Model Context Protocol** | Connect AI applications to tools and context through a standard protocol. | [Open ↗](https://modelcontextprotocol.io/) | Open specification / SDKs |
| **DSPy** | Program and optimize language-model pipelines systematically. | [Open ↗](https://dspy.ai/) | Open source framework |

## 🎨 Frontend, UI & Design

*Build the screens users see, and make them look good fast.*

| Tool | Best for | Official site / docs | Access model (high-level) |
|---|---|---|---|
| **React** | Build component-based user interfaces. | [Open ↗](https://react.dev/) | Open source library |
| **Next.js** | Build React applications with routing, server rendering, and full-stack features. | [Open ↗](https://nextjs.org/docs) | Open source framework |
| **Vite** | Start fast frontend projects and development servers. | [Open ↗](https://vite.dev/guide/) | Open source tooling |
| **Tailwind CSS** | Style interfaces with utility classes and design tokens. | [Open ↗](https://tailwindcss.com/docs) | Open source framework |
| **shadcn/ui** | Use copyable, customizable components built on accessible primitives. | [Open ↗](https://ui.shadcn.com/) | Open source components |
| **Radix UI** | Use accessible, unstyled UI primitives. | [Open ↗](https://www.radix-ui.com/primitives/docs/overview/introduction) | Open source components |
| **daisyUI** | Build Tailwind-based interfaces using component classes. | [Open ↗](https://daisyui.com/) | Open source component library |
| **Magic UI** | Add polished animated React components. | [Open ↗](https://magicui.design/) | Component library; check individual licenses |
| **Aceternity UI** | Explore animated interface components and landing-page patterns. | [Open ↗](https://ui.aceternity.com/) | Component library; check individual licenses |
| **Motion** | Create React and web animations. | [Open ↗](https://motion.dev/docs/react) | Open source library / paid options |
| **Figma** | Design screens, flows, and collaborative prototypes. | [Open ↗](https://www.figma.com/) | Hosted design platform |
| **v0** | Generate and iterate on UI concepts and frontend code. | [Open ↗](https://v0.dev/) | Hosted AI tool |

## ⚙️ Backend, APIs & Developer Tools

*Build the server and APIs behind your app.*

| Tool | Best for | Official site / docs | Access model (high-level) |
|---|---|---|---|
| **FastAPI** | Build Python APIs with validation and generated OpenAPI docs. | [Open ↗](https://fastapi.tiangolo.com/) | Open source framework |
| **Express** | Build APIs and web servers with Node.js. | [Open ↗](https://expressjs.com/) | Open source framework |
| **Spring Boot** | Build production-ready Java backend services. | [Open ↗](https://spring.io/projects/spring-boot) | Open source framework |
| **NestJS** | Build structured Node.js server applications. | [Open ↗](https://nestjs.com/) | Open source framework |
| **Hono** | Build lightweight web APIs across edge and server runtimes. | [Open ↗](https://hono.dev/) | Open source framework |
| **Django** | Build full-featured Python web applications. | [Open ↗](https://www.djangoproject.com/) | Open source framework |
| **OpenAPI** | Describe HTTP APIs in a language-agnostic specification. | [Open ↗](https://www.openapis.org/) | Open specification |
| **Swagger Editor** | Design and validate OpenAPI definitions. | [Open ↗](https://editor.swagger.io/) | Open source / hosted editor |
| **Postman** | Explore, test, document, and collaborate on APIs. | [Open ↗](https://www.postman.com/) | Hosted platform / desktop app |
| **Bruno** | Keep API collections in Git-friendly local files. | [Open ↗](https://www.usebruno.com/) | Open source / desktop app |

## 🗄️ Databases, Auth, Storage & Backend-as-a-Service

*Store data, add login, save files.*

| Tool | Best for | Official site / docs | Access model (high-level) |
|---|---|---|---|
| **Supabase** | Postgres database, authentication, storage, realtime, and edge functions. | [Open ↗](https://supabase.com/) | Open source platform / hosted |
| **Neon** | Managed serverless Postgres for applications and prototypes. | [Open ↗](https://neon.tech/) | Hosted database |
| **MongoDB Atlas** | Managed MongoDB database and related developer services. | [Open ↗](https://www.mongodb.com/atlas) | Hosted database |
| **Upstash** | Serverless Redis, Kafka, and messaging services. | [Open ↗](https://upstash.com/) | Hosted data services |
| **Firebase** | Application backend services including auth, data, and hosting. | [Open ↗](https://firebase.google.com/) | Hosted platform |
| **Convex** | Build reactive apps with a backend database and functions. | [Open ↗](https://convex.dev/) | Open source components / hosted |
| **Turso** | Use distributed SQLite/libSQL databases. | [Open ↗](https://turso.tech/) | Open source components / hosted |
| **PostgreSQL** | Use a mature relational database for transactional data. | [Open ↗](https://www.postgresql.org/docs/) | Open source database |
| **Redis** | Use in-memory data structures for caching, queues, and realtime features. | [Open ↗](https://redis.io/docs/) | Open source core / hosted options |
| **Prisma** | Use a type-safe ORM and schema workflow. | [Open ↗](https://www.prisma.io/docs) | ORM / developer tooling |
| **Drizzle ORM** | Use a lightweight TypeScript ORM and SQL-like query builder. | [Open ↗](https://orm.drizzle.team/) | Open source ORM |
| **Clerk** | Add hosted authentication and user management. | [Open ↗](https://clerk.com/docs) | Hosted authentication |
| **Better Auth** | Add authentication to TypeScript applications with a code-first library. | [Open ↗](https://www.better-auth.com/docs) | Open source library |

## 🚀 Hosting, Deployment & CI/CD

*Put your project on the internet with a shareable link.*

| Tool | Best for | Official site / docs | Access model (high-level) |
|---|---|---|---|
| **Cloudflare** | DNS, CDN, security, edge platform, and developer services. | [Open ↗](https://www.cloudflare.com/) | Hosted platform |
| **Cloudflare Workers** | Deploy serverless applications and APIs to the Cloudflare network. | [Open ↗](https://developers.cloudflare.com/workers/) | Hosted edge runtime |
| **GitHub Pages** | Publish static sites directly from GitHub repositories. | [Open ↗](https://pages.github.com/) | Hosted static hosting |
| **Vercel** | Deploy frontend and full-stack web applications. | [Open ↗](https://vercel.com/) | Hosted platform |
| **Netlify** | Deploy websites and frontend applications with build and serverless features. | [Open ↗](https://www.netlify.com/) | Hosted platform |
| **Render** | Deploy web services, static sites, workers, and databases. | [Open ↗](https://render.com/) | Hosted platform |
| **Railway** | Deploy applications, services, and databases from code or containers. | [Open ↗](https://railway.com/) | Hosted platform |
| **Fly.io** | Run applications close to users on a distributed platform. | [Open ↗](https://fly.io/) | Hosted platform |
| **Hugging Face Spaces** | Host demos and interactive ML applications. | [Open ↗](https://huggingface.co/spaces) | Hosted demo platform |
| **Docker** | Package applications and dependencies into containers. | [Open ↗](https://docs.docker.com/) | Developer tooling |
| **GitHub Actions** | Automate testing, builds, releases, and deployment workflows. | [Open ↗](https://docs.github.com/en/actions) | Hosted CI/CD; runner options vary |

## 🧪 Testing, Quality & Security

*Prove it works and check you did not leak a secret.*

| Tool | Best for | Official site / docs | Access model (high-level) |
|---|---|---|---|
| **Playwright** | Automate cross-browser end-to-end tests. | [Open ↗](https://playwright.dev/) | Open source testing framework |
| **Vitest** | Run fast unit and component tests in modern JavaScript projects. | [Open ↗](https://vitest.dev/) | Open source testing framework |
| **Jest** | Run JavaScript and TypeScript tests. | [Open ↗](https://jestjs.io/) | Open source testing framework |
| **pytest** | Write Python unit and integration tests. | [Open ↗](https://docs.pytest.org/) | Open source testing framework |
| **Cypress** | Test web application behavior in a browser. | [Open ↗](https://docs.cypress.io/) | Open source / hosted options |
| **Grafana k6** | Run load and performance tests for APIs and applications. | [Open ↗](https://grafana.com/oss/k6/) | Open source / hosted options |
| **Lighthouse** | Audit web performance, accessibility, SEO, and best practices. | [Open ↗](https://developer.chrome.com/docs/lighthouse/overview/) | Free developer tool |
| **axe DevTools** | Find accessibility issues using automated checks. | [Open ↗](https://www.deque.com/axe/) | Open source core / commercial tools |
| **OWASP Top 10** | Use a baseline awareness list for common web application risks. | [Open ↗](https://owasp.org/www-project-top-ten/) | Free security reference |
| **OWASP Cheat Sheet Series** | Use practical security guidance for common implementation decisions. | [Open ↗](https://cheatsheetseries.owasp.org/) | Free security reference |
| **Gitleaks** | Scan repositories for accidentally committed secrets. | [Open ↗](https://gitleaks.io/) | Open source tool |
| **Trivy** | Scan containers, filesystems, and repositories for vulnerabilities and misconfigurations. | [Open ↗](https://trivy.dev/) | Open source tool |
| **Semgrep** | Run static analysis and security checks on code. | [Open ↗](https://semgrep.dev/) | Open source engine / hosted options |
| **Snyk** | Find and manage code and dependency vulnerabilities. | [Open ↗](https://snyk.io/) | Hosted platform |

## 📈 Observability, Analytics & AI Evaluation

*See errors, usage, cost, and whether the AI answers well.*

| Tool | Best for | Official site / docs | Access model (high-level) |
|---|---|---|---|
| **Sentry** | Capture application errors, traces, and performance signals. | [Open ↗](https://sentry.io/) | Open source components / hosted |
| **OpenTelemetry** | Instrument traces, metrics, and logs with vendor-neutral standards. | [Open ↗](https://opentelemetry.io/) | Open source project |
| **Prometheus** | Collect and query metrics for monitored systems. | [Open ↗](https://prometheus.io/) | Open source project |
| **Grafana** | Build dashboards and visualize telemetry. | [Open ↗](https://grafana.com/) | Open source / hosted options |
| **Langfuse** | Trace, evaluate, and monitor LLM application runs. | [Open ↗](https://langfuse.com/) | Open source / hosted |
| **Arize Phoenix** | Observe, evaluate, and troubleshoot LLM and agent applications. | [Open ↗](https://phoenix.arize.com/) | Open source / hosted options |
| **LangSmith** | Trace and evaluate LLM applications and agent workflows. | [Open ↗](https://smith.langchain.com/) | Hosted platform |
| **Helicone** | Monitor LLM API calls, costs, latency, and usage. | [Open ↗](https://helicone.ai/) | Open source / hosted options |
| **PostHog** | Understand product usage with analytics, feature flags, and session tools. | [Open ↗](https://posthog.com/) | Open source / hosted options |

## 📊 Datasets, APIs & Research

*Find real data and ready-made APIs for your idea.*

| Tool | Best for | Official site / docs | Access model (high-level) |
|---|---|---|---|
| **Kaggle Datasets** | Find public datasets and notebooks for ML and analytics. | [Open ↗](https://www.kaggle.com/datasets) | Community dataset platform |
| **Hugging Face Datasets** | Discover and load datasets for NLP, vision, audio, and more. | [Open ↗](https://huggingface.co/datasets) | Community dataset hub |
| **UCI Machine Learning Repository** | Find classic datasets for ML experiments and coursework. | [Open ↗](https://archive.ics.uci.edu/) | Academic dataset repository |
| **OpenML** | Find datasets, tasks, and reproducible ML experiments. | [Open ↗](https://www.openml.org/) | Open research platform |
| **Google Dataset Search** | Search datasets published across the web. | [Open ↗](https://datasetsearch.research.google.com/) | Dataset search engine |
| **Roboflow Universe** | Discover computer-vision datasets and project examples. | [Open ↗](https://universe.roboflow.com/) | Community dataset platform |
| **AWS Open Data Registry** | Find large public datasets hosted on AWS. | [Open ↗](https://registry.opendata.aws/) | Public dataset registry |
| **Public APIs list** | Discover public APIs for prototypes and integrations. | [Open ↗](https://github.com/public-apis/public-apis) | Community-maintained list; verify each API |
| **RapidAPI** | Discover and test third-party APIs. | [Open ↗](https://rapidapi.com/) | API marketplace; provider terms vary |

## 🖼️ Slides, Diagrams & Visual Assets

*Make your pitch deck, diagrams, icons, and images.*

| Tool | Best for | Official site / docs | Access model (high-level) |
|---|---|---|---|
| **PptxGenJS** | Generate editable PowerPoint files using JavaScript or TypeScript. | [Open ↗](https://gitbrent.github.io/PptxGenJS/) | Open source library |
| **python-pptx** | Generate and edit PowerPoint presentations using Python. | [Open ↗](https://python-pptx.readthedocs.io/) | Open source library |
| **Marp** | Create slide decks from Markdown. | [Open ↗](https://marp.app/) | Open source tooling |
| **Slidev** | Create developer-focused presentations using Markdown and Vue. | [Open ↗](https://sli.dev/) | Open source tooling |
| **Gamma** | Generate and edit presentation-style content with AI. | [Open ↗](https://gamma.app/) | Hosted AI tool |
| **Canva** | Design presentation decks, graphics, and social assets. | [Open ↗](https://www.canva.com/) | Hosted design platform |
| **Mermaid** | Create flowcharts, sequence diagrams, ERDs, and architecture diagrams from text. | [Open ↗](https://mermaid.js.org/) | Open source tooling |
| **Excalidraw** | Create hand-drawn-style architecture and idea diagrams. | [Open ↗](https://excalidraw.com/) | Open source / hosted |
| **diagrams.net** | Create flowcharts, network diagrams, and architecture diagrams. | [Open ↗](https://www.diagrams.net/) | Free diagramming tool |
| **Lucide** | Use consistent open-source icon sets in interfaces and presentations. | [Open ↗](https://lucide.dev/) | Open source icons |
| **Google Fonts** | Choose and embed typefaces for web and design projects. | [Open ↗](https://fonts.google.com/) | Free font directory; verify font licenses |
| **Unsplash** | Find photography for prototypes and presentations. | [Open ↗](https://unsplash.com/) | Image platform; check license and API terms |
| **Pexels** | Find photos and videos for prototypes and presentations. | [Open ↗](https://www.pexels.com/) | Media platform; check license and API terms |
| **unDraw** | Find customizable illustrations for product interfaces. | [Open ↗](https://undraw.co/illustrations) | Illustration library; check license terms |
| **Storyset** | Find editable illustration assets for interfaces and slides. | [Open ↗](https://storyset.com/) | Illustration library; attribution/terms may apply |

## 🔬 ML Demos, Vector Databases & Evaluation

*Demo a model quickly and search by meaning, not keywords.*

| Tool | Best for | Official site / docs | Access model (high-level) |
|---|---|---|---|
| **Streamlit** | Create interactive data and ML applications with Python. | [Open ↗](https://docs.streamlit.io/) | Open source framework / hosted options |
| **Gradio** | Build shareable interfaces for machine-learning models and demos. | [Open ↗](https://www.gradio.app/docs) | Open source framework / hosted options |
| **Qdrant** | Store and search vector embeddings with filtering and retrieval APIs. | [Open ↗](https://qdrant.tech/documentation/) | Open source / hosted options |
| **Chroma** | Add embedding storage and retrieval to AI applications. | [Open ↗](https://docs.trychroma.com/) | Open source / hosted options |
| **Ragas** | Evaluate retrieval-augmented generation pipelines and datasets. | [Open ↗](https://docs.ragas.io/) | Open source evaluation framework |
| **DeepEval** | Test and evaluate LLM application outputs and behaviors. | [Open ↗](https://deepeval.com/docs) | Open source core / hosted options |
| **MLflow** | Track machine-learning experiments, models, and evaluation runs. | [Open ↗](https://mlflow.org/docs/latest/) | Open source / hosted options |

## 📚 Learning, Documentation & Open Source

*Learn the skill you are missing, from official sources.*

| Tool | Best for | Official site / docs | Access model (high-level) |
|---|---|---|---|
| **roadmap.sh** | Follow visual roadmaps for frontend, backend, AI, DevOps, and system design. | [Open ↗](https://roadmap.sh/) | Community learning resource |
| **MDN Web Docs** | Reference HTML, CSS, JavaScript, and browser APIs. | [Open ↗](https://developer.mozilla.org/) | Free documentation |
| **web.dev** | Learn web platform features, performance, and best practices. | [Open ↗](https://web.dev/) | Free learning resource |
| **freeCodeCamp** | Practice web development, programming, and related skills. | [Open ↗](https://www.freecodecamp.org/) | Free learning platform |
| **Full Stack Open** | Learn modern full-stack web development through a structured course. | [Open ↗](https://fullstackopen.com/en/) | Free course |
| **System Design Primer** | Study system design concepts and interview-style architecture trade-offs. | [Open ↗](https://github.com/donnemartin/system-design-primer) | Open source learning repository |
| **GitHub Student Developer Pack** | Explore student developer offers and learning tools. | [Open ↗](https://education.github.com/pack) | Eligibility and offers vary |
| **GitHub Skills** | Practice GitHub workflows and repository collaboration through hands-on courses. | [Open ↗](https://skills.github.com/) | Free interactive learning |
| **GitHub CLI** | Manage repositories, issues, pull requests, and releases from the terminal. | [Open ↗](https://cli.github.com/) | Free developer tool |
| **Open Source Guides** | Learn how to start, maintain, and contribute to open source projects. | [Open ↗](https://opensource.guide/) | Free guide |
| **DevDocs** | Search API documentation from many developer technologies in one place. | [Open ↗](https://devdocs.io/) | Free documentation browser |
| **Refactoring.Guru** | Learn design patterns, refactoring, and OOP concepts. | [Open ↗](https://refactoring.guru/) | Learning resource; some materials are paid |

---

---

## 🍳 Starter stacks (copy one)

**Beginner rule:** copy one stack, do not mix three. Every tool below is in the tables above
with its official link. Check current free-tier limits before you commit.

| You are building… | Copy this stack |
|---|---|
| 🌐 **Full-stack web app** (default) | React + Vite + Tailwind CSS + shadcn/ui · FastAPI or Express · Supabase (database + login) · Vercel + Render · Vitest/pytest + Playwright |
| 🧠 **RAG chatbot** (answers from your documents) | React + Vite · FastAPI · Gemini API or Groq (Ollama for offline) · Qdrant or Chroma · Ragas/DeepEval · Render or Hugging Face Spaces |
| 🤖 **One AI feature** in an existing app | Gemini / OpenAI / Anthropic API with structured output · OpenRouter or LiteLLM to switch providers · timeout + non-AI fallback |
| 🔬 **ML demo** for judges | Streamlit or Gradio · Kaggle / Hugging Face Datasets · MLflow · Hugging Face Spaces · python-pptx for slides |
| 🔁 **Automation** between apps | n8n or Activepieces (self-hosted) · Make / Zapier (hosted) · Trigger.dev or Inngest for background jobs in code |
| ☕ **Java backend** | Spring Boot · PostgreSQL (Neon/Supabase) · Redis only if needed · OpenAPI + Postman/Bruno · Docker · Render or Railway |
| 📄 **Static site** (fastest) | Vite + Tailwind CSS · Lucide icons + Google Fonts · GitHub Pages / Netlify / Vercel · Mermaid diagrams · Marp/Slidev slides |

✅ Before locking a stack: free-tier limits checked today · license checked · API keys in
environment variables, never in git · one fallback named per external service · decision written
in `docs/DECISIONS.md`.

---

## ⚠️ Important notes before selecting a tool

1. **Free is not a permanent property.** A vendor may change free-tier quotas, billing requirements, region availability, model access, or student eligibility. Check the official pricing and limits pages before committing.
2. **Open source, source-available, and hosted are different.** Check each project's license and acceptable-use terms, especially before commercial use or self-hosting.
3. **Do not add tools just because they are listed.** Prefer one frontend framework, one backend approach, one primary database, one model provider, and one deployment path unless a real requirement justifies more.
4. **Check compatibility.** Confirm runtime support, SDK versions, authentication methods, CORS, deployment limits, cold starts, file-size limits, and data-region requirements.
5. **Protect secrets and user data.** Keep API keys in environment variables or a secrets manager; never commit `.env` files or send private data to an unapproved provider.
6. **Verify the link before integrating.** Use the official documentation for setup, current APIs, SDK versions, model availability, and pricing. Avoid relying on outdated tutorials.
7. **Respect content licenses.** Check image, icon, font, dataset, and model licenses and attribution rules before including assets in a public repository or commercial demo.

## 🤖 How the AI coding agent should use this hub

- Read this page (`resources/RESOURCE_HUB.md`) before proposing external services.
- Map each requirement to the smallest suitable set of tools. Include at most 2–3 viable alternatives for important choices.
- Recommend one default stack and explain trade-offs in `docs/DECISIONS.md`.
- Verify the official docs and current pricing/limits on the day of implementation.
- Record the actual tools selected, why they were selected, required accounts, environment variables, and fallback plan.
- Ask before creating accounts, enabling billing, provisioning paid resources, or deploying publicly.

The [`resource-discovery` skill](../.agents/skills/resource-discovery/SKILL.md) and the
[tool-selection prompt](../prompts/09_RESOURCE_SELECTION.md) turn this into a repeatable workflow.

## 🌱 Keep this catalog useful

When adding a resource, prefer an official website or official documentation URL, describe the job
it solves, identify whether it is local/self-hosted/hosted, and check the license and maintenance
status. Add the entry to this page, then run `python scripts/validate_factory.py`.

**Related:** [Tool-selection prompt](../prompts/09_RESOURCE_SELECTION.md) ·
[Resource-discovery skill](../.agents/skills/resource-discovery/SKILL.md)
