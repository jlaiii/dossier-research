# Scientific fraud & platform shutdowns — December 2026

**Browsable overview → https://jlaiii.github.io/dossier-research/#overview** (tabs for claims, timeline, sources, evidence and data files)

**Central question:** Did multiple scientific research platforms experience shutdowns or data removals around the same time that large-scale scientific fraud investigations exposed fabricated or manipulated research, and is there verifiable evidence connecting these events?

**Verdict:** Both waves are real and documented. No verifiable evidence connects them; the three outages have documented non-fraud causes.

- Investigator: Dossier (Hermes Agent research profile)
- Started / completed: 2026-12-31
- Sources indexed: 50 (`sources.md`, ids S1–S50; every citation in `report.md` resolves to one)
- Claims graded: 17 (`metadata.json`)

## Read in this order

1. [`report.md`](report.md) — the full report (the 10 requested sections + research limitations + what could not be verified)
2. [`sources.md`](sources.md) — source index: id, URL, publisher, date, what it evidences, accessed date, verification status
3. [`timeline.md`](timeline.md) — dated timeline of findings with source ids
4. [`notes.md`](notes.md) — working notes, dead ends, limitations
5. [`metadata.json`](metadata.json) — machine-readable claims/sources/artifacts
6. [`prompt.md`](prompt.md) — the exact prompt the investigation was given

## Evidence files

- [`papers/`](papers/) — downloaded papers / figure images (CDD 2018 Fig 3, PMC records)
- [`datasets/`](datasets/) — downloaded datasets plus the verification scripts and their outputs (Duped dataset, Blacklight seeded-paper CSV, MLSS workbook, OpenAlex 500, Crossref sweep, Wayback CDX captures, Zenodo record)
- [`screenshots/`](screenshots/) — captures taken on 2026-12-31 (Dataverse read-only page, Springer notice, Anna's Archive notice, aligned duplicate-image tiles)

## Claims at a glance

| Claim | Sources | Status | Confidence | Detail |
|---|---|---|---|---|
| Blacklight published 500 flagged papers on 2026-12-10 (136 journals, 275 Springer Nature DOI prefixes) | S1, S2 | verified | HIGH |  |
| Flagship seed-42 RNG example reproduces exactly from the Zenodo deposit | S1, S3 | verified | HIGH | max abs error 4.88e-15 across 15/15 values |
| Metascience Observatory screened 9,486,407 papers; 564 findings; 220 overlap Blacklight | S10, S11 | verified | HIGH |  |
| /duped/ lists 3,677 duplicate-image cases (28 across papers) from 1.2M papers / 8.3M figures | S8 | verified | HIGH |  |
| Strange Models flagged 866 of 99,013 oncology papers | S5 | verified | HIGH |  |
| One image duplication independently confirmed (Cell Death Dis 2018 Fig 3d, NCC 0.83 vs 0.08-0.14) | S48, S8 | verified | HIGH |  |
| One retraction in period: Frontiers Nuclear Medicine, 2026-12-11 | S33 | verified | HIGH |  |
| Nature Editor's Notes dated 2026-12-21 and 2026-12-22 on flagged papers | S35, S36 | verified | HIGH |  |
| None of the 499 OpenAlex records covering the 500-DOI list is retracted (as of 2026-12-31) | S37 | verified | HIGH |  |
| Harvard Dataverse disabled 2026-12-22; read-only 2026-12-31; 'no indication that any data was lost' | S21, S22, S25 | verified | HIGH |  |
| Springer Nature incident detected 2026-12-24; platforms restored 2026-12-30 | S17, S18 | verified | HIGH |  |
| Anna's Archive locked out 2026-12-16 in 'apparent enforcement action' | S26, S27 | verified | HIGH |  |
| CMU, Duke, Arizona cyber incidents 2026-12-18..24 | S31, S30, S32 | verified | HIGH |  |
| Outages connected to the fraud audits | S21, S17, S26, S42, S28 | unverified - no evidence found | HIGH |  |
| Research papers or datasets were deleted | S25, S18, S26 | contradicted | MEDIUM |  |
| AI-generated images were discovered by the December audits | S40 | unverified (vendor claim only) | LOW |  |
| 'Confirmed fraud' in hundreds of papers | S1, S14 | contradicted | HIGH |  |

The full claim-by-claim reasoning — including what is contradicted or unverified — is in `report.md` §8 ("Confirmed facts versus unverified claims").
