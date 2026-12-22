#!/usr/bin/env python3
# Baut alle Seiten der ICONICS-Website aus content.py. Aufruf: python3 _build/build.py
import re
import os, sys, json, html as H, datetime
sys.path.insert(0, os.path.dirname(__file__))
from content import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = datetime.date.today().isoformat()
PAGES = []  # für sitemap
e = H.escape

def img(name, alt, cls='', lazy=True, w=None, h=None):
    a = f' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<img src="{{R}}assets/img/{name}.webp" alt="{e(alt)}"{a}{f" class={cls}" if cls else ""}>'

def btn_anfrage(label='Band buchen', pre='', cls='btn'):
    return f'<a href="{{R}}kontakt/#anfrage" class="{cls}" data-anfrage="{pre}">{label}</a>'

def header(cur):
    items = []
    for label, sub in MENU:
        links = ''.join(f'<a href="{{R}}{u}"><b>{t}</b><small>{d}</small></a>' for t, d, u in sub)
        items.append(f'<div class="dd"><button aria-haspopup="true">{label}<span class="car">▾</span></button><div class="menu">{links}</div></div>')
    kontakt = f'<div class="dd"><button aria-haspopup="true">Kontakt<span class="car">▾</span></button><div class="menu"><a href="{{R}}kontakt/"><b>Anfrage stellen</b><small>In 2 Minuten zum Angebot</small></a><a href="tel:{SITE["phone_link"]}"><b>{SITE["phone"]}</b><small>Rückruf innerhalb von 24 Stunden</small></a><a href="{SITE["whatsapp"]}" target="_blank" rel="noopener"><b>WhatsApp</b><small>Schreibt uns direkt</small></a><a href="mailto:{SITE["email"]}"><b>{SITE["email"]}</b><small>Per E-Mail</small></a></div></div>'
    mob = []
    for label, sub in MENU:
        mob.append(f'<p class="mgrp">{label}</p>' + ''.join(f'<a class="sub" href="{{R}}{u}">{t}<small>{d}</small></a>' for t, d, u in sub))
    mob.append(f'<p class="mgrp">Kontakt</p><a class="sub" href="{{R}}kontakt/">Anfrage stellen</a><a class="sub" href="tel:{SITE["phone_link"]}">{SITE["phone"]}</a><a class="sub" href="mailto:{SITE["email"]}">{SITE["email"]}</a>')
    return f'''<a class="skip" href="#main">Zum Inhalt springen</a>
<header class="hdr"><div class="wrap">
<a href="{{R}}" class="logo" aria-label="ICONICS Startseite"><img src="{{R}}assets/img/iconics-logo.svg" alt="ICONICS" width="98" height="30"></a>
<nav class="nav" aria-label="Hauptnavigation">{"".join(items)}{kontakt}</nav>
<div class="hcta"><span class="htel">Rückruf<small>innerhalb von 24 h</small></span>{btn_anfrage("Termin prüfen", cls="btn gold")}</div>
<button class="burger" data-menu aria-label="Menü öffnen">☰</button>
</div></header>
<nav class="mnav" id="mnav" aria-label="Mobile Navigation"><button class="x" data-menu aria-label="Menü schließen">×</button>{"".join(mob)}{btn_anfrage("Termin prüfen", cls="btn gold")}</nav>
<div class="mbar"><a class="btn gold" href="{{R}}kontakt/#anfrage" data-anfrage="">Termin prüfen</a><a class="btn ghost" href="{SITE["whatsapp"]}" target="_blank" rel="noopener">WhatsApp</a></div>'''

def footer():
    off = ''.join(f'<li><a href="{{R}}{u}">{l}</a></li>' for l, u in NAV[1][1])
    orte = ''.join(f'<li><a href="{{R}}hochzeitsband-{k}/">Hochzeitsband {c["name"]}</a></li>' for k, c in CITIES.items()) + '<li><a href="{R}hochzeitsband-ausland/">Hochzeitsband im Ausland</a></li>'
    return f'''<footer><div class="wrap"><div class="cols">
<div><img src="{{R}}assets/img/iconics-logo.svg" alt="ICONICS" width="120" height="37" loading="lazy" style="height:34px;width:auto;margin-bottom:16px">
<p>Live-Band für Hochzeiten, Firmenfeiern und Events aus Karlsruhe. Vom Duo bis zur großen Band.</p>
<ul style="margin-top:14px"><li><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></li><li><a href="tel:{SITE["phone_link"]}">{SITE["phone"]}</a></li><li><a href="{SITE["instagram"]}" rel="noopener" target="_blank">Instagram</a> · <a href="{SITE["youtube"]}" rel="noopener" target="_blank">YouTube</a></li></ul></div>
<div><h4>Angebot</h4><ul>{off}<li><a href="{{R}}musik/">Musik & Setlist</a></li><li><a href="{{R}}band/">Die Band</a></li></ul></div>
<div><h4>Orte</h4><ul>{orte}</ul></div>
<div><h4>Infos</h4><ul><li><a href="{{R}}faq/">FAQ</a></li><li><a href="{{R}}kontakt/">Kontakt</a></li><li><a href="{{R}}iconics-gala-2026/">ICONICS GALA</a></li><li><a href="{{R}}impressum/">Impressum</a></li><li><a href="{{R}}datenschutz/">Datenschutz</a></li></ul></div>
</div><div class="bottom"><span>© {datetime.date.today().year} ICONICS · Karlsruhe</span><span>Fotos: Martin Krubasik</span></div></div></footer>
<a class="wa" href="{SITE["whatsapp"]}" target="_blank" rel="noopener">WhatsApp</a>'''

def radio(name, opts, req=True):
    return '<div class="opts">' + ''.join(f'<label><input type="radio" name="{name}" value="{o}"{" required" if req and i == 0 else ""}> {o}</label>' for i, o in enumerate(opts)) + '</div>'

def pkg_options():
    out = []
    for i, p in enumerate(PACKAGES):
        price = f'<span class="pp">ab {p["price"]}</span>' if p['price'] else ''
        out.append(f'<label class="pkg"><input type="radio" name="besetzung" value="{p["id"]}"{" required" if i == 0 else ""}><span><b>{p["name"]}</b>{price}<small>{p["desc"]}</small></span></label>')
    note = f'<p class="small" style="margin-top:10px">{PRICE_NOTE}</p>' if any(p['price'] for p in PACKAGES) else ''
    return '<div class="opts pkgs">' + ''.join(out) + '</div>' + note

def modal(inline=False):
    nav = lambda back=True, last=False: '<p class="msg"></p><div class="wnav">' + ('<button type="button" class="btn ghost" data-back>Zurück</button>' if back else '<span></span>') + ('<button type="submit" class="btn">Anfrage senden</button>' if last else '<button type="button" class="btn" data-next>Weiter</button>') + '</div>'
    extras = ''.join(f'<label><input type="checkbox" name="teile" value="{t}"> {t}</label>' for t in EXTRAS)
    budget = ''.join(f'<option>{b}</option>' for b in BUDGETS)
    src = ''.join(f'<option>{b}</option>' for b in SOURCES)
    close = '' if inline else '<button class="x" aria-label="Schließen">×</button>'
    return f'''<div class="modal{' inline' if inline else ''}" id="anfrage" role="{'region' if inline else 'dialog'}" aria-labelledby="anfrageT" data-url="{SITE["form_url"]}"><div class="mbox">
{close}<span class="eyebrow">{"In 2 Minuten zum Angebot" if inline else URGENCY}</span><h2 id="anfrageT" style="font-size:1.6rem">Unverbindlich anfragen</h2>
<div class="prog"><i style="width:25%"></i></div><form novalidate>
<div class="ws on"><h3>Was feiert ihr?</h3><p class="hint">Schritt 1 von 4</p>{radio("anlass", ["Hochzeit", "Firmenevent", "Geburtstag / Privatfeier", "Sonstiges Event"])}{nav(False)}</div>
<div class="ws"><h3>Welches Paket passt?</h3><p class="hint">Schritt 2 von 4</p>{pkg_options()}
<p class="hint" style="margin:18px 0 10px">Extras (optional):</p><div class="opts">{extras}</div>{nav()}</div>
<div class="ws"><h3>Wann, wo und wie groß?</h3><p class="hint">Schritt 3 von 4</p>
<div class="fld"><label for="f-datum">Datum *</label><input id="f-datum" type="date" name="datum" required></div>
<div class="fld"><label for="f-ort">Ort / Location *</label><input id="f-ort" name="ort" required placeholder="z. B. Karlsruhe, Schlosshotel"></div>
<div class="fld"><label for="f-gaeste">Anzahl Gäste</label><input id="f-gaeste" name="gaeste" inputmode="numeric" placeholder="ca. 120"></div>
<div class="fld"><label for="f-budget">Euer Budget für die Musik *</label><select id="f-budget" name="budget" required><option value="">Bitte wählen</option>{budget}</select></div>{nav()}</div>
<div class="ws"><h3>Wie erreichen wir euch?</h3><p class="hint">Schritt 4 von 4 · Wir rufen euch innerhalb von 24 Stunden zurück.</p>
<div class="fld"><label for="f-name">Name *</label><input id="f-name" name="name" required autocomplete="name"></div>
<div class="fld"><label for="f-tel">Telefon für den Rückruf *</label><input id="f-tel" type="tel" name="telefon" required autocomplete="tel" placeholder="z. B. 0176 12345678"></div>
<div class="fld"><label for="f-email">E-Mail *</label><input id="f-email" type="email" name="email" required autocomplete="email"></div>
<div class="fld"><label for="f-quelle">Wie habt ihr uns gefunden?</label><select id="f-quelle" name="quelle"><option value="">Bitte wählen</option>{src}</select></div>
<div class="fld"><label for="f-msg">Nachricht</label><textarea id="f-msg" name="nachricht" placeholder="Was ist euch wichtig? Wunschsongs, Ablauf, Fragen …"></textarea></div>
<label class="small" style="display:flex;gap:10px;align-items:flex-start"><input type="checkbox" required style="margin-top:4px"> Ich habe die <a href="{{R}}datenschutz/" target="_blank">Datenschutzerklärung</a> gelesen und bin einverstanden, dass meine Angaben zur Bearbeitung der Anfrage gespeichert werden.</label>{nav(True, True)}</div>
<div class="ws"><h3>Danke für eure Anfrage!</h3><p style="margin-top:12px">Wir melden uns innerhalb von 24 Stunden telefonisch bei euch. Eilig? Ruft direkt an: <a href="tel:{SITE["phone_link"]}">{SITE["phone"]}</a>.</p></div>
</form></div></div>'''

def org_schema():
    return {"@type": "MusicGroup", "@id": SITE['url'] + "/#band", "name": "ICONICS", "url": SITE['url'] + "/",
            "logo": SITE['url'] + "/assets/img/iconics-logo.svg", "image": SITE['url'] + "/assets/img/iconics-das-fest-buehne-publikum.webp",
            "description": "Live-Band aus Karlsruhe für Hochzeiten, Firmenfeiern und Events. Als Duo, Trio oder volle Band buchbar.",
            "genre": ["Pop", "Rock", "Soul", "Disco"], "email": SITE['email'], "telephone": SITE['phone_link'],
            "address": {"@type": "PostalAddress", "streetAddress": SITE['street'], "postalCode": SITE['zip'], "addressLocality": SITE['city'], "addressRegion": "Baden-Württemberg", "addressCountry": "DE"},
            "areaServed": REGION[:12] + ["Deutschland"],
            "member": [{"@type": "Person", "name": LEADER['name'], "roleName": LEADER['role']}],
            "sameAs": [SITE['instagram'], SITE['youtube']]}

def faq_schema(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f['q'], "acceptedAnswer": {"@type": "Answer", "text": f['a']}} for f in items]}

def page(path, title, desc, body, cur='', schema=None, ogimg='iconics-das-fest-buehne-publikum', noindex=False):
    depth = path.count('/')
    R = '../' * depth
    url = SITE['url'] + '/' + path
    graph = [org_schema()] + (schema or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    doc = f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex,follow">' if noindex else ''}<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="de_DE"><meta property="og:site_name" content="ICONICS">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE['url']}/assets/img/{ogimg}.webp"><meta name="theme-color" content="#141617">
<link rel="icon" type="image/svg+xml" href="{{R}}favicon.svg"><link rel="preload" href="{{R}}assets/fonts/outfit.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{{R}}assets/site.css?v={TODAY}">
<script type="application/ld+json">{ld}</script></head>
<body>{header(cur)}
<main id="main">{body}</main>
{footer()}{'' if 'id="anfrage"' in body else modal()}
<script src="{{R}}assets/site.js?v={TODAY}" defer></script></body></html>'''
    doc = doc.replace('{R}', R)
    out = os.path.join(ROOT, path, 'index.html') if path else os.path.join(ROOT, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    doc = re.sub(r'(\d) (€|Uhr|Minuten|Metern|Sets?)(?!\w)', '\\1\u00a0\\2', doc)  # Zahl und Einheit nie trennen
    open(out, 'w', encoding='utf-8').write(doc)
    if not noindex: PAGES.append(path)

# ---------- Bausteine ----------
def hero(eyebrow, h1, lead, image, btns, sub=True, alt='', video=None):
    vid = f'<video class="hvid" autoplay muted loop playsinline preload="none" poster="{{R}}assets/img/{image}.webp" aria-hidden="true"><source src="{{R}}assets/video/{video}.mp4" type="video/mp4"></video>' if video else ''
    return f'''<section class="hero{' sub' if sub else ''} center">{img(image, alt or h1, lazy=False)}{vid}<div class="wrap">
<span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p class="lead">{lead}</p><div class="btns">{btns}</div></div></section>'''

def logos():
    return '<section style="padding:30px 0 10px"><div class="wrap"><p class="logos-label">Bekannt aus & gespielt für</p><div class="logos">' + ''.join(
        f'<img src="{{R}}assets/img/{f}" alt="{a}" loading="lazy">' for f, a in LOGOS) + '</div></div></section>'

def sec_head(eyebrow, h2, lead='', center=True):
    return f'<div class="sec-head{" center" if center else ""}"><span class="eyebrow">{eyebrow}</span><h2>{h2}</h2>{f"<p class=lead>{lead}</p>" if lead else ""}</div>'

def members(full=False):
    cards = []
    for m in MEMBERS:
        soc = ' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in m['social'])
        q = f'<blockquote>„{m["quote"]}“</blockquote>' if full and m['quote'] else ''
        bio = f'<p class="bio">{m["bio"]}</p>' if full else ''
        cards.append(f'<article class="member">{img(m["img"], m["name"] + " – " + m["role"] + " bei ICONICS")}<div class="in"><h3>{m["name"]}</h3><span class="role">{m["role"]}</span>{q}{bio}<div class="soc">{soc}</div></div></article>')
    if full:
        cards.append(f'<article class="member ext"><div class="ext-ico"><img src="{{R}}favicon.svg" alt="" width="90" height="90"></div><div class="in"><h3>{EXTENDED[0]}</h3><span class="role">Ab 3 Sets zu sechst</span><p class="bio">{EXTENDED[1]}</p></div></article>')
    return f'<div class="grid {"g3" if full else "g5"}">' + ''.join(cards) + '</div>'

def leader_block(short=False):
    q = f'<blockquote class="lq">„{MEMBERS[0]["quote"]}“</blockquote>' if not short else ''
    soc = ' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in MEMBERS[0]['social'])
    more = '<div class="btns"><a class="btn ghost" href="{R}band/">Mehr über die Band</a></div>' if short else f'<div class="soc" style="margin-top:18px">{soc}</div>'
    return f'''<div class="split"><div>{img(LEADER["img"], LEADER["name"] + ", " + LEADER["role"] + " von ICONICS")}</div><div><span class="eyebrow">{LEADER["role"]}</span><h2>{LEADER["name"]}</h2>{q}<p class="lead" style="margin-top:16px">{LEADER["bio"]}</p>{more}</div></div>'''

def team_block():
    pts = ''.join(f'<li>{t}</li>' for t in TEAM_POINTS)
    gal = ''.join(f'<figure>{img(f, a)}</figure>' for f, a in TEAM_PHOTOS)
    return f'''<div class="split" style="align-items:start"><div><span class="eyebrow">Das Team</span><h2>Profis, auf die ihr euch verlassen könnt</h2><p class="lead" style="margin-top:16px">{TEAM_TEXT}</p><ul class="checks">{pts}</ul><p class="small" style="margin-top:18px">{TEAM_NOTE}</p></div><div class="gal">{gal}</div></div>'''

def testimonials(n=6, wedding_first=False):
    by = {t['who']: t for t in TESTIMONIALS}
    ts = [by[w] for w in (REVIEW_ORDER_WEDDING if wedding_first else REVIEW_ORDER) if w in by]
    GLOGO = '<span class="glogo" title="Google-Bewertung"><svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path fill="#4285F4" d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.4h6.5a5.6 5.6 0 0 1-2.4 3.6v3h3.9c2.3-2.1 3.5-5.2 3.5-8.7z"/><path fill="#34A853" d="M12 24c3.2 0 6-1.1 8-2.9l-3.9-3c-1.1.7-2.5 1.2-4.1 1.2-3.1 0-5.8-2.1-6.7-5H1.3v3.1A12 12 0 0 0 12 24z"/><path fill="#FBBC05" d="M5.3 14.3a7.2 7.2 0 0 1 0-4.6V6.6H1.3a12 12 0 0 0 0 10.8z"/><path fill="#EA4335" d="M12 4.8c1.7 0 3.3.6 4.6 1.8l3.4-3.4A12 12 0 0 0 1.3 6.6l4 3.1c.9-2.9 3.6-4.9 6.7-4.9z"/></svg></span>'
    cards = ''.join(f'<figure class="quote short"><span class="qmark" aria-hidden="true">“</span><blockquote>{SHORT.get(t["who"], t["text"])}</blockquote><figcaption class="who"><span class="wname"><b>{t["who"]}</b>{GLOGO}</span><small><span class="stars" aria-label="5 von 5 Sternen">★★★★★</span> {REVIEW_CONTEXT.get(t["who"], "")}</small></figcaption></figure>' for t in ts[:n])
    r, c = GOOGLE_RATING
    badge = f'<a class="gbadge" href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener"><b>{r}</b><span class="stars">★★★★★</span><span>{c} Bewertungen auf Google</span></a>'
    return f'<div class="grid g3">{cards}</div><div class="btns" style="justify-content:center"><a class="btn ghost" href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener">Alle Bewertungen auf Google lesen</a></div>'

def video(vid, title):
    return f'<div><div class="yt" data-id="{vid}" data-title="{e(title)}" role="button" tabindex="0" aria-label="Video abspielen: {e(title)}"><img src="{{R}}assets/img/yt-{vid}.jpg" alt="{e(title)}" loading="lazy"><div class="play"><span></span></div></div><p class="yt-cap">{title}</p><p class="yt-note">Beim Abspielen wird eine Verbindung zu YouTube hergestellt.</p></div>'

def videos():
    return '<div class="grid g2">' + ''.join(video(v, t) for v, t in VIDEOS) + '</div>'

def audio():
    return '<div class="audio">' + ''.join(f'<div><strong>{t}</strong><audio controls preload="none" src="{{R}}assets/audio/{f}"></audio></div>' for f, t in AUDIO) + '</div>'

def steps(after=False):
    s = STEPS + ([STEP_AFTER] if after else [])
    return f'<div class="grid {"g4" if after else "g3"} steps">' + ''.join(f'<div class="card step"><h4>{t}</h4><p>{d}</p></div>' for t, d in s) + '</div>'

def lineup_cards():
    cards = ''.join(f'<div class="card lineup"><span class="eyebrow" style="margin:0">{n}</span><h3>{who}</h3><p>{what}</p><p class="small">Ideal für: {use}</p></div>' for n, who, what, use in LINEUPS)
    return f'<div class="grid g4">{cards}</div><p class="small center" style="margin-top:20px">Alle Besetzungen auf Wunsch erweiterbar, z. B. mit Geige, Cello, Saxofon oder DJ. Preise seht ihr direkt im Anfrageformular.</p>'

def pkg_cards():
    cards = ''.join(f'<div class="card pkgcard"><h3>{p["name"]}</h3><p class="price">ab {p["price"]}</p><p>{p["desc"]}</p>{btn_anfrage("Anfragen", cls="btn ghost")}</div>' for p in PACKAGES if p['price'])
    return f'<div class="grid g4">{cards}</div><p class="small center" style="margin-top:20px">{PRICE_NOTE} Extras wie Geige, Cello, Saxofon, DJ oder Lichttechnik auf Anfrage.</p>'

def faq_list(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{f["q"]}</summary><p>{f["a"]}</p></details>' for f in items) + '</div>'

def cta(h=URGENCY, lead='Erzählt uns in einer Minute, was ihr plant. Wir rufen euch innerhalb von 24 Stunden zurück.', pre=''):
    return f'''<section class="cta bgimg" style="--bg:url(/assets/img/iconics-gala-buehne.webp)" id="kontakt"><div class="wrap narrow"><span class="eyebrow">Rückruf innerhalb von 24 Stunden</span><h2>{h}</h2><p class="lead" style="margin-top:16px">{lead}</p>
<div class="btns">{btn_anfrage("Unverbindlich anfragen", pre)}<a class="btn ghost" href="{SITE["whatsapp"]}" target="_blank" rel="noopener">WhatsApp schreiben</a></div>
<div class="contact-row"><a href="tel:{SITE["phone_link"]}">{SITE["phone"]}</a><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></div></div></section>'''

def orte_tags():
    return '<div class="tags">' + ''.join(f'<a href="{{R}}hochzeitsband-{k}/">{c["name"]}</a>' for k, c in CITIES.items()) + ''.join(f'<span>{r}</span>' for r in REGION if r not in [c['name'] for c in CITIES.values()]) + '</div>'

def event_cards():
    data = [('Firmenevents', 'Jubiläum, Weihnachtsfeier, Gala oder Messe: dezente Dinner-Musik, Lounge-Atmosphäre oder mitreißende Party-Show, mit reibungsloser Organisation.', 'unternehmen/', 'Firmenevent'),
            ('Hochzeiten', 'Gefühlvolle Balladen zur Trauung, entspannte Musik zum Dinner und eine Party-Show, die eure Tanzfläche füllt. Mit maßgeschneidertem Musikkonzept.', 'hochzeiten/', 'Hochzeit'),
            ('Sonstige Events', 'Geburtstag, Vereinsfest oder Charity-Event: Live-Musik, die eure Feier zum Highlight macht, vom Duo bis zur vollen Band.', 'veranstaltungen/', 'Geburtstag / Privatfeier')]
    return '<div class="grid g3">' + ''.join(f'<div class="card gold"><h3>{t}</h3><p>{d}</p><a class="btn" href="{{R}}{u}">Zum Angebot →</a></div>' for t, d, u, _ in data) + '</div>'

# ---------- Seiten ----------
GLOGO_HERO = '<span class="glogo" title="Google-Bewertung"><svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path fill="#4285F4" d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.4h6.5a5.6 5.6 0 0 1-2.4 3.6v3h3.9c2.3-2.1 3.5-5.2 3.5-8.7z"/><path fill="#34A853" d="M12 24c3.2 0 6-1.1 8-2.9l-3.9-3c-1.1.7-2.5 1.2-4.1 1.2-3.1 0-5.8-2.1-6.7-5H1.3v3.1A12 12 0 0 0 12 24z"/><path fill="#FBBC05" d="M5.3 14.3a7.2 7.2 0 0 1 0-4.6V6.6H1.3a12 12 0 0 0 0 10.8z"/><path fill="#EA4335" d="M12 4.8c1.7 0 3.3.6 4.6 1.8l3.4-3.4A12 12 0 0 0 1.3 6.6l4 3.1c.9-2.9 3.6-4.9 6.7-4.9z"/></svg></span>'

def home_hero():
    chips = ''.join(f'<span>{c}</span>' for c in CHIPS)
    opts = ''.join(f'<option>{o}</option>' for o in ["Hochzeit", "Firmenevent", "Geburtstag / Privatfeier", "Sonstiges Event"])
    usps = ''.join(f'<div><b>{t}</b><small>{d}</small></div>' for t, d in USPS)
    return f'''<section class="hero center home">{img("iconics-das-fest-buehne-publikum", "ICONICS live auf der großen Bühne vor Publikum", lazy=False)}<div class="wrap">
<span class="eyebrow proof">Bekannt aus The Voice of Germany <i>·</i> Das Fest Karlsruhe</span>
<p class="slogan">Dein Event. Deine Band.</p>
<h1 class="kw">Live-Band für Hochzeiten & Firmenfeiern</h1><p class="lead">Vom Duo zur Trauung bis zur Partyband mit DJ, aus Karlsruhe für Deutschland und das Ausland.</p>
<form class="dcheck" data-dcheck><label class="sr" for="dc-d">Datum</label><input id="dc-d" type="date" name="dc_datum" aria-label="Datum eures Events">
<label class="sr" for="dc-a">Anlass</label><select id="dc-a" name="dc_anlass" aria-label="Anlass"><option value="">Anlass wählen</option>{opts}</select>
<button class="btn gold" type="submit">Termin prüfen</button></form>
<p class="micro rating"><a href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener">{GLOGO_HERO}<span class="stars" aria-hidden="true">★★★★★</span> 5,0 auf Google</a><span class="mx"><i>·</i> Unverbindlich <i>·</i> Rückruf in 24 Stunden</span></p>
</div></section>
<section class="usps"><div class="wrap">{usps}</div></section>'''

def bgs(name, pos='center'):
    return f' class="bgimg" style="--bg:url(/assets/img/{name}.webp);background-position:{pos}"'

def pains():
    cards = ''.join(f'<div class="card pain"><h4>{t}</h4><p>{d}</p></div>' for t, d in PAINS)
    return f'<section{bgs("iconics-band-buehne-publikum")}><div class="wrap">{sec_head("Kennt ihr das?", "Ihr sucht nicht irgendeine Band", "Sondern Musiker, auf die ihr euch an eurem wichtigsten Abend verlassen könnt.")}<div class="grid g4">{cards}</div><p class="center lead" style="margin-top:34px;color:var(--cream)">Genau dafür gibt es ICONICS.</p></div></section>'

def build_home():
    body = home_hero()
    body += logos()
    body += pains()
    body += f'''<section class="alt"><div class="wrap">{sec_head("Dein Event", "Für jeden Anlass die passende Besetzung", "Vom Duo bis zur Band mit DJ, in Karlsruhe, Stuttgart, Mannheim, überall in Deutschland und im Ausland.")}{event_cards()}</div></section>'''
    body += f'<section><div class="wrap">{leader_block(True)}</div></section>'
    body += f'''<section{bgs("iconics-konfetti-live")} id="musik"><div class="wrap">{sec_head("Hör rein", "So klingt ICONICS live", "Legendäre Klassiker und aktuelle Hits, live gespielt.")}{videos()}<div class="btns" style="justify-content:center"><a class="btn ghost" href="{{R}}musik/">Mehr Videos & Setlist</a></div></div></section>'''
    body += f'<section id="ablauf"><div class="wrap">{sec_head("So einfach geht’s", "In 3 Schritten zu eurer Band")}{steps()}</div></section>'
    body += f'<section class="alt" id="bewertungen"><div class="wrap">{sec_head("Stimmen", "Was Kunden sagen")}{testimonials(3)}</div></section>'
    body += f'<section><div class="wrap narrow">{sec_head("FAQ", "Was ihr vorher wissen wollt")}{faq_list([FAQ[i] for i in HOME_FAQ])}<p class="center" style="margin-top:26px"><a href="{{R}}faq/">Alle Fragen ansehen →</a></p></div></section>'
    body += f'<section class="alt"><div class="wrap center">{sec_head("Wir kommen zu dir", "Zu Hause in Karlsruhe, unterwegs in ganz Deutschland und im Ausland")}<div class="tags">' + ''.join(f'<a href="{{R}}hochzeitsband-{k}/">{c["name"]}</a>' for k, c in CITIES.items()) + '<a href="{R}hochzeitsband-ausland/">Ausland</a></div></div></section>'
    body += cta()
    page('', 'ICONICS – Live-Band für Hochzeiten, Firmenfeiern & Events in Karlsruhe',
         'Live-Band für Hochzeiten und Firmenfeiern aus Karlsruhe: vom Duo zur Trauung bis zur Partyband mit DJ. The Voice of Germany, 5-Sterne-Bewertungen, Rückruf in 24 Stunden.', body, '', [faq_schema([FAQ[i] for i in HOME_FAQ])])

def build_pakete():
    ids = ['duo', 'trio', 'band', 'band-dj']
    rows = ''
    for i, (n, who, what, use) in enumerate(LINEUPS):
        p = PACKAGES[i]
        rows += f'<article class="card pkgrow" id="{ids[i]}"><span class="eyebrow" style="margin:0">{who}</span><h2 style="font-size:1.8rem">{p["name"]}</h2><p class="lead">{p["desc"]}</p><p><strong>Ideal für:</strong> {use}</p>{btn_anfrage("Für dieses Paket anfragen", cls="btn ghost")}</article>'
    body = hero('Pakete & Besetzung', 'Welche Besetzung passt zu euch?', 'Vom Duo für die Trauung bis zur Partyband mit DJ. Für längere Abende kombinieren wir: Duo zur Trauung, Band zur Party. Die „ab“-Preise seht ihr direkt im Anfrageformular.', 'iconics-band-gold-buehne', btn_anfrage('Termin prüfen', cls='btn gold') + '<a class="btn ghost" href="#duo">Pakete ansehen</a>')
    body += f'<section><div class="wrap"><div class="grid g2">{rows}</div><p class="small center" style="margin-top:26px">Alle Pakete erweiterbar mit Geige, Cello, Saxofon, DJ oder Lichttechnik. {EXTENDED[1]}</p></div></section>'
    body += f'<section class="alt"><div class="wrap">{sec_head("So einfach geht’s", "In 3 Schritten zu eurer Band")}{steps()}</div></section>'
    body += cta()
    page('pakete/', 'Pakete & Besetzung – Duo, Trio, Band, Band + DJ | ICONICS', 'ICONICS als Duo, Trio, Partyband mit 5 bis 6 Musikern oder Band + DJ: Welche Besetzung passt zu eurer Hochzeit oder Firmenfeier?', body, 'pakete/')

def build_offer(slug, o):
    body = hero(o['eyebrow'], o['h1'], o['intro'], ('iconics-raise-your-glass-poster' if slug == 'unternehmen' else o['img']), btn_anfrage('Jetzt anfragen', 'Hochzeit' if slug == 'hochzeiten' else 'Firmenevent' if slug == 'unternehmen' else '') + '<a class="btn ghost" href="#ablauf">Zum Ablauf</a>', video=('iconics-raise-your-glass-hero' if slug == 'unternehmen' else None))
    body += '<section class="alt"><div class="wrap">' + sec_head('Unser Angebot', 'Musik für jeden Moment') + '<div class="grid g3">' + ''.join(f'<article class="card img">{img(i, t + " mit ICONICS")}<div class="in"><h3>{t}</h3><p>{d}</p></div></article>' for t, d, i in o['cards']) + '</div></div></section>'
    body += f'<section{bgs("iconics-buehne-licht", "center 85%")}><div class="wrap">' + sec_head('Warum ICONICS', 'Drei Gründe') + '<div class="grid g3">' + ''.join(f'<div class="card"><span class="ico">★</span><h4>{t}</h4><p>{d}</p></div>' for t, d in o['adv']) + '</div></div></section>'
    body += f'<section id="besetzung"><div class="wrap">{sec_head("Besetzungen", "Vom Duo bis zur großen Band", "Ihr wählt die Besetzung, die zu eurem Event passt. Für längere Abende kombinieren wir auch: Duo zur Trauung, Band zur Party.")}{lineup_cards()}</div></section>'
    body += f'<section class="alt" id="ablauf"><div class="wrap">{sec_head("Deine Buchung", "So einfach geht’s")}{steps()}</div></section>'
    body += f'<section><div class="wrap">{sec_head("Stimmen", "Was Kunden sagen")}{testimonials(3, slug == "hochzeiten")}</div></section>'
    body += f'<section class="alt"><div class="wrap narrow">{sec_head("FAQ", "Noch Fragen?")}{faq_list(o["faq"])}<p class="center" style="margin-top:26px"><a href="{{R}}faq/">Alle Fragen ansehen →</a></p></div></section>'
    if slug == 'hochzeiten':
        body += f'<section><div class="wrap center">{sec_head("Regionen", "Eure Hochzeitsband in der Region")}{orte_tags()}</div></section>'
    body += cta(pre='Hochzeit' if slug == 'hochzeiten' else '')
    page(slug + '/', o['title'], o['desc'], body, slug + '/', [faq_schema(o['faq'])], ogimg=o['img'])

def build_city(k, c):
    n = c['name']
    o = OFFERS['hochzeiten']
    body = hero('Hochzeitsband ' + n, f'Deine Hochzeitsband in {n}',
                f'Ihr sucht eine Band für eure Hochzeit in {n}? Ob gefühlvolle Balladen zur Trauung, entspannte Live-Musik zum Dinner oder eine mitreißende Party-Show: ICONICS spielt als Duo, Trio oder volle Band und sorgt für die perfekte Stimmung.',
                c['img'], btn_anfrage('Termin prüfen', 'Hochzeit') + '<a class="btn ghost" href="#musik">Reinhören</a>', alt=f'Hochzeitslocation in der Region {n}')
    body += f'''<section><div class="wrap split"><div><span class="eyebrow">Hochzeit in {n}</span><h2>{c["local_h"]}</h2><p class="lead" style="margin-top:16px">{c["local"]}</p><p style="margin-top:16px">Wir spielen auch in {c["near"]} und überall dazwischen.</p></div><div>{img("iconics-band-gold-buehne", f"ICONICS live auf einer Hochzeit in {n}")}</div></div></section>'''
    body += '<section class="alt"><div class="wrap">' + sec_head('Euer Tag', 'Musik für jeden Moment eurer Hochzeit') + '<div class="grid g3">' + ''.join(f'<article class="card img">{img(i, t + " – Hochzeitsband " + n)}<div class="in"><h3>{t}</h3><p>{d}</p></div></article>' for t, d, i in o['cards']) + '</div></div></section>'
    body += f'<section id="musik"><div class="wrap">{sec_head("Reinhören", "So klingt ICONICS")}{videos()}</div></section>'
    body += f'<section class="alt"><div class="wrap">{sec_head("Stimmen", "Was Hochzeitspaare sagen")}{testimonials(3, True)}</div></section>'
    body += f'<section><div class="wrap">{sec_head("Eure Buchung", "In 3 Schritten zur Hochzeitsband")}{steps()}</div></section>'
    body += f'<section class="alt"><div class="wrap narrow">{sec_head("FAQ", f"Fragen zur Hochzeitsband in {n}")}{faq_list(CITY_FAQ)}<p class="center" style="margin-top:26px"><a href="{{R}}faq/">Alle Fragen ansehen →</a></p></div></section>'
    body += cta(f'Eure Hochzeit in {n}: Lasst uns sprechen', 'Unverbindliche Anfrage in unter einer Minute. Wir prüfen euren Termin und melden uns mit einem individuellen Angebot.', 'Hochzeit')
    page(f'hochzeitsband-{k}/', f'Hochzeitsband {n} – ICONICS | Live-Musik für Trauung & Party',
         f'Hochzeitsband für {n} gesucht? ICONICS spielt als Duo, Trio oder volle Band zur Trauung, zum Sektempfang, Dinner und zur Party. Jetzt Termin prüfen.', body, None, [faq_schema(CITY_FAQ)], ogimg=c['img'])

def build_musik():
    songs = ''.join(f'<li><b>{s.split(" – ")[0]}</b> – {s.split(" – ", 1)[1]}</li>' for s in SETLIST)
    body = hero('Videos, Hörbeispiele & Setlist', 'Deine Musik', 'ICONICS steht für ikonische Songs, mitreißende Live-Performances und unvergessliche Momente. Unser Repertoire vereint Klassiker und aktuelle Hits, perfekt für jede Veranstaltung.', 'iconics-konfetti-live', '<a class="btn" href="#setlist">Zur Setlist</a>' + btn_anfrage('Jetzt anfragen', cls='btn ghost'))
    body += f'<section><div class="wrap">{sec_head("Schau mal rein", "Live-Mitschnitte")}{videos()}</div></section>'
    body += f'<section class="alt"><div class="wrap narrow">{sec_head("Hörbeispiele", "Studio-Sound von ICONICS")}{audio()}</div></section>'
    body += f'''<section id="setlist"><div class="wrap">{sec_head("Deine Playlist", "Unsere Setlist", "Partykracher, emotionale Balladen oder dezente Hintergrundmusik: Finde deine Lieblingssongs. Wunschtitel studieren wir gern für euch ein.")}
<input id="setq" class="setsearch" type="search" placeholder="Song oder Künstler suchen …" aria-label="Setlist durchsuchen"><ul class="setlist">{songs}</ul>
<div class="btns" style="justify-content:center"><a class="btn ghost" href="{SITE["spotify"]}" target="_blank" rel="noopener">Playlist auf Spotify</a></div></div></section>'''
    body += cta()
    page('musik/', 'ICONICS – Musik & Setlist | Die Musik-Ikonen der letzten Jahrzehnte',
         'Das Repertoire von ICONICS: ikonische Klassiker, gefühlvolle Balladen, Rock- und Pop-Hits und moderne Partykracher. Videos, Hörbeispiele und komplette Setlist.', body, 'musik/', ogimg='iconics-konfetti-live')

def build_band():
    body = hero('Live-Band aus Karlsruhe', 'Deine Band', 'ICONICS, das sind professionelle Musiker mit einer gemeinsamen Leidenschaft: ikonische Songs, die begeistern. Ob Klassiker oder moderne Hits, unsere Musik macht dein Event unvergesslich.', 'iconics-band-gold-buehne', btn_anfrage('Termin prüfen', cls='btn gold') + '<a class="btn ghost" href="#musik">Reinhören</a>')
    body += f'<section><div class="wrap split"><div><span class="eyebrow">Über uns</span><h2>Mehr als nur eine Cover-Band</h2><p class="lead" style="margin-top:16px">{json.load(open(os.path.join(os.path.dirname(__file__), "scraped.json")))["about"]}</p></div><div>{img("iconics-band-buehne-publikum", "ICONICS nach der Show mit dem Publikum")}</div></div></section>'
    body += f'<section class="alt"><div class="wrap">{leader_block()}</div></section>'
    body += f'<section id="team"><div class="wrap">{team_block()}</div></section>'
    body += f'<section class="alt"><div class="wrap">{sec_head("Besetzungen", "Vom Duo bis zur großen Band", EXTENDED[1])}{lineup_cards()}</div></section>'
    if SHOW_MEMBERS:
        body += f'<section><div class="wrap">{sec_head("Line-up", "Die Musiker")}{members(True)}</div></section>'
    body += f'<section id="musik"><div class="wrap">{sec_head("Schau mal rein", "ICONICS live")}{videos()}</div></section>'
    body += f'<section class="alt"><div class="wrap">{sec_head("Stimmen", "Was Kunden sagen")}{testimonials(3)}</div></section>'
    body += cta()
    page('band/', 'ICONICS – Die Band | Professionelle Live-Musik mit Leidenschaft',
         'Lerne ICONICS kennen: Sängerin und Bandleaderin Mickela Löffel (The Voice of Germany) und ein Team aus Profimusikern von Popakademie, Musikhochschule Mannheim und Drummers Institute.', body, 'band/', ogimg='iconics-band-gold-buehne')

def build_faq():
    body = hero('FAQ', 'Kurze Frage, kurze Antwort', 'Alles Wichtige rund um Buchung, Besetzung, Technik und Ablauf. Eure Frage ist nicht dabei? Ruft uns an oder schreibt uns.', 'iconics-buehne-licht', btn_anfrage('Anfrage stellen') + f'<a class="btn ghost" href="{SITE["whatsapp"]}" target="_blank" rel="noopener">WhatsApp</a>')
    body += f'<section><div class="wrap narrow faq"><h3>Allgemein</h3>{faq_list(FAQ_GENERAL)}<h3>Firmenevents</h3>{faq_list(FAQ_BUSINESS)}<h3>Hochzeiten</h3>{faq_list(FAQ_WEDDING)}</div></section>'
    body += cta()
    page('faq/', 'FAQ – Häufige Fragen zur Live-Band | ICONICS', 'Was kostet eine Live-Band? Wie lange spielt ICONICS? Was muss ich bereitstellen? Antworten auf die häufigsten Fragen zu Buchung, Technik und Ablauf.', body, 'faq/', [faq_schema(FAQ)])

def build_kontakt():
    body = f'''<section style="padding-top:140px"><div class="wrap">
<div class="sec-head center"><span class="eyebrow">{URGENCY}</span><h1>Buche jetzt deine Band</h1><p class="lead">Ob Duo oder die ganze Band: Erzählt uns in zwei Minuten von eurem Event. Wir rufen euch innerhalb von 24 Stunden zurück und erstellen euch ein individuelles Angebot.</p></div>
<div class="kontakt">
<aside class="person">{img("mickela-loeffel-kontakt", "Mickela Löffel, Sängerin und Bandleaderin von ICONICS")}
<div class="in"><span class="eyebrow">Deine Ansprechpartnerin</span><h3>Hi, ich bin Mickela!</h3>
<p>Ich bin Sängerin und Bandleaderin von ICONICS und plane jedes Event persönlich mit euch, vom ersten Telefonat bis zum letzten Song.</p>
<ul class="checks"><li>Rückruf innerhalb von 24 Stunden</li><li>Persönliche Beratung statt Standardangebot</li><li>Ein fester Ansprechpartner bis zum Event</li></ul>
<div class="direct"><a class="btn" href="tel:{SITE["phone_link"]}">{SITE["phone"]}</a><a class="btn ghost" href="{SITE["whatsapp"]}" target="_blank" rel="noopener">WhatsApp</a></div>
<p class="small" style="margin-top:14px"><a href="mailto:{SITE["email"]}">{SITE["email"]}</a><br>ICONICS · {SITE["street"]} · {SITE["zip"]} {SITE["city"]}</p></div></aside>
<div>{modal(inline=True)}</div>
</div></div></section>'''
    body += f'<section class="alt" id="ablauf"><div class="wrap">{sec_head("Deine Buchung", "So einfach geht’s")}{steps()}</div></section>'
    body += f'<section><div class="wrap">{sec_head("Stimmen", "Was Kunden sagen")}{testimonials(3)}</div></section>'
    body += f'<section class="alt"><div class="wrap center">{sec_head("Wir kommen zu dir", "Unser Einzugsgebiet", "Wir kommen aus Karlsruhe und spielen überall in Deutschland und im Ausland. Die Anfahrt steht transparent in eurem Angebot.")}{orte_tags()}</div></section>'
    page('kontakt/', 'Kontakt – Buche jetzt deine Band für Hochzeit, Feier oder Event | ICONICS',
         'Live-Band aus Karlsruhe für Hochzeiten, Firmenfeiern und Events anfragen. Rückruf innerhalb von 24 Stunden. Formular, Telefon, WhatsApp oder E-Mail.', body, 'kontakt/')

def build_gala():
    body = hero('Karlsruhe · 23. Oktober 2026', 'ICONICS GALA', 'Roter Teppich, Sektempfang, ikonische Live-Musik und DJ-Aftershow im historischen Zieglersaal der Akropolis Karlsruhe.', 'iconics-gala-buehne', '<a class="btn" href="' + SITE['instagram'] + '" target="_blank" rel="noopener">Folgt uns für News</a>' + btn_anfrage('ICONICS buchen', cls='btn ghost'))
    body += f'''<section><div class="wrap split"><div><span class="eyebrow">Rückblick</span><h2>Danke, Karlsruhe!</h2><p class="lead" style="margin-top:16px">Der Vorhang öffnete sich, die ersten Akkorde erklangen, und mit einem Mal waren alle wieder 20: singend, tanzend, lachend. Am 23. Oktober 2026 haben wir mit euch die ikonischsten Momente der Musikgeschichte gefeiert.</p><p style="margin-top:16px">Danke an alle Gäste, Sponsoren und Partner, die diesen Abend möglich gemacht haben. Und ja: Die ICONICS GALA kommt wieder. Folgt uns auf Instagram, dann erfahrt ihr als Erste, wann es weitergeht.</p><ul class="checks"><li>Roter Teppich & Sektempfang</li><li>Ikonische Live-Songs von ICONICS</li><li>Historischer Zieglersaal der Akropolis</li><li>DJ-Aftershow bis in den frühen Morgen</li></ul></div><div>{img("iconics-band-gala-anzug", "Die Band ICONICS auf der GALA 2026")}</div></div></section>'''
    body += cta('Eure eigene Gala mit ICONICS?', 'Firmengala, Jubiläum oder festlicher Abend: Wir bringen die Gala-Show auch auf eure Bühne.', 'Firmenevent')
    page('iconics-gala-2026/', 'ICONICS GALA 2026 – Live-Konzert im Zieglersaal Karlsruhe', 'Rückblick auf die ICONICS GALA am 23. Oktober 2026 im Akropolis Zieglersaal Karlsruhe: roter Teppich, Sektempfang, ikonische Live-Musik und DJ-Aftershow.', body, None, ogimg='iconics-gala-buehne')

# Ab 01.01.2027 führt Mickela ICONICS allein -> nach diesem Datum einmal neu bauen
NEW_OWNER = datetime.date.today() >= datetime.date(2027, 1, 1)
OWNER_BLOCK = (f'<p>ICONICS<br>Inhaberin: Mickela Löffel<br>{SITE["street"]}<br>{SITE["zip"]} {SITE["city"]}</p>' if NEW_OWNER else
               f'<p>ICONICS GbR<br>{SITE["street"]}<br>{SITE["zip"]} {SITE["city"]}</p><h2>Vertreten durch</h2><p>Mickela Löffel, Benjamin Braun (vertretungsberechtigte Gesellschafter)</p>')
OWNER_SHORT = 'ICONICS, Inhaberin Mickela Löffel' if NEW_OWNER else 'ICONICS GbR'

def build_legal():
    imp = f'''<section style="padding-top:150px"><div class="wrap narrow prose"><h1>Impressum</h1>
<h2>Angaben gemäß § 5 DDG</h2>{OWNER_BLOCK}
<h2>Kontakt</h2><p>Telefon: {SITE["phone"]}<br>E-Mail: <a href="mailto:{SITE["email"]}">{SITE["email"]}</a></p>
<h2>Verantwortlich für den Inhalt</h2><p>Mickela Löffel, Anschrift wie oben</p>
<h2>Social Media</h2><p>Dieses Impressum gilt auch für <a href="{SITE["instagram"]}">instagram.com/iconics.band</a> und <a href="{SITE["youtube"]}">youtube.com/@ICONICS_BAND</a>.</p>
<h2>Bildnachweise</h2><p>Fotos: © Martin Krubasik (Martinomedia)</p>
<h2>Verbraucherstreitbeilegung</h2><p>Wir sind nicht bereit oder verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p></div></section>'''
    page('impressum/', 'Impressum – ICONICS', 'Impressum der Live-Band ICONICS aus Karlsruhe.', imp, None, noindex=True)
    ds = f'''<section style="padding-top:150px"><div class="wrap narrow prose"><h1>Datenschutz­erklärung</h1>
<h2>1. Verantwortliche Stelle</h2><p>{OWNER_SHORT}, {SITE["street"]}, {SITE["zip"]} {SITE["city"]}<br>E-Mail: <a href="mailto:{SITE["email"]}">{SITE["email"]}</a>, Telefon: {SITE["phone"]}</p>
<h2>2. Überblick</h2><p>Diese Website setzt keine Cookies, verwendet keine Analyse- oder Tracking-Dienste und lädt Schriften lokal vom eigenen Server. Personenbezogene Daten verarbeiten wir nur, soweit es für den Betrieb der Website und die Bearbeitung eurer Anfragen nötig ist.</p>
<h2>3. Hosting</h2><p>Die Website wird bei GitHub Pages gehostet (GitHub Inc., 88 Colin P. Kelly Jr. St., San Francisco, CA 94107, USA). Beim Aufruf verarbeitet GitHub technisch notwendige Daten wie IP-Adresse, Datum und Uhrzeit, aufgerufene Seite und Browserinformationen, um die Website auszuliefern und die Sicherheit zu gewährleisten. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einer sicheren, stabilen Website). GitHub ist unter dem EU-US Data Privacy Framework zertifiziert. Weitere Informationen: <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Datenschutzerklärung von GitHub</a>.</p>
<h2>4. Anfrage-Formular</h2><p>Wenn ihr uns über das Formular eine Anfrage sendet, verarbeiten wir eure Angaben (z. B. Name, E-Mail, Telefon, Datum, Ort, Nachricht), um die Anfrage zu beantworten und ein Angebot zu erstellen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO (vorvertragliche Maßnahmen) sowie eure Einwilligung nach Art. 6 Abs. 1 lit. a DSGVO. Die Übermittlung erfolgt über Google Apps Script (Google Ireland Ltd., Gordon House, Barrow Street, Dublin 4, Irland), die Anfragen werden anschließend in unserem Projektmanagement-Tool monday.com (monday.com Ltd., Tel Aviv, Israel) gespeichert. Beide Anbieter verarbeiten die Daten in unserem Auftrag; für Übermittlungen in Drittländer bestehen Angemessenheitsbeschlüsse bzw. Zertifizierungen unter dem EU-US Data Privacy Framework. Wir löschen eure Daten, sobald sie für den Zweck nicht mehr erforderlich sind und keine gesetzlichen Aufbewahrungspflichten bestehen.</p>
<h2>5. Kontakt per E-Mail, Telefon oder WhatsApp</h2><p>Kontaktiert ihr uns direkt, verarbeiten wir eure Angaben zur Bearbeitung der Anfrage (Art. 6 Abs. 1 lit. b bzw. f DSGVO). Bei Kontakt über WhatsApp gelten zusätzlich die Datenschutzbestimmungen von WhatsApp (Meta Platforms Ireland Ltd.). Der WhatsApp-Button ist ein einfacher Link; Daten werden erst übertragen, wenn ihr ihn anklickt.</p>
<h2>6. YouTube-Videos</h2><p>Videos binden wir im erweiterten Datenschutzmodus (youtube-nocookie.com) ein. Eine Verbindung zu YouTube (Google Ireland Ltd.) entsteht erst, wenn ihr auf ein Video klickt. Dabei können Daten wie eure IP-Adresse an Google übertragen werden. Rechtsgrundlage ist eure Einwilligung durch den Klick (Art. 6 Abs. 1 lit. a DSGVO).</p>
<h2>7. Links zu sozialen Netzwerken</h2><p>Links zu Instagram, TikTok, YouTube und Spotify sind einfache Verlinkungen. Erst beim Anklicken gelangt ihr auf die jeweilige Plattform, deren Datenschutzbestimmungen dann gelten.</p>
<h2>8. Eure Rechte</h2><p>Ihr habt das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch (Art. 15–21 DSGVO) sowie das Recht, eine Einwilligung jederzeit für die Zukunft zu widerrufen. Außerdem könnt ihr euch bei einer Aufsichtsbehörde beschweren, z. B. beim Landesbeauftragten für den Datenschutz und die Informationsfreiheit Baden-Württemberg.</p>
<p class="small" style="margin-top:30px">Stand: {datetime.date.today().strftime("%m/%Y")}</p></div></section>'''
    page('datenschutz/', 'Datenschutzerklärung – ICONICS', 'Datenschutzerklärung der Website iconicsband.de.', ds, None, noindex=True)

def redirect(path, target):
    d = os.path.join(ROOT, path); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(f'<!DOCTYPE html><html lang="de"><head><meta charset="UTF-8"><title>Weiterleitung</title><link rel="canonical" href="{SITE["url"]}/{target}"><meta http-equiv="refresh" content="0; url=/{target}"><meta name="robots" content="noindex"></head><body><a href="/{target}">Weiter</a></body></html>')

def build_extra():
    redirect('buchen', 'kontakt/'); redirect('home', ''); redirect('wartung', '')
    page_404 = hero('404', 'Seite nicht gefunden', 'Diese Seite gibt es nicht (mehr). Aber unsere Musik schon.', 'iconics-das-fest-buehne-publikum', '<a class="btn" href="/">Zur Startseite</a>')
    page('404/', 'Seite nicht gefunden – ICONICS', 'Diese Seite existiert nicht.', page_404, None, noindex=True)
    os.replace(os.path.join(ROOT, '404', 'index.html'), os.path.join(ROOT, '404.html')); os.rmdir(os.path.join(ROOT, '404'))
    # 404.html liegt im Root, aber Pfade wurden für Tiefe 1 gebaut -> auf absolut umstellen
    p = os.path.join(ROOT, '404.html'); open(p, 'w').write(open(p).read().replace('"../', '"/'))
    sm = ''.join(f'<url><loc>{SITE["url"]}/{p}</loc><lastmod>{TODAY}</lastmod></url>' for p in PAGES)
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE["url"]}/sitemap.xml\n')
    open(os.path.join(ROOT, 'CNAME'), 'w').write('iconicsband.de\n')
    open(os.path.join(ROOT, '.nojekyll'), 'w').write('')

def build_ausland():
    a = AUSLAND; o = OFFERS['hochzeiten']
    body = hero('Hochzeit im Ausland', a['h1'], a['lead'], 'iconics-band-see',
                btn_anfrage('Termin prüfen', 'Hochzeit') + '<a class="btn ghost" href="#musik">Reinhören</a>', alt='ICONICS live bei einer Hochzeit am See')
    body += f'''<section><div class="wrap split"><div><span class="eyebrow">Destination Wedding</span><h2>{a["local_h"]}</h2><p class="lead" style="margin-top:16px">{a["local"]}</p></div><div>{img("iconics-band-gala-anzug", "ICONICS Hochzeitsband im Anzug")}</div></div></section>'''
    body += '<section class="alt"><div class="wrap">' + sec_head('Eure Besetzung', 'So kommt ICONICS zu euch') + '<div class="grid g3">' + ''.join(f'<article class="card img">{img(i, t + " – Hochzeitsband im Ausland")}<div class="in"><h3>{t}</h3><p>{d}</p></div></article>' for t, d, i in a['cards']) + '</div></div></section>'
    body += f'<section id="musik"><div class="wrap">{sec_head("Reinhören", "So klingt ICONICS")}{videos()}</div></section>'
    body += f'<section class="alt"><div class="wrap">{sec_head("Stimmen", "Was Hochzeitspaare sagen")}{testimonials(3, True)}</div></section>'
    body += f'<section><div class="wrap narrow">{sec_head("FAQ", "Fragen zur Hochzeit im Ausland")}{faq_list(AUSLAND_FAQ)}<p class="center" style="margin-top:26px"><a href="{{R}}faq/">Alle Fragen ansehen →</a></p></div></section>'
    body += cta('Eure Hochzeit im Ausland: Lasst uns sprechen', 'Schreibt uns Datum und Location. Wir melden uns innerhalb von 24 Stunden mit einem Angebot inklusive Anreise.', 'Hochzeit')
    page('hochzeitsband-ausland/', 'Hochzeitsband im Ausland – ICONICS | Live-Band für eure Destination Wedding',
         'Hochzeit auf Mallorca, in Italien oder auf den Kanaren? ICONICS aus Karlsruhe reist mit: als Duo oder volle Partyband, deutschsprachig, mit transparenten Reisekosten.', body, None, [faq_schema(AUSLAND_FAQ)], ogimg='iconics-band-see')

build_home()
build_ausland()
for k, o in OFFERS.items(): build_offer(k, o)
for k, c in CITIES.items(): build_city(k, c)
build_musik(); build_pakete(); build_band(); build_faq(); build_kontakt(); build_gala(); build_legal(); build_extra()
print('OK', len(PAGES), 'Seiten')
