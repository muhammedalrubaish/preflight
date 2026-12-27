# preflight

🌐 **العربية** · [English](README.md)

مهارة لوكلاء الذكاء الاصطناعي (Hermes وClaude Code وغيرهم) ترسل لك ملخصاً قصيراً **قبل** كل مهمة تنفيذ:

- ⏱️ **الوقت المتوقع**، محسوب من مهام الوكيل السابقة الفعلية وليس تخميناً.
- 🧠 **النموذج وقوة التفكير** المناسبين للمهمة، مع اقتراح رفعهما إذا كانت المهمة صعبة.
- ✋ **تقدر تعدّل** من الشات: «ارفع النموذج» أو «ارفع التفكير» أو «خلّه كذا». وإذا ما رديت خلال 60 ثانية يكمل الوكيل.
- 🔘 **صيغة الردود السريعة**: سؤال قصير، والخيار المقترح أولاً، وآخر خيار دائماً «غير ذلك (اكتب الإجابة)».

## كيف تستخدمه: Fork ثم تثبيت

1. افتح صفحة المستودع واضغط **Fork** (أعلى اليمين) ثم **Create fork**.
2. انسخ نسختك:
   ```
   git clone https://github.com/<اسم-المستخدم>/preflight.git
   ```
3. ضعه في مجلد المهارات عند وكيلك:
   - Hermes: `skills/<التصنيف>/preflight/`
   - Claude Code: `.claude/skills/preflight/` (المطلوب فقط ملف `SKILL.md`)
4. ابدأ جلسة جديدة. بيرسل الوكيل الملخص قبل كل مهمة تنفيذ.

للحصول على التحديثات استخدم **Sync fork** من صفحة نسختك.

## متتبع الوقت
```
python scripts/eta.py log "build-feature" 840
python scripts/eta.py estimate "build-feature"
```
يُحفظ السجل في `~/.pre-task-brief/history.jsonl` (غيّره بالمتغير `PRE_TASK_BRIEF_LOG`). بدون أي مكتبات خارجية.

## الرخصة
MIT

---

<div align="center" dir="rtl">

**preflight** · صُنع بواسطة **محمد الربيش**

[X](https://x.com/m_alrubaish) · [لينكدإن](https://www.linkedin.com/in/muhammedalrubaish) · [GitHub](https://github.com/muhammedalrubaish)

</div>
