// Worker "pisina-attiki": since 2026-12-26 this site is merged into the main site spartakos-pisina.com.
// The owner chose one strong site instead of several similar ones (Google treats a group of near-identical
// sites with the same phone and address as a doorway network). Every request gets a permanent 301
// to the closest page of the main site, so links and Google signals move there.
// The old pages stay in site/ and in git history; to undo, restore worker.js from git.

const MAIN = "https://spartakos-pisina.com";

// old path on this site -> page of spartakos-pisina.com
const TARGET = {
  "/": "/pisines-prokat-attiki/",
  "/adeia-mikris-klimakas-pisinas/": "/egkrisi-mikris-klimakas-pisina/",
  "/anakainisi-pisinas-attiki/": "/anakainisi-pisinas-prokat/",
  "/aporrito/": "/privacy-policy/",
  "/en/": "/en/pisines-prokat-attiki/",
  "/en/attica-climate-pool-season/": "/en/pote-na-kataskevasete-pisina/",
  "/en/contact/": "/en/contacts/",
  "/en/family-pool-shallow-end/": "/en/oikogeneiaki-pisina/",
  "/en/faq/": "/en/syxnes-erotiseis/",
  "/en/filling-a-pool-water/": "/en/gemisma-pisinas/",
  "/en/how-we-work/": "/en/kataskevi-pisinas-prokat-vimata/",
  "/en/infinity-overflow-pool/": "/en/pisines-me-kanali-ypercheilisis/",
  "/en/our-pools/": "/en/ta-erga-mas/",
  "/en/pool-for-villa-airbnb/": "/en/pisina-gia-vila/",
  "/en/pool-maintenance/": "/en/syntirisi-pisinas/",
  "/en/pool-membrane-colours/": "/en/chromata-liner-pisinas/",
  "/en/pool-on-sloping-plot/": "/en/pisina-se-epiklines-oikopedo/",
  "/en/pool-permit-small-scale-works/": "/en/egkrisi-mikris-klimakas-pisina/",
  "/en/pool-plant-room/": "/en/michanostasio-pisinas/",
  "/en/pool-renovation-attica/": "/en/anakainisi-pisinas-prokat/",
  "/en/prefab-pool-athens-piraeus/": "/en/pisina-prokat-peiraias/",
  "/en/prefab-pool-cost-factors/": "/en/kostos-pisinas/",
  "/en/prefab-pool-glyfada-voula-varkiza/": "/en/pisina-prokat-glyfada/",
  "/en/prefab-pool-mesogeia/": "/en/pisina-prokat-pallini-gerakas/",
  "/en/prefab-pool-northern-suburbs-athens/": "/en/pisina-prokat-kifisia/",
  "/en/prefab-pool-oropos-kapandriti/": "/en/pisina-prokat-oropos/",
  "/en/prefab-pool-penteli-melissia/": "/en/pisina-prokat-penteli-melissia/",
  "/en/prefab-pool-rafina-marathon/": "/en/pisina-prokat-rafina-pikermi/",
  "/en/prefab-pool-salamina-aegina/": "/en/pisina-prokat-salamina/",
  "/en/prefab-pool-saronida-lavreotiki/": "/en/pisina-prokat-lagonisi-saronida/",
  "/en/prefab-pool-west-attica/": "/en/pisina-prokat-megara-kineta/",
  "/en/prefab-pools-attica/": "/en/pisines-prokat-attiki/",
  "/en/prefab-vs-concrete-pool/": "/en/typoi-pisinas-kataskevi/",
  "/en/privacy/": "/en/privacy-policy/",
  "/en/raised-pool/": "/en/yperypsomeni-pisina-prokat/",
  "/en/rectangular-garden-pool/": "/en/pisines-prokat/",
  "/en/rooftop-pool/": "/en/pisina-se-polykatoikia/",
  "/en/small-courtyard-pool/": "/en/mikri-pisina-avli/",
  "/en/spa-pool-hydromassage/": "/en/mini-pisina/",
  "/epikoinonia/": "/contacts/",
  "/erga-pisines/": "/ta-erga-mas/",
  "/erga/": "/ta-erga-mas/",
  "/erotiseis/": "/syxnes-erotiseis/",
  "/klima-attikis-sezon-pisinas/": "/pote-na-kataskevasete-pisina/",
  "/kostos-pisinas-prokat-attiki/": "/kostos-pisinas/",
  "/membrani-pisinas-chromata/": "/chromata-liner-pisinas/",
  "/michanostasio-pisinas/": "/michanostasio-pisinas/",
  "/nero-gemismatos-pisinas/": "/gemisma-pisinas/",
  "/oikogeneiaki-pisina-me-richo/": "/oikogeneiaki-pisina/",
  "/orthogonia-pisina-kipou/": "/pisines-prokat/",
  "/pisina-gia-vila-airbnb/": "/pisina-gia-vila/",
  "/pisina-prokat-athina-peiraias/": "/pisina-prokat-peiraias/",
  "/pisina-prokat-attiki/": "/pisines-prokat-attiki/",
  "/pisina-prokat-dytiki-attiki/": "/pisina-prokat-megara-kineta/",
  "/pisina-prokat-glyfada-voula-varkiza/": "/pisina-prokat-glyfada/",
  "/pisina-prokat-mesogeia/": "/pisina-prokat-pallini-gerakas/",
  "/pisina-prokat-oropos-kapandriti/": "/pisina-prokat-oropos/",
  "/pisina-prokat-penteli-melissia/": "/pisina-prokat-penteli-melissia/",
  "/pisina-prokat-rafina-marathonas/": "/pisina-prokat-rafina-pikermi/",
  "/pisina-prokat-salamina-aigina/": "/pisina-prokat-salamina/",
  "/pisina-prokat-saronida-lavreotiki/": "/pisina-prokat-lagonisi-saronida/",
  "/pisina-prokat-voreia-proastia/": "/pisina-prokat-kifisia/",
  "/pisina-se-mikri-avli/": "/mikri-pisina-avli/",
  "/pisina-se-oikopedo-me-klisi/": "/pisina-se-epiklines-oikopedo/",
  "/pisina-se-taratsa/": "/pisina-se-polykatoikia/",
  "/pisina-yperxeilisis/": "/pisines-me-kanali-ypercheilisis/",
  "/pos-doulevoume/": "/kataskevi-pisinas-prokat-vimata/",
  "/prokat-i-mpeton/": "/typoi-pisinas-kataskevi/",
  "/spa-pisina-ydromasaz/": "/mini-pisina/",
  "/syntirisi-pisinas/": "/syntirisi-pisinas/",
  "/yperypsomeni-pisina/": "/yperypsomeni-pisina-prokat/"
};

export default {
  async fetch(request) {
    const url = new URL(request.url);
    let path = url.pathname;
    if (!path.endsWith("/") && !/\.[a-z0-9]+$/i.test(path)) path += "/";
    const target = TARGET[path] || (path === "/robots.txt" ? path : /^\/sitemap.*\.xml$/.test(path) ? "/sitemap.xml"
      : path === "/en" || path.startsWith("/en/") ? "/en/" : "/");
    return new Response(null, { status: 301, headers: { Location: MAIN + target, "Cache-Control": "public, max-age=86400" } });
  },
};
