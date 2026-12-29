#!/usr/bin/env python3
"""Pagine statiche delle notizie, solo in italiano, da assets/notizie.json:
  notizie/index.html                        indice
  notizie/2026-gennaio-marzo/ … 2026-ottobre/  periodi con poche notizie (GRUPPI)
  notizie/AAAA-MM-GG/                       una pagina per settimana (lunedì), dal 2 novembre 2026 in poi
Il testo è già nell'HTML: si legge senza JavaScript. Non modificare a mano i file generati.
Lo richiama strumenti/lingue/pagine.py; da solo:  python3 strumenti/pagine_notizie.py
"""
import collections, html, json, os, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://bimnews.github.io/"
OUT = os.path.join(R, "notizie")
DA = "2026-01-01"          # prima data pubblicata qui; le notizie più vecchie restano nell'archivio interattivo
SETT = "2026-11-02"        # dalla settimana di questo lunedì, una pagina per settimana
GRUPPI = [("2026-gennaio-marzo", "gennaio–marzo 2026", "2026-03"), ("2026-aprile-giugno", "aprile–giugno 2026", "2026-06"),
          ("2026-luglio-settembre", "luglio–settembre 2026", "2026-09"), ("2026-ottobre", "ottobre 2026", "2026-12")]
MESI = "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split()
e = lambda s: html.escape(str(s), quote=True)
num = lambda n: "%d %s" % (n, "notizia" if n == 1 else "notizie")


def data(d):
    a, m, g = d.split("-")
    return "%d %s %s" % (int(g), MESI[int(m) - 1], a)


def settimana(w):
    a, b = w["from"].split("-"), w["to"].split("-")
    s = str(int(a[2]))
    if a[1] != b[1]: s += " " + MESI[int(a[1]) - 1]
    if a[0] != b[0]: s += " " + a[0]
    return "%s–%d %s %s" % (s, int(b[2]), MESI[int(b[1]) - 1], b[0])


def taglia(s, n):
    return s if len(s) <= n else s[:n - 1].rsplit(" ", 1)[0].rstrip(" ,;:.–") + "…"


def testa(titolo, desc, url, css, stile):
    return f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titolo)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="BIM News">
<meta property="og:locale" content="it_IT">
<meta property="og:title" content="{e(titolo.replace(' | BIM News', ''))}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/og.jpg">
<link rel="stylesheet" href="{css}manuali/manuale.css">
<script>try{{var t=localStorage.getItem("tema-2026");if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<style>
.cover{{grid-template-columns:minmax(0,1fr)}}
.nz{{margin-top:2.2rem;scroll-margin-top:4.5rem}}.nz h2{{margin:.3rem 0 .5rem;font-size:1.45rem;line-height:1.25}}.nz .meta{{margin-top:0}}
.nz .memo{{font-size:.94rem;color:var(--muted)}}.nz .fonti{{font-size:.94rem}}
.pn{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:.6rem 1.5rem;margin-top:2.6rem;padding-top:1rem;border-top:1px solid var(--line)}}
.per{{margin-top:2rem}}.per h2{{font-size:1.3rem;margin:0 0 .4rem}}{stile}
@media (max-width:980px){{.toc{{display:none}}}}
</style>
</head>
"""


def pagina(p, prev, nxt):
    url = SITE + "notizie/" + p["slug"] + "/"
    arts = p["arts"]
    paesi = [n for n, _ in collections.Counter(a["n"] for a in arts if a["n"] and a["n"] != "Globale").most_common()]
    t = "Notizie BIM %s" % p["nome"]
    if paesi:
        for k in (3, 2, 1):
            x = t + ": " + ", ".join(paesi[:k])
            if len(x) <= 62: t = x; break
    desc = taglia("%s sul BIM, %s. %s" % (num(len(arts)).capitalize(), p["nome"], "; ".join(a["t"] for a in arts)), 158)
    o = [testa(t + " | BIM News", desc, url, "../../", "")]
    o.append('<body>\n<div class="topbar"><div class="in"><a class="back" href="../">← Tutte le notizie</a><span class="sp"></span><a class="btn ghost" href="/">BIM News · Home</a></div></div>\n<div class="layout">\n<nav class="toc" aria-label="Notizie in questa pagina"><b>In questa pagina</b><ol>')
    o += ['<li><a href="#%s">%s</a></li>' % (a["id"], e(a["t"])) for a in arts]
    o.append('</ol></nav>\n<main>\n<header class="cover"><div><div class="kick">Rassegna · il BIM nel mondo</div>\n<h1>Notizie BIM, %s</h1>\n<p>%s dal mondo, ognuna con una sintesi in italiano e il link alla fonte.</p></div></header>' % (e(p["nome"]), num(len(arts)).capitalize()))
    for a in arts:
        o.append('<article class="nz" id="%s">\n<div class="meta"><span class="pill">%s</span><time class="pill" datetime="%s">%s</time>%s%s</div>\n<h2>%s</h2>\n<p>%s</p>' % (
            a["id"], e(a["p"]), a["d"], data(a["d"]), '<span class="pill">Fonte indiretta</span>' if a.get("fi") else "",
            "".join('<span class="pill">%s</span>' % e(x) for x in a["tags"]), e(a["t"]), e(a["x"])))
        if a.get("m"): o.append('<p class="memo"><b>Memo.</b> %s</p>' % e(a["m"]))
        o.append('<p class="fonti"><b>%s:</b> %s</p>\n</article>' % ("Fonte" if len(a["src"]) == 1 else "Fonti", " · ".join('<a href="%s" rel="noopener">%s</a>' % (e(u), e(n)) for n, u in a["src"])))
    o.append('<nav class="pn" aria-label="Altre notizie">')
    o.append('<a rel="prev" href="../%s/">← %s</a>' % (prev["slug"], e(prev["nome"])) if prev else "<span></span>")
    o.append('<a href="/#%s">Apri nella rassegna con mappa e filtri</a>' % ("settimana-" + p["slug"] if p["sett"] else "bim-news"))
    o.append('<a rel="next" href="../%s/">%s →</a>' % (nxt["slug"], e(nxt["nome"])) if nxt else "<span></span>")
    o.append('</nav>\n<p class="foot">Sintesi scritte da noi a partire dalle fonti indicate. Per il testo completo, apri la fonte. BIM News è a cura di <a href="/#chi-sono">Marco Scigliuolo</a>.</p>\n</main>\n</div>\n</body>\n</html>\n')
    return "\n".join(o)


def indice(pp):
    n = sum(len(p["arts"]) for p in pp)
    anni = sorted({a["d"][:4] for p in pp for a in p["arts"]})
    nome = anni[0] if len(anni) == 1 else anni[0] + "–" + anni[-1]
    desc = "Archivio delle notizie sul BIM dal mondo, %s: %s con sintesi in italiano e link alla fonte, settimana per settimana." % (nome, num(n))
    o = [testa("Notizie BIM dal mondo %s: archivio per settimana | BIM News" % nome, desc, SITE + "notizie/", "../", ".layout{grid-template-columns:minmax(0,1fr);max-width:60rem}")]
    o.append('<body>\n<div class="topbar"><div class="in"><a class="back" href="/">← BIM News · Home</a></div></div>\n<div class="layout">\n<main>\n<header class="cover"><div><div class="kick">Rassegna · il BIM nel mondo</div>\n<h1>Notizie BIM dal mondo, %s</h1>\n<p>%s, ognuna con una sintesi in italiano e il link alla fonte. Le notizie dal 1992 in poi sono nella <a href="/#bim-news">rassegna con mappa e filtri</a>.</p></div></header>' % (nome, num(n).capitalize()))
    for p in reversed(pp):
        o.append('<section class="per">\n<h2><a href="%s/">Notizie BIM, %s</a></h2>\n<ul>' % (p["slug"], e(p["nome"])))
        o += ['<li><a href="%s/#%s">%s</a></li>' % (p["slug"], a["id"], e(a["t"])) for a in p["arts"]]
        o.append("</ul>\n</section>")
    o.append('<p class="foot">BIM News è a cura di <a href="/#chi-sono">Marco Scigliuolo</a>.</p>\n</main>\n</div>\n</body>\n</html>\n')
    return "\n".join(o)


def periodi():
    d = json.load(open(os.path.join(R, "assets", "notizie.json"), encoding="utf-8"))
    g = collections.defaultdict(list)
    for a in d["arts"]:
        if a["w"] >= SETT: g[a["w"]].append(a)
        elif a["d"] >= DA: g[next(s for s, _, m in GRUPPI if a["d"][:7] <= m)].append(a)
    nomi = {s: n for s, n, _ in GRUPPI}
    ordine = [s for s, _, _ in GRUPPI if s in g] + sorted(k for k in g if k not in nomi)
    return [{"slug": k, "nome": nomi.get(k) or settimana(d["weeks"][k]), "sett": k not in nomi, "arts": sorted(g[k], key=lambda a: a["d"])} for k in ordine]


def main():
    pp = periodi()
    buoni = {p["slug"] for p in pp}
    os.makedirs(OUT, exist_ok=True)
    for x in os.listdir(OUT):
        if os.path.isdir(os.path.join(OUT, x)) and x not in buoni: shutil.rmtree(os.path.join(OUT, x))
    for i, p in enumerate(pp):
        os.makedirs(os.path.join(OUT, p["slug"]), exist_ok=True)
        open(os.path.join(OUT, p["slug"], "index.html"), "w", encoding="utf-8").write(pagina(p, pp[i - 1] if i else None, pp[i + 1] if i + 1 < len(pp) else None))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(indice(pp))
    print("notizie: indice e %d pagine, %d notizie" % (len(pp), sum(len(p["arts"]) for p in pp)))
    return pp


if __name__ == "__main__":
    main()
