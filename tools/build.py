# -*- coding: utf-8 -*-
"""Static site generator for vincentfillion.com. Python 3 stdlib only.

    python tools/build.py

Writes /fr/*.html, /en/*.html, the root redirect, 404 and legacy Wix redirects.
Content lives in tools/content.py. Styles in assets/css/style.css, behaviour in
assets/js/main.js. The generated HTML is committed so GitHub Pages serves it as is.
"""
import datetime
import html
from pathlib import Path

import content as C

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("fr", "en")
YEAR = datetime.date.today().year

CAT_VAR = {"synth": "--c-synth", "drum": "--c-drum", "fx": "--c-fx", "midi": "--c-midi", "loop": "--c-loop"}
KEY_COLORS = ["--accent", "--c-fx", "--c-drum", "--c-midi", "--c-loop", "--ink"]


def t(v, lang):
    """Translate a value that is either a plain string or a {fr, en} dict."""
    if isinstance(v, dict):
        return v[lang]
    return v


def esc(s):
    return html.escape(s, quote=True)


def slug(key, lang):
    for k, fr, en, *_ in C.PAGES:
        if k == key:
            return fr if lang == "fr" else en
    raise KeyError(key)


def label(key, lang):
    for k, _, _, lfr, len_, _nav in C.PAGES:
        if k == key:
            return lfr if lang == "fr" else len_
    raise KeyError(key)


def href(key, lang, from_lang=None):
    s = slug(key, lang) + ".html"
    if from_lang and from_lang != lang:
        return f"../{lang}/{s}"
    return s


def nav_items():
    return [p for p in C.PAGES if p[5]]


# --------------------------------------------------------------------- shell
def head(lang, key, title, desc=None):
    other = "en" if lang == "fr" else "fr"
    desc = desc or C.META_DESC[lang]
    url_self = f"{C.SITE['url']}/{lang}/{slug(key, lang)}.html"
    url_fr = f"{C.SITE['url']}/fr/{slug(key, 'fr')}.html"
    url_en = f"{C.SITE['url']}/en/{slug(key, 'en')}.html"
    return f"""<!doctype html>
<html lang="{lang}" data-page="{key}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url_self}">
<link rel="alternate" hreflang="fr" href="{url_fr}">
<link rel="alternate" hreflang="en" href="{url_en}">
<link rel="alternate" hreflang="x-default" href="{url_fr}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url_self}">
<meta property="og:image" content="{C.SITE['url']}/assets/media/hero.webp">
<meta property="og:locale" content="{'fr_CA' if lang == 'fr' else 'en_CA'}">
<meta name="theme-color" content="#EEEAE0" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121210" media="(prefers-color-scheme: dark)">
<script>(function(){{try{{var t=localStorage.getItem('vf-theme');if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.dataset.theme=t;localStorage.setItem('vf-lang','{lang}')}}catch(e){{}}}})()</script>
<link rel="preconnect" href="https://api.fontshare.com">
<link rel="preconnect" href="https://cdn.fontshare.com" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=switzer@400,500,600,700,800&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="../assets/css/style.css">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<script src="../assets/js/main.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{C.UI['skip'][lang]}</a>
"""


def header(lang, key):
    other = "en" if lang == "fr" else "fr"
    items = []
    for i, p in enumerate(nav_items(), 1):
        k = p[0]
        active = ' aria-current="page"' if (k == key or (key == "octocosme" and k == "projects")) else ""
        items.append(
            f'<li><a href="{href(k, lang)}"{active}><span class="n">{i:02d}</span>{esc(label(k, lang))}</a></li>'
        )
    lang_fr = f'<span class="on" aria-current="true">FR</span><a href="{href(key, "en", lang)}" hreflang="en" lang="en" data-lang="en">EN</a>' if lang == "fr" else \
              f'<a href="{href(key, "fr", lang)}" hreflang="fr" lang="fr" data-lang="fr">FR</a><span class="on" aria-current="true">EN</span>'
    return f"""<header class="bar">
  <a class="brand" href="{href('home', lang)}" aria-label="Vincent Fillion, {label('home', lang)}"><span class="led" aria-hidden="true"></span>vincent fillion</a>
  <nav class="nav" id="nav" aria-label="{'Navigation principale' if lang == 'fr' else 'Main navigation'}">
    <ol>{''.join(items)}</ol>
  </nav>
  <div class="bar-tools">
    <div class="seg mono" aria-label="{'Langue' if lang == 'fr' else 'Language'}">{lang_fr}</div>
    <button class="switch" id="theme" type="button" aria-label="{C.UI['theme'][lang]}" title="{C.UI['theme'][lang]}"><span></span></button>
    <button class="nav-toggle mono" type="button" aria-expanded="false" aria-controls="nav">{C.UI['menu'][lang]}</button>
  </div>
</header>
<main id="main">
"""


def footer(lang):
    social = "".join(f'<li><a href="{u}" rel="me noopener">{n} ↗</a></li>' for n, u in C.SITE["social"])
    return f"""</main>
<footer class="foot">
  <div class="foot-grid">
    <div>
      <p class="foot-mark">vincent<br>fillion</p>
    </div>
    <div>
      <p class="label">contact</p>
      <p><a class="mail" href="mailto:{C.SITE['email']}">{C.SITE['email']}</a></p>
      <ul class="plain">{social}</ul>
    </div>
    <div class="foot-note">
      <p>{C.UI['footer_note'][lang]}</p>
      <p class="small">{C.UI['colophon'][lang]}</p>
    </div>
  </div>
  <div class="foot-base mono">
    <span>© {YEAR} Vincent Fillion</span>
    <span>MTL <time id="clock">--:--:--</time></span>
    <span>45.50°N 73.57°W</span>
  </div>
</footer>
</body>
</html>
"""


def section_label(n, text):
    return f'<p class="label"><span class="br">[{n}]</span> {esc(text)}</p>'


def img(key, alt, cls="", sizes="100vw", lazy=True, full=False):
    """Responsive picture for assets/media/<key>.webp + -sm.webp."""
    loading = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    src = f"../assets/media/{key}.webp" if full else f"../assets/media/{key}-sm.webp"
    return (f'<img class="{cls}" src="{src}" srcset="../assets/media/{key}-sm.webp 720w, ../assets/media/{key}.webp 2000w" '
            f'sizes="{sizes}" alt="{esc(alt)}"{loading}>')


def knob(param, lbl, value, color):
    return (f'<div class="knob-wrap">'
            f'<div class="knob" role="slider" tabindex="0" aria-label="{esc(lbl)}" aria-valuemin="0" aria-valuemax="100" '
            f'aria-valuenow="{value}" data-param="{param}" style="--v:{value / 100:.2f};--kc:var({color})"><span class="cap"></span></div>'
            f'<span class="knob-label mono">{esc(lbl)}</span><output class="knob-val mono" data-for="{param}">{value:03d}</output></div>')


# ---------------------------------------------------------------------- pages
def page_home(lang):
    H = C.HOME
    roles = "".join(f"<li>{esc(r)}</li>" for r in C.ROLES[lang])
    knobs = "".join(knob(p, t(l, lang), v, c) for (p, l), v, c in zip(H["knobs"], (20, 50, 0), ("--accent", "--c-fx", "--c-drum")))
    keys = []
    for i, p in enumerate(nav_items(), 1):
        k = p[0]
        keys.append(f'''<a class="key" href="{href(k, lang)}" style="--kc:var({KEY_COLORS[(i - 1) % len(KEY_COLORS)]})">
      <span class="key-n mono">{i:02d}</span><span class="key-dot" aria-hidden="true"></span>
      <span class="key-t">{esc(label(k, lang))}</span>
      <span class="key-d">{esc(t(H['index_blurb'][k], lang))}</span></a>''')
    now = "".join(f"<li>{t(n, lang)}</li>" for n in H["now"])
    alt = "Vincent Fillion joue OCTOCOSM[E]" if lang == "fr" else "Vincent Fillion playing OCTOCOSM[E]"
    return head(lang, "home", t(H["title"], lang)) + header(lang, "home") + f"""
<section class="hero">
  <div class="screen">
    <canvas class="dither" data-src="../assets/media/hero.webp" data-hud="hud" role="img" aria-label="{esc(alt)}"></canvas>
    <noscript>{img('hero', alt, 'screen-img', lazy=False, full=True)}</noscript>
    <div class="hud mono" id="hud" aria-hidden="true"><span>CH-01</span><span data-hud="grain">G 020</span><span data-hud="seuil">S 050</span><span data-hud="teinte">T 000</span></div>
  </div>
  <div class="panel">
    <h1 class="wordmark">vincent<br>fillion</h1>
    <p class="tagline">{esc(t(H['tagline'], lang))}</p>
    <ul class="roles mono" aria-label="{'rôles' if lang == 'fr' else 'roles'}">{roles}</ul>
    <div class="controls">
      {knobs}
      <div class="sound-col">
        <button class="toggle mono" id="sound" type="button" aria-pressed="false"><span class="led" aria-hidden="true"></span>{t(H['sound'], lang)}</button>
        <canvas class="scope" id="scope" width="160" height="48" aria-hidden="true"></canvas>
      </div>
    </div>
    <p class="hint small">{esc(t(H['hint'], lang))}</p>
  </div>
</section>

<section class="wrap block">
  {section_label('00', 'index')}
  <nav class="keys" aria-label="index">{''.join(keys)}</nav>
</section>

<section class="wrap block now">
  {section_label('••', t(H['now_title'], lang))}
  <ul class="now-list">{now}</ul>
</section>
""" + footer(lang)


def page_projects(lang):
    rows = []
    for i, p in enumerate(C.PROJECTS, 1):
        title = p["title"]
        fmt = t(p["format"], lang)
        year = t(p["year"], lang)
        media = img(p["img"], title, "row-img", sizes="(min-width: 900px) 40vw, 100vw") if p.get("img") else ""
        shown = ""
        if p.get("shown"):
            shown = '<ul class="shown small">' + "".join(f"<li>{esc(t(s, lang))}</li>" for s in p["shown"]) + "</ul>"
        press = ""
        if p.get("press"):
            press = '<p class="press-links mono">' + " ".join(f'<a href="{u}" rel="noopener">{esc(n)} ↗</a>' for n, u in p["press"]) + "</p>"
        gallery = ""
        if p.get("gallery"):
            gallery = '<div class="row-gallery">' + "".join(img(g, title, sizes="20vw") for g in p["gallery"]) + "</div>"
        more = ""
        if p.get("page"):
            more = f'<a class="btn mono" href="{href(p["id"], lang)}">{C.UI["see_project"][lang]} →</a>'
        elif p.get("link"):
            host = p["link"].split("/")[2].replace("www.", "")
            more = f'<a class="btn mono" href="{p["link"]}" rel="noopener">{"GitHub" if "github" in host else host} ↗</a>'
        data_img = f' data-preview="../assets/media/{p["img"]}-sm.webp"' if p.get("img") else ""
        rows.append(f"""<details class="row{'' if media else ' no-img'}" id="{p['id']}"{' open' if p.get('open') else ''}>
    <summary{data_img}><span class="n mono">{i:02d}</span><span class="row-t">{esc(title)}</span><span class="row-f">{esc(fmt)}</span><span class="row-y mono">{esc(year)}</span><span class="plus" aria-hidden="true"></span></summary>
    <div class="row-body">{media}<div class="row-text"><p>{t(p['text'], lang)}</p>{shown}{gallery}{press}{more}</div></div>
  </details>""")
    title = ("Projets" if lang == "fr" else "Projects") + " — Vincent Fillion"
    return head(lang, "projects", title) + header(lang, "projects") + f"""
<section class="wrap page-head">
  {section_label('01', label('projects', lang))}
  <h1 class="display">{'art sonore, installation, performance, vidéomusique' if lang == 'fr' else 'sound art, installation, performance, videomusic'}</h1>
  <p class="lede mono">2018 — {YEAR}</p>
</section>
<section class="wrap rows">
  {''.join(rows)}
</section>
<img class="preview" alt="" aria-hidden="true">
""" + footer(lang)


def page_octocosme(lang):
    O = C.OCTOCOSME
    meta = "".join(f"<div><dt>{esc(t(k, lang))}</dt><dd>{esc(t(v, lang))}</dd></div>" for k, v in O["meta"])
    body = "".join(f"<p>{esc(p)}</p>" for p in O["body"][lang])
    credits = "".join(f"<li><b>{esc(n)}</b><span>{esc(t(r, lang))}</span></li>" for n, r in O["credits"])
    gallery = "".join(f'<figure class="g-item">{img(g, "OCTOCOSM[E]", sizes="(min-width: 900px) 50vw, 100vw")}</figure>' for g in O["gallery"])
    return head(lang, "octocosme", "OCTOCOSM[E] — Vincent Fillion", t(O["subtitle"], lang)) + header(lang, "octocosme") + f"""
<section class="wrap page-head">
  <p class="label"><a href="{href('projects', lang)}">{C.UI['back_projects'][lang]}</a></p>
  <h1 class="display xl">OCTOCOSM[E]</h1>
  <p class="lede">{esc(t(O['subtitle'], lang))}</p>
</section>
<figure class="wrap bleed">{img('octocosme-1', 'OCTOCOSM[E]', sizes='100vw', lazy=False, full=True)}</figure>
<section class="wrap split block">
  <dl class="spec">{meta}</dl>
  <div class="prose">{body}</div>
</section>
<section class="wrap gallery">{gallery}</section>
<section class="wrap split block">
  <div>{section_label('↳', 'crédits' if lang == 'fr' else 'credits')}</div>
  <ul class="credits">{credits}</ul>
</section>
<section class="wrap split block">
  <div>{section_label('↳', t(O['press_title'], lang))}</div>
  <ul class="credits press">{''.join(f'<li><b>{esc(src)}</b><a href="{u}" rel="noopener">{esc(ttl)} ↗</a></li>' for src, ttl, u in O['press'])}</ul>
</section>
<section class="wrap block support">
  <p class="small">{esc(t(O['support'], lang))}</p>
  <img class="cca on-light" src="../assets/media/cca-black-{lang}.png" alt="{'Conseil des arts du Canada' if lang == 'fr' else 'Canada Council for the Arts'}" loading="lazy">
  <img class="cca on-dark" src="../assets/media/cca-white-{lang}.png" alt="" aria-hidden="true" loading="lazy">
</section>
""" + footer(lang)


def release_card(r, lang, n, small=False):
    """Album card: square Bandcamp cover (all identical size), click swaps in the player."""
    cover = f"https://f4.bcbits.com/img/a{r['art']}_16.jpg"
    meta = r["year"] + (f" · {esc(r['label'])}" if r.get("label") else "")
    award = f'<p class="award mono">★ {esc(t(r["award"], lang))}</p>' if r.get("award") else ""
    listen = C.UI["listen"][lang]
    return f"""<article class="rel{' rel-sm' if small else ''}" data-album="{r['album']}">
      <div class="cover">
        <img src="{cover}" alt="{esc(r['artist'])} — {esc(r['title'])}" loading="lazy" decoding="async" width="700" height="700">
        <button class="cover-play mono" type="button" aria-label="{listen} : {esc(r['artist'])}, {esc(r['title'])}"><span aria-hidden="true">▶</span> {listen}</button>
      </div>
      <p class="rel-meta mono"><span>{n:02d}</span><span>{meta}</span></p>
      <h3><a href="{r['url']}" rel="noopener">{esc(r['title'])}</a></h3>
      <p class="artist">{esc(r['artist'])}</p>
      {'' if small else f'<p class="rel-role">{esc(t(r["role"], lang))}</p>'}
      {award}
    </article>"""


def page_music(lang):
    M = C.MUSIC
    groups = []
    n = 0
    for g in M["groups"]:
        cards = []
        for r in g["items"]:
            n += 1
            cards.append(release_card(r, lang, n))
        role = f'<p class="role small">{esc(t(g["role"], lang))}</p>' if g.get("role") else ""
        ttl = t(g["title"], lang)
        if g.get("link"):
            ttl = f'<a href="{g["link"]}" rel="noopener">{esc(ttl)} ↗</a>'
        else:
            ttl = esc(ttl)
        groups.append(f"""<section class="wrap block-tight">
    <div class="group-head"><h2 class="h2">{ttl}</h2>{role}</div>
    <div class="releases">{''.join(cards)}</div>
  </section>""")
    title = ("Musique" if lang == "fr" else "Music") + " — Vincent Fillion"
    return head(lang, "music", title) + header(lang, "music") + f"""
<section class="wrap page-head">
  {section_label('02', label('music', lang))}
  <h1 class="display">{'projets musicaux' if lang == 'fr' else 'music projects'}</h1>
  <p class="lede">{esc(t(M['intro'], lang))}</p>
</section>
{''.join(groups)}
""" + footer(lang)


def studio_credits():
    """Releases where Vincent mixed or mastered (from MUSIC), newest first."""
    keys = ("mix", "matri")
    out = [r for g in C.MUSIC["groups"] for r in g["items"] if any(k in r["role"]["fr"] for k in keys)]
    return sorted(out, key=lambda r: r["year"], reverse=True)[:6]


def page_studio(lang):
    S = C.STUDIO
    mods = []
    for i, (sid, name, text) in enumerate(S["services"], 1):
        mods.append(f"""<a class="module" href="{href('contact', lang)}?type={i - 1}" style="--kc:var({KEY_COLORS[(i - 1) % len(KEY_COLORS)]})">
      <span class="module-n mono">{i:02d}</span>
      <h2 class="h2">{esc(t(name, lang))}</h2>
      <p>{esc(t(text, lang))}</p>
      <span class="module-led" aria-hidden="true"></span>
    </a>""")
    title = "Studio — Vincent Fillion"
    return head(lang, "studio", title) + header(lang, "studio") + f"""
<section class="wrap page-head">
  {section_label('03', 'studio')}
  <h1 class="display">{'mixage, matriçage, réalisation, vj, développement' if lang == 'fr' else 'mixing, mastering, production, vj, development'}</h1>
  <p class="lede">{esc(t(S['intro'], lang))}</p>
</section>
<section class="wrap modules">{''.join(mods)}</section>
<section class="wrap block">
  {section_label('↳', t(S['credits_title'], lang))}
  <div class="releases releases-sm">{''.join(release_card(r, lang, i, small=True) for i, r in enumerate(studio_credits(), 1))}</div>
  <p class="small"><a href="{href('music', lang)}">{esc(t(S['credits_more'], lang))} →</a></p>
</section>
<section class="wrap block rates">
  <p class="lede">{esc(t(S['rates'], lang))}</p>
  <a class="btn btn-big" href="{href('contact', lang)}">{esc(t(S['cta'], lang))}</a>
</section>
""" + footer(lang)


def page_lab(lang):
    L = C.LAB
    gh = f"https://github.com/{C.SITE['github']}"
    inst = []
    for it in C.INSTRUMENTS:
        inst.append(f"""<a class="inst" href="{gh}/{it['repo']}" rel="noopener">
      <div class="inst-top mono"><span>{esc(it['tag'])}</span><span class="stars" data-repo="{it['repo']}"></span></div>
      <h3 class="h2">{esc(it['name'])}</h3>
      <p>{esc(t(it['text'], lang))}</p>
      <p class="inst-stack mono small">{esc(it['stack'])}</p>
    </a>""")
    pads = []
    for m in C.MODULES:
        name, cat, code, desc = m
        pads.append(f'<button class="pad" type="button" data-cat="{cat}" data-name="{name}" data-code="{code}" '
                    f'data-desc="{esc(t(desc, lang))}" data-repo="{gh}/{name}-move" style="--kc:var({CAT_VAR[cat]})">'
                    f'<span>{esc(name)}</span></button>')
    for _ in range(32 - len(C.MODULES)):
        pads.append(f'<button class="pad empty" type="button" data-cat="empty" data-desc="{esc(t(L["empty"], lang))}"><span></span></button>')
    chips = "".join(
        f'<button class="chip mono" type="button" data-filter="{c}" aria-pressed="{"true" if c == "all" else "false"}" style="--kc:var({CAT_VAR.get(c, "--ink")})"><i></i>{esc(t(L["cats"][c], lang))}</button>'
        for c in ("all", "synth", "drum", "fx", "midi", "loop"))
    rows = "".join(
        f'<tr data-cat="{cat}"><td><a href="{gh}/{name}-move" rel="noopener">{esc(name)}</a></td>'
        f'<td><span class="dot" style="--kc:var({CAT_VAR[cat]})"></span>{esc(t(L["cats"][cat], lang))}</td>'
        f'<td class="mono">{code}</td><td>{esc(t(desc, lang))}</td></tr>'
        for name, cat, code, desc in C.MODULES)
    title = ("Labo" if lang == "fr" else "Lab") + " — Vincent Fillion"
    return head(lang, "lab", title) + header(lang, "lab") + f"""
<section class="wrap page-head">
  {section_label('04', label('lab', lang))}
  <h1 class="display">{'des instruments libres, faits à la main' if lang == 'fr' else 'free instruments, made by hand'}</h1>
  <p class="lede">{esc(t(L['intro'], lang))}</p>
  <p><a class="btn mono" href="{gh}" rel="me noopener">github.com/{C.SITE['github']} ↗</a></p>
</section>

<section class="wrap block">
  {section_label('A', t(L['instruments_title'], lang))}
  <div class="insts">{''.join(inst)}</div>
</section>

<section class="wrap block">
  {section_label('B', t(L['pads_title'], lang))}
  <div class="device">
    <div class="device-top">
      <div class="oled mono" id="oled" aria-live="polite">
        <p class="oled-1">{esc(t(L['screen_idle'], lang))}</p>
        <p class="oled-2">{len(C.MODULES)} MODULES · 32 PADS</p>
        <p class="oled-3"></p>
        <a class="oled-link" hidden rel="noopener">{C.UI['on_github'][lang]} ↗</a>
      </div>
      <div class="chips" role="group" aria-label="filtre">{chips}</div>
    </div>
    <div class="pads" id="pads">{''.join(pads)}</div>
    <p class="device-foot mono small"><span>VF-MOVE</span><span>{'son : esquisses WebAudio' if lang == 'fr' else 'sound: WebAudio sketches'}</span></p>
  </div>
</section>

<section class="wrap block">
  {section_label('C', t(L['list_title'], lang))}
  <div class="table-wrap"><table class="list">
    <thead><tr><th>module</th><th>type</th><th>code</th><th>description</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
</section>
""" + footer(lang)


def page_about(lang):
    A = C.ABOUT
    facts = "".join(f"<div><dt>{esc(t(k, lang))}</dt><dd>{esc(t(v, lang))}</dd></div>" for k, v in A["facts"])
    body = "".join(f"<p>{esc(p)}</p>" for p in A["body"][lang])
    title = ("Bio" if lang == "fr" else "About") + " — Vincent Fillion"
    return head(lang, "about", title) + header(lang, "about") + f"""
<section class="wrap page-head">
  {section_label('05', label('about', lang))}
  <h1 class="display">{'né du rock, passé par l’acousmatique, toujours en train de construire' if lang == 'fr' else 'raised on rock, schooled in acousmatics, always building something'}</h1>
</section>
<section class="wrap about">
  <figure class="portrait screen">
    <canvas class="dither" data-src="../assets/media/bio-live.webp" data-grain="0.18" data-seuil="0.45" role="img" aria-label="Vincent Fillion"></canvas>
    <noscript>{img('bio-live', 'Vincent Fillion', lazy=False)}</noscript>
  </figure>
  <div>
    <dl class="spec">{facts}</dl>
    <div class="prose">{body}</div>
  </div>
</section>
""" + footer(lang)


def page_contact(lang):
    K = C.CONTACT
    opts = "".join(f'<option value="{i}">{esc(o)}</option>' for i, o in enumerate(K["types"][lang]))
    social = "".join(f'<li><a href="{u}" rel="me noopener">{n} ↗</a></li>' for n, u in C.SITE["social"])
    title = "Contact — Vincent Fillion"
    return head(lang, "contact", title) + header(lang, "contact") + f"""
<section class="wrap page-head">
  {section_label('06', 'contact')}
  <p class="lede">{esc(t(K['intro'], lang))}</p>
  <p class="big-mail"><a href="mailto:{C.SITE['email']}">{C.SITE['email']}</a>
    <button class="btn mono" type="button" id="copy" data-email="{C.SITE['email']}" data-done="{esc(t(K['copied'], lang))}">{esc(t(K['copy'], lang))}</button></p>
</section>
<section class="wrap split block">
  <div>
    {section_label('↳', t(K['composer_title'], lang))}
    <p class="small">{esc(t(K['composer_note'], lang))}</p>
    <p class="label" style="margin-top:2rem">{esc(t(K['elsewhere'], lang))}</p>
    <ul class="plain">{social}</ul>
  </div>
  <form class="composer" id="composer" data-email="{C.SITE['email']}">
    <label><span class="mono">{esc(t(K['f_name'], lang))}</span><input name="name" autocomplete="name" required></label>
    <label><span class="mono">{esc(t(K['f_type'], lang))}</span><select name="type">{opts}</select></label>
    <label><span class="mono">{esc(t(K['f_msg'], lang))}</span><textarea name="msg" rows="4" required></textarea></label>
    <button class="btn btn-big" type="submit">{esc(t(K['f_send'], lang))}</button>
  </form>
</section>
""" + footer(lang)


PAGE_FUNCS = {
    "home": page_home, "projects": page_projects, "octocosme": page_octocosme, "music": page_music,
    "studio": page_studio, "lab": page_lab, "about": page_about, "contact": page_contact,
}


def redirect(target, title="Vincent Fillion"):
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{title}</title>
<link rel="canonical" href="{target}"><meta http-equiv="refresh" content="0; url={target}">
<meta name="robots" content="noindex"></head><body><p><a href="{target}">{target}</a></p></body></html>
"""


def main():
    for lang in LANGS:
        (ROOT / lang).mkdir(exist_ok=True)
        for key, fn in PAGE_FUNCS.items():
            out = ROOT / lang / f"{slug(key, lang)}.html"
            out.write_text(fn(lang), encoding="utf-8")
            print("wrote", out.relative_to(ROOT))

    # root: send visitors to their language (remembered), French by default
    (ROOT / "index.html").write_text("""<!doctype html><html lang="fr"><head><meta charset="utf-8">
<title>Vincent Fillion</title><meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="canonical" href="https://vincentfillion.com/fr/">
<link rel="alternate" hreflang="fr" href="https://vincentfillion.com/fr/">
<link rel="alternate" hreflang="en" href="https://vincentfillion.com/en/">
<script>(function(){var l;try{l=localStorage.getItem('vf-lang')}catch(e){}
if(!l){l=(navigator.languages||[navigator.language||'fr']).some(function(x){return /^fr/i.test(x)})?'fr':'en'}
location.replace((l==='en'?'en':'fr')+'/'+location.search+location.hash)})()</script>
<meta http-equiv="refresh" content="2; url=fr/"></head>
<body style="font-family:monospace;background:#EEEAE0;color:#151413;padding:2rem">
<p><a href="fr/">Français</a> · <a href="en/">English</a></p></body></html>
""", encoding="utf-8")

    (ROOT / "404.html").write_text("""<!doctype html><html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>404 — Vincent Fillion</title>
<link rel="stylesheet" href="/assets/css/style.css"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<script>(function(){try{var t=localStorage.getItem('vf-theme');if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.dataset.theme=t}catch(e){}})()</script>
</head><body><main class="wrap page-head nf">
<p class="label"><span class="br">[404]</span> signal perdu / signal lost</p>
<h1 class="display xl">pas de signal.</h1>
<p class="lede">Cette page n'existe pas (ou plus). This page doesn't exist (anymore).</p>
<p><a class="btn" href="/fr/">← accueil</a> <a class="btn" href="/en/">← home</a></p>
</main></body></html>
""", encoding="utf-8")

    # Old Wix URLs keep working after the move
    legacy = {"octocosm-e": "/fr/octocosme.html", "bio": "/fr/bio.html", "projets": "/fr/projets.html",
              "musique": "/fr/musique.html", "contact": "/fr/contact.html"}
    for old, new in legacy.items():
        d = ROOT / old
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(redirect(new), encoding="utf-8")
    print("done.")


if __name__ == "__main__":
    main()
