#!/usr/bin/env python3
"""Pagine separate per lingua (/en/, /fr/ … /ko/) con hreflang, generate da index.html.

Ogni pagina è una copia di index.html con: lang, titolo e descrizione nella lingua, window.PAGE_LANG (il motore
delle traduzioni parte subito in quella lingua), percorsi resi assoluti (/assets/…), link canonical e hreflang.
In index.html (italiano) aggiunge gli stessi hreflang tra i marcatori <!-- hreflang:inizio --> e <!-- hreflang:fine -->,
più Open Graph e JSON-LD tra <!-- social:inizio --> e <!-- social:fine -->.
Poi strumenti/lingue/pretraduci.js scrive le traduzioni nell'HTML (testo leggibile senza JavaScript).
Alla fine richiama strumenti/pagine_notizie.py (pagine statiche in /notizie/) e strumenti/seo_manuali.py (title e canonical dei manuali)
e strumenti/sitemap.py (sitemap.xml, con lastmod che cambia solo se cambia il contenuto).
Da rilanciare DOPO OGNI modifica di index.html o di assets/notizie.json:  python3 strumenti/lingue/pagine.py
"""
import html, json, os, re, subprocess, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
SITE = "https://bimnews.github.io/"
L = ["it", "en", "fr", "de", "es", "pt", "ru", "ar", "zh", "ja", "ko"]
HL = {"zh": "zh-Hans"}
TIT = {
 "it": "BIM News · Un sito a cura di Marco Scigliuolo",
 "en": "BIM News · A site curated by Marco Scigliuolo",
 "fr": "BIM News · Un site de Marco Scigliuolo",
 "de": "BIM News · Eine Website von Marco Scigliuolo",
 "es": "BIM News · Un sitio a cargo de Marco Scigliuolo",
 "pt": "BIM News · Um site com curadoria de Marco Scigliuolo",
 "ru": "BIM News · Сайт Марко Шильуоло",
 "ar": "BIM News · موقع يشرف عليه ماركو شيليولو",
 "zh": "BIM News · Marco Scigliuolo 主编的网站",
 "ja": "BIM News · Marco Scigliuolo が編集するサイト",
 "ko": "BIM News · Marco Scigliuolo가 운영하는 사이트",
}
DES = {
 "en": "BIM News: BIM news from all over the world, every week, with summaries and links to the sources. Map, filters, monthly archive, BIM in brief and the timeline of standards. Curated by Marco Scigliuolo.",
 "fr": "BIM News : l'actualité du BIM dans le monde entier, chaque semaine, avec des résumés et les liens vers les sources. Carte, filtres, archives par mois, le BIM en bref et la chronologie des normes. Par Marco Scigliuolo.",
 "de": "BIM News: BIM-Nachrichten aus der ganzen Welt, jede Woche, mit Zusammenfassungen und Links zu den Quellen. Karte, Filter, Monatsarchiv, BIM kurz erklärt und die Zeitleiste der Normen. Von Marco Scigliuolo.",
 "es": "BIM News: las novedades del BIM de todo el mundo, cada semana, con resúmenes y enlaces a las fuentes. Mapa, filtros, archivo por mes, el BIM en breve y la cronología de las normas. A cargo de Marco Scigliuolo.",
 "pt": "BIM News: as novidades do BIM de todo o mundo, todas as semanas, com resumos e links para as fontes. Mapa, filtros, arquivo por mês, o BIM em resumo e a linha do tempo das normas. Por Marco Scigliuolo.",
 "ru": "BIM News: новости BIM со всего мира, каждую неделю, с кратким изложением и ссылками на источники. Карта, фильтры, архив по месяцам, коротко о BIM и хронология стандартов. Автор — Марко Шильуоло.",
 "ar": "BIM News: أخبار نمذجة معلومات البناء (BIM) من جميع أنحاء العالم، كل أسبوع، مع ملخصات وروابط إلى المصادر. خريطة ومرشحات وأرشيف شهري ونبذة عن BIM والجدول الزمني للمعايير. بإشراف ماركو شيليولو.",
 "zh": "BIM News：来自世界各地的 BIM 新闻，每周更新，附摘要和来源链接。地图、筛选、按月归档、BIM 简介和标准时间线。由 Marco Scigliuolo 主编。",
 "ja": "BIM News：世界各地の、毎週のBIMニュースを要約と出典リンク付きで。地図、フィルター、月別アーカイブ、BIMの概要、規格の年表。編集：Marco Scigliuolo。",
 "ko": "BIM News: 전 세계의 BIM 소식을 매주 요약과 출처 링크와 함께 전합니다. 지도, 필터, 월별 보관함, BIM 개요와 표준 연표. Marco Scigliuolo 운영.",
}


def url(l):
    return SITE if l == "it" else SITE + l + "/"


def tags(self_l):
    out = ['<link rel="canonical" href="%s">' % url(self_l)]
    for l in L:
        out.append('<link rel="alternate" hreflang="%s" href="%s">' % (HL.get(l, l), url(l)))
    out.append('<link rel="alternate" hreflang="x-default" href="%s">' % url("en"))
    return "<!-- hreflang:inizio -->" + "".join(out) + "<!-- hreflang:fine -->"


# Open Graph e JSON-LD: solo dati già presenti nel sito
OGL = {"it": "it_IT", "en": "en_US", "fr": "fr_FR", "de": "de_DE", "es": "es_ES", "pt": "pt_PT", "ru": "ru_RU", "ar": "ar_AR", "zh": "zh_CN", "ja": "ja_JP", "ko": "ko_KR"}
PERSONA = {"@type": "Person", "@id": SITE + "#marco-scigliuolo", "name": "Marco Scigliuolo", "jobTitle": "Ingegnere civile", "url": SITE + "#chi-sono", "sameAs": ["https://www.linkedin.com/in/marco-scigliuolo/"]}
SITO = {"@type": "WebSite", "@id": SITE + "#sito", "name": "BIM News", "url": SITE, "inLanguage": [HL.get(l, l) for l in L], "editor": {"@id": PERSONA["@id"]}}


def social(l, des):
    e = lambda s: html.escape(s, quote=True)
    m = [("og:type", "website"), ("og:site_name", "BIM News"), ("og:locale", OGL[l]), ("og:title", TIT[l]), ("og:description", html.unescape(des)), ("og:url", url(l)),
         ("og:image", SITE + "assets/og.jpg"), ("og:image:width", "1200"), ("og:image:height", "630")]
    ld = json.dumps({"@context": "https://schema.org", "@graph": [dict(SITO, description=html.unescape(des)), PERSONA]}, ensure_ascii=False, separators=(",", ":"))
    return "<!-- social:inizio -->" + "".join('<meta property="%s" content="%s">' % (k, e(v)) for k, v in m) + '<meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">' + ld + "</script><!-- social:fine -->"


def main():
    p = os.path.join(R, "index.html")
    h = open(p, encoding="utf-8").read()
    h = re.sub(r"<!-- hreflang:inizio -->.*?<!-- hreflang:fine -->\n?", "", h, flags=re.S)
    h = re.sub(r"<!-- social:inizio -->.*?<!-- social:fine -->\n?", "", h, flags=re.S)
    des = re.search(r'<meta name="description" content="([^"]*)">', h)[1]
    h = h.replace("</title>", "</title>\n" + tags("it") + "\n" + social("it", des), 1)
    open(p, "w", encoding="utf-8").write(h)
    for l in L[1:]:
        x = h.replace(tags("it"), tags(l)).replace(social("it", des), social(l, DES[l]))
        x = x.replace('<html lang="it">', '<html lang="%s">' % HL.get(l, l), 1)
        x = re.sub(r"<title>.*?</title>", "<title>%s</title>" % TIT[l], x, count=1, flags=re.S)
        x = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % DES[l], x, count=1)
        x = x.replace("<head>", '<head>\n<script>window.PAGE_LANG="%s"</script>' % l, 1)
        x = re.sub(r"""(["'(])(assets|manuali|fonts)/""", r"\1/\2/", x)
        x = re.sub(r"""(["'(])privacy\.html""", r"\1/privacy.html", x)
        os.makedirs(os.path.join(R, l), exist_ok=True)
        open(os.path.join(R, l, "index.html"), "w", encoding="utf-8").write(x)
    # traduzioni scritte direttamente nell'HTML: se fallisce, lo script si ferma qui
    subprocess.run(["node", os.path.join(R, "strumenti", "lingue", "pretraduci.js")] + L[1:], check=True)
    print("pagine:", ", ".join("/%s/" % l for l in L[1:]))
    sys.path.insert(0, os.path.join(R, "strumenti"))
    import pagine_notizie, seo_manuali, sitemap
    pagine_notizie.main()
    seo_manuali.main()
    sitemap.main(L, HL, url)


if __name__ == "__main__":
    main()
