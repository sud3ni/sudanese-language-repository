

##  نظرة عامة | Overview

يهدف مستودع **Sudanese Language Repository** إلى توثيق المفردات والتعابير والأمثال والمواقف اليومية في **اللهجة السودانية** وتحويلها إلى بيانات منظمة وقابلة لإعادة الاستخدام في تدريب وتقييم نماذج الذكاء الاصطناعي العربية.

الرصيد الحالي يجمع بين **المفردات والعبارات السودانية المستقلة** التي تعكس روح الكلام والمواقف الواقعية، وبين **الصيغ السياقية الموسّعة** التي تخدم تنويع أنماط الفهم والاستخدام في مهام الضبط الدقيق (`Supervised Fine-Tuning`).

---

##  إحصاءات المجموعة | Dataset Summary

| المؤشر / Metric | العدد / Count | النسبة أو الدور / Role |
| :--- | :---: | :--- |
| **إجمالي السجلات الفريدة (`Unique SFT Samples`)** | **20,487** | جميع العينات الفريدة بعد التطبيع وإزالة التكرار |
| **المفردات الأساسية المستقلة (`Core Independent Entries`)** | **3,032** | مفردات وأمثال وتعابير مستقلة دون لواحق سياقية |
| **الصيغ السياقية الموسّعة (`Contextual Variants`)** | **17,455** | توظيفات سياقية لتوسيع التغطية الاستعمالية |
| **مجموعة التدريب (`data/processed/sft_train.jsonl`)** | **18,439** | 90% من إجمالي العينات (`seed=42`) |
| **مجموعة التحقق (`data/processed/sft_val.jsonl`)** | **2,048** | 10% من إجمالي العينات (`seed=42`) |

---

##  هيكلية المشروع | Repository Architecture

```text
sudanese-language-repository/
├── data/
│   ├── public/
│   │   └── community_words.jsonl    # القاموس العام للمفردات والأمثال والتعابير (JSONL)
│   └── processed/
│       ├── sft_train.jsonl          # مجموعة التدريب الجاهزة (18,439 عينة)
│       └── sft_val.jsonl            # مجموعة التحقق الجاهزة (2,048 عينة)
├── scripts/
│   └── prepare_sft.py               # خط أنابيب التنظيف والفرز وتوليد أزواج SFT المتنوعة
└── README.md

  بنية البيانات | Data Schema
1. السجل الخام في data/public/community_words.jsonl
كل سطر يمثل كيان JSON مستقلاً بترميز UTF-8:
{
  "id": "slr-core-00001",
  "term": "جَابَ الخَبَر",
  "meaning": "نقل المعلومة أو النبأ بدقة وسرعة",
  "usage": "عند الإشادة بمن يوافيك بأخبار دقيقة أو مستجدات",
  "topic": "مواقف يومية",
  "module": "lexicon",
  "region": "sudan_general",
  "example": "فلان جاب الخبر اليقين قبل ما يبدأ الاجتماع."
}

2. السجل المُجهَّز في sft_train.jsonl وsft_val.jsonl
يولّد السكربت لكل مدخل صياغة سؤال وجواب متنوعة بناءً على بصمة المدخل، ويوفر الحقول جاهزة للتدريب الموجه (SFT) والمحادثات:
{
  "id": "slr-core-00001",
  "term": "جَابَ الخَبَر",
  "topic": "مواقف يومية",
  "is_derived": false,
  "instruction": "ما معنى الكلمة أو العبارة السودانية «جَابَ الخَبَر»؟ وكيف تُستخدم في الكلام؟",
  "output": "معنى «جَابَ الخَبَر» في اللهجة السودانية: نقل المعلومة أو النبأ بدقة وسرعة.\nموضع الاستخدام: عند الإشادة بمن يوافيك بأخبار دقيقة أو مستجدات.\nمثال سوداني: «فلان جاب الخبر اليقين قبل ما يبدأ الاجتماع.».",
  "messages": [
    {
      "role": "user",
      "content": "ما معنى الكلمة أو العبارة السودانية «جَابَ الخَبَر»؟ وكيف تُستخدم في الكلام؟"
    },
    {
      "role": "assistant",
      "content": "معنى «جَابَ الخَبَر» في اللهجة السودانية: نقل المعلومة أو النبأ بدقة وسرعة.\nموضع الاستخدام: عند الإشادة بمن يوافيك بأخبار دقيقة أو مستجدات.\nمثال سوداني: «فلان جاب الخبر اليقين قبل ما يبدأ الاجتماع.»."
    }
  ]
}

  منهجية التجهيز وإعادة الإنتاج | Curation & Reproducibility
لتوليد ملفات التدريب والتحقق من الصفر وضمان تطابق النتائج:
git clone [https://github.com/sudan-ai-lab/sudanese-language-repository.git](https://github.com/sudan-ai-lab/sudanese-language-repository.git)
cd sudanese-language-repository
python3 scripts/prepare_sft.py

ما الذي ينفّذه scripts/prepare_sft.py؟
 * تطبيع وإزالة التكرار: يوحّد المسافات وحالة الأحرف ويمنع تكرار المدخلات عبر ملفات data/public/*.jsonl.
 * تصنيف نوع المدخل (is_derived): يميّز بين المفردات الأساسية المستقلة (false) والصيغ السياقية الموسّعة (true) لتمكين الباحثين من التحكم في تركيبة التدريب أو تحليلها.
 * تنويع القوالب الحوارية: يوزّع المدخلات على 4 أنماط أسئلة مختلفة لتقليل الاعتماد على صيغة سؤال واحدة.
 * تقسيم ثابت (Train / Val): يقسّم البيانات بنسبة 90% للتدريب و10% للتحقق باستخدام بذرة عشوائية ثابتة (random.Random(42)).
  استخدام البيانات في Python | Quick Usage Example
import json
from pathlib import Path

train_path = Path("data/processed/sft_train.jsonl")
samples = [json.loads(line) for line in train_path.read_text(encoding="utf-8").splitlines() if line.strip()]

core_samples = [s for s in samples if not s.get("is_derived")]
print(f"Total train samples: {len(samples)} | Core independent train samples: {len(core_samples)}")
print("Sample prompt:", samples[0]["instruction"])
print("Sample response:\n", samples[0]["output"])

 بطاقة البيانات واعتبارات الجودة | Dataset Card & Quality Notes
 * اللغة واللهجة: العربية — اللهجة السودانية (مع شروح وأمثلة واضحة ومفهومة).
 * الاستخدام المقصود: الضبط الدقيق لنماذج اللغة (LoRA / QLoRA / Full SFT)، وبناء المعاجم الحاسوبية، ودراسات اللهجات العربية.
 * ملاحظات الجودة والشفافية: تتضمن المجموعة صيغاً سياقية موسّعة إلى جانب المفردات الأساسية المستقلة؛ يُنصح الباحثون عند تدريب النماذج أو إجراء التقييمات بمراقبة التوازن بين السجلات المستقلة والصيغ الموسّعة وتوسيع الأمثلة الحوارية الطبيعية باستمرار.
 * المساهمة والتطوير: نرحب بالمساهمات التي تضيف مفردات وأمثالاً وجُملاً سودانية أصيلة أو تحسّن جودة التوثيق والأمثلة.
🏷️ الكلمات المفتاحية | Topics
sudanese-arabic sudanese-dialect arabic-nlp sft-dataset instruction-tuning low-resource-languages lora-finetuning llm
MD
git add README.md && 
git commit -m "Upgrade README to a structured bilingual dataset card" && 
git push origin main && 
git status -sb
