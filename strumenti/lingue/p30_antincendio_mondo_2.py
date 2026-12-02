# Pacchetto p30: serie «L'antincendio nel mondo», articoli 6 e 7 (#mep-af-06, #mep-af-07), testi nuovi di #mep-af-03 e #man-pro-15.
# Uso: python3 strumenti/lingue/p30_antincendio_mondo_2.py <estratto.json>  (estratto = uscita di extract.js). Scrive solo le voci nuove in p30.
import json,sys,os
B=os.path.dirname(os.path.abspath(__file__))
L=['en','fr','de','es','pt','ru','ar','zh','ja','ko']
N=json.load(open(sys.argv[1],encoding='utf-8'))
PRE=["Fire safety around the world","La sécurité incendie dans le monde","Brandschutz weltweit","La protección contra incendios en el mundo","A segurança contra incêndio no mundo","Пожарная безопасность в мире","الحماية من الحريق في العالم","世界各地的消防","世界の防火","세계의 화재안전"]
PUB=["Published","Publié","Veröffentlicht","Publicado","Publicado","Опубликовано","منشور","已发布","公開済み","게시됨"]
READ=["Read the article","Lire l'article","Artikel lesen","Leer el artículo","Ler o artigo","Читать статью","اقرأ المقال","阅读文章","記事を読む","글 읽기"]
TIT={6:["Sprinkler, naspi e idranti",["Sprinklers, hose reels and hydrants","Sprinklers, RIA et poteaux","Sprinkler, Wandhydranten und Hydranten","Rociadores, BIE e hidrantes","Sprinklers, carretéis e hidrantes","Спринклеры, пожарные краны и гидранты","الرشاشات وبكرات الخراطيم والحنفيات","喷淋、软管卷盘与消火栓","スプリンクラー、ホースリール、消火栓","스프링클러, 호스릴과 소화전"]],
7:["Protezioni ed edifici esistenti",["Protection and existing buildings","Protections et bâtiments existants","Schutzmaßnahmen und Bestandsgebäude","Protecciones y edificios existentes","Proteções e edifícios existentes","Огнезащита и существующие здания","الحماية والمباني القائمة","防火保护与既有建筑","防火被覆と既存建物","방화 보호와 기존 건축물"]]}
BTN={6:("#c4","Naspi e idranti",["Hose reels and hydrants","RIA et poteaux","Wandhydranten","BIE e hidrantes","Carretéis e hidrantes","Пожарные краны","بكرات الخراطيم","软管卷盘与消火栓","ホースリールと消火栓","호스릴과 소화전"]),
7:("#c2","Attraversamenti",["Penetrations","Traversées","Durchführungen","Pasos de instalaciones","Atravessamentos","Проходки","الاختراقات","管线穿越","貫通部","관통부"])}
SLUG={6:'06-impianti',7:'07-protezioni'}
T={
"Quando servono gli sprinkler e come si dispongono, naspi e idranti a muro, colonne per i Vigili del fuoco, diametri e percorsi delle tubazioni, pulsanti e allarmi. Con una calcolatrice delle portate.":[
"When sprinklers are required and how they are laid out, hose reels and wall hydrants, fire mains for the fire service, pipe sizes and routes, call points and alarms. With a flow calculator.",
"Quand les sprinklers sont nécessaires et comment les disposer, RIA et poteaux muraux, colonnes pour les pompiers, diamètres et tracés des tuyauteries, déclencheurs et alarmes. Avec un calculateur des débits.",
"Wann Sprinkler nötig sind und wie man sie anordnet, Wandhydranten, Steigleitungen für die Feuerwehr, Durchmesser und Führung der Rohrleitungen, Melder und Alarm. Mit einem Durchflussrechner.",
"Cuándo hacen falta rociadores y cómo se disponen, BIE e hidrantes de pared, columnas para los bomberos, diámetros y trazados de las tuberías, pulsadores y alarmas. Con una calculadora de caudales.",
"Quando são necessários sprinklers e como se dispõem, carretéis e hidrantes de parede, colunas para os bombeiros, diâmetros e percursos das tubulações, acionadores e alarmes. Com uma calculadora de vazões.",
"Когда нужны спринклеры и как их размещать, пожарные краны, сухотрубы для пожарных, диаметры и трассы трубопроводов, извещатели и оповещение. С калькулятором расхода.",
"متى تلزم الرشاشات وكيف تُوزَّع، وبكرات الخراطيم والحنفيات الجدارية، وصواعد الدفاع المدني، وأقطار الأنابيب ومساراتها، ونقاط الإنذار والإنذار. مع حاسبة للتدفق.",
"何时需要喷淋以及如何布置、软管卷盘与室内消火栓、消防队用立管、管道的管径与走向、手动报警按钮与报警。附流量计算器。",
"スプリンクラーが必要な場合と配置、ホースリールと屋内消火栓、消防隊用の連結送水管、配管の口径と経路、発信機と警報。流量の計算ツール付き。",
"스프링클러가 필요한 경우와 배치, 호스릴과 옥내소화전, 소방대용 연결송수관, 배관의 구경과 경로, 발신기와 경보. 유량 계산기 포함."],
"Vernici intumescenti e lastre per l'acciaio, tubi e canali che attraversano le pareti tagliafuoco, come si applicano le norme agli edifici esistenti e le accortezze per progettare meglio.":[
"Intumescent coatings and boards for steel, pipes and ducts passing through fire walls, how the codes apply to existing buildings and the precautions for better design.",
"Peintures intumescentes et plaques pour l'acier, tuyaux et gaines qui traversent les parois coupe-feu, comment les règles s'appliquent aux bâtiments existants et les précautions pour mieux concevoir.",
"Dämmschichtbildner und Platten für Stahl, Rohre und Kanäle durch Brandwände, wie die Vorschriften für Bestandsgebäude gelten und worauf man beim Planen achten sollte.",
"Pinturas intumescentes y placas para el acero, tubos y conductos que atraviesan los muros cortafuegos, cómo se aplican las normas a los edificios existentes y las precauciones para proyectar mejor.",
"Tintas intumescentes e placas para o aço, tubos e dutos que atravessam paredes corta-fogo, como as normas se aplicam a edifícios existentes e os cuidados para projetar melhor.",
"Вспучивающиеся покрытия и плиты для стали, трубы и воздуховоды, проходящие через противопожарные стены, применение норм к существующим зданиям и что учесть для лучшего проекта.",
"الدهانات المنتفخة والألواح لحماية الفولاذ، والأنابيب والمجاري التي تعبر الجدران الفاصلة للحريق، وكيف تُطبَّق الأنظمة على المباني القائمة، وما يُراعى لتصميم أفضل.",
"钢结构的膨胀型涂料与板材、穿越防火墙的管道与风管、规范如何适用于既有建筑，以及更好设计的要点。",
"鋼材の発泡性塗料とボード、防火壁を貫通する配管とダクト、既存建物への規定の適用、よりよい設計のための注意点。",
"강재용 팽창성 도료와 보드, 방화벽을 관통하는 배관과 덕트, 기존 건축물에 대한 기준 적용, 더 나은 설계를 위한 주의점."],
"Le classi di fuoco in Europa e negli Stati Uniti, quale estintore usare per ogni fuoco, quanti metterne, dove e di quanti chili, e le coperte antincendio. Con due calcolatrici.":[
"Fire classes in Europe and the United States, which extinguisher to use for each fire, how many, where and of what size, and fire blankets. With two calculators.",
"Les classes de feu en Europe et aux États-Unis, quel extincteur utiliser pour chaque feu, combien, où et de quelle charge, et les couvertures anti-feu. Avec deux calculateurs.",
"Die Brandklassen in Europa und den USA, welcher Feuerlöscher für welchen Brand, wie viele, wo und mit welcher Füllmenge, dazu Löschdecken. Mit zwei Rechnern.",
"Las clases de fuego en Europa y en Estados Unidos, qué extintor usar en cada fuego, cuántos, dónde y de cuántos kilos, y las mantas ignífugas. Con dos calculadoras.",
"As classes de fogo na Europa e nos Estados Unidos, qual extintor usar em cada fogo, quantos, onde e de quantos quilos, e as mantas corta-fogo. Com duas calculadoras.",
"Классы пожаров в Европе и США, какой огнетушитель применять, сколько, где и какой массы, а также противопожарные покрывала. С двумя калькуляторами.",
"فئات الحريق في أوروبا والولايات المتحدة، وأي طفاية لكل حريق، وكم عددها وأين توضع وبأي وزن، وبطانيات الحريق. مع حاسبتين.",
"欧洲和美国的火灾分类、每类火灾用哪种灭火器、配置多少、放在哪里、多少公斤，以及灭火毯。附两个计算器。",
"欧州と米国の火災分類、火災ごとの消火器、本数、場所と薬剤量、そして消火布。計算ツール二つ付き。",
"유럽과 미국의 화재 등급, 화재별 소화기, 개수와 위치와 용량, 그리고 방화포. 계산기 두 개 포함."],
"Sette articoli che mettono a confronto le norme antincendio di paesi diversi: esodo, resistenza al fuoco e compartimenti, estintori, segnali e luci, metropolitane e stazioni, impianti di spegnimento, protezioni passive ed edifici esistenti.":[
"Seven articles comparing fire codes from different countries: means of escape, fire resistance and compartments, extinguishers, signs and lighting, metros and stations, suppression systems, passive protection and existing buildings.",
"Sept articles qui comparent les réglementations incendie de différents pays : évacuation, résistance au feu et compartiments, extincteurs, signalisation et éclairage, métros et gares, installations d'extinction, protection passive et bâtiments existants.",
"Sieben Artikel, die Brandschutzvorschriften verschiedener Länder vergleichen: Flucht und Rettung, Feuerwiderstand und Brandabschnitte, Feuerlöscher, Zeichen und Beleuchtung, U-Bahnen und Bahnhöfe, Löschanlagen, baulicher Brandschutz und Bestandsgebäude.",
"Siete artículos que comparan las normas contra incendios de distintos países: evacuación, resistencia al fuego y sectores, extintores, señales e iluminación, metros y estaciones, instalaciones de extinción, protección pasiva y edificios existentes.",
"Sete artigos que comparam as normas de segurança contra incêndio de diferentes países: evacuação, resistência ao fogo e compartimentos, extintores, sinais e iluminação, metrôs e estações, sistemas de extinção, proteção passiva e edifícios existentes.",
"Семь статей, сравнивающих противопожарные нормы разных стран: эвакуация, огнестойкость и отсеки, огнетушители, знаки и освещение, метро и станции, системы пожаротушения, пассивная защита и существующие здания.",
"سبعة مقالات تقارن أنظمة الحماية من الحريق في دول مختلفة: الإخلاء، ومقاومة الحريق والأقسام، والطفايات، والعلامات والإضاءة، والمترو والمحطات، وأنظمة الإطفاء، والحماية السلبية والمباني القائمة.",
"七篇文章，比较不同国家的消防规范：疏散、耐火与防火分区、灭火器、标志与照明、地铁与车站、灭火系统、被动防火与既有建筑。",
"各国の防火規定を比較する七つの記事：避難、耐火と防火区画、消火器、標識と照明、地下鉄と駅、消火設備、防火被覆と既存建物。",
"여러 나라의 화재안전 기준을 비교하는 일곱 편의 글: 피난, 내화와 방화구획, 소화기, 표지와 조명, 지하철과 역, 소화설비, 수동적 방화와 기존 건축물."],
}
H={}
for n,(it,tr) in TIT.items():
  T["L'antincendio nel mondo · %d · %s"%(n,it)]=["%s · %d · %s"%(PRE[i],n,tr[i]) for i in range(10)]
  a,lab,trl=BTN[n];f='manuali/antincendio-mondo-%s.html'%SLUG[n]
  k='<span class="tag ok">Pubblicato</span><a class="man-btn" href="%s">Leggi l\'articolo</a><a class="man-btn ghost" href="%s%s">%s</a>'%(f,f,a,lab)
  H[k]=['<span class="tag ok">%s</span><a class="man-btn" href="%s">%s</a><a class="man-btn ghost" href="%s%s">%s</a>'%(PUB[i],f,READ[i],f,a,trl[i]) for i in range(10)]
V=json.load(open(B+'/src/voci.json',encoding='utf-8'))
old={o['k'] for o in V}; nid=max(int(o['id'][1:]) for o in V)
src=[];tr={l:[] for l in L}
for o in N:
  if o['k'] in old: continue
  vals=T.get(o['k']) if o['m']!='html' else H.get(o['h'])
  if vals is None: continue
  nid+=1; o=dict(o); o['id']='v%04d'%nid; V.append(o); old.add(o['k'])
  src.append(o['id']+'\t'+o['h'])
  for i,l in enumerate(L): tr[l].append(o['id']+'\t'+vals[i])
json.dump(V,open(B+'/src/voci.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
open(B+'/src/p30.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p30.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
