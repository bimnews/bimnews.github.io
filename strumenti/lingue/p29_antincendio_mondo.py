# Pacchetto p29: le schede della serie «L'antincendio nel mondo: i punti in comune» (#mep-af-01 … #mep-af-05 nella Didattica di MEP, #man-pro-15 nei manuali di Claude).
# Uso: python3 strumenti/lingue/p29_antincendio_mondo.py <estratto.json>  (estratto = uscita di extract.js)
import json,sys,os
B=os.path.dirname(os.path.abspath(__file__))
L=['en','fr','de','es','pt','ru','ar','zh','ja','ko']
N=json.load(open(sys.argv[1],encoding='utf-8'))
SERIE=["Fire safety around the world: what the codes share","La sécurité incendie dans le monde : les points communs","Brandschutz weltweit: die Gemeinsamkeiten","La protección contra incendios en el mundo: los puntos en común","A segurança contra incêndio no mundo: os pontos em comum","Пожарная безопасность в мире: общие черты","الحماية من الحريق في العالم: القواسم المشتركة","世界各地的消防规范：共同之处","世界の防火規定：共通点","세계의 화재안전 기준: 공통점"]
PRE=["Fire safety around the world","La sécurité incendie dans le monde","Brandschutz weltweit","La protección contra incendios en el mundo","A segurança contra incêndio no mundo","Пожарная безопасность в мире","الحماية من الحريق في العالم","世界各地的消防","世界の防火","세계의 화재안전"]
PUB=["Published","Publié","Veröffentlicht","Publicado","Publicado","Опубликовано","منشور","已发布","公開済み","게시됨"]
READ=["Read the article","Lire l'article","Artikel lesen","Leer el artículo","Ler o artigo","Читать статью","اقرأ المقال","阅读文章","記事を読む","글 읽기"]
TIT={
1:["L'esodo",["Means of escape","L'évacuation","Flucht und Rettung","La evacuación","A evacuação","Эвакуация","الإخلاء","疏散","避難","피난"]],
2:["Resistenza al fuoco e compartimenti",["Fire resistance and compartments","Résistance au feu et compartiments","Feuerwiderstand und Brandabschnitte","Resistencia al fuego y sectores","Resistência ao fogo e compartimentos","Огнестойкость и пожарные отсеки","مقاومة الحريق والأقسام","耐火与防火分区","耐火と防火区画","내화와 방화구획"]],
3:["Estintori",["Fire extinguishers","Extincteurs","Feuerlöscher","Extintores","Extintores","Огнетушители","طفايات الحريق","灭火器","消火器","소화기"]],
4:["Segnali e luci",["Signs and lighting","Signalisation et éclairage","Zeichen und Beleuchtung","Señales e iluminación","Sinais e iluminação","Знаки и освещение","العلامات والإضاءة","标志与照明","標識と照明","표지와 조명"]],
5:["Metropolitane e stazioni",["Metros and stations","Métros et gares","U-Bahnen und Bahnhöfe","Metros y estaciones","Metrôs e estações","Метро и станции","المترو والمحطات","地铁与车站","地下鉄と駅","지하철과 역"]],
}
BTN={1:("#c5","La calcolatrice",["The calculator","Le calculateur","Der Rechner","La calculadora","A calculadora","Калькулятор","الحاسبة","计算器","計算ツール","계산기"]),
2:("#c6","I filtri",["Smoke lobbies","Les sas","Die Schleusen","Los vestíbulos","As antecâmaras","Тамбур-шлюзы","الردهات العازلة","前室","前室","전실"]),
3:("#c3","Quale estintore",["Which extinguisher","Quel extincteur","Welcher Feuerlöscher","Qué extintor","Qual extintor","Какой огнетушитель","أي طفاية","选哪种灭火器","どの消火器","어떤 소화기"]),
4:("#c2","I codici ISO 7010",["The ISO 7010 codes","Les codes ISO 7010","Die ISO-7010-Codes","Los códigos ISO 7010","Os códigos ISO 7010","Коды ISO 7010","رموز ISO 7010","ISO 7010 编码","ISO 7010 の記号番号","ISO 7010 코드"]),
5:("#c2","4 e 6 minuti",["4 and 6 minutes","4 et 6 minutes","4 und 6 Minuten","4 y 6 minutos","4 e 6 minutos","4 и 6 минут","4 و6 دقائق","4 分钟与 6 分钟","4 分と 6 分","4분과 6분"])}
SLUG={1:'01-esodo',2:'02-resistenza',3:'03-estintori',4:'04-segnali-luci',5:'05-stazioni'}
TXT={
"Due vie indipendenti, poche decine di metri da percorrere, larghezze che crescono con le persone: sette norme a confronto, anche per scuole, ospedali e luoghi sicuri. Con una calcolatrice delle larghezze.":[
"Two independent routes, a few dozen metres to walk, widths that grow with the number of people: seven codes compared, including schools, hospitals and places of safety. With a width calculator.",
"Deux chemins indépendants, quelques dizaines de mètres à parcourir, des largeurs qui croissent avec le nombre de personnes : sept réglementations comparées, y compris pour les écoles, les hôpitaux et les lieux sûrs. Avec un calculateur des largeurs.",
"Zwei unabhängige Wege, wenige Dutzend Meter Weglänge, Breiten, die mit der Personenzahl wachsen: sieben Vorschriften im Vergleich, auch für Schulen, Krankenhäuser und sichere Orte. Mit einem Breitenrechner.",
"Dos recorridos independientes, pocas decenas de metros por recorrer, anchos que crecen con las personas: siete normas comparadas, también para escuelas, hospitales y lugares seguros. Con una calculadora de anchos.",
"Dois percursos independentes, poucas dezenas de metros a percorrer, larguras que crescem com as pessoas: sete normas comparadas, também para escolas, hospitais e locais seguros. Com uma calculadora de larguras.",
"Два независимых пути, несколько десятков метров до выхода, ширина, растущая с числом людей: сравнение семи норм, включая школы, больницы и безопасные зоны. С калькулятором ширины.",
"مساران مستقلان، وبضع عشرات من الأمتار للسير، وعروض تزداد مع عدد الأشخاص: مقارنة بين سبعة أنظمة، بما في ذلك المدارس والمستشفيات والأماكن الآمنة. مع حاسبة للعروض.",
"两条独立路线、几十米的步行距离、随人数增加的宽度：比较七部规范，也包括学校、医院和安全地点。附宽度计算器。",
"独立した二つの経路、数十メートルの歩行距離、人数に応じて広がる幅：学校・病院・安全な場所も含め七つの規定を比較。幅の計算ツール付き。",
"독립된 두 경로, 수십 미터의 보행거리, 인원에 따라 넓어지는 폭: 학교, 병원, 안전한 장소를 포함해 일곱 가지 기준을 비교합니다. 폭 계산기 포함."],
"Che cosa vuol dire REI, la curva di incendio standard, i minuti richiesti, gli spessori di murature e pareti, le dimensioni dei compartimenti e i filtri a prova di fumo.":[
"What REI means, the standard fire curve, the minutes required, the thickness of masonry and walls, compartment sizes and smoke-proof lobbies.",
"Ce que signifie REI, la courbe d'incendie normalisée, les minutes exigées, les épaisseurs des maçonneries et des parois, la taille des compartiments et les sas à l'épreuve des fumées.",
"Was REI bedeutet, die Einheitstemperaturkurve, die geforderten Minuten, die Dicken von Mauerwerk und Wänden, die Größe der Brandabschnitte und rauchdichte Schleusen.",
"Qué significa REI, la curva de incendio normalizada, los minutos exigidos, los espesores de fábricas y tabiques, el tamaño de los sectores y los vestíbulos estancos al humo.",
"O que significa REI, a curva de incêndio padrão, os minutos exigidos, as espessuras de alvenarias e paredes, o tamanho dos compartimentos e as antecâmaras à prova de fumo.",
"Что означает REI, стандартная температурная кривая пожара, требуемые минуты, толщина кладки и стен, размеры отсеков и незадымляемые тамбур-шлюзы.",
"ما معنى REI، ومنحنى الحريق القياسي، والدقائق المطلوبة، وسماكات الجدران والقواطع، وأحجام الأقسام والردهات المقاومة للدخان.",
"REI 的含义、标准火灾曲线、所需的分钟数、砌体与墙体的厚度、防火分区的大小以及防烟前室。",
"REI の意味、標準加熱曲線、求められる分数、組積造や壁の厚さ、防火区画の大きさ、防煙前室。",
"REI의 뜻, 표준화재곡선, 요구되는 분, 조적과 벽의 두께, 방화구획의 크기, 제연 전실."],
"Le classi di fuoco in Europa e negli Stati Uniti, quale estintore usare per ogni fuoco, quanti metterne e dove. Con una calcolatrice di confronto.":[
"Fire classes in Europe and the United States, which extinguisher to use for each fire, how many to provide and where. With a comparison calculator.",
"Les classes de feu en Europe et aux États-Unis, quel extincteur utiliser pour chaque feu, combien en installer et où. Avec un calculateur de comparaison.",
"Die Brandklassen in Europa und den USA, welcher Feuerlöscher für welchen Brand, wie viele und wo. Mit einem Vergleichsrechner.",
"Las clases de fuego en Europa y en Estados Unidos, qué extintor usar en cada fuego, cuántos poner y dónde. Con una calculadora comparativa.",
"As classes de fogo na Europa e nos Estados Unidos, qual extintor usar em cada fogo, quantos colocar e onde. Com uma calculadora de comparação.",
"Классы пожаров в Европе и США, какой огнетушитель применять, сколько их нужно и где их размещать. С калькулятором для сравнения.",
"فئات الحريق في أوروبا والولايات المتحدة، وأي طفاية تُستخدم لكل حريق، وكم عددها وأين توضع. مع حاسبة للمقارنة.",
"欧洲和美国的火灾分类、每类火灾用哪种灭火器、配置多少以及放在哪里。附对比计算器。",
"欧州と米国の火災分類、火災ごとに使う消火器、設置する本数と場所。比較用の計算ツール付き。",
"유럽과 미국의 화재 등급, 화재별로 사용할 소화기, 설치 개수와 위치. 비교 계산기 포함."],
"Colori e forme dei segnali, i codici della ISO 7010, i tipi di luce di emergenza e il valore che ritorna ovunque: 1 lux sulle vie d'esodo.":[
"Colours and shapes of safety signs, the ISO 7010 codes, the types of emergency lighting and the value that appears everywhere: 1 lux on escape routes.",
"Couleurs et formes des signaux, les codes de l'ISO 7010, les types d'éclairage de sécurité et la valeur que l'on retrouve partout : 1 lux sur les chemins d'évacuation.",
"Farben und Formen der Sicherheitszeichen, die Codes der ISO 7010, die Arten der Notbeleuchtung und der Wert, der überall wiederkehrt: 1 Lux auf den Fluchtwegen.",
"Colores y formas de las señales, los códigos de la ISO 7010, los tipos de alumbrado de emergencia y el valor que se repite en todas partes: 1 lux en las vías de evacuación.",
"Cores e formas dos sinais, os códigos da ISO 7010, os tipos de iluminação de emergência e o valor que aparece em toda parte: 1 lux nas rotas de fuga.",
"Цвета и формы знаков, коды ISO 7010, виды аварийного освещения и значение, которое встречается везде: 1 люкс на путях эвакуации.",
"ألوان العلامات وأشكالها، ورموز ISO 7010، وأنواع إضاءة الطوارئ، والقيمة التي تتكرر في كل مكان: 1 لوكس على مسارات الإخلاء.",
"安全标志的颜色与形状、ISO 7010 编码、应急照明的类型，以及到处出现的数值：疏散路线上 1 勒克斯。",
"安全標識の色と形、ISO 7010 の記号番号、非常照明の種類、そしてどこでも共通の値：避難経路で 1 ルクス。",
"안전표지의 색과 모양, ISO 7010 코드, 비상조명의 종류, 그리고 어디서나 나오는 값: 피난경로 1럭스."],
"Il criterio dei 4 e 6 minuti, banchine, scale e tornelli, il luogo sicuro di una stazione e le regole europee delle gallerie ferroviarie.":[
"The 4- and 6-minute criterion, platforms, stairs and fare gates, the place of safety in a station and the European rules for railway tunnels.",
"Le critère des 4 et 6 minutes, quais, escaliers et portillons, le lieu sûr d'une gare et les règles européennes des tunnels ferroviaires.",
"Das Kriterium von 4 und 6 Minuten, Bahnsteige, Treppen und Sperren, der sichere Ort eines Bahnhofs und die europäischen Regeln für Eisenbahntunnel.",
"El criterio de los 4 y 6 minutos, andenes, escaleras y torniquetes, el lugar seguro de una estación y las reglas europeas de los túneles ferroviarios.",
"O critério dos 4 e 6 minutos, plataformas, escadas e catracas, o local seguro de uma estação e as regras europeias dos túneis ferroviários.",
"Критерий 4 и 6 минут, платформы, лестницы и турникеты, безопасная зона станции и европейские правила для железнодорожных тоннелей.",
"معيار الدقائق الأربع والست، والأرصفة والسلالم والبوابات، والمكان الآمن في المحطة، والقواعد الأوروبية لأنفاق السكك الحديدية.",
"4 分钟与 6 分钟准则、站台、楼梯与闸机、车站的安全地点，以及欧洲铁路隧道的规则。",
"4 分と 6 分の基準、ホーム、階段と改札、駅の安全な場所、そして欧州の鉄道トンネルの規則。",
"4분과 6분 기준, 승강장, 계단과 개찰구, 역의 안전한 장소, 유럽의 철도 터널 규정."],
"L'antincendio nel mondo: i punti in comune":SERIE,
"Cinque articoli che mettono a confronto le norme antincendio di paesi diversi: esodo, resistenza al fuoco e compartimenti, estintori, segnali e luci, metropolitane e stazioni.":[
"Five articles comparing fire codes from different countries: means of escape, fire resistance and compartments, extinguishers, signs and lighting, metros and stations.",
"Cinq articles qui comparent les réglementations incendie de différents pays : évacuation, résistance au feu et compartiments, extincteurs, signalisation et éclairage, métros et gares.",
"Fünf Artikel, die Brandschutzvorschriften verschiedener Länder vergleichen: Flucht und Rettung, Feuerwiderstand und Brandabschnitte, Feuerlöscher, Zeichen und Beleuchtung, U-Bahnen und Bahnhöfe.",
"Cinco artículos que comparan las normas contra incendios de distintos países: evacuación, resistencia al fuego y sectores, extintores, señales e iluminación, metros y estaciones.",
"Cinco artigos que comparam as normas de segurança contra incêndio de diferentes países: evacuação, resistência ao fogo e compartimentos, extintores, sinais e iluminação, metrôs e estações.",
"Пять статей, сравнивающих противопожарные нормы разных стран: эвакуация, огнестойкость и отсеки, огнетушители, знаки и освещение, метро и станции.",
"خمسة مقالات تقارن أنظمة الحماية من الحريق في دول مختلفة: الإخلاء، ومقاومة الحريق والأقسام، والطفايات، والعلامات والإضاءة، والمترو والمحطات.",
"五篇文章，比较不同国家的消防规范：疏散、耐火与防火分区、灭火器、标志与照明、地铁与车站。",
"各国の防火規定を比較する五つの記事：避難、耐火と防火区画、消火器、標識と照明、地下鉄と駅。",
"여러 나라의 화재안전 기준을 비교하는 다섯 편의 글: 피난, 내화와 방화구획, 소화기, 표지와 조명, 지하철과 역."],
"Valori di riferimento, non regole da copiare: servono a capire perché le norme si somigliano, dove si separano e quali dati servono nel modello BIM. La serie è anche nella sezione MEP, tra la Didattica.":[
"Reference values, not rules to copy: they help to understand why the codes are alike, where they part ways and which data the BIM model needs. The series is also in the MEP section, under Learning.",
"Des valeurs de référence, pas des règles à copier : elles aident à comprendre pourquoi les réglementations se ressemblent, où elles divergent et quelles données il faut dans la maquette BIM. La série figure aussi dans la section MEP, parmi les contenus didactiques.",
"Richtwerte, keine Regeln zum Abschreiben: Sie helfen zu verstehen, warum die Vorschriften sich ähneln, wo sie auseinandergehen und welche Daten das BIM-Modell braucht. Die Reihe steht auch im Bereich MEP, unter Lehre.",
"Valores de referencia, no reglas para copiar: sirven para entender por qué las normas se parecen, dónde se separan y qué datos necesita el modelo BIM. La serie también está en la sección MEP, en Didáctica.",
"Valores de referência, não regras para copiar: servem para entender por que as normas se parecem, onde se separam e que dados o modelo BIM precisa. A série também está na seção MEP, em Didática.",
"Ориентировочные значения, а не правила для копирования: они помогают понять, почему нормы похожи, где они расходятся и какие данные нужны в BIM-модели. Серия есть и в разделе MEP, в «Обучении».",
"قيم مرجعية، لا قواعد للنسخ: تساعد على فهم سبب تشابه الأنظمة وأين تختلف وما البيانات التي يحتاجها نموذج BIM. السلسلة موجودة أيضًا في قسم MEP، ضمن التعليم.",
"参考值，而不是照抄的规则：用来理解规范为何相似、在哪里分道扬镳，以及 BIM 模型需要哪些数据。该系列也在 MEP 栏目的“教学”中。",
"参考値であり、写すための規則ではありません。規定が似ている理由、違う点、BIM モデルに必要なデータを理解するためのものです。シリーズは MEP の「学習」にもあります。",
"참고값이지 그대로 옮길 규칙이 아닙니다. 기준이 비슷한 이유, 갈라지는 지점, BIM 모델에 필요한 데이터를 이해하기 위한 것입니다. 이 시리즈는 MEP 섹션의 학습에도 있습니다."],
}
H={
'<b>L\'antincendio nel mondo: i punti in comune.</b> Norme antincendio di paesi diversi messe a confronto, per capire che cosa hanno in comune e perché. Valori di riferimento: non si progetta con queste indicazioni.':[
'<b>Fire safety around the world: what the codes share.</b> Fire codes from different countries compared, to understand what they have in common and why. Reference values: do not design with these indications.',
'<b>La sécurité incendie dans le monde : les points communs.</b> Des réglementations incendie de différents pays comparées, pour comprendre ce qu\'elles ont en commun et pourquoi. Valeurs de référence : on ne conçoit pas avec ces indications.',
'<b>Brandschutz weltweit: die Gemeinsamkeiten.</b> Brandschutzvorschriften verschiedener Länder im Vergleich, um zu verstehen, was sie gemeinsam haben und warum. Richtwerte: Mit diesen Angaben wird nicht geplant.',
'<b>La protección contra incendios en el mundo: los puntos en común.</b> Normas de distintos países comparadas, para entender qué tienen en común y por qué. Valores de referencia: no se proyecta con estas indicaciones.',
'<b>A segurança contra incêndio no mundo: os pontos em comum.</b> Normas de diferentes países comparadas, para entender o que têm em comum e porquê. Valores de referência: não se projeta com estas indicações.',
'<b>Пожарная безопасность в мире: общие черты.</b> Сравнение противопожарных норм разных стран, чтобы понять, что у них общего и почему. Ориентировочные значения: проектировать по ним нельзя.',
'<b>الحماية من الحريق في العالم: القواسم المشتركة.</b> مقارنة بين أنظمة دول مختلفة لفهم ما يجمعها ولماذا. قيم مرجعية: لا يُصمَّم بالاعتماد على هذه الإرشادات.',
'<b>世界各地的消防规范：共同之处。</b>比较不同国家的消防规范，理解它们有哪些共同点以及原因。参考值：不能据此进行设计。',
'<b>世界の防火規定：共通点。</b>各国の防火規定を比較し、何が共通しているのか、なぜなのかを理解します。参考値であり、これで設計はできません。',
'<b>세계의 화재안전 기준: 공통점.</b> 여러 나라의 화재안전 기준을 비교해 무엇이 공통이고 왜 그런지 이해합니다. 참고값이며, 이 내용으로 설계해서는 안 됩니다.'],
}
T=dict(TXT)
for n,(it,tr) in TIT.items():
  T["L'antincendio nel mondo · %d · %s"%(n,it)]=["%s · %d · %s"%(PRE[i],n,tr[i]) for i in range(10)]
  a,lab,trl=BTN[n];f='manuali/antincendio-mondo-%s.html'%SLUG[n]
  k='<span class="tag ok">Pubblicato</span><a class="man-btn" href="%s">Leggi l\'articolo</a><a class="man-btn ghost" href="%s%s">%s</a>'%(f,f,a,lab)
  H[k]=['<span class="tag ok">%s</span><a class="man-btn" href="%s">%s</a><a class="man-btn ghost" href="%s%s">%s</a>'%(PUB[i],f,READ[i],f,a,trl[i]) for i in range(10)]
SER=["Read the series","Lire la série","Die Reihe lesen","Leer la serie","Ler a série","Читать серию","اقرأ السلسلة","阅读系列","シリーズを読む","시리즈 읽기"]
EST=TIT[3][1];MET=["Metros","Métros","U-Bahnen","Metros","Metrôs","Метро","المترو","地铁","地下鉄","지하철"]
k='<span class="tag ok">Pubblicato</span><a class="man-btn" href="manuali/antincendio-mondo-01-esodo.html">Leggi la serie</a><a class="man-btn ghost" href="manuali/antincendio-mondo-03-estintori.html">Estintori</a><a class="man-btn ghost" href="manuali/antincendio-mondo-05-stazioni.html">Metropolitane</a>'
H[k]=['<span class="tag ok">%s</span><a class="man-btn" href="manuali/antincendio-mondo-01-esodo.html">%s</a><a class="man-btn ghost" href="manuali/antincendio-mondo-03-estintori.html">%s</a><a class="man-btn ghost" href="manuali/antincendio-mondo-05-stazioni.html">%s</a>'%(PUB[i],SER[i],EST[i],MET[i]) for i in range(10)]
V=json.load(open(B+'/src/voci.json',encoding='utf-8'))
old={o['k'] for o in V}; nid=max(int(o['id'][1:]) for o in V)
src=[];tr={l:[] for l in L};miss=[]
for o in N:
  if o['k'] in old: continue
  vals=T.get(o['k']) if o['m']!='html' else H.get(o['h'])
  if vals is None: continue
  nid+=1; o=dict(o); o['id']='v%04d'%nid; V.append(o); old.add(o['k'])
  src.append(o['id']+'\t'+o['h'])
  for i,l in enumerate(L): tr[l].append(o['id']+'\t'+vals[i])
json.dump(V,open(B+'/src/voci.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
open(B+'/src/p29.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p29.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
