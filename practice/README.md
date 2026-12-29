# LFS162 DevOps and SRE — SLIs, error budgets and burn-rate alerting

## English

**Course:** Linux Foundation LFS162: Introduction to DevOps and SRE (completed 29 December 2026).

**What was built:** The SRE maths from the course as a small library: SLI from request counts, SLO check, remaining error budget, burn rate and an alert rule that pages when the budget burns more than twice the sustainable rate. Plus a postmortem template.

**How to run it:**
```bash
python3 -m unittest -v
```

**What was tested:** 6 unit tests covering SLO pass/fail, budget exhaustion, burn rate and alerting. All passing.

## العربية

**الكورس:** Linux Foundation LFS162: Introduction to DevOps and SRE (خلص ٢٩ ديسمبر ٢٠٢٦).

**اللي اتبني:** حسابات SRE من الكورس كمكتبة صغيرة: SLI من عدد الطلبات، فحص SLO، المتبقي من ميزانية الخطأ، معدل الحرق، وقاعدة تنبيه بتضرب لما الحرق يعدي ضعف المعدل المستدام. مع قالب postmortem.

**طريقة التشغيل:**
```bash
شغّل python3 -m unittest -v
```

**اللي اتجرب:** ٦ اختبارات: نجاح/فشل SLO، نفاد الميزانية، معدل الحرق، والتنبيه. كلها ناجحة.
