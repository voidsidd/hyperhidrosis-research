# Drive versus gain — supplementary material

This repository accompanies the manuscript

> Siddarth D Murthy. **Drive versus gain: an identifiability problem in primary
> palmar hyperhidrosis.**

It contains the manuscript source, the rendered preprint, the formal spine, the
claim ledger, the six main-text figures, all Phase 3 analysis code and JSON
outputs, and the two computational supplements. No wet-lab data are included.
Metadata for the preprint and journal submission is in
`85-preprint-and-submission-metadata.md`.

## Contents

| Path | Purpose |
|---|---|
| `84-pph-shared-gain-paper.md` | manuscript source of truth |
| `PPH_Shared_Gain_Preprint.pdf` | rendered preprint |
| `82-formal-spine.md` | definitions, equations, identifiability proofs, specification |
| `83-claim-ledger.md` | status of every substantive claim; retraction register retained |
| `86-thermal-sudomotor-evidence-review.md` | structured thermal and thermoregulatory sudomotor evidence map |
| `87-window-psa-and-model-evidence.md` | window PSA and Bayes-factor supplement |
| `figures/` | main-text figures 1–6 |
| `pipeline/phase3/*.py` | analysis, figure, bibliographic and QA scripts |
| `pipeline/phase3/*.json` | computed outputs |
| `pipeline/phase3/parameters/*.json` | machine-readable parameter files |
| `pipeline/phase3/tests/` | automated tests |
| `pipeline/phase3/environment.yml`, `requirements.txt` | clean environment |
| `pipeline/phase3/REPRODUCE.md` | independent reproduction |
| `pipeline/phase3/CLAIM_TO_SCRIPT.md` | claim-to-script mapping |
| `pipeline/phase3/skat_skato.R` | SKAT/SKAT-O sensitivity template |
| `pipeline/make_pdf_from_md.py` | markdown-to-PDF renderer |
| `79-e58-suzetrigine-protocol.md` | decisive experiment protocol and E59 letter |

## Environment

Python 3.12 is recommended. From this directory:

```powershell
python -m pip install -r pipeline/phase3/requirements.txt
```

The core analyses need only NumPy, SciPy and Matplotlib. PDF generation needs
ReportLab. `pypdf` and `pypdfium2` are used only for QA and page rendering.

## Reproduce the computations

Run each script independently; every script writes a JSON next to itself.

```powershell
cd pipeline/phase3
python phase3_transfer.py
python phase3_decomposition.py
python phase3_gwas_power.py
python gwas_power_sensitivity.py
python phase3_therapeutic.py
python window_psa.py
python model_evidence.py
python phase3_pk.py
python check_enrichment.py
python check_effect_table.py
python beta_uncertainty.py
python pe_sensitivity.py
python e58_power.py
python e58_identifiability.py
python thermal_review_search.py
python thermal_review_candidates.py
python audit_manuscript_consistency.py
python audit_references.py
python audit_text.py
```

Outputs include:

- `phase3_transfer_results.json` — transfer exponent identifiability
- `phase3_decomposition_results.json` — stress/thermal decomposition
- `phase3_gwas_power_results.json`, `gwas_power_sensitivity_results.json` — burden and common-SNP power
- `phase3_therapeutic_results.json` — absolute window and use-dependence
- `window_psa_results.json` — propagated window uncertainty
- `model_evidence_results.json` — JZS Bayes factors
- `phase3_pk_results.json` — free exposure and IC50 multiples
- `beta_uncertainty_results.json`, `pe_sensitivity_results.json`,
  `e58_power_results.json`, `e58_identifiability_results.json` — propagated
  exponent error, ductal Péclet sensitivity, and practical power of the
  proposed experiment
- `thermal_review_search.json`, `thermal_review_candidates.json` — search record
  and ranked screening for supplement 86
- `audit_manuscript_consistency.json`, `reference_audit_results.json`,
  `text_audit_results.json` — automated manuscript checks

## Reproduce the figures

```powershell
cd pipeline/phase3
python make_paper_figures.py   # writes figures/fig1_model.png to fig4_delivery.png
python make_fig5_window.py     # writes figures/fig5_therapeutic.png
```

## Rebuild the PDF

From the release root:

```powershell
python pipeline/make_pdf_from_md.py `
  --src 84-pph-shared-gain-paper.md `
  --out PPH_Shared_Gain_Preprint.pdf `
  --title "Drive versus gain: an identifiability problem in primary palmar hyperhidrosis"
```

## QA

```powershell
cd pipeline/phase3
python qa_manuscript.py   # citations, cross-references, forbidden phrases
python qa_pdf.py          # page count, images, required sections
python render_pdf_pages.py
python -m pytest tests -q
```

## Audit trail

- The formal spine supersedes the implicit model in earlier drafts.
- The claim ledger records 84 claims. Latest round: independent thermal evidence
  map; window PSA and Bayes factors; carrier frequency 82/1,304 = 6.29%
  arithmetic vs source-printed 6.8%; ± meaning not stated in the Iwase
  abstract; measurement layer SSNA ≠ sweat; φ_E/φ_T kept separate; burden vs
  common-tag vs single-variant separated; NaV1.8 exponent measurement-error
  envelope; ductal Péclet sensitivity; E58 practical power; model-comparison
  synthetic validation; SKAT/SKAT-O template. Recompute counts with
  `python pipeline/phase3/count_ledger.py`.
- The retraction register remains in the claim ledger as an audit record. It is
  not reproduced in the manuscript.
- Earlier manuscript drafts are intentionally not included in the public
  release, so that the corrected source is unambiguous.

## License

- Manuscript, figures and supporting notes: Creative Commons Attribution 4.0
  International (CC BY 4.0).
- Analysis and rendering code: MIT License.

## Archive

The repository is published at https://github.com/voidsidd/hyperhidrosis-research.
Archive it in Zenodo or an institutional repository to obtain a DOI, and add the
DOI to the manuscript before submission.
