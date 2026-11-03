"""English pages, part 1: navigation, form, home, projects, FAQ, contact, privacy, 404.
Part 2 = Attica areas (pages_en2.py), part 3 = pool types (pages_en3.py), part 4 = guides (pages_en4.py).
Same keys as the Greek pages; English slugs under /en/."""
from pages_el import zones

NAV = [("attica", "Areas"), ("rect", "Pools"), ("process", "How we work"), ("projects", "Projects"),
       ("faq", "FAQ"), ("contact", "Contact")]

MENU = [
    ("Attica", [("attica", "All of Attica"), ("athens", "Athens, Piraeus, south-central"), ("north", "Northern suburbs"),
                ("penteli", "Penteli, Melissia, Vrilissia"), ("south", "Glyfada, Voula, Varkiza"), ("mesogeia", "Mesogeia"),
                ("lavreotiki", "Saronida & Lavreotiki"), ("marathon", "Rafina & Marathon"), ("oropos", "Oropos & Kapandriti"),
                ("west", "West Attica"), ("salamina", "Salamina & Aegina")]),
    ("Pools", [("rect", "Rectangular garden pool"), ("yard", "Small courtyard pool"), ("roof", "Rooftop pool"),
               ("infinity", "Infinity / overflow pool"), ("slope", "Pool on a sloping plot"), ("raised", "Raised pool"),
               ("spa", "Spa with hydromassage"), ("kids", "Family pool with shallow end"), ("villa", "For villas & Airbnb"),
               ("renovation", "Pool renovation")]),
    ("Guides", [("permit", "Small-scale works permit"), ("budget", "What drives the cost"), ("process", "How we work"),
                ("compare", "Prefab or concrete"), ("liner", "Membrane & colours"), ("equipment", "Plant room"),
                ("water", "Water for filling"), ("climate", "Attica climate & season"), ("care", "Maintenance")]),
    ("Pisina Prokat", [("projects", "Project photos"), ("faq", "FAQ"), ("contact", "Contact")]),
]

FORM = dict(eb="Free site visit", h="Tell us where the plot is. We will come and look at it.",
            card="Site visit & written quote",
            p="Fill in two details and pick your area. The technician who will do the measuring calls you back to agree a day and time.",
            perks=["We talk on the phone or on WhatsApp", "Site visit at your plot, free of charge", "Written quote with a drawing and a breakdown"],
            name="Name", phone="Phone", area="Area", type="What you need",
            areas=["Athens / Piraeus", "Northern suburbs", "Southern suburbs", "Mesogeia", "East Attica", "West Attica",
                   "Salamina / Aegina", "Outside Attica"],
            opts=["New garden pool", "Pool for a small yard or roof", "Infinity / overflow pool", "Spa with hydromassage",
                  "Renovating an existing pool", "Not sure yet, I want advice"],
            msg="Something about the space (optional)", ph="e.g. garden 9 × 7 m, level, access for a small digger",
            send="Book my site visit", alt="Or send the same message by",
            note="Your details are used only to reply to you.", privt="Privacy")

ZONES = [("athens", "Athens, Piraeus & south-central", "Kallithea, Palaio Faliro, Nea Smyrni, Alimos. Roofs and small yards."),
         ("north", "Northern suburbs", "Kifisia, Ekali, Politeia, Nea Erythraia, Dionysos, Drosia."),
         ("penteli", "Penteli, Melissia, Vrilissia", "Hillsides, pines, rocky ground and city views."),
         ("south", "Glyfada, Voula, Varkiza", "Plots near the sea, salt air and wind."),
         ("mesogeia", "Mesogeia", "Pallini, Gerakas, Paiania, Spata, Koropi, Markopoulo."),
         ("lavreotiki", "Saronida & Lavreotiki", "Anavyssos, Palaia Fokaia, Lagonisi, Keratea, Sounion."),
         ("marathon", "Rafina & Marathon", "Artemida, Pikermi, Nea Makri, Schinias. Holiday homes in the meltemi."),
         ("oropos", "Oropos & Kapandriti", "Oropos, Kalamos, Varnavas, Avlonas, Malakasa."),
         ("west", "West Attica", "Megara, Nea Peramos, Mandra, Vilia, Erythres."),
         ("salamina", "Salamina & Aegina", "Materials on the ferry, a crew that stays on the island.")]


def _home(p, B):
    L = lambda k: B.path_of("en", k)  # noqa: E731
    pc = lambda n: B.pic(n, "en", "(min-width: 1000px) 25vw, 50vw", zoom=False)  # noqa: E731
    tiles = [("rect", "pisina-se-gkazon-me-xylo", "Rectangular garden pool", "The most practical shape for a family, with steps and a shallow end."),
             ("yard", "mikri-pisina-ston-kipo-kataskevi", "Small courtyard pool", "For city plots, starting from a few square metres."),
             ("infinity", "pisina-yperxeilisis-me-lofous", "Infinity / overflow pool", "Water spills into a gutter and meets the view."),
             ("raised", "anyspomeni-pisina-me-pagko", "Raised pool", "When the rock will not let us dig deep."),
             ("spa", "ydromasaz-kato-apo-kalamia-limnos", "Spa with hydromassage", "Warm water and jets, from March to November."),
             ("renovation", "gkri-membrani-adeia-pisina", "Pool renovation", "Old pool losing water? A new membrane on top.")]
    cards = "".join('<a class="card" href="%s">%s<span class="card-t"><b>%s</b><small>%s</small><i>Learn more</i></span></a>' % (L(k), pc(n), t, s) for k, n, t, s in tiles)
    sw = B.gallery(["haogenplast-leuki-pisina", "haogenplast-ammos-pisina", "haogenplast-anoixto-gkri-pisina", "haogenplast-mavri-pisina"], "en")
    return """<section class="hero" id="aftopsia"><div class="w">
 <div class="hero-in">
  <div>
   <p class="eyebrow">Prefab pools all over Attica</p>
   <h1>A pool in your Attica garden, <em>without months of building site</em></h1>
   <p class="lead">We build permanent pools with galvanised steel walls and a Haogenplast membrane, from the northern suburbs to Saronida and from Salamina to Oropos. One crew, one written quote, one person to talk to.</p>
   <ul class="ok"><li>Site visit and quote free of charge</li><li>Pools up to 50 m² under the small-scale works approval</li><li>A few weeks of work at your home, not months</li></ul>
   <p class="hero-alt">Prefer to talk now? <a href="tel:{tel}">{phone}</a> · WhatsApp <a href="https://wa.me/{wa}">{mobile}</a></p>
  </div>
  <figure class="hero-ph">{hero}<span class="badge"><b>28</b>years<br>building pools</span><figcaption>{hero_cap}</figcaption></figure>
 </div>
 {form}
</div></section>
{trust}
<section class="sec"><div class="w">
 <div class="sec-h"><div><p class="eyebrow">Where we work</p><h2>Every corner of Attica has its own quirks</h2></div><a class="more" href="{attica}">Guide to all of Attica {arrow}</a></div>
 <p class="lead" style="max-width:760px">Digging into the rock of Penteli is one thing, a plot in Mesogeia another, and a roof terrace in Kallithea something else again. Pick your area to see what matters there.</p>
 {zones}
</div></section>
<section class="sec sec-stone"><div class="w">
 <div class="sec-h"><div><p class="eyebrow">What we build</p><h2>One building method, six very different pools</h2></div><a class="more" href="{villa}">Pools for villas and Airbnb {arrow}</a></div>
 <div class="cards">{cards}</div>
</div></section>
<section class="sec"><div class="w split">
 <div><p class="eyebrow">Why prefab in Attica</p><h2>Less dust in the neighbourhood, fewer days with an open site</h2>
  <p>In the Athens suburbs plots are usually fenced, streets narrow and neighbours close. A concrete pool means formwork, rebar, mixer trucks and weeks of waiting. A prefab pool arrives with its walls already cut at the factory. On site we bolt them together, level them, pour a concrete ring round the base and line the inside with a PVC membrane.</p>
  <ul class="ok"><li>A small digger fits through the garden gate</li><li>Very little spoil to truck away</li><li>Watertightness does not depend on render and tiles</li></ul>
  <p><a class="more" href="{compare}">Prefab or concrete: the comparison {arrow}</a></p></div>
 <div class="grid-ph grid-2">{m1}{m2}{m3}{m4}</div>
</div></section>
<section class="sec sec-olive"><div class="w">
 <div class="sec-h"><div><p class="eyebrow">How we work</p><h2>From the first phone call to the first swim</h2></div><a class="more" href="{process}" style="color:#ffd9cf">Every stage in detail {arrow}</a></div>
 <ol class="line"><li><b>Hello</b>You send us photos and the address.</li><li><b>Site visit</b>We measure and check ground, access, power and water.</li><li><b>Quote</b>In writing, with a drawing and every job listed.</li><li><b>Build</b>Digging, walls, pipework, membrane.</li><li><b>Handover</b>Filling, settings and how to use it all.</li></ol>
</div></section>
<section class="sec"><div class="w split">
 <div>{liner_fig}</div>
 <div><p class="eyebrow">Haogenplast membrane</p><h2>You choose the colour of the water</h2>
  <p>Under the strong Attica sun the membrane changes the whole look. White gives bright turquoise, sand feels like a beach, light grey a cool blue-green and black turns the water into a mirror. We bring samples to the site visit so you see them in your own light.</p>
  <p><a class="more" href="{liner}">Membrane ranges and colours {arrow}</a></p></div>
</div>
<div class="w" style="margin-top:34px">{sw}</div></section>
{reviews}
<section class="sec"><div class="w split">
 <div class="box"><p class="eyebrow">Before you start</p><h2>Guides for anyone thinking of a pool in Attica</h2>
  <ul class="ok"><li><a href="{permit}">What paperwork a pool up to 50 m² needs</a></li><li><a href="{budget}">What pushes the cost up or down</a></li><li><a href="{water}">Where the water for filling comes from</a></li><li><a href="{climate}">How many months you swim in Attica</a></li><li><a href="{equipment}">What goes in the plant room</a></li><li><a href="{care}">How much work the upkeep takes</a></li></ul></div>
 <div><p class="eyebrow">Projects</p><h2>Pools we have handed over</h2>{gal}<p style="margin-top:18px"><a class="more" href="{erga}">All photos {arrow}</a></p></div>
</div></section>
""".format(tel=B.PHONE_TEL, phone=B.PHONE, wa=B.WA, mobile=B.MOBILE, arrow=B.ARROW,
           form=B.lead_form("en", "Book a free site visit", wide=True), trust=B.trust("en"), reviews=B.reviews("en"),
           zones=zones(B, "en", ZONES), cards=cards, sw=sw,
           hero=B.pic("pisina-limnos-fotismeni-to-vrady", "en", "(min-width: 1000px) 48vw, 100vw", eager=True, zoom=False),
           hero_cap=B.PHOTOS["pisina-limnos-fotismeni-to-vrady"][1],
           m1=B.fig("galvanismena-toichomata-pisinas", "en", "(min-width: 1000px) 24vw, 50vw", "ph ph-g"),
           m2=B.fig("antiridies-piso-apo-toichoma", "en", "(min-width: 1000px) 24vw, 50vw", "ph ph-g"),
           m3=B.fig("leuki-membrani-etoimi", "en", "(min-width: 1000px) 24vw, 50vw", "ph ph-g"),
           m4=B.fig("tirkouaz-nero-leuki-membrani", "en", "(min-width: 1000px) 24vw, 50vw", "ph ph-g"),
           liner_fig=B.fig("lastixo-gemizei-pisina-mosaiko", "en"),
           gal=B.gallery(["pisina-dipla-se-petra-limnos", "pisina-me-thea-thalassa-apo-taratsa"], "en", "grid-ph grid-2"),
           attica=L("attica"), villa=L("villa"), compare=L("compare"), process=L("process"), liner=L("liner"), erga=L("projects"),
           permit=L("permit"), budget=L("budget"), water=L("water"), climate=L("climate"), equipment=L("equipment"), care=L("care"))


HOME = dict(path="/en/", title="Prefab pools in Attica, free site visit | Pisina Prokat",
            desc="Prefab pools all over Attica: northern and southern suburbs, Mesogeia, Saronida, Oropos, Salamina. Galvanised steel walls, Haogenplast membrane.",
            h1="Prefab pools in Attica", short="Home", hero="pisina-limnos-fotismeni-to-vrady", body=_home, cls="home", form_id="aftopsia-2",
            form_title="Let's set a day for a site visit",
            faq=[("Which parts of Attica do you cover?", "All of Attica: Athens and Piraeus, the northern and southern suburbs, Mesogeia, the east coast, Lavreotiki, Oropos, West Attica, plus Salamina and Aegina. Our office is in Kallithea."),
                 ("How long does the build take?", "Work on the plot takes a few weeks, because the walls arrive ready-made. Before that comes the time for the small-scale works approval. The schedule is written into the quote."),
                 ("Why is there no price list?", "Because two pools of the same size can cost very differently: rock digs differently from soil, and a digger driving into an open plot is not the same as one squeezing through a narrow passage. We give a written price only after seeing the space."),
                 ("What warranty does the pool have?", "The Haogenplast membrane has a ten-year written warranty from the manufacturer. Equipment carries its own brand warranty, and we stand behind the construction.")],
            faq_title="What clients ask us first")


def _projects(p, B):
    groups = [("Finished pools", ["pisina-dipla-se-petra-limnos", "pisina-se-gkazon-me-xylo", "xaplostres-se-deck-pisinas",
                                  "skouro-nero-dipla-sto-deck", "anthraki-pisina-skalia-deck", "pisina-me-thea-thalassa-apo-taratsa"]),
              ("Overflow, spa, raised", ["pisina-yperxeilisis-skouri", "pisina-yperxeilisis-me-lofous", "ydromasaz-kato-apo-kalamia-limnos",
                                         "anyspomeni-pisina-me-pagko", "anyspomeni-pisina-xylo-vrady", "schara-yperxeilisis-leuki-konta"]),
              ("After sunset", ["pisina-limnos-fotismeni-to-vrady", "led-provoleis-pisinas-nychta", "deck-kai-psifida-vradini-ora",
                                "skouri-pisina-kipos-me-fota"]),
              ("Halfway through the build", ["galvanismena-toichomata-pisinas", "lakkos-pisinas-me-solines", "antiridies-piso-apo-toichoma",
                                             "pato-pisinas-prin-ti-membrani", "goniaka-skalia-prin-tin-membrani", "skeletos-anyspomenis-pisinas",
                                             "kanali-yperxeilisis-apo-lamarina", "skimmer-stin-plevra-tis-pisinas", "xylino-deck-se-exelixi"]),
              ("Membrane, steps, coping", ["gkri-membrani-adeia-pisina", "skalia-me-leuki-membrani", "skalia-apo-akri-se-akri",
                                           "lastixo-gemizei-pisina-mosaiko", "gemisma-pisinas-bez-membrani", "stomio-epistrofis-katharo-nero",
                                           "anoxeidoti-skala-mesa-sto-nero", "leuko-marmaro-gyro-apo-pisina", "xylini-stefani-diafano-nero"])]
    out = """<section class="intro intro-plain"><div class="w intro-in"><div class="intro-t">{crumbs}<p class="eyebrow">Projects</p><h1>Photos of prefab pools we have built</h1>
<p class="lead">Our own photos, of finished jobs and of builds in progress, so you can also see what hides under the water. Tap a photo to open it full size.</p>
<div class="cta"><a class="btn" href="#aftopsia">I want a pool too{arrow}</a><a class="btn btn-ghost" href="https://wa.me/{wa}">{wai}WhatsApp</a></div></div></div></section>""".format(
        crumbs=B.crumbs(p), wa=B.WA, wai=B.WA_ICON, arrow=B.ARROW)
    for i, (h, names) in enumerate(groups):
        out += '<section class="sec%s"><div class="w"><h2>%s</h2>%s</div></section>' % (" sec-stone" if i % 2 else "", h, B.gallery(names, "en"))
    out += B.trust("en") + B.reviews("en")
    return out


PAGES = {"home": HOME}

PAGES["projects"] = dict(
    slug="our-pools", short="Projects", title="Project photos: prefab pools | Pisina Prokat - Spartakos",
    desc="Photos of prefab pools we have built: finished pools, overflow pools, spas, night lighting and every stage of construction, from walls to membrane.",
    h1="Projects", hero="deck-kai-psifida-vradini-ora", body=_projects,
    rel=["infinity", "spa", "raised", "attica"])


def _faq(p, B):
    return """<section class="intro intro-plain"><div class="w intro-in"><div class="intro-t">{crumbs}<p class="eyebrow">FAQ</p><h1>Questions about a prefab pool in Attica</h1>
<p class="lead">The questions we hear most, answered the way we would answer them during a site visit. If yours is missing, send it on WhatsApp.</p></div></div></section>""".format(crumbs=B.crumbs(p))


PAGES["faq"] = dict(
    slug="faq", short="FAQ", title="Prefab pool in Attica: questions and answers | Pisina Prokat",
    desc="Answers about prefab pools in Attica: permits, forest maps, water for filling, build time, electricity, winter, warranty and how the price is worked out.",
    h1="FAQ", hero="gemisma-pisinas-bez-membrani", body=_faq, faq_title="All questions",
    faq=[("What exactly is a prefab pool?", 'A permanent in-ground pool. Its walls are galvanised steel made at the factory, and it is sealed with a PVC membrane. It has nothing to do with inflatable or removable pools. See <a href="/en/prefab-vs-concrete-pool/">the comparison with concrete</a>.'),
         ("Does it need a permit?", 'For a pool with up to 50 m² of water surface, the small-scale works approval is usually enough, filed online by an engineer. See <a href="/en/pool-permit-small-scale-works/">the permit guide</a>.'),
         ("My plot is next to a forest. Is that a problem?", "Often it is possible, but the engineer must first check the forest map and the building rules for the area. In Penteli, Dionysos and Varnavas we ask for this from the start."),
         ("What if we hit rock?", 'We break it with a hydraulic hammer or, if there is a lot of it, raise the pool a little above ground. See the <a href="/en/raised-pool/">raised pool</a>.'),
         ("How many days will the crew be at my house?", 'A few weeks, depending on the ground, size and equipment. See <a href="/en/how-we-work/">how we work</a>.'),
         ("Where does the water come from?", 'From the mains, a borehole or a water truck. See <a href="/en/filling-a-pool-water/">the water guide</a>.'),
         ("Will my electricity bill go up a lot?", 'The pump is the main consumer. A variable-speed pump running slowly most of the time cuts consumption a lot. See <a href="/en/pool-plant-room/">the plant room</a>.'),
         ("How many months can we swim?", 'Without heating, from late May to early October in most of Attica. A heat pump stretches the season noticeably. See <a href="/en/attica-climate-pool-season/">climate and season</a>.'),
         ("Do we empty the pool in winter?", 'No. It stays full, with a cover and a lowered water level. See <a href="/en/pool-maintenance/">maintenance</a>.'),
         ("Can it have curves?", "The walls give straight lines. We build rectangles, L-shapes and pools with recesses for steps or a bench. The membrane is cut to the exact shape."),
         ("How is the price worked out?", 'With a site visit and a written quote showing every job separately. See <a href="/en/prefab-pool-cost-factors/">what drives the cost</a>.'),
         ("Do you take on pools built by someone else?", 'Yes, for renovation with a new membrane, once we have seen its condition. See <a href="/en/pool-renovation-attica/">renovation</a>.')],
    rel=["permit", "budget", "water", "attica"])


def _contact(p, B):
    return """<section class="intro intro-plain"><div class="w intro-in"><div class="intro-t">{crumbs}<p class="eyebrow">Contact</p><h1>Contact and site visits in Attica</h1>
<p class="lead">The quickest way: send two or three photos of the spot on WhatsApp or Viber, along with the area. We usually reply the same day and arrange a site visit within the week.</p>
<div class="cta"><a class="btn" href="tel:{tel}">Call {phone}{arrow}</a><a class="btn btn-ghost" href="https://wa.me/{wa}">{wai}WhatsApp {mobile}</a></div></div></div></section>
<section class="sec"><div class="w contact-g">
 <div class="box"><h2>Details</h2><p><b>Landline:</b> <a href="tel:{tel}">{phone}</a><br><b>Mobile, WhatsApp, Viber:</b> <a href="https://wa.me/{wa}">{mobile}</a><br><b>Email:</b> <a href="mailto:{email}">{email}</a><br><b>Hours:</b> Monday to Saturday, 8:00–20:00</p>
 <p><b>Office:</b> {addr}</p><p>From Kallithea we reach every part of Attica. For Salamina and Aegina we book the site visit around the ferry timetable. We speak Greek and English.</p>
 <ul class="chips"><li>Athens</li><li>Piraeus</li><li>Northern suburbs</li><li>Southern suburbs</li><li>Mesogeia</li><li>Lavreotiki</li><li>Marathon</li><li>Oropos</li><li>West Attica</li><li>Salamina</li><li>Aegina</li></ul></div>
 <div><iframe class="map" title="Map: office in Kallithea" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=SPARTAKOS%20PISINA%20%CE%9E%CE%B5%CE%BD%CE%BF%CF%86%CF%8E%CE%BD%CF%84%CE%BF%CF%82%20112%20%CE%9A%CE%B1%CE%BB%CE%BB%CE%B9%CE%B8%CE%AD%CE%B1&output=embed"></iframe>
 <p class="small"><a href="{maps}" rel="noopener">Open in Google Maps</a></p></div>
</div></section>""".format(crumbs=B.crumbs(p), tel=B.PHONE_TEL, phone=B.PHONE, wa=B.WA, wai=B.WA_ICON, mobile=B.MOBILE, email=B.EMAIL,
                           addr=B.ADDR["en"], maps=B.MAPS, arrow=B.ARROW)


PAGES["contact"] = dict(
    slug="contact", short="Contact", title="Contact & site visit for a pool in Attica | Pisina Prokat",
    desc="Phone, WhatsApp, Viber and email for a prefab pool in Attica. Send photos of your space and book a free site visit with a written quote.",
    h1="Contact", hero="schara-yperxeilisis-leuki-konta", body=_contact)


PAGES["privacy"] = dict(
    slug="privacy", short="Privacy", title="Privacy and use of photos | Pisina Prokat - Spartakos",
    desc="How we use the details you send through the site visit form, and on what terms the photos on this website may be used by others.",
    h1="Privacy", hero="skeletos-anyspomenis-pisinas", no_form=True,
    body="""<section class="intro intro-plain"><div class="w intro-in"><div class="intro-t"><h1>Privacy and photos</h1></div></div></section>
<section class="sec"><div class="w prose">
<h2>Who is responsible</h2><p>The website «Pisina Prokat - Spartakos» belongs to the business Spartakos Pools (Πισίνες Σπάρτακος), Xenofontos 112, 176 74 Kallithea, Greece, email pisina.gr@gmail.com.</p>
<h2>What details we receive</h2><p>Only what you type into the form: name, phone, area, the kind of pool and an optional message. Our technician receives them by email in order to call you. We do not sell them, share them or use them for advertising.</p>
<p>The site has no tracking cookies or advertising tools. Fonts load from Google Fonts and the map from Google Maps, under Google's terms.</p>
<p>To have your details deleted, send an email to pisina.gr@gmail.com.</p>
<h2 id="photos">Photos</h2><p>Project photos belong to Spartakos Pools. You may share them with a link to this page. For any other use, ask for permission through the <a href="/en/contact/">contact page</a>. Photos marked «manufacturer photo» belong to Haogenplast and show its membrane ranges.</p>
</div></section>""")

NOT_FOUND = dict(title="Page not found | Pisina Prokat - Spartakos", desc="The address you opened does not exist. See our prefab pools in Attica or book a free site visit with a written quote.",
                 h1="Page not found", hero="tirkouaz-nero-leuki-membrani",
                 body="""<section class="intro intro-plain"><div class="w intro-in"><div class="intro-t"><h1>Page not found</h1><p class="lead">The address may have changed. Carry on from the {{k:home|home page}}, see the {{k:attica|areas of Attica}} or book a site visit below.</p></div></div></section>""")

from pages_en2 import PAGES as _P2  # noqa: E402
from pages_en3 import PAGES as _P3  # noqa: E402
from pages_en4 import PAGES as _P4  # noqa: E402
PAGES.update(_P2)
PAGES.update(_P3)
PAGES.update(_P4)
