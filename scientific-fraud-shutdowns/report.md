# Scientific research fraud, image reuse, and the December 2026 research-platform outages

Independent investigation by Dossier. Report date: 2026-12-31.
Case folder: `/root/research/scientific-fraud-shutdowns/` (this report, `sources.md`, `timeline.md`,
`notes.md`, `metadata.json`, `papers/`, `datasets/`, `screenshots/`).

Every factual claim below carries a source id (S1–S50) resolvable in `sources.md`, a verification
status (verified / partial / unverified / contradicted / blocked), and a confidence grade.

---

## 1. Executive summary

The December 2026 "AI science audit" wave is real and documentable from the auditors' own data, and
the same is true of the platform outages. The claim that the two were *connected* is not supported.

**What is established**

- Four independent projects published large-scale audits of the published literature between 10 and
  28 December 2026: Blacklight Science (500 papers, >1 million scanned) [S1][S2], the Metascience
  Observatory (9,486,407 papers screened, 564 findings as of 31 Dec) [S10], `/duped/` (1.2 million
  papers and 8.3 million figures, 3,677 duplicate-image cases) [S8], and Strange Models (99,013
  oncology papers, 866 flagged) [S5]. Casey Handmer published field-specific duplicate-image audits
  in Alzheimer's, Parkinson's, skin cancer and ALS [S6][S7].
- The central finding — that deposited "measured" data reproduce seeded random-number-generator
  output — is reproducible. I downloaded the Zenodo deposit behind Blacklight's flagship example
  and regenerated the 15 published values to 4.9 × 10⁻¹⁵ absolute error [S3].
- Duplicated images do exist in the literature. I independently matched two panels of a 2018 Cell
  Death & Disease figure (best shifted normalised cross-correlation 0.83 versus 0.08–0.14 for the
  other panel pairs) [S48].
- Publisher action started **before** the outages: one retraction in Frontiers in Nuclear Medicine
  on 11 December [S33], and Nature Editor's Notes dated 21 and 22 December on flagged papers
  [S35][S36] — both before Springer Nature shut down on 24 December.
- Three real outages: Anna's Archive (16 December, "enforcement action") [S26][S27], Harvard
  Dataverse (22 December, cybersecurity precaution) [S21][S22], Springer Nature (24–30 December,
  cybersecurity incident) [S17][S18].
- A wider wave of university cyber incidents in the same week: Carnegie Mellon (18 Dec) [S31],
  Duke (19–20 Dec) [S30], University of Arizona (24 Dec) [S32].

**What is not established**

- **No connection.** No official statement, documented mechanism, shared actor, or communication
  record links the outages to the fraud audits. Harvard's status notices attribute the shutdown to
  brute-force activity; Springer Nature says "no evidence that research records have been impacted";
  Anna's Archive's operators themselves attribute their lockout to an enforcement action and are
  embroiled in copyright litigation [S21][S17][S26][S28]. Harvard's student paper describes the
  link as "speculation, without evidence" [S21].
- **No deletions found.** Springer says all content is accessible again [S18]; Harvard's repository
  states "We have no indication that any data was lost" and disables uploads/deletes [S25];
  Anna's Archive says its data "has for the most part been backed up" [S26]. 12 of 15 randomly
  sampled DOI links from Blacklight's list resolved normally on 31 December; the other 3 returned
  bot-blocks, not 404s.
- **No confirmed fraud.** None of the auditors alleges fraud. Blacklight says it "make[s] no claims
  about intent" and has already withdrawn two of its own entries as errors [S1]. Most matches have
  innocent explanations (disclosed simulations, plot jitter, plotting positions); roughly two-thirds
  were screened out as innocent by the Metascience Observatory [S10][S41].
- **AI-generated images were not what these December audits found.** The December audits targeted
  duplicated/reused images and RNG numbers. The only AI-generated-figure claim I found is a
  commercial vendor whitepaper (ImageTwin: 5.98% of 268,157 recent PMC papers) with no independent
  replication located [S40].

**Bottom line:** the audits and the outages both happened, in the same three weeks, for entirely
separate documented reasons. The coincidence is real; the causal story is not.

---

## 2. What actually happened

**Origin (October 2026).** An anonymous PubPeer comment showed that a 2026 Nature Biomedical
Engineering figure's plotted points could be regenerated with `np.random.seed(42)`; Matteo Lisi
reverse-engineered the parameters (23 October), and Neuroskeptic's 18 October post brought it to a
wider audience [S41][S11].

**The audit wave (10–28 December).** Blacklight Science (founder Derik Kauffman) and the
Metascience Observatory (Dan Elton) released parallel screens of PubMed Central on 10 December
[S1][S11]. Handmer published an Alzheimer's duplicate-image audit the same day [S6]. Strange Models
followed on 13 December with oncology images [S5]; `/duped/` (creator "@melissa") published a
figure-level duplication catalogue with entries dated 13–24 December [S8]. Audits were published on
the web and on X, and were reported by Science, Nature and Ars Technica within days [S12][S13][S41].

**Responses.** David Baker's Institute for Protein Design posted an apology on 12 December and,
by 17 December, a list of four of its own papers with potential concerns found by its own AI review
[S34]. Frontiers retracted a 2026 yttrium-90 meta-analysis on 11 December [S33]; Nature added
Editor's Notes to flagged papers on 21–22 December [S35][S36]. NIH's director called the findings an
"avalanche" and said allegations would be referred to federal investigators [S15]; HHS told the
Deseret News on 31 December it would investigate and pursue clawbacks [S16].

**The outages (16–30 December).** Anna's Archive announced on 16 December that it was locked out of
its servers [S26][S27]; Harvard disabled its Dataverse repository on 22 December after brute-force
activity on research-computing systems [S21][S22]; Springer Nature detected a cybersecurity
incident on 24 December and took nature.com, SpringerLink and other systems offline until 30
December [S17][S18]. In the same window CMU, Duke and Arizona reported cyber incidents [S31][S30][S32].
Congressman Thomas Massie posted about the coincidence on 29 December [S42]; Bill Ackman called it
"a strange coincidence" [S21].

---

## 3. Scientific fraud findings and statistics

### 3.1 The five questions, answered directly

| Question | Answer | Evidence | Status | Confidence |
|---|---|---|---|---|
| How many papers analysed? | >1M (Blacklight) [S1]; 9,486,407 (Metascience Observatory) [S10]; 1.2M papers/8.3M figures (`/duped/`) [S8]; 99,013 (Strange Models) [S5]; 143,560 across three fields plus Alzheimer's (Handmer) [S7] | auditor's own pages/data | Verified | HIGH |
| How many flagged? | 500 (Blacklight) [S2]; 564 findings with 220 overlap, as of 31 Dec (MO) [S10]; 3,677 duplicates incl. 28 across papers (`/duped/`) [S8]; 866 (Strange Models) [S5]; 189+207+36+~159 (Handmer) [S7] | auditor data files | Verified | HIGH |
| Identical images reused across different studies? | Yes — 28 across-paper pairs in the `/duped/` catalogue [S8]; example pairs in Strange Models [S5] and Handmer [S7] | catalogue JSON + publisher figures | Verified | HIGH |
| RNG sequences detected in experimental datasets? | Yes — reproduced exactly for the flagship example [S3] | own computation | Verified | HIGH |
| AI-generated images found? | Not by these audits; only a vendor detector claim (5.98% of Aug–Nov 2026 PMC papers) | vendor whitepaper | Unverified | LOW |
| Confirmed fraud? | No. Suspicious patterns and acknowledged errors; no auditor alleges intent; 2 Blacklight entries retracted by Blacklight itself | project statements | Verified | HIGH |
| Corrected/retracted? | 1 retraction (Frontiers, 11 Dec, different paper) [S33]; 2 Editor's Notes in a 6-paper sample (21–22 Dec) [S35][S36]; 0 retracted among 499 OpenAlex records for the 500 [S37] | Crossref/OpenAlex/publisher pages | Verified | HIGH (retraction count) / MEDIUM (full list) |

### 3.2 Project-by-project statistics

| Project | Who | Corpus | Flagged | Method | Date | Source |
|---|---|---|---|---|---|---|
| Blacklight Science | Derik Kauffman (for-profit, described as one-person) | "over a million papers"; 136 journals represented in output | 500 papers | match deposited source data / PDF vector points to seeded RNG streams; AI screening of legitimate uses | 2026-12-10 | [S1][S2][S41] |
| Metascience Observatory | Dan Elton (non-profit) | 9,486,407 papers; 5,659,657 with tables; 3,053,037 papers' 6,314,754 supplementary files; 8,098,214 PDFs | 1,803 raw hits → 606 passed AI screen (560 disclosed use, 472 plot jitter, 74 layout) → 564 findings; 220 overlap with Blacklight, 344 do not | 46 RNG streams × ~1,100 seeds, p < 2⁻⁴⁴ threshold; AI triage; human review of 51 | 2026-12-10, updated to 2026-12-31 | [S10][S11] |
| `/duped/` | "@melissa" | 1.2M papers; 8.3M figures | 3,677 dupes (3,649 within-paper, 28 across-paper); plus 436 "warrants more eyes" and 234 already noticed = 4,347 entries, 4,322 distinct papers | CV image matching, LLM verification, blind re-check | 2026-12-13 to 24 | [S8] |
| Strange Models | pseudonymous | 99,013 oncology papers | 866 papers | image matching across/within papers; own false-positive warning | 2026-12-13 | [S5] |
| Casey Handmer | Handmer | Alzheimer's (top 200 most-cited groups; ~12,000 further papers), Parkinson's 61,224, skin cancer 65,051, ALS 17,285 | Alzheimer's ~100 (+59); Parkinson's 189; skin 207; ALS 36 | figure panel segmentation + pixel matching, manual check of each hit | 2026-12-10 / 28 | [S6][S7] |
| Audit.Science | Marcus Buffett | 2,083,445 papers audited | 5,523 verified findings across 5,116 papers | image + spreadsheet + statistics rechecks | as read 2026-12-31 | [S49] |

Notes on the "total": the union of Blacklight and MO was reported as 733 (10 Dec, from 500 + 380 − 147)
[S11], 740 (Nature, 17 Dec) [S13], 747 (Ars Technica, 23 Dec) [S41], and is 844 by my arithmetic from
MO's 31 Dec page (500 + 564 − 220) [S10][S2]. Reports on 30–31 Dec used ~843–750 [S16][S42].
**The total has never been a stable number; anything quoting a single figure without a date should be
treated as approximate.**

### 3.3 Independent reproduction of the flagship numerical claim

Blacklight's worked example: 15 "oxygen uptake" values for 15 athletes in a 2026 PLOS ONE paper
(10.1371/journal.pone.0344573) [S4], claimed to be `3.58 + 0.25 * np.random.randn(15)` with seed 42 [S1].

I downloaded the deposited workbook from Zenodo (10.5281/zenodo.17702665, "MLSS-Full Data.xlsx",
sha256 5563e240…) [S3], regenerated the sequence, and compared:

- 15/15 values match; max absolute difference **4.88 × 10⁻¹⁵** (script: `datasets/verify_seed42_plosone.py`)
- the workbook's own summary row reads "3.58 ± 0.25" — the generator's parameters
- the same workbook contains 1,033 numeric cells, so the match is not a trivial consequence of a
  small file

This is a confirmatory replication of the strongest single claim in the December wave. **Status:
verified. Confidence: HIGH.** It establishes that the numbers are machine-generated; it does not
establish intent.

### 3.4 Does the RNG finding survive the "innocent explanation" test?

Partly. The Metascience Observatory reports that of 1,803 raw hits, 606 passed its AI screen and
the rest were mostly legitimate uses (560 disclosed simulations, 472 plot jitter, 74 layout
graphics) [S10]. Blacklight's own changelog carries notes on eight of its 500 entries: two of these are
Blacklight's own retractions of earlier claims ("contrary to our initial statement. Blacklight
regrets the error"), several are author explanations (plotting positions for undetected signals,
simulated illustration), and two involve authors preparing corrections [S1].

Authors: at least ~20 authors told the Observatory the inclusion was an innocent mistake [S41].

### 3.5 Independent image-duplication check

Target: the `/duped/` entry `2018.PMC6141489.fig3d` (Cell Death & Disease 2018,
doi:10.1038/s41419-018-0990-2, Fig. 3d): the same GLUTA fluorescence image shown as hiNSC#2 and as
hiNSC#3; the catalogue records r = 0.986 and cross-verification by Audit.Science [S8].

I downloaded the publisher's own Figure 3 PNG (sha256 15a14fda…) [S48], cut the four GLUTA
tiles, and ran shift-tolerant normalised cross-correlation (`datasets/verify_fig3d_dupe.py`):

- hiNSC#2 vs hiNSC#3: **NCC 0.83** at offset (dy=34, dx=−24)
- all other panel pairs: 0.08–0.14
- overlay saved: `screenshots/cdd_fig3d_hiNSC2_vs_hiNSC3_aligned.png`

**Status: verified (duplication). Confidence: HIGH.** Two labelled-as-different cell lines in the
same figure share a cell field. This is a duplicate-material finding, not a determination of fraud
or of which label is wrong.

For the across-paper class I checked one `/duped/` pair (Pharmaceuticals 2025, 10.3390/ph18091391
Fig. 10A/B vs BMC Complementary Medicine and Therapies 2022, 10.1186/s12906-022-03591-4 Fig. 4C;
mouse vs rat cortex, CD11b). The catalogue's own two 97×100 crops correlate at NCC 0.83 with each
other and visually show the same tissue pattern and arrow; my re-crop of the published panels
matched only at 0.42, which I attribute to resolution differences but am reporting as-is.
**Status: partially verified. Confidence: MEDIUM.**

### 3.6 Retractions and corrections actually on the record

- **The one retraction in the period:** Frontiers in Nuclear Medicine, published 11 December 2026,
  retracting 10.3389/fnume.2026.1784215 (Y-90 radioembolization meta-analysis) — "concerns were
  raised regarding the validity of the data… authors failed to provide the raw data" [S33]. The
  notice does **not** mention random numbers; the link to the RNG audit comes from Elton's
  write-up [S12]. Status: verified retraction; RNG link unverified by the notice itself.
- **Editor's Notes:** I sampled 6 of the 500 flagged DOIs; 2 carried Editor's Notes dated 21 and 22
  December 2026 [S35][S36]. The Baker-lab paper's note: "Concerns have been raised regarding the
  integrity of the data, and are currently being investigated by the Editors." Status: verified.
- **Retraction status of the 500:** OpenAlex returned 499 unique records covering the list (497 match
  the CSV after case-normalising; one CSV DOI is malformed, two eLife DOIs did not match).
  `is_retracted` is false for all 499 records [S37]. Status: verified as of 31 Dec.
- **Crossref lag:** Crossref does not yet show the December Editor's Notes; for the Baker paper the
  only `updated-by` record is the unrelated 9 June 2026 Author Correction [S38]. In a random
  40-DOI sample from the 500 (24 answered before throttling), 0 had any `update-to`/`updated-by`
  record (`datasets/crossref_sample40.json`). Absence of a Crossref notice is therefore not
  evidence that nothing happened.
- **`/duped/` catalogue:** 235 of 4,347 entries [S9] carry a pre-existing notice link; 212 are
  corrections, 20 expressions of concern, **1 retraction** [S8].

---

## 4. Timeline of website shutdowns

| Date (UTC/ET) | Platform | What happened | Official explanation | Cyber incident confirmed? | Data deleted? | Access restricted? | Fraud link? | Source |
|---|---|---|---|---|---|---|---|---|
| 2026-12-16 20:44 UTC | Anna's Archive (.gl/.pk/.gd) | Site replaced by a shutdown notice; search offline | "what appears to be an enforcement action, we are locked out of our servers" | No — no agency or rightsholder claimed it | Operators say data backed up by volunteers; not deleted | Yes — whole service | None. Operators cite enforcement; the site was under a $322M copyright judgment | [S26][S27][S28] |
| 2026-12-18 12:00 ET | Carnegie Mellon University systems | Remote access restricted | "detected an AI-assisted attack"; "no evidence that personal or institutional data was exfiltrated" | Yes (attack detected) | No evidence | Yes, partially | None | [S31] |
| 2026-12-19/20 | Duke University (Stores, Fuqua) | Public access restricted | "cybersecurity incident over the weekend" | Yes | Not reported | Yes, partially | None | [S30] |
| 2026-12-22 (notice 12:40) | Harvard Dataverse | Repository unavailable | "Service Temporarily Unavailable"; HUIT later: taken offline "as a precaution to reduce cybersecurity risk during winter recess" | Yes — brute-force/unauthorised password-reset attempts reported 23 Dec | "We have no indication that any data was lost"; editing/upload/delete disabled | Yes — whole repository; read-only from ~29 Dec | None | [S21][S22][S23][S25] |
| 2026-12-23 17:06–20:19 UTC | Harvard FASRC portal + sites | Portal offline; later individual sites shut off at HUIT Security's request | "unauthorized password reset attempts… brute force attempts… no signs of compromise" | Yes (activity) | No | Yes, several sites until 4 Jan | None | [S23][S24] |
| 2026-12-24 | University of Arizona | Campus IT outage; Wi-Fi, email, LMS offline | "cybersecurity incident" | Yes | Unknown — "cannot confirm whether any personal financial information was stolen" | Yes | None | [S32] |
| 2026-12-24 (detected) → 12-30 | Springer Nature (nature.com, SpringerLink, BMC, SNAPP) | Platforms and publishing systems offline | "cybersecurity incident"; systems proactively shut down | Yes | "no evidence that research records have been impacted" | Yes — whole platforms; 1,000+ journals' submission affected | None | [S17][S18][S20] |
| 2026-12-20 → 2026-12-31 | Anna's Archive (still) | Notice page persists (HTTP 200, last-modified 20 Dec) | as above | No | — | Yes | None | [S26] |
| 2026-12-31 (checked) | Harvard Dataverse | Read-only mode; public pages render | "We have no indication that any data was lost… update after the University winter break, ending January 4, 2027" | — | No | Partial | None | [S25] |

Key sequencing fact: **Harvard's Dataverse was disabled on 22 December, two days before Springer
Nature's incident and six days before Massie's post — and the Nature Editor's Notes on flagged
papers appeared on 21–22 December, i.e., publisher action preceded the shutdowns** [S35][S36][S21].

---

## 5. Evidence connecting the events

I applied four tests (official statement, documented mechanism, shared actor/infrastructure,
communication record). Result:

1. **Official statements:** Springer Nature: cybersecurity incident, "no evidence that research
   records have been impacted" [S17]. Harvard: precautionary, brute-force activity, "no signs of
   compromise" [S21][S23][S25]. Anna's Archive: enforcement action [S26]. None mentions the audits.
2. **Documented mechanism:** none. No claim that the audits caused, or were targeted by, any outage.
3. **Shared actor / infrastructure:** none found. Anna's Archive is a shadow library under a
   music-copyright judgment [S28]; Harvard is an Ivy League repository; Springer Nature is a
   publisher whose journals host some of the flagged papers (275 of 500 by DOI prefix [S2]).
   Springer Nature's interest is the opposite of concealment: it publishes the flagging and added
   Editor's Notes on 21–22 December [S35][S36].
4. **Communication record:** none. Congressman Massie's post is a question, not evidence
   ("who stands to lose the most if & when this temple falls?") [S42]. Ackman's "strange
   coincidence" is a comment on X [S21].

**Strongest pro-connection facts and why they fail:**

- *Timing* (all three within nine days): consistent with a common cause, but four other
  institutions in the same week reported independent cyber incidents (CMU, Duke, Arizona, plus
  Harvard's own FASRC), and December is a holiday window when institutions schedule maintenance and
  freeze changes.
- *The flagged papers are hosted by Springer Nature and Harvard*: true (275/500 Springer Nature
  DOIs [S2]); but Harvard Dataverse hosts replication datasets, not Springer journals, and no
  flagged dataset is identified as Harvard-hosted. I found no list linking any flagged paper to
  Dataverse.
- *Anna's Archive indexed 239 million papers* (as of 8 Dec) [S29]: true, but it is a pirate
  aggregator with a separate legal history, and its own notice names enforcement.

**Conclusion: coincident, no evidence of connection.** This is the same conclusion reached
independently by the Harvard Crimson [S21] and IBTimes [S42].

**What would change this verdict:** a statement or filing naming the audits as a motive; server
logs or court orders tying an enforcement action to a publisher; evidence that a specific dataset
was removed after being flagged; or a communication record between an auditor and an outage
decision-maker.

---

## 6. Data recovery findings

What is actually recoverable, tested 2026-12-31:

| Platform | Result | Evidence |
|---|---|---|
| Wayback Machine | Working. Captured the Harvard Dataverse status page at 2026-12-22 19:15:53 UTC with the "Service Temporarily Unavailable" text. Bulk CDX queries were rate-limited (429), single-URL queries fine | [S22][S47] |
| dataverse.harvard.edu | Live, read-only; dataset landing page for doi:10.7910/DVN/27496 renders, with banner "Publicly accessible content can be viewed through the main pages… editing, uploading or deleting content are temporarily unavailable" | [S25] |
| DataCite | DOI record for the same Dataverse dataset still "findable", landing URL dataverse.harvard.edu | [S39] |
| OpenAlex | 499 unique records returned covering the 500-DOI list (497 exact matches); `is_retracted` false for all 499 | [S37] |
| Crossref | Flagged DOIs resolve; metadata intact; December Editor's Notes not yet indexed | [S38] |
| Zenodo | The flagship dataset record and file are intact and downloadable (sha256 verified) | [S3] |
| CORE | Homepage up (HTTP 200); search endpoint behind a Cloudflare challenge for my client — could not test retrieval | [S50] |
| Publisher sites | nature.com and link.springer.com serving content again; DOI links from the 500 resolve (12/15 sampled directly; 3 bot-blocked) | [S18] |

**Deleted vs inaccessible.** Three distinct things were claimed in viral coverage: (a) sites were
offline, (b) content was inaccessible, (c) content was deleted. Only (a) and (b) are supported for
Harvard and Springer; (c) is contradicted by the operators (Harvard: "no indication that any data
was lost" [S25]; Springer: "no evidence that research records have been impacted" [S18]). For
Anna's Archive, the site is gone but the operators say the data was backed up [S26], and the
project published its source code torrent. I found no primary evidence of any dataset or paper
being deleted in December 2026.

---

## 7. Additional affected platforms

Confirmed, with primary sources:

- **Carnegie Mellon University** — 18 December: "default-protect" posture at 08:00 ET, "AI-assisted
  attack" detected at 12:00 ET, remote access restricted; "no evidence that personal or
  institutional data was exfiltrated" [S31].
- **Duke University** — 19–20 December: online access restricted after a cybersecurity incident
  (Duke Stores, Fuqua) [S30].
- **University of Arizona** — 24 December: campus-wide incident; Wi-Fi, Microsoft 365, Zoom, Box
  offline; research operations affected; updates through 30 December [S32].
- **Harvard's 12 research-computing sites** (named in FASRC notices: portal.rc, spinal.rc, ifx.rc,
  cas.rc, smms.rc, msprl.rc, rhoana.rc, lichtman.rc, faun.rc, nebel.rc, bicepkeck.org, and others)
  [S21][S24].

Checked and found up (no outage reported or observed): arXiv, JSTOR, Semantic Scholar, OSF,
Mendeley Data, Figshare, PubMed/PMC, Retraction Watch. PubPeer, Europe PMC, ScienceDirect, Wiley,
Taylor & Francis and CORE returned bot-protection responses rather than errors — I could not use
HTTP status to distinguish an outage from bot-blocking for those (S50; see Research limitations).

On the specific question "did publishers remove papers after fraud allegations" (asked in most viral
threads), I found the opposite. Springer Nature says all published research content is accessible again [S18]; Nature
added Editor's Notes rather than removing articles [S35][S36]; no 404s among sampled flagged DOIs.

---

## 8. Confirmed facts versus unverified claims

### Confirmed (primary evidence)

| Claim | Evidence | Status | Confidence |
|---|---|---|---|
| Blacklight published 500 flagged papers on 10 Dec 2026 | its own page + CSV (500 rows, 136 journals) | Verified | HIGH |
| The seed-42 RNG values in the flagship example are exactly reproducible | my computation from Zenodo deposit | Verified | HIGH |
| Metascience Observatory screened 9,486,407 papers and lists 564 findings, 220 overlapping Blacklight | MO's own findings page | Verified | HIGH |
| `/duped/` lists 3,677 duplicate-image cases, 28 across papers, from 1.2M papers/8.3M figures | catalogue JSON I parsed | Verified | HIGH |
| Strange Models: 99,013 papers, 866 flagged | its own page | Verified | HIGH |
| At least one image duplication is real and independent of the catalog's crops | my NCC 0.83 on publisher figure | Verified | HIGH |
| One retraction in the period: Frontiers in Nuclear Medicine, 11 Dec | retraction notice | Verified | HIGH |
| Nature Editor's Notes dated 21–22 Dec on flagged papers | article pages | Verified | HIGH (existence) / MEDIUM (how many total) |
| Harvard Dataverse disabled 22 Dec, read-only on 31 Dec, "no indication that any data was lost" | status page capture + live page | Verified | HIGH |
| Springer Nature incident detected 24 Dec; platforms back 30 Dec | company statements | Verified | HIGH |
| Anna's Archive notice 16 Dec, "enforcement action" | its own page + press | Verified | HIGH |
| CMU, Duke, Arizona cyber incidents 18–24 Dec | institutional notices | Verified | HIGH |
| HHS/NIH response: referrals, investigations, clawbacks | BMJ; Deseret (HHS statement) | Verified | MEDIUM (statements via press) |

### Unverified, contradicted, or overstated

| Claim | What the evidence shows | Status | Confidence |
|---|---|---|---|
| "Hundreds of confirmed fraud cases" | auditors explicitly do not allege fraud; many matches are innocent; 2 Blacklight entries withdrawn | Contradicted | HIGH |
| "Data/papers were deleted" | operators deny loss; no deletion capability while offline; sampled DOIs resolve | Unverified / contradicted | MEDIUM-HIGH |
| "The outages were to hide the fraud findings" | three separate stated causes; no mechanism; publisher action preceded shutdown | Unverified, no evidence | HIGH (that no evidence exists) |
| "Anna's Archive was shut down over research fraud" | it was under a $322M copyright judgment; operators cite enforcement | Contradicted | HIGH |
| "AI-generated images were discovered in these audits" | December audits targeted duplication and RNG data; only a vendor whitepaper claims 5.98% AI-figure prevalence | Unverified | LOW |
| "14,555 papers implicated" (viral chart) | aggregates of overlapping lists with different criteria; union reported as 733→740→747→~843–844; no single audited number | Unverified | LOW |
| "Springer Nature pulled papers after the allegations" | it says records not impacted and content restored; Editor's Notes were added, not removals | Contradicted | HIGH |
| "Harvard's Dataverse shutdown was caused by the AI audits" | HUIT attributes it to cybersecurity precaution after brute-force activity | Unverified, contradicted by official account | HIGH |

---

## 9. Important discoveries missed by viral videos

1. **The whole thing started from an anonymous PubPeer comment in October 2026** — with a bespoke,
   non-obvious recipe — not from a December "AI scan". The December work scaled a hand-found case
   [S41][S11].
2. **Blacklight retracted two of its own entries** in its changelog and "regret[ted] the error"
   [S1]. That is a documented false-positive rate inside the most-quoted list.
3. **The only retraction in the period is not from Blacklight's list.** It is a Frontiers
   meta-analysis, retracted 11 December, and the notice's stated grounds are data validity and
   failure to provide raw data [S33].
4. **David Baker's lab ran its own AI audit** and found potential concerns in four of its papers
   (page 17 Dec) [S34] — a self-correction story that barely appears in the viral versions.
5. **Nature added Editor's Notes on 21–22 December, before the Springer outage** [S35][S36] — so the
   publisher was acting on the flags before the shutdown, not hiding them behind it.
6. **The Harvard shutdown was triggered by brute-force credential attacks on research-computing
   infrastructure** (23 December), not by paper flags — and FASRC said "no signs of compromise"
   [S23].
7. **Anna's Archive was already under a $322M default judgment** (14 April 2026) from Spotify and the
   major labels; 72 million books and 239 million papers were listed on 8 December [S28][S29].
8. **A fifth project (Audit.Science) reports 5,523 verified findings** across 2,083,445 papers
   [S49] — absent from most viral summaries.
9. **The counts do not reconcile.** Reported union totals moved from 733 to 844 in three weeks
   [S11][S13][S41][S10][S43]; any poster quoting one number is quoting a snapshot.
10. **Commercial AI-figure detection is a separate thread.** ImageTwin's December whitepaper claims
    16,023 papers (5.98%) among 268,157 recent PMC papers contain GPT-Image-2 figures with a zero
    false-flag control [S40] — an unverified vendor claim, not a peer-reviewed finding.

---

## 10. Final verdict

**On the fraud investigations:** They happened, at scale, and are documented in the auditors' own
data. The central technical claim — that deposited datasets reproduce seeded random-number streams —
is independently reproducible (I did it). Duplicate images are real (I matched one pair). But the
word "fraud" is not supported by any auditor's findings: the audits report suspicious patterns,
acknowledged errors, plotting artefacts and legitimate simulations mixed together. One retraction
and a handful of Editor's Notes is the entire official record so far.

**On the shutdowns:** Three real outages, each with a documented non-fraud cause: a copyright-
enforcement lockout (Anna's Archive), a cybersecurity precaution following brute-force activity
(Harvard Dataverse), and a cybersecurity incident (Springer Nature). A broader wave of university
cyber incidents in the same week points to a security environment, not to a coordinated takedown.

**On connection:** No statement, mechanism, actor or communication record links them. The only link
is calendar proximity. **Verifiable evidence connecting the events: none found.**

**Confidence in the verdict:** HIGH for the absence of any connecting evidence and for the official
causes; MEDIUM for the completeness of the retraction count (Crossref indexing lags and the lists
are still growing).

---

## Research limitations

- Reporting used as context, not as evidence: Science's 28 Dec account of the Springer outage [S19],
  Science's 30 Dec critique of the audit wave [S14], the Boston Globe's 30 Dec report [S43], the New
  York Times' 29 Dec report (paywalled) [S45], and one secondary aggregator that says Harvard
  researchers regained read-only access by 29 Dec [S44].

- `support.dataverse.harvard.edu/status` returned an Akamai 403 to both curl and a real browser; the
  live text was confirmed via a Wayback capture (22 Dec) and the Dataverse page banner (31 Dec).
- `dataverse.harvard.edu` returned an AWS WAF 202 challenge with an empty body to every non-JS
  client. Wayback CDX shows the same 202/204 pattern from 20 November onward, so HTTP status codes
  are not a valid outage indicator for that host.
- Wayback bulk CDX queries were rate-limited (429); individual queries worked.
- PMC served a reCAPTCHA page to curl and the PMC OA web-service endpoint returned 404 (moved);
  publisher figure servers were used instead.
- MDPI's site blocked the browser (Akamai); `mdpi-res.com` served the figure directly.
- Crossref's public pool (5 req/s, concurrency 1) throttled the 500-DOI sweep; per-DOI checks run
  serially. OpenAlex was used for the retraction test.
- CORE, PubPeer, Europe PMC, ScienceDirect, Wiley and Taylor & Francis returned bot-protection
  responses rather than content (CORE also logged as S50); they were not usable for status or retrieval checks.
- New York Times article was paywalled; only headline/index data used.
- The Nature news article (17 Dec) is paywalled beyond the first paragraphs; the "740" figure is
  taken from the headline/lede and corroborated by other coverage.

## What I could not verify

- Who, if anyone, caused the Anna's Archive lockout. No agency or rightsholder has claimed it.
- Whether the Harvard brute-force activity has an identified source. Harvard says "no signs of
  compromise".
- Whether any Harvard Dataverse dataset was deleted during the outage; the repository states no
  indication of loss, and deletion was disabled, but I could not independently audit the holdings.
- The exact union count of RNG-flagged papers, or the exact number of papers with new editorial
  notices (the count is moving daily and Crossref has not caught up).
- Whether the ImageTwin GPT-Image-2 detection rate replicates.
- The identities behind Strange Models and `/duped/`, both pseudonymous.
