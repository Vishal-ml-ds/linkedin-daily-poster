# Daily LinkedIn Topics — Vishal's Pillars

One topic per line. The daily script picks based on day-of-year modulo number of topics.
Each topic is a prompt for the AI to generate a LinkedIn post in Vishal's voice — beginner-friendly, code-first, build-in-public, journey-honest.

Pillar mix (target): 40% build-in-public · 25% technical breakdown · 15% journey · 15% architecture deep cut · 5% tools/workflow.

---

# Build-in-public (40%)

Write a build-in-public LinkedIn post about shipping ATHENA's first FastAPI + LangGraph agent loop. Mention the one bug that ate a whole evening and the line of code that fixed it.
Write a build-in-public LinkedIn post about wiring Modal serverless GPU into a Python project for the first time. Cold-start numbers, billing surprises, the gotcha most tutorials skip.
Write a build-in-public LinkedIn post about deploying a Next.js 15 + Supabase auth flow. The middleware quirk that broke prod and how I caught it.
Write a build-in-public LinkedIn post about my Client Acquisition System — the 6-stage outbound pipeline running as a GitHub Actions cron, why dry-run is the default.
Write a build-in-public LinkedIn post about scaffolding a new AI project from zero in 90 minutes — folder structure, .env.example, the one shortcut that saved an hour.
Write a build-in-public LinkedIn post about adding pgvector to Supabase for RAG. The exact SQL, the index trade-off, embedding cost numbers.
Write a build-in-public LinkedIn post about a Modal cron that almost burned $40 in one night. The budget guard I added afterwards.
Write a build-in-public LinkedIn post about GymVerse — what "Swiggy of Gyms" means in product terms, the 12 AI agent design, what shipped first.

# Technical breakdowns (25%)

Write a technical-breakdown LinkedIn post on retrieval-augmented generation (RAG) with citations. Five-step pipeline, real code, when NOT to use RAG.
Write a technical-breakdown LinkedIn post on LangGraph state. How a single state dict flows through nodes, with a 20-line code example.
Write a technical-breakdown LinkedIn post comparing Modal vs ECS Fargate vs Vercel serverless for Python AI workloads. Cold start, cost, when each wins.
Write a technical-breakdown LinkedIn post on FastAPI dependency injection — the one pattern that makes test mocking 10x easier.
Write a technical-breakdown LinkedIn post on async I/O in Python. Why async beats threads for LLM-heavy code, with a measured before/after.
Write a technical-breakdown LinkedIn post on Supabase Row Level Security. The one policy mistake that exposed user data in dev — and the fix.
Write a technical-breakdown LinkedIn post on webhook reliability. Idempotency keys, retry semantics, the queue pattern every webhook needs.
Write a technical-breakdown LinkedIn post on prompt caching with Claude / Anthropic SDK. What gets cached, what doesn't, real cost numbers per 1M tokens.

# Beginner-to-architect journey (15%)

Write a journey LinkedIn post about the moment I realized "writing code" and "designing systems" are completely different jobs.
Write a journey LinkedIn post about how I went from copy-pasting GPT snippets to actually understanding async, dependency injection, and type-safe pipelines.
Write a journey LinkedIn post about reading a senior engineer's PR for the first time and feeling lost — and the 3 habits that closed that gap in 6 months.
Write a journey LinkedIn post about deleting 80% of my first AI project and rewriting it after learning clean architecture. What the rewrite taught me.
Write a journey LinkedIn post about the skill that doubled my output: writing the README before writing the code.

# AI architecture deep cuts (15%)

Write an AI-architecture deep-cut LinkedIn post on the 6-layer guardrail pipeline for production agents — RBAC, injection defense, output filtering, monitoring, rate limiting, audit log.
Write an AI-architecture deep-cut LinkedIn post on multi-agent coordination. When one LLM with good tools beats a planner+executor split, and when it doesn't.
Write an AI-architecture deep-cut LinkedIn post on observability for LLM apps. Three metrics I'd never ship production without: latency P95, token spend per request, retry rate.
Write an AI-architecture deep-cut LinkedIn post on choosing between Opus / Sonnet / Haiku for a real workload. Cost math across 1M tasks, when the cheap model is actually better.
Write an AI-architecture deep-cut LinkedIn post on the "agent reasons, scripts execute" pattern. Why a 5-step LLM-only chain runs at 59% accuracy and how to lift it to 90%.

# Tools / workflow (5%)

Write a tools/workflow LinkedIn post on my Claude Code setup — the 3 hooks, 2 skills, and 1 sub-agent that cut my context window usage by 40%.
Write a tools/workflow LinkedIn post on the prompt-file method — keeping briefs as .md files in the repo. Why git-able prompts beat copy-pasted ones.
Write a tools/workflow LinkedIn post on the one CLAUDE.md pattern that stopped agents from going off-script: the WORKSPACE block at the top of every prompt.
