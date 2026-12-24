"""nm001186: the authors' bad-channel lists and the content of analysis.zip (Zenodo 832899) (receipt).

python 2026-12-24_badchan-analysis-zip.py <nm001186 clone> <Zenodo 832899 dir: record.json + files/> <dir with sub-*/eeg/*.bdf from NEMAR>

Reads only the paths given: git-tracked files and annex pointers of the clone (origin/main and HEAD),
analysis.zip and chanLocs_refA.locs of the record, and the headers of the BDFs given (no samples).
"""

import collections
import hashlib
import io
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

import pandas as pd
import scipy.io

clone, zenodo, bdfs = (Path(p) for p in sys.argv[1:4])
BAD = {"17": "Exp1eeg_S17_badchan.mat", "21": "Exp1eeg_S21_badchan.mat", "26": "Exp1eeg_S26_badchan.mat"}


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True, check=True).stdout


def bdf_labels(path: Path) -> list[str]:
    with open(path, "rb") as f:
        head = f.read(256)
        ns = int(head[252:256])
        labels = f.read(16 * ns)
    return [labels[i * 16:(i + 1) * 16].decode("ascii").strip() for i in range(ns)]


record = json.loads((zenodo / "record.json").read_text())
files = {f["key"]: f for f in record["files"]}
print("nm001186 origin/main:", git("rev-parse", "origin/main").strip(), "| HEAD:", git("rev-parse", "HEAD").strip())
for name in ("analysis.zip", "chanLocs_refA.locs"):
    print(f"Zenodo {record['doi']} {name}: md5 = record:",
          hashlib.md5((zenodo / "files" / name).read_bytes()).hexdigest() == files[name]["checksum"].removeprefix("md5:"))

# analysis.zip inventory
z = zipfile.ZipFile(zenodo / "files" / "analysis.zip")
members = [i for i in z.infolist() if not i.is_dir()]
group = collections.Counter(
    "macOS metadata (__MACOSX/, .DS_Store)" if i.filename.startswith("__MACOSX/") or i.filename.endswith(".DS_Store")
    else "bundled EEGLAB toolbox (analysis/eeglab/, incl. plugins)" if i.filename.startswith("analysis/eeglab/")
    else f"analysis/*{Path(i.filename).suffix}" for i in members)
print(f"\nanalysis.zip: {len(members)} files")
for k, v in group.items():
    print(f"- {k}: {v}")
top = [i.filename for i in members if re.fullmatch(r"analysis/[^/]+\.(m|mat)", i.filename)]
print("\n| file in analysis/ | MATLAB variables (name, size, class) |\n|---|---|")
for name in sorted(top):
    shown = re.sub(r"(_S)\d\d(\.mat)$", r"\1xx\2", name)
    if name.endswith(".mat") and shown == name or name.endswith("_S09.mat"):
        print(f"| {shown}{' (15 files, S09-S26)' if shown != name else ''} | {scipy.io.whosmat(io.BytesIO(z.read(name)))} |")
    elif name.endswith(".m"):
        print(f"| {name} | (script) |")
pattern = re.compile(r"hrtf|sofa|behav|respon|answer|judg", re.I)
outside = [i.filename for i in members if not i.filename.startswith(("analysis/eeglab/", "__MACOSX/"))]
print(f"\nfiles outside the toolbox and macOS metadata: {len(outside)}; names matching {pattern.pattern!r}: "
      f"{[n for n in outside if pattern.search(n)]}")

# bad-channel lists and how the authors' script uses them
ica = z.read("analysis/analyzeExp1eeg_ICA.m").decode("latin-1").splitlines()
print("\nanalyzeExp1eeg_ICA.m lines:")
for i, line in enumerate(ica, 1):
    if re.search(r"refChanNum =|pop_biosig\(|'nochannel'|badchan|marked during recording", line):
        print(f"  {i}: {line.strip()}")
locs = pd.read_csv(zenodo / "files" / "chanLocs_refA.locs", sep=r"\s+", header=None, names=["row", "theta", "radius", "label"])
print("\n| listener | file | badchan | BDF channel at that index (NEMAR, sha256 = annex key; size = Zenodo BDF) "
      "| chanLocs_refA.locs row | channels.tsv row at main: name, description, status | at HEAD: status, status_description |"
      "\n|---|---|---|---|---|---|---|")
for sub, name in BAD.items():
    idx = int(scipy.io.loadmat(io.BytesIO(z.read(f"analysis/{name}")), squeeze_me=True)["badchan"])
    bdf = bdfs / f"sub-{sub}/eeg/sub-{sub}_task-exp1eeg_eeg.bdf"
    key = git("cat-file", "-p", f"origin/main:sub-{sub}/eeg/sub-{sub}_task-exp1eeg_eeg.bdf").strip().rsplit("/", 1)[-1]
    raw = bdf.read_bytes()
    ok = key.startswith(f"SHA256E-s{len(raw)}--{hashlib.sha256(raw).hexdigest()}")
    labels = bdf_labels(bdf)
    assert labels[:32] == [f"A{n}" for n in range(1, 33)] and idx <= 32, (sub, labels[:32], idx)
    tsv = f"sub-{sub}/eeg/sub-{sub}_task-exp1eeg_channels.tsv"
    main = pd.read_csv(io.StringIO(git("show", f"origin/main:{tsv}")), sep="\t", dtype=str, keep_default_na=False).iloc[idx - 1]
    head = pd.read_csv(io.StringIO(git("show", f"HEAD:{tsv}")), sep="\t", dtype=str, keep_default_na=False).iloc[idx - 1]
    size = files[f"Exp1eeg_S{sub}.bdf"]["size"] == len(raw)
    print(f"| S{sub} | {name} | {idx} | {labels[idx - 1]} ({ok}; {size}) | {idx}: {locs.label[idx - 1]} "
          f"| {main['name']}, {main.description!r}, {main.status} | {head.status}, {head.status_description!r} |")

# every channels.tsv change between main and HEAD
changed = []
for tsv in sorted(p for p in git("ls-files").split() if p.endswith("_channels.tsv")):
    a = pd.read_csv(io.StringIO(git("show", f"origin/main:{tsv}")), sep="\t", dtype=str, keep_default_na=False)
    b = pd.read_csv(io.StringIO(git("show", f"HEAD:{tsv}")), sep="\t", dtype=str, keep_default_na=False)
    assert list(a.columns) == list(b.columns) and len(a) == len(b), tsv
    for (_, x), (_, y) in zip(a.iterrows(), b.iterrows()):
        diff = [c for c in a.columns if x[c] != y[c]]
        if diff:
            changed.append(f"{tsv.split('/')[0]} {x['name']}: {', '.join(diff)}")
n_tsv = sum(p.endswith("_channels.tsv") for p in git("ls-files").split())
print(f"\nchannels.tsv rows changed main -> HEAD ({n_tsv} files compared): {changed}")
