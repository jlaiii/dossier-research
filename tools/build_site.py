#!/usr/bin/env python3
"""Build the browsable GitHub Pages index for a Dossier case folder.

Reads the case markdown/metadata and emits docs/index.html (single page, no
dependencies, mobile-first). Run from the repo root:
    python3 tools/build_site.py scientific-fraud-shutdowns
"""
import json, os, re, sys, html
import markdown

CASE = sys.argv[1] if len(sys.argv) > 1 else "scientific-fraud-shutdowns"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CDIR = os.path.join(ROOT, CASE)
DOCS = ROOT  # site root = repo root (GitHub Pages serves "/" -> index.html)
os.makedirs(DOCS, exist_ok=True)

def rd(name):
    return open(os.path.join(CDIR, name), encoding="utf-8").read()

report_md = rd("report.md")
sources_md = rd("sources.md")
timeline_md = rd("timeline.md")
notes_md = rd("notes.md")
meta = json.loads(rd("metadata.json"))

MD_EXT = ["tables", "fenced_code", "sane_lists", "attr_list"]

def refs_to_html(s):
    """Turn [S12] citations into clickable chips, outside of HTML tags."""
    parts = re.split(r'(<[^>]+>)', s)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r'\[(S\d+)\]',
                          r'<button class="ref" data-ref="\1" type="button">\1</button>', parts[i])
    return "".join(parts)

def md2html(text):
    return refs_to_html(markdown.markdown(text, extensions=MD_EXT))

# ---------- sources ----------
src_rows = []
for line in sources_md.splitlines():
    if not re.match(r'^\|\s*S\d+\s*\|', line):
        continue
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    if len(cells) < 7:
        continue
    sid, url, pub, date, ev, acc, status = cells[:7]
    urls = re.findall(r'https?://[^\s+]+', url)
    src_rows.append({
        "id": sid, "url": url, "urls": urls, "publisher": pub, "date": date,
        "evidence": ev, "accessed": acc, "status": status.strip().lower(),
    })

# ---------- timeline ----------
tl_sections, cur = [], None
for line in timeline_md.splitlines():
    if line.startswith("## "):
        cur = {"heading": line[3:].strip(), "items": []}
        tl_sections.append(cur)
    elif line.startswith("- ") and cur is not None:
        item = line[2:].strip()
        m = re.match(r'\*\*([^*]+)\*\*\s*[—-]\s*(.*)', item, re.S)
        if m:
            date, body = m.group(1).strip(), m.group(2).strip()
        else:
            date, body = "", item
        cur["items"].append({"date": date, "text": body})
    elif cur is not None and cur["items"] and line.startswith("  ") and line.strip():
        cur["items"][-1]["text"] += " " + line.strip()

# ---------- claims ----------
claims = []
for c in meta.get("claims", []):
    claims.append({
        "claim": c.get("claim", ""),
        "sources": c.get("sources", []),
        "status": c.get("status", ""),
        "confidence": c.get("confidence", ""),
        "detail": c.get("detail", ""),
    })

# ---------- report sections ----------
report_html = md2html(report_md)
sec_html = re.split(r'(<h2[^>]*>.*?</h2>)', report_html)
sections = []
for i in range(1, len(sec_html), 2):
    title = re.sub(r'<[^>]+>', '', sec_html[i]).strip()
    body = sec_html[i + 1] if i + 1 < len(sec_html) else ""
    sections.append({"title": title, "body": body, "id": re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')})

# exec summary bullets -> overview lists
exec_body = next((s["body"] for s in sections if s["title"].lower().startswith("1.")), "")
def bullets_after(marker, stops=()):
    i = exec_body.find(marker)
    if i < 0:
        return []
    ends = [exec_body.find(s, i + len(marker)) for s in stops]
    ends = [e for e in ends if e > i]
    chunk = exec_body[i + len(marker): min(ends) if ends else len(exec_body)]
    items = re.findall(r'<li>(.*?)</li>', chunk, re.S)
    items = [re.sub(r'^<p>|</p>$', '', x).strip() for x in items]
    return [x for x in items if x]

est = bullets_after("<strong>What is established</strong>", ("<strong>What is not established</strong>",))
notest = bullets_after("<strong>What is not established</strong>")
if not est:
    est = [html.escape(x) for x in ["See the Executive summary in the Findings tab."]]
if not notest:
    notest = [html.escape(x) for x in ["See the Executive summary in the Findings tab."]]

verdict_body = next((s["body"] for s in sections if s["title"].lower().startswith("10.")), "")
verdict_html = re.sub(r'^<p>|</p>$', '', verdict_body).strip()

# ---------- evidence ----------
SHOT_CAPTIONS = {
    "annas_archive_notice_20261231.png": "Anna's Archive — the notice served on 31 Dec 2026 (site still showing only this page).",
    "dataverse_readonly_datasetpage_20261231.png": "Harvard Dataverse — dataset page in read-only state, 31 Dec 2026.",
    "springer_information_20261231.png": "Springer Nature — service information page, 31 Dec 2026.",
    "fasrc_portal_incident.png": "Harvard FASRC portal — incident notice (same-week university cyber incidents).",
    "cdd_fig3_panel_d_crop.png": "Cell Death & Disease 2018 Fig. 3d (publisher image) — panel cropped for comparison.",
    "cdd_fig3d_tile1.png": "CDD Fig. 3d — GLUTA tile 1.", "cdd_fig3d_tile2.png": "CDD Fig. 3d — GLUTA tile 2.",
    "cdd_fig3d_tile3.png": "CDD Fig. 3d — GLUTA tile 3.", "cdd_fig3d_tile4.png": "CDD Fig. 3d — GLUTA tile 4.",
    "cdd_fig3d_hiNSC2_vs_hiNSC3_aligned.png": "CDD Fig. 3d — hiNSC#2 vs hiNSC#3 aligned at the best shift (NCC 0.83; other pairs 0.08–0.14).",
    "bmc2022_fig4C_SC.png": "BMC Complementary Medicine and Therapies 2022 Fig. 4C — across-paper comparison crop.",
    "mdpi2025_fig10A.png": "Pharmaceuticals 2025 Fig. 10A — across-paper comparison crop.",
    "mdpi2025_fig10B.png": "Pharmaceuticals 2025 Fig. 10B — across-paper comparison crop.",
    "duped_2025.PMC12472720.fig10--2022.PMC9019931.fig4-a.png": "/duped/ catalogue pair (Pharmaceuticals 2025 Fig. 10 vs BMC 2022 Fig. 4) — crop A.",
    "duped_2025.PMC12472720.fig10--2022.PMC9019931.fig4-b.png": "/duped/ catalogue pair — crop B.",
}
def human(n):
    for u in ("B", "KB", "MB", "GB"):
        if n < 1024 or u == "GB":
            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
        n /= 1024

def listdir(sub, exts=None):
    p = os.path.join(CDIR, sub)
    out = []
    if not os.path.isdir(p):
        return out
    for f in sorted(os.listdir(p)):
        fp = os.path.join(p, f)
        if not os.path.isfile(fp):
            continue
        if exts and os.path.splitext(f)[1].lower() not in exts:
            continue
        out.append({"name": f, "size": human(os.path.getsize(fp)), "bytes": os.path.getsize(fp),
                    "path": f"{sub}/{f}"})
    return out

shots = listdir("screenshots", {".png", ".jpg", ".jpeg", ".webp"})
papers = listdir("papers")
datasets = listdir("datasets")
scripts = [d for d in datasets if d["name"].endswith(".py")]
datafiles = [d for d in datasets if not d["name"].endswith(".py")]

DATA = {
    "case": CASE, "meta": meta, "sources": src_rows, "timeline": tl_sections,
    "claims": claims, "sections": sections, "est": est, "notest": notest,
    "verdict": verdict_html, "shots": shots, "papers": papers, "scripts": scripts,
    "datafiles": datafiles, "sourcesHtml": md2html(sources_md), "notesHtml": md2html(notes_md),
    "timelineHtml": md2html(timeline_md), "captions": SHOT_CAPTIONS,
}

TEMPLATE = open(os.path.join(ROOT, "tools", "site_template.html"), encoding="utf-8").read()
out = TEMPLATE.replace("__DATA__", json.dumps(DATA).replace("</", "<\\/"))
open(os.path.join(DOCS, "index.html"), "w", encoding="utf-8").write(out)
open(os.path.join(ROOT, ".nojekyll"), "w").write("")
print(f"built {os.path.join(DOCS,'index.html')} — {len(out)} bytes, {len(src_rows)} sources, "
      f"{len(claims)} claims, {len(sections)} report sections, {len(shots)} screenshots")
