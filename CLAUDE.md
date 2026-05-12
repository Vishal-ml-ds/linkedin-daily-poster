# linkedin-daily-poster — Rules

## Project

- **Name:** linkedin-daily-poster
- **Objective:** Generate one LinkedIn post draft per day in Vishal's voice. DRAFT-ONLY by default. Manual review + manual publish.
- **Status:** Active

---

## Cardinal rule

**Never auto-publish to LinkedIn.** The default cron writes drafts to `runs/drafts/` and uploads them as a CI artifact. Publishing requires the explicit `--publish` flag on the CLI, AND a LinkedIn access token in the environment. Even with the flag, only the FIRST draft of a multi-draft run gets published.

If a future change touches the publish flow, that change MUST be opt-in, NOT default-on.

---

## Architecture

```
day-of-year picks topic from topics/topics.md
        |
        v
Euri (gpt-4o) generates post in Vishal's voice (system prompt in tools/daily_linkedin.py)
        |
        v
DRAFT  ----> runs/drafts/YYYY-MM-DD.md           (default — git-ignored)
        |
        v   (only if --publish AND LINKEDIN_* env set)
PUBLISH ---> POST api.linkedin.com/rest/posts
```

---

## Voice source of truth

Voice rules live in `C:\Users\visha\personal\aiwithvishal-brand\voice\` (PRIVATE repo).
Mirrored into the system prompt of `tools/daily_linkedin.py` (`VISHAL_SYSTEM_PROMPT`).

If voice rules change in the brand repo, re-sync the system prompt manually. Do NOT make this an auto-import — the prompt is content, not config, and we want it diff-reviewable in the public repo.

---

## File structure

```
linkedin-daily-poster/
├── CLAUDE.md                    # this file
├── README.md                    # public-facing
├── .env.example                 # required keys
├── requirements.txt
├── topics/
│   └── topics.md                # one prompt per line, rotates by day-of-year
├── tools/
│   └── daily_linkedin.py        # the only tool
├── runs/
│   └── drafts/                  # YYYY-MM-DD.md drafts (git-ignored)
└── .github/
    └── workflows/
        └── daily-linkedin.yml   # daily cron, DRAFT mode
```

---

## Tech

| Layer | Choice |
|---|---|
| Runtime | Python 3.12 |
| LLM | Euri (gpt-4o) — 200K tokens/day free |
| LinkedIn | REST API v2 (`api.linkedin.com/rest/posts`, version `202603`) |
| Schedule | GitHub Actions cron (`30 1 * * *` UTC = 07:00 IST) |
| Storage | Local markdown in `runs/drafts/` |

---

## Inherited rules

Vishal's global rules apply (`~/.claude/rules/`):
- `00-global-architect`, `45-environment-config`, `70-security`, `99-response-style`.

Specifically:
- No hardcoded secrets — all keys come from `.env` (local) or repo secrets (CI).
- Validate env at startup, fail fast with a clear message.
- No swallowed exceptions on the publish path — if a LinkedIn call fails, exit non-zero.
- No mock data in drafts — if Euri is unreachable, fail loudly. Don't ship fake content.
