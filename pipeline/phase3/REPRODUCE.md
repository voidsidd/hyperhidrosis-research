# Reproduce

Independent reproduction instructions. No hidden temporary paths. No internet
required for the core analyses; all inputs are published values in the scripts
and `parameters/*.json`.

## Environment

```bash
conda env create -f pipeline/phase3/environment.yml
conda activate pph-shared-gain
# or: python -m pip install -r pipeline/phase3/requirements.txt
```

Python 3.12. The core analyses need NumPy, SciPy, Matplotlib. PDF needs
ReportLab. QA needs pypdf/pypdfium2/Pillow. SKAT template needs R + `SKAT`
(separate, not run).

## Core analyses

```bash
cd pipeline/phase3
python phase3_transfer.py
python phase3_decomposition.py
python phase3_gwas_power.py
python phase3_therapeutic.py
python phase3_pk.py
python check_enrichment.py
python check_effect_table.py
python check_carrier_freq.py
python check_e58_rank4.py
# unified + validation + sensitivity
python unified_model.py
python model_comparison.py
python model_selection.py
python e58_identifiability.py
python window_sensitivity.py
python window_psa.py
python model_evidence.py
python design_eig.py
python gwas_power_sensitivity.py
python thermal_review_search.py
python thermal_review_candidates.py
```

Each writes a JSON next to itself. **Machine-readable results** are committed.

## Figures

```bash
cd pipeline/phase3
python make_paper_figures.py   # fig1-4
python make_fig5_window.py     # fig5
```

## Manuscript PDF

```bash
python pipeline/make_pdf_from_md.py \
  --src 84-pph-shared-gain-paper.md \
  --out PPH_Shared_Gain_Preprint.pdf \
  --title "Drive versus gain: an identifiability problem in primary palmar hyperhidrosis"
```

## QA + automated tests

```bash
cd pipeline/phase3
python -m unittest discover -s tests -v
python qa_manuscript.py
python qa_pdf.py
python count_ledger.py
python audit_text.py
python audit_manuscript_consistency.py
python consistency_sweep.py
python md_hygiene.py
python audit_references.py     # needs internet (PubMed)
```

## Claim-to-script mapping

See `pipeline/phase3/CLAIM_TO_SCRIPT.md`. The claim ledger
(`83-claim-ledger.md`) is the human-readable map; `CLAIM_TO_SCRIPT.md` maps
each numeric claim to its script/JSON/parameter file.

## Data

All inputs are published values quoted verbatim in the scripts and in
`parameters/*.json`.

## Bibliographic source verification (optional, needs internet)

`fetch_iwase.py`, `fetch_refs.py`, `fetch_bib.py`, `fetch_authors.py`,
`verify_scn10a_counts.py`, `verify_refs.py`.
