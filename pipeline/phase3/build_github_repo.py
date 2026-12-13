# -*- coding: utf-8 -*-
"""Build the GitHub supplementary-material folder (no zip).

Copies the same file set as the public release into
  Github Supplementary Material Submission Repo/
with README.md at the root, a CITATION.cff, and a MANIFEST.sha256.
"""
import glob
import hashlib
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DEST = os.path.join(ROOT, "Github Supplementary Material Submission Repo")

files = []
for name in [
    "84-pph-shared-gain-paper.md",
    "PPH_Shared_Gain_Preprint.pdf",
    "82-formal-spine.md",
    "83-claim-ledger.md",
    "85-preprint-and-submission-metadata.md",
    "86-thermal-sudomotor-evidence-review.md",
    "87-window-psa-and-model-evidence.md",
    "79-e58-suzetrigine-protocol.md",
    "RELEASE_README.md",
    "LICENSE-MIT.txt",
    "LICENSE-CC-BY.txt",
    "pipeline/make_pdf_from_md.py",
    "pipeline/phase3/requirements.txt",
]:
    path = os.path.join(ROOT, name)
    if os.path.exists(path):
        files.append(path)
    else:
        print("warning: missing", name)
files.extend(sorted(glob.glob(os.path.join(ROOT, "pipeline", "phase3", "*.py"))))
files.extend(sorted(glob.glob(os.path.join(ROOT, "pipeline", "phase3", "*.json"))))
files.extend(sorted(glob.glob(os.path.join(ROOT, "pipeline", "phase3", "*.R"))))
for extra in ["environment.yml", "REPRODUCE.md", "CLAIM_TO_SCRIPT.md"]:
    p = os.path.join(ROOT, "pipeline", "phase3", extra)
    if os.path.exists(p):
        files.append(p)
files.extend(sorted(glob.glob(os.path.join(ROOT, "pipeline", "phase3", "parameters", "*"))))
files.extend(sorted(glob.glob(os.path.join(ROOT, "pipeline", "phase3", "tests", "*.py"))))
for n in (1, 2, 3, 4, 5, 6):
    files.append(os.path.join(ROOT, "figures", {
        1: "fig1_model.png", 2: "fig2_nav18.png", 3: "fig3_gwas.png",
        4: "fig4_delivery.png", 5: "fig5_therapeutic.png",
        6: "fig6_design.png"}[n]))
files = sorted(set(p for p in files if os.path.isfile(p)))
# One-off patch/fix scripts and the retired zip builder are not shipped.
_EXCLUDE = {"build_release.py", "apply_fieller_fix.py", "clamp_widths.py",
            "fix_bold_code.py", "fix_g_s.py", "patch_decomp.py",
            "patch_onset.py", "extract_release.py", "verify_scn10a_counts.py",
            "final_check.py", "onset_sensitivity.py",
            "onset_sensitivity_results.json", "patch_round44.py",
            "patch_round44_cleanup.py", "trim_therapeutic_figure.py"}
files = [p for p in files if os.path.basename(p) not in _EXCLUDE]

CITATION = """cff-version: 1.2.0
message: "If you use this material, please cite the manuscript."
title: "Drive versus gain: an identifiability problem in primary palmar hyperhidrosis"
authors:
  - family-names: Murthy
    given-names: Siddarth D
    orcid: "https://orcid.org/0009-0009-5190-0774"
year: 2026
type: software
license: [MIT, CC-BY-4.0]
"""

if os.path.isdir(DEST):
    # keep the git metadata if the deliverable folder is a repository
    for entry in os.listdir(DEST):
        if entry == ".git":
            continue
        path = os.path.join(DEST, entry)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
else:
    os.makedirs(DEST)

TEXT_EXT = {".md", ".py", ".json", ".yml", ".yaml", ".r", ".txt", ".cff"}

manifest = []
for path in files:
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    if rel == "RELEASE_README.md":
        rel = "README.md"
    dst = os.path.join(DEST, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(path, dst)
    if os.path.splitext(dst)[1].lower() in TEXT_EXT:
        # normalise to LF so the manifest survives git checkout everywhere
        with open(dst, "rb") as f:
            data = f.read().replace(b"\r\n", b"\n")
        with open(dst, "wb") as f:
            f.write(data)
    with open(dst, "rb") as f:
        manifest.append("%s  %s" % (hashlib.sha256(f.read()).hexdigest(), rel))

with open(os.path.join(DEST, "CITATION.cff"), "w", encoding="utf-8",
          newline="\n") as f:
    f.write(CITATION)
with open(os.path.join(DEST, ".gitattributes"), "w", encoding="utf-8",
          newline="\n") as f:
    f.write("# Keep every file byte-identical: the MANIFEST.sha256 checksums "
            "depend on it.\n* -text\n")
with open(os.path.join(DEST, "MANIFEST.sha256"), "w", encoding="utf-8",
          newline="\n") as f:
    f.write("\n".join(manifest) + "\n")

print("wrote", DEST)
print("files:", len(manifest) + 2)
for dirpath, dirnames, filenames in os.walk(DEST):
    dirnames.sort()
    level = dirpath.replace(DEST, "").count(os.sep)
    print("  " * level + os.path.basename(dirpath) + "/")
    for fn in sorted(filenames):
        print("  " * (level + 1) + fn)
