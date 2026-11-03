"""English pages, part 3: pool types (service landing pages: trust bar, reviews, Service schema)."""


def S(**kw):
    kw.setdefault("service", True)
    kw.setdefault("article", True)
    return kw


PAGES = {}

PAGES["rect"] = S(
    slug="rectangular-garden-pool", short="Rectangular pool", kicker="The classic garden pool", stype="Rectangular prefab pool",
    title="Rectangular prefab pool for a garden in Attica",
    desc="Rectangular prefab garden pool: sizes that work, steps, depth, coping and surround. Built all over Attica, with a free site visit and written quote.",
    h1="Rectangular prefab pool: the shape that suits most gardens",
    lead="A simple rectangle makes the best use of space, takes a cover easily and lets you swim in a straight line. It is no accident that half the pools we build are rectangular.",
    ticks=["From small city pools to pools for swimming", "Full-width, corner or recessed steps", "Easy automatic cover"],
    hero="pisina-se-gkazon-me-xylo",
    answer="A rectangle is the most natural shape for steel walls: every section is straight, the corners are exact and the membrane lies without wrinkles. For a family, a length of 7 to 8 metres and a width of 3.5 to 4 metres covers most needs.",
    secs=[
        ("How we choose the size", """<p>We start from what you will do in the pool. For cooling off and playing, width matters more. For swimming, length. An 8 × 4 metre pool gives room for strokes and for children in the shallows. A 6 × 3 metre pool fits an average suburban garden and is enough for a couple.</p>
<p>The limit that matters on paper is 50 m² of water surface. Up to that, the {{k:permit|small-scale works approval}} is enough.</p>"""),
        ("Steps: full width, corner or recess", """<p>Full-width steps are the most comfortable: you sit, you ease in, children play on them. They do take up some of the length. Corner steps leave more water free. A recess, where the steps sit outside the rectangle, keeps the whole pool for swimming.</p>
{{ph:skalia-apo-akri-se-akri}}"""),
        ("Depth", """<p>For most families we suggest a depth of 1.10 to 1.50 metres, with a gentle slope. Deeper is unnecessary unless you plan to dive from height, and every extra centimetre means more digging and more water.</p>"""),
        ("Coping and surround", """<p>The coping is the edge you step on when getting out. It can be marble, cast stone or timber. The surround needs a non-slip surface and a fall away from the pool, so rainwater does not run in.</p>
<p>In Attica gardens that bake in the July sun, choose light-coloured materials. Dark tiles get so hot you cannot walk on them barefoot.</p>"""),
    ],
    faq=[("What is the most common size?", "Between 7 × 3.5 and 8 × 4 metres, for family gardens in the suburbs."),
         ("Can I have an L-shape?", "Yes, with two rectangles joined. An L is useful for separating shallow and deep."),
         ("Does it take an automatic cover?", "Yes, a rectangle is the ideal shape for a roller cover.")],
    rel=["kids", "yard", "liner", "budget"])

PAGES["yard"] = S(
    slug="small-courtyard-pool", short="Small courtyard", kicker="Plunge pool · mini pool", stype="Small prefab pool",
    title="Pool for a small yard: mini prefab pool in the city",
    desc="Mini pool or plunge pool for a small yard, light well or back garden in Attica. Materials that pass through the door, mini digger, free site visit.",
    h1="Pool for a small yard: city cool from a few square metres",
    lead="You do not need a big plot to have a pool. A small pool, deep enough to dip in, fits many house yards in Athens and the older suburbs.",
    ticks=["From around 3 × 2 metres", "Wall panels that fit through a front door", "Small plant room in a corner or under a bench"],
    hero="mikri-pisina-ston-kipo-kataskevi",
    answer="A mini prefab pool or plunge pool fits a yard of just a few square metres. The walls come in sections that pass through the door, digging is done with a mini digger or by hand, and the plant room goes into a small box.",
    secs=[
        ("What we mean by a small pool", """<p>We call a pool small when it is 3 to 5 metres long. It is not for swimming lengths, but for cooling off, relaxing and play. A plunge pool is a variant: small surface and a depth of 1.30 to 1.50 metres, so you are in up to your shoulders.</p>
<p>The good thing about small pools is that they warm up fast and need little water, few chemicals and little power.</p>"""),
        ("How it fits a tight space", """<p>Steel walls are light and can be lifted by two people. No crane or truck at the door is needed. For digging, a mini digger just under a metre wide gets through most garden gates. Where it does not, we dig by hand.</p>
{{ph:galvanismena-toichomata-pisinas}}"""),
        ("Where the plant room goes", """<p>For a large pool the plant room is a small room. For a mini pool a watertight box in a corner of the yard or under a timber bench is enough. The pump it needs is small and quiet. More in the {{k:equipment|plant room}} guide.</p>"""),
        ("Ideas for small yards", """<ul><li>A pool right against a wall, with the wall clad in stone or plants.</li>
<li>Timber decking round the pool at the same level, so the yard reads as one space.</li>
<li>A bench inside the water, to sit waist-deep.</li>
<li>A few LED lights, because in a small yard the pool becomes the centrepiece at night.</li></ul>
{{note|For small Athens yards we almost always suggest a light membrane. The water looks lighter and the yard bigger.}}"""),
    ],
    faq=[("Does a mini pool need a permit?", "Yes, the same small-scale works approval applies to every permanent pool up to 50 m²."),
         ("Can it be heated?", "Yes, and it needs only a small heat pump, because the volume is small."),
         ("How much water does it take?", "A 4 × 2.5 m pool with a depth of 1.30 m takes about 13 cubic metres.")],
    rel=["athens", "roof", "spa", "rect"])

PAGES["roof"] = S(
    slug="rooftop-pool", short="Rooftop pool", kicker="Roof terrace · penthouse · house", stype="Prefab rooftop pool",
    title="Rooftop pool in Athens: structure and construction",
    desc="Prefab pool on the roof of a house or apartment block: structural check, weight, waterproofing, co-owner consent. Built across Attica.",
    h1="Rooftop pool: views, cool water and the right calculations",
    lead="In a densely built city like Athens, the roof is often the only open space a home has, and often the loveliest. A pool up there is feasible, as long as things are done in the right order.",
    ticks=["Structural check by an engineer first", "Light construction, no tonnes of concrete", "Double waterproofing: slab and membrane"],
    hero="pisina-me-thea-thalassa-apo-taratsa",
    answer="A rooftop pool is built only after a civil engineer confirms the slab can carry the weight of the water. A prefab pool has the edge here, because its walls are light and need no tonnes of concrete. In an apartment block the co-owners must also agree.",
    secs=[
        ("Weight is the first question", """<p>One cubic metre of water weighs one tonne. A small pool one metre deep loads the slab with a tonne per square metre, far more than an ordinary roof was designed for. So the engineer first checks the building drawings and, if needed, suggests strengthening or a shallower depth.</p>
<p>Often the answer is to sit the pool over beams or columns, where the slab is strongest.</p>"""),
        ("Why prefab is lighter", """<p>A concrete pool adds the weight of its walls and floor to the weight of the water. Steel walls weigh very little, the membrane even less. The pool is supported from outside with braces and cladding, without heavy walls.</p>"""),
        ("Waterproofing and drainage", """<p>The PVC membrane keeps the water inside the pool. Under it, the roof must have its own waterproofing in good condition. We also plan a drain point for when the pool must be emptied for service, and an overflow for rain.</p>"""),
        ("Apartment blocks: what is needed", """<p>In an apartment block the roof is usually common property. If it is not yours for exclusive use, you need the co-owners' agreement under the building's rules. Even on a penthouse with its own roof, inform the building manager.</p>
{{note|On roofs in central Athens wind and sun are stronger than in a garden. A shade sail or pergola makes the pool far more pleasant at midday.}}"""),
    ],
    faq=[("Will it leak into the flat below?", "The membrane is welded and tested before filling. On top of that, the roof keeps its own waterproofing."),
         ("How deep can it be?", "As deep as the structural check allows. Usually 0.80 to 1.20 metres."),
         ("Do the materials go up the stairs?", "Yes, the walls come in sections that fit an apartment stairwell.")],
    rel=["athens", "yard", "spa", "permit"])

PAGES["infinity"] = S(
    slug="infinity-overflow-pool", short="Infinity pool", kicker="Infinity · overflow", stype="Prefab overflow pool",
    title="Infinity (overflow) prefab pool in Attica",
    desc="Prefab overflow pool with gutter and balance tank. For plots with a view in Penteli, Saronida, Varkiza. Free site visit anywhere in Attica.",
    h1="Overflow pool: water level with the floor, the view carrying on from the water",
    lead="In an overflow pool the water spills over the edge into a gutter and returns to the filter. From inside and from the terrace you see a single sheet of water that meets the horizon.",
    ticks=["Sheet-steel overflow gutter with grating", "Balance tank for the water level", "Ideal for plots with a view"],
    hero="pisina-yperxeilisis-skouri",
    answer="A prefab overflow pool has its water level at the edge. Water falls into a gutter with a grating, collects in a balance tank and returns filtered. It suits plots with a view, such as in Penteli, Saronida or Varkiza.",
    secs=[
        ("How it works", """<p>Instead of skimmers, an overflow pool has a gutter on one or more sides. The pump keeps pushing water into the pool, the level rises to the edge and the excess falls into the gutter. From there it goes to a balance tank, where the pump draws it again.</p>
<p>The advantage, beyond the look, is that the surface is constantly skimmed: leaves and dust fall into the gutter before they can sink.</p>
{{ph:schara-yperxeilisis-leuki-konta}}"""),
        ("The balance tank", """<p>When people get into the pool, they displace water, which falls into the gutter. When they get out, the level has to refill. The balance tank holds that water. We bury it next to the plant room, with an automatic float for topping up.</p>"""),
        ("Where it makes sense", """<p>Overflow on one side, facing the sea or the city, gives the «infinity» effect. Overflow on all sides makes the pool look like a mirror set in the floor, and suits modern houses even without a view.</p>
<p>On sloping plots the overflow goes on the lower side, where there is already a retaining wall. See also the {{k:slope|pool on a sloping plot}}.</p>"""),
        ("What to know before deciding", """<ul><li>It needs a slightly larger plant room and a tank.</li>
<li>The pump runs longer. A variable-speed pump keeps consumption low.</li>
<li>A dark membrane strengthens the mirror effect.</li></ul>
{{note|In Attica the meltemi can push water into the gutter faster than the pump replaces it. We allow for this in the size of the tank.}}"""),
    ],
    faq=[("Does it lose more water?", "A little more to evaporation, because the water moves. A cover when it is not in use helps."),
         ("Can a level plot have an overflow?", "Yes, with a gutter flush with the paving. The effect is a mirror rather than a horizon."),
         ("Is the water noisy?", "A soft trickle, which most people find pleasant.")],
    gal=["pisina-yperxeilisis-skouri", "pisina-yperxeilisis-me-lofous", "kanali-yperxeilisis-apo-lamarina"],
    rel=["penteli", "slope", "lavreotiki", "equipment"])

PAGES["slope"] = S(
    slug="pool-on-sloping-plot", short="Sloping plot", kicker="Hillsides · terraces", stype="Prefab pool on a sloping plot",
    title="Pool on a sloping plot: solutions with a prefab pool",
    desc="Prefab pool on a sloping plot: terrace excavation, retaining wall, semi-raised pool, overflow facing the view. Built across the hillsides of Attica.",
    h1="Pool on a sloping plot: when we have to make the level ground",
    lead="Much of Attica is hillside: Hymettus, Penteli, Parnitha, the hills of Lavreotiki. A slope does not rule out a pool. It just decides how we set it up.",
    ticks=["Half in the ground, half out", "Retaining wall where needed", "A chance for an overflow with a view"],
    hero="anyspomeni-pisina-me-pagko",
    answer="On a sloping plot a prefab pool usually sits half in the ground on the uphill side and half out on the downhill side, with a retaining wall where needed. The lower side is the ideal place for an overflow gutter.",
    secs=[
        ("Three ways to fit the pool", """<ol><li><b>Cut into the slope:</b> we dig on the upper side and fill on the lower, making a level terrace. A retaining wall is needed.</li>
<li><b>Semi-raised:</b> the pool rises out of the ground on the lower side and is clad in stone or timber. Less digging, less wall.</li>
<li><b>On an existing terrace:</b> if the garden already has terraces, we find the widest one.</li></ol>"""),
        ("The retaining wall", """<p>When the pool is very close to a drop, the soil wants to move down. A reinforced concrete wall on the lower side holds it. The engineer designs it, because it depends on height and ground. The steel walls of the pool do not replace the retaining wall.</p>"""),
        ("The raised side: bench and cladding", """<p>The side that rises above ground can become the best part of the pool. With a built bench and cushions, with timber cladding or with local stone. See the {{k:raised|raised pool}}.</p>
{{ph:anyspomeni-pisina-xylo-vrady}}"""),
        ("Access and machines", """<p>Sloping plots often have difficult access. We check whether a machine can get down or whether we need a smaller one. Steel walls are easy to carry by hand, however steep the slope.</p>
{{note|On a slope, rainwater runs towards the pool. We put a drainage channel on the upper side so mud does not end up in the water.}}"""),
    ],
    faq=[("Is a pool on a slope more expensive?", "Usually yes, because of the retaining wall and earthworks. The semi-raised option reduces that cost."),
         ("How much slope is «too much»?", "There is no general limit. The question is whether there is room for a level terrace. We see it at the site visit."),
         ("Can it have an overflow?", "Yes, the lower side is the ideal place for the gutter.")],
    rel=["penteli", "infinity", "raised", "oropos"])

PAGES["raised"] = S(
    slug="raised-pool", short="Raised pool", kicker="Above ground", stype="Raised prefab pool",
    title="Raised prefab pool: the answer to rock and stony ground",
    desc="Raised or semi-raised prefab pool for rocky ground in Attica: a bench round the water, stone or timber cladding, less excavation and less spoil.",
    h1="Raised pool: when the rock refuses to move",
    lead="Dig in Penteli, on Hymettus or in Lavreotiki and you will often hit rock just below the soil. Rather than fighting it for days, we lift the pool above ground.",
    ticks=["Less digging, less spoil", "The edge becomes a bench to sit on", "Harder for a child to fall in by accident"],
    hero="anyspomeni-pisina-me-pagko",
    answer="A raised prefab pool stands fully or partly above ground, with the steel walls held by braces and clad outside in stone, timber or render. It is the most sensible answer when the ground is rocky.",
    secs=[
        ("How it stands", """<p>The walls sit on a concrete ring and are supported from outside by triangular braces. When the pool is in-ground, the surrounding soil adds support. When it is raised, an external structure takes over the support and also becomes the cladding.</p>
{{ph:skeletos-anyspomenis-pisinas}}"""),
        ("Fully or half above ground", """<p>The most common choice is semi-raised: we dig as far as is easy, 50 to 70 centimetres, and the rest stands above ground. An edge at 50 centimetres is the perfect height to sit on. A fully raised pool needs steps or a deck to get in.</p>"""),
        ("Cladding: stone, timber, render", """<p>Stone goes well with Attica houses and the dry-stone walls of their gardens. Timber gives a warm look and matches decking. Render in a soft colour is the plainest option. A marble or timber coping goes on top of the cladding.</p>"""),
        ("Advantages you do not notice at first", """<ul><li>Fewer leaves and less dust get in, because the edge is high.</li>
<li>Small children do not fall in by accident while running.</li>
<li>The plant room can go under the deck next to the pool.</li></ul>
{{note|With raised pools, clients tell us the bench round the water is where everyone gathers in the evening, even those who do not swim.}}"""),
    ],
    faq=[("Is a raised pool permanent?", "Yes, it is the same permanent construction as an in-ground pool, just supported differently."),
         ("Does it need a permit?", "Yes, like any permanent pool. Up to 50 m² the small-scale works approval is enough."),
         ("Does it cool faster?", "Slightly, because the walls are not insulated by soil. Insulation behind the cladding narrows the gap.")],
    gal=["anyspomeni-pisina-me-pagko", "anyspomeni-pisina-xylo-vrady", "antiridies-piso-apo-toichoma"],
    rel=["slope", "penteli", "lavreotiki", "kids"])

PAGES["spa"] = S(
    slug="spa-pool-hydromassage", short="Spa with hydromassage", kicker="Warm water all year", stype="Spa pool with hydromassage",
    title="Prefab spa pool with hydromassage: warm water at home",
    desc="Small prefab spa pool with hydromassage jets and heating, for a garden, yard or roof terrace in Attica. Used from spring through to autumn.",
    h1="Spa with hydromassage: a small warm pool for every season",
    lead="A spa is a small pool with warm water, benches and massage jets. It fits where a swimming pool does not, and gets used for many more months.",
    ticks=["Air and water hydromassage jets", "Heating with a heat pump", "Benches inside the water"],
    hero="ydromasaz-kato-apo-kalamia-limnos",
    answer="A prefab spa is a small pool, usually 2 to 3 metres, with benches, hydromassage jets and heating. It warms up quickly because it holds little water, and in Attica it is comfortably used from March to November.",
    secs=[
        ("What a spa has", """<p>The walls and membrane are the same as a normal pool. Inside we build benches at a height where the water reaches your shoulders when seated. The benches get jets that mix water with air. A second pump, separate from the filtration, gives the pressure for the massage.</p>
<p>We have built spas for holiday lets on Limnos, under a reed pergola, as in the photo.</p>"""),
        ("Heating", """<p>A spa makes sense warm. The most economical option is a heat pump, which in the Attica climate works efficiently for most of the year. With a cover when not in use, heat is not lost overnight. See the {{k:equipment|plant room}}.</p>"""),
        ("A spa next to a pool", """<p>An interesting option for large gardens is a spa beside the main pool, slightly higher, with its water spilling into the pool. In summer it is one more place to relax; in the cooler months it heats up on its own.</p>"""),
        ("Where it goes", """<p>In a garden, a yard, on a roof (after a structural check) or on a terrace. Because it is small, it often needs little digging: it can be raised with cladding and a bench round it.</p>
{{note|On cool October evenings in Oropos or Vilia, a warm spa is the reason our clients go out into the garden.}}"""),
    ],
    faq=[("How much water does a spa take?", "A few cubic metres, depending on size. A 2.5 × 2 m spa with a depth of 1 m takes about 5 cubic metres."),
         ("Does it use a lot of electricity?", "Heating is the main consumer. With a heat pump and a cover, consumption stays reasonable."),
         ("Can it go on a roof?", "Yes, once the engineer has checked the load on the slab.")],
    gal=["ydromasaz-kato-apo-kalamia-limnos", "pisina-limnos-fotismeni-to-vrady", "led-provoleis-pisinas-nychta"],
    rel=["yard", "roof", "oropos", "equipment"])

PAGES["kids"] = S(
    slug="family-pool-shallow-end", short="Family pool", kicker="With a shallow end for children", stype="Prefab family pool",
    title="Family prefab pool with a shallow end for children",
    desc="Family prefab pool with a shallow end for young children, full-width steps and safety measures: fence, cover, non-slip surfaces. Built across Attica.",
    h1="Family pool with a shallow end: children play, adults swim",
    lead="Most families in the suburbs want a pool that works for the three-year-old and the grandfather alike. The answer is a shallow section that slopes gently into the deep end.",
    ticks=["Shallow area for play", "Full-width steps", "Fence and cover for safety"],
    hero="skalia-me-leuki-membrani",
    answer="A family prefab pool has a shallow area for young children, full-width steps to sit on and a slope down to a deeper part for adults. For safety we suggest a fence or a safety cover and non-slip materials round the pool.",
    secs=[
        ("Shallow and deep in one pool", """<p>The floor is not flat. At one end we keep it shallow, where a child can stand with their head out of the water. From there it slopes gently to the deep end. Sudden changes in depth are what we avoid: a child should never suddenly find there is no floor.</p>"""),
        ("Steps that become a playground", """<p>Full-width steps are the children's favourite spot. They sit, play and ease in slowly. For adults they are the place for coffee with your feet in the water.</p>
{{ph:skalia-apo-akri-se-akri}}"""),
        ("Safety", """<ul><li><b>A fence</b> round the pool, with a self-closing, lockable gate.</li>
<li><b>A safety cover</b> that bears weight, when the pool is not in use.</li>
<li><b>Non-slip</b> materials on the surround and steps.</li>
<li><b>Adult supervision</b>, always. No system replaces it.</li></ul>"""),
        ("Warm water for little ones", """<p>Children get cold much faster than adults. A heat pump keeps the water pleasant from May, when adults still find it fresh. See {{k:climate|climate and season}}.</p>
{{note|Families in Mesogeia and the northern suburbs tell us that since they built a pool, their children have invited more friends home than ever.}}"""),
    ],
    faq=[("How shallow should the shallow end be?", "Around 80 to 90 centimetres, depending on the children's ages."),
         ("Is a fence compulsory?", "For a private pool it is not always compulsory, but we strongly recommend it in homes with young children."),
         ("Which membrane is safest?", "There are membranes with a non-slip texture for steps and shallows. We show them at the site visit.")],
    rel=["rect", "mesogeia", "north", "care"])

PAGES["villa"] = S(
    slug="pool-for-villa-airbnb", short="Villas & Airbnb", kicker="Holiday lets", stype="Prefab pool for a holiday let",
    title="Pool for a villa or Airbnb in Attica, prefab",
    desc="Prefab pool for a villa, holiday home or Airbnb in Attica and on the Saronic islands. Quick off-season build, easy upkeep for property managers.",
    h1="Pool for a villa or Airbnb: ready fast, easy for the property manager",
    lead="On short-let listings, «with pool» is one of the first filters guests tick. For a house in Vouliagmeni, Saronida or on Aegina, it can change how full the season gets.",
    ticks=["Built in winter, ready before May", "Automation for easy upkeep", "Stands up to use by many guests"],
    hero="xaplostres-se-deck-pisinas",
    answer="For a villa or Airbnb in Attica, a prefab pool has two advantages: it is built quickly off-season and is easy to maintain with automation. We size filtration and circulation for many bathers and choose hard-wearing materials.",
    secs=[
        ("Designed for many guests", """<p>A rental pool gets much more use than a family one. Guests change every few days, with sunscreen, sand and different habits. We suggest a bigger filter, more inlets, a shower beside the pool and automatic chlorine dosing.</p>"""),
        ("Easy upkeep for the manager", """<p>The manager of an Airbnb is not a pool technician. With automatic pH and chlorine control, a timer and a cleaning robot, their job comes down to a quick check between bookings. More on {{k:care|maintenance}}.</p>"""),
        ("Rules and safety", """<p>Short-term lets have their own obligations for guest safety. Signs with pool rules, depth marked on the edge, lighting for the evening and non-slip materials are the minimum. Check the current obligations with your accountant or engineer.</p>"""),
        ("Photos that sell", """<p>The pool will be the first photo in your listing. LED lighting, a deck with loungers and a membrane that gives the water a lovely colour make the difference. See the {{k:liner|membrane colours}}.</p>
{{note|Start in October and the pool is ready well before spring bookings open. Start in May and you will lose part of the season.}}"""),
    ],
    faq=[("How early should I start?", "In autumn, so there is time for the paperwork and the build finishes before spring."),
         ("Which automation do you suggest?", "A timer, automatic pH and chlorine dosing, a cleaning robot and, optionally, phone control."),
         ("Do you service during the season?", "We can come for the opening and closing of the season and for a check during the summer.")],
    gal=["xaplostres-se-deck-pisinas", "deck-kai-psifida-vradini-ora", "led-provoleis-pisinas-nychta"],
    rel=["south", "salamina", "lavreotiki", "equipment"])

PAGES["renovation"] = S(
    slug="pool-renovation-attica", short="Pool renovation", kicker="New membrane in an old pool", stype="Pool renovation with PVC membrane",
    title="Pool renovation in Attica with a new PVC membrane",
    desc="Renovating an old concrete or tiled pool with a new Haogenplast PVC membrane: an end to leaks, a new colour, new equipment. Across Attica.",
    h1="Pool renovation: an old pool reborn with a new membrane",
    lead="Attica has thousands of pools from the 1980s and 1990s, with broken tiles, cracks and leaks. Many can be made as good as new without being demolished.",
    ticks=["PVC membrane over the existing shell", "Stops the leaks", "A chance for a new filter, pump, lights"],
    hero="gkri-membrani-adeia-pisina",
    answer="An old concrete pool with leaks or worn tiles is usually renovated with a Haogenplast PVC membrane laid and welded over the existing shell. The membrane seals, changes the look and has a ten-year warranty.",
    secs=[
        ("When renovation is worth it", """<p>If the pool is losing water, the tiles are coming off, or the grout turns black however much you clean it, a membrane is usually the most sensible answer. The shell must be structurally sound: small cracks are fine, large movements need an engineer first.</p>"""),
        ("How it is done", """<ol><li>We empty the pool and inspect the shell.</li>
<li>We remove anything that sticks out and smooth the surfaces.</li>
<li>We lay a geotextile underlay for protection.</li>
<li>We fix a profile along the edge and lay the membrane.</li>
<li>We heat-weld the joins and check every seam.</li>
<li>We replace the fittings (skimmer, inlets, lights) with new ones suited to the membrane.</li></ol>
{{ph:gkri-membrani-adeia-pisina}}"""),
        ("A chance for new equipment", """<p>A 30-year-old pool usually has a power-hungry pump and a tired filter. During renovation we suggest a variable-speed pump and LED lights. See the {{k:equipment|plant room}}.</p>"""),
        ("Pools built by others", """<p>We also take on membrane pools built by other companies, for a membrane change. We first check the walls for rust and the condition of the floor.</p>
{{note|Before deciding on a renovation, do a simple test: mark the water level one evening with the pump off and look again in the morning. If it has dropped much more than evaporation would explain, you have a leak.}}"""),
    ],
    faq=[("Does a renovation need a permit?", "Usually not for re-lining an existing, legal pool. Your engineer will confirm."),
         ("How long does the work take?", "A few days to fit the membrane, plus filling."),
         ("Can I change the shape too?", "Small changes, such as adding steps, yes. Big changes need a study.")],
    rel=["liner", "equipment", "salamina", "athens"])
