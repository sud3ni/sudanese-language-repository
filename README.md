# Sudanese Language Repository (SLR)
**An Open Infrastructure for Sudanese Language Intelligence**

[العربية](README.ar.md) | **English**

---

## Overview
The **Sudanese Language Repository (SLR)**, initiated by **Sudan AI Lab**, is an open, structured research and engineering infrastructure dedicated to documenting, preserving, and digitizing all languages and dialects spoken across Sudan. SLR provides standardized datasets, linguistic schemas, processing pipelines, and evaluation benchmarks for researchers, developers, and AI systems.

## Core Modules
* **`modules/lexicon`**: Sudanese Lexicon (vocabulary, idioms, proverbs, morphological roots).
* **`modules/corpus`**: Sudanese Text Corpus (raw and normalized text collections).
* **`modules/dialect_atlas`**: Sudanese Dialect Atlas (regional and social linguistic variations).
* **`modules/speech`**: Sudanese Speech (transcribed audio datasets and acoustic resources).
* **`modules/semantics`**: Sudanese Semantics (contextual meanings, pragmatics, cultural nuances).
* **`modules/translation`**: Sudanese Translation (parallel corpora across Sudanese varieties, MSA, and English).
* **`modules/cultural_knowledge`**: Sudanese Cultural Knowledge (oral heritage, folklore, local terminology).
* **`modules/nlp`**: Sudanese NLP (tokenizers, normalizers, POS taggers, and baseline models).
* **`modules/ai_datasets`**: Sudanese AI Datasets (curated training and fine-tuning splits).
* **`modules/benchmarks`**: Sudanese Benchmarks (standardized evaluation suites for LLMs and speech models).

## Repository Architecture
```text
sudanese-language-repository/
├── api/          # FastAPI endpoints for data access and ingestion
├── data/         # Data storage partitioned by access tier (public, restricted, private)
├── docs/         # Technical documentation, annotation guidelines, and research notes
├── modules/      # The 10 core linguistic and AI modules
├── schemas/      # JSON Schemas and PostgreSQL DDL definitions
├── scripts/      # Cleaning, normalization, deduplication, and validation pipelines
└── tests/        # Automated unit and data-integrity tests

Data Governance & Ethics
​SLR enforces strict ethical and scientific standards outlined in DATA_POLICY.md:
​1. Informed Consent & Privacy: Personal recordings or identifiable data are never published without explicit consent.
​2. Data Provenance: Every record tracks its source, license, dialect/language tag, and access tier (public, restricted, private).
​3. Raw vs. Normalized Separation: Original orthography is strictly preserved alongside normalized representations.
​4. Scientific Rigor: Dialect and regional classifications require documented metadata and peer review.
​Contributing
​We welcome contributions from native speakers, linguists, and engineers. Please read CONTRIBUTING.md and CODE_OF_CONDUCT.md before submitting pull requests or data contributions.
​Licensing
​Source Code & Scripts: Licensed under the Apache License 2.0.
​Public Datasets & Documentation: Licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0).
