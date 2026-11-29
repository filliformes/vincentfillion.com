# -*- coding: utf-8 -*-
"""Static site generator for vincentfillion.com. Python 3 stdlib only.

    python tools/build.py

Writes /fr/*.html, /en/*.html (one page per project with photos), the root
redirect, 404 and the old Wix URLs. Text lives in tools/content.py.

Look: a fixed instrument-like frame (corner readouts), page titles drawn as a
field of dots by assets/js/main.js (real text stays in the <h1> for search
engines and screen readers), and a home page that behaves like Palinopsia:
the cursor burns colour into the photo, and it fades like an afterimage.
"""
import datetime
import html
import json
from pathlib import Path

import content as C
from autolink import autolink

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("fr", "en")
YEAR = datetime.date.today().year
GH = f"https://github.com/{C.SITE['github']}"
CAT_VAR = {"synth": "--c-synth", "drum": "--c-drum", "fx": "--c-fx", "midi": "--c-midi", "loop": "--c-loop"}


def asset_v(rel):
    """Short content hash for cache-busting: a changed file gets a new URL, so browsers never mix old CSS with new HTML."""
    import hashlib
    return hashlib.md5((ROOT / rel).read_bytes()).hexdigest()[:8]


def t(v, lang):
    return v[lang] if isinstance(v, dict) else v


def esc(s):
    return html.escape(s, quote=True)


def page(key):
    for k, fr, en, lfr, len_, nav in C.PAGES:
        if k == key:
            return {"fr": fr, "en": en, "label_fr": lfr, "label_en": len_, "nav": nav}
    raise KeyError(key)


def slug(key, lang):
    return page(key)[lang]


def label(key, lang):
    return page(key)["label_" + lang]


def href(key, lang):
    return slug(key, lang) + ".html"


def other(lang):
    return "en" if lang == "fr" else "fr"


def project_pages():
    """Projects that get their own page: the ones with photos."""
    return [p for p in C.PROJECTS if p.get("img")]


def proj_href(pid):
    return f"{pid}.html"


def fr_en(lang, fr, en):
    return fr if lang == "fr" else en


# --------------------------------------------------------------------- shell
def head(lang, title, path, alt_path, desc=None, seed="home", theme="light"):
    desc = desc or C.META_DESC[lang]
    base = C.SITE["url"]
    fr_path, en_path = (path, alt_path) if lang == "fr" else (alt_path, path)
    return f"""<!doctype html>
<html lang="{lang}" data-seed="{esc(seed)}" data-theme="{theme}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="Vincent Fillion">
<link rel="canonical" href="{base}/{lang}/{path}">
<link rel="alternate" hreflang="fr" href="{base}/fr/{fr_path}">
<link rel="alternate" hreflang="en" href="{base}/en/{en_path}">
<link rel="alternate" hreflang="x-default" href="{base}/fr/{fr_path}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{base}/assets/media/hero.webp">
<meta property="og:locale" content="{'fr_CA' if lang == 'fr' else 'en_CA'}">
<script>document.documentElement.classList.add('js');try{{localStorage.setItem('vf-lang','{lang}')}}catch(e){{}}</script>
<link rel="preconnect" href="https://api.fontshare.com">
<link rel="preconnect" href="https://cdn.fontshare.com" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=switzer@400,500,700,800&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fragment+Mono&display=swap">
<link rel="stylesheet" href="../assets/css/style.css?v={asset_v("assets/css/style.css")}">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<script src="../assets/js/main.js?v={asset_v("assets/js/main.js")}" defer></script>
</head>
<body>
<a class="skip" href="#main">{C.UI['skip'][lang]}</a>
"""


def frame(lang, active, alt_href, readout):
    """Fixed instrument frame: name top left, nav top right, readouts in the bottom corners."""
    links = "".join(
        f'<a href="{href(k, lang)}"{" aria-current=page" if k == active else ""}>{esc(label(k, lang))}</a>'
        for k, *_rest in C.PAGES if page(k)["nav"])
    return f"""<header class="frame">
  <a class="mark" href="{href('home', lang)}">vincent fillion</a>
  <nav class="nav" id="nav">{links}<a class="lang" href="../{other(lang)}/{alt_href}" hreflang="{other(lang)}" lang="{other(lang)}" data-lang="{other(lang)}">{other(lang)}</a></nav>
  <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav" data-close="{C.UI['close'][lang]}">{C.UI['menu'][lang]}</button>
</header>
<div class="hud hud-bl" aria-hidden="true">{readout}</div>
<div class="hud hud-br" aria-hidden="true">MTL <time id="clock">--:--:--</time></div>
<main id="main">
"""


def footer(lang):
    social = "".join(f'<a href="{u}" rel="me noopener">{n.lower()}</a>' for n, u in C.SITE["social"])
    return f"""</main>
<footer class="foot">
  <a href="mailto:{C.SITE['email']}">{C.SITE['email']}</a>
  <span class="foot-links">{social}</span>
  <span>© {YEAR} Vincent Fillion</span>
</footer>
</body>
</html>
"""


def img(key, alt, cls="", sizes="100vw", lazy=True, full=False):
    loading = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    src = f"../assets/media/{key}.webp" if full else f"../assets/media/{key}-sm.webp"
    return (f'<img class="{cls}" src="{src}" srcset="../assets/media/{key}-sm.webp 720w, ../assets/media/{key}.webp 2000w" '
            f'sizes="{sizes}" alt="{esc(alt)}"{loading}>')


def dots(text, tag="h1", cls=""):
    """A title the JS redraws as a field of dots. The text stays real for search and screen readers."""
    return f'<{tag} class="dots {cls}" data-text="{esc(text)}"><span>{esc(text)}</span></{tag}>'


def page_head(title, lede=None, crumb=None):
    c = f'<p class="crumb">{crumb}</p>' if crumb else ""
    l = f'<p class="lede">{lede}</p>' if lede else ""
    return f'<section class="wrap head">{dots(title)}{l}{c}</section>'


SENT = __import__("re").compile(r"(?<!dir\.)(?<=[.!?»])\s+(?=[A-ZÀ-ÖØ-Þ«(])")


def two_lines(text):
    """A block of exactly two sentences gets one sentence per line."""
    parts = SENT.split(text.strip())
    return "<br>".join(parts) if len(parts) == 2 else text


def work_tile(p, lang, sizes="(min-width: 900px) 33vw, 100vw"):
    return f"""<a class="work" href="{proj_href(p['id'])}">
      <span class="work-img" style="--ghost:url('../assets/media/{p['img']}-sm.webp')">{img(p['img'], p['title'], sizes=sizes)}</span>
      <span class="work-t">{esc(p['title'])}</span>
      <span class="work-m">{esc(t(p['year'], lang))}, {esc(t(p['format'], lang))}</span>
    </a>"""


# ---------------------------------------------------------------------- pages
def page_home(lang):
    H = C.HOME
    byid = {p["id"]: p for p in C.PROJECTS}
    works = "".join(work_tile(byid[i], lang, sizes="(min-width: 900px) 25vw, 50vw") for i in H["featured"])
    rows = dates_sorted()
    latest = [e for e in reversed(rows) if is_upcoming(e)][:1] + [e for e in rows if not is_upcoming(e)][:4]
    news = "".join(date_row(e, lang, compact=True) for e in latest)
    alt = fr_en(lang, "Vincent Fillion joue OCTOCOSM[E]", "Vincent Fillion playing OCTOCOSM[E]")
    hint = fr_en(lang, "bougez : l'image persiste", "move: the image lingers")
    sound = fr_en(lang, "son", "sound")
    readout = f'<button class="sound" id="sound" type="button" aria-pressed="false">{sound} <i>off</i></button> · {hint}'
    return head(lang, t(H["title"], lang), "index.html", "index.html", theme="dark") + frame(lang, "home", "index.html", readout) + f"""
<section class="stage">
  <canvas class="palin" data-src="../assets/media/hero.webp" aria-hidden="true"></canvas>
  <noscript>{img('hero', alt, 'stage-img', lazy=False, full=True)}</noscript>
  <div class="stage-text">
    {dots('vincent fillion', 'h1', 'huge')}
    <p class="stage-sub">{t(H['statement'], lang)}</p>
  </div>
</section>
<section class="wrap block">
  <div class="row-head"><h2>{C.UI['selected'][lang]}</h2><a href="{href('projects', lang)}">{C.UI['all_projects'][lang]} →</a></div>
  <div class="works works-4">{works}</div>
</section>
<section class="wrap block">
  <div class="row-head"><h2>{t(H['now_title'], lang)}</h2><a href="{href('dates', lang)}">{fr_en(lang, 'toutes les dates', 'all dates')} →</a></div>
  <ul class="dates">{news}</ul>
</section>
""" + footer(lang)


MONTHS = {
    "fr": ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."],
    "en": ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."],
}


def fmt_date(d, lang, with_year=True):
    """'2026-11-19' -> '19 nov. 2026' (fr) / 'Nov. 19, 2026' (en); '2018-11' -> 'nov. 2018'."""
    parts = d.split("-")
    y, m = parts[0], MONTHS[lang][int(parts[1]) - 1]
    if len(parts) == 2:
        return f"{m} {y}" if with_year else m
    day = int(parts[2])
    if lang == "fr":
        return f"{day} {m} {y}" if with_year else f"{day} {m}"
    return f"{m} {day}, {y}" if with_year else f"{m} {day}"


def fmt_range(e, lang):
    s, end = e["start"], e.get("end")
    if not end:
        return fmt_date(s, lang)
    same_month = s[:7] == end[:7]
    if s[:4] != end[:4]:
        return f"{fmt_date(s, lang)} {'au' if lang == 'fr' else 'to'} {fmt_date(end, lang)}"
    if lang == "fr":
        if same_month:
            return f"{int(s[8:])}-{fmt_date(end, lang)}"
        return f"{fmt_date(s, lang, False)} au {fmt_date(end, lang)}"
    if same_month:
        return f"{fmt_date(s, lang, False)}-{int(end[8:])}, {end[:4]}"
    return f"{fmt_date(s, lang, False)} to {fmt_date(end, lang)}"


def dates_sorted():
    return sorted(C.DATES, key=lambda e: e["start"], reverse=True)


def is_upcoming(e):
    today = datetime.date.today().isoformat()
    return (e.get("end") or e["start"]) >= today[:len(e.get("end") or e["start"])]


def date_row(e, lang, compact=False):
    links = "".join(f'<a href="{u}" rel="noopener">{esc(n)} ↗</a>' for n, u in e.get("links", []))
    note = "" if compact or not e.get("note") else f'<p class="note">{esc(t(e["note"], lang))}</p>'
    return f"""<li class="date-row">
      <span class="date">{fmt_range(e, lang)}</span>
      <div class="date-main"><b>{esc(e['title'])}</b> <span class="what">{t(e['what'], lang)}</span>{note}</div>
      <span class="where">{esc(t(e['where'], lang))}</span>
      <span class="links">{links}</span>
    </li>"""


def page_dates(lang):
    D = C.DATES_UI
    rows = dates_sorted()
    up = [e for e in rows if is_upcoming(e)]
    past = [e for e in rows if not is_upcoming(e)]
    sections = ""
    if up:
        sections += f'<section class="wrap dates-sec"><div class="row-head"><h2>{t(D["upcoming"], lang)}</h2></div><ul class="dates">' + \
            "".join(date_row(e, lang) for e in reversed(up)) + "</ul></section>"
    years = []
    for e in past:
        y = e["start"][:4]
        if y not in years:
            years.append(y)
    for y in years:
        sections += f'<section class="wrap dates-sec"><div class="row-head"><h2>{y}</h2></div><ul class="dates">' + \
            "".join(date_row(e, lang) for e in past if e["start"][:4] == y) + "</ul></section>"
    bands = f"""<section class="wrap block"><p class="say bands">{esc(t(D['bands'], lang))}
      <a href="https://lewinstonband.com/{'spectacles/' if lang == 'fr' else 'en/home/'}" rel="noopener">{esc(t(D['bands_link'], lang))} ↗</a>{" " + esc(t(D["bands_and"], lang)) + " (" + ", ".join(f'<a href="{u}" rel="noopener">{n} ↗</a>' for n, u in D["pds_links"]) + ")."}</p></section>"""
    readout = fr_en(lang, f"{len(past)} dates passées, {len(up)} à venir", f"{len(past)} past dates, {len(up)} upcoming")
    return head(lang, "Dates · Vincent Fillion", href("dates", lang), href("dates", other(lang)), seed="dates") \
        + frame(lang, "dates", href("dates", other(lang)), readout) + page_head("dates", esc(t(D["lede"], lang))) \
        + sections + bands + footer(lang)


def note_line(p, lang):
    """A project's optional second line, in italics."""
    if not p.get("note"):
        return ""
    return f'<span class="ctx">{t(p["note"], lang)}</span>'


def page_projects(lang):
    tiles = "".join(work_tile(p, lang) for p in project_pages())
    def other_row(p):
        shown = "".join(f"<li>{esc(t(s, lang))}</li>" for s in p.get("shown", []))
        links = list(p.get("press", []))
        if p.get("link"):
            host = p["link"].split("/")[2].replace("www.", "")
            links.insert(0, ("GitHub" if "github" in host else host, p["link"]))
        linkhtml = "".join(f'<a href="{u}" rel="noopener">{esc(n)} ↗</a>' for n, u in links)
        return f"""<article class="other" id="{p['id']}">
      <span class="date">{esc(t(p['year'], lang))}</span>
      <h3>{esc(p['title'])}</h3>
      <div><p class="meta">{esc(t(p['format'], lang))}</p><p>{two_lines(t(p['text'], lang))}{note_line(p, lang)}</p>
      {f'<ul class="shown">{shown}</ul>' if shown else ''}{f'<p class="links">{linkhtml}</p>' if linkhtml else ''}</div>
    </article>"""
    by_id = {p["id"]: p for p in C.PROJECTS}
    for_others = [by_id[i] for i in C.FOR_OTHERS if i in by_id and not by_id[i].get("img")]
    rows = [other_row(p) for p in C.PROJECTS if not p.get("img") and p["id"] not in C.FOR_OTHERS]
    rows_for = [other_row(p) for p in for_others]
    title = label("projects", lang)
    readout = fr_en(lang, f"{len(C.PROJECTS)} projets, 2017-{YEAR}", f"{len(C.PROJECTS)} projects, 2017-{YEAR}")
    return head(lang, f"{title} · Vincent Fillion", href("projects", lang), href("projects", other(lang)), seed="projects") \
        + frame(lang, "projects", href("projects", other(lang)), readout) \
        + page_head(title, fr_en(lang, "art sonore, installation, performance, vidéomusique, théâtre", "sound art, installation, performance, videomusic, theatre")) + f"""
<section class="wrap block"><div class="row-head"><h2>{fr_en(lang, 'œuvres', 'works')}</h2></div><div class="works works-3">{tiles}</div></section>
<section class="wrap block">
  <div class="row-head"><h2>{C.UI['others'][lang]}</h2></div>
  <div class="others">{''.join(rows)}</div>
</section>
<section class="wrap block">
  <div class="row-head"><h2>{C.UI['for_others'][lang]}</h2></div>
  <div class="others">{''.join(rows_for)}</div>
</section>
""" + footer(lang)


def page_project(p, lang):
    """One page per project with photos. OCTOCOSM[E] adds its long text, credits and press."""
    pid = p["id"]
    is_octo = pid == "octocosme"
    O = C.OCTOCOSME
    if is_octo:
        body = "".join(f"<p>{esc(x)}</p>" for x in O["body"][lang])
        spec = "".join(f"<div><dt>{esc(t(k, lang))}</dt><dd>{esc(t(v, lang))}</dd></div>" for k, v in O["meta"])
        gallery_keys, lead = O["gallery"], "octocosme-1"
    else:
        cartel = "".join("<p>" + esc(t(x, lang)).replace("\n", "<br>") + "</p>" for x in p.get("cartel", []) if t(x, lang))
        if cartel:
            cartel = '<div class="cartel">' + cartel + '</div>'
        body = f"<p>{two_lines(t(p['text'], lang))}{note_line(p, lang)}</p>{cartel}"
        spec = f"<div><dt>{fr_en(lang, 'année', 'year')}</dt><dd>{esc(t(p['year'], lang))}</dd></div>" \
               f"<div><dt>format</dt><dd>{esc(t(p['format'], lang))}</dd></div>"
        if p.get("materials"):
            spec += f"<div><dt>{fr_en(lang, 'matériaux', 'materials')}</dt><dd><i>{esc(t(p['materials'], lang))}</i></dd></div>"
        gallery_keys, lead = p.get("gallery", []), p["img"]
    shown = "".join(f"<li>{esc(t(s, lang))}</li>" for s in p.get("shown", []))
    if shown and not is_octo:
        spec += f"<div><dt>{C.UI['shown'][lang]}</dt><dd><ul class='shown'>{shown}</ul></dd></div>"
    press = list(p.get("press", []))
    if p.get("link"):
        press.append(("GitHub" if "github" in p["link"] else p["link"].split("/")[2], p["link"]))
    if is_octo:
        press = [(f"{src} : {ttl}" if lang == "fr" else f"{src}: {ttl}", u) for src, ttl, u in O["press"]]
    press_html = ""
    if press:
        press_html = f'<section class="wrap block split"><h2>{C.UI["press"][lang]}</h2><ul class="list-links">' + \
            "".join(f'<li><a href="{u}" rel="noopener">{esc(n)} ↗</a></li>' for n, u in press) + "</ul></section>"
    credits = ""
    if is_octo:
        # credits on the left, press and links on the right, funders underneath: no empty columns
        links = "".join(f'<li><a href="{u}" rel="noopener">{esc(n)} ↗</a></li>' for n, u in press)
        credits = f'<section class="wrap block duo"><div><h2>{C.UI["credits"][lang]}</h2><dl class="spec">' + \
            "".join(f"<div><dt>{esc(n)}</dt><dd>{esc(t(r, lang))}</dd></div>" for n, r in O["credits"]) + "</dl></div>" + \
            f'<div><h2>{C.UI["press"][lang]}</h2><ul class="list-links">{links}</ul></div></section>'
        credits += f"""<section class="wrap support"><p>{esc(t(O['support'], lang))}</p>
  <img class="cca" src="../assets/media/cca-black-{lang}.png" alt="{fr_en(lang, 'Conseil des arts du Canada', 'Canada Council for the Arts')}" loading="lazy"></section>"""
    gallery = ""
    if gallery_keys:
        pc = p.get("photo_credits", {})
        # one photographer for every photo: a single credit line under the grid instead of one per photo
        one = len(gallery_keys) > 1 and all(g in pc for g in gallery_keys) and len({pc[g] for g in gallery_keys}) == 1
        gallery = f'<section class="wrap gallery" data-n="{len(gallery_keys)}">' + "".join(
            f'<figure>{img(g, p["title"], sizes="(min-width: 900px) 33vw, 100vw")}'
            + (f'<figcaption>{fr_en(lang, "photo : ", "photo: ")}{esc(pc[g])}</figcaption>' if g in pc and not one else "")
            + '</figure>' for g in gallery_keys) + "</section>"
        if one:
            gallery += f'<p class="wrap gallery-credit">{fr_en(lang, "photos : ", "photos: ")}{esc(pc[gallery_keys[0]])}</p>'
    video = ""
    # a work with a video: the main image is its thumbnail; a click swaps it for the player (main.js)
    lead_video = p.get("video", {}).get("drive", "")
    play = ""
    if lead_video:
        play = (f'<button class="lead-play" type="button" data-drive="{lead_video}" data-title="{esc(p["title"])}" '
                f'aria-label="{fr_en(lang, "lire la vidéo", "play the video")}"><span aria-hidden="true">▶</span></button>')
    if p.get("bandcamp"):
        video += (f'<section class="wrap video"><iframe class="bc-player" title="{esc(p["title"])}" loading="lazy" '
                  f'src="https://bandcamp.com/EmbeddedPlayer/album={p["bandcamp"]}/size=large/bgcol=ffffff/linkcol=e2401c/tracklist=true/artwork=small/transparent=true/" seamless></iframe></section>')
    crumb = f'<a href="{href("projects", lang)}">← {C.UI["back_projects"][lang]}</a>'
    readout = f"{esc(p['title'])}, {esc(t(p['year'], lang))}"
    return head(lang, f"{p['title']} · Vincent Fillion", proj_href(pid), proj_href(pid), desc=t(p["format"], lang), seed=pid) \
        + frame(lang, "projects", proj_href(pid), readout) \
        + page_head(p["title"], f"{esc(t(p['year'], lang))}, {esc(t(p['format'], lang))}", crumb) + f"""
<figure class="wrap lead{' has-video' if lead_video else ''}"{f' style="--focus:{p["focus"]}"' if p.get("focus") else ''}>{img(lead, p['title'], lazy=False, full=True)}{play}{f'<figcaption>{esc(t(p["credit"], lang))}</figcaption>' if p.get("credit") else ''}</figure>
<section class="wrap block split"><dl class="spec">{spec}</dl><div class="prose">{body}</div></section>
{video}{gallery}{credits or press_html}
""" + footer(lang)


def release_card(r, lang, small=False):
    cover = f"https://f4.bcbits.com/img/a{r['art']}_16.jpg"
    meta = r["year"] + (f", {esc(r['label'])}" if r.get("label") else "")
    award = f'<span class="award">{esc(t(r["award"], lang))}</span>' if r.get("award") else ""
    role = "" if small else f'<span class="rel-role">{esc(t(r["role"], lang))}</span>'
    listen = C.UI["listen"][lang]
    return f"""<article class="rel" data-{'track' if r.get('track') else 'album'}="{r['album']}">
      <div class="cover"><img src="{cover}" alt="{esc(r['artist'])}, {esc(r['title'])}" loading="lazy" decoding="async" width="700" height="700">
        <button class="cover-play" type="button" aria-label="{listen} : {esc(r['artist'])}, {esc(r['title'])}">▶ {listen}</button></div>
      <a class="rel-t" href="{r['url']}" rel="noopener">{esc(r['title'])}</a>
      <span class="rel-a">{esc(r['artist'])}</span>
      <span class="rel-m">{meta}</span>{role}{award}
    </article>"""


def page_music(lang):
    M = C.MUSIC
    groups = []
    for g in M["groups"]:
        cards = "".join(release_card(r, lang) for r in g["items"])
        ttl = esc(t(g["title"], lang))
        if g.get("link"):
            ttl = f'<a href="{g["link"]}" rel="noopener">{ttl} ↗</a>'
        role = f'<p class="group-role">{esc(t(g["role"], lang)).replace(chr(10), "<br>")}</p>' if g.get("role") else ""
        groups.append(f'<section class="wrap block"><div class="row-head"><h2>{ttl}</h2>{role}</div><div class="releases">{cards}</div></section>')
    n = sum(len(g["items"]) for g in M["groups"])
    title = fr_en(lang, "projets musicaux", "music projects")
    readout = fr_en(lang, f"{n} parutions", f"{n} releases")
    return head(lang, f"{label('music', lang).capitalize()} · Vincent Fillion", href("music", lang), href("music", other(lang)), seed="music") \
        + frame(lang, "music", href("music", other(lang)), readout) + page_head(title, esc(t(M["intro"], lang))) + "".join(groups) + footer(lang)


def studio_credits():
    out = [r for g in C.MUSIC["groups"] for r in g["items"] if any(k in r["role"]["fr"] for k in ("mix", "matri"))]
    return sorted(out, key=lambda r: r["year"], reverse=True)[:6]


def page_studio(lang):
    S = C.STUDIO
    def service(sv):
        desc = esc(t(sv["desc"], lang))
        if sv.get("link"):
            label, url = sv["link"]
            desc = desc.replace("{link}", f'<a href="{url}">{esc(label)}</a>')
        credits = t(sv["credits"], lang)
        more = f'<span class="ctx">{esc(credits)}</span>' if credits else ""
        return f'<div><dt>{esc(t(sv["name"], lang))}</dt><dd>{desc} <span class="tools">{esc(t(sv["tools"], lang))}</span>{more}</dd></div>'
    services = "".join(service(sv) for sv in S["services"])
    creds = "".join(release_card(r, lang, small=True) for r in studio_credits())
    bn, bu = S["base_link"]
    lede = fr_en(lang, "mixage, matriçage, réalisation, vj, développement. ", "mixing, mastering, production, vj, development. ") + esc(t(S["intro"], lang)) \
        + f' {esc(t(S["base"], lang))} <a href="{bu}" rel="noopener">{bn} ↗</a>.' 
    return head(lang, "Studio · Vincent Fillion", href("studio", lang), href("studio", other(lang)), seed="studio") \
        + frame(lang, "studio", href("studio", other(lang)), fr_en(lang, "Méduse Audio, Montréal", "Méduse Audio, Montréal")) \
        + page_head("studio", lede) + f"""
<section class="wrap block"><div class="row-head"><h2>services</h2></div><dl class="spec services">{services}</dl></section>
<section class="wrap block">
  <div class="row-head"><h2>{esc(t(S['credits_title'], lang))}</h2><a href="{href('music', lang)}">{esc(t(S['credits_more'], lang))} →</a></div>
  <div class="releases releases-6">{creds}</div>
</section>
<section class="wrap block"><p class="say">{esc(t(S['rates'], lang))} <a href="mailto:{C.SITE['email']}">{C.SITE['email']}</a></p></section>
""" + footer(lang)


def page_lab(lang):
    L = C.LAB
    def inst_name(it):
        if not it.get("repo"):                       # private or unreleased: no link, a status instead
            pend = f' data-pending-repo="{it["pending_repo"]}" data-url="{GH}/{it["pending_repo"]}"' if it.get("pending_repo") else ""
            return f'<span class="pending"{pend}>{esc(it["name"])} <span class="stars">{esc(t(it["tag"], lang))}</span></span>'
        return f'<a href="{GH}/{it["repo"]}" rel="noopener">{esc(it["name"])}</a> <span class="stars" data-repo="{it["repo"]}"></span>'
    inst = "".join(f"""<div><dt>{inst_name(it)}</dt>
      <dd>{esc(t(it['text'], lang))} <span class="meta">{esc(it['stack'])}</span>{note_line(it, lang)}</dd></div>""" for it in C.INSTRUMENTS)
    mdata = json.load(open(ROOT / "tools" / "modules_data.json", encoding="utf-8"))
    mods = []
    for name, cat, code, desc in C.MODULES:
        d = mdata.get(name, {})
        mods.append({"name": name, "cat": cat, "code": code, "desc": t(desc, lang), "repo": f"{GH}/{name}-move",
                     "abbrev": d.get("abbrev") or name.upper(), "knobs": d.get("knobs", []), "pages": d.get("pages", [])})
    move_json = json.dumps({"modules": mods, "ui": t(L["move_ui"], lang)}, ensure_ascii=False).replace("</", "<\\/")
    knobs = "".join(f'<div class="mknob" tabindex="0" role="slider" aria-label="knob {k + 1}" style="--v:.5"><span class="mk-cap"></span><span class="mk-l"></span></div>' for k in range(8))
    padbtns = "".join(f'<button class="mpad" type="button" aria-label="pad {k + 1}"></button>' for k in range(32))
    steps = "".join('<span class="mstep"></span>' for _ in range(16))
    groups = ""
    for c in ("synth", "drum", "fx", "midi", "loop"):
        btns = "".join(f'<button type="button" data-mod="{n}" aria-pressed="false">{esc(n)}</button>' for n, cc, _, _ in C.MODULES if cc == c)
        groups += f'<div class="mgroup" style="--kc:var({CAT_VAR[c]})"><p class="meta">{esc(t(L["cats"][c], lang))}</p>{btns}</div>'
    title = "filliformes"
    readout = fr_en(lang, f"{len(C.MODULES)} modules, {len(C.INSTRUMENTS)} instruments, tout est libre", f"{len(C.MODULES)} modules, {len(C.INSTRUMENTS)} instruments, all open source")
    return head(lang, f"{label('lab', lang).capitalize()} · Filliformes · Vincent Fillion", href("lab", lang), href("lab", other(lang)), seed="lab") \
        + frame(lang, "lab", href("lab", other(lang)), readout) + page_head(title, t(L["intro"], lang)) + f"""
<section class="wrap block">
  <div class="row-head"><h2>{esc(t(L['pads_title'], lang))}</h2><span class="meta">{esc(t(L['move_hint'], lang))}</span></div>
  <div class="move-wrap">
    <div class="move" id="move">
      <div class="mv-screen"><canvas class="oled-px" width="128" height="64" aria-hidden="true"></canvas></div>
      <div class="mknobs">{knobs}</div>
      <div class="mvol" data-v="0.7" style="--v:.7" aria-label="volume"><span class="mk-cap"></span></div>
      <div class="mv-left">
        <div class="mjog" role="slider" tabindex="0" aria-label="jog: module"><span class="mk-cap"></span></div>
        <div class="mv-pair"><span class="mround" aria-hidden="true">‹</span><span class="mround" aria-hidden="true">≡</span></div>
      </div>
      <div class="mv-tracks" aria-hidden="true"><i style="--tc:#ff3b30"></i><i style="--tc:#ffd60a"></i><i style="--tc:#2e9bff"></i><i style="--tc:#a259ff"></i></div>
      <div class="move-pads">{padbtns}</div>
      <div class="mv-right" aria-hidden="true">{''.join('<span class="mround"></span>' for _ in range(8))}</div>
      <div class="mv-transport"><button class="mround mplay" type="button" aria-label="play">▶</button><span class="mround" aria-hidden="true">●</span></div>
      <div class="move-steps">{steps}</div>
      <div class="mv-arrows">
        <button class="mbtn mjog-l" type="button" aria-label="previous module">‹</button>
        <button class="mbtn moct-u" type="button" aria-label="octave up">+</button>
        <button class="mbtn moct-d" type="button" aria-label="octave down">−</button>
        <button class="mbtn mjog-r" type="button" aria-label="next module">›</button>
      </div>
    </div>
    <aside class="move-info">
      <p class="move-name">—</p><p class="move-desc"></p><a class="move-repo" hidden rel="noopener" target="_blank">GitHub ↗</a>
      <div class="move-list" id="move-list">{groups}</div>
    </aside>
  </div>
  <script type="application/json" id="move-data">{move_json}</script>
  <script src="../assets/js/move.js?v={asset_v("assets/js/move.js")}" defer></script>
</section>
<section class="wrap block"><div class="row-head"><h2>{esc(t(L['instruments_title'], lang))}</h2><a href="{GH}" rel="me noopener">github.com/{C.SITE['github']} ↗</a></div>
  <dl class="spec">{inst}</dl></section>
""" + footer(lang)


def page_about(lang):
    A = C.ABOUT
    facts = "".join(f"<div><dt>{esc(t(k, lang))}</dt><dd>{esc(t(v, lang)).replace(chr(10), '<br>')}</dd></div>" for k, v in A["facts"])
    body = "".join(f"<p>{esc(p)}</p>" for p in A["body"][lang])
    title = label("about", lang)
    return head(lang, f"{title.capitalize()} · Vincent Fillion", href("about", lang), href("about", other(lang)), seed="about") \
        + frame(lang, "about", href("about", other(lang)), fr_en(lang, "né à Montréal, 1994", "born in Montréal, 1994")) + page_head(title, esc(t(A["lede"], lang))) + f"""
<section class="wrap block"><div class="row-head"><h2>{fr_en(lang, 'biographie', 'biography')}</h2></div>
<div class="split about">
  <figure class="portrait">{img('bio-live', 'Vincent Fillion', lazy=False, sizes='(min-width: 900px) 30vw, 100vw')}</figure>
  <div><div class="prose">{body}</div><dl class="spec">{facts}</dl></div>
</div>
</section>
""" + footer(lang)


def page_contact(lang):
    K = C.CONTACT
    social = "".join(f'<li><a href="{u}" rel="me noopener">{n} ↗</a></li>' for n, u in C.SITE["social"])
    return head(lang, "Contact · Vincent Fillion", href("contact", lang), href("contact", other(lang)), seed="contact") \
        + frame(lang, "contact", href("contact", other(lang)), fr_en(lang, "réponse en quelques jours", "reply within a few days")) \
        + page_head("contact", esc(t(K["intro"], lang))) + f"""
<section class="wrap block">
  <div class="row-head"><h2>{fr_en(lang, 'écrire', 'write')}</h2></div>
  <p class="big-mail"><a href="mailto:{C.SITE['email']}">{C.SITE['email']}</a>
    <button class="copy" type="button" id="copy" data-email="{C.SITE['email']}" data-done="{C.UI['copied'][lang]}">{C.UI['copy'][lang]}</button></p>
  <ul class="list-links">{social}</ul>
</section>
""" + footer(lang)


PAGE_FUNCS = {
    "home": page_home, "projects": page_projects, "dates": page_dates, "music": page_music, "studio": page_studio,
    "lab": page_lab, "about": page_about, "contact": page_contact,
}


EXT = __import__("re").compile(r'<a\s([^>]*)>')
HREF = __import__("re").compile(r'href="((?:https?:)?//[^"]+)"')


def external_tabs(page_html):
    """Every link to another site opens in a new tab, so this site stays open (whatever the attribute order)."""
    def fix(m):
        attrs = m.group(1)
        h = HREF.search(attrs)
        if not h or "vincentfillion.com" in h.group(1) or "target=" in attrs:
            return m.group(0)
        if "rel=" not in attrs:
            attrs += ' rel="noopener"'
        return f'<a {attrs} target="_blank">'
    return EXT.sub(fix, page_html)


def redirect(target):
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Vincent Fillion</title>
<link rel="canonical" href="{target}"><meta http-equiv="refresh" content="0; url={target}">
<meta name="robots" content="noindex"></head><body><p><a href="{target}">{target}</a></p></body></html>
"""


def mention_table(lang):
    """content.MENTIONS resolved for one language: {name: href}."""
    pages = {p["id"] for p in project_pages()}
    table = {}
    for names, target in C.MENTIONS:
        if target == "lab":
            url = href("lab", lang)
        elif target.startswith("page:"):
            pid = target[5:]
            url = proj_href(pid) if pid in pages else f'{href("projects", lang)}#{pid}'
        elif target.startswith("row:"):
            pid = target[4:]
            url = proj_href(pid) if pid in pages else f'{href("projects", lang)}#{pid}'
        else:
            url = target
        for n in names:
            table[n] = url
    return table


def finish(page_html, lang, here):
    return external_tabs(autolink(page_html, mention_table(lang), here))


def main():
    for lang in LANGS:
        out_dir = ROOT / lang
        out_dir.mkdir(exist_ok=True)
        for key, fn in PAGE_FUNCS.items():
            (out_dir / f"{slug(key, lang)}.html").write_text(finish(fn(lang), lang, f"{slug(key, lang)}.html"), encoding="utf-8")
        for p in project_pages():
            (out_dir / proj_href(p["id"])).write_text(finish(page_project(p, lang), lang, proj_href(p["id"])), encoding="utf-8")
        print("wrote", lang, len(PAGE_FUNCS) + len(project_pages()), "pages")

    (ROOT / "index.html").write_text("""<!doctype html><html lang="fr"><head><meta charset="utf-8">
<title>Vincent Fillion</title><meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="canonical" href="https://vincentfillion.com/fr/">
<link rel="alternate" hreflang="fr" href="https://vincentfillion.com/fr/">
<link rel="alternate" hreflang="en" href="https://vincentfillion.com/en/">
<script>(function(){var l;try{l=localStorage.getItem('vf-lang')}catch(e){}
if(!l){l=(navigator.languages||[navigator.language||'fr']).some(function(x){return /^fr/i.test(x)})?'fr':'en'}
location.replace((l==='en'?'en':'fr')+'/'+location.search+location.hash)})()</script>
<meta http-equiv="refresh" content="2; url=fr/"></head>
<body style="font-family:sans-serif;padding:2rem;background:#000;color:#fff"><p><a style="color:#fff" href="fr/">Français</a> · <a style="color:#fff" href="en/">English</a></p></body></html>
""", encoding="utf-8")

    (ROOT / "404.html").write_text("""<!doctype html><html lang="fr" class="js" data-seed="404" data-theme="light"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>404 · Vincent Fillion</title>
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=switzer@400,500,700,800&display=swap">
<link rel="stylesheet" href="/assets/css/style.css"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<script src="/assets/js/main.js" defer></script></head><body>
<main class="wrap head nf"><h1 class="dots" data-text="pas de signal"><span>pas de signal</span></h1>
<p class="lede">Cette page n'existe pas (ou plus). This page doesn't exist (anymore).</p>
<p class="list-links"><a href="/fr/">accueil</a> · <a href="/en/">home</a></p></main></body></html>
""", encoding="utf-8")

    legacy = {"octocosm-e": "/fr/octocosme.html", "bio": "/fr/bio.html", "projets": "/fr/projets.html",
              "musique": "/fr/musique.html", "contact": "/fr/contact.html"}
    for old, new in legacy.items():
        d = ROOT / old
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(redirect(new), encoding="utf-8")
    print("done.")


if __name__ == "__main__":
    main()
