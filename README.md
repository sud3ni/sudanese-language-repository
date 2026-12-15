# Sudanese Language Repository (SLR)

[![SLR CI](https://github.com/sudan-ai-lab/sudanese-language-repository/actions/workflows/ci.yml/badge.svg)](https://github.com/sudan-ai-lab/sudanese-language-repository/actions/workflows/ci.yml)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC_BY--SA_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
[![Language: Sudanese Arabic (apd)](https://img.shields.io/badge/ISO_639--3-apd-007229.svg)](https://iso639-3.sil.org/code/apd)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](https://www.python.org/)

مستودع بيانات مفتوح المصدر وأدوات معالجة وبحث وتصدير للغة العربية السودانية (`apd`)، مصمم للعمل بكفاءة عالية بالاعتماد على مكتبة Python القياسية فقط دون تبعيات ثقيلة، مما يتيح تشغيله بسهولة على الخوادم وأجهزة الهاتف (Termux) وبيئات التكامل المستمر.

---

## المميزات الأساسية

* **تطبيع وتنظيف النصوص السودانية:** إزالة التشكيل والتطويل وتوحيد أشكال الألف والتاء المربوطة مع منع التكرار تلقائياً.
* **تقسيم معياري للبيانات العامة:** فصل السجلات العامة (`access_tier: public`) حسب الوحدة اللغوية (`lexicon`، `corpus`) بصيغة JSONL.
* **بحث وخادم API محلي خفيف:** واجهة سطر أوامر وخادم HTTP مدمج للبحث الفوري في السجلات دون أي حزم خارجية.
* **جاهزية قواعد البيانات:** توليد عبارات `INSERT ... ON CONFLICT DO UPDATE` متوافقة مع مخطط PostgreSQL.

---

## هيكل المستودع

```text
sudanese-language-repository/
├── .github/workflows/ci.yml   # أتمتة اختبارات الوحدة عبر GitHub Actions
├── data/
│   └── public/                # السجلات العامة المقسمة (lexicon.jsonl, corpus.jsonl)
├── schemas/
│   └── schema.sql             # مخطط جداول PostgreSQL
├── scripts/
│   ├── process_entries.py     # التطبيع والتحقق وإزالة التكرار
│   ├── stats_entries.py       # إحصاءات السجلات حسب الوحدة واللهجة
│   ├── export_public_splits.py# تصدير السجلات العامة حسب الوحدة
│   ├── query_entries.py       # البحث من الطرفية وخادم HTTP المحلي
│   └── import_to_postgres.py  # توليد عبارات SQL Upsert
└── tests/
    ├── test_process_entries.py
    └── test_slr_tools.py

بنية السجل (JSONL Schema)
يُخزَّن كل مدخل في سطر JSON مستقل وفق البنية التالية:
{
  "id": "slr-lex-0002",
  "module": "lexicon",
  "raw_text": "حَبَّابَك عَشَرَة",
  "normalized_text": "حبابك عشره",
  "translation_text": "You are warmly welcome",
  "language_code": "apd",
  "dialect_label": "sudanese_arabic",
  "region_label": "central_sudan",
  "access_tier": "public",
  "source_id": "slr-seed-02",
  "license": "CC-BY-SA-4.0",
  "verification_status": "community_reviewed"
}

التشغيل السريع
1. استنساخ المستودع
git clone [https://github.com/sudan-ai-lab/sudanese-language-repository.git](https://github.com/sudan-ai-lab/sudanese-language-repository.git)
cd sudanese-language-repository

2. معالجة البيانات وتصدير الوحدات العامة
python3 scripts/process_entries.py --input data/raw_entries.jsonl --output data/processed_entries.jsonl
python3 scripts/stats_entries.py --input data/processed_entries.jsonl
python3 scripts/export_public_splits.py --input data/processed_entries.jsonl --output-dir data/public

3. البحث في السجلات وتشغيل الخادم المحلي
# بحث مباشر عبر سطر الأوامر
python3 scripts/query_entries.py --q "حبابك"

# تصفية حسب الوحدة
python3 scripts/query_entries.py --module lexicon --limit 10

# تشغيل خادم HTTP محلي (/health و /entries)
python3 scripts/query_entries.py --serve --host 127.0.0.1 --port 8000

4. توليد ملف SQL لقاعدة بيانات PostgreSQL
PYTHONPATH=. python3 scripts/import_to_postgres.py --data-dir data/public --output data/upsert_entries.sql

5. تشغيل اختبارات الوحدة
PYTHONPATH=. python3 -m unittest discover -s tests -v

كيفية المساهمة (Contributing)
نرحب بمساهمات الباحثين والمتحدثين باللهجات السودانية لإثراء المستودع:
 * أنشئ فرعاً جديداً (git checkout -b feat/add-entries).
 * أضف السجلات الجديدة بصيغة JSONL مع الالتزام بالحقول الإلزامية (id، module، raw_text، language_code، access_tier، source_id، license).
 * شغّل سكربت المعالجة والتصدير للتأكد من خلو البيانات من التكرار والأخطاء.
 * تأكد من نجاح جميع الاختبارات عبر PYTHONPATH=. python3 -m unittest discover -s tests -v.
 * افتح Pull Request يوضح مصدر البيانات واللهجة المضافة.
الاستشهاد الأكاديمي (Citation)
@misc{sudanese_language_repository_2026,
  author       = {Sudan AI Lab},
  title        = {Sudanese Language Repository (SLR): Open Corpus and Lexicon Tools for Sudanese Arabic},
  year         = {2026},
  publisher    = {GitHub},
  url          = {[https://github.com/sudan-ai-lab/sudanese-language-repository](https://github.com/sudan-ai-lab/sudanese-language-repository)}
}

الترخيص
البيانات العامة في هذا المستودع منشورة تحت رخصة CC-BY-SA-4.0 ما لم يُذكر خلاف ذلك داخل السجل.
