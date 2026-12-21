# Pacchetto p41: lingue «in verifica» diventate elenco di riferimento nella FAQ (21/12/2026).
# Uso: python3 strumenti/lingue/p41_lingue_riferimento.py
import json,os
B=os.path.dirname(os.path.abspath(__file__))
L=['en', 'fr', 'de', 'es', 'pt', 'ru', 'ar', 'zh', 'ja', 'ko']
T={
"Altre lingue nazionali": [
"Other national languages",
"Autres langues nationales",
"Weitere Landessprachen",
"Otros idiomas nacionales",
"Outras línguas nacionais",
"Другие государственные языки",
"لغات وطنية أخرى",
"其他官方语言",
"その他の公用語",
"기타 공용어"
],
"Cerchiamo ogni notizia nella lingua del paese in cui nasce, non solo in inglese. Qui sotto trovi le lingue in cui cerchiamo e, come riferimento, altre lingue nazionali.": [
"We search for each item in the language of the country where it originates, not only in English. Below you will find the languages we search in and, for reference, other national languages.",
"Nous cherchons chaque actualité dans la langue du pays où elle naît, pas seulement en anglais. Vous trouverez ci-dessous les langues dans lesquelles nous cherchons et, à titre de référence, d'autres langues nationales.",
"Wir suchen jede Nachricht in der Sprache des Landes, in dem sie entsteht, nicht nur auf Englisch. Unten findest du die Sprachen, in denen wir suchen, und zur Orientierung weitere Landessprachen.",
"Buscamos cada noticia en el idioma del país donde nace, no solo en inglés. Abajo encontrarás los idiomas en los que buscamos y, como referencia, otros idiomas nacionales.",
"Procuramos cada notícia na língua do país onde nasce, não só em inglês. Abaixo encontra as línguas em que procuramos e, como referência, outras línguas nacionais.",
"Мы ищем каждую новость на языке страны, где она возникла, а не только на английском. Ниже — языки, на которых мы ищем, и, для справки, другие государственные языки.",
"نبحث عن كل خبر بلغة البلد الذي نشأ فيه، لا بالإنجليزية فقط. ستجد أدناه اللغات التي نبحث بها، ولغات وطنية أخرى للاستئناس.",
"我们用新闻发源国家的语言搜索每条新闻，而不仅仅是英语。下面列出了我们搜索所用的语言，以及仅供参考的其他官方语言。",
"ニュースは英語だけでなく、それが生まれた国の言語で探します。下に、検索に使っている言語と、参考としてその他の公用語があります。",
"뉴스는 영어만이 아니라 그 소식이 나온 나라의 언어로 찾습니다. 아래에 검색에 쓰는 언어와 참고용 기타 공용어가 있습니다."
],
"Sono le lingue nazionali di altri paesi in cui ci aspettiamo attività sul BIM. Sono elencate solo come riferimento: la ricerca delle notizie non le usa.": [
"They are the national languages of other countries where we expect BIM activity. They are listed for reference only: the news search does not use them.",
"Ce sont les langues nationales d'autres pays où nous attendons une activité BIM. Elles sont listées uniquement à titre de référence : la recherche des actualités ne les utilise pas.",
"Es sind die Landessprachen weiterer Länder, in denen wir BIM-Aktivität erwarten. Sie stehen nur zur Orientierung hier: Die Nachrichtensuche verwendet sie nicht.",
"Son los idiomas nacionales de otros países en los que esperamos actividad BIM. Se enumeran solo como referencia: la búsqueda de noticias no los usa.",
"São as línguas nacionais de outros países onde esperamos atividade BIM. Estão listadas apenas como referência: a pesquisa de notícias não as usa.",
"Это государственные языки других стран, где мы ожидаем активности в области BIM. Они приведены только для справки: поиск новостей их не использует.",
"هي اللغات الوطنية لبلدان أخرى نتوقع فيها نشاطًا في BIM. وهي مدرجة للاستئناس فقط: البحث عن الأخبار لا يستخدمها.",
"这些是我们预期有 BIM 活动的其他国家的官方语言。仅供参考列出：新闻搜索不使用这些语言。",
"BIM の活動が見込まれるその他の国の公用語です。参考として挙げているだけで、ニュースの検索には使っていません。",
"BIM 활동이 예상되는 다른 나라의 공용어입니다. 참고용으로만 적어 두었으며, 뉴스 검색에는 쓰지 않습니다."
],
"Nel mondo si parlano circa 7.100–7.200 lingue: è l'ordine di grandezza indicato da Ethnologue, il catalogo di riferimento. Solo una piccola parte ha contenuti digitali su temi tecnici. Per misurarlo abbiamo usato un indicatore pubblico e verificabile: le edizioni di Wikipedia. Wikipedia ha 348 edizioni linguistiche attive; la voce sull'intelligenza artificiale c'è in 185, quella sul BIM in 38. Le lingue con la voce sul BIM (tolto l'esperanto, che non ha un paese di riferimento) sono il punto di partenza della ricerca. Le lingue nazionali degli altri paesi dove ci aspettiamo attività sono elencate a parte, solo come riferimento. Dati rilevati a novembre 2026.": [
"Around 7,100–7,200 languages are spoken in the world: that is the order of magnitude given by Ethnologue, the reference catalogue. Only a small share has digital content on technical topics. To measure this we used a public, verifiable indicator: the editions of Wikipedia. Wikipedia has 348 active language editions; the article on artificial intelligence exists in 185, the one on BIM in 38. The languages with an article on BIM (excluding Esperanto, which has no reference country) are the starting point of the research. The national languages of the other countries where we expect activity are listed separately, for reference only. Data collected in November 2026.",
"Il existe dans le monde environ 7 100 à 7 200 langues : c'est l'ordre de grandeur indiqué par Ethnologue, le catalogue de référence. Seule une petite partie dispose de contenus numériques sur des thèmes techniques. Pour le mesurer, nous avons utilisé un indicateur public et vérifiable : les éditions de Wikipédia. Wikipédia compte 348 éditions linguistiques actives ; l'article sur l'intelligence artificielle existe dans 185 d'entre elles, celui sur le BIM dans 38. Les langues qui ont l'article sur le BIM (sans l'espéranto, qui n'a pas de pays de référence) sont le point de départ de la recherche. Les langues nationales des autres pays où nous attendons une activité sont listées à part, uniquement à titre de référence. Données relevées en novembre 2026.",
"Auf der Welt werden etwa 7.100–7.200 Sprachen gesprochen: Das ist die Größenordnung, die Ethnologue angibt, der maßgebliche Katalog. Nur ein kleiner Teil davon hat digitale Inhalte zu technischen Themen. Um das zu messen, haben wir einen öffentlichen und überprüfbaren Indikator verwendet: die Wikipedia-Sprachversionen. Wikipedia hat 348 aktive Sprachversionen; den Artikel über künstliche Intelligenz gibt es in 185, den über BIM in 38. Die Sprachen mit einem BIM-Artikel (ohne Esperanto, das kein Bezugsland hat) sind der Ausgangspunkt der Suche. Die Landessprachen der übrigen Länder, in denen wir Aktivität erwarten, stehen getrennt aufgeführt, nur als Orientierung. Daten erhoben im November 2026.",
"En el mundo se hablan unas 7.100–7.200 lenguas: es el orden de magnitud que indica Ethnologue, el catálogo de referencia. Solo una pequeña parte tiene contenidos digitales sobre temas técnicos. Para medirlo usamos un indicador público y verificable: las ediciones de Wikipedia. Wikipedia tiene 348 ediciones lingüísticas activas; el artículo sobre la inteligencia artificial está en 185, el del BIM en 38. Los idiomas con el artículo sobre el BIM (sin el esperanto, que no tiene un país de referencia) son el punto de partida de la búsqueda. Los idiomas nacionales de los demás países donde esperamos actividad se enumeran aparte, solo como referencia. Datos recogidos en noviembre de 2026.",
"No mundo falam-se cerca de 7100–7200 línguas: é a ordem de grandeza indicada pelo Ethnologue, o catálogo de referência. Só uma pequena parte tem conteúdos digitais sobre temas técnicos. Para o medir usámos um indicador público e verificável: as edições da Wikipédia. A Wikipédia tem 348 edições linguísticas ativas; o artigo sobre inteligência artificial existe em 185, o sobre BIM em 38. As línguas com o artigo sobre BIM (sem o esperanto, que não tem um país de referência) são o ponto de partida da pesquisa. As línguas nacionais dos outros países onde esperamos atividade estão listadas à parte, apenas como referência. Dados recolhidos em novembro de 2026.",
"В мире говорят примерно на 7100–7200 языках: такой порядок величины указывает Ethnologue, справочный каталог. Лишь у небольшой части из них есть цифровой контент на технические темы. Чтобы это измерить, мы использовали публичный и проверяемый показатель — языковые разделы Википедии. В Википедии 348 активных языковых разделов; статья об искусственном интеллекте есть в 185, статья о BIM — в 38. Языки со статьёй о BIM (кроме эсперанто, у которого нет своей страны) — отправная точка поиска. Государственные языки других стран, где мы ожидаем активности, приведены отдельно, только для справки. Данные собраны в ноябре 2026 года.",
"يُتحدَّث في العالم نحو 7100–7200 لغة: هذا هو الحجم التقريبي الذي يذكره Ethnologue، الفهرس المرجعي. وجزء صغير فقط منها له محتوى رقمي في المواضيع التقنية. ولقياس ذلك استخدمنا مؤشرًا عامًا يمكن التحقق منه: نسخ ويكيبيديا. لويكيبيديا 348 نسخة لغوية نشطة؛ مقالة الذكاء الاصطناعي موجودة في 185 منها، ومقالة BIM في 38. اللغات التي فيها مقالة عن BIM (باستثناء الإسبرانتو، التي لا بلد مرجعيًا لها) هي نقطة انطلاق البحث. أما اللغات الوطنية للبلدان الأخرى التي نتوقع فيها نشاطًا فمدرجة على حدة، للاستئناس فقط. بيانات جُمعت في نوفمبر 2026.",
"世界上大约有 7100–7200 种语言：这是权威目录 Ethnologue 给出的数量级。其中只有一小部分拥有技术主题的数字内容。为了衡量这一点，我们使用了一个公开且可核实的指标：维基百科的语言版本。维基百科有 348 个活跃的语言版本；关于人工智能的条目有 185 个版本，关于 BIM 的条目有 38 个。拥有 BIM 条目的语言（不含没有对应国家的世界语）是搜索的起点。其他预期有活动的国家的官方语言另行列出，仅供参考。数据采集于 2026 年 11 月。",
"世界では約 7,100～7,200 の言語が話されています。これは基準となる目録 Ethnologue が示す規模です。技術的なテーマのデジタルコンテンツがあるのは、そのごく一部です。それを測るために、公開されていて検証できる指標を使いました。Wikipedia の言語版です。Wikipedia には 348 の活動中の言語版があり、人工知能の記事は 185、BIM の記事は 38 の言語版にあります。BIM の記事がある言語（特定の国を持たないエスペラントを除く）が検索の出発点です。活動が見込まれるその他の国の公用語は、参考として別に挙げています。データは 2026 年 11 月に調べたものです。",
"세계에서는 약 7,100~7,200개의 언어가 쓰입니다. 이는 기준 목록인 Ethnologue가 제시하는 규모입니다. 그중 기술 주제의 디지털 콘텐츠가 있는 언어는 일부에 불과합니다. 이를 재기 위해 공개적이고 검증 가능한 지표를 썼습니다. 바로 위키백과의 언어판입니다. 위키백과에는 활동 중인 언어판이 348개 있고, 인공지능 문서는 185개, BIM 문서는 38개 언어판에 있습니다. BIM 문서가 있는 언어(기준 국가가 없는 에스페란토 제외)가 검색의 출발점입니다. 활동이 예상되는 다른 나라의 공용어는 참고용으로만 따로 적어 두었습니다. 2026년 11월에 조사한 자료입니다."
]
}
V=json.load(open(B+'/src/voci.json',encoding='utf-8'))
old={o['k'] for o in V}; nid=max(int(o['id'][1:]) for o in V)
src=[];tr={l:[] for l in L}
def add(k,h,m,vals):
    global nid
    if k in old: return
    nid+=1; i='v%04d'%nid; V.append({'k':k,'m':m,'h':h,'tag':'P','id':i}); old.add(k)
    src.append(i+'\t'+h)
    for j,l in enumerate(L): tr[l].append(i+'\t'+vals[j])
for k2,v in T.items(): add(k2,k2,'text',v)
json.dump(V,open(B+'/src/voci.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
open(B+'/src/p41.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p41.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
