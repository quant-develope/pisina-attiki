"""English pages, part 4: guides (permit, cost factors, process, comparison, membrane, equipment, water, climate, care)."""


def G(**kw):
    kw.setdefault("article", True)
    return kw


PAGES = {}

PAGES["permit"] = G(
    slug="pool-permit-small-scale-works", short="Small-scale works permit", kicker="Guide · paperwork",
    title="Permit for a pool up to 50 m²: small-scale works approval",
    desc="What a pool up to 50 m² needs in Attica: the small-scale works approval, documents, forest maps, archaeology, and who does the paperwork.",
    h1="Permit for a pool up to 50 m²: the small-scale works approval in practice",
    lead="Most private pools do not need a full building permit. A simpler procedure, handled by an engineer, is enough. Here we explain what it involves and what gets checked specifically in Attica.",
    ticks=["For up to 50 m² of water surface", "Filed online by an engineer", "Checks worth doing early"],
    hero="lakkos-pisinas-me-solines",
    answer="A pool with up to 50 m² of water surface is usually built under a small-scale works approval, filed online by an engineer. In Attica the engineer also checks the forest map, archaeological zones and the foreshore, where they apply.",
    secs=[
        ("What the small-scale works approval is", """<p>It is a procedure in Greek planning law for minor works, among them pools up to 50 m² of water surface. The engineer gathers the details, files them online and, once the approval is issued, work can begin.</p>
<p>We are not engineers and do not give legal advice. What we describe is what we see in practice on our jobs. Details for your own property will come from the engineer.</p>"""),
        ("What is usually needed", """<ul><li>Title deeds and property details.</li>
<li>A topographic survey showing the position of the pool.</li>
<li>Plan and section of the pool, which we provide.</li>
<li>A check that the property has no outstanding unauthorised works.</li>
<li>Where needed, certificates from other authorities.</li></ul>"""),
        ("Special checks in Attica", """<p><b>Forest map.</b> In pine areas such as Penteli, Dionysos, Varnavas or Salamina, it is checked whether the plot or part of it is classed as forest land.</p>
<p><b>Antiquities.</b> Attica has many archaeological sites. In some zones excavations are declared to the Ephorate of Antiquities, which may ask for an archaeologist to be present.</p>
<p><b>Foreshore.</b> On plots next to the sea the distance from the foreshore line is checked.</p>
<p>See the {{k:attica|area by area guide}} for what we meet most often in each place.</p>"""),
        ("How much time to allow", """<p>Timing depends mostly on whether the property's papers are already in order. If there are outstanding issues, they have to be settled first. That is why we advise finding an engineer and starting in winter if you want a pool for the summer.</p>"""),
        ("Over 50 m²", """<p>If your pool exceeds 50 m² of water surface, the procedure changes and the engineer will explain what is required. Most of our clients stay under the limit: a 10 × 5 metre pool is exactly 50 m².</p>
{{note|One of our clients wrote on Google that at the first meeting we explained the small-scale permit procedure. We do this at every site visit, because most delays start with the paperwork, not the building.}}"""),
    ],
    faq=[("Can you do the paperwork?", "The paperwork is signed by an engineer. We can recommend one and give them all the pool drawings."),
         ("Does a raised pool need a permit?", "Yes, every permanent pool needs the same procedure."),
         ("Does a spa count towards the 50 m²?", "What counts is the water surface. The engineer will tell you how it is calculated in your case.")],
    rel=["process", "budget", "attica", "rect"])

PAGES["budget"] = G(
    slug="prefab-pool-cost-factors", short="What drives the cost", kicker="Guide · pricing",
    title="Prefab pool cost in Attica: what really drives it",
    desc="What the cost of a prefab pool in Attica depends on: size, ground, access, equipment, surround. Why we price only after a free site visit.",
    h1="Prefab pool cost: what pushes the final price up and down",
    lead="You will not find prices on this page. You will find something more useful: the factors that make two pools of the same size cost very differently, so you know where to focus.",
    ticks=["Written quote with every job listed", "Options to bring the cost down", "What is not worth cutting"],
    hero="anoxeidoti-skala-mesa-sto-nero",
    answer="The cost of a prefab pool depends mainly on five things: size, ground, access to the plot, equipment and surround. Because these vary a lot from plot to plot in Attica, we give a price only in writing, after a free site visit.",
    secs=[
        ("Size and depth", """<p>More surface means more wall and membrane. More depth means more digging and more water. Depth is often the easiest place to save: a family pool does not need two metres.</p>"""),
        ("Ground", """<p>Soil digs quickly. Rock needs a hammer and time. Sand needs gentler slopes and care. Groundwater needs pumping and drainage. In Attica we have met them all, sometimes in the same municipality. If there is a lot of rock, a {{k:raised|raised pool}} may work out cheaper.</p>"""),
        ("Access", """<p>If the digger drives into the garden and the truck reaches the gate, everything goes quickly. If we work from a narrow passage, with a mini machine and bags, digging takes longer. For the islands the ferry is added.</p>"""),
        ("Equipment", """<p>The basic pool has a filter, pump, skimmer, inlets and one light. Beyond that you choose: heat pump, automatic dosing, robot, cover, more lights, hydromassage, counter-current. Some can be added later, some cannot. We explain it in the {{k:equipment|plant room}} guide.</p>"""),
        ("Surround and finishes", """<p>The coping, the paving round the pool, the decking, the fence. Here the options are endless and cost can run away. We often suggest building the pool first with a simple surround and adding the rest in a second phase.</p>
{{note|One thing we advise not to cut is the variable-speed pump. It costs a little more at first, but the difference in electricity shows from the first season.}}"""),
    ],
    faq=[("Why not give a rough price?", "Because any rough price would be wrong for most people. We would rather give you a number that holds, in writing."),
         ("Does the site visit cost anything?", "No, it is free and without obligation everywhere in Attica."),
         ("What does the quote include?", "A drawing of the pool, every job separately, the equipment with brands and models, and the schedule.")],
    rel=["compare", "process", "equipment", "permit"])

PAGES["process"] = G(
    slug="how-we-work", short="How we work", kicker="From site visit to water",
    title="How a prefab pool is built: the stages, step by step",
    desc="The stages of building a prefab pool: site visit, quote, paperwork, digging, walls, pipework, floor, membrane, filling, handover. Across Attica.",
    h1="How we work: from the first phone call to handing over the pool",
    lead="A prefab pool is a job with a few clean phases. If you know what happens in each, you know what to expect. This is the order we follow on every job in Attica.",
    ticks=["One person in charge from start to finish", "Schedule written into the quote", "Handover with training in use"],
    hero="galvanismena-toichomata-pisinas",
    answer="Building a prefab pool goes through a site visit, a written quote, the engineer's paperwork, digging, setting up the walls, pipework, the floor, the membrane, filling and handover. Work on the plot takes a few weeks.",
    secs=[
        ("1. Site visit", """<p>We come to the plot. We measure, take photos, look at the ground, the access, where the electrical panel and water supply are. We talk about what you want and how you will use the pool. We bring membrane samples.</p>"""),
        ("2. Quote and drawing", """<p>Within a few days we send a written quote with a drawing of the pool and every job listed. If you want changes, we redo it.</p>"""),
        ("3. Paperwork", """<p>The engineer files the {{k:permit|small-scale works approval}}. We provide all the drawings they need.</p>"""),
        ("4. Digging", """<p>We mark the pool on the ground and dig a pit slightly larger than the pool, to fit the braces. Surplus soil leaves or is spread in the garden, as agreed.</p>"""),
        ("5. Walls and ring", """<p>We bolt the steel walls together, level them and support them with braces. We pour a concrete ring round the base, which locks the structure.</p>
{{ph:antiridies-piso-apo-toichoma}}"""),
        ("6. Pipework and plant room", """<p>We connect skimmers, inlets, lights and the main drain to the plant room. We pressure-test the pipes before covering them.</p>"""),
        ("7. Floor and membrane", """<p>We screed the floor, smooth and with its falls. We lay a geotextile and then the membrane, which we heat-weld. We check every seam.</p>
{{ph:pato-pisinas-prin-ti-membrani}}"""),
        ("8. Filling, surround, handover", """<p>We fill the pool while backfilling the space behind the walls. We fit the coping, set up the equipment and show you how everything works.</p>
{{note|In the first week after handover we call to check that all is well. Most questions come up then, and it is better to answer them straight away.}}"""),
    ],
    faq=[("How long does the whole process take?", "The build takes a few weeks. Overall timing depends mainly on the paperwork."),
         ("Do I need to be there every day?", "No. We need you at the start for marking out and at the end for handover."),
         ("What happens to the soil?", "We take it away or spread it in the garden, as agreed in the quote.")],
    gal=["lakkos-pisinas-me-solines", "goniaka-skalia-prin-tin-membrani", "gemisma-pisinas-bez-membrani"],
    rel=["permit", "budget", "compare", "liner"])

PAGES["compare"] = G(
    slug="prefab-vs-concrete-pool", short="Prefab or concrete", kicker="Guide · comparison",
    title="Prefab pool or concrete pool: an honest comparison",
    desc="Prefab pool with steel walls or a concrete pool? Build time, disruption, watertightness, shapes, renovation, and when each one is the better choice.",
    h1="Prefab or concrete pool: what you gain and what you do not",
    lead="We build prefab pools, so we are not neutral. We will try to be fair, though, because a client who did not get what they wanted is no good to us.",
    ticks=["Time and disruption", "Watertightness and renovation", "Shapes and design freedom"],
    hero="galvanismena-toichomata-pisinas",
    answer="A prefab pool with steel walls and a membrane goes up faster, with less disruption and simpler watertightness. A concrete pool gives more freedom for curved shapes. For rectangular garden pools, prefab is usually the more practical choice.",
    secs=[
        ("Time and disruption", """<p>A concrete pool needs formwork, rebar, pouring and days for the concrete to cure, before waterproofing and tiling. A prefab pool arrives with its walls ready. Only the base ring and the floor need a little concrete. In a suburb with narrow streets, that means far fewer mixer trucks.</p>"""),
        ("Watertightness", """<p>In a concrete pool, watertightness comes from the concrete and the waterproofing under the tiles. If a crack appears, the leak is hard to trace. In a prefab pool it comes from the membrane, checked seam by seam.</p>"""),
        ("Shapes", """<p>Here concrete wins: it can take any shape you like, with curves and free lines. Prefab gives straight lines, rectangles, L-shapes and recesses. For most garden pools that is enough.</p>"""),
        ("Renovation years later", """<p>When the membrane eventually wears, only the membrane is replaced. The pool is not dug again. In a tiled concrete pool, renovation means stripping out. Many old concrete pools in Attica are now being renovated with a membrane. See {{k:renovation|renovation}}.</p>"""),
        ("When to choose concrete", """<p>If you want a free-form shape with curves, if the pool is part of a basement or a building, or if you are set on tiles or mosaic. In every other case, prefab is worth a look.</p>
{{note|People often ask whether prefab «looks cheap». Once the pool is full, nobody can tell what the walls are made of. They see water, coping and membrane.}}"""),
    ],
    faq=[("Does prefab last as long as concrete?", "The galvanised walls never touch water and last for decades. The membrane has a ten-year warranty and is replaced when needed."),
         ("Can prefab have mosaic?", "There are membranes with a printed mosaic pattern or an embossed stone texture."),
         ("Is prefab cheaper?", "Usually yes, mainly because of time and labour. The exact difference depends on the job.")],
    rel=["budget", "process", "liner", "renovation"])

PAGES["liner"] = G(
    slug="pool-membrane-colours", short="Membrane & colours", kicker="Haogenplast",
    title="Haogenplast pool membrane: ranges and colours",
    desc="Haogenplast PVC membrane for a prefab pool: white, sand, grey, black, embossed, stone-look or mosaic-look. How water colour changes in the sun.",
    h1="Haogenplast pool membrane: how to choose the colour of your water",
    lead="The PVC membrane is the skin of the pool. It seals, protects the walls and, above all, sets the colour of the water under the Attica sun.",
    ticks=["Ten-year manufacturer warranty", "UV protection for strong sun", "Plain, embossed, stone-look or mosaic-look"],
    hero="lastixo-gemizei-pisina-mosaiko",
    answer="We use Haogenplast PVC membranes with a ten-year warranty. White gives bright turquoise, sand a warm blue, grey a blue-green, black a dark mirror. There are also ranges with an embossed texture or a printed stone or mosaic look.",
    secs=[
        ("How the water changes with the membrane", """<p>Water has no colour. What you see is the light reflected by the floor. Over a white membrane the sun gives the familiar Caribbean turquoise. Sand softens it, like a beach. Light grey gives a cool blue-green that suits modern houses. Navy and black deepen the water and turn it into a mirror.</p>
{{ph:tirkouaz-nero-leuki-membrani}}"""),
        ("The ranges", """<ul><li><b>Plain colours:</b> white, sand, light grey, light blue, navy, light green, black.</li>
<li><b>Embossed:</b> textured surface, more slip-resistant and with depth in the light.</li>
<li><b>Stone-look:</b> for a natural feel, suited to gardens with stone.</li>
<li><b>Printed mosaic or tile:</b> for the classic look without grout lines.</li></ul>
<p>The photos below are the manufacturer's and show some of the ranges.</p>"""),
        ("Choosing in Attica", """<p>In sunny gardens of the southern suburbs, a light membrane keeps the water a little cooler. In shady gardens in the north, a dark one warms it faster. In small yards, a light one makes the space look bigger. In overflow pools, a dark one strengthens the mirror effect.</p>"""),
        ("How long it lasts and how to look after it", """<p>The membrane has a ten-year manufacturer warranty and usually lasts longer if the water is kept in balance. The biggest risks are too much chlorine, which fades colours, and sharp objects. See {{k:care|maintenance}}.</p>
{{note|We bring samples to the site visit. Look at them outside, in the light of your own garden, not indoors. The difference is big.}}"""),
    ],
    faq=[("Which colour is most popular?", "White and sand for the classic tone, light grey for modern houses."),
         ("Is the membrane slippery?", "Steps and shallows can get a non-slip textured membrane."),
         ("What if it gets a hole?", "A small hole is patched with a piece of the same membrane, even underwater.")],
    gal=["haogenplast-leuki-pisina", "haogenplast-ammos-pisina", "haogenplast-anoixto-gkri-pisina", "haogenplast-navy-blue-pisina",
         "haogenplast-mavri-pisina", "haogenplast-light-green-pisina", "haogenplast-3d-sky-blue-pisina", "haogenplast-matrix-dune-pisina",
         "haogenplast-stoneflex-pearl-pisina", "haogenplast-stonetile-sapphire-pisina", "haogenplast-pacific-pisina", "haogenplast-larch-nature-pisina"],
    rel=["renovation", "compare", "south", "care"])

PAGES["equipment"] = G(
    slug="pool-plant-room", short="Plant room", kicker="Filter · pump · heating",
    title="Pool plant room: filter, pump, heating, automation",
    desc="What goes in the plant room of a prefab pool: filter, variable-speed pump, heat pump, chlorination, LED lights and Wi-Fi automation.",
    h1="Pool plant room: what you need and what is optional",
    lead="The plant room is the heart of the pool. A well-designed one means clear water with little effort and a low electricity bill.",
    ticks=["A correctly sized filter", "Variable-speed pump", "Heating and automation as options"],
    hero="stomio-epistrofis-katharo-nero",
    answer="The basic plant room has a filter, a pump and a control panel. We suggest a variable-speed pump for low consumption. Options include a heat pump, automatic chlorination or salt electrolysis, LED lights and phone control.",
    secs=[
        ("Filter", """<p>Water passes through a vessel of sand, glass or a cartridge that traps the dirt. The filter must match the pool volume and how much load it will get: a pool under pines needs a bigger filter than a pool on a roof.</p>"""),
        ("Pump", """<p>The pump moves water through the filter. It is the biggest electricity user in the pool. A variable-speed pump runs low most of the time and speeds up only when needed, for example for backwashing. The savings are significant.</p>"""),
        ("Heating", """<p>A heat pump takes heat from the air and gives it to the water. In the mild Attica climate it works efficiently from spring to autumn. With a night cover, the season grows by several weeks at each end. See {{k:climate|climate and season}}.</p>"""),
        ("Disinfection", """<p>The classic option is chlorine tablets. More comfortable is automatic dosing, which measures pH and chlorine and adds what is needed. Salt electrolysis makes chlorine from a little salt in the water, with a softer feel on the skin.</p>"""),
        ("Lights and automation", """<p>LED lights use very little and last for years. They can be white or colour-changing. A Wi-Fi panel lets you switch on the lights, see the temperature and set pump hours from your phone, handy for holiday homes.</p>
{{ph:led-provoleis-pisinas-nychta}}
{{note|The plant room needs ventilation and access for service. Do not hide it where the technician has to lie down to open a valve.}}"""),
    ],
    faq=[("How many hours does the pump run?", "It depends on volume and season. A variable-speed pump runs many hours at low speed."),
         ("Where does the plant room go?", "In a small room, a watertight box or under a deck, close to the pool."),
         ("Can I add heating later?", "Yes, if the pipework allows for it. That is why we discuss it from the start.")],
    rel=["climate", "care", "budget", "spa"])

PAGES["water"] = G(
    slug="filling-a-pool-water", short="Water for filling", kicker="Mains · borehole · water truck",
    title="Water for filling a pool in Attica: mains, borehole, truck",
    desc="How a pool is filled in Attica: from the mains, from a borehole or by water truck. How many cubic metres you need, how long it takes, what to watch.",
    h1="Water for the pool: mains, borehole or water truck?",
    lead="A garden pool needs dozens of cubic metres of water for its first fill. In the Athens basin that is simple. In parts of East Attica and on the islands it takes a little planning.",
    ticks=["How to work out the cubic metres", "When a water truck is worth it", "What we check in borehole water"],
    hero="gemisma-pisinas-bez-membrani",
    answer="A pool in Attica is filled from the mains, from a borehole or by water truck. Volume is length × width × average depth: an 8 × 4 m pool with an average depth of 1.35 m needs about 43 cubic metres. We test borehole water before filling.",
    secs=[
        ("How much water you need", """<p>The sum is simple: length times width times average depth. Some examples:</p>
<table><tr><th>Pool</th><th>Average depth</th><th>About</th></tr>
<tr><td>4 × 2.5 m</td><td>1.30 m</td><td>13 m³</td></tr>
<tr><td>7 × 3.5 m</td><td>1.35 m</td><td>33 m³</td></tr>
<tr><td>8 × 4 m</td><td>1.35 m</td><td>43 m³</td></tr>
<tr><td>10 × 4.5 m</td><td>1.40 m</td><td>63 m³</td></tr></table>"""),
        ("From the mains", """<p>In most of the Athens basin the pool fills from the garden tap. With an ordinary hose, filling takes from one to a few days, depending on pressure. It is worth asking your local water provider about any terms or summer restrictions.</p>"""),
        ("From a borehole", """<p>Many plots in Mesogeia, Lavreotiki and West Attica have a borehole. Its water can contain a lot of iron, manganese or minerals. Iron can stain the membrane brown. We run a simple test before filling and, if needed, suggest a filter or a water truck. Boreholes near the sea often give brackish water, unsuitable for a pool.</p>"""),
        ("By water truck", """<p>A water truck brings drinking water in a tanker and fills the pool in a few hours. It is the answer when mains pressure is low, the borehole is unsuitable or you are in a hurry. On the islands and at remote holiday homes we use it often.</p>"""),
        ("How much water is lost afterwards", """<p>After filling, the pool loses water to evaporation and to backwashing the filter. In an Attica summer evaporation is significant, especially on windy days. A cover cuts it a lot. The pool is not emptied every year: the same water lasts many years with proper care.</p>
{{note|Do not empty the pool to «change the water» without a reason. Apart from the waste, an empty membrane pool should not sit exposed to the sun for many days.}}"""),
    ],
    faq=[("How long does filling from the tap take?", "From one to a few days, depending on volume and mains pressure."),
         ("How often is the water changed?", "Not every year. It is topped up and, after several years, partly renewed."),
         ("Can I fill with rainwater?", "We do not recommend it for the first fill. For top-ups, with filtering, it can work.")],
    rel=["mesogeia", "lavreotiki", "salamina", "care"])

PAGES["climate"] = G(
    slug="attica-climate-pool-season", short="Climate & season", kicker="When we swim in Attica",
    title="How many months can you swim in Attica? Climate & season",
    desc="When pool water warms up in Attica, how sun, wind and altitude affect it, and how much longer the season gets with a heat pump and a cover.",
    h1="Attica climate and your pool: how many months you really swim",
    lead="Attica has one of the sunniest climates in Europe. That does not mean the pool is warm in April. The season depends on the area, where the pool sits and whether it has heating and a cover.",
    ticks=["Differences between areas of Attica", "What wind does to water temperature", "How much heating extends the season"],
    hero="led-provoleis-pisinas-nychta",
    answer="In Attica an unheated pool is pleasant roughly from late May to early October. On the southern coast and in the centre a little earlier, in the higher north a little later. With a heat pump and a cover, the season stretches from spring to autumn.",
    secs=[
        ("Differences from area to area", """<p>Central Athens, Piraeus and the southern suburbs are the warmest areas, with mild winters. The northern suburbs, Penteli and especially Dionysos, Varnavas and Vilia are cooler because of altitude. The east coast is cooled by the meltemi. These differences can shift the start of the season by a few weeks.</p>"""),
        ("Sun and position", """<p>A pool that gets sun from morning to afternoon warms much faster. A pool in the shadow of the house or under trees can stay cold until July. That is why position is the first topic at the site visit.</p>"""),
        ("Wind and evaporation", """<p>Wind cools water because it increases evaporation. In Rafina or Artemida, a week of meltemi can lower the temperature noticeably. A planted fence or a wall on the north side protects it. See the page on {{k:marathon|Rafina and Marathon}}.</p>"""),
        ("How much longer the season gets with heating", """<p>A correctly sized heat pump, together with a night cover, brings the season forward by several weeks and extends it by several weeks. For families with small children, who get cold quickly, the difference is big. See the {{k:equipment|plant room}}.</p>"""),
        ("Heatwaves", """<p>In July and August heatwaves, the water in a small pool can get too warm. Chlorine demand goes up and algae get their chance. The pump runs longer, you check chlorine more often and, if your heat pump has a cooling mode, it can bring the temperature down a little.</p>
{{note|Most of our Attica clients who added a heat pump after a season without one tell us they should have fitted it from the start.}}"""),
    ],
    faq=[("Do I definitely need heating?", "No. Without heating you get a normal summer season. Heating stretches it."),
         ("Does a cover help?", "A lot: it keeps the heat in at night and reduces evaporation."),
         ("Does a dark membrane warm the water?", "A little, because it absorbs more sun. It does not replace heating.")],
    rel=["equipment", "kids", "spa", "marathon"])

PAGES["care"] = G(
    slug="pool-maintenance", short="Maintenance", kicker="Summer · winter",
    title="Prefab pool maintenance: weekly, seasonal, winter",
    desc="How to maintain a prefab membrane pool: weekly checks, pH and chlorine, filter cleaning, opening in spring and closing for the winter.",
    h1="Pool maintenance: less work than you fear",
    lead="A pool with the right equipment needs a few minutes a week and two bigger jobs a year: opening in spring and closing in autumn.",
    ticks=["A weekly check in a few minutes", "The right pH and chlorine levels", "Winter without emptying"],
    hero="xylini-stefani-diafano-nero",
    answer="Maintaining a prefab pool means a weekly pH and chlorine check, emptying the skimmer baskets, backwashing the filter when pressure rises, and two seasonal jobs: opening in spring and closing in autumn. The pool is not emptied in winter.",
    secs=[
        ("Every week", """<ul><li>Test pH and chlorine with a simple kit.</li>
<li>Empty the skimmer and pre-filter baskets.</li>
<li>Check the pressure on the filter gauge.</li>
<li>Let the robot clean the floor or run the vacuum.</li></ul>
<p>With automatic dosing, the check comes down to a glance at the readings.</p>"""),
        ("pH and chlorine", """<p>pH should be roughly 7.2 to 7.6. There chlorine works properly, the water does not sting the eyes and the membrane does not wear. Free chlorine is kept at low, steady levels. Too much chlorine does not make the water «cleaner», it just fades the membrane and irritates the skin.</p>"""),
        ("Filter", """<p>When the gauge pressure rises noticeably above normal, backwash: water runs backwards through the filter and carries the dirt away. Sand or glass is replaced every few years.</p>"""),
        ("Closing in autumn", """<p>A membrane pool is not emptied in winter. The water supports the membrane and walls.</p>
<ol><li>Clean the pool thoroughly and balance pH and chlorine.</li>
<li>Lower the level below the skimmers and inlets.</li>
<li>Drain exposed pipework and the pump, especially in frosty areas.</li>
<li>Add winterising chemical and fit the winter cover.</li></ol>"""),
        ("Opening in spring", """<p>Remove the cover, clean, raise the level, check the equipment and balance the water. If the water is green, do not panic: shock chlorination and a few days of filtering clear it. If you like, we do the opening and closing for you.</p>
{{note|The most common mistake we see is adding more chlorine when the water goes cloudy, without testing pH first. Test first, then correct.}}"""),
    ],
    faq=[("How much time does it take each week?", "A few minutes, with a robot and proper settings. More if the pool is under trees."),
         ("Do you service pools?", "Yes, for opening and closing the season and for any problem that comes up."),
         ("What if the pool loses water?", "First check whether it is evaporation. If the level drops a lot, call us for a leak check.")],
    rel=["equipment", "liner", "climate", "water"])
