# Working notes — scientific-fraud-shutdowns

Investigator: Dossier. Started and finished 2026-12-31. All checks run from this VPS (Linux).

## Claim decomposition (what the prompt asserts, as testable claims)

| # | Claim | Test | Result |
|---|-------|------|--------|
| C1 | "Blacklight Science" investigated paper manipulation | Find its own publication, method, data | Confirmed, primary [S1][S2] |
| C2 | "Strange Models" did the same | Find its own publication | Confirmed [S5] |
| C3 | "Duped" did the same | Find catalog + data | Confirmed [S8] |
| C4 | N papers analyzed / M flagged | Read each project's own numbers; download data and count | Confirmed with project-specific numbers (see report §3); totals do not add up to one clean figure |
| C5 | Identical images reused across different studies | Check catalog structure; independently compare two image pairs | Confirmed structure (28 across-paper entries); one within-paper pair independently matched (NCC 0.83); one across-paper pair confirmed at crop level (NCC 0.83) |
| C6 | Computer-generated RNG sequences in experimental datasets | Reproduce Blacklight's flagship seed-42 example from the deposited xlsx | Confirmed to 4.9e-15 max abs error (15/15 values) |
| C7 | AI-generated images discovered | Search primary literature and vendor reports | Not part of the Dec 2026 audits; only a vendor whitepaper claim (unverified) [S40] |
| C8 | Confirmed fraud vs suspicious patterns | Read project disclaimers, author responses, retraction status | Patterns/suspicious; no fraud finding by any auditor; 2 self-declared false positives by Blacklight |
| C9 | Papers corrected or retracted | Check Crossref/OpenAlex for the 500; read specific notices | 1 retraction (different, MO-flagged paper, Frontiers); 2 Editor's Notes found in a 6-paper sample; 0 of 500 retracted per OpenAlex |
| C10 | Harvard Dataverse went offline | Live fetch + Wayback + Crimson + status page | Confirmed 22 Dec, still read-only 31 Dec |
| C11 | Springer Nature went offline | Primary statements | Confirmed 24-30 Dec |
| C12 | Anna's Archive went offline | Live page + press | Confirmed 16 Dec, permanent per operators |
| C13 | Cybersecurity incident confirmed | Primary statements | Springer: yes ("cybersecurity incident"); Harvard: yes per HUIT (brute force, precaution); Anna's: no (operators' inference of enforcement) |
| C14 | Papers/datasets deleted | Check site notices, DOI resolution, sample of 15 DOIs | No evidence of deletion; Harvard "no indication that any data was lost"; Springer "no evidence research records impacted"; 12/15 sampled DOIs resolved 200, 3 bot-blocked |
| C15 | Outages connected to fraud investigations | Look for statement, mechanism, shared actor, communication | None found; three different causes; Crimson says speculation "without evidence" |

## Independent computations (scripts in datasets/)

1. `verify_seed42_plosone.py` — reproduces Blacklight's head-line example. Downloaded the Zenodo
   deposit (sha256 5563e240...) and regenerated `3.58 + 0.25*np.random.randn(15)` with
   `np.random.seed(42)`. Max abs difference across all 15 values: **4.88e-15**. Also notes the
   workbook's summary row literally reads "3.58 ± 0.25" — the generator's parameters.
2. `duped_plain.js` parsed in-memory: 4,347 entries (3,677 dupes / 436 more-eyes / 234 prior
   notice); 4,322 distinct PMC ids; 28 entries link two distinct papers (matches the site's
   "ACROSS PAPERS 28"); 235 entries carry a prior-notice link (212 correction, 20 expression of
   concern, 1 retraction).
3. Blacklight CSV: 500 rows, 136 journals, 275 Springer Nature DOI prefixes (10.1038 246, 10.1186
   25, 10.1007 4), 360 papers from 2025-26, 9,383 total citations, max 322. 8 rows carry a note
   (author responses / two retractions of Blacklight's own claims).
4. `verify_fig3d_dupe.py` — Cell Death & Disease 2018 Fig 3d, hiNSC#2 vs hiNSC#3 GLUTA panels,
   cut from the publisher's own PNG. Best shifted NCC 0.83 at dy=34, dx=-24 (other panel pairs
   0.08-0.14). Overlay saved: screenshots/cdd_fig3d_hiNSC2_vs_hiNSC3_aligned.png.
5. `panel_match.py`, `locate_crop.py` — used on the across-paper pair (Pharmaceuticals 2025 Fig
   10A/B vs BMC Complement Med Ther 2022 Fig 4C). The catalog's two 97x100 crops correlate at
   NCC 0.83 with each other; my own re-crop of the published panels gave only 0.42 at best, so
   this pair is "confirmed at crop level, only partly confirmed independently".
6. OpenAlex batch over all 500 DOIs: 499 unique records returned (497 exact case-insensitive matches;
   one CSV DOI is malformed, two eLife DOIs unmatched), `is_retracted` false for all 499.
7. Wayback CDX: dataverse.harvard.edu returns HTTP 202 / 204 with changing digests from 20 Nov 2026
   onward, i.e. the WAF challenge pre-dates the 22 Dec shutdown — HTTP status codes alone do not
   establish this outage.
8. Crossref per-DOI sweep (500) — run twice; the public pool (5 req/s, concurrency 1) throttled hard.
   Partial results are in datasets/crossref_status.json. OpenAlex was used for the retraction test
   because it answered reliably.

## Dead ends / things that did not check out

- Wayback CDX bulk queries 429'd ("suspected abusive bot traffic"); single-URL queries worked.
- support.dataverse.harvard.edu: Akamai 403 for curl and for the browser; the live status text was
  only obtainable via a Wayback capture (22 Dec) plus the dataverse.harvard.edu page banner.
- dataverse.harvard.edu returned AWS WAF 202 "challenge" with an empty body to every non-JS
  client; the dataset page only rendered in a real browser.
- PMC (pmc.ncbi.nlm.nih.gov) served a reCAPTCHA page to curl; the PMC OA web service endpoint
  returned 404 (moved). Figure images were fetched from the publishers instead.
- MDPI (mdpi.com) blocked the browser (Akamai) but mdpi-res.com served the figure PNG directly.
- Zenodo API 429'd once; the DataCite record and the file endpoint worked.
- Crossref cursor/`select` queries 429'd repeatedly; per-DOI queries work when run serially.
- The Duped-pair panel-level template match (0.42) is weaker than the catalog's own r=0.95; my
  reading is that resolution/JPEG differences dominate, but I am reporting the weaker number.
- No pre-outage Wayback capture of the Dataverse homepage with rendered content was retrievable
  (WAF), so "content was viewable before" rests on the DOI/DataCite record and on the pages as
  they render now.

## What I could not establish

- Who (if anyone) locked Anna's Archive out of its servers. No agency or rightsholder claimed it
  [S28]. "Enforcement action" is the operators' inference.
- Whether the Harvard "brute force" activity has an identified actor. Harvard says no signs of
  compromise [S23]; the Crimson notes three waves of shutdown requests without stating a cause.
- Whether any dataset was actually deleted at Dataverse during the outage. Harvard says no
  indication of loss [S25]; no deletion capability was available while offline [S25].
- The exact union count of RNG-flagged papers: it moved 733 → 740 → 747 → ~843 → 844 over three
  weeks. Nothing in the public record is a stable count.
- Whether the ImageTwin GPT-Image-2 percentage is reproducible (no independent replication found).
