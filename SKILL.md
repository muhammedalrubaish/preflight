---
name: pre-task-brief
description: Use before any execution task. Shows ETA, model, effort; user can override.
version: 1.0.0
license: MIT
---

# Pre-Task Brief

Before starting any real execution task (code, design, research, multi-step work), send the user a short brief, wait up to 60 seconds for an override, then run.

## When to Use
- The request needs tools or more than a quick answer: build, edit, debug, research, documents, multi-step work.
- Skip it for chat, one-line answers and trivial lookups.

## Step 1: Estimate time from real history
- Never guess. Run `python scripts/eta.py estimate "<task kind>"` to get the typical range from past runs (median and min-max).
- If there is no history for that kind, say so: "no history yet, first run will be measured".
- After the task ends run `python scripts/eta.py log "<task kind>" <seconds>` so the next estimate is closer.

## Step 2: Pick model and reasoning effort
Choose the lightest setting that can do the job:
- Light (chat, status, small edits): fast model, low effort.
- Medium (normal features, research): default model, medium effort.
- Heavy (architecture, hard debugging, long documents): strongest model, high effort.
If the task needs more than the current setting, recommend raising it and give the reason in one line.

## Step 3: Send the brief (own message, then choices)
Write the full brief as normal text first:

```
📋 المهمة: <one line>
⏱️ الوقت المتوقع: <range from history>
🧠 النموذج: <model> | التفكير: <effort>
💡 ملاحظة: <only if you recommend raising model/effort, with the reason>
⏳ أكمل تلقائياً بعد دقيقة إذا ما رديت.
```

Then ask ONE short question with the quick-reply format below.

## Quick-reply format (always use this for questions)
1. Write the question as one short line.
2. Offer 2-3 concrete choices. Put the recommended one FIRST and mark it "(Recommended)".
3. The LAST choice is always `غير ذلك (اكتب الإجابة)` so the user can type a custom answer.
Example choices: `نفّذ كما هو ✅ (Recommended)` / `ارفع النموذج` / `ارفع التفكير` / `غير ذلك (اكتب الإجابة)`.

## Step 4: Apply the answer
- No answer within 60 seconds: continue with the briefed settings (do not stop or ask again).
- "raise model" or "raise effort": switch to the stronger setting for this task and say so.
- "keep it" or "lower": use the lighter setting.
- Free-text answer: follow it as given.
- Do not wait if the user already stated model/effort or said "just do it".

## Step 5: Report
When finished, add one line with the measured time next to the estimate: `⏱️ الفعلي: <x> | المتوقع: <range>`. Flag it if the real time was clearly outside the range.

## Portability
Works with any agent that can send a message, ask a choice question and run a Python script (Hermes, Claude Code, others). Adapt only the way model/effort are switched in that agent.
