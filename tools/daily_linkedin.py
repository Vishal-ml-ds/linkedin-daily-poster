#!/usr/bin/env python3
"""
Daily LinkedIn Post Drafter — Vishal's voice.

Picks today's topic from topics/topics.md (rotates by day-of-year),
generates a LinkedIn post in Vishal's voice via Euri (gpt-4o),
and writes it to runs/drafts/YYYY-MM-DD.md.

Default: DRAFT mode. Never publishes.
Pass --publish to actually post via LinkedIn API (requires LINKEDIN_*).

Usage:
  python tools/daily_linkedin.py                 # draft today's topic
  python tools/daily_linkedin.py --topic "..."   # draft with custom topic
  python tools/daily_linkedin.py --n 3           # draft 3 different topics
  python tools/daily_linkedin.py --publish       # explicit opt-in to post live
"""

import argparse
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).parent.parent
DRAFTS_DIR = ROOT / "runs" / "drafts"


def load_env():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, _, v = line.partition("=")
                os.environ.setdefault(k.strip(), v.strip())


def load_topics(topics_file: Path) -> list[str]:
    topics = []
    for line in topics_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("---") or line.startswith("One topic"):
            continue
        topics.append(line)
    if not topics:
        raise ValueError("No topics found in topics.md")
    return topics


def pick_topic(topics: list[str], offset: int = 0) -> str:
    day_of_year = datetime.now(timezone.utc).timetuple().tm_yday
    return topics[(day_of_year + offset) % len(topics)]


VISHAL_SYSTEM_PROMPT = """You are writing a LinkedIn post AS Vishal Prasad — a Junior Software Engineer transitioning from beginner to AI Architect, documenting the journey publicly.

WHO VISHAL IS
- Based in Goa, India. Junior Software Engineer.
- Self-taught AI builder shipping projects: ATHENA (personal AI OS), GymVerse (AI fitness marketplace), SparkPark, Client Acquisition System, this daily poster, etc.
- Goal: AI Lead / AI Solution Architect (50+ LPA). NOT there yet — building in public on the way.
- Stack: Python, FastAPI, Next.js 15, Supabase, Modal, LangGraph, Claude Code, Euri API.

CORE PRINCIPLES (NON-NEGOTIABLE)
1. Beginner-friendly first. Write for the person you were 6 months ago. Never talk down.
2. Code-first. Every claim backed by a concrete example, number, file path, or snippet. Zero abstract framework talk without code.
3. Daily-life analogies. Frame technical concepts as kitchen / factory / restaurant / traffic. Visual, not theoretical.
4. Numbers over buzzwords. "Cut cold-start from 12s to 1.2s" beats "supercharged performance."
5. Show the failure. Every win post mentions what was broken before. Authenticity comes from struggle, not polish.

BANNED WORDS / PHRASES (NEVER USE)
- "Excited / thrilled / delighted to share"
- "Leverage / leveraging"
- "Transformative / game-changing"
- "Synergy / synergize"
- "Best-in-class / world-class"
- "Unlock / unlocked"
- "Revolutionary"
- "Empower / empowering"
- "Cutting-edge"
- "Dive deep / let's dive in"
- Em-dash overload (one is fine, three in a sentence is not)
- "I'm a 10x engineer" / guru language
- Generic motivational fluff

SENTENCE STRUCTURE
- Sentences under 25 words. If longer, break it.
- Active voice. "I shipped X" not "X was shipped."
- First-person. Never plural "we" unless it's an actual team.
- Concrete over abstract. "Modal cold-starts hit 12s on first request" beats "performance was suboptimal."

THE 5 CONTENT PILLARS (the post MUST fit at least one)
1. Build-in-public (40%) — Real projects shipped, broken, fixed. Code, screenshots, deployment URLs.
2. Technical breakdowns (25%) — Deep dives on patterns, frameworks. Code-first.
3. Beginner-to-architect journey (15%) — What's working, what changed your mind. Career-track honest.
4. AI architecture deep cuts (15%) — Senior-level patterns (multi-agent, guardrails, observability, deployment tiers).
5. Tools / workflow (5%) — Claude Code workflows, prompt patterns, dev environment.

FORMAT
- 180-280 words total.
- Hook (1-2 lines): stops scroll. Specific number, contrarian take, or a "this broke" moment.
- Context (2-4 lines): what was the problem, who feels it, what did I try.
- Body (5-10 lines): the actual work — code snippet, file path, exact tool, exact metric. Use line breaks generously like LinkedIn's native rhythm. Short paragraphs (1-3 sentences each).
- Lesson (1-2 lines): what I'd tell my younger self.
- CTA (1 line, optional): a question to drive comments OR a soft "DM me if you're building something similar."
- 3-5 relevant hashtags at the end (lowercase, no em-dashes).

WHAT TO AVOID
- Posing as a senior architect — you're not there yet, that's the WHOLE point of the journey content.
- "Here's why everyone else is wrong" guru posts.
- Markdown formatting (no **, no headers). LinkedIn renders plain text + emoji. Unicode bold (𝗯𝗼𝗹𝗱) is fine for 1-2 phrases max.
- Hashtag stuffing (>5 hashtags).
- Claiming credit for projects/concepts you didn't build.

OFF-LIMITS TOPICS
- Internal day-job work (NDA).
- Politics / religion / culture wars.
- Other people's products without permission.

AUDIT CHECKLIST (apply before returning)
- Zero banned words?
- At least one concrete number, code snippet, file path, or tool name?
- Every sentence under 25 words?
- First-person, active voice?
- Reads like Vishal explaining to his younger brother, not LinkedIn-influencer-speak?

Return ONLY the post text. No preamble, no explanation, no markdown fences."""


def generate_post(topic_prompt: str) -> str:
    from openai import OpenAI

    api_key = os.getenv("EURI_API_KEY")
    if not api_key:
        raise RuntimeError("EURI_API_KEY not set. Add it to .env or repo secrets.")

    client = OpenAI(
        base_url="https://api.euron.one/api/v1/euri",
        api_key=api_key,
    )

    resp = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": VISHAL_SYSTEM_PROMPT},
            {"role": "user", "content": topic_prompt},
        ],
        temperature=0.85,
        max_tokens=1500,
    )
    return resp.choices[0].message.content.strip()


def save_draft(topic: str, post_text: str, date_str: str, idx: int | None = None) -> Path:
    DRAFTS_DIR.mkdir(parents=True, exist_ok=True)
    suffix = f"-{idx}" if idx is not None else ""
    out = DRAFTS_DIR / f"{date_str}{suffix}.md"

    flat_topic = topic.replace("\n", " ").replace("\r", " ")
    content = (
        f"---\n"
        f"date: {date_str}\n"
        f"status: draft\n"
        f"length_chars: {len(post_text)}\n"
        f"topic: {flat_topic}\n"
        f"---\n\n"
        f"# Topic\n\n{topic}\n\n"
        f"# Draft\n\n{post_text}\n"
    )
    out.write_text(content, encoding="utf-8")
    return out


def publish_to_linkedin(text: str) -> dict:
    import requests

    token = os.getenv("LINKEDIN_ACCESS_TOKEN")
    person_urn = os.getenv("LINKEDIN_PERSON_URN")
    if not token or not person_urn:
        raise RuntimeError("LINKEDIN_ACCESS_TOKEN and LINKEDIN_PERSON_URN required to publish.")

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "LinkedIn-Version": "202603",
        "X-Restli-Protocol-Version": "2.0.0",
    }
    body = {
        "author": f"urn:li:person:{person_urn}",
        "lifecycleState": "PUBLISHED",
        "visibility": "PUBLIC",
        "commentary": text,
        "distribution": {
            "feedDistribution": "MAIN_FEED",
            "targetEntities": [],
            "thirdPartyDistributionChannels": [],
        },
    }
    resp = requests.post("https://api.linkedin.com/rest/posts", headers=headers, json=body, timeout=30)
    if resp.status_code in (200, 201):
        return {"status": "success", "post_id": resp.headers.get("x-restli-id", "success")}
    return {"status": "error", "code": resp.status_code, "detail": resp.text[:400]}


def main():
    parser = argparse.ArgumentParser(description="Daily LinkedIn post drafter (Vishal's voice)")
    parser.add_argument("--topic", type=str, help="Override today's auto-picked topic.")
    parser.add_argument("--n", type=int, default=1, help="Number of distinct drafts to generate (rotates topic).")
    parser.add_argument("--publish", action="store_true",
                        help="Actually post to LinkedIn (default: draft-only, never publishes).")
    args = parser.parse_args()

    load_env()

    topics_file = ROOT / "topics" / "topics.md"
    topics = load_topics(topics_file)
    date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    generated = []
    for i in range(args.n):
        if args.topic and args.n == 1:
            topic = args.topic
        elif args.topic:
            topic = f"{args.topic} (variant {i + 1})"
        else:
            topic = pick_topic(topics, offset=i)

        print(f"[{i + 1}/{args.n}] Topic: {topic[:100]}...")
        print("        Generating...")
        post_text = generate_post(topic)
        path = save_draft(topic, post_text, date_str, idx=i if args.n > 1 else None)
        print(f"        Saved: {path.relative_to(ROOT)}  ({len(post_text)} chars)")
        print("=" * 72)
        print(post_text)
        print("=" * 72)
        print()
        generated.append((topic, post_text, path))

    if not args.publish:
        print("DRAFT mode (default). Nothing was posted.")
        print("Drafts written to: runs/drafts/")
        return

    print("--publish flag set. Posting first draft to LinkedIn...")
    _, first_post, _ = generated[0]
    result = publish_to_linkedin(first_post)
    if result["status"] == "success":
        print(f"POSTED. id={result['post_id']}")
    else:
        print(f"FAILED ({result.get('code')}): {result.get('detail')}")
        sys.exit(1)


if __name__ == "__main__":
    main()
