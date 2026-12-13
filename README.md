# Drive versus gain

Supplementary material and analysis code for the paper *Drive versus gain: an
identifiability problem in primary palmar hyperhidrosis* by Siddarth D Murthy.

## What the paper is about

Primary palmar hyperhidrosis (PPH) is excessive sweating of the palms. The usual
explanation is an amplified emotional command acting on normal glands. The
founding nerve-recording study also found an excessive response to heat, which
is hard to square with a command-only account. This paper shows that the two
measurements available identify only the product of drive and gain, never the
two factors separately. It then applies that limit to NaV1.8 pharmacology, to
genetic power, to drug delivery and to a therapeutic window, and ends with an
experiment that could separate the possibilities.

The full argument is in the PDF. Start there.

## Read the paper

| File | What it is |
|---|---|
| `PPH_Shared_Gain_Preprint.pdf` | the paper (17 pages, 6 figures, 6 tables) |
| `84-pph-shared-gain-paper.md` | the source text |

## Check the details

| File | What it is |
|---|---|
| `82-formal-spine.md` | model, definitions and proofs |
| `83-claim-ledger.md` | every claim, its status and where it comes from |
| `86-thermal-sudomotor-evidence-review.md` | what the thermal evidence does and does not support |
| `87-window-psa-and-model-evidence.md` | uncertainty analyses for the window and the contrasts |
| `79-e58-suzetrigine-protocol.md` | protocol for the proposed experiment |
| `figures/` | figures 1 to 6 |

## Run the code

Python 3.12. NumPy, SciPy and Matplotlib are enough for the analyses; ReportLab
builds the PDF.

```powershell
python -m pip install -r pipeline/phase3/requirements.txt
cd pipeline/phase3
python phase3_transfer.py            # one example; each script writes its own JSON
python -m unittest discover -s tests -v   # 13 tests
```

`pipeline/phase3/REPRODUCE.md` lists every script. `CLAIM_TO_SCRIPT.md` maps each
claim in the paper to the script that computes it.

## Rebuild the PDF

```powershell
python pipeline/make_pdf_from_md.py `
  --src 84-pph-shared-gain-paper.md `
  --out PPH_Shared_Gain_Preprint.pdf `
  --title "Drive versus gain: an identifiability problem in primary palmar hyperhidrosis"
```

## What has been checked

- 33 references verified against PubMed by PMID.
- 13 automated tests pass.
- The claim ledger covers 84 claims, including the ones that were retracted.
- No wet-lab data were collected. Every number is quoted from a published source
  or computed by the code here.

`MANIFEST.sha256` lists the checksum of every file.

## Cite this

See `CITATION.cff`. There is no DOI yet; it will be added when the repository is
deposited in an archive.

## License

Text, figures and notes: CC BY 4.0. Code: MIT.

## Contact

Siddarth D Murthy, msiddarthd@gmail.com, ORCID 0009-0009-5190-0774.
