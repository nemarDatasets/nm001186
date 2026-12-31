# Bad channels from the authors' lists; content of the upstream analysis.zip

**Claim.** The upstream `analysis.zip` lists one bad channel each for listeners S17, S21 and S26: `A16` (Oz), `A5` (FC1) and `A17` (O2). On nm001186 `main` these rows of `*_channels.tsv` have `status` `good`; at the PR head they have `status` `bad`. `analysis.zip` holds scripts, a bundled EEGLAB toolbox, ICA outputs, a listener list, the bad-channel lists and condition averages. It holds no behavioral or HRTF files, contrary to the README's Events bullet.

**Source.**
- Zenodo record 10.5281/zenodo.832899: `analysis.zip` and `chanLocs_refA.locs`, each with an md5 equal to the record's checksum. The record's sizes of `Exp1eeg_S17.bdf`, `Exp1eeg_S21.bdf` and `Exp1eeg_S26.bdf` are also used.
- nm001186 `main` d6f65f16b4d97bba3eabba9fbb9196afc60f718c: the BDFs of `sub-17`, `sub-21` and `sub-26` (fetched from NEMAR; sha256 and size equal to the annex key; only the header is read) and all 15 `*_channels.tsv`. `*_channels.tsv` is also read at the PR head (the commit before the receipt commit).

**Method** (`2026-12-24_badchan-analysis-zip.py`; pandas, SciPy `loadmat`/`whosmat`).
- `analysis.zip`: the files are grouped (macOS metadata, `analysis/eeglab/` toolbox, scripts and `.mat` files in `analysis/`), and the MATLAB variables of each `.mat` in `analysis/` are listed. File names outside the toolbox are searched for `hrtf|sofa|behav|respon|answer|judg`.
- Bad channels: the `badchan` value of each list is read. The lines of `analyzeExp1eeg_ICA.m` that load the BDF, drop the reference/unused channels and interpolate `badchan` are printed. The reference channels are 32+[6,7] and `EXG8` is dropped, so an index of 32 or less is the BDF channel of that number. The script asserts that the first 32 BDF labels are `A1`-`A32` and prints row *n* of `chanLocs_refA.locs`.
- Every `*_channels.tsv` cell is compared between `main` and the head.

**Result** (script output):

```
nm001186 origin/main: d6f65f16b4d97bba3eabba9fbb9196afc60f718c | HEAD: 99b94858c9da9562a0528732781406139cc3048d
Zenodo 10.5281/zenodo.832899 analysis.zip: md5 = record: True
Zenodo 10.5281/zenodo.832899 chanLocs_refA.locs: md5 = record: True

analysis.zip: 5473 files
- macOS metadata (__MACOSX/, .DS_Store): 618
- analysis/*.m: 7
- analysis/*.mat: 20
- bundled EEGLAB toolbox (analysis/eeglab/, incl. plugins): 4828

| file in analysis/ | MATLAB variables (name, size, class) |
|---|---|
| analysis/Exp1eeg_S17_badchan.mat | [('badchan', (1, 1), 'double')] |
| analysis/Exp1eeg_S21_badchan.mat | [('badchan', (1, 1), 'double')] |
| analysis/Exp1eeg_S26_badchan.mat | [('badchan', (1, 1), 'double')] |
| analysis/Exp1eeg_subjects.mat | [('subjects', (1, 15), 'cell')] |
| analysis/RUN_ANALYSIS.m | (script) |
| analysis/analyzeExp1eeg_ICA.m | (script) |
| analysis/analyzeExp1eeg_cluster.m | (script) |
| analysis/analyzeExp1eeg_cluster_Change.mat | [('condition', (1, 6), 'cell'), ('data', (15, 6), 'cell')] |
| analysis/analyzeExp1eeg_dataSplit.m | (script) |
| analysis/analyzeExp1eeg_eyeBlinkICrejection.m | (script) |
| analysis/analyzeExp1eeg_preprocessing.m | (script) |
| analysis/analyzeExp1eeg_study.m | (script) |
| analysis/paramsOut_analyzeExp1eeg_ICA_Sxx.mat (15 files, S09-S26) | [('paramsOut', (1, 1), 'struct')] |

files outside the toolbox and macOS metadata: 28; names matching 'hrtf|sofa|behav|respon|answer|judg': []

analyzeExp1eeg_ICA.m lines:
  17: refChanNum = 32+[6,7]; % Indicies of reference channels in BDF file -> apply changes also to s
  41: EEG = pop_biosig([fn,'.bdf'], 'ref',refChanNum ,'refoptions',{'keepref' 'off'});
  53: EEG = pop_select(EEG,'nochannel',{'EXG8'});
  56: % check if bad channels marked during recording
  57: if exist([fn,'_badchan.mat'],'file')
  58: tmp = load([fn,'_badchan.mat']);
  59: EEG = eeg_interp(EEG,tmp.badchan,'spherical');

| listener | file | badchan | BDF channel at that index (NEMAR, sha256 = annex key; size = Zenodo BDF) | chanLocs_refA.locs row | channels.tsv row at main: name, description, status | at HEAD: status, status_description |
|---|---|---|---|---|---|---|
| S17 | Exp1eeg_S17_badchan.mat | 16 | A16 (True; True) | 16: Oz | A16, 'Oz 10-20 scalp EEG electrode (upstream chanLocs_refA.locs row 16)', good | bad, "listed in the authors' Exp1eeg_S17_badchan.mat (analysis.zip, Zenodo 832899)" |
| S21 | Exp1eeg_S21_badchan.mat | 5 | A5 (True; True) | 5: FC1 | A5, 'FC1 10-20 scalp EEG electrode (upstream chanLocs_refA.locs row 5)', good | bad, "listed in the authors' Exp1eeg_S21_badchan.mat (analysis.zip, Zenodo 832899)" |
| S26 | Exp1eeg_S26_badchan.mat | 17 | A17 (True; True) | 17: O2 | A17, 'O2 10-20 scalp EEG electrode (upstream chanLocs_refA.locs row 17)', good | bad, "listed in the authors' Exp1eeg_S26_badchan.mat (analysis.zip, Zenodo 832899)" |

channels.tsv rows changed main -> HEAD (15 files compared): ['sub-17 A16: status, status_description', 'sub-21 A5: status, status_description', 'sub-26 A17: status, status_description']
```

**Coverage.** All 5473 members of `analysis.zip` (all 20 `.mat` and 7 `.m` files in `analysis/`), 3 of 3 bad-channel lists, the 3 BDF headers concerned, and 15 of 15 `*_channels.tsv` (every cell compared, 3 rows changed).
