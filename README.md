# preflight

🌐 [العربية](README.ar.md) · **English**

A skill for AI agents (Hermes, Claude Code, and similar) that sends a short brief **before** every execution task:

- ⏱️ **Estimated time**, computed from your agent's real past runs (not a guess).
- 🧠 **Model and reasoning effort** chosen for the task, with a recommendation to raise them when the task is hard.
- ✋ **You can override** from chat ("raise the model", "raise the effort", "keep it"). If you don't answer within 60 seconds, the agent continues.
- 🔘 **Quick-reply format**: one short question, the recommended choice first, and the last choice is always "Other (type your answer)".

## Get it: Fork and install

1. Open the repo page and press **Fork** (top right), then **Create fork**.
2. Clone your fork:
   ```
   git clone https://github.com/<your-username>/preflight.git
   ```
3. Copy it into your agent's skills folder:
   - Hermes: `skills/<category>/preflight/`
   - Claude Code: `.claude/skills/preflight/` (only `SKILL.md` is required)
4. Start a new session. The agent will now send the brief before each execution task.

To get future updates, use **Sync fork** on your fork's page.

## Time tracker
```
python scripts/eta.py log "build-feature" 840
python scripts/eta.py estimate "build-feature"
```
History is stored in `~/.pre-task-brief/history.jsonl` (override with `PRE_TASK_BRIEF_LOG`). Stdlib only, no dependencies.

## License
MIT

---

<div align="center">

**preflight** · Made by **Mohammed Alrubaish**

[X](https://x.com/m_alrubaish) · [LinkedIn](https://www.linkedin.com/in/muhammedalrubaish) · [GitHub](https://github.com/muhammedalrubaish)

</div>
