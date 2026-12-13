# Pacchetto p35: Portfolio in due parti (Il mio lavoro, Progetti personali con Claude), 13/12/2026.
# Uso: python3 strumenti/lingue/p35_portfolio.py <estratto.json>  (uscita di extract.js). Scrive solo le voci nuove in p35.
import json,sys,os
B=os.path.dirname(os.path.abspath(__file__))
L=['en','fr','de','es','pt','ru','ar','zh','ja','ko']
N=json.load(open(sys.argv[1],encoding='utf-8'))
T={
"Due parti: il mio lavoro, cioè i progetti a cui ho lavorato e quelli su cui sto lavorando adesso, e i progetti personali che costruisco con Claude, con il link per usarli o scaricarli quando sono pronti.":[
"Two parts: my work, meaning the projects I have worked on and those I am working on now, and the personal projects I build with Claude, with a link to use or download them when they are ready.",
"Deux parties : mon travail, c'est-à-dire les projets sur lesquels j'ai travaillé et ceux sur lesquels je travaille en ce moment, et les projets personnels que je construis avec Claude, avec le lien pour les utiliser ou les télécharger quand ils sont prêts.",
"Zwei Teile: meine Arbeit, also die Projekte, an denen ich gearbeitet habe und an denen ich gerade arbeite, und die persönlichen Projekte, die ich mit Claude baue, mit dem Link zum Nutzen oder Herunterladen, sobald sie fertig sind.",
"Dos partes: mi trabajo, es decir, los proyectos en los que he trabajado y en los que trabajo ahora, y los proyectos personales que construyo con Claude, con el enlace para usarlos o descargarlos cuando estén listos.",
"Duas partes: o meu trabalho, ou seja, os projetos em que trabalhei e aqueles em que estou a trabalhar agora, e os projetos pessoais que construo com o Claude, com o link para os usar ou descarregar quando estiverem prontos.",
"Две части: моя работа — проекты, над которыми я работал и работаю сейчас, — и личные проекты, которые я создаю с Claude, со ссылкой, чтобы пользоваться ими или скачать, когда они будут готовы.",
"قسمان: عملي، أي المشاريع التي عملت عليها والتي أعمل عليها الآن، والمشاريع الشخصية التي أبنيها مع Claude، مع رابط لاستخدامها أو تنزيلها عندما تكون جاهزة.",
"分两部分：我的工作，即我参与过和正在进行的项目；以及我用 Claude 做的个人项目，完成后附上使用或下载链接。",
"二つのパート：私の仕事（関わったプロジェクトと現在取り組んでいるプロジェクト）と、Claude と作っている個人プロジェクト。完成したものには利用・ダウンロード用のリンクを付ける。",
"두 부분: 내 일, 즉 참여했던 프로젝트와 지금 진행 중인 프로젝트, 그리고 Claude와 함께 만드는 개인 프로젝트. 준비되면 사용하거나 내려받을 수 있는 링크를 단다."],
"Il mio lavoro":["My work","Mon travail","Meine Arbeit","Mi trabajo","O meu trabalho","Моя работа","عملي","我的工作","私の仕事","내 일"],
"I progetti a cui ho lavorato e quelli su cui sto lavorando adesso, con la fase in cui si trovano.":["The projects I have worked on and those I am working on now, with the stage each one is at.","Les projets sur lesquels j'ai travaillé et ceux en cours, avec l'étape où ils en sont.","Die Projekte, an denen ich gearbeitet habe und gerade arbeite, mit ihrer aktuellen Phase.","Los proyectos en los que he trabajado y los que tengo en marcha, con la fase en que se encuentran.","Os projetos em que trabalhei e os que estão em curso, com a fase em que se encontram.","Проекты, над которыми я работал и работаю сейчас, с указанием этапа.","المشاريع التي عملت عليها والتي أعمل عليها الآن، مع المرحلة التي بلغتها.","我参与过和正在进行的项目，以及各自所处的阶段。","関わったプロジェクトと進行中のプロジェクト、それぞれの段階。","참여했던 프로젝트와 진행 중인 프로젝트, 그리고 각각의 단계."],
"Progetti personali con Claude":["Personal projects with Claude","Projets personnels avec Claude","Persönliche Projekte mit Claude","Proyectos personales con Claude","Projetos pessoais com o Claude","Личные проекты с Claude","مشاريع شخصية مع Claude","用 Claude 做的个人项目","Claude との個人プロジェクト","Claude와 함께하는 개인 프로젝트"],
"Siti, programmi e app che costruisco con Claude: per ognuno lo stato e, quando è pronto, il link per usarlo o scaricarlo.":["Websites, programs and apps I build with Claude: for each one, its status and, when it is ready, the link to use or download it.","Sites, logiciels et applications que je construis avec Claude : pour chacun, l'état d'avancement et, quand il est prêt, le lien pour l'utiliser ou le télécharger.","Websites, Programme und Apps, die ich mit Claude baue: zu jedem der Stand und, sobald fertig, der Link zum Nutzen oder Herunterladen.","Sitios, programas y apps que construyo con Claude: de cada uno, el estado y, cuando está listo, el enlace para usarlo o descargarlo.","Sites, programas e apps que construo com o Claude: para cada um, o estado e, quando estiver pronto, o link para o usar ou descarregar.","Сайты, программы и приложения, которые я создаю с Claude: для каждого — статус и, когда он готов, ссылка, чтобы пользоваться или скачать.","مواقع وبرامج وتطبيقات أبنيها مع Claude: لكل منها حالته، ورابط لاستخدامه أو تنزيله عندما يكون جاهزًا.","我用 Claude 做的网站、程序和应用：每个都标明进度，完成后附上使用或下载链接。","Claude と作っているサイト、ソフトウェア、アプリ。それぞれの状況と、完成したら利用・ダウンロード用のリンク。","Claude와 함께 만드는 웹사이트, 프로그램, 앱: 각각의 진행 상황과 준비되면 사용하거나 내려받을 수 있는 링크."],
"Sito · rassegna":["Website · news review","Site · revue","Website · Rundschau","Sitio · reseña","Site · resenha","Сайт · обзор","موقع · نشرة","网站 · 资讯","サイト · ニュース","사이트 · 뉴스"],
"La rassegna mondiale sul BIM che stai leggendo: notizie con la fonte, BIM Accademia, manuali e articoli, in 11 lingue.":["The worldwide BIM review you are reading: news with sources, BIM Academy, manuals and articles, in 11 languages.","La revue mondiale sur le BIM que vous lisez : actualités sourcées, BIM Académie, manuels et articles, en 11 langues.","Die weltweite BIM-Rundschau, die du gerade liest: Nachrichten mit Quelle, BIM-Akademie, Handbücher und Artikel, in 11 Sprachen.","La reseña mundial sobre BIM que estás leyendo: noticias con fuente, BIM Academia, manuales y artículos, en 11 idiomas.","A resenha mundial sobre BIM que estás a ler: notícias com fonte, BIM Academia, manuais e artigos, em 11 línguas.","Всемирный обзор BIM, который вы читаете: новости с источниками, BIM-академия, руководства и статьи на 11 языках.","النشرة العالمية حول BIM التي تقرؤها: أخبار مع مصادرها، وأكاديمية BIM، وأدلة ومقالات، بـ 11 لغة.","你正在阅读的全球 BIM 资讯：附来源的新闻、BIM 学院、手册和文章，共 11 种语言。","いま読んでいる世界の BIM ニュース：出典付きのニュース、BIM アカデミー、マニュアルと記事を 11 言語で。","지금 읽고 있는 세계 BIM 뉴스: 출처가 있는 뉴스, BIM 아카데미, 매뉴얼과 글을 11개 언어로."],
"Matematica":["Mathematics","Mathématiques","Mathematik","Matemáticas","Matemática","Математика","الرياضيات","数学","数学","수학"],
"Il progetto sulla matematica":["The mathematics project","Le projet sur les mathématiques","Das Mathematik-Projekt","El proyecto de matemáticas","O projeto de matemática","Проект по математике","مشروع الرياضيات","数学项目","数学のプロジェクト","수학 프로젝트"],
"Un progetto personale dedicato alla matematica.":["A personal project devoted to mathematics.","Un projet personnel consacré aux mathématiques.","Ein persönliches Projekt rund um die Mathematik.","Un proyecto personal dedicado a las matemáticas.","Um projeto pessoal dedicado à matemática.","Личный проект, посвящённый математике.","مشروع شخصي مخصص للرياضيات.","一个关于数学的个人项目。","数学をテーマにした個人プロジェクト。","수학을 주제로 한 개인 프로젝트."],
"Musica · software":["Music · software","Musique · logiciel","Musik · Software","Música · software","Música · software","Музыка · программа","موسيقى · برنامج","音乐 · 软件","音楽 · ソフトウェア","음악 · 소프트웨어"],
"Il software per l'effettistica":["The effects software","Le logiciel d'effets","Die Effekt-Software","El software de efectos","O software de efeitos","Программа для эффектов","برنامج المؤثرات","效果器软件","エフェクトのソフトウェア","이펙트 소프트웨어"],
"Un software per gli effetti di chitarra e basso.":["Software for guitar and bass effects.","Un logiciel pour les effets de guitare et de basse.","Eine Software für Gitarren- und Basseffekte.","Un software para efectos de guitarra y bajo.","Um software para efeitos de guitarra e baixo.","Программа для гитарных и басовых эффектов.","برنامج لمؤثرات الغيتار والباص.","用于吉他和贝斯效果的软件。","ギターとベースのエフェクト用ソフトウェア。","기타와 베이스 이펙트용 소프트웨어."],
"Impianti · software":["Building services · software","Installations · logiciel","Haustechnik · Software","Instalaciones · software","Instalações · software","Инженерные системы · программа","التمديدات · برنامج","机电 · 软件","設備 · ソフトウェア","설비 · 소프트웨어"],
"Il software per disegnare gli impianti":["The software for drawing building services","Le logiciel pour dessiner les installations","Die Software zum Zeichnen der Haustechnik","El software para dibujar las instalaciones","O software para desenhar as instalações","Программа для черчения инженерных систем","برنامج لرسم التمديدات","绘制机电系统的软件","設備を描くためのソフトウェア","설비 도면용 소프트웨어"],
"Uno strumento per disegnare gli impianti.":["A tool for drawing building services.","Un outil pour dessiner les installations.","Ein Werkzeug zum Zeichnen der Haustechnik.","Una herramienta para dibujar las instalaciones.","Uma ferramenta para desenhar as instalações.","Инструмент для черчения инженерных систем.","أداة لرسم التمديدات.","一个绘制机电系统的工具。","設備を描くためのツール。","설비를 그리는 도구."],
"Lingue · app":["Languages · app","Langues · application","Sprachen · App","Idiomas · app","Línguas · app","Языки · приложение","لغات · تطبيق","语言 · 应用","語学 · アプリ","언어 · 앱"],
"L'app per il giapponese":["The Japanese app","L'application pour le japonais","Die Japanisch-App","La app de japonés","A app de japonês","Приложение для японского","تطبيق اليابانية","日语应用","日本語のアプリ","일본어 앱"],
"Un'app per studiare il giapponese.":["An app for studying Japanese.","Une application pour apprendre le japonais.","Eine App zum Japanischlernen.","Una app para estudiar japonés.","Uma app para estudar japonês.","Приложение для изучения японского.","تطبيق لتعلم اليابانية.","学习日语的应用。","日本語を学ぶためのアプリ。","일본어 공부용 앱."],
"L'app per il tedesco":["The German app","L'application pour l'allemand","Die Deutsch-App","La app de alemán","A app de alemão","Приложение для немецкого","تطبيق الألمانية","德语应用","ドイツ語のアプリ","독일어 앱"],
"Un'app per studiare il tedesco.":["An app for studying German.","Une application pour apprendre l'allemand.","Eine App zum Deutschlernen.","Una app para estudiar alemán.","Uma app para estudar alemão.","Приложение для изучения немецкого.","تطبيق لتعلم الألمانية.","学习德语的应用。","ドイツ語を学ぶためのアプリ。","독일어 공부용 앱."],
"Il mio lavoro e i progetti con Claude":["My work and projects with Claude","Mon travail et mes projets avec Claude","Meine Arbeit und Projekte mit Claude","Mi trabajo y los proyectos con Claude","O meu trabalho e os projetos com o Claude","Моя работа и проекты с Claude","عملي والمشاريع مع Claude","我的工作与 Claude 项目","私の仕事と Claude とのプロジェクト","내 일과 Claude 프로젝트"],
"Il mio lavoro e i progetti personali con Claude":["My work and personal projects with Claude","Mon travail et mes projets personnels avec Claude","Meine Arbeit und persönliche Projekte mit Claude","Mi trabajo y los proyectos personales con Claude","O meu trabalho e os projetos pessoais com o Claude","Моя работа и личные проекты с Claude","عملي والمشاريع الشخصية مع Claude","我的工作与用 Claude 做的个人项目","私の仕事と Claude との個人プロジェクト","내 일과 Claude와 함께하는 개인 프로젝트"],
}
WP=["Work in progress"]*10
INP=["In preparation.","En préparation.","In Vorbereitung.","En preparación.","Em preparação.","В подготовке.","قيد الإعداد.","准备中。","準備中。","준비 중."]
PUB=["Published","Publié","Veröffentlicht","Publicado","Publicado","Опубликовано","منشور","已发布","公開済み","게시됨"]
HOME=["Go to the home page","Aller à l'accueil","Zur Startseite","Ir al inicio","Ir para o início","На главную","إلى الصفحة الرئيسية","返回首页","ホームへ","홈으로"]
H={'<span class="tag">Work in progress</span> In preparazione.':['<span class="tag">Work in progress</span> %s'%INP[i] for i in range(10)],
   '<span class="tag ok">Pubblicato</span><a class="man-btn" href="#home">Vai alla home</a>':['<span class="tag ok">%s</span><a class="man-btn" href="#home">%s</a>'%(PUB[i],HOME[i]) for i in range(10)]}
V=json.load(open(B+'/src/voci.json',encoding='utf-8'))
old={o['k'] for o in V}; nid=max(int(o['id'][1:]) for o in V)
src=[];tr={l:[] for l in L}
seen=set()
for o in N:
  if o['k'] in old or o['k'] in seen: continue
  vals=T.get(o['k']) if o['m']!='html' else H.get(o['h'])
  if vals is None: continue
  seen.add(o['k']); nid+=1; o=dict(o); o['id']='v%04d'%nid; V.append(o); old.add(o['k'])
  src.append(o['id']+'\t'+o['h'])
  for i,l in enumerate(L): tr[l].append(o['id']+'\t'+vals[i])
json.dump(V,open(B+'/src/voci.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
open(B+'/src/p35.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p35.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
