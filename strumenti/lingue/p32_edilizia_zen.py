# Pacchetto p32: scheda «Il futuro dell'edilizia è Zen» (#studio-zen, Nello studio → Riflessioni).
# Uso: python3 strumenti/lingue/p32_edilizia_zen.py <estratto.json>  (uscita di extract.js). Scrive solo le voci nuove in p32.
import json,sys,os
B=os.path.dirname(os.path.abspath(__file__))
L=['en','fr','de','es','pt','ru','ar','zh','ja','ko']
N=json.load(open(sys.argv[1],encoding='utf-8'))
PUB=["Published","Publié","Veröffentlicht","Publicado","Publicado","Опубликовано","منشور","已发布","公開済み","게시됨"]
READ=["Read the article","Lire l'article","Artikel lesen","Leer el artículo","Ler o artigo","Читать статью","اقرأ المقال","阅读文章","記事を読む","글 읽기"]
NOR=["The laws","Les normes","Die Normen","Las normas","As normas","Нормы","القوانين","相关法规","法令","관련 법규"]
T={
"Il futuro dell'edilizia è Zen":["The future of building is Zen","L'avenir de la construction est zen","Die Zukunft des Bauens ist Zen","El futuro de la construcción es zen","O futuro da construção é zen","Будущее строительства — дзен","مستقبل البناء هو الزن","建筑的未来是禅","建築の未来は禅","건축의 미래는 선(禅)이다"],
"Che cos'è la casa, il proprio posto nel mondo, e perché in Giappone le case durano in media trent'anni mentre in Italia pensiamo per sempre.":[
"What a home is, one's place in the world, and why in Japan houses last thirty years on average while in Italy we think in terms of forever.",
"Ce qu'est la maison, sa propre place dans le monde, et pourquoi au Japon les maisons durent en moyenne trente ans alors qu'en Italie on pense pour toujours.",
"Was ein Zuhause ist, der eigene Platz in der Welt, und warum Häuser in Japan im Schnitt dreißig Jahre halten, während man in Italien für immer denkt.",
"Qué es la casa, el propio lugar en el mundo, y por qué en Japón las casas duran de media treinta años mientras en Italia pensamos para siempre.",
"O que é a casa, o próprio lugar no mundo, e por que no Japão as casas duram em média trinta anos enquanto na Itália pensamos para sempre.",
"Что такое дом, своё место в мире и почему в Японии дома служат в среднем тридцать лет, а в Италии мы думаем «навсегда».",
"ما هو البيت، ومكان المرء في العالم، ولماذا تدوم البيوت في اليابان ثلاثين عامًا في المتوسط بينما نفكر في إيطاليا بمنطق الأبدية.",
"什么是家、自己在世界上的位置，以及为什么日本的房子平均只用三十年，而在意大利我们想的是永远。",
"家とは何か、世界の中の自分の居場所とは何か。そして、なぜ日本の家は平均三十年で建て替えられ、イタリアでは「永遠」を前提に考えるのか。",
"집이란 무엇인가, 세상 속 나의 자리는 어디인가, 그리고 왜 일본의 집은 평균 30년이면 사라지는데 이탈리아에서는 영원을 생각하는가."],
"Una riflessione lunga e critica: Ise e Renzo Piano, Okakura e Tanizaki, Heidegger e Bachelard, le eredità e le disuguaglianze, Bolzano e Vienna, il decreto Salva-casa e la città dei 15 minuti. Con le norme, dai diritti umani alla Riforma Abitare 2025 dell'Alto Adige, e la mia tesi: ricostruire, progettando sapendo che ogni edificio finirà.":[
"A long, critical essay: Ise and Renzo Piano, Okakura and Tanizaki, Heidegger and Bachelard, inheritance and inequality, Bolzano and Vienna, Italy's «Salva-casa» decree and the 15-minute city. With the laws, from human rights to South Tyrol's 2025 housing reform, and my thesis: rebuild, designing in the knowledge that every building will come to an end.",
"Une réflexion longue et critique : Ise et Renzo Piano, Okakura et Tanizaki, Heidegger et Bachelard, l'héritage et les inégalités, Bolzano et Vienne, le décret italien « Salva-casa » et la ville du quart d'heure. Avec les normes, des droits de l'homme à la réforme du logement 2025 du Haut-Adige, et ma thèse : reconstruire, en concevant chaque bâtiment en sachant qu'il aura une fin.",
"Eine lange, kritische Betrachtung: Ise und Renzo Piano, Okakura und Tanizaki, Heidegger und Bachelard, Erbe und Ungleichheit, Bozen und Wien, das italienische Dekret „Salva-casa“ und die 15-Minuten-Stadt. Mit den Normen, von den Menschenrechten bis zur Südtiroler Wohnreform 2025, und meiner These: neu bauen und dabei planen im Wissen, dass jedes Gebäude ein Ende hat.",
"Una reflexión larga y crítica: Ise y Renzo Piano, Okakura y Tanizaki, Heidegger y Bachelard, la herencia y las desigualdades, Bolzano y Viena, el decreto italiano «Salva-casa» y la ciudad de los 15 minutos. Con las normas, de los derechos humanos a la reforma de la vivienda 2025 del Alto Adigio, y mi tesis: reconstruir, proyectando con la conciencia de que todo edificio terminará.",
"Uma reflexão longa e crítica: Ise e Renzo Piano, Okakura e Tanizaki, Heidegger e Bachelard, a herança e as desigualdades, Bolzano e Viena, o decreto italiano «Salva-casa» e a cidade dos 15 minutos. Com as normas, dos direitos humanos à reforma da habitação 2025 do Alto Ádige, e a minha tese: reconstruir, projetando com a consciência de que todo edifício terá um fim.",
"Длинное критическое эссе: Исэ и Ренцо Пьяно, Окакура и Танидзаки, Хайдеггер и Башляр, наследство и неравенство, Больцано и Вена, итальянский декрет «Salva-casa» и город 15 минут. С нормами — от прав человека до жилищной реформы Южного Тироля 2025 года — и моим тезисом: строить заново, проектируя с пониманием, что у каждого здания есть конец.",
"تأمل طويل ونقدي: إيسه ورينزو بيانو، أوكاكورا وتانيزاكي، هايدغر وباشلار، الإرث وعدم المساواة، بولزانو وفيينا، المرسوم الإيطالي «Salva-casa» ومدينة الخمس عشرة دقيقة. مع القوانين، من حقوق الإنسان إلى إصلاح السكن لعام 2025 في جنوب تيرول، وأطروحتي: إعادة البناء، والتصميم مع العلم أن لكل مبنى نهاية.",
"一篇长篇批判性思考：伊势与伦佐·皮亚诺、冈仓天心与谷崎润一郎、海德格尔与巴什拉、遗产与不平等、博尔扎诺与维也纳、意大利《Salva-casa》法令与15分钟城市。附相关法规，从人权到南蒂罗尔2025年住房改革，以及我的观点：重建，并在设计时就知道每座建筑都会终结。",
"長く批判的な考察：伊勢とレンゾ・ピアノ、岡倉天心と谷崎潤一郎、ハイデッガーとバシュラール、相続と格差、ボルツァーノとウィーン、イタリアの「Salva-casa」法令と15分都市。人権から南チロルの2025年住宅改革までの法令と、私の主張――建物にはいつか終わりが来ると知った上で設計し、建て直すこと。",
"길고 비판적인 성찰: 이세와 렌조 피아노, 오카쿠라와 다니자키, 하이데거와 바슐라르, 상속과 불평등, 볼차노와 빈, 이탈리아의 「Salva-casa」 법령과 15분 도시. 인권에서 남티롤 2025년 주택 개혁까지의 법규, 그리고 나의 주장: 모든 건물에는 끝이 있다는 것을 알고 설계하며 다시 짓자."],
}
f='manuali/futuro-edilizia-zen.html'
k='<span class="tag ok">Pubblicato</span><a class="man-btn" href="%s">Leggi l\'articolo</a><a class="man-btn ghost" href="%s#c-norme">Le norme</a>'%(f,f)
H={k:['<span class="tag ok">%s</span><a class="man-btn" href="%s">%s</a><a class="man-btn ghost" href="%s#c-norme">%s</a>'%(PUB[i],f,READ[i],f,NOR[i]) for i in range(10)]}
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
open(B+'/src/p32.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p32.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
