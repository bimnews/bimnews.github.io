"""sitemap.xml: home e versioni in lingua (con le alternative), notizie, manuali, privacy.
lastmod cambia solo quando cambia il contenuto: di ogni pagina si conserva un'impronta in strumenti/sitemap-stato.json
(fuori dall'impronta: numero di revisione, dati per i motori di ricerca, link alla settimana prima e dopo).
Restano fuori le pagine con noindex. Lo richiama strumenti/lingue/pagine.py, per ultimo.
"""
import datetime, glob, hashlib, json, os, re, zoneinfo
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://bimnews.github.io/"
STATO = os.path.join(R, "strumenti", "sitemap-stato.json")
VIA = [r"<!-- (hreflang|social|seo):inizio -->.*?<!-- \1:fine -->\n?", r'<meta name="revisione"[^>]*>', r'<meta property="og:[^>]*>\n?', r'<nav class="pn".*?</nav>']


def main(L, HL, url):
    leggi = lambda f: open(os.path.join(R, f), encoding="utf-8").read()
    oggi = datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Rome")).date().isoformat()
    vecchio = json.load(open(STATO, encoding="utf-8")) if os.path.exists(STATO) else {}
    pag = [(url(l), "index.html" if l == "it" else l + "/index.html", True) for l in L]
    sett = sorted(os.path.dirname(f) for f in glob.glob("notizie/*/index.html", root_dir=R))
    ordine = [s for s in sett if s[-10:-6].isdigit() and s[-3] == "-"]
    pag += [(SITE + "notizie/", "notizie/index.html", False)] + [(SITE + s + "/", s + "/index.html", False) for s in sorted(ordine, reverse=True) + [s for s in sett if s not in ordine]]
    pag += [(SITE + f, f, False) for f in sorted(glob.glob("manuali/*.html", root_dir=R)) + ["privacy.html"]]
    notizie = leggi("assets/notizie.json")
    alt = "".join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (HL.get(l, l), url(l)) for l in L) + '<xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % url("en")
    stato, righe, nuove = {}, [], 0
    for u, f, home in pag:
        t = leggi(f)
        if 'name="robots" content="noindex"' in t: continue
        for v in VIA: t = re.sub(v, "", t, flags=re.S)
        h = hashlib.sha256((t + (notizie if home else "")).encode()).hexdigest()[:16]
        v = vecchio.get(u)
        d = v["d"] if v and v["h"] == h else oggi
        nuove += d == oggi and not (v and v["h"] == h)
        stato[u] = {"h": h, "d": d}
        righe.append("  <url><loc>%s</loc><lastmod>%s</lastmod>%s</url>" % (u, d, alt if home else ""))
    open(os.path.join(R, "sitemap.xml"), "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(righe) + "\n</urlset>\n")
    json.dump(stato, open(STATO, "w", encoding="utf-8"), indent=0, sort_keys=True)
    print("sitemap: %d indirizzi, %d con contenuto nuovo" % (len(righe), nuove))
