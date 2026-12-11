# Contributing

Thanks for improving Hackathon Project Factory.

1. Fork the repo and create a branch: `feat/<short-name>`, `fix/<short-name>`, or `docs/<short-name>`.
2. Edit canonical skills only in `.agents/skills/`, then run `python scripts/sync_skills.py` to mirror them into `.cursor/skills/` and `.claude/skills/`.
3. Run `python scripts/validate_factory.py` — it must pass.
4. Keep prompts copy-paste ready, tool names correct (Google Antigravity, Cursor, Claude Code), and claims verifiable. Link official docs for version-sensitive instructions.
5. Open a pull request describing the problem, change, and how you validated it.

Please do not add prompts that encourage fabricating metrics, bypassing hackathon rules, or committing secrets.
