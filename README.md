# Governed AI Data Pipeline

A portfolio project showing how data is catalogued, quality-checked,
protected and documented before it is used by an AI model.

All data is synthetic. No real personal data is used.

## Progress

- [x] Week 1: synthetic data, profiling and data catalogue
- [x] Week 2: automated quality rules, cleaning, before/after comparison
- [ ] Week 3: PII detection and masking (in progress)
- [ ] Week 4: lineage and access policies
- [ ] Week 5: DPIA, datasheet and framework mapping
- [ ] Week 6: Streamlit dashboard

## Data quality results

| Stage | Quality score |
|-------|---------------|
| Before cleaning | 62% |
| After cleaning | 100% |

Rules failed before cleaning: blank emails, duplicate candidate IDs and impossible birth dates.

Rejected records were quarantined for review, not deleted. The score reaches 100% because cleaning fixes the same problems the rules test for, so the real value is the repeatable process and the audit trail, not the number.

Full rule-by-rule results are in the `quality/` folder.

| Dimension    | Rule                                | Before   | After   |
|:-------------|:------------------------------------|:---------|:--------|
| Completeness | Email is not blank                  | Fail     | Pass    |
| Completeness | Name is not blank                   | Pass     | Pass    |
| Completeness | Postcode is not blank               | Pass     | Pass    |
| Uniqueness   | Candidate ID is unique              | Fail     | Pass    |
| Validity     | Email format is valid               | Pass     | Pass    |
| Validity     | Postcode format is valid            | Pass     | Pass    |
| Validity     | Birth year is between 1950 and 2008 | Fail     | Pass    |
| Volume       | Row count is between 900 and 1100   | Pass     | Pass    |


## How to run

1. Install the packages: `pip install -r requirements.txt`
2. Download the language model: `python -m spacy download en_core_web_lg`
3. Run the notebooks in the `notebooks/` folder in numeric order (01, 02, 03 ...).
4. Run the whole pipeline with one command: `python run_pipeline.py`

## Project structure

- `catalogue/`: dataset catalogue (owners, classification, retention) and its validation script
- `notebooks/`: data generation, profiling, quality checks, cleaning and comparison
- `quality/`: quality reports before and after cleaning
- `docs/`: documentation