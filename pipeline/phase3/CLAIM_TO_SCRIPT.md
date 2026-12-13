# Claim-to-script mapping

Every numeric claim in `84-pph-shared-gain-paper.md` should map to a source
and/or a script. Status is in `83-claim-ledger.md`. This file is the explicit
machine-readable map for reproducible verification.

## Physiological decomposition

| Claim | Value | Script / JSON | Params |
|---|---|---|---|
| Resting 1.44× | 36.5/25.3 | `phase3_decomposition.py`, `parameters/iwase1997.json` | — |
| Stress ratio 7.06 | 1003.3/142.2 | `phase3_decomposition.py`, `fetch_iwase.py` | `iwase1997.json` |
| Thermal ratio 3.70 | 290.0/78.3 | `phase3_decomposition.py`, `fetch_iwase.py` | `iwase1997.json` |
| Fieller CI stress 0.72–39.36 (printed=SEM) / 3.91–12.31 (printed=SD) | `phase3_decomposition_results.json` | `phase3_decomposition.py` | ± type not stated; s=±/√n if SD; s=± if SEM |
| Fieller CI thermal 1.52–10.92 (printed=SEM) / 2.56–5.50 (printed=SD) | `phase3_decomposition_results.json` | `phase3_decomposition.py` | ± type not stated; thermal excludes 1 both |
| g_n=3.70, c=1.91 (t=1) | `phase3_decomposition_results.json` | `phase3_decomposition.py` | `t=1` |
| g_n CI=Fieller R_t | `g_bootstrap_95ci` | `phase3_decomposition.py` | — |
| gain share 68% (6–99.9) | `fraction_of_total_amplification...` | `phase3_decomposition.py` | share, not CI |
| g=c at t=1.39 | `phase3_decomposition_results` + `82-formal-spine` | `phase3_decomposition.py` | conditional |
| absolute-increment ratios 10.18 / 5.34 (percent ratios × resting ratio 1.44; c unchanged) | `phase3_decomposition_results.json` | `phase3_decomposition.py` | baseline-normalisation sensitivity |
| `g_s=g_n·λ·K·κ` | `unified_model_results.json` | `unified_model.py`, `parameters/unified.json` | — |
| SSNA≠sweat | — | `82-formal-spine`, `84`, `model_comparison.py` | — |
| independent thermal direction (single-unit, EDA, thermoregulatory sweat, exercise sweat) | 4 heterogeneous studies; no palmar thermal SSNA ratio | `thermal_review_search.py`, `thermal_review_candidates.py`; note 86 | PMIDs 18989617, 20639380, 758384, 33230876 |

## NaV1.8 transfer

| Claim | Value | Script / JSON | Params |
|---|---|---|---|
| current ratio 2.038 | 106/52 | `phase3_transfer.py`, `parameters/nav18.json` | — |
| output ratio 1.496 | KI | `phase3_transfer.py` | — |
| φ_chronic=0.3375 → β=1.269 | `phase3_transfer_results.json` | `phase3_transfer.py` | `KO_REDUCTION` |
| β=0.566 at φ=1 | `phase3_transfer_results.json` | `phase3_transfer.py`, `check_effect_table.py` | — |
| φ_acute≥0.543 (complete) / ≥0.843 (90% block) | `phi_min...` | `phase3_transfer.py` | — |
| 0.57≤β≤0.91 (0.543≤φ≤1) | `beta_table` | `phase3_transfer.py` | model-conditional |
| measurement-error envelope: β(φ=1) 0.29–1.05; β(φ=0.543) 0.49–1.65; β(φ_chronic) 0.71–2.27; φ_min 0.41–0.67 | `beta_uncertainty_results.json` | `beta_uncertainty.py` | printed ± as SEM; overlaps across anchors |
| 50% block ~32.5% invariant | `check_effect_table.py` | `check_effect_table.py` | — |
| 90% block 61–73% | `check_effect_table.py` | `check_effect_table.py` | — |
| φ_E vs φ_T separate; φ_E=φ_T required | — | `unified_model.py`, `82`, `84` | untested |

## SCN10A genetics

| Claim | Value | Script / JSON | Params |
|---|---|---|---|
| 6/32 vs 82/1304 | 18.8% vs 6.29% arithmetic (source 6.8%) | `check_enrichment.py`, `check_carrier_freq.py`, `parameters/nav18.json` | — |
| Fisher p=0.0155 / χ² p=0.0050 | `check_enrichment.py` | `check_enrichment.py` | combined counts; in-house split unknown |
| source combined p=0.0205/0.0082 | source-printed | `verify_scn10a_counts.py` | not reproducible from abstract |
| q=0.0629 vs printed 0.068 | `check_carrier_freq.py`, `phase3_gwas_power.py` | `check_carrier_freq.py`, `parameters/gwas.json` | — |
| Wilson 5.1–7.7% | `check_carrier_freq.py` | `check_carrier_freq.py` | — |
| burden power 96.0% OR1.5 | `phase3_gwas_power_results.json` | `phase3_gwas_power.py` | `parameters/gwas.json` |
| 97.8% at printed q=0.068 | `check_carrier_freq.py` | `check_carrier_freq.py` | — |
| 3.8% OR1.25 | `phase3_gwas_power_results.json` | `phase3_gwas_power.py` | — |
| r²≥0.256 OR3 | `phase3_gwas_power_results.json` | `phase3_gwas_power.py` | — |
| max feasible r² ≈0.13 single-allele / ≈0.02 per-allele vs 20% tag | `phase3_gwas_power_results.json`; `audit_gwas_power.py` | `phase3_gwas_power.py` | allele-frequency bound |
| NOT like-for-like; no OR-preserving perfect-tag | `phase3_gwas_power_results.json` + `audit_gwas_power.py` | `phase3_gwas_power.py` | causal vs tag OR |
| sensitivity table | `gwas_power_sensitivity_results.json` | `gwas_power_sensitivity.py` | q, OR, hetero, ancestry |
| SKAT/SKAT-O not computed | `skat_skato.R` | template | exome required |

## Suzetrigine exposure

| Claim | Value | Script / JSON | Params |
|---|---|---|---|
| human IC50 0.27 nM | source | `phase3_pk.py`, `parameters/suzetrigine.json` | — |
| mouse DRG IC50 0.35 µM | source | `phase3_pk.py`, `parameters/suzetrigine.json` | — |
| species gap ~1296× | `phase3_pk_results.json` | `phase3_pk.py` | assay-confounded |
| free parent 13.1 nM; 48.5×; 26.7× below mouse | `phase3_pk_results.json` | `phase3_pk.py` | free-plasma bound |
| total active equivalents 47.4 nM; 175×; 7.4× below mouse | `phase3_pk_results.json` | `phase3_pk.py` | — |

## Delivery

| Claim | Value | Script / JSON | Params |
|---|---|---|---|
| SC 47±24 vs 13±4 layers | source PMID 10552214 | — | — |
| glycopyrronium up to 40× slower palmar | source PMID 33196749 | — | — |
| axillary topical anticholinergic efficacy (HDSS RR 2.40; gravimetric RR 1.43) | source PMID 41989535 | — | meta-analysis, 8 RCTs |
| `Pe=vL/D`; Pe~240 at threshold; Pe=1 at ~0.0028 | `pe_sensitivity_results.json` | `pe_sensitivity.py` | D=6e-6; joint 5–95% Pe 26–926; crossover 0.0007–0.021 |
| Faraday 0.06–24 mg | `84` §2.5 | `82` | 0.19–0.25 mmol charge; transport number 10⁻³–0.3 |
| order-of-magnitude, not 3-sig-fig | sensitivity | `window_sensitivity.py` note + `84` | sweep |

## Therapeutic window

| Claim | Value | Script / JSON | Params |
|---|---|---|---|
| D=2.0, F=0.75 | `parameters/spec.json` | `phase3_therapeutic.py`, `window_sensitivity.py` | author-selected |
| f_min=0.7165, f_max=0.7975, width 0.081 | `phase3_therapeutic_results.json` | `phase3_therapeutic.py`, `window_sensitivity.py` | conditional |
| 50% baseline leaves 3.53× | `phase3_therapeutic.py` | `phase3_therapeutic.py` | too weak |
| ρ=1.5→0.478–0.667 (18.9); ρ=2→0.358–0.500 (14.2); f_max=min(0.798,1/ρ) | `window_sensitivity_results.json` | `window_sensitivity.py`, `phase3_therapeutic.py` | ρ undemonstrated |
| `a`=channel→gain=1 swept | `window_sensitivity.py` | `window_sensitivity.py` | assumed |
| MC width ~0.172 (0.022–0.345; P~0.98) | `window_sensitivity_results.json` | `window_sensitivity.py` | illustrative, superseded by `window_psa.py` |
| P(window)=0.843 (SD) / 0.661 (SEM); 95% width includes 0; stress ratio more binding | `window_psa_results.json` | `window_psa.py`; note 87 | propagates raw means, n=5 |
| JZS BF10 thermal 46.6/2.33; mental 11.2/1.23 | `model_evidence_results.json` | `model_evidence.py`; note 87 | not a model test |
| Design EIG: observational 5.43, lean 9.06, full 9.20 at 6 carriers; φ SD 0.26→0.12 | `design_eig_results.json` | `design_eig.py`; note 87 | Laplace approximation, assumed priors |
| model-derived not established | — | `window_sensitivity.py` note + `84` §2.6 | — |
| SSNA==sweat conditional; scenarios | `window_sensitivity_results.json` | `window_sensitivity.py` | §2.2/2.6 reconciled |

## Model comparison & validation

| Claim | Script / JSON |
|---|---|
| M1–M4 + M5 unified | `model_comparison.py`, `model_selection.py`, `unified_model.py`, `model_comparison_results.json`, `model_selection_results.json`, `unified_model_results.json` |
| M1/M2 falsification; M3 rank2; M4 static non-ident; M4 separate w/ K-block | `model_comparison.py` |
| AIC/BIC; nested LRT; Bayesian note; observation discrimination | `model_selection.py` |
| E58 2×2×2 rank4 (c,g,φ,β); t=1; measured r; without genotype rank3 | `e58_identifiability.py`, `check_e58_rank4.py`, `e58_identifiability_results.json` |
| E58 practical power: d80=0.529 at n=30; 0.560 at 10% missing; 0.597 at 20%; carrier interaction 1.29 SD at 6 carriers; binary endpoint ~45/group | `e58_power.py`, `e58_power_results.json` |
| manuscript cross-section number audit | `audit_manuscript_consistency.py`, `audit_manuscript_consistency.json` |
| reference metadata verified against PubMed (33/33) | `audit_references.py`, `reference_audit_results.json` |
| synthetic parameter recovery; noise; unobserved pathways | `e58_identifiability.py`, `model_comparison.py`, `window_sensitivity.py` |
| global sensitivity + Monte Carlo | `window_sensitivity.py` |
| which missing measurement reduces uncertainty | `window_sensitivity.py missing_measurement_ranking` |
| claim ledger | `83-claim-ledger.md`, `count_ledger.py` |
