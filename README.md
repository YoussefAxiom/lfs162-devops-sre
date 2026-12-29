# LFS162 — DevOps and Site Reliability Engineering, with the arithmetic that matters

The badge record for **LFS162: Introduction to DevOps and Site Reliability Engineering** (The Linux Foundation, 29 December 2026), plus the one piece of the course that is worth writing code for: an error-budget and burn-rate calculator that runs on a real file and exits non-zero when the budget is gone.

**Badge (Credly):** https://www.credly.com/badges/916b9ad0-f69f-4e9d-8901-caab2377c9a1

| | |
| --- | --- |
| Issuer | The Linux Foundation |
| Issued to | Youssef Ahmed |
| Issued on | 29 December 2026 |
| Earning criteria | Score a 70% passing grade on the final exam |
| Skills on the badge | DevOps · Site Reliability Engineering · Kubernetes · Infrastructure as Code · CI/CD · Observability |

## Run it

```bash
python3 src/slo.py                       # SLO 99.9% over 30 days, on data/requests.csv
python3 src/slo.py --target 99.5         # a looser SLO on the same data
python3 -m unittest discover -s tests    # 9 tests
```

Real output on the shipped 28-day file:

```
SLO 99.9% over 30 days, measured on 28 days of data
requests 616519  failures 677  success 99.890%
allowed failures 616.5  spent 677  remaining -60.5 (-9.8%)
burn rate 1.10x  -> watch - the budget runs out inside the window
```

Exit code `1` when the budget is exhausted, `0` when it is not, so the script can sit in a pipeline the way a real SLO check does.

## What the code actually does

- **Budget:** `requests x (100 - target) / 100` is the number of failures the SLO allows; the script subtracts what was spent and says how much is left, in failures and in percent.
- **Burn rate:** observed failure rate divided by the allowed failure rate. `1.0` means the budget lasts exactly the window; the bands are healthy (`<1`), watch (`1-2`), page (`2-10`), stop releases (`>=10`).
- **Two planted bad days** in the data (a 2% deploy and a 1.2% partial outage) are what push the month past the SLO, and a test asserts that the shipped file really does miss it, so the example cannot quietly become a happy path.

## What this project taught

- An SLO is a subtraction, not a slogan: allowed failures minus spent failures is a number, and it can be negative.
- Burn rate is the part people skip. The month here ends at 99.890% against a 99.9% target, which sounds like "nearly fine" and is actually "the budget is gone".
- The same data tells a different story at a different target: the script takes `--target` because the SLO is a decision, not a property of the traffic.

---

# LFS162 — ديفوبس وهندسة موثوقية الأنظمة، مع الحساب اللي بيفرق

سجل بادج **LFS162: Introduction to DevOps and Site Reliability Engineering** من The Linux Foundation بتاريخ ٢٩ ديسمبر ٢٠٢٦، ومعه الجزء الوحيد من الكورس اللي يستاهل كود: حاسبة ميزانية الخطأ ومعدل الحرق، بتشتغل على ملف حقيقي وبترجع كود خروج غير صفري لما الميزانية تخلص.

**البادج على Credly:** https://www.credly.com/badges/916b9ad0-f69f-4e9d-8901-caab2377c9a1

| | |
| --- | --- |
| الجهة | The Linux Foundation |
| صادر إلى | Youssef Ahmed |
| تاريخ الإصدار | ٢٩ ديسمبر ٢٠٢٦ |
| شرط الحصول | ٧٠٪ في الامتحان النهائي |
| المهارات | DevOps · Site Reliability Engineering · Kubernetes · Infrastructure as Code · CI/CD · Observability |

## التشغيل

```bash
python3 src/slo.py
python3 src/slo.py --target 99.5
python3 -m unittest discover -s tests    # ٩ اختبارات
```

## الكود بيعمل إيه فعلًا

- **الميزانية:** `الطلبات × (١٠٠ − الهدف) / ١٠٠` هي عدد الأخطاء المسموح بها، والسكربت بيطرح المستهلك ويقول الباقي بالأرقام والنسبة.
- **معدل الحرق:** نسبة الأخطاء الملاحظة ÷ النسبة المسموح بها. `1.0` معناها الميزانية تكفي المدة بالظبط، والنطاقات: سليم (`<1`)، مراقبة (`1-2`)، نداء (`2-10`)، وقف الإصدارات (`>=10`).
- **يومين سيئين مزروعين** في البيانات (نشر بنسبة ٢٪ وعطل جزئي ١.٢٪) هما اللي بيخلوا الشهر يتجاوز الـSLO، وفيه اختبار بيتأكد إن الملف المرفق فعلًا بيخسر الـSLO، فالـREADME مايتحولش لمسار كله نجاح بالغلط.

## اتعلمت إيه

- الـSLO عملية طرح مش شعار: المسموح ناقص المستهلك = رقم، والرقم ده ممكن يبقى سالب.
- معدل الحرق هو الجزء اللي الناس بتسيبه. الشهر هنا بينتهي بـ99.890% مقابل هدف 99.9%، وده شكله "قريب جدًا" وهو فعليًا "الميزانية خلصت".
- نفس البيانات بتحكي قصة مختلفة على هدف مختلف: السكربت بياخد `--target` لأن الـSLO قرار مش خاصية في الترافيك.

## Interview question

**An error budget is 0.1% of a month. Why is that a better alarm than a latency threshold?**

Because it is a statement about what the user loses, not about what one machine did. A latency threshold fires on a single slow request; an error budget burns only when the failure rate exceeds what the SLO allows, and the burn rate says how fast you are spending it. That is what turns "the graph looks bad" into "at this rate the budget is gone in four days", which is a decision.

## Interview question: what is the difference between an SLI, an SLO and an SLA?

An **SLI** is the measurement - the fraction of requests served in under 300 ms over the last 28 days. An **SLO** is the target for that measurement - 99.9% of requests, over that window - and it is an internal promise used to decide when to stop shipping. An **SLA** is a contract with a customer that names a consequence, usually money back, when the target is missed. The order matters: you instrument an SLI, you argue about the SLO with your own team, and you sign an SLA only when you can afford the consequence. `src/slo.py` computes the first two and the error budget that follows from them.
