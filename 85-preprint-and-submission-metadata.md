# 85 — Preprint and journal-submission metadata

**Status: submission-ready except for author-controlled fields, 2026-12-12.**
The manuscript, PDF, GitHub supplementary folder, claim ledger, consistency audit and tests are
final for this round. What remains needs the author: a repository DOI and the
bioRxiv posting itself.

## Preprint record

**Title:** Drive versus gain: an identifiability problem in primary palmar hyperhidrosis

**Author:** Siddarth D Murthy (sole author)

**Corresponding author email:** msiddarthd@gmail.com

**ORCID:** 0009-0009-5190-0774

**Affiliation:** Independent researcher

**Suggested bioRxiv section:** Neuroscience

**Secondary section:** Physiology

**Keywords:** primary palmar hyperhidrosis; eccrine sweating; sympathetic nervous system; NaV1.8; SCN10A; suzetrigine; microneurography; rare-variant burden; skin permeability; therapeutic window

### Abstract

Use the abstract from `84-pph-shared-gain-paper.md` verbatim.

### One-sentence summary

The founding human study challenges a command-only explanation for palmar hyperhidrosis, and a two-drive model shows what the existing contrasts can and cannot identify, yielding a conditional therapeutic window and a decisive experiment.

### Competing interests

The author declares no competing interests.

### Data and code

GitHub repository (URL to be added); archival DOI to be added at submission.

## Recommended venue sequence

1. **bioRxiv preprint first** — post the PDF, source, supplementary repository,
   formal spine and claim ledger together.
2. **iScience** — primary journal target. The mechanism-specification format,
   computational scope and figure-rich presentation fit well.
3. **eLife** — alternate. The revised version should lead with the Iwase
   falsification and the E58 decision table; expect a stronger wet-biology review.
4. **PLOS Computational Biology** — alternate if the identifiability and power
   calculations are foregrounded and the pharmacology compressed.
5. **Journal of Investigative Dermatology** or **British Journal of Dermatology**
   — specialty alternates; lead with the clinical specification and the NaV1.8
   trial design.

## Suggested reviewers

Choose reviewers with no collaboration or family relationship to the author.

- A clinical autonomic physiologist with microneurography expertise.
- A NaV channel biophysicist familiar with state-dependent blockers.
- A statistical geneticist with rare-variant burden-testing expertise.
- A dermatologist who runs palmar hyperhidrosis trials.
- A skin-delivery scientist with human skin diffusion experience.

## Cover letter points

- The paper re-reads a foundational study of Iwase 1997: the glabrous
  thermal response is enhanced, so a strict command-only model is difficult to sustain.
- The reading is carried into a formal two-drive model with explicit
  identifiability limits; the shared gain is a hypothesis, not overclaimed.
- Four computations connect the model to testable consequences: the NaV1.8
  transfer bound, the rare-variant power calculation, the absolute therapeutic
  window, and the use-dependence escape route.
- The paper states an off-switch specification and a decisive 2×2×2 experiment
  with pre-chosen falsifiers.
- The accompanying claim ledger records every substantive claim and preserves
  the project's retraction register.
- All data, code and figures are prepared for public release, and the AI
  contribution is disclosed at journal submission.

## bioRxiv upload fields (copy-paste)

| Field | Value |
|---|---|
| Title | Drive versus gain: an identifiability problem in primary palmar hyperhidrosis |
| Author | Siddarth D Murthy (sole author) |
| Affiliation | Independent researcher |
| Corresponding email | msiddarthd@gmail.com |
| ORCID | 0009-0009-5190-0774 |
| Category | Neuroscience (primary); Physiology (secondary) |
| Keywords | primary palmar hyperhidrosis; eccrine sweating; sympathetic nervous system; NaV1.8; SCN10A; suzetrigine; microneurography; rare-variant burden; skin permeability; therapeutic window |
| Abstract | copy verbatim from `84-pph-shared-gain-paper.md` |
| Full text | `PPH_Shared_Gain_Preprint.pdf` (17 pages) |
| Source | `84-pph-shared-gain-paper.md` |
| Data/code | GitHub repository https://github.com/voidsidd/hyperhidrosis-research; DOI **[pending deposit]** |
| Licence | CC-BY for the paper, MIT for code (see the two licence files) |

Posting requires the author's bioRxiv account and the two bracketed fields;
neither can be supplied from this workspace.

## Pre-submission checklist

Done in this round:
- [x] Manuscript audited section by section: every abstract number occurs in the
      body (`audit_manuscript_consistency.py`), Tables 1-6 complete, 33/33
      references cited, no replacement characters.
- [x] PDF rebuilt from the Markdown source: `PPH_Shared_Gain_Preprint.pdf`,
      17 pages.
- [x] Unsupported-dispersion, carrier-frequency, GWAS-comparison, Péclet and
      transfer-uncertainty numbers corrected and traced in the claim ledger.
- [x] Supplementary repository folder built with code, JSONs, figures 1–6,
      supplements 86–87, parameters, tests, `MANIFEST.sha256`, `REPRODUCE.md`,
      `CLAIM_TO_SCRIPT.md` and `README.md`
      (`Github Supplementary Material Submission Repo/`).
- [x] Claim ledger updated to 84 claims, including the thermal evidence map,
      window PSA, Bayes factors and the design expected-information comparison.
- [x] Submission package assembled in `Submission Package/`: combined and
      individual supplementary PDFs, figure TIFFs, cover letter, highlights and
      eTOC blurb, and the AI-use declaration for the journal form.
- [x] 13 automated tests pass.
- [x] All 33 references re-checked against PubMed by PMID (first author,
      journal, year, title words); 33/33 match (`audit_references.py`).
- [x] Corresponding email (msiddarthd@gmail.com) and ORCID
      (0009-0009-5190-0774) inserted in the manuscript and this record.

Needs the author (cannot be done from this workspace):
- [ ] Push the folder to GitHub, then archive the repository in Zenodo or an
      institutional repository; obtain a DOI.
- [ ] Replace the repository URL and DOI placeholders in the manuscript,
      rebuild the PDF and the release, and re-run the tests.
- [ ] Post the preprint on bioRxiv and record its DOI in the journal submission.
- [ ] Format references and tables to the target journal's style.
- [ ] Attach the formal spine, claim ledger and E58 protocol as supplementary material.
- [ ] Add the target journal's required AI-use declaration at journal submission (Cell Press/iScience, eLife and PLOS require one); the bioRxiv PDF itself carries no AI section.
- [ ] Confirm that no human-subject or animal-work ethics statement is required
      (the paper is computational and uses published data).
- [ ] Freeze the source and supplementary folder before the first journal submission.
