# Pacchetto p39: scheda «Centrali nucleari: il manuale» (#prop-02 in #proposte, 14/12/2026).
# Uso: python3 strumenti/lingue/p39_nucleare.py   poi python3 strumenti/lingue/compila.py
import json,os,re
B=os.path.dirname(os.path.abspath(__file__))
L=['en','fr','de','es','pt','ru','ar','zh','ja','ko']
T1="Centrali nucleari: il manuale"
T2="Come funziona e come si progetta una centrale nucleare, dalle tipologie di reattore al calcestruzzo dell'edificio di contenimento, con i numeri su sicurezza, rifiuti e costi."
T3="Due parti e 28 capitoli: progettazione dal sito al collaudo, norme strutturali, qualità e certificazioni, controlli nei vari paesi, il caso Italia; poi la fisica del nocciolo, i mix design, le lezioni del MIT e le leggi paese per paese. Ogni dato ha la sua fonte e un segno di affidabilità: verificato, da confermare oppure opinione."
T={T1:["Nuclear power plants: the manual","Centrales nucléaires : le manuel","Kernkraftwerke: das Handbuch","Centrales nucleares: el manual","Centrais nucleares: o manual","Атомные электростанции: руководство","محطات الطاقة النووية: الدليل","核电站：手册","原子力発電所：マニュアル","원자력 발전소: 매뉴얼"],
T2:["How a nuclear power plant works and how it is designed, from reactor types to the concrete of the containment building, with the numbers on safety, waste and costs.",
"Comment fonctionne et comment se conçoit une centrale nucléaire, des types de réacteurs au béton du bâtiment de confinement, avec les chiffres sur la sûreté, les déchets et les coûts.",
"Wie ein Kernkraftwerk funktioniert und wie es geplant wird, von den Reaktortypen bis zum Beton des Containments, mit den Zahlen zu Sicherheit, Abfällen und Kosten.",
"Cómo funciona y cómo se proyecta una central nuclear, de los tipos de reactor al hormigón del edificio de contención, con las cifras de seguridad, residuos y costes.",
"Como funciona e como se projeta uma central nuclear, dos tipos de reator ao betão do edifício de contenção, com os números sobre segurança, resíduos e custos.",
"Как работает и как проектируется АЭС: от типов реакторов до бетона защитной оболочки, с цифрами о безопасности, отходах и стоимости.",
"كيف تعمل محطة الطاقة النووية وكيف تُصمَّم، من أنواع المفاعلات إلى خرسانة مبنى الاحتواء، مع الأرقام عن الأمان والنفايات والتكاليف.",
"核电站如何运行、如何设计：从反应堆类型到安全壳的混凝土，并附有安全、废物和成本的数据。",
"原子力発電所の仕組みと設計：炉型から格納容器のコンクリートまで、安全性・廃棄物・コストの数字とともに。",
"원자력 발전소가 어떻게 작동하고 어떻게 설계되는지: 원자로 유형부터 격납 건물의 콘크리트까지, 안전·폐기물·비용에 관한 수치와 함께."],
T3:["Two parts and 28 chapters: design from site to commissioning, structural codes, quality and certification, inspections in different countries, the case of Italy; then the physics of the core, mix designs, the MIT lectures and the laws country by country. Every figure has its source and a reliability mark: verified, to be confirmed or opinion.",
"Deux parties et 28 chapitres : la conception du site à la mise en service, les normes structurelles, la qualité et les certifications, les contrôles selon les pays, le cas de l'Italie ; puis la physique du cœur, les formulations de béton, les cours du MIT et les lois pays par pays. Chaque donnée a sa source et un signe de fiabilité : vérifiée, à confirmer ou opinion.",
"Zwei Teile und 28 Kapitel: Planung vom Standort bis zur Inbetriebnahme, Tragwerksnormen, Qualität und Zertifizierungen, Kontrollen in verschiedenen Ländern, der Fall Italien; dann die Physik des Reaktorkerns, Betonrezepturen, die Vorlesungen des MIT und die Gesetze Land für Land. Jede Angabe hat ihre Quelle und ein Zuverlässigkeitszeichen: geprüft, noch zu bestätigen oder Meinung.",
"Dos partes y 28 capítulos: proyecto del emplazamiento a la puesta en servicio, normas estructurales, calidad y certificaciones, controles en distintos países, el caso de Italia; después la física del núcleo, las dosificaciones del hormigón, las clases del MIT y las leyes país por país. Cada dato tiene su fuente y una marca de fiabilidad: verificado, por confirmar u opinión.",
"Duas partes e 28 capítulos: projeto do local ao comissionamento, normas estruturais, qualidade e certificações, controlos nos vários países, o caso de Itália; depois a física do núcleo, as composições do betão, as aulas do MIT e as leis país a país. Cada dado tem a sua fonte e um sinal de fiabilidade: verificado, a confirmar ou opinião.",
"Две части и 28 глав: проектирование от площадки до ввода в эксплуатацию, строительные нормы, качество и сертификация, контроль в разных странах, случай Италии; затем физика активной зоны, составы бетона, лекции MIT и законы по странам. У каждого показателя есть источник и знак надёжности: проверено, требует подтверждения или мнение.",
"جزءان و28 فصلًا: التصميم من الموقع حتى التشغيل، والمعايير الإنشائية، والجودة والشهادات، والرقابة في مختلف البلدان، وحالة إيطاليا؛ ثم فيزياء قلب المفاعل، وتركيبات الخرسانة، ومحاضرات MIT، والقوانين بلدًا بلدًا. لكل معلومة مصدرها وعلامة موثوقية: موثّقة، أو تحتاج إلى تأكيد، أو رأي.",
"两部分共 28 章：从选址到调试的设计、结构规范、质量与认证、各国的检查制度、意大利的情况；然后是堆芯物理、混凝土配合比、MIT 的课程以及各国的法律。每个数据都有来源和可靠性标记：已核实、待确认或观点。",
"2 部 28 章：立地から試運転までの設計、構造基準、品質と認証、国ごとの検査、イタリアの事例。続いて炉心の物理、コンクリートの配合、MIT の講義、国ごとの法律。各データには出典と信頼性の印（確認済み・要確認・意見）を付けている。",
"두 부분 28개 장: 부지 선정부터 시운전까지의 설계, 구조 기준, 품질과 인증, 나라별 검사, 이탈리아의 사례; 이어서 노심 물리, 콘크리트 배합, MIT 강의, 나라별 법률. 모든 수치에는 출처와 신뢰도 표시(검증됨, 확인 필요, 의견)가 붙어 있다."]}
PUB=["Published","Publié","Veröffentlicht","Publicado","Publicado","Опубликовано","منشور","已发布","公開済み","게시됨"]
RD=["Read the manual","Lire le manuel","Handbuch lesen","Leer el manual","Ler o manual","Читать руководство","اقرأ الدليل","阅读手册","マニュアルを読む","매뉴얼 읽기"]
IT=["The case of Italy","Le cas de l'Italie","Der Fall Italien","El caso de Italia","O caso de Itália","Случай Италии","حالة إيطاليا","意大利的情况","イタリアの事例","이탈리아의 사례"]
F='<span class="tag ok">%s</span><a class="man-btn" href="manuali/centrali-nucleari.html">%s</a><a class="man-btn ghost" href="manuali/centrali-nucleari.html#17-sezione-italia">%s</a>'
H={F%('Pubblicato','Leggi il manuale','Il caso Italia'):[F%(PUB[i],RD[i],IT[i]) for i in range(10)]}
V=json.load(open(B+'/src/voci.json',encoding='utf-8'))
old={o['k'] for o in V}; nid=max(int(o['id'][1:]) for o in V)
src=[];tr={l:[] for l in L}
def add(k,h,m,tag,vals):
    global nid
    if k in old: return
    nid+=1; i='v%04d'%nid; V.append({'k':k,'m':m,'h':h,'tag':tag,'id':i}); old.add(k)
    src.append(i+'\t'+h)
    for j,l in enumerate(L): tr[l].append(i+'\t'+vals[j])
add(T1,T1,'text','H4',T[T1]); add(T2,T2,'text','P',T[T2]); add(T3,T3,'text','P',T[T3])
for h,v in H.items(): add(re.sub(r'<[^>]+>','',h),h,'html','P',v)
json.dump(V,open(B+'/src/voci.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
open(B+'/src/p39.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p39.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
