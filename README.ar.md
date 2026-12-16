# Sudanese Language Repository (`sudan-ai-lab/sudanese-language-repository`)

مستودع مفتوح المصدر لبناء وتوثيق وتجهيز بيانات **اللهجة السودانية** لأبحاث معالجة اللغات الطبيعية (NLP) والضبط الدقيق لنماذج اللغة الكبيرة (**SFT — Supervised Fine-Tuning**).

An open-source lexical and conversational dataset repository for **Sudanese Arabic**, structured and preprocessed for NLP research and Large Language Model **Supervised Fine-Tuning (SFT)**.

---

## إحصاءات البيانات الحالية | Dataset Statistics

| المؤشر / Metric | القيمة / Value | الوصف / Description |
| :--- | :---: | :--- |
| **إجمالي السجلات الفريدة (`Unique Records`)** | **20,487** | إجمالي المدخلات الفريدة بعد التطبيع وإزالة التكرار |
| **المفردات الأساسية المستقلة (`Core Entries`)** | **3,032** | مفردات وأمثال وتعابير سودانية مستقلة دون لواحق سياقية |
| **الصيغ السياقية الموسّعة (`Contextual Expansions`)** | **17,455** | صيغ توظيف سياقية لتعزيز فهم السياقات المتعددة |
| **مجموعة التدريب (`sft_train.jsonl`)** | **18,439** | 90% من العينات الفريدة بصيغة المحادثات والتعليمات |
| **مجموعة التحقق (`sft_val.jsonl`)** | **2,048** | 10% من العينات الفريدة لتقييم أداء النموذج |

---

##  هيكلية المستودع | Repository Structure

```text
sudanese-language-repository/
├── data/
│   ├── public/
│   │   └── community_words.jsonl    # القاموس العام للمفردات والأمثال والتعابير السودانية
│   └── processed/
│       ├── sft_train.jsonl          # بيانات التدريب الجاهزة (18,439 عينة)
│       └── sft_val.jsonl            # بيانات التحقق الجاهزة (2,048 عينة)
├── scripts/
│   └── prepare_sft.py               # سكربت التطبيع وإزالة التكرار وتوليد أزواج SFT
└── README.md

 بنية السجل | Data Schema
1. البيانات الخام (data/public/community_words.jsonl)
يُخزَّن كل مدخل في سطر JSON مستقل بالحقول التالية:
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

2. بيانات التدريب الجاهزة (data/processed/sft_train.jsonl & sft_val.jsonl)
يولّد سكربت التجهيز 4 أنماط متنوعة من الأسئلة والأجوبة لكل مدخل، ويحفظها بصيغتي instruction/output وmessages المتوافقة مع أطر التدريب الحديثة (مثل Hugging Face TRL وPEFT/LoRA):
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

 طريقة تجهيز البيانات | How to Build SFT Splits
لتشغيل خط أنابيب التطبيع وإزالة التكرار وتوليد ملفي التدريب والتحقق (90% / 10% ببذرة ثابتة seed=42):
git clone [https://github.com/sudan-ai-lab/sudanese-language-repository.git](https://github.com/sudan-ai-lab/sudanese-language-repository.git)
cd sudanese-language-repository
python3 scripts/prepare_sft.py

يقوم scripts/prepare_sft.py تلقائياً بما يلي:
 * قراءة جميع ملفات .jsonl داخل مجلد data/public/.
 * تطبيع النصوص وإزالة أي تكرارات بناءً على حقل term.
 * تصنيف السجلات إلى مفردات أساسية مستقلة (Core) وصيغ سياقية موسّعة (Derived) عبر حقل is_derived.
 * توليد أزواج أسئلة وأجوبة متنوعة بصيغتي instruction/output وmessages.
 * تقسيم البيانات عشوائياً ببذرة ثابتة (seed=42) إلى sft_train.jsonl (90%) وsft_val.jsonl (10%).
مثال سريع للتحميل في Python | Quick Load in Python
import json

with open("data/processed/sft_train.jsonl", "r", encoding="utf-8") as f:
    train_data = [json.loads(line) for line in f if line.strip()]

print(f"Loaded {len(train_data)} Sudanese SFT training samples.")
print(train_data[0]["messages"])

 الكلمات المفتاحية | Topics & Keywords
sudanese-arabic · sudanese-dialect · arabic-nlp · sft-dataset · instruction-tuning · low-resource-languages · lora-finetuning · llm-dataset
MD
git add README.md && 
git commit -m "Add comprehensive bilingual README and dataset card" && 
git push origin main && 
git status -sb
