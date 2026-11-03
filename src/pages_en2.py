"""English pages, part 2: Attica. One hub page and ten area pages (local landing pages with areaServed)."""


def R(**kw):
    kw.setdefault("service", True)
    kw.setdefault("parent", "attica")
    kw.setdefault("stype", "Prefab pool construction")
    return kw


PAGES = {}

PAGES["attica"] = dict(
    slug="prefab-pools-attica", short="Attica", kicker="Area by area guide", service=True, stype="Prefab pool construction",
    areas=["Athens", "Piraeus", "Northern suburbs", "Southern suburbs", "Mesogeia", "Lavreotiki", "Marathon", "Oropos", "West Attica", "Salamina", "Aegina"],
    title="Prefab pool in Attica: an area by area guide",
    desc="What changes when building a prefab pool from one part of Attica to another: ground, access, water, wind, forest maps. Free site visit everywhere.",
    h1="Prefab pool in Attica: what changes from one area to the next",
    lead="Attica holds apartment roofs, pine-covered hillsides, plains of vineyards and holiday homes by the sea. A prefab pool suits all of them, but the way we set it up changes.",
    ticks=["Office in Kallithea, crews across the region", "Free site visit, including the Saronic islands", "We know what each municipality asks for on paper"],
    hero="pisina-se-gkazon-me-xylo",
    answer="We build prefab pools all over Attica, from roof terraces in Athens to holiday homes in Saronida. The basics stay the same (steel walls, membrane, small-scale works approval up to 50 m²). What changes is the ground, the access for the digger, the source of the water and the wind.",
    secs=[
        ("The ten areas at a glance", """<ul>
<li>{{k:athens|Athens, Piraeus and the south-central suburbs}}: small yards, light wells, roof terraces. Structural capacity and getting materials in are what count.</li>
<li>{{k:north|Northern suburbs}}: large gardens with tall trees, roots and leaves. Position and filtration are what count.</li>
<li>{{k:penteli|Penteli, Melissia, Vrilissia}}: slopes and rock. Excavation and the forest map are what count.</li>
<li>{{k:south|Glyfada, Voula, Varkiza}}: the sea, salt air, plots close to the foreshore.</li>
<li>{{k:mesogeia|Mesogeia}}: open plots, clay soil, often a borehole.</li>
<li>{{k:lavreotiki|Saronida and Lavreotiki}}: holiday homes, rocky ground, mains water that does not reach everywhere.</li>
<li>{{k:marathon|Rafina and Marathon}}: meltemi wind and evaporation, sandy soil near the coast.</li>
<li>{{k:oropos|Oropos and Kapandriti}}: holiday and family homes, greenery, cold winters.</li>
<li>{{k:west|West Attica}}: large plots, Megara, Nea Peramos, Vilia.</li>
<li>{{k:salamina|Salamina and Aegina}}: materials travel on the ferry, the crew stays on the island.</li>
</ul>"""),
        ("What stays the same everywhere", """<p>In every area the pool is the same construction: galvanised steel walls, a concrete ring at the base, a screeded floor and a Haogenplast PVC membrane welded on site. The paperwork is the same too: for up to 50 m² of water surface the {{k:permit|small-scale works approval}} is usually enough, prepared by an engineer.</p>
<p>So is the way we price: we see the plot first and then give a written quote. Every job is listed separately, so you know what you are paying for.</p>"""),
        ("What changes from place to place", """<p><b>The ground.</b> On the slopes of Hymettus and Penteli we often find rock just below the surface. Mesogeia has more soil and clay, which needs proper drainage. Near the east-coast beaches we meet sand.</p>
<p><b>Access.</b> A big machine drives easily into a plot in Vilia. In a light well in Nea Smyrni only a mini digger fits, or we dig by hand. We see this at the site visit, because it affects time and cost.</p>
<p><b>Water.</b> In the Athens basin most people fill from the mains. In East Attica many plots have a borehole or bring a water truck. More in the guide on {{k:water|water for filling}}.</p>
<p><b>Wind.</b> On the east coast the summer meltemi brings dust and evaporation. There we insist on a cover and a spot sheltered from the north wind.</p>"""),
        ("Paperwork worth checking early", """<p>Attica has a few peculiarities that a good engineer checks before anything starts:</p>
<ul><li><b>Forest map:</b> in areas such as Penteli, Dionysos, Varnavas or parts of Lavreotiki, part of a plot may be classed as forest land.</li>
<li><b>Archaeological zones:</b> in some parts of Attica excavations must be declared to the local Ephorate of Antiquities.</li>
<li><b>Foreshore zone:</b> for plots very close to the sea, the distance from the foreshore line is checked.</li>
<li><b>Unauthorised works:</b> if the property has outstanding issues, the engineer will spot them before the approval.</li></ul>
<p>None of this should put you off. It is a reason to start the paperwork before spring.</p>"""),
        ("When to start so you swim this summer", """<p>If you want a pool for July, the best time for the site visit is winter. That gives the engineer time for the paperwork and lets us schedule the build before the real heat. In spring every crew books up quickly.</p>
{{note|People who call us in June for a pool «from July» usually end up swimming in September. Our happiest clients are the ones who started in January.}}"""),
    ],
    faq=[("Do you come for site visits all over Attica?", "Yes, free of charge, from Megara to Sounion and from Oropos to Varkiza. For Salamina and Aegina we arrange the visit around the ferry."),
         ("Does the price change with the area?", "Distance plays a small part. Ground, access and equipment play a much bigger one. That is why we give no price without a site visit."),
         ("Do you work with an engineer?", "You can bring your own, or we can recommend an engineer who has done the same procedure for other pools of ours.")],
    rel=["athens", "north", "mesogeia", "lavreotiki"])

PAGES["athens"] = R(
    slug="prefab-pool-athens-piraeus", short="Athens & Piraeus", kicker="Athens · Piraeus · south-central suburbs",
    areas=["Athens", "Piraeus", "Kallithea", "Palaio Faliro", "Nea Smyrni", "Alimos", "Moschato", "Agios Dimitrios", "Ilioupoli"],
    title="Prefab pool in Athens, Piraeus and the south-central suburbs",
    desc="Prefab pool in a yard, light well or roof terrace in Athens, Piraeus, Kallithea, Palaio Faliro, Nea Smyrni. Small machines, little spoil, free site visit.",
    h1="Prefab pool in Athens and Piraeus: yards, light wells, roof terraces",
    lead="In the city space is tight and every square metre counts. A small prefab pool goes where a concrete pool would be awkward: a back garden, a light well or a sturdy roof terrace.",
    ticks=["Our office is in Kallithea, right next to you", "Mini digger or hand digging where needed", "Structural check by an engineer before any roof"],
    hero="mikri-pisina-ston-kipo-kataskevi",
    answer="In Athens and Piraeus we mainly build small pools and plunge pools in yards and light wells, plus pools on roof terraces with a structural adequacy certificate. The wall panels pass through a normal front door, so most jobs need no crane or large machine.",
    secs=[
        ("How much space you need", """<p>A small pool for cooling off and relaxing starts at around 3 × 2 metres. To swim a few strokes, allow at least 5 to 6 metres in length. Around the pool you want a path to walk on and a place for the plant room, which can be a small box in a corner.</p>
<p>At the site visit we draw the pool on a plan of your garden, so you can see what is left for a table and loungers. See also the page on a {{k:yard|small courtyard pool}}.</p>"""),
        ("How we work in tight spaces", """<p>The biggest issue in the city is not the pool, it is the way in. Many houses in Kallithea, Nea Smyrni or Agios Dimitrios reach the garden only through a side passage or through the house. The steel walls come in sections two people can lift, so they get through.</p>
<p>For digging we use a mini digger or, if even that does not fit, we dig by hand. Spoil leaves in bags or on a small truck. We schedule noisy work for permitted hours so the neighbours have nothing to complain about.</p>"""),
        ("A pool on an apartment or house roof", """<p>A rooftop pool is a way to get a cool dip with a view in a built-up area. Before anything else, a civil engineer has to check that the slab can take the weight. One cubic metre of water weighs a tonne, so these are serious loads.</p>
<p>In an apartment block you also need the agreement of the co-owners, under the building's rules. More on the {{k:roof|rooftop pool}} page.</p>"""),
        ("Water and power in the city", """<p>In the Athens basin pools are almost always filled from the mains. A small pool needs only a few cubic metres, filled within a day with a hose. For power, a separate line from the house panel for the pump and lights is enough.</p>
<p>Because small pools hold little water, they warm up fast in June and cool down fast in October. A small {{k:equipment|heat pump}} makes a big difference and takes little space.</p>"""),
    ],
    faq=[("Can a pool go in the light well of an apartment block?", "Sometimes, if the light well belongs to your flat or the co-owners agree, and if the building rules allow it. The engineer checks this first."),
         ("Will you make a lot of noise in the neighbourhood?", "Less than a concrete pool: there are no mixer trucks for days and no formwork. The noisy work lasts a few days."),
         ("How soon can you come for a site visit?", "Since we are in Kallithea, usually within the same week for Athens and Piraeus.")],
    gal=["mikri-pisina-ston-kipo-kataskevi", "pisina-me-thea-thalassa-apo-taratsa", "galvanismena-toichomata-pisinas"],
    rel=["yard", "roof", "spa", "south"])

PAGES["north"] = R(
    slug="prefab-pool-northern-suburbs-athens", short="Northern suburbs", kicker="Kifisia · Ekali · Dionysos",
    areas=["Kifisia", "Ekali", "Politeia", "Nea Erythraia", "Dionysos", "Drosia", "Agios Stefanos", "Filothei", "Psychiko", "Marousi"],
    title="Prefab pool in the northern suburbs: Kifisia, Ekali",
    desc="Prefab pool in Kifisia, Ekali, Politeia, Nea Erythraia, Dionysos, Drosia. The right spot among trees, filtration for leaves, free site visit.",
    h1="Prefab pool in the northern suburbs, among pines and gardens",
    lead="Gardens in the northern suburbs are usually large and mature, with tall trees giving shade and coolness. For a pool that means two things: finding the right spot and designing filtration that copes with leaves.",
    ticks=["A spot that gets sun and is not buried in leaves", "Protecting the roots of the trees you keep", "Paperwork with a forest map check where needed"],
    hero="xaplostres-se-deck-pisinas",
    answer="In the northern suburbs a prefab pool can go in without cutting down the big garden trees, if the spot is chosen well. We design with two skimmers or an overflow gutter for leaves, and the engineer checks the forest map and building rules before the approval.",
    secs=[
        ("Where to put the pool in a garden with trees", """<p>The temptation is to put the pool in the shade. In practice, a pool that sees no sun stays cold until July. We look for a spot that gets midday and afternoon sun, away from the big pines, planes and poplars.</p>
<p>Pines have another drawback: they drop needles and resin all year. If there is no other choice, we set the pool with its long side across the wind that brings the leaves, so the wind pushes them towards the skimmers.</p>"""),
        ("Roots, digging and old gardens", """<p>The roots of large trees often spread as wide as their crown. Dig too close and the tree is at risk. At the site visit we mark the trees you want to keep and stay clear of them.</p>
<p>In old gardens we often find old irrigation pipes, disused septic tanks or foundations of old sheds. We know to look for them beforehand, so they do not surprise you halfway through.</p>"""),
        ("Filtration for leafy gardens", """<p>In a garden with trees the filter works hard. We suggest a bigger sand or glass filter than the minimum, two skimmers instead of one and a pre-filter basket that opens easily. A cleaning robot saves a lot of effort. It is all in the {{k:equipment|plant room}} guide.</p>
<p>A cover is even more useful here: it keeps leaves and needles out while you are not swimming and halves cleaning time.</p>"""),
        ("Paperwork: forest map and building rules", """<p>Areas such as Dionysos, Drosia, Ekali and parts of Kifisia have plots next to forest land. The engineer checks the published forest map and the special rules of the area before filing the {{k:permit|small-scale works approval}}. If all is in order, the procedure is the same as anywhere else.</p>
{{note|In the northern suburbs we ask for the topographic survey of the plot from the start. It saves a visit and shows straight away whether there is a forest map issue.}}"""),
    ],
    faq=[("Do I have to cut trees for the pool?", "Usually not. We choose a spot that leaves the trees where they are. If a tree must go, the engineer checks whether a felling permit is needed."),
         ("Does the pool need heating in the northern suburbs?", "The northern areas are a little cooler than the centre, especially Dionysos and Drosia. A heat pump stretches the season noticeably."),
         ("How many skimmers do I need?", "For a garden pool surrounded by trees, we suggest two or an overflow gutter. We will look at it together at the site visit.")],
    gal=["xaplostres-se-deck-pisinas", "skouri-pisina-kipos-me-fota", "xylini-stefani-diafano-nero"],
    rel=["rect", "penteli", "equipment", "kids"])

PAGES["penteli"] = R(
    slug="prefab-pool-penteli-melissia", short="Penteli & Melissia", kicker="Penteli · Melissia · Vrilissia",
    areas=["Penteli", "Melissia", "Vrilissia", "Nea Penteli", "Drafi", "Anthousa", "Rodopoli", "Stamata", "Gerakas"],
    title="Prefab pool in Penteli, Melissia and Vrilissia",
    desc="Prefab pool in Penteli, Melissia, Vrilissia, Drafi, Anthousa, Rodopoli. Solutions for rock and slopes, raised pools, free site visit in Attica.",
    h1="Prefab pool in Penteli and nearby suburbs: rock, slopes and views",
    lead="On the slopes of Penteli the view is the big advantage and the ground the big challenge. We often find rock just under the soil, and many plots slope steeply.",
    ticks=["Digging into rock with a hydraulic hammer, no explosives", "Semi-raised pools where the rock will not budge", "Overflow pools facing the view"],
    hero="pisina-yperxeilisis-skouri",
    answer="In Penteli, Melissia and Rodopoli a prefab pool solves two common problems: rock and slope. If there is a little rock, we break it. If there is a lot, we raise the pool half above ground. On sloping plots an overflow pool faces the view.",
    secs=[
        ("When we hit rock", """<p>At the site visit we look for the signs: rock breaking the surface, retaining walls, how the house itself was dug. If in doubt, we make a trial cut with a small machine. That way you know from the start whether a hammer will be needed and how much.</p>
<p>Rock is broken with a hydraulic hammer on the digger. It is slower and noisier than soil, so we price it separately in the quote. We do not use explosives.</p>"""),
        ("The semi-raised pool", """<p>If the rock is solid from 60 or 80 centimetres down, there is no sense breaking all of it. Steel walls can also stand above ground, clad outside in stone, timber or render. The pool ends up half in, half out, and its edge becomes a bench to sit on.</p>
<p>More on the {{k:raised|raised pool}} page.</p>"""),
        ("Sloping plots with a view", """<p>Many houses in Nea Penteli and Drafi look over the Athens basin or Hymettus. There an overflow pool makes sense: water spills over one side into a gutter and seems to carry on into the horizon. From the garden you see only water and view.</p>
<p>A slope needs a retaining wall on the downhill side. The engineer designs it with us. See the {{k:infinity|overflow pool}} and the {{k:slope|pool on a sloping plot}}.</p>"""),
        ("Forest map and pine forest", """<p>Penteli has many plots bordering pine forest. The engineer checks the forest map from the start. A pool next to pines also needs good filtration and a cover for the needles.</p>
{{note|Many clients in the area ask whether a pool helps in a wildfire. Its water can be used by the fire service if there is access. If that matters to you, we leave a suction connection near the plant room.}}"""),
    ],
    faq=[("How much does rock add to the build time?", "It depends on volume and hardness. It can add a few days. We put it in the quote after the trial cut."),
         ("Can I have an overflow on a small plot?", "Yes, if the overflow side faces the slope or the view. The gutter needs a little room below the edge."),
         ("Is water in Penteli from the mains?", "In most places, yes. If not, we fill with a water truck.")],
    gal=["pisina-yperxeilisis-me-lofous", "anyspomeni-pisina-me-pagko", "kanali-yperxeilisis-apo-lamarina"],
    rel=["raised", "infinity", "slope", "north"])

PAGES["south"] = R(
    slug="prefab-pool-glyfada-voula-varkiza", short="Glyfada, Voula, Varkiza", kicker="Glyfada · Voula · Vouliagmeni · Vari",
    areas=["Glyfada", "Voula", "Vouliagmeni", "Vari", "Varkiza", "Elliniko", "Ano Glyfada", "Lagonisi"],
    title="Prefab pool in Glyfada, Voula, Vouliagmeni, Varkiza",
    desc="Prefab pool in the southern suburbs: Glyfada, Voula, Vouliagmeni, Vari, Varkiza. Fittings for salt air, membrane for strong sun, free site visit.",
    h1="Prefab pool in the southern suburbs, next to the sea",
    lead="In Glyfada, Voula and Varkiza the sea is right there, but a pool of your own is something else: clean water with no wind or waves, quiet, and an evening swim after work.",
    ticks=["Stainless fittings suited to salt air", "UV-protected membrane for coastal sun", "Foreshore distance check"],
    hero="tirkouaz-nero-leuki-membrani",
    answer="In the southern suburbs a prefab pool has to stand up to salt and strong sun. We choose stainless fittings of a suitable grade, a UV-protected Haogenplast membrane and, for plots near the coast, the engineer checks the distance from the foreshore.",
    secs=[
        ("Salt air: what we watch for", """<p>Air near the sea carries salt, which corrodes ordinary steel and aluminium. The pool walls are galvanised and never touch the water, because the membrane sits between. The visible fittings, such as ladders, handrails and lights, we choose in stainless steel suitable for a coastal setting.</p>
<p>The plant room needs ventilation but also protection from sea air. A closed box with louvres or a small room solves it.</p>"""),
        ("Sun and membrane colour", """<p>On the Saronic coast the sun is strong from May to October. A light membrane, white or sand, keeps the water a touch cooler and gives the familiar turquoise. A dark one warms the water faster and gives it depth. All Haogenplast membranes are UV-protected.</p>
<p>See the colours on the {{k:liner|membrane}} page.</p>"""),
        ("Plots near the shore", """<p>If the plot is very close to the sea, the engineer checks the foreshore and beach line. At very short distances there may be restrictions. We check before quoting.</p>
<p>Near the coast the water table is often high. If we hit water while digging, we pump it during the build and lay drainage under the floor, so it does not push on the membrane when the pool is emptied for service.</p>"""),
        ("A pool for a villa or holiday home", """<p>Many houses in Vouliagmeni and Varkiza are let in summer. A pool raises demand, as long as it is easy for the property manager to look after. See the page on {{k:villa|pools for villas and Airbnb}}.</p>
{{note|At houses near the sea, guests step into the pool with sand on their feet. A shower next to the ladder spares the filter a lot of work.}}"""),
    ],
    faq=[("Does salt damage the pool?", "Not the walls, which are galvanised and behind the membrane. The visible fittings we choose in suitable stainless steel."),
         ("Can the pool use sea water?", "We do not recommend it. We prefer mains water and, if you want the feel, a salt chlorinator at very low salinity."),
         ("How far is Varkiza from your office?", "Less than an hour from Kallithea, so you come up often on our schedule.")],
    gal=["tirkouaz-nero-leuki-membrani", "anoxeidoti-skala-mesa-sto-nero", "leuko-marmaro-gyro-apo-pisina"],
    rel=["villa", "liner", "lavreotiki", "athens"])

PAGES["mesogeia"] = R(
    slug="prefab-pool-mesogeia", short="Mesogeia", kicker="Pallini · Paiania · Spata · Koropi · Markopoulo",
    areas=["Pallini", "Gerakas", "Paiania", "Glyka Nera", "Spata", "Artemida", "Koropi", "Markopoulo", "Kantza", "Pikermi"],
    title="Prefab pool in Mesogeia: Pallini, Spata, Koropi",
    desc="Prefab pool in Mesogeia: Pallini, Gerakas, Paiania, Glyka Nera, Spata, Koropi, Markopoulo. Clay soils, boreholes, open plots, free site visit.",
    h1="Prefab pool in Mesogeia: big plots, clay and boreholes",
    lead="In Mesogeia many families left the city for a house with a garden. Plots are more open, access is easy and a pool comes almost naturally as the next step.",
    ticks=["Drainage for clay soils", "Filling from a borehole with a water check", "Family pools with a shallow end for children"],
    hero="pisina-se-gkazon-me-xylo",
    answer="In Mesogeia a prefab pool goes in easily, because plots are open and machines can get in. We take care with clay soil, which swells with rain, by draining properly round the pool. If the plot has a borehole, we test the water before filling.",
    secs=[
        ("Clay and drainage", """<p>In quite a few parts of Mesogeia the soil contains clay. Clay swells when wet and shrinks when dry. Around a pool that means pressure on the walls and on the surrounding paving.</p>
<p>The fix is simple but must be done right: backfill behind the walls with gravel instead of the same soil, a drainage pipe at the base and falls in the paving round the pool, so rainwater runs away from it.</p>"""),
        ("Water from a borehole", """<p>Many plots in Spata, Koropi and Markopoulo have a borehole for irrigation. It can fill the pool too, provided we know what kind of water it is. Water with a lot of iron can stain the membrane, and very hard water leaves scale.</p>
<p>Before filling we run a simple test. If needed, we add an iron filter on the line or fill with a water truck. More in the guide on {{k:water|water for filling}}.</p>"""),
        ("Family pool with a shallow end", """<p>Mesogeia is full of families with young children. The pool they ask for most is rectangular, with full-width steps and a shallow section sloping gently to the deep end. The children play in the shallows while the adults swim.</p>
<p>See the {{k:kids|family pool with a shallow end}} and the {{k:rect|rectangular garden pool}}.</p>"""),
        ("Open plots and wind", """<p>The open plots of Mesogeia have one drawback: wind. In winter it brings dust and leaves, in summer it raises evaporation. A planted fence on the north side of the pool and a cover for the night make a big difference.</p>
{{note|In Mesogeia we always ask to see where the house casts its shadow in the afternoon. Often a pool two metres to the side gets two more hours of sun.}}"""),
    ],
    faq=[("Can I fill the pool from the borehole?", "Yes, after testing the water. If it has a lot of iron or manganese, we fit a filter or suggest a water truck for the first fill."),
         ("Is a retaining wall needed in Mesogeia?", "On level plots rarely. It is needed when there is a slope or the pool sits very close to a boundary."),
         ("Do you do the surround as well?", "Yes: paving, decking or marble around the pool, with proper falls for rainwater.")],
    gal=["pisina-se-gkazon-me-xylo", "skalia-apo-akri-se-akri", "lakkos-pisinas-me-solines"],
    rel=["kids", "rect", "water", "marathon"])

PAGES["lavreotiki"] = R(
    slug="prefab-pool-saronida-lavreotiki", short="Saronida & Lavreotiki", kicker="Saronida · Anavyssos · Lagonisi · Sounion",
    areas=["Saronida", "Anavyssos", "Palaia Fokaia", "Lagonisi", "Kalyvia", "Keratea", "Lavrio", "Sounion", "Thymari"],
    title="Prefab pool in Saronida, Anavyssos, Lagonisi, Sounion",
    desc="Prefab pool for holiday homes in Saronida, Anavyssos, Palaia Fokaia, Lagonisi, Keratea, Sounion. Rocky ground, water supply, wind, free site visit.",
    h1="Prefab pool in Saronida and Lavreotiki, for holiday homes on the Saronic Gulf",
    lead="From Lagonisi to Sounion most houses are holiday homes that come alive from May to September. A pool here has to go in quickly, be easy to look after and cope with months without its owner.",
    ticks=["Automation for homes that stay closed", "Solutions for rocky ground and slopes", "Filling from the mains or a water truck"],
    hero="pisina-me-thea-thalassa-apo-taratsa",
    answer="In Saronida, Anavyssos and around Sounion we build prefab pools mainly for holiday homes. We often meet rocky ground and slopes down to the sea. We design the pool to stay clean with automation while the house is empty.",
    secs=[
        ("A pool for a house that is not lived in all year", """<p>If you come only at weekends or in the summer months, the pool has to look after itself. A timer for the pump, chlorine dosing or salt electrolysis, a cleaning robot and control from your phone. Then, when you arrive on Friday, the water is ready.</p>
<p>More on the {{k:equipment|plant room}} and {{k:care|maintenance}} pages.</p>"""),
        ("Rock and schist", """<p>Much of Lavreotiki has rocky ground, often schist that splits into layers. Digging is slower than in soil, but rock makes a very stable base. On plots with a lot of rock we suggest a shallower depth or a {{k:raised|raised pool}}.</p>"""),
        ("Water: mains, borehole or truck", """<p>In some parts of Lavreotiki the mains supply arrives at low pressure or with summer restrictions. Many owners fill the pool by water truck, which takes a few hours. If there is a borehole near the sea, its water may be brackish and we do not recommend it for the pool.</p>
<p>A cover is close to essential here: it cuts evaporation a lot, and with it the top-ups through the summer.</p>"""),
        ("Sea views", """<p>Many plots in Saronida and Thymari run down towards the Saronic Gulf. An {{k:infinity|overflow pool}} facing the sea gives the picture most people dream of. It needs a retaining wall on the lower side and a gutter for the spilling water.</p>
{{note|For holiday homes in the area we suggest building between autumn and spring. In summer the neighbours are out on their terraces and noise bothers them more.}}"""),
    ],
    faq=[("Can I monitor the pool from Athens?", "Yes, with Wi-Fi automation you see temperature and running hours and, with the right sensors, pH and chlorine on your phone."),
         ("How many water trucks does a pool take?", "It depends on the pool volume and the size of the tanker. We work out the cubic metres in the quote."),
         ("Does the pool survive winter with nobody there?", "Yes, with a winter cover, a lowered water level and protected pipework.")],
    gal=["pisina-me-thea-thalassa-apo-taratsa", "pisina-yperxeilisis-skouri", "anyspomeni-pisina-xylo-vrady"],
    rel=["infinity", "raised", "south", "climate"])

PAGES["marathon"] = R(
    slug="prefab-pool-rafina-marathon", short="Rafina & Marathon", kicker="Rafina · Artemida · Nea Makri · Marathon",
    areas=["Rafina", "Artemida", "Pikermi", "Drafi", "Nea Makri", "Marathon", "Schinias", "Agios Andreas", "Zouberi", "Kalentzi"],
    title="Prefab pool in Rafina, Artemida, Nea Makri, Marathon",
    desc="Prefab pool on the east coast of Attica: Rafina, Artemida, Pikermi, Nea Makri, Marathon, Schinias. Shelter from the meltemi, sandy soils, free site visit.",
    h1="Prefab pool in Rafina and Marathon, where the meltemi blows",
    lead="The east coast of Attica has clean seas and cool evenings, but also one steady summer companion: the north wind. A pool here is designed with the wind in mind.",
    ticks=["A spot sheltered from the north wind", "A cover that cuts evaporation and dust", "Foundations adapted to sandy coastal soil"],
    hero="skouro-nero-dipla-sto-deck",
    answer="In Rafina, Artemida, Nea Makri and Marathon prefab pools have to cope with the meltemi: they sit in a sheltered spot, have a cover against evaporation and proper filtration for dust. Near the coast the foundations are adapted to sandy ground.",
    secs=[
        ("Meltemi: evaporation, dust, chill", """<p>When a strong north wind blows for days, the water level drops faster, the water cools and dust from the fields ends up on the floor. None of this is a problem if it is designed for.</p>
<ul><li>We place the pool on the south side of the house or behind a wall or hedge.</li>
<li>Skimmers go on the side the wind pushes the surface towards.</li>
<li>A cover for the hours you are not swimming cuts evaporation sharply.</li></ul>"""),
        ("Sandy soil near the coast", """<p>In places such as Schinias and parts of Nea Makri the ground is sandy and the water table high. Sand does not hold the sides of a dig, so we work with gentler slopes and backfill behind the walls quickly.</p>
<p>The concrete ring under the walls is made a little wider here, and the floor gets drainage with a sump, so we can control groundwater.</p>"""),
        ("Holiday home or family home", """<p>The area has both: holiday homes that open in summer and family homes of people who moved out from Athens. For holiday homes we suggest automation. For families, a pool with a shallow end and a heat pump, so the season starts in May rather than July.</p>
<p>See the {{k:kids|family pool}} and the guide on {{k:climate|climate and season}}.</p>"""),
        ("Access and paperwork", """<p>Many plots in Kalentzi, Zouberi and Marathon are in rural areas, outside the town plan. There the engineer checks the rules for out-of-plan properties before the {{k:permit|small-scale works approval}}. Access for machines is usually easy.</p>
{{note|In Rafina and Artemida we suggest a cover that locks down. In strong wind a light, loose cover can lift.}}"""),
    ],
    faq=[("Will the meltemi make the pool cold?", "A little, because wind raises evaporation. With a night cover and a good position the difference shrinks a lot."),
         ("What if we hit water while digging?", "We pump it during the build and lay permanent drainage under the floor."),
         ("Do you build on out-of-plan plots?", "Yes, provided the engineer confirms the area's rules allow it.")],
    gal=["skouro-nero-dipla-sto-deck", "anthraki-pisina-skalia-deck", "pato-pisinas-prin-ti-membrani"],
    rel=["climate", "kids", "mesogeia", "oropos"])

PAGES["oropos"] = R(
    slug="prefab-pool-oropos-kapandriti", short="Oropos & Kapandriti", kicker="Oropos · Kapandriti · Varnavas · Kalamos",
    areas=["Oropos", "Skala Oropou", "Markopoulo Oropou", "Kapandriti", "Polydendri", "Varnavas", "Kalamos", "Avlonas", "Malakasa", "Afidnes"],
    title="Prefab pool in Oropos, Kapandriti, Varnavas, Kalamos",
    desc="Prefab pool in north-east Attica: Oropos, Kapandriti, Polydendri, Varnavas, Kalamos, Avlonas. Winter protection, heating, free site visit.",
    h1="Prefab pool in Oropos and north-east Attica",
    lead="North-east Attica is the greenest corner of the region: pine-covered hills, views over the South Euboean Gulf and winters colder than Athens. We have already worked in Oropos and know what a pool needs here.",
    ticks=["Winter protection for cold nights", "A heat pump to start the season earlier", "Forest map check in Varnavas and Kalamos"],
    hero="skouri-pisina-kipos-me-fota",
    answer="In Oropos, Kapandriti, Varnavas and Kalamos winters are colder than in the Athens basin, so a prefab pool needs proper winter protection and, often, a heat pump. On plots near pine forest the engineer checks the forest map first.",
    secs=[
        ("Cold winters: how we protect the pool", """<p>In the higher spots, such as Varnavas and Polydendri, it is not unusual for temperatures to drop below zero in winter. The pool is not emptied, because the water supports the membrane and walls. We lower the level below the inlets, drain exposed pipes and fit a winter cover.</p>
<p>The steps are on the {{k:care|maintenance}} page.</p>"""),
        ("Heating for a longer season", """<p>Because spring comes a little later here, an unheated pool turns pleasant later than in Athens. A correctly sized heat pump, together with a cover, brings the start of the season forward by several weeks.</p>
<p>For holiday homes opened only in summer, heating can wait. For family homes it is almost always worth it. See the guide on {{k:climate|climate and season}}.</p>"""),
        ("Pines, hills and the forest map", """<p>Varnavas, Kalamos and Kapandriti have many plots on pine-covered hillsides. The forest map is checked from the start. On sloping plots the pool goes on a level terrace or as a {{k:slope|pool on a sloping plot}}, with a retaining wall on the downhill side.</p>"""),
        ("Oropos and the Euboean coast", """<p>In Skala Oropou and along the Euboean coast plots are flatter, the ground usually soil and access easy. Here people often ask for larger family pools and spas with hydromassage for the cool evenings.</p>
{{note|Distances in the area are long. We group site visits on the same day, so if you write to us in advance we tell you when we will be passing near you.}}"""),
    ],
    faq=[("Have you built a pool in Oropos?", "Yes, Oropos is one of the areas of Attica where we have already built."),
         ("Does the pool water freeze in winter?", "A thin crust can form on the surface on very cold nights. With proper winter protection the construction comes to no harm."),
         ("Is a spa worth it in the area?", "For the cool evenings, very much. A spa heats quickly and gets used almost all year.")],
    gal=["pisina-limnos-fotismeni-to-vrady", "led-provoleis-pisinas-nychta", "ydromasaz-kato-apo-kalamia-limnos"],
    rel=["spa", "slope", "north", "care"])

PAGES["west"] = R(
    slug="prefab-pool-west-attica", short="West Attica", kicker="Megara · Nea Peramos · Mandra · Vilia",
    areas=["Megara", "Nea Peramos", "Kineta", "Elefsina", "Magoula", "Mandra", "Aspropyrgos", "Vilia", "Erythres", "Porto Germeno"],
    title="Prefab pool in West Attica: Megara, Vilia, Kineta",
    desc="Prefab pool in West Attica: Megara, Nea Peramos, Kineta, Mandra, Vilia, Erythres, Porto Germeno. Large plots, holiday homes, free site visit.",
    h1="Prefab pool in West Attica, from Megara to Porto Germeno",
    lead="West Attica has large plots within reasonable reach of Athens, holiday homes in Kineta and Nea Peramos, and mountain villages such as Vilia. Everywhere there is room for a pool, often a big one.",
    ticks=["Larger pools for larger plots", "Coastal holiday homes with automation", "Winter protection in the mountain villages"],
    hero="skalia-apo-akri-se-akri",
    answer="In West Attica we build prefab pools on large plots, at holiday homes in Kineta and Nea Peramos and in mountain villages such as Vilia and Erythres. Access is usually easy. For pools over 50 m² the engineer follows a different permit procedure.",
    secs=[
        ("Large plots, larger pools", """<p>A plot in Mandra or Megara often has room for a pool with more than 50 m² of water surface. That is possible, but the procedure changes: above that limit the {{k:permit|small-scale works approval}} is not enough and the engineer will explain what is needed.</p>
<p>Most of our clients stay under 50 m². A 10 × 4.5 metre pool, for example, fits comfortably within the limit and is plenty for swimming.</p>"""),
        ("Coastal holiday homes", """<p>Kineta, Nea Peramos and Porto Germeno have many holiday homes. The same applies here as on any coast: stainless fittings for salt air, a cover for the wind, automation for the weeks you are away. See the page on {{k:villa|villas and rentals}}.</p>"""),
        ("Mountain villages: Vilia and Erythres", """<p>Vilia and Erythres sit on the slopes of Kithaironas, with cold winters and cool summers. The pool needs winter protection and, if you want it warm from June, heating. The ground is often stony.</p>"""),
        ("Access and scheduling", """<p>The Attiki Odos and Olympia Odos motorways bring Megara closer than it looks. Machines and materials arrive easily, and on large plots we work with a full-size digger, which speeds up excavation.</p>
{{note|For large pools we suggest two floor suction points and more return inlets. The water circulates evenly and there are no «dead» corners.}}"""),
    ],
    faq=[("Can I build a pool larger than 50 m²?", "Yes, but it needs a different permit from the small-scale works approval. The engineer will explain the procedure."),
         ("Do you come for site visits in Vilia?", "Yes, as everywhere in Attica, free of charge."),
         ("How much water does a 10 × 4.5 m pool need?", "With an average depth of 1.40 m, about 63 cubic metres.")],
    gal=["skalia-apo-akri-se-akri", "gkri-membrani-adeia-pisina", "xaplostres-se-deck-pisinas"],
    rel=["rect", "villa", "permit", "salamina"])

PAGES["salamina"] = R(
    slug="prefab-pool-salamina-aegina", short="Salamina & Aegina", kicker="Salamina · Aegina · Agistri",
    areas=["Salamina", "Aianteio", "Selinia", "Kaki Vigla", "Peristeria", "Aegina", "Agia Marina (Aegina)", "Perdika", "Agistri"],
    title="Prefab pool on Salamina, Aegina and Agistri",
    desc="Prefab pool on Salamina, Aegina and Agistri. Materials that travel easily on the ferry, a crew that stays on the island, free site visit.",
    h1="Prefab pool on Salamina and Aegina: the materials travel by ferry",
    lead="The Saronic islands are the closest escape from Athens, and many houses there are holiday homes. A prefab pool is ideal for an island, because all the materials fit on one truck that boards the ferry.",
    ticks=["We have already built on Salamina", "One truck of materials, not dozens of mixer trucks", "A crew that stays on the island until the end"],
    hero="pisina-dipla-se-petra-limnos",
    answer="On Salamina, Aegina and Agistri a prefab pool solves the islands' biggest problem: transport. Walls, membrane and equipment go on one truck on the ferry, the crew stays on the island and finishes without back-and-forth trips.",
    secs=[
        ("Why prefab suits the islands", """<p>A concrete pool on an island means many trips with mixer trucks, rebar and formwork, or relying on whatever materials are available locally. A prefab pool arrives almost whole in one trip: walls, braces, pipes, membrane, filter, pump. The concrete needed for the base ring is small.</p>
<p>We have already worked on Salamina and, beyond Attica, on islands such as Limnos. We know how to organise the job so nothing is left half done.</p>"""),
        ("Salamina: next to Piraeus", """<p>Salamina is a few minutes by ferry from Perama, so for us it is almost like working in Athens. Plots in Selinia, Kaki Vigla and Aianteio are usually holiday homes with gardens, often with small pines and a sea view.</p>"""),
        ("Aegina and Agistri", """<p>For Aegina and Agistri the boat leaves from Piraeus. We organise the job so the crew stays on the island for as many days as needed. On Aegina many plots have pistachio trees and stony ground, so the site visit matters for knowing what we will find.</p>"""),
        ("Water on the islands", """<p>Aegina and Salamina now get water from Attica through undersea pipelines, but in some spots pressure is low or there are summer restrictions. For the first fill we often suggest a water truck. More in the {{k:water|water}} guide.</p>
{{note|On an island it pays to keep a small set of spares in the plant room: a pre-filter basket, O-rings and a pressure gauge. It saves a trip for something that costs very little.}}"""),
    ],
    faq=[("Do you charge extra for the island?", "The cost of the ferry and the crew's stay is shown separately in the quote. The site visit remains free."),
         ("Have you built a pool on Salamina?", "Yes, Salamina is one of the areas where we have already built."),
         ("Who does the servicing afterwards?", "We train you in basic upkeep and come for servicing at the opening and closing of the season, if you want.")],
    gal=["pisina-dipla-se-petra-limnos", "galvanismena-toichomata-pisinas", "skeletos-anyspomenis-pisinas"],
    rel=["villa", "water", "athens", "renovation"])
