#!/usr/bin/env python3
"""Dati per i motori di ricerca nei manuali (manuali/*.html): title, canonical, Open Graph, JSON-LD, «Manuali affini».
Nelle figure (manuali/figure/) mette noindex: si leggono dentro i manuali.
È la fonte unica dei title: si cambiano qui (TITOLI), non nelle pagine né nei generatori delle serie.
Si può rilanciare quante volte si vuole. Lo richiamano strumenti/lingue/pagine.py e i generatori delle serie;
da solo:  python3 strumenti/seo_manuali.py
Un manuale nuovo va aggiunto a TITOLI e PUBBLICATI (e ad AFFINI se non ha già link ad altri manuali).
"""
import glob, html, json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://bimnews.github.io/"
M = os.path.join(R, "manuali")
FUORI = {"centrali-nucleari", "centrali-nucleari-animazioni"}   # nascosti: in rilettura
TITOLI = {
 "ifc-da-zero": "File IFC da zero: struttura e sintassi IFC4",
 "libreria-ifc": "Classi IFC 2x3, 4 e 4.3: elenco, PredefinedType e Pset",
 "property-set-ifc-revit": "Property Set IFC in Revit: configurare l'export",
 "georeferenziazione-ifc": "Georeferenziazione IFC: coordinate in Revit, Archicad e Allplan",
 "convertitore-georeferenziazione": "Convertitore di coordinate BIM: Revit, Archicad, Allplan, IFC",
 "dynamo-sostituzione-ifc": "IFC collegato in Revit: sostituirlo con Dynamo",
 "famiglie-revit": "Famiglie Revit: host, vincoli e parametri condivisi",
 "checklist-bim-mep": "Checklist BIM MEP: template Revit e controlli",
 "autocad-2026-xrif-stampa": "AutoCAD 2026: sostituire xrif e stampare i retini",
 "linguaggi-di-programmazione": "Programmazione per il BIM: linguaggi, usi ed esempi",
 "dati-pubblici": "Parametri BIM per committenti pubblici: dizionario, IFC e IDS",
 "progettazione-elettrica-iproject": "Progettazione elettrica con i-project: calcoli e verifiche",
 "antincendio": "Progettazione antincendio: guida alle norme italiane",
 "futuro-edilizia-zen": "Durata delle case in Giappone e in Italia: edilizia Zen",
 "antincendio-mondo-01-esodo": "Vie d'esodo: larghezze e norme antincendio a confronto",
 "antincendio-mondo-02-resistenza": "Resistenza al fuoco REI e compartimentazione: norme",
 "antincendio-mondo-03-estintori": "Estintori: classi di fuoco, tipi e distanze",
 "antincendio-mondo-04-segnali-luci": "Illuminazione di emergenza e segnali ISO 7010",
 "antincendio-mondo-05-stazioni": "Antincendio in metropolitane, stazioni e gallerie",
 "antincendio-mondo-06-impianti": "Sprinkler, naspi e idranti: quando servono e norme",
 "antincendio-mondo-07-protezioni": "Protezione al fuoco dell'acciaio e attraversamenti",
 "termosanitario-01-fabbisogno": "Fabbisogno e carico termico: calcolo per l'impianto",
 "termosanitario-02-linea-d-azione": "Scelta dell'impianto termico: criteri e temperature",
 "termosanitario-03-generazione": "Pompa di calore, caldaia e ibridi: i generatori",
 "termosanitario-04-accumulo": "Accumulo, separatore idraulico e vaso di espansione",
 "termosanitario-05-distribuzione": "Portata, diametri dei tubi e scelta della pompa",
 "termosanitario-06-emissione": "Pavimento radiante, radiatori e ventilconvettori",
 "termosanitario-07-regolazione": "Curva climatica e regolazione del riscaldamento",
 "termosanitario-08-acqua-calda": "Acqua calda sanitaria e Legionella: temperature e ricircolo",
 "termosanitario-09-idrico": "Rete idrica: pressioni, portate e perdite di carico",
 "termosanitario-10-scarichi": "Scarichi UNI EN 12056-2: unità di scarico e portate",
 "termosanitario-11-nel-modello": "Impianti in IFC 4.3: classi, sistemi e Pset MEP",
 "problemi-01-coordinamento": "Coordinamento BIM e interferenze tra discipline",
 "problemi-02-requisiti": "Capitolato informativo: scrivere i requisiti BIM",
 "problemi-03-tempi": "Tempi di progettazione compressi: consegnare con qualità",
 "problemi-04-esistente": "Rilievo e BIM per edifici esistenti: gestire l'incertezza",
 "problemi-05-interoperabilita": "Interoperabilità BIM: perché l'IFC perde dati",
 "problemi-06-acdat": "ACDat (CDE): stati, revisioni e file che fa fede",
 "problemi-07-modelli-vuoti": "Livello di fabbisogno informativo: modelli BIM senza dati",
 "problemi-08-verifiche": "Verifiche normative in BIM: i controlli automatici",
 "problemi-09-costi": "BIM 5D: computo metrico e costi dal modello",
 "problemi-10-sicurezza": "BIM e sicurezza in cantiere: PSC e modello",
 "problemi-11-cantiere-gestione": "As-built e gestione dell'opera: i dati BIM a fine lavori",
 "problemi-12-ruoli": "Ruoli BIM: BIM Manager, Coordinator e UNI 11337-7",
}
# data di prima pubblicazione (primo commit della pagina)
PUBBLICATI = {k: d for d, ks in {
 "2026-11-11": "property-set-ifc-revit dynamo-sostituzione-ifc autocad-2026-xrif-stampa linguaggi-di-programmazione progettazione-elettrica-iproject",
 "2026-11-18": "georeferenziazione-ifc convertitore-georeferenziazione",
 "2026-11-19": "ifc-da-zero libreria-ifc",
 "2026-11-20": "famiglie-revit checklist-bim-mep dati-pubblici antincendio",
 "2026-11-22": "termosanitario-01-fabbisogno termosanitario-02-linea-d-azione termosanitario-03-generazione termosanitario-04-accumulo termosanitario-05-distribuzione termosanitario-06-emissione termosanitario-07-regolazione termosanitario-08-acqua-calda termosanitario-09-idrico termosanitario-10-scarichi termosanitario-11-nel-modello",
 "2026-12-02": "antincendio-mondo-01-esodo antincendio-mondo-02-resistenza antincendio-mondo-03-estintori antincendio-mondo-04-segnali-luci antincendio-mondo-05-stazioni antincendio-mondo-06-impianti antincendio-mondo-07-protezioni",
 "2026-12-06": "futuro-edilizia-zen",
 "2026-12-07": "problemi-01-coordinamento problemi-02-requisiti problemi-03-tempi problemi-04-esistente problemi-05-interoperabilita problemi-06-acdat problemi-07-modelli-vuoti problemi-08-verifiche problemi-09-costi problemi-10-sicurezza problemi-11-cantiere-gestione problemi-12-ruoli",
}.items() for k in ks.split()}
# manuali che non rimandano ad altri manuali, o quasi: il testo del link è l'h1 della pagina di arrivo
AFFINI = {
 "ifc-da-zero": ["libreria-ifc", "georeferenziazione-ifc", "property-set-ifc-revit"],
 "libreria-ifc": ["ifc-da-zero", "property-set-ifc-revit", "termosanitario-11-nel-modello"],
 "property-set-ifc-revit": ["libreria-ifc", "dati-pubblici", "famiglie-revit"],
 "georeferenziazione-ifc": ["convertitore-georeferenziazione", "ifc-da-zero", "problemi-01-coordinamento"],
 "dynamo-sostituzione-ifc": ["famiglie-revit", "linguaggi-di-programmazione", "problemi-05-interoperabilita"],
 "famiglie-revit": ["property-set-ifc-revit", "checklist-bim-mep", "dynamo-sostituzione-ifc"],
 "checklist-bim-mep": ["famiglie-revit", "progettazione-elettrica-iproject", "termosanitario-01-fabbisogno"],
 "autocad-2026-xrif-stampa": ["linguaggi-di-programmazione", "dynamo-sostituzione-ifc"],
 "linguaggi-di-programmazione": ["dynamo-sostituzione-ifc", "ifc-da-zero", "autocad-2026-xrif-stampa"],
 "dati-pubblici": ["problemi-02-requisiti", "property-set-ifc-revit", "libreria-ifc"],
 "progettazione-elettrica-iproject": ["checklist-bim-mep", "antincendio-mondo-04-segnali-luci"],
 "antincendio": ["antincendio-mondo-01-esodo", "antincendio-mondo-02-resistenza", "problemi-08-verifiche"],
 "futuro-edilizia-zen": ["problemi-04-esistente", "problemi-11-cantiere-gestione"],
 "termosanitario-11-nel-modello": ["libreria-ifc", "property-set-ifc-revit", "checklist-bim-mep"],
}
e = lambda s: html.escape(s, quote=False)
leggi = lambda f: open(f, encoding="utf-8").read()


def scrivi(f, s, prima):
    if s != prima: open(f, "w", encoding="utf-8").write(s)
    return s != prima


def h1(k):
    x = re.search(r"<h1[^>]*>(.*?)</h1>", leggi(os.path.join(M, k + ".html")), re.S)[1]
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x)).strip())


def manuale(k):
    f = os.path.join(M, k + ".html"); s = prima = leggi(f)
    s = re.sub(r"<!-- seo:inizio -->.*?<!-- seo:fine -->\n?", "", s, flags=re.S)
    s = re.sub(r"<title>.*?</title>\n?", lambda _: "<title>%s | BIM News</title>\n<!-- seo:inizio -->%s<!-- seo:fine -->\n" % (e(TITOLI[k]), testa(k, s)), s, count=1, flags=re.S)
    s = re.sub(r"<!-- affini:inizio -->.*?<!-- affini:fine -->\n?", "", s, flags=re.S)
    if k in AFFINI:
        b = '<!-- affini:inizio --><nav class="box noprint" aria-label="Manuali affini"><b>Manuali affini</b><ul>%s</ul></nav><!-- affini:fine -->\n' % "".join('<li><a href="%s.html">%s</a></li>' % (x, e(h1(x))) for x in AFFINI[k])
        i = s.rindex('<p class="foot">'); i = s.rindex("\n", 0, i) + 1
        s = s[:i] + b + s[i:]
    return scrivi(f, s, prima)


def testa(k, s):
    u = "%smanuali/%s.html" % (SITE, k)
    des = html.unescape(re.search(r'<meta name="description" content="([^"]*)">', s)[1])
    q = lambda x: html.escape(x, quote=True)
    m = [("og:type", "article"), ("og:site_name", "BIM News"), ("og:locale", "it_IT"), ("og:title", TITOLI[k]), ("og:description", des), ("og:url", u), ("og:image", SITE + "assets/og.jpg")]
    # niente «author»: molti testi sono scritti con Claude; Marco è il curatore, quindi «editor»
    ld = {"@context": "https://schema.org", "@type": "WebApplication" if k == "convertitore-georeferenziazione" else "Article"}
    if ld["@type"] == "Article":
        ld.update(headline=h1(k), description=des, inLanguage="it", datePublished=PUBBLICATI[k], mainEntityOfPage=u, image=SITE + "assets/og.jpg",
                  editor={"@type": "Person", "name": "Marco Scigliuolo", "url": SITE + "#chi-sono"}, isPartOf={"@type": "WebSite", "name": "BIM News", "url": SITE})
    else:
        ld.update(name=h1(k), description=des, inLanguage="it", url=u, applicationCategory="UtilitiesApplication", operatingSystem="Web", isAccessibleForFree=True)
    return ('<link rel="canonical" href="%s">' % u + "".join('<meta property="%s" content="%s">' % (a, q(b)) for a, b in m)
            + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>")


def main():
    n = 0
    ks = {os.path.basename(f)[:-5] for f in glob.glob(M + "/*.html")} - FUORI
    if ks != set(TITOLI): raise SystemExit("TITOLI da aggiornare in seo_manuali.py: %s" % sorted(ks ^ set(TITOLI)))
    for k in TITOLI: n += manuale(k)
    for f in glob.glob(M + "/figure/*.html"):
        s = leggi(f)
        if 'name="robots"' not in s: n += scrivi(f, s.replace("<title>", '<meta name="robots" content="noindex"><title>', 1), s)
    print("manuali: %d pagine, %d file aggiornati" % (len(ks), n))


if __name__ == "__main__":
    main()
