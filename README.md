# pre-task-brief

A skill for AI agents (Hermes, Claude Code, and similar) that sends a short brief **before** every execution task:

- ⏱️ **Estimated time**, computed from your agent's real past runs (not a guess).
- 🧠 **Model and reasoning effort** chosen for the task, with a recommendation to raise them when the task is hard.
- ✋ **You can override** from chat ("raise the model", "raise the effort", "keep it"). If you don't answer within 60 seconds, the agent continues.
- 🔘 **Quick-reply format**: one short question, the recommended choice first, and the last choice is always "Other (type your answer)".

## Install
Copy this folder into your agent's skills directory (for Hermes: `skills/<category>/pre-task-brief/`). Claude Code: put `SKILL.md` in `.claude/skills/pre-task-brief/`.

## Time tracker
```
python scripts/eta.py log "build-feature" 840
python scripts/eta.py estimate "build-feature"
```
History is stored in `~/.pre-task-brief/history.jsonl` (override with `PRE_TASK_BRIEF_LOG`). Stdlib only, no dependencies.

## License
MIT
