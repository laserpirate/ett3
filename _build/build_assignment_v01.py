# ett3 site · generic assignment page builder v01 (from build_a4_v01; config-driven)
# python _build/build_assignment_v01.py <config.yaml> build "<stamp>" [--out <dir>]   build (+ ett3 index link unless --out), then gate
# python _build/build_assignment_v01.py <config.yaml> gate [--out <dir>]
# Config files are YAML in JSON syntax (JSON is valid YAML; PyYAML is not required). See _build/config/a4.yaml.
# Name tokens: SCRUB_TOKENS in <lane>/secrets.env (outside the repo); the gate fails closed without them.
import glob, html, json, os, re, shutil, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(HERE)
CFG = json.load(open(sys.argv[1], encoding="utf-8"))
OUT = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else None
SLUG = CFG["slug"]; PAGE = OUT or os.path.join(SITE, SLUG)
LANE = CFG["lane"]
SRC = os.path.join(LANE, CFG["src"])
PFX = CFG.get("asset_prefix", SLUG.split("-")[0])
ROBOTS_META = '<meta name="robots" content="noindex, nofollow, noai, noimageai">'
NAV = [tuple(x) for x in CFG["nav"]]
NAME_RX = None  # built in gate() from SCRUB_TOKENS in the lane secrets.env (outside the repo); the mail domain is always added
LOCK_RX = re.compile(r"type=[\"']?password|\b(passwords?|passphrase|unlock|locked|encrypt\w*|decrypt\w*|staticrypt|crypto)\b", re.I)
CAP_MB = float(CFG.get("cap_mb", 40))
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


def head(title, desc, depth):
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' + ROBOTS_META +
            ('<title>%s</title><meta name="description" content="%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s">'
             '<meta property="og:type" content="website"><link rel="icon" href="data:,"><link rel="stylesheet" href="%sassets/site.css">'
             '<link rel="stylesheet" href="%s') % (e(title), e(desc), e(title), e(desc), "../" * (depth + 1), "../" * depth) + PFX + '.css"></head><body>\n')


def nav(cur, depth):
    up = "../" * depth
    return '<nav class="nav" aria-label="%s pages"' % e(CFG["short"]) + '>' + "".join(
        '<a href="%s"%s>%s</a>' % ((up + p) or "./", ' aria-current="page"' if p == cur else "", e(t)) for p, t in NAV) + "</nav>"


def foot(stamp, depth):
    return ('<footer>Built %s · ' + e(CFG["credit"]) + (' · draft for group review' if CFG.get("draft") else '') + ' · <a href="https://github.com/laserpirate/ett3">repo</a><br>'
            + e(CFG["software_line"]) + '</footer></div>\n'
            '<div id="lb" role="dialog" aria-label="Image viewer"><div class="bar"><span></span><button type="button" class="pv" aria-label="Previous">Prev</button>'
            '<button type="button" class="nx" aria-label="Next">Next</button><a class="full" href="#">full size</a><button type="button" class="x" aria-label="Close">Close</button></div>'
            '<div class="fig"><img alt="" data-src="lightbox"></div></div><script src="%s' + PFX + '.js"></script></body></html>\n') % (e(stamp), "../" * depth)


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
.tw{overflow-x:auto}.cmp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}.cmp>div{border:1px solid var(--rule);padding:12px 14px;background:var(--ground)}
.cmp h3{margin:0 0 8px;font-size:17px}.cmp p{margin:6px 0;font-size:15px}.src{font-size:13px;color:var(--contour)}.src li{margin-bottom:3px;word-break:break-word}
.fig2 .card img{aspect-ratio:auto;object-fit:contain}.card .cap{display:block;font-size:12px;color:var(--proxy)}
.box{border:1px solid var(--water);padding:12px 14px;margin:16px 0;font-size:15px}.box h3{margin:0 0 6px;font-size:16px}
.walk{counter-reset:w;list-style:none;padding:0}.walk li{border-left:3px solid var(--water);padding:6px 12px;margin:0 0 10px}.walk b{font-weight:600}
.wc{font-size:14px;padding-left:18px;max-width:900px}.wc li{margin-bottom:6px;word-break:break-word}.wc li.draft{color:var(--proxy)}
h3.cand{border-left:6px solid var(--accent);padding-left:8px}
@media (max-width:800px){.cmp{grid-template-columns:1fr}}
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
    d = json.load(open(os.path.join(LANE, CFG["works_cited_json"]), encoding="utf-8"))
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
    d = json.load(open(os.path.join(LANE, CFG["works_cited_json"]), encoding="utf-8"))
    def ent(w):
        s = e(w["text"])
        s = re.sub(r"\*([^*]+)\*", lambda m: "<i>" + m.group(1) + "</i>", s)
        s = re.sub(r"(https?://[^\s<]+?)(\.?)(?=\s|$)", lambda m: '<a href="%s">%s</a>%s' % (m.group(1), m.group(1), m.group(2)), s)
        return s
    if further:
        by = {w["key"]: w for w in d["entries"]}
        return '<ol class="src">' + "".join('<li>%s <span class="older">%s</span></li>' % (ent(by[k]), e(n)) for k, n in d["further"]) + "</ol>"
    out = []
    for g in d["groups"]:
        ws = sorted([w for w in d["entries"] if w["group"] == g], key=lambda w: re.sub(r"[^a-z ]", "", w["text"].lower()))
        out.append("<h3>%s</h3><ul class=\"wc\">" % e(g))
        for w in ws:
            dr = "draft" in w.get("note", "")
            out.append('<li%s>%s <span class="older">[%s%s]%s</span></li>' % (' class="draft"' if dr else "", ent(w), e(w["short"]),
                       ("; " + ", ".join(w["used"][:5]) + (" ..." if len(w["used"]) > 5 else "")) if w["used"] else "", (" " + e(w["note"])) if w.get("note") else ""))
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
        li.append('<li>%s. %s <span class="older">[%s; %s]</span></li>' % (e(title.rstrip(".")), u, ", ".join(s["ids"][:6]) + (" ..." if len(s["ids"]) > 6 else ""), st))
    return '<ol class="src">' + "".join(li) + "</ol>"


def _unro(fn, path, exc):
    import stat, time
    os.chmod(path, stat.S_IWRITE); time.sleep(0.5)
    fn(path)


def build(stamp):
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
    open(os.path.join(PAGE, PFX + ".js"), "w", encoding="utf-8", newline="\n").write(LB_JS)
    open(os.path.join(PAGE, PFX + ".css"), "w", encoding="utf-8", newline="\n").write(A4_CSS)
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
    # shared assets (timeline component) and timeline data
    if os.path.isdir(os.path.join(SRC, "assets")):
        shutil.copytree(os.path.join(SRC, "assets"), os.path.join(PAGE, "assets"))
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
        status = ('<span class="draft">Draft for group review</span> · ' if CFG.get("draft") else '') + e(CFG["credit"]) + ' · built ' + e(stamp)
        out = (hd + '<div class="wrap"><header><h1>%s</h1><p class="sub">%s</p>' % (e(pg["h1"]), e(pg["sub"]))
               + '<p class="status">' + status + '</p></header>'
               + nav(pg["path"], depth) + "\n" + body + "\n" + foot(stamp, depth))
        d = os.path.join(PAGE, pg["path"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n").write(out)
    if OUT:
        return  # temp build: never touch the live ett3 index
    ip = os.path.join(SITE, "index.html"); t = open(ip, encoding="utf-8").read()
    mk = PFX
    li = ('<!--%s:start--><li><div><a href="%s/"><strong>%s</strong></a>%s<br>%s</div></li><!--%s:end-->'
          % (mk, SLUG, e(CFG["title"]), ' <span class="tag">draft</span>' if CFG.get("draft") else "", e(CFG["index_line"]), mk))
    if "<!--%s:start-->" % mk in t:
        t = re.sub(r"<!--%s:start-->.*?<!--%s:end-->" % (mk, mk), lambda m: li, t, flags=re.S)
    else:
        t = t.replace('<ul class="list">\n', '<ul class="list">\n' + li + "\n", 1)
    if ".tag{" not in t:
        t = t.replace("</head>", "<style>.tag{display:inline-block;padding:0 6px;border:1px solid #767676;color:#767676;font-size:12px}</style></head>", 1)
    open(ip, "w", encoding="utf-8", newline="\n").write(t)

def gate():
    global NAME_RX
    NAME_RX = scrub_tokens()
    if NAME_RX is None:
        raise SystemExit("GATE FAIL: no SCRUB_TOKENS in the lane secrets.env; refusing to gate without name tokens")
    bad = []; extra = None; total = 0
    targets = [] if OUT else [os.path.join(SITE, "index.html")]
    for root, dirs, fs in os.walk(PAGE):
        for f in fs:
            targets.append(os.path.join(root, f))
    hrefs = []
    for p in targets:
        rp = os.path.relpath(p, os.path.dirname(PAGE)); b = open(p, "rb").read(); total += len(b) if rp != "index.html" else 0
        if NAME_RX.search(b.decode("latin-1")):
            bad.append("name token: %s (%s)" % (rp, NAME_RX.search(b.decode("latin-1")).group(0)))
        if extra and extra.search(b.decode("latin-1")):
            bad.append("scrub token: " + rp)
        if p.endswith((".html", ".js", ".css")):
            t = b.decode("utf-8")
            if LOCK_RX.search(t):
                bad.append("lock word: %s (%s)" % (rp, LOCK_RX.search(t).group(0)))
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
                    if not os.path.exists(q) and OUT:  # temp build: shared files above the page live in the site
                        live = os.path.join(SITE, SLUG)
                        q2 = os.path.normpath(os.path.join(os.path.normpath(os.path.dirname(p)).replace(os.path.normpath(PAGE), os.path.normpath(live)), u.split("?")[0]))
                        if not q2.startswith(os.path.normpath(live)) and os.path.exists(q2):
                            continue
                    if not os.path.exists(q):
                        bad.append("broken link: %s -> %s" % (rp, u))
                for m in re.finditer(r"<img [^>]*>", t):
                    if "data-src=" not in m.group(0):
                        bad.append("image without source line: %s %s" % (rp, m.group(0)[:80]))
        if p.lower().endswith((".pdf", ".svg", ".png", ".webp")) and re.search(rb"%%For|C:\\\\Users|C:/Users", b):
            bad.append("path or %%For metadata: " + rp)
    mb = total / 1e6
    if mb > CAP_MB:
        bad.append("%s over %.0f MB: %.1f" % (SLUG, CAP_MB, mb))
    if bad:
        sys.exit("GATE FAIL\n" + "\n".join(bad))
    print("gate ok · %s %.2f MB · %d files" % (os.path.basename(PAGE), mb, len(targets)))


if __name__ == "__main__":
    if sys.argv[2] == "build":
        build(sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != "--out" else "")
    gate()
