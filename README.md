<div align="center">

# preflight

**العربية** ⬇️ · **English** ⬇️⬇️

</div>

<div dir="rtl">

## العربية

مهارة لوكلاء الذكاء الاصطناعي (Hermes وClaude Code وغيرهم) ترسل لك ملخصاً قصيراً **قبل** كل مهمة تنفيذ:

- ⏱️ **الوقت المتوقع**، محسوب من مهام الوكيل السابقة الفعلية وليس تخميناً.
- 🧠 **النموذج وقوة التفكير** المناسبين للمهمة، مع اقتراح رفعهما إذا كانت المهمة صعبة.
- ✋ **تقدر تعدّل** من الشات: «ارفع النموذج» أو «ارفع التفكير» أو «خلّه كذا». وإذا ما رديت خلال 60 ثانية يكمل الوكيل.
- 🔘 **صيغة الردود السريعة**: سؤال قصير، والخيار المقترح أولاً، وآخر خيار دائماً «غير ذلك (اكتب الإجابة)».

### كيف تستخدمه

1. افتح صفحة المستودع واضغط **Fork** (أعلى اليمين) ثم **Create fork**.
2. انسخ نسختك على جهازك.
3. ضعه في مجلد المهارات عند وكيلك:
   - Hermes: مجلد المهارات، داخل مجلد باسم `preflight`
   - Claude Code: المجلد `.claude/skills/preflight/` (المطلوب فقط ملف `SKILL.md`)
4. ابدأ جلسة جديدة. بيرسل الوكيل الملخص قبل كل مهمة تنفيذ.

للحصول على التحديثات استخدم **Sync fork** من صفحة نسختك.

### متتبع الوقت

</div>

```
python scripts/eta.py log "build-feature" 840
python scripts/eta.py estimate "build-feature"
```

<div dir="rtl">

يُحفظ السجل في `~/.pre-task-brief/history.jsonl` (غيّره بالمتغير `PRE_TASK_BRIEF_LOG`). بدون أي مكتبات خارجية.

### الرخصة

MIT

---

**preflight** · صُنع بواسطة **محمد الربيش**

[X](https://x.com/m_alrubaish) · [لينكدإن](https://www.linkedin.com/in/muhammedalrubaish) · [GitHub](https://github.com/muhammedalrubaish)

</div>

---

## English

A skill for AI agents (Hermes, Claude Code, and similar) that sends a short brief **before** every execution task:

- ⏱️ **Estimated time**, computed from your agent's real past runs (not a guess).
- 🧠 **Model and reasoning effort** chosen for the task, with a recommendation to raise them when the task is hard.
- ✋ **You can override** from chat ("raise the model", "raise the effort", "keep it"). If you don't answer within 60 seconds, the agent continues.
- 🔘 **Quick-reply format**: one short question, the recommended choice first, and the last choice is always "Other (type your answer)".

### Get it: Fork and install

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

### Time tracker
```
python scripts/eta.py log "build-feature" 840
python scripts/eta.py estimate "build-feature"
```
History is stored in `~/.pre-task-brief/history.jsonl` (override with `PRE_TASK_BRIEF_LOG`). Stdlib only, no dependencies.

### License
MIT

---

<div align="center">

**preflight** · Made by **Mohammed Alrubaish**

[X](https://x.com/m_alrubaish) · [LinkedIn](https://www.linkedin.com/in/muhammedalrubaish) · [GitHub](https://github.com/muhammedalrubaish)

</div>
