[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm001186-blue)](https://doi.org/10.82901/nemar.nm001186)

# Data from "Asymmetries in behavioral and neural responses to spectral cues demonstrate the generality of auditory looming bias"

## Overview

Signal-identical BIDS-EEG (`BIDS 1.10.0`, `DatasetType: raw`) conversion of Zenodo `https://zenodo.org/records/832899` (`DOI: 10.5281/zenodo.832899`, `v1`, `CC-BY-SA-4.0`), accompanying Baumgartner, Reed, Tóth, Best, Majdak, Colburn, & Shinn-Cunningham (2017, *Proc. Natl. Acad. Sci. U.S.A.*, `https://doi.org/10.1073/pnas.1703247114`).

- **Participants (`15` of `15` Experiment I listeners, `14.656381` hours total):** The paper reports `15` normal-hearing paid volunteers (aged `20`–`29` years, `M = 24`, `SD = 3.7`; `10` female, `5` male) in Experiment I (`Exp. II` collected behavioral responses only without EEG). All `15` upstream `Exp1eeg_S##.bdf` recordings (`sub-09`–`sub-18`, `sub-20`–`sub-22`, `sub-24`, `sub-26`) are included; per-subject age and sex are not released upstream.
- **Task key (`task-exp1eeg`):** Experiment I of Baumgartner et al. (2017), in which listeners performed 3-alternative forced-choice (`approaching`, `receding`, or `static`) judgments of instantaneous spectral-contrast switches (`C1` in `{0, 0.5, 1}` to `C2` in `{0, 0.5, 1}`, `ISI = 0 ms`) simulated via individualized HRTFs at `+90°` (left), `0°` (front), or `-90°` (right) azimuth.
- **EEG acquisition & channel mapping (`512.0 Hz` BioSemi ActiveTwo, Boston `60 Hz` mains):** Recorded at Boston University (`ActiveView` software, `CMS/DRL` active common-mode acquisition, `104.0 Hz` sinc anti-aliasing low-pass, DC `low_cutoff = n/a`). Channel descriptions and types in `*_channels.tsv` follow the paper and upstream `chanLocs_refA.locs`: `A1`–`A32` are the `32` `10-20` scalp `EEG` electrodes (`Fp1`–`Cz`, rows `1`–`32` of `chanLocs_refA.locs`), `EXG1`/`EXG2` are mastoid electrodes `TP9`/`TP10` (`MISC`, rows `33`–`34`, placed but not used as reference), `EXG3`–`EXG5` are `vEOG`/`hEOGl`/`hEOGr` (`EOG`, rows `35`–`37`), `EXG6`/`EXG7` are the bilateral earlobe reference electrodes (`MISC`, used for offline referencing in the paper), `EXG8` is unconnected (`MISC`, `status = bad`, flat), and `Status` (`TRIG`) carries the TDT `RP2.1` digital event markers.
- **Events (`task-exp1eeg_events.json`):** Extracted from the low byte of `Status` across all `15/15` BDFs and decoded using upstream `TriggerCodeInfo.txt` (`3`-digit azimuth/spectral-contrast stimulus codes and `5`–`9` response/consistency codes). Upstream `analysis.zip` (MATLAB/EEGLAB/FieldTrip scripts and behavioral/HRTF `.mat` files), `TriggerCodeInfo.txt`, and `chanLocs_refA.locs` are available at the Zenodo record.

## Bad channels and content of the upstream analysis.zip (added in 1.0.3)

- **Bad channels:** the upstream `analysis.zip` (Zenodo `10.5281/zenodo.832899`) holds the authors' bad-channel lists `Exp1eeg_S17_badchan.mat`, `Exp1eeg_S21_badchan.mat` and `Exp1eeg_S26_badchan.mat` (channel index 16, 5 and 17). These are `A16` (Oz) in `sub-17`, `A5` (FC1) in `sub-21` and `A17` (O2) in `sub-26`. The authors' `analyzeExp1eeg_ICA.m` interpolates the listed channel ("check if bad channels marked during recording"). These three rows of `*_channels.tsv` have `status` `bad`.
- **Content of `analysis.zip`:** the authors' MATLAB scripts (`RUN_ANALYSIS.m`, `analyzeExp1eeg_*.m`), a bundled EEGLAB toolbox (with the FieldTrip-lite plugin), per-listener ICA outputs (`paramsOut_analyzeExp1eeg_ICA_S*.mat`), the listener list (`Exp1eeg_subjects.mat`), the three bad-channel lists, and per-listener averages of the six "Change" conditions (`analyzeExp1eeg_cluster_Change.mat`). It holds no behavioral or HRTF files, contrary to the Events bullet above.

## Citation, licence, and ethics (`2026-12-06`)

- **Dataset citation (`SourceDatasets` / `Authors`):** Robert Baumgartner (2017). *Data from "Asymmetries in behavioral and neural responses to spectral cues demonstrate the generality of auditory looming bias"* (`v1`). Zenodo, `https://doi.org/10.5281/zenodo.832899` (`Authors` matches the sole Zenodo creator; see *PNAS* article for all 7 co-authors).
- **Licence:** `CC-BY-SA-4.0` (Creative Commons Attribution-ShareAlike 4.0 International; see `LICENSE`).
- **Ethics approvals (`EthicsApprovals`):** `"All subjects gave informed consent as overseen by the Boston University Institutional Review Board."` (verbatim from *Materials and Methods — Subjects* of Baumgartner et al., 2017, `https://doi.org/10.1073/pnas.1703247114`).
