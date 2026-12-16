# ett3 site · A4 Experiment · build v17 (source site_src_v15: seed rain on the 3D page) · from build v16
# ett3 site · A4 Experiment · build v16 (source site_src_v14: a demo for each 3D view, keys reach the frames on the PERCH page) · from build v15
# ett3 site · A4 Experiment · build v15 (source site_src_v13: PERCH name line, mesh radio, demos, Sheet 7 v14; a page can add one line to its footer) · from build v14
# ett3 site · A4 Experiment · build v14 (source site_src_v12: PERCH page in the nav after Sheets; the two stand-alone PERCH pages keep their own head) · from build v13
# ett3 site · A4 Experiment · build v13 (source site_src_v11: the Notes page reads as facts) · from build v12
# ett3 site · A4 Experiment · build v12 (source site_src_v10; the PERCH pages are copied into a4/perch/ as they are: own head, no site header; same gate for names, paths, lock words, dashes and noindex) · from build v11
# ett3 site · A4 Experiment · build v11 (grp-a4-exp 03: source site_src_v09, Notes page added to the nav after Sheets) · from build v10
# ett3 site · A4 Experiment · build v10 (grp-a4-exp 00, 13 Dec 2026: lane folder renamed GROUP-assignment-4_Experiment to grp-assignment-4_experiment; optional --out <folder> builds a4/ and index.html there for a byte compare, leaving the repo untouched) · from build v09
# ett3 site · A4 Experiment · build v09 (prompt A4-12: source site_src_v08, Sheet 1 v08; from build v08, A4-11 and A4-10: no build or update stamp anywhere, no repo link, PDF dates blanked on copy) · from build v06
# was: build v05 (site v04: presentation site; fixed header with ETT3-A4 home, nav in presentation order, one header and one footer per page with a check, prev / next, Workspace and Bridge become redirect stubs) · from build v04
# python _build/build_a4_v07.py build     builds a4/ from the lane's site source v02 fragments, then runs the gate (stubs in a4-experiment/ are only gated, never written)
# python _build/build_a4_v04.py gate                 gate only
#   Page content lives in the lane: 00_share/site_src_v01/<page>.html (HTML fragments, one per page) + page.json (titles, descriptions).
#   Images: PNG sources from the lane are written as WebP (thumb 1200 px, full 2400 px); PDFs copied as-is. Every image needs a source line (data-src attribute).
#   Re-runnable: wipes and rewrites a4/ and the stub files in a4-experiment/ only. Never touches a3-groundtruth/.
import glob, html, json, os, re, shutil, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(HERE); SLUG = "a4"; PAGE = os.path.join(SITE, SLUG)
OLD = os.path.join(SITE, "a4-experiment")  # v01 slug: redirect stubs only
if "--out" in sys.argv:  # v10: build into another folder (index.html and assets copied in first); stubs in a4-experiment/ are still read from the repo
    _o = os.path.abspath(sys.argv[sys.argv.index("--out") + 1]); os.makedirs(_o, exist_ok=True)
    shutil.copy2(os.path.join(SITE, "index.html"), os.path.join(_o, "index.html"))
    if not os.path.isdir(os.path.join(_o, "assets")): shutil.copytree(os.path.join(SITE, "assets"), os.path.join(_o, "assets"))
    SITE = _o; PAGE = os.path.join(SITE, SLUG)
LANE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Assignments-ett3", "grp-assignment-4_experiment"))  # lane beside the repo (renamed 13 Dec 2026)
SRC = os.path.join(LANE, "00_share", "site_src_v15")
ROBOTS_META = '<meta name="robots" content="noindex, nofollow, noai, noimageai">'
NAV = [("", "Introduction"), ("4a-case-study/", "4a Case study"), ("principles/", "Principles"), ("site-north-brooklyn/", "4bk North Brooklyn"),
       ("found-instruments/", "Measure"), ("timelines/", "Timelines"), ("sheets/", "Sheets"), ("perch/", "PERCH"), ("notes/", "Notes"), ("resources/", "Resources")]
GONE = {"workspace/": "", "bridge/": "site-north-brooklyn/"}  # old pages: redirect stubs inside a4/
WC_JSON = next(os.path.join(LANE, "08_docs", "ett3-A4_works-cited_%s.json" % v) for v in ("v04", "v03", "v02", "v01") if os.path.exists(os.path.join(LANE, "08_docs", "ett3-A4_works-cited_%s.json" % v)))
RAW_EXT = (".geojson", ".gpkg", ".shp", ".shx", ".dbf", ".zip", ".csv", ".tif", ".tiff", ".kml", ".env")
NAME_RX = None  # built in gate() from SCRUB_TOKENS in the lane secrets.env (outside the repo); the mail domain is always added
LOCK_RX = re.compile(r"type=[\"']?password|\b(passwords?|passphrase|unlock|locked|encrypt\w*|decrypt\w*|staticrypt|crypto)\b", re.I)
CAP_MB = 45.0
e = html.escape


def scrub_tokens():
    """extra name tokens from secrets.env (SCRUB_TOKENS=a|b|c), never written into the repo"""
    for p in (os.path.join(LANE, "secrets.env"),):  # lane folder only: never inside the repo
        if os.path.exists(p):
            for ln in open(p, encoding="utf-8"):
                if ln.startswith("SCRUB_TOKENS="):
                    toks = [t.strip() for t in ln.split("=", 1)[1].split("|") if t.strip()]
                    if toks:
                        return re.compile("|".join([re.escape(t) for t in toks] + ["g" + "mail" + r"\." + "com"]), re.I)
    return None


def pdf_nodates(p):
    """A4-10: blank CreationDate, ModDate and XMP in a PDF copied into the site (the lane file is untouched)."""
    import pymupdf
    d = pymupdf.open(p); md = {k: "" for k in ("title", "author", "subject", "keywords", "creator", "producer", "creationDate", "modDate")}
    md["producer"] = "ett3 group"; d.set_metadata(md); d.del_xml_metadata()
    tmp = p + ".tmp"; d.save(tmp, garbage=3, deflate=True); d.close(); os.replace(tmp, p)


STAMP_RX = re.compile(r"\bupdated\b|\bbuilt \d|When:|\b\d{1,2}:\d{2}\b(?! ?\d)|Dec 2026|2026-12|modified_time|last-modified|github\.com/laserpirate/ett3(?:/releases)?(?:/tag/[^\"]*)?\"", re.I)


def head(title, desc, depth):
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' + ROBOTS_META +
            '<title>%s</title><meta name="description" content="%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s">'
            '<meta property="og:type" content="website"><link rel="icon" href="data:,"><link rel="stylesheet" href="%sassets/site.css">'
            '<link rel="stylesheet" href="%sa4.css"></head><body>\n' % (e(title), e(desc), e(title), e(desc), "../" * (depth + 1), "../" * depth))


def nav(cur, depth):
    up = "../" * depth
    return ('<header class="top"><a class="home" href="%s">ETT3-A4</a><nav class="nav" aria-label="A4 pages">' % (up or "./") + "".join(
        '<a href="%s"%s>%s</a>' % ((up + p) or "./", ' aria-current="page"' if p == cur else "", e(t)) for p, t in NAV) + "</nav></header>")


def prevnext(cur, depth):
    ks = [p for p, _ in NAV]
    if cur not in ks: return ""
    i = ks.index(cur); up = "../" * depth; out = ['<div class="pn">']
    if i > 0: out.append('<a class="btn" href="%s">Previous: %s</a>' % ((up + ks[i - 1]) or "./", e(NAV[i - 1][1])))
    if i < len(ks) - 1: out.append('<a class="btn nx" href="%s">Next: %s</a>' % ((up + ks[i + 1]) or "./", e(NAV[i + 1][1])))
    return "".join(out) + "</div>"


def foot(depth, extra=""):
    sw = json.load(open(os.path.join(SRC, "page.json"), encoding="utf-8")).get("software", "Python, Claude")
    return ('<footer>'
            'Tree forms: course plant kit traces; Trees typeface by Katie Holten (About Trees, 2015). Software: %s. '
            'Map data: NYC Open Data, FEMA NFHL, NYS, NJDEP, US Census TIGER; terrain USGS 3DEP. Full sources on the Resources page.%s</footer></div>\n'
            '<div id="lb" role="dialog" aria-label="Image viewer"><div class="bar"><span></span><button type="button" class="pv" aria-label="Previous">Prev</button>'
            '<button type="button" class="nx" aria-label="Next">Next</button><a class="full" href="#">full size</a><button type="button" class="x" aria-label="Close">Close</button></div>'
            '<div class="fig"><img alt="" data-src="lightbox"></div></div><script src="%sa4.js"></script></body></html>\n' % (e(sw), "<br>" + re.sub(r"(https://[^ ]+?)(\.?)$", r'<a href="\1">\1</a>\2', e(extra)) if extra else "", "../" * depth))


LB_JS = r"""(function(){var c=[].slice.call(document.querySelectorAll('.card button')),lb=document.getElementById('lb');if(!lb||!c.length)return;var im=lb.querySelector('img'),
nm=lb.querySelector('.bar span'),fu=lb.querySelector('.full'),i=0;
function show(k){i=(k+c.length)%c.length;var b=c[i];im.src=b.dataset.full;im.alt=b.dataset.name;nm.textContent=b.dataset.name+'  ('+(i+1)+' of '+c.length+')';fu.href=b.dataset.full;lb.classList.add('on');}
function hide(){lb.classList.remove('on');im.removeAttribute('src');c[i].focus();}
c.forEach(function(b,k){b.addEventListener('click',function(){show(k);});});
lb.querySelector('.x').addEventListener('click',hide);lb.querySelector('.pv').addEventListener('click',function(){show(i-1);});
lb.querySelector('.nx').addEventListener('click',function(){show(i+1);});
lb.addEventListener('click',function(e){if(e.target===lb||e.target.classList.contains('fig'))hide();});
document.addEventListener('keydown',function(e){if(!lb.classList.contains('on'))return;if(e.key==='Escape')hide();
else if(e.key==='ArrowRight')show(i+1);else if(e.key==='ArrowLeft')show(i-1);});})();
"""

A4_CSS = """.draft{color:var(--proxy);font-style:italic}.tag{display:inline-block;padding:0 6px;border:1px solid var(--proxy);color:var(--proxy);font-size:12px;font-style:normal;margin-left:6px;vertical-align:middle}
.lead{font-size:18px;max-width:860px}.prose{max-width:860px}.prose li{margin-bottom:4px}
table.t{border-collapse:collapse;font-size:15px;width:100%;margin:8px 0 16px}table.t th,table.t td{padding:6px 8px;border-bottom:1px solid var(--rule);text-align:left;vertical-align:top}
table.t th{background:var(--ground);font-weight:600}table.t td.blank{height:30px;background:#fff;border:1px dashed var(--proxy)}
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch}.tw table.t{min-width:640px}.wrap p,.wrap li{overflow-wrap:anywhere}.wrap td{overflow-wrap:normal;word-break:normal;hyphens:none}.cmp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}.cmp>div{border:1px solid var(--rule);padding:12px 14px;background:var(--ground)}
.cmp h3{margin:0 0 8px;font-size:17px}.cmp p{margin:6px 0;font-size:15px}.src{font-size:13px;color:var(--contour)}.src li{margin-bottom:3px;word-break:break-word}
.fig2 .card img{aspect-ratio:auto;object-fit:contain}.card .cap{display:block;font-size:12px;color:var(--proxy)}
.box{border:1px solid var(--water);padding:12px 14px;margin:16px 0;font-size:15px}.box h3{margin:0 0 6px;font-size:16px}
.walk{counter-reset:w;list-style:none;padding:0}.walk li{border-left:3px solid var(--water);padding:6px 12px;margin:0 0 10px}.walk b{font-weight:600}
.wc{font-size:14px;padding-left:18px;max-width:900px}.wc li{margin-bottom:6px;word-break:break-word}.wc li.draft{color:var(--proxy)}
h3.cand{border-left:6px solid var(--accent);padding-left:8px}
:root{--ink:#26241f;--water:#2C00FA;--accent:#B400FA;--contour:#7A673D;--ground:#e1ddcf;--paper:#fbfaf4;--hab:#756c2e}
body{background:var(--paper)}html{scroll-padding-top:72px}h2[id],h3[id],section[id],[id]{scroll-margin-top:72px}
header.top{position:fixed;top:0;left:0;right:0;z-index:50;display:flex;align-items:stretch;background:var(--paper);border-bottom:2px solid var(--ink)}
header.top .home{display:flex;align-items:center;padding:0 18px;background:var(--hab);color:#fff;font-weight:800;font-size:19px;letter-spacing:.04em;text-decoration:none;white-space:nowrap}
header.top .nav{flex:1;margin:0;border:0;display:flex;flex-wrap:nowrap;overflow:hidden}
header.top .nav a{flex:1 1 auto;padding:14px 8px;border-right:1px solid var(--ink);border-bottom:0;font-size:14px;white-space:nowrap}
body{padding-top:52px}.ph{margin:28px 0 8px}.ph h1{font-size:34px;line-height:1.15;margin:0 0 6px}.ph .sub{font-size:18px;margin:0;color:var(--contour)}
.pn{display:flex;justify-content:space-between;gap:12px;margin:40px 0 0}.pn .btn{border:2px solid var(--ink);padding:10px 16px;text-decoration:none;color:var(--ink);font-weight:600;border-radius:0}
.pn .nx{margin-left:auto}.pn .btn:hover{background:var(--ink);color:var(--paper)}
.hero{margin:18px 0}.hero img{width:100%;height:auto;display:block;border:1px solid var(--rule)}
.pt{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:28px;align-items:center;margin:34px 0;border-top:1px solid var(--rule);padding-top:24px}
.pt h2{margin:0 0 8px;font-size:24px}.pt p{margin:6px 0;font-size:17px;max-width:620px}.pt img{width:100%;height:auto}
.sheetfig{margin:22px 0 40px;scroll-margin-top:72px}.sheetfig h2{font-size:22px;margin:0 0 8px}.sheetfig img{width:auto;max-width:100%;max-height:calc(100vh - 170px);height:auto;display:block;margin:0 auto;border:1px solid var(--rule)}.sheetfig figcaption{display:none}
.pgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}.pgrid figure{margin:0}.pgrid img{width:100%;height:auto}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}.cards>div{border:1px solid var(--ink);padding:14px 16px;background:#fff}
.cards h3{margin:0 0 6px;font-size:18px}.cards p{margin:4px 0;font-size:15px}
details.fn{margin:30px 0;font-size:14px;color:var(--contour)}details.fn summary{cursor:pointer;font-weight:600}
@media (max-width:1100px){header.top .nav{overflow-x:auto}header.top .nav a{font-size:13px;padding:14px 10px}}
@media (max-width:800px){.pt,.cards,.pgrid{grid-template-columns:1fr}.ph h1{font-size:26px}
 header.top{flex-wrap:wrap}header.top .home{width:100%;padding:8px 14px;font-size:17px}header.top .nav{flex-wrap:wrap;overflow:visible}
 header.top .nav a{flex:1 1 25%;padding:7px 3px;font-size:11.5px;line-height:1.25;border-bottom:1px solid var(--ink)}body{padding-top:156px}html{scroll-padding-top:162px}[id]{scroll-margin-top:116px}}
@media (max-width:800px){.cmp{grid-template-columns:1fr}}
.perch{margin:26px 0 34px}.perch>div{display:flex;flex-direction:column;justify-content:center}.perch .pimg{display:block;border:1px solid var(--ink)}.perch .pimg img{display:block;width:100%;height:100%;object-fit:cover}.perch h3{font-size:22px}.perch p{font-size:17px}.ctx{color:#767676}.sheetfig .card+.card{margin-top:14px}
.pf{margin:26px 0 40px}.pf h2{font-size:22px;margin:0 0 8px}.pf iframe{display:block;border:0;background:#fff}.pf .scene{width:100%;height:calc(100vh - 170px);min-height:460px;max-height:900px;border:1px solid var(--ink);box-sizing:border-box}.pf .phone{width:100%;max-width:414px;margin:0 auto;background:#000;border-radius:54px;padding:12px;box-sizing:border-box}.pf .phone iframe{width:100%;aspect-ratio:390/844;border-radius:42px}.row.mid{justify-content:center}
@media (max-width:800px){.pf .scene{height:62vh;min-height:420px}}footer a,.older a{overflow-wrap:anywhere}.ph .sub.one{white-space:nowrap;font-size:min(18px,4.3vw)}#parts .tw table.t{min-width:0}
"""


def webp(src, out_dir, stem):
    im = Image.open(src).convert("RGB")
    full = im if im.width <= 2400 else im.resize((2400, round(2400 * im.height / im.width)), Image.LANCZOS)
    thumb = im.resize((1200, round(1200 * im.height / im.width)), Image.LANCZOS)
    full.save(os.path.join(out_dir, stem + ".webp"), quality=88, method=6); thumb.save(os.path.join(out_dir, stem + "_thumb.webp"), quality=82, method=6)
    return thumb.size


def figure(rel_dir, stem, size, name, cap, source):
    return ('<figure class="card"><button type="button" data-full="%s%s.webp" data-name="%s"><img src="%s%s_thumb.webp" alt="%s" loading="lazy" width="%d" height="%d" data-src="%s"></button>'
            '<figcaption><b>%s</b> %s<span class="cap">Source: %s</span></figcaption></figure>' % (rel_dir, stem, e(name), rel_dir, stem, e(cap), size[0], size[1], e(source), e(name), e(cap), e(source)))


def fmt_date(d, prec):
    M = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    if prec == "day":
        y, m, dd = d.split("-"); return "%d %s %s" % (int(dd), M[int(m) - 1], y)
    if prec == "month":
        y, m = d.split("-"); return "%s %s" % (M[int(m) - 1], y)
    if prec == "season":
        return d.replace("-", " to ")
    if prec == "approx":
        return "about " + d
    if prec == "before":
        return "before " + d
    return d


def wc_short(url, fallback):
    d = json.load(open(WC_JSON, encoding="utf-8"))
    u = re.sub(r"^https?://(www\.)?", "", url or "").lower()
    for w in d["entries"]:
        if u and any(m.lower() in u for m in w["match"]):
            return "Source: " + w["short"]
    return fallback


def timeline_html(key, d, jname):
    cats = json.dumps(d["categories"]); eras = d.get("eras", [])
    out = ['<section class="tl" id="tl-%s" data-cats="%s"><h3>%s</h3><p class="older">Scroll sideways or drag; arrow keys work when the timeline has focus. '
           'Grey italic events are draft (source not fully checked). Data: <a href="%sassets/data/%s">JSON</a>.</p><ol class="tl-list">' % (key, e(cats), e(d["title"]), "../", jname)]
    ei = -1
    for ev in d["events"]:
        y = int(re.match(r"\d{4}", ev["date"]).group(0))
        while ei + 1 < len(eras) and y >= eras[ei + 1]["from"]:
            ei += 1; out.append('<li class="tl-era" aria-hidden="true">%s</li>' % e(eras[ei]["label"]))
        cls = "tl-ev cat-%s%s%s" % (ev["category"], "" if ev["checked"] else " draft", " pivot" if ev.get("pivot") else "")
        extra = ""
        if ev.get("promised"):
            extra += '<span class="pv">promised: %s</span> ' % e(ev["promised"])
        if ev.get("delivered"):
            extra += '<span class="pv">delivered so far: %s</span> ' % e(ev["delivered"])
        out.append('<li id="%s" class="%s" data-cat="%s"><time>%s</time><b>%s</b><p>%s</p>%s<span class="where">%s</span><br><a class="src" href="%s">%s</a>%s</li>'
                   % (ev["id"], cls, ev["category"], e(fmt_date(ev["date"], ev["date_precision"])), e(ev["title"]), e(ev["text"]), extra,
                      e(d["categories"][ev["category"]]), e(ev["source_url"]), e(wc_short(ev["source_url"], ev["source_title"])), "" if ev["checked"] else ' <span class="tag">draft</span>'))
    out.append("</ol></section>")
    return "".join(out)


def wc_html(further):
    d = json.load(open(WC_JSON, encoding="utf-8"))
    def ent(w):
        s = e(w["text"])
        s = re.sub(r"\*([^*]+)\*", lambda m: "<i>" + m.group(1) + "</i>", s)
        s = re.sub(r"\s*\(month inferred\)", "", s); s = re.sub(r",? headline to check\.?", ".", s); s = re.sub(r"\s*\(byline [^)]*\)", "", s)
        s = re.sub(r"^[a-z0-9.-]+\.(com|org|net)\. ", "", s)
        s = re.sub(r"\s*\([0-9a-f]{32}\)", "", s)
        s = re.sub(r"Article of (\d{1,2} \w+ \d{4})\.", r"News report, \1.", s)
        s = re.sub(r"(https?://[^\s<]+?)(\.?)(?=\s|$)", lambda m: '<a href="%s">%s</a>%s' % (m.group(1), re.sub(r"^https?://(www\.)?([^/]+).*$", r"\2", m.group(1)), m.group(2)), s)
        return s
    if further:
        by = {w["key"]: w for w in d["entries"]}
        return '<ol class="src">' + "".join('<li>%s</li>' % ent(by[k]) for k, n in d["further"]) + "</ol>"
    out = []
    for g in d["groups"]:
        ws = sorted([w for w in d["entries"] if w["group"] == g], key=lambda w: re.sub(r"[^a-z ]", "", w["text"].lower()))
        out.append("<h3>%s</h3><ul class=\"wc\">" % e(re.sub(r"\s*\(v0\d\)", "", g)))
        for w in ws:
            dr = "draft" in w.get("note", "")
            out.append('<li>%s</li>' % ent(w))
        out.append("</ul>")
    return "".join(out)


def sources_html(spec):
    """<!--src:lane/rel.csv|lane/rel2.csv--> -> list of distinct sources (title, url, ids, checked state)"""
    import csv
    seen = {}
    for c in spec.split("|"):
        for r in csv.DictReader(open(os.path.join(LANE, c.strip()), encoding="utf-8")):
            k = (r["source_title"], r["url"])
            s = seen.setdefault(k, {"ids": [], "chk": set()}); s["ids"].append(r["id"]); s["chk"].add(r.get("checked", "").strip().lower())
    li = []
    for (title, url), s in sorted(seen.items(), key=lambda kv: kv[0][0].lower()):
        st = "checked" if s["chk"] == {"yes"} else "partly checked" if "yes" in s["chk"] or "partial" in s["chk"] else "not checked"
        u = ('<a href="%s">%s</a>' % (e(url), e(url))) if url.startswith("http") else e(url)
        li.append('<li>%s. %s</li>' % (e(title.rstrip(".")), u.replace('>%s</a>' % e(url), '>%s</a>' % e(re.sub(r"^https?://(www\.)?([^/]+).*$", r"\2", url)))))
    return '<ol class="src">' + "".join(li) + "</ol>"


def _unro(fn, path, exc):
    import stat, time
    os.chmod(path, stat.S_IWRITE); time.sleep(0.5)
    fn(path)


def build():
    meta = json.load(open(os.path.join(SRC, "page.json"), encoding="utf-8"))
    if os.path.isdir(PAGE):
        for k in range(6):  # network drive: a folder can stay busy for a moment
            try:
                shutil.rmtree(PAGE, onexc=_unro); break
            except PermissionError:
                import time; time.sleep(2)
        else:
            raise SystemExit("could not clear " + PAGE)
    os.makedirs(PAGE)
    open(os.path.join(PAGE, "a4.js"), "w", encoding="utf-8", newline="\n").write(LB_JS)
    open(os.path.join(PAGE, "a4.css"), "w", encoding="utf-8", newline="\n").write(A4_CSS)
    # images and files: page.json "images": [{page, src (lane-relative png), stem, name, cap, source}], "files": [{src, dst}]
    figs = {}
    for im in meta.get("images", []):
        d = os.path.join(PAGE, im["page"], "img"); os.makedirs(d, exist_ok=True)
        sz = webp(os.path.join(LANE, im["src"]), d, im["stem"])
        figs[im["stem"]] = figure("img/", im["stem"], sz, im["name"], im["cap"], im["source"])
    for f in meta.get("files", []):
        dst = os.path.join(PAGE, f["dst"]); os.makedirs(os.path.dirname(dst), exist_ok=True)
        if not os.path.exists(os.path.join(LANE, f["src"])):
            print("WARN missing file", f["src"]); continue
        shutil.copy2(os.path.join(LANE, f["src"]), dst)
        if dst.lower().endswith(".pdf"): pdf_nodates(dst)
    # shared assets (timeline component) and timeline data
    if os.path.isdir(os.path.join(SRC, "assets")):
        shutil.copytree(os.path.join(SRC, "assets"), os.path.join(PAGE, "assets"))
    shutil.copytree(os.path.join(LANE, "00_share", "site_src_v15", "perch"), os.path.join(PAGE, "perch"), dirs_exist_ok=True)  # v12: dashboard.html, kodama.html, assets
    tls = {}
    for tl in meta.get("timelines", []):
        d = json.load(open(os.path.join(LANE, tl["json"]), encoding="utf-8"))
        os.makedirs(os.path.join(PAGE, "assets", "data"), exist_ok=True)
        shutil.copy2(os.path.join(LANE, tl["json"]), os.path.join(PAGE, "assets", "data", os.path.basename(tl["json"])))
        tls[tl["key"]] = timeline_html(tl["key"], d, os.path.basename(tl["json"]))
    for pg in meta["pages"]:
        depth = 1 if pg["path"] else 0
        body = open(os.path.join(SRC, pg["src"]), encoding="utf-8").read()
        body = re.sub(r"<!--fig:([\w\-]+)-->", lambda m: figs[m.group(1)], body)
        body = body.replace("<!--wc:further-->", wc_html(True)).replace("<!--wc-->", wc_html(False))
        body = re.sub(r"<!--src:([^>]+?)-->", lambda m: sources_html(m.group(1)), body)
        body = re.sub(r"<!--tl:([\w\-]+)-->", lambda m: tls[m.group(1)], body)
        hd = head(pg["title"], pg["desc"], depth)
        if 'class="tl"' in body:
            hd = hd.replace("</head>", '<link rel="stylesheet" href="%sassets/tl.css"></head>' % ("../" * depth))
            body += '<script src="%sassets/tl.js"></script>' % ("../" * depth)
        out = (hd + nav(pg["path"], depth) + '<div class="wrap"><div class="ph"><h1>%s</h1><p class="sub%s">%s</p></div>' % (e(pg["h1"]), " one" if pg.get("foot") else "", e(pg["sub"]))
               + "\n" + body + "\n" + prevnext(pg["path"], depth) + "\n" + foot(depth, pg.get("foot", "")))
        assert out.count("<header") == 1 and out.count("<footer") == 1, "header or footer not once: " + pg["path"]
        d = os.path.join(PAGE, pg["path"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n").write(out)
    for old, new in GONE.items():
        d = os.path.join(PAGE, old); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n").write(
            '<!doctype html><html lang="en"><head><meta charset="utf-8">' + ROBOTS_META + '<meta http-equiv="refresh" content="0; url=../%s"><title>moved</title></head>'
            '<body><p>This page moved: <a href="../%s">ETT3-A4</a></p></body></html>\n' % (new, new))
    # ett3 index: add the A4 link (idempotent, between markers)
    ip = os.path.join(SITE, "index.html"); t = open(ip, encoding="utf-8").read()
    li = ('<!--a4:start--><li><div><a href="a4/"><strong>A4 · Experiment</strong></a> <span class="tag">draft</span><br>'
          'Applied nucleation: planted tree clusters on landfills (Fresh Kills, Kearny NJ) and a proposed test in North Brooklyn (4a, 4bk) · final review Wed Dec 16</div></li><!--a4:end-->')
    if "<!--a4:start-->" in t:
        t = re.sub(r"<!--a4:start-->.*?<!--a4:end-->", lambda m: li, t, flags=re.S)
    else:
        t = t.replace('<ul class="list">\n', '<ul class="list">\n' + li + "\n", 1)
    t = re.sub(r"<footer>Built [^<]*(?:<a href=\"https://github.com/laserpirate/ett3\">repo</a>)?</footer>", "", t)  # A4-10: no stamp, no repo link on the ett3 index
    if ".tag{" not in t:
        t = t.replace("</head>", "<style>.tag{display:inline-block;padding:0 6px;border:1px solid #767676;color:#767676;font-size:12px}</style></head>", 1)
    open(ip, "w", encoding="utf-8", newline="\n").write(t)



def stubs(pages):
    """one redirect stub per old page path; no other files under a4-experiment/"""
    for pg in pages:
        depth = 1 if pg["path"] else 0
        new = "../" * (depth + 1) + SLUG + "/" + pg["path"]
        canon = "https://laserpirate.github.io/ett3/" + SLUG + "/" + pg["path"]
        out = ('<!doctype html><html lang="en"><head><meta charset="utf-8">' + ROBOTS_META +
               '<meta http-equiv="refresh" content="0; url=%s"><link rel="canonical" href="%s"><title>%s (moved)</title></head>'
               '<body><p>This page moved: <a href="%s">%s</a></p></body></html>\n' % (new, canon, e(pg["title"]), new, e(pg["title"])))
        d = os.path.join(OLD, pg["path"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n").write(out)


def gate():
    global NAME_RX
    NAME_RX = scrub_tokens()
    if NAME_RX is None:
        raise SystemExit("GATE FAIL: no SCRUB_TOKENS in the lane secrets.env; refusing to gate without name tokens")
    bad = []; extra = None; total = 0
    targets = [os.path.join(SITE, "index.html")]
    for root, dirs, fs in [w for d0 in (PAGE, OLD) for w in os.walk(d0)]:
        for f in fs:
            targets.append(os.path.join(root, f))
    hrefs = []
    for p in targets:
        rp = os.path.relpath(p, SITE); b = open(p, "rb").read(); total += len(b) if rp != "index.html" else 0
        if NAME_RX.search(b.decode("latin-1")):
            bad.append("name token: %s (%s)" % (rp, NAME_RX.search(b.decode("latin-1")).group(0)))
        if extra and extra.search(b.decode("latin-1")):
            bad.append("scrub token: " + rp)
        if p.endswith((".html", ".js", ".css")):
            t = b.decode("utf-8")
            if LOCK_RX.search(t):
                bad.append("lock word: %s (%s)" % (rp, LOCK_RX.search(t).group(0)))
            for m in STAMP_RX.finditer("" if os.path.basename(p) in ("dashboard.html", "kodama.html") else t):  # v12: the PERCH pages hold script and font data, read by eye
                s = m.group(0)
                if s.startswith("1:") and not t[max(0, m.start() - 1):m.start()].isdigit():
                    continue  # map scale 1:50 etc
                bad.append("stamp or repo link: %s (%s)" % (rp, s))
            if re.search("[\u2013\u2014]", t):
                bad.append("em or en dash: " + rp)
            if p.endswith(".html"):
                if ROBOTS_META not in t:
                    bad.append("no noindex meta: " + rp)
                for m in re.finditer(r'(?<![\w-])(?:href|src|data-full)="([^"#]+)"', t):
                    u = m.group(1)
                    if re.match(r"^(https?:|data:|mailto:|javascript:|about:|blob:)", u):
                        continue
                    q = os.path.normpath(os.path.join(os.path.dirname(p), u.split("?")[0]))
                    if os.path.isdir(q):
                        q = os.path.join(q, "index.html")
                    if not os.path.exists(q):
                        bad.append("broken link: %s -> %s" % (rp, u))
                for m in re.finditer(r"<img [^>]*>", "" if os.path.basename(p) in ("dashboard.html", "kodama.html") else t):
                    if "data-src=" not in m.group(0):
                        bad.append("image without source line: %s %s" % (rp, m.group(0)[:80]))
        if p.lower().endswith(RAW_EXT) or os.path.basename(p).lower() == "secrets.env":
            bad.append("raw dataset or secrets file in the tree: " + rp)
        if re.search(rb"[A-Za-z]:[\\/]+_F26|[\\/]Users[\\/]+[^\\/\s\"']+[\\/]", b):
            bad.append("local path in file: " + rp)
        if p.lower().endswith((".pdf", ".svg", ".png", ".webp")) and re.search(rb"%%For|" + b"C:" + rb"(\\\\|/)Users", b):
            bad.append("path or %%For metadata: " + rp)
    mb = total / 1e6
    if mb > CAP_MB:
        bad.append("a4 + stubs over %.0f MB: %.1f" % (CAP_MB, mb))
    if bad:
        sys.exit("GATE FAIL\n" + "\n".join(bad))
    print("gate ok · a4 + a4-experiment stubs %.2f MB · %d files" % (mb, len(targets)))


if __name__ == "__main__":
    if sys.argv[1] == "build":
        build()
    gate()
