"""Greek pages, part 1: navigation, form, home, projects, FAQ, contact, privacy, 404.
Part 2 = Attica areas (pages_el2.py), part 3 = pool types (pages_el3.py), part 4 = guides (pages_el4.py)."""

NAV = [("attica", "Περιοχές"), ("rect", "Πισίνες"), ("process", "Πώς δουλεύουμε"), ("projects", "Έργα"),
       ("faq", "Ερωτήσεις"), ("contact", "Επικοινωνία")]

MENU = [
    ("Αττική", [("attica", "Όλη η Αττική"), ("athens", "Αθήνα, Πειραιάς, νότιος τομέας"), ("north", "Βόρεια προάστια"),
                ("penteli", "Πεντέλη, Μελίσσια, Βριλήσσια"), ("south", "Γλυφάδα, Βούλα, Βάρκιζα"), ("mesogeia", "Μεσόγεια"),
                ("lavreotiki", "Σαρωνίδα & Λαυρεωτική"), ("marathon", "Ραφήνα & Μαραθώνας"), ("oropos", "Ωρωπός & Καπανδρίτι"),
                ("west", "Δυτική Αττική"), ("salamina", "Σαλαμίνα & Αίγινα")]),
    ("Πισίνες", [("rect", "Ορθογώνια πισίνα κήπου"), ("yard", "Πισίνα σε μικρή αυλή"), ("roof", "Πισίνα σε ταράτσα"),
                 ("infinity", "Πισίνα υπερχείλισης"), ("slope", "Σε οικόπεδο με κλίση"), ("raised", "Υπερυψωμένη πισίνα"),
                 ("spa", "Spa με υδρομασάζ"), ("kids", "Οικογενειακή με ρηχό"), ("villa", "Για βίλες & Airbnb"),
                 ("renovation", "Ανακαίνιση πισίνας")]),
    ("Οδηγοί", [("permit", "Άδεια μικρής κλίμακας"), ("budget", "Τι καθορίζει το κόστος"), ("process", "Πώς δουλεύουμε"),
                ("compare", "Προκάτ ή μπετόν"), ("liner", "Μεμβράνη & χρώματα"), ("equipment", "Μηχανοστάσιο"),
                ("water", "Νερό για το γέμισμα"), ("climate", "Κλίμα Αττικής & σεζόν"), ("care", "Συντήρηση")]),
    ("Pisina Prokat", [("projects", "Φωτογραφίες έργων"), ("faq", "Ερωτήσεις"), ("contact", "Επικοινωνία")]),
]

FORM = dict(eb="Δωρεάν αυτοψία", h="Πείτε μας πού είναι το οικόπεδο. Ερχόμαστε να το δούμε.",
            card="Αυτοψία & γραπτή προσφορά",
            p="Συμπληρώστε δύο στοιχεία και διαλέξτε περιοχή. Σας τηλεφωνεί ο τεχνικός που θα αναλάβει τη μέτρηση, για να κλείσετε μέρα και ώρα.",
            perks=["Μιλάμε στο τηλέφωνο ή στο WhatsApp", "Αυτοψία στο οικόπεδο, χωρίς χρέωση", "Γραπτή προσφορά με σχέδιο και ανάλυση"],
            name="Όνομα", phone="Τηλέφωνο", area="Περιοχή", type="Τι θέλετε",
            areas=["Αθήνα / Πειραιάς", "Βόρεια προάστια", "Νότια προάστια", "Μεσόγεια", "Ανατολική Αττική", "Δυτική Αττική",
                   "Σαλαμίνα / Αίγινα", "Εκτός Αττικής"],
            opts=["Νέα πισίνα στον κήπο", "Πισίνα σε μικρή αυλή ή ταράτσα", "Πισίνα υπερχείλισης", "Spa με υδρομασάζ",
                  "Ανακαίνιση υπάρχουσας πισίνας", "Δεν ξέρω ακόμα, θέλω συμβουλή"],
            msg="Κάτι για τον χώρο (προαιρετικό)", ph="π.χ. κήπος 9 × 7 μ., ίσιωμα, πρόσβαση για μικρό σκαπτικό",
            send="Θέλω αυτοψία", alt="Εναλλακτικά, στείλτε το μήνυμα με",
            note="Τα στοιχεία χρησιμοποιούνται μόνο για να σας απαντήσουμε.", privt="Απόρρητο")

ZONES = [("athens", "Αθήνα, Πειραιάς & νότιος τομέας", "Καλλιθέα, Π. Φάληρο, Νέα Σμύρνη, Άλιμος. Ταράτσες και μικρές αυλές."),
         ("north", "Βόρεια προάστια", "Κηφισιά, Εκάλη, Πολιτεία, Ν. Ερυθραία, Διόνυσος, Δροσιά."),
         ("penteli", "Πεντέλη, Μελίσσια, Βριλήσσια", "Πλαγιές, πεύκα, βραχώδες έδαφος και θέα στην πόλη."),
         ("south", "Γλυφάδα, Βούλα, Βάρκιζα", "Οικόπεδα κοντά στη θάλασσα, αλμύρα και αέρας."),
         ("mesogeia", "Μεσόγεια", "Παλλήνη, Γέρακας, Παιανία, Σπάτα, Κορωπί, Μαρκόπουλο."),
         ("lavreotiki", "Σαρωνίδα & Λαυρεωτική", "Ανάβυσσος, Π. Φώκαια, Λαγονήσι, Κερατέα, Σούνιο."),
         ("marathon", "Ραφήνα & Μαραθώνας", "Αρτέμιδα, Πικέρμι, Νέα Μάκρη, Σχινιάς. Εξοχικά με μελτέμι."),
         ("oropos", "Ωρωπός & Καπανδρίτι", "Ωρωπός, Καλάμος, Βαρνάβας, Αυλώνας, Μαλακάσα."),
         ("west", "Δυτική Αττική", "Μέγαρα, Νέα Πέραμος, Μάνδρα, Βίλια, Ερυθρές."),
         ("salamina", "Σαλαμίνα & Αίγινα", "Υλικά με το φέρι, συνεργείο που μένει στο νησί.")]


def zones(B, lang, Z):
    L = lambda k: B.path_of(lang, k)  # noqa: E731
    more = "Δείτε την περιοχή →" if lang == "el" else "See the area →"
    return '<div class="zones">%s</div>' % "".join('<a class="zone" href="%s"><b>%s</b><small>%s</small><i>%s</i></a>' % (L(k), t, s, more) for k, t, s in Z)


def _home(p, B):
    L = lambda k: B.path_of("el", k)  # noqa: E731
    pc = lambda n: B.pic(n, "el", "(min-width: 1000px) 25vw, 50vw", zoom=False)  # noqa: E731
    tiles = [("rect", "pisina-se-gkazon-me-xylo", "Ορθογώνια πισίνα κήπου", "Το πιο πρακτικό σχήμα για οικογένεια, με σκαλιά και ρηχό σημείο."),
             ("yard", "mikri-pisina-ston-kipo-kataskevi", "Πισίνα σε μικρή αυλή", "Για τα οικόπεδα της πόλης, από λίγα τετραγωνικά."),
             ("infinity", "pisina-yperxeilisis-me-lofous", "Πισίνα υπερχείλισης", "Το νερό ξεχειλίζει σε κανάλι και ενώνεται με τη θέα."),
             ("raised", "anyspomeni-pisina-me-pagko", "Υπερυψωμένη πισίνα", "Όταν ο βράχος δεν αφήνει να σκάψουμε βαθιά."),
             ("spa", "ydromasaz-kato-apo-kalamia-limnos", "Spa με υδρομασάζ", "Ζεστό νερό και στόμια, από τον Μάρτιο ως τον Νοέμβριο."),
             ("renovation", "gkri-membrani-adeia-pisina", "Ανακαίνιση πισίνας", "Παλιά πισίνα που χάνει νερό; Νέα μεμβράνη από πάνω.")]
    cards = "".join('<a class="card" href="%s">%s<span class="card-t"><b>%s</b><small>%s</small><i>Μάθετε περισσότερα</i></span></a>' % (L(k), pc(n), t, s) for k, n, t, s in tiles)
    sw = B.gallery(["haogenplast-leuki-pisina", "haogenplast-ammos-pisina", "haogenplast-anoixto-gkri-pisina", "haogenplast-mavri-pisina"], "el")
    return """<section class="hero" id="aftopsia"><div class="w">
 <div class="hero-in">
  <div>
   <p class="eyebrow">Πισίνες προκάτ σε όλη την Αττική</p>
   <h1>Πισίνα στον κήπο σας στην Αττική, <em>χωρίς μήνες εργοταξίου</em></h1>
   <p class="lead">Χτίζουμε μόνιμες πισίνες με γαλβανισμένα χαλύβδινα τοιχώματα και μεμβράνη Haogenplast, από τα βόρεια προάστια ως τη Σαρωνίδα και από τη Σαλαμίνα ως τον Ωρωπό. Ένα συνεργείο, μία γραπτή προσφορά, ένας άνθρωπος να μιλάτε.</p>
   <ul class="ok"><li>Αυτοψία στο οικόπεδο και προσφορά χωρίς χρέωση</li><li>Πισίνες έως 50 m² με έγκριση εργασιών μικρής κλίμακας</li><li>Λίγες εβδομάδες δουλειάς στον χώρο σας, όχι μήνες</li></ul>
   <p class="hero-alt">Θέλετε να μιλήσετε τώρα; <a href="tel:{tel}">{phone}</a> · WhatsApp <a href="https://wa.me/{wa}">{mobile}</a></p>
  </div>
  <figure class="hero-ph">{hero}<span class="badge"><b>28</b>χρόνια<br>στις πισίνες</span><figcaption>{hero_cap}</figcaption></figure>
 </div>
 {form}
</div></section>
{trust}
<section class="sec"><div class="w">
 <div class="sec-h"><div><p class="eyebrow">Πού δουλεύουμε</p><h2>Κάθε γωνιά της Αττικής έχει τις δικές της ιδιαιτερότητες</h2></div><a class="more" href="{attica}">Οδηγός για όλη την Αττική {arrow}</a></div>
 <p class="lead" style="max-width:760px">Αλλιώς σκάβεις στα βράχια της Πεντέλης, αλλιώς σε ένα οικόπεδο στα Μεσόγεια και αλλιώς σε μια ταράτσα στην Καλλιθέα. Διαλέξτε την περιοχή σας για να δείτε τι μετράει εκεί.</p>
 {zones}
</div></section>
<section class="sec sec-stone"><div class="w">
 <div class="sec-h"><div><p class="eyebrow">Τι φτιάχνουμε</p><h2>Μία μέθοδος κατασκευής, έξι πολύ διαφορετικές πισίνες</h2></div><a class="more" href="{villa}">Πισίνες για βίλες και Airbnb {arrow}</a></div>
 <div class="cards">{cards}</div>
</div></section>
<section class="sec"><div class="w split">
 <div><p class="eyebrow">Γιατί προκάτ στην Αττική</p><h2>Λιγότερη σκόνη στη γειτονιά, λιγότερες μέρες με ανοιχτό εργοτάξιο</h2>
  <p>Στα προάστια της Αθήνας τα οικόπεδα είναι συνήθως περιφραγμένα, οι δρόμοι στενοί και οι γείτονες κοντά. Μια πισίνα από σκυρόδεμα σημαίνει καλούπια, σίδερα, μπετονιέρες και εβδομάδες αναμονής. Η πισίνα προκάτ έρχεται με τα τοιχώματα κομμένα στο εργοστάσιο. Στο οικόπεδο τα βιδώνουμε, τα αλφαδιάζουμε, ρίχνουμε ένα δακτύλιο σκυροδέματος γύρω από τη βάση και ντύνουμε το εσωτερικό με μεμβράνη PVC.</p>
  <ul class="ok"><li>Ένα μικρό σκαπτικό χωράει από την πόρτα του κήπου</li><li>Ελάχιστα μπάζα να φύγουν με φορτηγό</li><li>Η στεγάνωση δεν εξαρτάται από σοβά και πλακάκι</li></ul>
  <p><a class="more" href="{compare}">Προκάτ ή μπετόν: η σύγκριση {arrow}</a></p></div>
 <div class="grid-ph grid-2">{m1}{m2}{m3}{m4}</div>
</div></section>
<section class="sec sec-olive"><div class="w">
 <div class="sec-h"><div><p class="eyebrow">Πώς δουλεύουμε</p><h2>Από το πρώτο τηλεφώνημα ως το πρώτο μπάνιο</h2></div><a class="more" href="{process}" style="color:#ffd9cf">Όλα τα στάδια αναλυτικά {arrow}</a></div>
 <ol class="line"><li><b>Γνωριμία</b>Μας στέλνετε φωτογραφίες και τη διεύθυνση.</li><li><b>Αυτοψία</b>Μετράμε, ελέγχουμε έδαφος, πρόσβαση, ρεύμα, νερό.</li><li><b>Προσφορά</b>Γραπτή, με σχέδιο και κάθε εργασία χωριστά.</li><li><b>Κατασκευή</b>Σκάψιμο, τοιχώματα, σωληνώσεις, μεμβράνη.</li><li><b>Παράδοση</b>Γέμισμα, ρυθμίσεις και οδηγίες χρήσης.</li></ol>
</div></section>
<section class="sec"><div class="w split">
 <div>{liner_fig}</div>
 <div><p class="eyebrow">Μεμβράνη Haogenplast</p><h2>Το χρώμα του νερού το διαλέγετε εσείς</h2>
  <p>Κάτω από τον έντονο ήλιο της Αττικής η μεμβράνη αλλάζει εντελώς την εικόνα. Η λευκή βγάζει ανοιχτό τιρκουάζ, η αμμί θυμίζει παραλία, η ανοιχτή γκρι δίνει ένα δροσερό γαλαζοπράσινο και η μαύρη κάνει το νερό καθρέφτη. Φέρνουμε δείγματα στην αυτοψία, για να τα δείτε στο δικό σας φως.</p>
  <p><a class="more" href="{liner}">Σειρές και χρώματα μεμβράνης {arrow}</a></p></div>
</div>
<div class="w" style="margin-top:34px">{sw}</div></section>
{reviews}
<section class="sec"><div class="w split">
 <div class="box"><p class="eyebrow">Πριν ξεκινήσετε</p><h2>Οδηγοί για όποιον σκέφτεται πισίνα στην Αττική</h2>
  <ul class="ok"><li><a href="{permit}">Τι χαρτιά θέλει μια πισίνα έως 50 m²</a></li><li><a href="{budget}">Τι ανεβάζει και τι κατεβάζει το κόστος</a></li><li><a href="{water}">Από πού θα έρθει το νερό του γεμίσματος</a></li><li><a href="{climate}">Πόσους μήνες κολυμπάμε στην Αττική</a></li><li><a href="{equipment}">Τι μπαίνει στο μηχανοστάσιο</a></li><li><a href="{care}">Πόση δουλειά θέλει η συντήρηση</a></li></ul></div>
 <div><p class="eyebrow">Έργα</p><h2>Πισίνες που παραδώσαμε</h2>{gal}<p style="margin-top:18px"><a class="more" href="{erga}">Όλες οι φωτογραφίες {arrow}</a></p></div>
</div></section>
""".format(tel=B.PHONE_TEL, phone=B.PHONE, wa=B.WA, mobile=B.MOBILE, arrow=B.ARROW,
           form=B.lead_form("el", "Κλείστε δωρεάν αυτοψία", wide=True), trust=B.trust("el"), reviews=B.reviews("el"),
           zones=zones(B, "el", ZONES), cards=cards, sw=sw,
           hero=B.pic("pisina-limnos-fotismeni-to-vrady", "el", "(min-width: 1000px) 48vw, 100vw", eager=True, zoom=False),
           hero_cap=B.PHOTOS["pisina-limnos-fotismeni-to-vrady"][0],
           m1=B.fig("galvanismena-toichomata-pisinas", "el", "(min-width: 1000px) 24vw, 50vw", "ph ph-g"),
           m2=B.fig("antiridies-piso-apo-toichoma", "el", "(min-width: 1000px) 24vw, 50vw", "ph ph-g"),
           m3=B.fig("leuki-membrani-etoimi", "el", "(min-width: 1000px) 24vw, 50vw", "ph ph-g"),
           m4=B.fig("tirkouaz-nero-leuki-membrani", "el", "(min-width: 1000px) 24vw, 50vw", "ph ph-g"),
           liner_fig=B.fig("lastixo-gemizei-pisina-mosaiko", "el"),
           gal=B.gallery(["pisina-dipla-se-petra-limnos", "pisina-me-thea-thalassa-apo-taratsa"], "el", "grid-ph grid-2"),
           attica=L("attica"), villa=L("villa"), compare=L("compare"), process=L("process"), liner=L("liner"), erga=L("projects"),
           permit=L("permit"), budget=L("budget"), water=L("water"), climate=L("climate"), equipment=L("equipment"), care=L("care"))


HOME = dict(path="/", title="Πισίνες προκάτ στην Αττική, δωρεάν αυτοψία | Pisina Prokat",
            desc="Πισίνες προκάτ σε όλη την Αττική: βόρεια και νότια προάστια, Μεσόγεια, Σαρωνίδα, Ωρωπός, Σαλαμίνα. Γαλβανισμένος χάλυβας, μεμβράνη Haogenplast.",
            h1="Πισίνες προκάτ στην Αττική", short="Αρχική", hero="pisina-limnos-fotismeni-to-vrady", body=_home, cls="home", form_id="aftopsia-2",
            form_title="Ας ορίσουμε μια μέρα για αυτοψία",
            faq=[("Σε ποιες περιοχές της Αττικής έρχεστε;", "Σε όλη την Αττική: Αθήνα και Πειραιά, βόρεια και νότια προάστια, Μεσόγεια, ανατολικές ακτές, Λαυρεωτική, Ωρωπό, Δυτική Αττική, καθώς και Σαλαμίνα και Αίγινα. Το γραφείο μας είναι στην Καλλιθέα."),
                 ("Πόσο κρατάει η κατασκευή;", "Η δουλειά στο οικόπεδο κρατάει λίγες εβδομάδες, γιατί τα τοιχώματα έρχονται έτοιμα. Πριν από αυτό χρειάζεται ο χρόνος για την έγκριση μικρής κλίμακας. Το χρονοδιάγραμμα γράφεται στην προσφορά."),
                 ("Γιατί δεν έχετε τιμοκατάλογο;", "Επειδή δύο πισίνες με τις ίδιες διαστάσεις μπορεί να κοστίζουν πολύ διαφορετικά: αλλιώς σκάβεται ο βράχος, αλλιώς το χώμα, αλλιώς μπαίνει ένα σκαπτικό σε ανοιχτό οικόπεδο και αλλιώς από ένα στενό πέρασμα. Δίνουμε γραπτή τιμή μόνο αφού δούμε τον χώρο."),
                 ("Τι εγγύηση έχει η πισίνα;", "Η μεμβράνη Haogenplast έχει γραπτή εγγύηση δέκα ετών από τον κατασκευαστή. Ο εξοπλισμός έχει την εγγύηση της μάρκας του και για την κατασκευή απαντάμε εμείς.")],
            faq_title="Ό,τι ρωτάνε πρώτα οι πελάτες μας")


def _projects(p, B):
    groups = [("Τελειωμένες πισίνες", ["pisina-dipla-se-petra-limnos", "pisina-se-gkazon-me-xylo", "xaplostres-se-deck-pisinas",
                                       "skouro-nero-dipla-sto-deck", "anthraki-pisina-skalia-deck", "pisina-me-thea-thalassa-apo-taratsa"]),
              ("Υπερχείλιση, spa, υπερυψωμένες", ["pisina-yperxeilisis-skouri", "pisina-yperxeilisis-me-lofous", "ydromasaz-kato-apo-kalamia-limnos",
                                                   "anyspomeni-pisina-me-pagko", "anyspomeni-pisina-xylo-vrady", "schara-yperxeilisis-leuki-konta"]),
              ("Όταν πέφτει ο ήλιος", ["pisina-limnos-fotismeni-to-vrady", "led-provoleis-pisinas-nychta", "deck-kai-psifida-vradini-ora",
                                       "skouri-pisina-kipos-me-fota"]),
              ("Στη μέση της κατασκευής", ["galvanismena-toichomata-pisinas", "lakkos-pisinas-me-solines", "antiridies-piso-apo-toichoma",
                                           "pato-pisinas-prin-ti-membrani", "goniaka-skalia-prin-tin-membrani", "skeletos-anyspomenis-pisinas",
                                           "kanali-yperxeilisis-apo-lamarina", "skimmer-stin-plevra-tis-pisinas", "xylino-deck-se-exelixi"]),
              ("Μεμβράνη, σκαλιά, στεφάνη", ["gkri-membrani-adeia-pisina", "skalia-me-leuki-membrani", "skalia-apo-akri-se-akri",
                                             "lastixo-gemizei-pisina-mosaiko", "gemisma-pisinas-bez-membrani", "stomio-epistrofis-katharo-nero",
                                             "anoxeidoti-skala-mesa-sto-nero", "leuko-marmaro-gyro-apo-pisina", "xylini-stefani-diafano-nero"])]
    out = """<section class="intro intro-plain"><div class="w intro-in"><div class="intro-t">{crumbs}<p class="eyebrow">Έργα</p><h1>Φωτογραφίες από πισίνες προκάτ που φτιάξαμε</h1>
<p class="lead">Δικές μας φωτογραφίες, από τελειωμένα έργα και από τη μέση της κατασκευής, ώστε να δείτε και τι κρύβεται κάτω από το νερό. Πατήστε μια φωτογραφία για να ανοίξει σε μεγάλο μέγεθος.</p>
<div class="cta"><a class="btn" href="#aftopsia">Θέλω κι εγώ πισίνα{arrow}</a><a class="btn btn-ghost" href="https://wa.me/{wa}">{wai}WhatsApp</a></div></div></div></section>""".format(
        crumbs=B.crumbs(p), wa=B.WA, wai=B.WA_ICON, arrow=B.ARROW)
    for i, (h, names) in enumerate(groups):
        out += '<section class="sec%s"><div class="w"><h2>%s</h2>%s</div></section>' % (" sec-stone" if i % 2 else "", h, B.gallery(names, "el"))
    out += B.trust("el") + B.reviews("el")
    return out


PAGES = {"home": HOME}

PAGES["projects"] = dict(
    slug="erga-pisines", short="Έργα", title="Φωτογραφίες έργων: πισίνες προκάτ | Pisina Prokat - Spartakos",
    desc="Φωτογραφίες από πισίνες προκάτ που κατασκευάσαμε: τελειωμένες πισίνες, υπερχείλιση, spa, νυχτερινός φωτισμός και όλα τα στάδια της κατασκευής.",
    h1="Έργα", hero="deck-kai-psifida-vradini-ora", body=_projects,
    rel=["infinity", "spa", "raised", "attica"])


def _faq(p, B):
    return """<section class="intro intro-plain"><div class="w intro-in"><div class="intro-t">{crumbs}<p class="eyebrow">Ερωτήσεις</p><h1>Ερωτήσεις για πισίνα προκάτ στην Αττική</h1>
<p class="lead">Οι απορίες που ακούμε πιο συχνά, απαντημένες όπως θα τις απαντούσαμε στην αυτοψία. Αν η δική σας λείπει, γράψτε μας στο WhatsApp.</p></div></div></section>""".format(crumbs=B.crumbs(p))


PAGES["faq"] = dict(
    slug="erotiseis", short="Ερωτήσεις", title="Ερωτήσεις για πισίνα προκάτ στην Αττική | Pisina Prokat",
    desc="Απαντήσεις για πισίνα προκάτ στην Αττική: άδεια, δασικοί χάρτες, νερό γεμίσματος, διάρκεια εργασιών, ρεύμα, χειμώνας, εγγύηση και κοστολόγηση.",
    h1="Ερωτήσεις", hero="gemisma-pisinas-bez-membrani", body=_faq, faq_title="Όλες οι ερωτήσεις",
    faq=[("Τι ακριβώς είναι η πισίνα προκάτ;", 'Είναι μόνιμη, χωνευτή πισίνα. Τα τοιχώματά της είναι από γαλβανισμένο χάλυβα, φτιαγμένα στο εργοστάσιο, και η στεγάνωση γίνεται με μεμβράνη PVC. Δεν έχει σχέση με φουσκωτές ή αποσπώμενες πισίνες. Δείτε <a href="/prokat-i-mpeton/">τη σύγκριση με το μπετόν</a>.'),
         ("Θέλει άδεια;", 'Για πισίνα με επιφάνεια νερού έως 50 m² αρκεί συνήθως η έγκριση εργασιών μικρής κλίμακας, που την καταθέτει μηχανικός ηλεκτρονικά. Δείτε <a href="/adeia-mikris-klimakas-pisinas/">τον οδηγό για την άδεια</a>.'),
         ("Το οικόπεδό μου είναι κοντά σε δάσος. Γίνεται;", "Συχνά γίνεται, αλλά ο μηχανικός πρέπει πρώτα να ελέγξει τον δασικό χάρτη και τους όρους δόμησης της περιοχής. Στην Πεντέλη, στον Διόνυσο και στον Βαρνάβα το ζητάμε από την αρχή."),
         ("Τι γίνεται αν βρούμε βράχο;", 'Σπάμε με κρουστικό ή, αν ο βράχος είναι πολύς, σηκώνουμε την πισίνα λίγο πάνω από το έδαφος. Δείτε την <a href="/yperypsomeni-pisina/">υπερυψωμένη πισίνα</a>.'),
         ("Πόσες μέρες θα είναι το συνεργείο στο σπίτι;", 'Λίγες εβδομάδες, ανάλογα με το έδαφος, το μέγεθος και τον εξοπλισμό. Δείτε <a href="/pos-doulevoume/">πώς δουλεύουμε</a>.'),
         ("Από πού γεμίζει η πισίνα;", 'Από το δίκτυο, από γεώτρηση ή με υδροφόρα. Δείτε <a href="/nero-gemismatos-pisinas/">τον οδηγό για το νερό</a>.'),
         ("Θα ανέβει πολύ το ρεύμα;", 'Ο κύριος καταναλωτής είναι η αντλία. Μια αντλία μεταβλητών στροφών που δουλεύει αργά τις περισσότερες ώρες μειώνει πολύ την κατανάλωση. Δείτε <a href="/michanostasio-pisinas/">το μηχανοστάσιο</a>.'),
         ("Πόσους μήνες κολυμπάμε;", 'Χωρίς θέρμανση, από τα τέλη Μαΐου ως τις αρχές Οκτωβρίου στις περισσότερες περιοχές της Αττικής. Με αντλία θερμότητας η σεζόν μεγαλώνει αρκετά. Δείτε <a href="/klima-attikis-sezon-pisinas/">κλίμα και σεζόν</a>.'),
         ("Αδειάζουμε την πισίνα τον χειμώνα;", 'Όχι. Μένει γεμάτη, με κάλυμμα και χαμηλωμένη στάθμη. Δείτε <a href="/syntirisi-pisinas/">τη συντήρηση</a>.'),
         ("Μπορεί να έχει καμπύλες;", "Τα τοιχώματα δίνουν ευθείες γραμμές. Φτιάχνουμε ορθογώνιες πισίνες, σχήμα Γ, πισίνες με εσοχή για σκαλιά ή πάγκο. Η μεμβράνη κόβεται στο ακριβές σχήμα."),
         ("Πώς βγαίνει η τιμή;", 'Με αυτοψία και γραπτή προσφορά, όπου κάθε εργασία φαίνεται χωριστά. Δείτε <a href="/kostos-pisinas-prokat-attiki/">τι καθορίζει το κόστος</a>.'),
         ("Αναλαμβάνετε πισίνα που έφτιαξε άλλος;", 'Ναι, για ανακαίνιση με νέα μεμβράνη, αφού δούμε σε τι κατάσταση είναι. Δείτε <a href="/anakainisi-pisinas-attiki/">την ανακαίνιση</a>.')],
    rel=["permit", "budget", "water", "attica"])


def _contact(p, B):
    return """<section class="intro intro-plain"><div class="w intro-in"><div class="intro-t">{crumbs}<p class="eyebrow">Επικοινωνία</p><h1>Επικοινωνία και αυτοψία στην Αττική</h1>
<p class="lead">Ο πιο γρήγορος δρόμος: στείλτε δύο τρεις φωτογραφίες του σημείου στο WhatsApp ή στο Viber, μαζί με την περιοχή. Συνήθως απαντάμε μέσα στην ίδια μέρα και κανονίζουμε αυτοψία μέσα στην εβδομάδα.</p>
<div class="cta"><a class="btn" href="tel:{tel}">Κλήση {phone}{arrow}</a><a class="btn btn-ghost" href="https://wa.me/{wa}">{wai}WhatsApp {mobile}</a></div></div></div></section>
<section class="sec"><div class="w contact-g">
 <div class="box"><h2>Στοιχεία</h2><p><b>Σταθερό:</b> <a href="tel:{tel}">{phone}</a><br><b>Κινητό, WhatsApp, Viber:</b> <a href="https://wa.me/{wa}">{mobile}</a><br><b>Email:</b> <a href="mailto:{email}">{email}</a><br><b>Ώρες:</b> Δευτέρα έως Σάββατο, 8:00–20:00</p>
 <p><b>Γραφείο:</b> {addr}</p><p>Από την Καλλιθέα φτάνουμε σε κάθε σημείο της Αττικής. Για Σαλαμίνα και Αίγινα κλείνουμε την αυτοψία μαζί με το δρομολόγιο του πλοίου.</p>
 <ul class="chips"><li>Αθήνα</li><li>Πειραιάς</li><li>Βόρεια προάστια</li><li>Νότια προάστια</li><li>Μεσόγεια</li><li>Λαυρεωτική</li><li>Μαραθώνας</li><li>Ωρωπός</li><li>Δυτική Αττική</li><li>Σαλαμίνα</li><li>Αίγινα</li></ul></div>
 <div><iframe class="map" title="Χάρτης: γραφείο στην Καλλιθέα" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=SPARTAKOS%20PISINA%20%CE%9E%CE%B5%CE%BD%CE%BF%CF%86%CF%8E%CE%BD%CF%84%CE%BF%CF%82%20112%20%CE%9A%CE%B1%CE%BB%CE%BB%CE%B9%CE%B8%CE%AD%CE%B1&output=embed"></iframe>
 <p class="small"><a href="{maps}" rel="noopener">Άνοιγμα στο Google Maps</a></p></div>
</div></section>""".format(crumbs=B.crumbs(p), tel=B.PHONE_TEL, phone=B.PHONE, wa=B.WA, wai=B.WA_ICON, mobile=B.MOBILE, email=B.EMAIL,
                           addr=B.ADDR["el"], maps=B.MAPS, arrow=B.ARROW)


PAGES["contact"] = dict(
    slug="epikoinonia", short="Επικοινωνία", title="Επικοινωνία & αυτοψία για πισίνα στην Αττική | Pisina Prokat",
    desc="Τηλέφωνο, WhatsApp, Viber και email για πισίνα προκάτ στην Αττική. Στείλτε φωτογραφίες του χώρου και κλείστε δωρεάν αυτοψία με γραπτή προσφορά.",
    h1="Επικοινωνία", hero="schara-yperxeilisis-leuki-konta", body=_contact)


PAGES["privacy"] = dict(
    slug="aporrito", short="Απόρρητο", title="Απόρρητο και χρήση φωτογραφιών | Pisina Prokat - Spartakos",
    desc="Πώς χρησιμοποιούμε τα στοιχεία που στέλνετε από τη φόρμα αυτοψίας και με ποιους όρους μπορούν να χρησιμοποιηθούν οι φωτογραφίες του ιστότοπου.",
    h1="Απόρρητο", hero="skeletos-anyspomenis-pisinas", no_form=True,
    body="""<section class="intro intro-plain"><div class="w intro-in"><div class="intro-t"><h1>Απόρρητο και φωτογραφίες</h1></div></div></section>
<section class="sec"><div class="w prose">
<h2>Ποιος είναι υπεύθυνος</h2><p>Ο ιστότοπος «Pisina Prokat - Spartakos» ανήκει στην επιχείρηση Πισίνες Σπάρτακος, Ξενοφώντος 112, 176 74 Καλλιθέα, email pisina.gr@gmail.com.</p>
<h2>Τι στοιχεία λαμβάνουμε</h2><p>Μόνο όσα γράφετε στη φόρμα: όνομα, τηλέφωνο, περιοχή, το είδος της πισίνας και ένα προαιρετικό μήνυμα. Τα λαμβάνει με email ο τεχνικός μας, για να σας τηλεφωνήσει. Δεν τα πουλάμε, δεν τα μοιραζόμαστε και δεν τα χρησιμοποιούμε για διαφήμιση.</p>
<p>Ο ιστότοπος δεν έχει cookies παρακολούθησης ούτε διαφημιστικά εργαλεία. Οι γραμματοσειρές φορτώνονται από το Google Fonts και ο χάρτης από το Google Maps, με τους όρους της Google.</p>
<p>Αν θέλετε να διαγραφούν τα στοιχεία σας, στείλτε ένα email στο pisina.gr@gmail.com.</p>
<h2 id="photos">Φωτογραφίες</h2><p>Οι φωτογραφίες έργων ανήκουν στην επιχείρηση Πισίνες Σπάρτακος. Μπορείτε να τις μοιραστείτε με σύνδεσμο προς αυτή τη σελίδα. Για κάθε άλλη χρήση ζητήστε άδεια από τη σελίδα <a href="/epikoinonia/">επικοινωνίας</a>. Όσες γράφουν «φωτογραφία κατασκευαστή» είναι της Haogenplast και δείχνουν σειρές μεμβράνης της.</p>
</div></section>""")

NOT_FOUND = dict(title="Η σελίδα δεν βρέθηκε | Pisina Prokat - Spartakos", desc="Η διεύθυνση που ανοίξατε δεν υπάρχει. Δείτε τις πισίνες προκάτ μας στην Αττική ή κλείστε δωρεάν αυτοψία.",
                 h1="Η σελίδα δεν βρέθηκε", hero="tirkouaz-nero-leuki-membrani",
                 body="""<section class="intro intro-plain"><div class="w intro-in"><div class="intro-t"><h1>Η σελίδα δεν βρέθηκε</h1><p class="lead">Μπορεί να άλλαξε η διεύθυνση. Συνεχίστε από την {{k:home|αρχική}}, δείτε τις {{k:attica|περιοχές της Αττικής}} ή κλείστε αυτοψία παρακάτω.</p></div></div></section>""")

from pages_el2 import PAGES as _P2  # noqa: E402
from pages_el3 import PAGES as _P3  # noqa: E402
from pages_el4 import PAGES as _P4  # noqa: E402
PAGES.update(_P2)
PAGES.update(_P3)
PAGES.update(_P4)
