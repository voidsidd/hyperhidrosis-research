# Drive versus gain

Supplementary material and analysis code for the paper *Drive versus gain: an
identifiability problem in primary palmar hyperhidrosis* by Siddarth D Murthy
(independent researcher, 2026).

The repository holds the manuscript and its PDF, the supporting notes, every
script that produces a number in the paper, the computed JSON outputs, the six
figures and the automated checks. There are no wet-lab data: every number is
quoted from a published source or computed here.

## The paper in brief

Primary palmar hyperhidrosis (PPH) is excessive sweating of the palms. The usual
explanation is an amplified emotional command acting on normal glands. The
founding microneurography study also reported an excessive response to heat, and
that is hard to square with a command-only account.

The paper makes that tension precise:

- The two available contrasts (mental stress, heating) give a stress ratio of
  7.06 and a thermal ratio of 3.70.
- Two equations with three unknowns identify only the product of drive and gain.
  Setting the thermal drive to normal (`t = 1`) gives a shared neural gain of
  3.70 and a command excess of 1.91, but that split is an assumption, not a
  measurement.
- The NaV1.8 transfer exponent is bounded, not identified: 0.57 to 0.91 from
  acute block, 1.269 at the chronic knockout anchor.
- A static shared-gain block has an admissible window of about 8 points
  (`f = 0.717` to `0.798`), but propagating the ratio uncertainty gives a
  non-empty window in only 84% of draws under the SD reading and 66% under the
  SEM reading. The window can close.
- The paper ends with a 2x2x2 stress/thermal x drug x genotype experiment, its
  power and its falsifiers.

What it does not claim: a cure, a proven mechanism, a universal role for
SCN10A, or a validated target. The formal limits are stated in the paper and
tracked in the claim ledger.

## Read the paper

| File | What it is |
|---|---|
| `PPH_Shared_Gain_Preprint.pdf` | the paper: 17 pages, 6 figures, 6 tables, 33 references |
| `84-pph-shared-gain-paper.md` | manuscript source (Markdown, rendered by `pipeline/make_pdf_from_md.py`) |

## Supporting documents

| File | What it is |
|---|---|
| `82-formal-spine.md` | model, definitions, propositions and the identifiability proofs |
| `83-claim-ledger.md` | every substantive claim with its status (established, single study, computed, hypothesis, retracted) and source |
| `86-thermal-sudomotor-evidence-review.md` | structured evidence map of thermal and thermoregulatory sudomotor studies in PPH |
| `87-window-psa-and-model-evidence.md` | window sensitivity analysis, Bayes factors for the two contrasts, design information comparison |
| `79-e58-suzetrigine-protocol.md` | protocol for the proposed E58 experiment, plus the E59 letter |
| `85-preprint-and-submission-metadata.md` | preprint and journal submission record |
| `CITATION.cff` | citation metadata |
| `MANIFEST.sha256` | SHA-256 checksum of every file in the release |

## Repository layout

```
.
├── 79, 82, 83, 84, 85, 86, 87   documents described above
├── PPH_Shared_Gain_Preprint.pdf
├── figures/
│   ├── fig1_model.png           two-drive model and decomposition
│   ├── fig2_nav18.png           NaV1.8 transfer and mouse anchors
│   ├── fig3_gwas.png           common-SNP power vs hypothetical burden
│   ├── fig4_delivery.png       permeability barrier and ductal hypothesis
│   ├── fig5_therapeutic.png    window, use-dependence, uncertainty
│   └── fig6_design.png         experiment design and information
└── pipeline/
    ├── make_pdf_from_md.py     Markdown to PDF renderer
    └── phase3/                analyses, figures, audits, tests, parameters
```

## Quick start

Python 3.12. The analyses need NumPy, SciPy and Matplotlib; the PDF needs
ReportLab; the QA scripts need pypdf, pypdfium2 and Pillow.

```powershell
python -m pip install -r pipeline/phase3/requirements.txt
cd pipeline/phase3
python phase3_decomposition.py        # writes phase3_decomposition_results.json
python -m unittest discover -s tests -v
```

Each script is independent and writes a JSON file next to itself.

## What each analysis does

### Model and identifiability

| Script | Purpose | Output |
|---|---|---|
| `phase3_transfer.py` | NaV1.8 transfer exponent from knockout, knock-in and acute block | `phase3_transfer_results.json` |
| `beta_uncertainty.py` | exponent with measurement error propagated | `beta_uncertainty_results.json` |
| `phase3_decomposition.py` | two-drive decomposition, Fieller intervals, bootstrap | `phase3_decomposition_results.json` |
| `unified_model.py` | central, sympathetic, neuroeffector and glandular layers | `unified_model_results.json` |
| `model_comparison.py` | M1 to M4 fit, structural rank and falsification table | `model_comparison_results.json` |
| `model_selection.py` | AIC/BIC and nested likelihood-ratio comparisons | `model_selection_results.json` |
| `e58_identifiability.py` | rank of the 2x2x2 design and synthetic recovery | `e58_identifiability_results.json` |
| `check_e58_rank4.py` | independent check of the rank-4 statement | printed |
| `design_eig.py` | expected information of the observational, lean 2x2 and full 2x2x2 designs | `design_eig_results.json` |

### NaV1.8 and pharmacology

| Script | Purpose | Output |
|---|---|---|
| `phase3_pk.py` | free parent exposure and IC50 multiples | `phase3_pk_results.json` |
| `verify_suzetrigine_state.py` | use-dependence state from the source record | printed |
| `check_effect_table.py` | output reduction at 50 and 90 percent block | printed |

### Genetics and power

| Script | Purpose | Output |
|---|---|---|
| `phase3_gwas_power.py` | burden and common-SNP power at MVP-comparable size | `phase3_gwas_power_results.json` |
| `gwas_power_sensitivity.py` | power across q, OR, ancestry and effect-direction mixture | `gwas_power_sensitivity_results.json` |
| `audit_gwas_power.py` | single-variant vs tag vs burden, and tagging feasibility | printed |
| `check_carrier_freq.py` | 82/1,304 carrier arithmetic | printed |
| `check_enrichment.py` | SCN10A carrier enrichment | printed |
| `skat_skato.R` | SKAT/SKAT-O template (needs R and exome data; not run) | |

### Delivery and therapy

| Script | Purpose | Output |
|---|---|---|
| `pe_sensitivity.py` | ductal Peclet number and its sensitivity | `pe_sensitivity_results.json` |
| `phase3_therapeutic.py` | absolute window and use-dependence | `phase3_therapeutic_results.json` |
| `window_sensitivity.py` | window under alternative sweat/SSNA ratios | `window_sensitivity_results.json` |
| `window_psa.py` | window PSA over printed-ratio uncertainty | `window_psa_results.json` |

### Evidence and Bayes factors

| Script | Purpose | Output |
|---|---|---|
| `thermal_review_search.py` | five PubMed queries, saved records | `thermal_review_search.json` |
| `thermal_review_candidates.py` | ranked candidate screening for note 86 | `thermal_review_candidates.json` |
| `model_evidence.py` | JZS Bayes factors for the two contrasts | `model_evidence_results.json` |

### Figures

| Script | Writes |
|---|---|
| `make_paper_figures.py` | `figures/fig1_model.png` to `fig4_delivery.png` |
| `make_fig5_window.py` | `figures/fig5_therapeutic.png` |
| `make_fig6_design.py` | `figures/fig6_design.png` |

### Audits and QA

| Script | Checks |
|---|---|
| `qa_manuscript.py` | citations, reference range, figure and table mentions |
| `qa_pdf.py` | page count, images, required sections, encoding |
| `audit_text.py` | backticks, bold, doubled words, duplicate sentences, figure links |
| `audit_manuscript_consistency.py` | abstract numbers against the body, headline invariants, table completeness |
| `audit_references.py` | every reference against PubMed by PMID (needs internet) |
| `consistency_sweep.py` | cross-references, table and figure order, stale strings, abstract length |
| `md_hygiene.py` | Markdown defects in every text deliverable |
| `count_ledger.py` | ledger rows by status |
| `scan_old_claims.py` | old claims or numbers that may have survived an edit |
| `render_pdf_pages.py` | page images for visual inspection |

### Bibliographic helpers (need internet)

`fetch_iwase.py`, `fetch_refs.py`, `fetch_bib.py`, `fetch_authors.py`,
`fetch_thermal_refs.py` and `verify_refs.py` retrieve and check source records.

## Data and parameters

All inputs are published values quoted in the scripts, or machine-readable files
in `pipeline/phase3/parameters/`:

| File | Contents |
|---|---|
| `iwase1997.json` | Iwase 1997 group means and dispersions |
| `nav18.json` | NaV1.8 current, mouse sweat and drug values |
| `gwas.json` | case and control counts, carrier frequency |
| `spec.json` | depth and floor of the therapeutic specification |
| `suzetrigine.json` | exposure and potency inputs |
| `unified.json` | unified-model parameters |

## Tests

```powershell
cd pipeline/phase3
python -m unittest discover -s tests -v
```

13 tests cover the decomposition, transfer arithmetic, GWAS power, PK, Peclet
number, window arithmetic, unified model, carrier-frequency correction and the
proposed experiment's power.

## Rebuild the PDF

From the repository root:

```powershell
python pipeline/make_pdf_from_md.py `
  --src 84-pph-shared-gain-paper.md `
  --out PPH_Shared_Gain_Preprint.pdf `
  --title "Drive versus gain: an identifiability problem in primary palmar hyperhidrosis"
```

## What has been checked

- 33 references verified against PubMed by PMID.
- 13 automated tests pass.
- The claim ledger covers 84 claims, including the retracted ones.
- The manuscript consistency and text audits pass with no encoding defects.
- `MANIFEST.sha256` matches every file in the release.

What is open: no independent external audit, no wet-lab validation, and no DOI
yet (it will be added when the repository is archived).

## Contributing and contact

The project is a single-author research release. Corrections are welcome as
issues or pull requests. Siddarth D Murthy, msiddarthd@gmail.com, ORCID
0009-0009-5190-0774.

## License

Manuscript, figures and notes: CC BY 4.0 (`LICENSE-CC-BY.txt`). Code: MIT
(`LICENSE-MIT.txt`).
