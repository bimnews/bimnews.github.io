# Pacchetto p36: scheda «Japan Hero» (app di giapponese, con le istruzioni per installarla) e scheda «Il software BIM» nel Portfolio, 13/12/2026.
# Uso: python3 strumenti/lingue/p36_japan_hero.py <estratto.json>. Le voci di menu dei dispositivi non sono citate alla lettera nelle altre lingue.
import json,sys,os
B=os.path.dirname(os.path.abspath(__file__))
L=['en','fr','de','es','pt','ru','ar','zh','ja','ko']
N=json.load(open(sys.argv[1],encoding='utf-8'))
U='https://japan-hero.marco-scigliuolo.workers.dev'
T={
"Il viaggio dal primo hiragana al JLPT N1: gratis, funziona anche senza connessione e non raccoglie dati.":["The journey from your first hiragana to JLPT N1: free, works offline too and collects no data.","Le voyage du premier hiragana au JLPT N1 : gratuit, fonctionne aussi hors ligne et ne collecte aucune donnée.","Die Reise vom ersten Hiragana bis JLPT N1: kostenlos, funktioniert auch offline und sammelt keine Daten.","El viaje del primer hiragana al JLPT N1: gratis, funciona también sin conexión y no recoge datos.","A viagem do primeiro hiragana ao JLPT N1: grátis, funciona também sem ligação e não recolhe dados.","Путь от первой хираганы до JLPT N1: бесплатно, работает и без интернета и не собирает данные.","الرحلة من أول هيراغانا إلى JLPT N1: مجانية، تعمل أيضًا دون اتصال ولا تجمع أي بيانات.","从第一个平假名到 JLPT N1 的旅程：免费，离线也能用，不收集任何数据。","最初のひらがなから JLPT N1 までの旅。無料で、オフラインでも使え、データを集めない。","첫 히라가나부터 JLPT N1까지의 여정: 무료이고, 오프라인에서도 작동하며, 데이터를 수집하지 않는다."],
"Come installarla":["How to install it","Comment l'installer","So installierst du sie","Cómo instalarla","Como instalar","Как установить","طريقة التثبيت","如何安装","インストール方法","설치 방법"],
"Dopo il primo avvio l'app si apre dalla sua icona, come le altre, e funziona anche offline.":["After the first launch the app opens from its icon, like any other, and also works offline.","Après le premier lancement, l'application s'ouvre depuis son icône, comme les autres, et fonctionne aussi hors ligne.","Nach dem ersten Start öffnet sich die App wie jede andere über ihr Symbol und funktioniert auch offline.","Tras el primer inicio, la app se abre desde su icono, como las demás, y funciona también sin conexión.","Depois do primeiro arranque, a app abre-se pelo seu ícone, como as outras, e funciona também offline.","После первого запуска приложение открывается со своего значка, как любое другое, и работает без интернета.","بعد التشغيل الأول يُفتح التطبيق من أيقونته مثل أي تطبيق آخر، ويعمل أيضًا دون اتصال.","首次启动后，应用可以像其他应用一样从图标打开，离线也能使用。","初回起動のあとは、ほかのアプリと同じくアイコンから開け、オフラインでも動く。","처음 실행한 뒤에는 다른 앱처럼 아이콘으로 열리고 오프라인에서도 작동한다."],
"Il software BIM":["The BIM software","Le logiciel BIM","Die BIM-Software","El software BIM","O software BIM","Программа для BIM","برنامج BIM","BIM 软件","BIM ソフトウェア","BIM 소프트웨어"],
"Un progetto sul BIM con strumenti liberi, per Revit e per Civil.":["A BIM project with free tools, for Revit and for Civil.","Un projet BIM avec des outils libres, pour Revit et pour Civil.","Ein BIM-Projekt mit freien Werkzeugen, für Revit und für Civil.","Un proyecto BIM con herramientas libres, para Revit y para Civil.","Um projeto BIM com ferramentas livres, para o Revit e para o Civil.","Проект BIM со свободными инструментами для Revit и Civil.","مشروع BIM بأدوات حرة، لـ Revit ولـ Civil.","一个使用自由工具的 BIM 项目，面向 Revit 和 Civil。","Revit と Civil のための、自由なツールを使った BIM プロジェクト。","Revit와 Civil을 위한, 자유 도구를 활용한 BIM 프로젝트."],
"BIM · software":["BIM · software","BIM · logiciel","BIM · Software","BIM · software","BIM · software","BIM · программа","BIM · برنامج","BIM · 软件","BIM · ソフトウェア","BIM · 소프트웨어"],
}
PUB=["Published","Publié","Veröffentlicht","Publicado","Publicado","Опубликовано","منشور","已发布","公開済み","게시됨"]
OPEN=["Open the app ↗","Ouvrir l'application ↗","App öffnen ↗","Abrir la app ↗","Abrir a app ↗","Открыть приложение ↗","افتح التطبيق ↗","打开应用 ↗","アプリを開く ↗","앱 열기 ↗"]
AND=["<b>Android</b> (phone and tablet): open the link in Chrome, tap the ⋮ menu and choose the option to install the app or add it to the home screen.",
"<b>Android</b> (téléphone et tablette) : ouvrez le lien avec Chrome, touchez le menu ⋮ et choisissez l'option pour installer l'application ou l'ajouter à l'écran d'accueil.",
"<b>Android</b> (Smartphone und Tablet): Link in Chrome öffnen, auf das Menü ⋮ tippen und die Option zum Installieren der App bzw. zum Hinzufügen zum Startbildschirm wählen.",
"<b>Android</b> (teléfono y tableta): abre el enlace con Chrome, toca el menú ⋮ y elige la opción para instalar la app o añadirla a la pantalla de inicio.",
"<b>Android</b> (telemóvel e tablet): abre o link no Chrome, toca no menu ⋮ e escolhe a opção para instalar a app ou adicioná-la ao ecrã principal.",
"<b>Android</b> (телефон и планшет): откройте ссылку в Chrome, нажмите меню ⋮ и выберите установку приложения или добавление на главный экран.",
"<b>Android</b> (الهاتف والجهاز اللوحي): افتح الرابط في Chrome، واضغط على القائمة ⋮ واختر تثبيت التطبيق أو إضافته إلى الشاشة الرئيسية.",
"<b>Android</b>（手机和平板）：用 Chrome 打开链接，点按 ⋮ 菜单，选择安装应用或添加到主屏幕。",
"<b>Android</b>（スマートフォンとタブレット）：Chrome でリンクを開き、⋮ メニューからアプリのインストール、またはホーム画面への追加を選ぶ。",
"<b>Android</b>(휴대폰과 태블릿): Chrome으로 링크를 열고 ⋮ 메뉴에서 앱 설치 또는 홈 화면에 추가를 고른다."]
IOS=["<b>iPhone and iPad</b>: open the link in Safari, tap the Share button and choose «Add to Home Screen».",
"<b>iPhone et iPad</b> : ouvrez le lien avec Safari, touchez le bouton Partager et choisissez « Sur l'écran d'accueil ».",
"<b>iPhone und iPad</b>: Link in Safari öffnen, auf Teilen tippen und „Zum Home-Bildschirm“ wählen.",
"<b>iPhone y iPad</b>: abre el enlace con Safari, toca el botón Compartir y elige «Añadir a pantalla de inicio».",
"<b>iPhone e iPad</b>: abre o link no Safari, toca no botão Partilhar e escolhe «Adicionar ao ecrã principal».",
"<b>iPhone и iPad</b>: откройте ссылку в Safari, нажмите «Поделиться» и выберите «На экран «Домой»».",
"<b>iPhone وiPad</b>: افتح الرابط في Safari، واضغط على زر المشاركة واختر الإضافة إلى الشاشة الرئيسية.",
"<b>iPhone 和 iPad</b>：用 Safari 打开链接，点按“共享”按钮，选择“添加到主屏幕”。",
"<b>iPhone と iPad</b>：Safari でリンクを開き、共有ボタンから「ホーム画面に追加」を選ぶ。",
"<b>iPhone과 iPad</b>: Safari로 링크를 열고 공유 버튼을 눌러 ‘홈 화면에 추가’를 고른다."]
PC=["<b>Computer</b> (Windows, Mac, Linux): open the link in Chrome or Edge and click the install icon in the address bar, or open the menu and choose to install Japan Hero. On a Mac with Safari: File menu, «Add to Dock».",
"<b>Ordinateur</b> (Windows, Mac, Linux) : ouvrez le lien avec Chrome ou Edge et cliquez sur l'icône d'installation dans la barre d'adresse, ou ouvrez le menu et choisissez d'installer Japan Hero. Sur Mac avec Safari : menu Fichier, « Ajouter au Dock ».",
"<b>Computer</b> (Windows, Mac, Linux): Link in Chrome oder Edge öffnen und auf das Installationssymbol in der Adressleiste klicken oder im Menü Japan Hero installieren. Auf dem Mac mit Safari: Menü Ablage, „Zum Dock hinzufügen“.",
"<b>Ordenador</b> (Windows, Mac, Linux): abre el enlace con Chrome o Edge y haz clic en el icono de instalación de la barra de direcciones, o abre el menú y elige instalar Japan Hero. En Mac con Safari: menú Archivo, «Añadir al Dock».",
"<b>Computador</b> (Windows, Mac, Linux): abre o link no Chrome ou no Edge e clica no ícone de instalação na barra de endereço, ou abre o menu e escolhe instalar o Japan Hero. No Mac com o Safari: menu Ficheiro, «Adicionar à Dock».",
"<b>Компьютер</b> (Windows, Mac, Linux): откройте ссылку в Chrome или Edge и нажмите значок установки в адресной строке либо выберите в меню установку Japan Hero. На Mac в Safari: меню «Файл», «Добавить в Dock».",
"<b>الحاسوب</b> (Windows وMac وLinux): افتح الرابط في Chrome أو Edge وانقر أيقونة التثبيت في شريط العنوان، أو افتح القائمة واختر تثبيت Japan Hero. على Mac مع Safari: قائمة ملف، ثم الإضافة إلى Dock.",
"<b>电脑</b>（Windows、Mac、Linux）：用 Chrome 或 Edge 打开链接，点击地址栏中的安装图标，或在菜单中选择安装 Japan Hero。Mac 上用 Safari：“文件”菜单，“添加到程序坞”。",
"<b>パソコン</b>（Windows、Mac、Linux）：Chrome か Edge でリンクを開き、アドレスバーのインストールアイコンをクリックするか、メニューから Japan Hero をインストールする。Mac の Safari では「ファイル」メニューの「Dock に追加」。",
"<b>컴퓨터</b>(Windows, Mac, Linux): Chrome이나 Edge로 링크를 열고 주소창의 설치 아이콘을 누르거나 메뉴에서 Japan Hero 설치를 고른다. Mac의 Safari에서는 파일 메뉴의 ‘Dock에 추가’."]
H={'<span class="tag ok">Pubblicato</span><a class="man-btn" href="%s" target="_blank" rel="noopener">Apri l\'app ↗</a>'%U:['<span class="tag ok">%s</span><a class="man-btn" href="%s" target="_blank" rel="noopener">%s</a>'%(PUB[i],U,OPEN[i]) for i in range(10)],
"<b>Android</b> (telefono e tablet): apri il link con Chrome, tocca il menu ⋮ e scegli «Installa app» o «Aggiungi a schermata Home».":AND,
"<b>iPhone e iPad</b>: apri il link con Safari, tocca il pulsante Condividi e scegli «Aggiungi alla schermata Home».":IOS,
"<b>Computer</b> (Windows, Mac, Linux): apri il link con Chrome o Edge e clicca l'icona di installazione nella barra degli indirizzi, oppure apri il menu e scegli «Installa Japan Hero». Su Mac con Safari: menu File, «Aggiungi al Dock».":PC}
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
open(B+'/src/p36.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p36.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
