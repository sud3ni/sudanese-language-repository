# Sudanese Language Repository (SLR)

Open-source Sudanese Arabic (`ISO 639-3: apd`) lexicon and corpus repository maintained under **CC-BY-SA-4.0**. Designed for reproducible data pipelines, regional dialect tagging, PostgreSQL exports, CSV training/analysis exports, search, and automated testing.

## Dataset Overview (`data/public/`)

The current clean public dataset contains **1,025 records** across five JSONL files:

| File | Records |
| --- | ---: |
| `public/corpus.jsonl` | 500 |
| `public/lexicon.jsonl` | 500 |
| `public/seed_entries.jsonl` | 18 |
| `public/cultural_knowledge.jsonl` | 4 |
| `public/translation.jsonl` | 3 |
| **Total Public Records** | **1,025** |

### Distribution by Module (`module`)

| Module | Records |
| --- | ---: |
| `lexicon` | 508 |
| `corpus` | 503 |
| `cultural_knowledge` | 8 |
| `translation` | 6 |

### Distribution by Region (`region_label`)

| Region | Records |
| --- | ---: |
| `sudan_general` | 180 |
| `central_sudan` | 147 |
| `northern_sudan` | 142 |
| `gezira` | 140 |
| `eastern_sudan` | 139 |
| `kordofan` | 139 |
| `darfur` | 138 |

## Repository Structure

* `data/public/`: Clean public `JSONL` datasets ready for research and downstream applications.
* `data/benchmarks/`: Isolated benchmark and stress-test batches excluded from the clean public dataset.
* `data/upsert_entries.sql`: Generated PostgreSQL `UPSERT` statements for database ingestion.
* `data/slr_public_dataset.csv`: UTF-8 (`utf-8-sig`) CSV export of `data/public/` for spreadsheets, Pandas, and ML workflows.
* `scripts/run_pipeline.py`: Automated ingestion, normalization, public split, and SQL generation pipeline.
* `scripts/export_to_csv.py`: Exports `JSONL` files under `data/public/` into a single CSV dataset.
* `tests/`: Unit tests for pipeline, export, and repository utilities.

## Usage

### Run Pipeline & Export CSV

```bash
PYTHONPATH=. python3 scripts/run_pipeline.py
PYTHONPATH=. python3 scripts/export_to_csv.py --public-dir data/public --output data/slr_public_dataset.csv

Run Unit Tests
PYTHONPATH=. python3 -m unittest discover -s tests -v

License
All dataset records and repository contributions are licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC-BY-SA-4.0) unless noted otherwise. See LICENSE.
