#!/usr/bin/env python3
"""Static site generator for the sixth pools site, «Pisina Prokat - Spartakos», focused on Attica (Greek + English).

Run: python3 src/build.py   (rewrites ../site, which the Cloudflare worker "pisina-attiki" serves as-is)
Content: pages_el*.py / pages_en*.py (one dict per page, same keys in both languages).
Inside page text these short codes are expanded:
  {{k:KEY|text}}  link to page KEY in the same language (checked at build time)
  {{ph:NAME}}     photo NAME from src/photos with its caption (photos.py)
  {{cta}}         a call-to-action box (quote + WhatsApp)
  {{note|text}}   a highlighted note from the site team
Page fields used by the layout: slug, title, desc, h1, short, kicker, lead, hero, ticks, answer, secs, faq, rel, gal,
service (trust bar + reviews + Service schema), areas (list of places: chips + areaServed), article, noindex, no_form.
"""
import hashlib
import html
import json
import os
import re
import shutil
import sys
from datetime import date

from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
OUT = os.path.join(ROOT, "site")
sys.path.insert(0, HERE)

from photos import PHOTOS  # noqa: E402
import pages_el  # noqa: E402
import pages_en  # noqa: E402


def site_url():
    """The site address lives in one place: vars.SITE_URL in wrangler.jsonc."""
    with open(os.path.join(ROOT, "wrangler.jsonc"), encoding="utf-8") as f:
        conf = json.loads(re.sub(r"^\s*//.*$", "", f.read(), flags=re.M))
    return conf["vars"]["SITE_URL"].rstrip("/")


DOMAIN = site_url()
TODAY = date.today().isoformat()
VER = "1103a"
IMG = {}  # name -> (w, h) of the published jpg

PHONE, PHONE_TEL = "+30 212 104 8320", "+302121048320"
MOBILE, WA = "+30 693 650 5824", "306936505824"
EMAIL = "pisina.gr@gmail.com"
MAPS = "https://maps.google.com/?cid=370785818317058797"
FB = "https://www.facebook.com/pisina.com.gr"
IG = "https://www.instagram.com/pisines.spartakos"
BRAND = "Pisina Prokat - Spartakos"
NAME = {"el": BRAND, "en": BRAND}
CONTENT = {"el": pages_el, "en": pages_en}
ADDR = {"el": "Ξενοφώντος 112, 176 74 Καλλιθέα, Αττική", "en": "Xenofontos 112, 176 74 Kallithea, Attica, Greece"}
INK = "#26301a"

UI = {
    "el": dict(skip="Μετάβαση στο περιεχόμενο", menu="Μενού", quote="Κλείστε αυτοψία", home="Αρχική", call="Τηλέφωνο",
               toc="Σε αυτή τη σελίδα", faq="Συχνές ερωτήσεις", rel="Σχετικές σελίδες", gal="Από τα έργα μας", hours="Δευ–Σάβ 8:00–20:00",
               lang="EN", lang_t="English", priv="Απόρρητο & φωτογραφίες", tag="Πισίνες προκάτ σε όλη την Αττική",
               price="Τιμές δεν αναρτούμε. Κάθε πισίνα παίρνει δική της γραπτή κοστολόγηση, αφού δούμε το οικόπεδο.", zoom="Μεγέθυνση φωτογραφίας",
               short_a="Η σύντομη απάντηση", cta_h="Στείλτε μας μια φωτογραφία από την αυλή σας",
               cta_p="Με μια εικόνα και την περιοχή σάς λέμε από το τηλέφωνο αν και τι πισίνα χωράει. Η αυτοψία μετά είναι δωρεάν.",
               wa="Μήνυμα στο WhatsApp", revs="Τι γράφουν οι πελάτες μας στο Google", revs_all="Όλες οι κριτικές στο Google Maps",
               rights="Pisina Prokat - Spartakos · πισίνες προκάτ από γαλβανισμένο χάλυβα και μεμβράνη PVC, Αττική και νησιά.", copy="© Πισίνες Σπάρτακος",
               side_h="Αυτοψία χωρίς χρέωση", side_p="Ερχόμαστε στο οικόπεδο σε όποιο σημείο της Αττικής, μετράμε και σας στέλνουμε γραπτή προσφορά.",
               note="Από την εμπειρία μας", areas="Περιοχές που καλύπτουμε εδώ", top="Γραφείο στην Καλλιθέα · συνεργεία σε όλη την Αττική",
               trust=[("28", "χρόνια στις πισίνες"), ("10 έτη", "εγγύηση μεμβράνης Haogenplast"), ("Αττική", "από τα Μέγαρα ως το Σούνιο"), ("0 €", "για αυτοψία και προσφορά")]),
    "en": dict(skip="Skip to content", menu="Menu", quote="Book a site visit", home="Home", call="Phone",
               toc="On this page", faq="Frequently asked questions", rel="Related pages", gal="From our projects", hours="Mon–Sat 8:00–20:00",
               lang="ΕΛ", lang_t="Ελληνικά", priv="Privacy & photos", tag="Prefab pools across Attica",
               price="We do not post prices. Every pool gets its own written costing once we have seen the plot.", zoom="Enlarge photo",
               short_a="The short answer", cta_h="Send us a photo of your garden",
               cta_p="With one picture and the area we can tell you on the phone whether a pool fits and which one. The site visit afterwards is free.",
               wa="Message on WhatsApp", revs="What our clients write on Google", revs_all="All reviews on Google Maps",
               rights="Pisina Prokat - Spartakos · prefab pools in galvanised steel with a PVC membrane, Attica and the islands.", copy="© Spartakos Pools",
               side_h="Free site visit", side_p="We come to your plot anywhere in Attica, take measurements and send you a written quote.",
               note="From our experience", areas="Areas covered on this page", top="Office in Kallithea · crews all over Attica",
               trust=[("28", "years building pools"), ("10 yrs", "Haogenplast membrane warranty"), ("Attica", "from Megara to Sounion"), ("€0", "for the visit and the quote")]),
}

# Real Google reviews of the owner's business (same ones as on the other sites, word for word).
REVIEWS = [
    ("Mr. Spartakos is very professional, provides great service! We have the best pool and jacuzzis in Limnos.", "Elysian Limnos"),
    ("Μας εξήγησε από το πρώτο ραντεβού τη διαδικασία για την άδεια μικρής κλίμακας και τη σειρά των εργασιών, και μας συμβούλεψε να μην κάνουμε υπερβολές.", ""),
    ("Συνέπεια, ποιότητα και αμεσότητα σε όλες τις φάσεις. Τα χρονοδιαγράμματα και οι τεχνικές προδιαγραφές τηρήθηκαν σε όλα μας τα έργα.", ""),
]

ARROW = '<svg aria-hidden="true" viewBox="0 0 20 20" width="16" height="16"><path fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" d="M4 10h11m-4-4 4 4-4 4"/></svg>'


def esc(s):
    return html.escape(s, quote=True)


def strip(s):
    return re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", s)).strip()


# ---------------- images ----------------
def build_images():
    """src/photos/NAME.jpg -> img/NAME.jpg (max 1200 wide, what Google Images indexes) + NAME-600.webp + NAME-1200.webp + og."""
    src, dst = os.path.join(HERE, "photos"), os.path.join(OUT, "img")
    os.makedirs(dst, exist_ok=True)
    for f in sorted(os.listdir(src)):
        if not f.endswith(".jpg"):
            continue
        name = f[:-4]
        if name not in PHOTOS:
            sys.exit("photo without caption in photos.py: " + name)
        im = ImageOps.exif_transpose(Image.open(os.path.join(src, f))).convert("RGB")
        big = im.copy()
        big.thumbnail((1200, 1500), Image.LANCZOS)
        IMG[name] = big.size
        jpg = os.path.join(dst, name + ".jpg")
        if not os.path.exists(jpg):
            big.save(jpg, quality=80, optimize=True, progressive=True)
        for w in (600, 1200):
            out = os.path.join(dst, "%s-%d.webp" % (name, w))
            if not os.path.exists(out):
                r = im.copy()
                r.thumbnail((w, w * 2), Image.LANCZOS)
                r.save(out, "WEBP", quality=74, method=6)
        og = os.path.join(dst, name + "-og.jpg")
        if not os.path.exists(og):
            ImageOps.fit(im, (1200, 630), Image.LANCZOS).save(og, quality=80, optimize=True, progressive=True)


def pic(name, lang, sizes="(min-width: 1000px) 50vw, 100vw", eager=False, zoom=True, alt=None):
    w, h = IMG[name]
    alt = alt or PHOTOS[name][0 if lang == "el" else 1]
    srcset = "/img/%s-600.webp 600w" % name + (", /img/%s-1200.webp 1200w" % name if w >= 900 else "")
    img = '<picture><source type="image/webp" srcset="%s" sizes="%s"><img src="/img/%s.jpg" width="%d" height="%d" alt="%s"%s></picture>' % (
        srcset, sizes, name, w, h, esc(alt), ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"')
    if zoom:
        return '<a class="zoom" href="/img/%s.jpg" data-cap="%s" title="%s">%s</a>' % (name, esc(alt), UI[lang]["zoom"], img)
    return img


def fig(name, lang, sizes="(min-width: 1000px) 720px, 100vw", cls="ph"):
    cap = PHOTOS[name][0 if lang == "el" else 1]
    return '<figure class="%s">%s<figcaption>%s</figcaption></figure>' % (cls, pic(name, lang, sizes), cap)


def gallery(names, lang, cls="grid-ph"):
    return '<div class="%s">%s</div>' % (cls, "".join(fig(n, lang, "(min-width: 1000px) 30vw, 50vw", "ph ph-g") for n in names))


# ---------------- pages ----------------
PAGES = {}  # (lang, key) -> page dict


def path_of(lang, key):
    return PAGES[(lang, key)]["path"]


def cta_box(lang):
    u = UI[lang]
    return ('<aside class="callout"><div><b>%s</b><p>%s</p></div><div class="callout-b">'
            '<a class="btn" href="#aftopsia">%s%s</a><a class="btn btn-ghost" href="https://wa.me/%s">%s</a></div></aside>') % (
        u["cta_h"], u["cta_p"], u["quote"], ARROW, WA, u["wa"])


def expand(text, lang, used):
    def link(m):
        key, label = m.group(1), m.group(2)
        if (lang, key) not in PAGES:
            raise SystemExit("unknown link key %s in %s" % (key, lang))
        return '<a href="%s">%s</a>' % (path_of(lang, key), label)

    def photo(m):
        used.append(m.group(1))
        if m.group(1) not in PHOTOS:
            raise SystemExit("unknown photo " + m.group(1))
        return fig(m.group(1), lang)
    text = text.replace("{{cta}}", cta_box(lang))
    text = re.sub(r"\{\{note\|([^}]+)\}\}", lambda m: '<p class="note"><b>%s</b>%s</p>' % (UI[lang]["note"], m.group(1)), text)
    text = re.sub(r"\{\{k:([a-z0-9_]+)\|([^}]+)\}\}", link, text)
    return re.sub(r"\{\{ph:([a-z0-9-]+)\}\}", photo, text)


LOGO = open(os.path.join(HERE, "static", "logo.svg"), encoding="utf-8").read().replace("<svg ", '<svg aria-hidden="true" class="logo" ', 1)
LOGO = re.sub(r"<title>.*?</title>", "", LOGO)
WA_ICON = ('<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.3.8 3.2.7a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.2-.2-.5-.3z"/></svg>')
PHONE_ICON = '<svg aria-hidden="true" viewBox="0 0 24 24" width="17" height="17"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.3 11.4 11.4 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.3.2 2.5.6 3.6a1 1 0 0 1-.3 1z"/></svg>'


def brand(lang):
    return ('<a class="brand" href="%s">%s<span class="brand-t"><b>Pisina Prokat</b><small>Spartakos · %s</small></span></a>'
            % (path_of(lang, "home"), LOGO, "Αττική" if lang == "el" else "Attica"))


def header(p):
    lang, u = p["lang"], UI[p["lang"]]
    C = CONTENT[lang]
    nav = "".join('<a href="%s"%s>%s</a>' % (path_of(lang, k), ' aria-current="page"' if k == p["key"] else "", n) for k, n in C.NAV)
    groups = "".join('<div class="mcol"><p>%s</p>%s</div>' % (g, "".join('<a href="%s">%s</a>' % (path_of(lang, k), n) for k, n in links))
                     for g, links in C.MENU)
    other = "en" if lang == "el" else "el"
    return """<a class="skip" href="#main">{skip}</a>
<div class="topline"><div class="w topline-in"><span>{top}</span><span><a href="mailto:{email}">{email}</a> · {hours}</span></div></div>
<header class="hd"><div class="w hd-in">
 {brand}
 <nav class="hd-nav" aria-label="main">{nav}</nav>
 <div class="hd-act">
  <a class="hd-lang" href="{alt}" hreflang="{other}" lang="{other}" title="{lang_t}">{lang_b}</a>
  <a class="hd-tel" href="tel:{tel}" aria-label="{call} {phone}">{pi}<span>{phone}</span></a>
  <a class="btn btn-sm hide-s" href="#aftopsia">{quote}</a>
  <details class="dd"><summary aria-label="{menu}"><i></i><i></i><i></i></summary>
   <div class="dd-p"><div class="w dd-grid">{groups}
    <div class="mcol mcol-c"><p>{call}</p><a href="tel:{tel}">{phone}</a><a href="https://wa.me/{wa}">WhatsApp · Viber {mobile}</a><a href="mailto:{email}">{email}</a><span>{hours}</span></div>
   </div></div>
  </details>
 </div>
</div></header>
""".format(skip=u["skip"], top=u["top"], brand=brand(lang), nav=nav, alt=path_of(other, p["key"]), hours=u["hours"],
           other=other, lang_t=u["lang_t"], lang_b=u["lang"], quote=u["quote"], pi=PHONE_ICON,
           menu=u["menu"], groups=groups, call=u["call"], tel=PHONE_TEL, phone=PHONE, wa=WA, mobile=MOBILE, email=EMAIL)


def crumbs_list(p):
    lang = p["lang"]
    items = [(UI[lang]["home"], path_of(lang, "home"))]
    if p.get("parent"):
        pp = PAGES[(lang, p["parent"])]
        items.append((pp.get("short", pp["h1"]), pp["path"]))
    items.append((p.get("short", p["h1"]), p["path"]))
    return items


def crumbs(p):
    items = crumbs_list(p)
    li = "".join('<li><a href="%s">%s</a></li>' % (h, esc(n)) for n, h in items[:-1])
    li += '<li><span aria-current="page">%s</span></li>' % esc(items[-1][0])
    return '<nav class="bc" aria-label="breadcrumb"><ol>%s</ol></nav>' % li


def lead_form(lang, title=None, wide=False):
    """The quote form. wide=True: the horizontal bar right under the home hero; otherwise the card in the closing section."""
    f = CONTENT[lang].FORM
    opts = "".join('<option>%s</option>' % esc(o) for o in f["opts"])
    areas = "".join('<option>%s</option>' % esc(o) for o in f["areas"])
    return """<form class="lf{wide}" novalidate>
  <p class="lf-h">{h}</p>
  <label>{name}<input name="name" autocomplete="name" required></label>
  <label>{phl}<input name="phone" type="tel" autocomplete="tel" required></label>
  <label>{area}<select name="area">{areas}</select></label>
  <label>{type}<select name="type">{opts}</select></label>
  <label class="lf-msg">{msg}<textarea name="msg" rows="2" placeholder="{ph}"></textarea></label>
  <input class="hp" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
  <div class="lf-go"><button class="btn btn-lg" type="submit">{send}{arrow}</button></div>
  <p class="lf-alt">{alt} <button class="lnk" type="button" data-via="wa">WhatsApp</button> · <button class="lnk" type="button" data-via="viber">Viber</button> · <button class="lnk" type="button" data-via="mail">Email</button></p>
  <div class="lf-res" hidden role="status"></div>
  <p class="lf-small">{note} <a href="{priv}">{privt}</a></p>
 </form>""".format(wide=" lf-wide" if wide else "", h=title or f["card"], opts=opts, areas=areas, phl=f["phone"], arrow=ARROW,
                   priv=path_of(lang, "privacy"),
                   **{k: v for k, v in f.items() if k not in ("opts", "areas", "phone", "perks", "h", "card")})


def form(lang, title=None, fid="aftopsia"):
    f = CONTENT[lang].FORM
    perks = "".join("<li><b>%02d</b>%s</li>" % (i + 1, x) for i, x in enumerate(f["perks"]))
    return """<section class="close" id="{fid}"><div class="w close-in">
 <div class="close-t"><p class="eyebrow">{eb}</p><h2>{h}</h2><p>{p}</p><ol class="steps3">{perks}</ol>
  <p class="close-call"><a href="tel:{tel}">{pi}{phone}</a><a href="https://wa.me/{wa}">{wai}{mobile}</a></p>
 </div>
 {card}
</div></section>
""".format(fid=fid, perks=perks, tel=PHONE_TEL, phone=PHONE, wa=WA, wai=WA_ICON, pi=PHONE_ICON, mobile=MOBILE, eb=f["eb"],
           h=title or f["h"], p=f["p"], card=lead_form(lang))


def trust(lang):
    return '<div class="facts"><div class="w facts-in">%s</div></div>' % "".join(
        "<div><b>%s</b><span>%s</span></div>" % t for t in UI[lang]["trust"])


def reviews(lang):
    u = UI[lang]
    cards = "".join('<figure class="rv"><span class="rv-s" aria-label="5/5">★★★★★</span><blockquote>%s</blockquote><figcaption>%sGoogle Maps</figcaption></figure>' % (
        esc(t), esc(n) + " · " if n else "") for t, n in REVIEWS)
    return '<section class="sec sec-sky"><div class="w"><div class="sec-h"><h2>%s</h2><a class="more" href="%s" rel="noopener">%s %s</a></div><div class="rvs">%s</div></div></section>' % (
        u["revs"], MAPS, u["revs_all"], ARROW, cards)


def footer(p):
    lang, u = p["lang"], UI[p["lang"]]
    C = CONTENT[lang]
    cols = "".join('<div><h3>%s</h3>%s</div>' % (g, "".join('<a href="%s">%s</a>' % (path_of(lang, k), n) for k, n in links))
                   for g, links in C.MENU[:4])
    return """<footer class="ft"><div class="w ft-g">
 <div class="ft-b">{brand}
  <p>{addr}<br><a href="tel:{tel}">{phone}</a> · <a href="https://wa.me/{wa}">{mobile}</a><br><a href="mailto:{email}">{email}</a><br>{hours}</p>
  <p><a href="{maps}" rel="noopener">Google Maps</a> · <a href="{fb}" rel="noopener">Facebook</a> · <a href="{ig}" rel="noopener">Instagram</a></p>
  <p class="ft-s">{price}</p></div>
 {cols}
</div><div class="w ft-e"><span>© 2026 {rights}</span><a href="{priv}">{privt}</a></div></footer>
<a class="wa-btn" href="https://wa.me/{wa}" aria-label="WhatsApp">{wai}</a>
<nav class="mob" aria-label="contact"><a href="tel:{tel}">{pi}{call}</a><a href="https://wa.me/{wa}">{wai}WhatsApp</a><a class="mob-q" href="#aftopsia">{quote}</a></nav>
<div class="lb" hidden><button class="lb-x" aria-label="close">×</button><button class="lb-p" aria-label="previous">‹</button><figure><img alt=""><figcaption></figcaption></figure><button class="lb-n" aria-label="next">›</button></div>
""".format(brand=brand(lang), addr=ADDR[lang], tel=PHONE_TEL, phone=PHONE, wa=WA, wai=WA_ICON, pi=PHONE_ICON, hours=u["hours"],
           mobile=MOBILE, email=EMAIL, maps=MAPS, fb=FB, ig=IG, price=u["price"], cols=cols, rights=u["rights"],
           priv=path_of(lang, "privacy"), privt=u["priv"], call=u["call"], quote=u["quote"])


ATTICA = {"el": ["Αθήνα", "Πειραιάς", "Βόρεια προάστια", "Νότια προάστια", "Μεσόγεια", "Ανατολική Αττική", "Δυτική Αττική", "Σαλαμίνα", "Αίγινα"],
          "en": ["Athens", "Piraeus", "Northern suburbs of Athens", "Southern suburbs of Athens", "Mesogeia", "East Attica", "West Attica", "Salamina", "Aegina"]}


def place(n, lang):
    return {"@type": "Place", "name": n, "containedInPlace": {"@type": "AdministrativeArea", "name": "Αττική" if lang == "el" else "Attica"}}


def business_ld(lang):
    return {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": DOMAIN + "/#business",
        "name": NAME[lang], "alternateName": ["Pisina Prokat Spartakos", "Πισίνες Προκάτ Σπάρτακος", "Πισίνες Σπάρτακος", "Spartakos Pools"],
        "description": "Πισίνες προκάτ από γαλβανισμένο χάλυβα με μεμβράνη PVC, σε όλη την Αττική." if lang == "el"
        else "Prefab pools in galvanised steel with a PVC membrane, all over Attica.",
        "url": DOMAIN + path_of(lang, "home"), "logo": DOMAIN + "/icon-512.png",
        "image": DOMAIN + "/img/pisina-limnos-fotismeni-to-vrady.jpg", "telephone": PHONE_TEL, "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": "Ξενοφώντος 112" if lang == "el" else "Xenofontos 112",
                    "addressLocality": "Καλλιθέα" if lang == "el" else "Kallithea", "postalCode": "176 74",
                    "addressRegion": "Αττική" if lang == "el" else "Attica", "addressCountry": "GR"},
        "geo": {"@type": "GeoCoordinates", "latitude": 37.9556, "longitude": 23.7024},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                                       "opens": "08:00", "closes": "20:00"}],
        "hasMap": MAPS,
        "areaServed": [{"@type": "AdministrativeArea", "name": "Αττική" if lang == "el" else "Attica"}] + [place(n, lang) for n in ATTICA[lang]],
        "sameAs": [FB, IG, MAPS], "priceRange": "κατόπιν αυτοψίας" if lang == "el" else "after a site visit",
        "contactPoint": [{"@type": "ContactPoint", "telephone": "+" + WA, "contactType": "sales", "areaServed": "GR", "availableLanguage": ["el", "en"]}],
    }


def image_ld(names, p):
    lang = p["lang"]
    out = []
    for i, n in enumerate(dict.fromkeys(names)):
        d = PHOTOS[n][0 if lang == "el" else 1]
        w, h = IMG[n]
        hg = n.startswith("haogenplast")
        out.append({"@context": "https://schema.org", "@type": "ImageObject", "contentUrl": "%s/img/%s.jpg" % (DOMAIN, n),
                    "url": "%s/img/%s.jpg" % (DOMAIN, n), "name": d, "caption": d, "description": d,
                    "width": w, "height": h, "encodingFormat": "image/jpeg", "inLanguage": lang,
                    "creditText": "Haogenplast" if hg else "Πισίνες Σπάρτακος / Pisina Prokat - Spartakos",
                    "copyrightNotice": "© Haogenplast" if hg else UI[lang]["copy"],
                    "creator": {"@type": "Organization", "name": "Haogenplast" if hg else "Πισίνες Σπάρτακος"},
                    "license": DOMAIN + path_of(lang, "privacy") + "#photos",
                    "acquireLicensePage": DOMAIN + path_of(lang, "contact"),
                    "representativeOfPage": i == 0})
    return out


def head(p, images):
    lang = p["lang"]
    url = DOMAIN + p["path"]
    el, en = (p["path"], path_of("en", p["key"])) if lang == "el" else (path_of("el", p["key"]), p["path"])
    alt = ('<link rel="alternate" hreflang="el" href="%s%s"><link rel="alternate" hreflang="en" href="%s%s">'
           '<link rel="alternate" hreflang="x-default" href="%s%s">') % (DOMAIN, el, DOMAIN, en, DOMAIN, el)
    og = "%s/img/%s-og.jpg" % (DOMAIN, p["hero"])
    ld = [business_ld(lang)]
    if p["key"] != "home":
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + h} for i, (n, h) in enumerate(crumbs_list(p))]})
    if p.get("service"):
        served = [place(n, lang) for n in p["areas"]] if p.get("areas") else {"@type": "AdministrativeArea", "name": "Αττική" if lang == "el" else "Attica"}
        ld.append({"@context": "https://schema.org", "@type": "Service", "name": p["h1"], "serviceType": p.get("stype", p.get("short", p["h1"])),
                   "description": p["desc"], "url": url, "provider": {"@id": DOMAIN + "/#business"}, "areaServed": served,
                   "image": "%s/img/%s.jpg" % (DOMAIN, p["hero"])})
    ld.append({"@context": "https://schema.org", "@type": "Article" if p.get("article") else "WebPage", "@id": url + "#page",
               ("headline" if p.get("article") else "name"): p["h1"], "description": p["desc"], "url": url, "inLanguage": lang,
               "primaryImageOfPage": {"@type": "ImageObject", "contentUrl": "%s/img/%s.jpg" % (DOMAIN, p["hero"])},
               "image": ["%s/img/%s.jpg" % (DOMAIN, n) for n in list(dict.fromkeys(images))[:6]],
               "isPartOf": {"@type": "WebSite", "name": NAME[lang], "url": DOMAIN + "/"},
               "publisher": {"@id": DOMAIN + "/#business"}, "dateModified": p.get("mod", TODAY)})
    if p.get("faq"):
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in p["faq"]]})
    ld += image_ld(images, p)
    lds = "".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in ld)
    return """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">{alt}
<meta name="geo.region" content="GR-I">
<meta name="geo.placename" content="{geo}">
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="{site}">
<meta property="og:locale" content="{locale}">
<meta property="og:locale:alternate" content="{olocale}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{ogalt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#4f5d2a">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Piazzolla:opsz,wght@8..30,600;8..30,800&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="/assets/style.css?v={ver}">
{lds}
</head>
""".format(lang=lang, title=esc(p["title"]), desc=esc(p["desc"]), url=url, alt=alt, og=og, site=NAME[lang],
           robots="noindex, follow" if p.get("noindex") else "index, follow, max-image-preview:large",
           geo=esc(", ".join(p["areas"][:3]) if p.get("areas") else ("Αττική" if lang == "el" else "Attica")),
           ogtype="article" if p.get("article") else "website", locale="el_GR" if lang == "el" else "en_GB",
           olocale="en_GB" if lang == "el" else "el_GR", ogalt=esc(PHOTOS[p["hero"]][0 if lang == "el" else 1]),
           ver=VER, lds=lds)


def sid(t):
    return "t-" + hashlib.md5(t.encode("utf-8")).hexdigest()[:6]


def page_body(p, used):
    """Inner page: split intro (text left, photo right), chip contents, article + sticky side card."""
    lang, u = p["lang"], UI[p["lang"]]
    ticks = "".join("<li>%s</li>" % t for t in p.get("ticks", []))
    used.insert(0, p["hero"])
    chips = ""
    if p.get("areas"):
        chips = '<div class="areas"><p>%s</p><ul>%s</ul></div>' % (u["areas"], "".join("<li>%s</li>" % esc(a) for a in p["areas"]))
    top = """<section class="intro"><div class="w intro-in">
 <div class="intro-t">{crumbs}<p class="eyebrow">{kicker}</p><h1>{h1}</h1><p class="lead">{lead}</p>
  {ticks}
  <div class="cta"><a class="btn" href="#aftopsia">{quote}{arrow}</a><a class="btn btn-ghost" href="https://wa.me/{wa}">{wai}WhatsApp</a></div>
 </div>
 <figure class="intro-ph">{img}<figcaption>{cap}</figcaption></figure>
</div></section>{chips}""".format(crumbs=crumbs(p), kicker=p.get("kicker", ""), h1=p["h1"], lead=expand(p["lead"], lang, used),
                                  ticks='<ul class="ok">%s</ul>' % ticks if ticks else "", quote=u["quote"], wa=WA, wai=WA_ICON, arrow=ARROW,
                                  img=pic(p["hero"], lang, "(min-width: 1000px) 46vw, 100vw", eager=True, zoom=False),
                                  cap=PHOTOS[p["hero"]][0 if lang == "el" else 1], chips='<div class="w">%s</div>' % chips if chips else "")
    secs = p.get("secs", [])
    body = []
    if p.get("answer"):
        body.append('<div class="short"><p class="eyebrow">%s</p><p>%s</p></div>' % (u["short_a"], expand(p["answer"], lang, used)))
    if len(secs) > 2:
        body.append('<nav class="toc" aria-label="%s"><p>%s</p><ol>%s</ol></nav>' % (
            u["toc"], u["toc"], "".join('<li><a href="#%s">%s</a></li>' % (sid(h), h) for h, _ in secs)))
    for i, (h2, txt) in enumerate(secs):
        body.append('<section id="%s"><h2>%s</h2>%s</section>' % (sid(h2), h2, expand(txt, lang, used)))
        if i == 1 and len(secs) > 3:
            body.append(cta_box(lang))
    side = """<aside class="aside"><div class="aside-c"><p class="aside-h">{h}</p><p>{p}</p><a class="btn" href="#aftopsia">{quote}{arrow}</a>
<a class="aside-tel" href="tel:{tel}">{pi}{phone}</a><a class="aside-tel" href="https://wa.me/{wa}">{wai}{mobile}</a></div></aside>""".format(
        h=u["side_h"], p=u["side_p"], quote=u["quote"], tel=PHONE_TEL, phone=PHONE, arrow=ARROW, pi=PHONE_ICON, wa=WA, wai=WA_ICON, mobile=MOBILE)
    out = [top, '<div class="w doc"><article class="txt">%s</article>%s</div>' % ("".join(body), side)]
    if p.get("gal"):
        used.extend(p["gal"])
        out.append('<section class="sec sec-stone"><div class="w"><h2>%s</h2>%s</div></section>' % (u["gal"], gallery(p["gal"], lang)))
    return "".join(out)


def faq_html(faq, lang, title):
    return '<section class="sec"><div class="w faq"><h2>%s</h2><div>%s</div></div></section>' % (title, "".join(
        '<details class="fq"><summary>%s</summary><div><p>%s</p></div></details>' % (q, a) for q, a in faq))


def related(p, used):
    lang = p["lang"]
    cards = []
    for k in p.get("rel", []):
        r = PAGES[(lang, k)]
        used.append(r["hero"])
        cards.append('<a class="card" href="%s">%s<span class="card-t"><b>%s</b><small>%s</small></span></a>' % (
            r["path"], pic(r["hero"], lang, "(min-width: 1000px) 22vw, 50vw", zoom=False, alt=r.get("short", r["h1"])),
            r.get("short", r["h1"]), r.get("card", r["desc"])))
    if not cards:
        return ""
    return '<section class="sec"><div class="w"><h2>%s</h2><div class="cards">%s</div></div></section>' % (UI[lang]["rel"], "".join(cards))


def render(p):
    lang = p["lang"]
    used = []
    if p.get("secs"):
        main = page_body(p, used)
    else:
        used.append(p["hero"])
        main = expand(p["body"](p, sys.modules[__name__]) if callable(p["body"]) else p["body"], lang, used)
    if p.get("service"):
        main += trust(lang) + reviews(lang)
    if p.get("faq"):
        main += faq_html(p["faq"], lang, p.get("faq_title", UI[lang]["faq"]))
    main += related(p, used)
    if not p.get("no_form"):
        main += form(lang, p.get("form_title"), p.get("form_id", "aftopsia"))
    used += re.findall(r'src="/img/([a-z0-9-]+)\.jpg"', main)
    used = [x for x in dict.fromkeys(used)]
    p["images"] = used
    return "".join([head(p, used), '<body class="%s">' % p.get("cls", "inner"), header(p), '<main id="main">', main, "</main>",
                    footer(p), '<script src="/assets/app.js?v=%s" defer></script></body></html>\n' % VER])


def write(path, text):
    full = os.path.join(OUT, path.lstrip("/"))
    if full.endswith("/"):
        full += "index.html"
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def lastmods(pages):
    """lastmod changes only when a page's own text changes (src/lastmod.json, commit it)."""
    fn = os.path.join(HERE, "lastmod.json")
    try:
        old = json.load(open(fn, encoding="utf-8"))
    except FileNotFoundError:
        old = {}
    new = {}
    for p in pages:
        h = hashlib.sha1((DOMAIN + strip(p["html"].split('<main id="main">', 1)[1])).encode("utf-8")).hexdigest()[:12]
        prev = old.get(p["path"])
        new[p["path"]] = prev if prev and prev[0] == h else [h, TODAY]
    json.dump(new, open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    return {k: v[1] for k, v in new.items()}


def sitemaps(pages):
    mod = lastmods(pages)
    rows, irows = [], []
    for p in pages:
        if p.get("noindex"):
            continue
        el, en = path_of("el", p["key"]), path_of("en", p["key"])
        alts = ('<xhtml:link rel="alternate" hreflang="el" href="%s%s"/><xhtml:link rel="alternate" hreflang="en" href="%s%s"/>'
                '<xhtml:link rel="alternate" hreflang="x-default" href="%s%s"/>') % (DOMAIN, el, DOMAIN, en, DOMAIN, el)
        rows.append("<url><loc>%s%s</loc><lastmod>%s</lastmod>%s</url>" % (DOMAIN, p["path"], mod[p["path"]], alts))
        imgs = "".join("<image:image><image:loc>%s/img/%s.jpg</image:loc></image:image>" % (DOMAIN, n) for n in p["images"][:50])
        irows.append("<url><loc>%s%s</loc>%s</url>" % (DOMAIN, p["path"], imgs))
    head_ = '<?xml version="1.0" encoding="UTF-8"?>\n'
    write("/sitemap-pages.xml", head_ + '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "\n".join(rows) + "\n</urlset>\n")
    write("/sitemap-images.xml", head_ + '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
          + "\n".join(irows) + "\n</urlset>\n")
    write("/sitemap.xml", head_ + '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join("<sitemap><loc>%s/%s</loc><lastmod>%s</lastmod></sitemap>\n" % (DOMAIN, f, max(mod.values()))
                    for f in ("sitemap-pages.xml", "sitemap-images.xml")) + "</sitemapindex>\n")


def main():
    if os.path.isdir(OUT):
        for f in os.listdir(OUT):
            if f != "img":
                full = os.path.join(OUT, f)
                shutil.rmtree(full) if os.path.isdir(full) else os.remove(full)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    build_images()
    for f in os.listdir(os.path.join(HERE, "static")):
        shutil.copy(os.path.join(HERE, "static", f), os.path.join(OUT, "assets" if f.endswith((".css", ".js")) else "", f))
    for lang in ("el", "en"):
        for key, p in CONTENT[lang].PAGES.items():
            p.update(key=key, lang=lang)
            p.setdefault("path", ("/" if lang == "el" else "/en/") + (p["slug"] + "/" if p.get("slug") else ""))
            PAGES[(lang, key)] = p
    keys = {lang: {k for (l, k) in PAGES if l == lang} for lang in ("el", "en")}
    if keys["el"] != keys["en"]:
        sys.exit("pages missing in one language: %s" % (keys["el"] ^ keys["en"]))
    pages = list(PAGES.values())
    for p in pages:
        p["html"] = render(p)
        write(p["path"], p["html"])
    # checks: internal links, title/description length, duplicate titles
    paths = {p["path"] for p in pages}
    bad = sorted({(p["path"], h) for p in pages for h in re.findall(r'href="(/[^"#?]*)', p["html"])
                  if not h.startswith(("/img/", "/assets/")) and "." not in h.rsplit("/", 1)[-1] and h not in paths})
    for b in bad:
        print("BROKEN LINK", *b)
    titles = {}
    for p in pages:
        titles.setdefault(p["title"], []).append(p["path"])
        if not 25 <= len(p["title"]) <= 70:
            print("TITLE LENGTH %d %s" % (len(p["title"]), p["path"]))
        if not 70 <= len(p["desc"]) <= 165:
            print("DESC LENGTH %d %s" % (len(p["desc"]), p["path"]))
    for t, ps in titles.items():
        if len(ps) > 1:
            print("DUPLICATE TITLE", t, ps)
    for lang in ("el", "en"):
        nf = dict(CONTENT[lang].NOT_FOUND, key="home", lang=lang, path="/404.html" if lang == "el" else "/en/404.html", noindex=True)
        write(nf["path"], render(nf))
    sitemaps(pages)
    write("/robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % DOMAIN)
    write("/_headers", "/img/*\n  Cache-Control: public, max-age=2592000\n/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n"
          "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n")
    write("/site.webmanifest", json.dumps({"name": BRAND, "short_name": "Pisina Prokat", "start_url": "/", "display": "browser",
                                           "background_color": "#fbfaf6", "theme_color": "#4f5d2a",
                                           "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                                                     {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, ensure_ascii=False))
    for f in os.listdir(os.path.join(OUT, "img")):
        if re.sub(r"(-600|-1200|-og)?\.(webp|jpg)$", "", f) not in IMG:
            os.remove(os.path.join(OUT, "img", f))
    words = sum(len(strip(p["html"].split('<main id="main">', 1)[1]).split()) for p in pages)
    print("pages:", len(pages), "words:", words, "photos:", len(IMG), "broken links:", len(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
