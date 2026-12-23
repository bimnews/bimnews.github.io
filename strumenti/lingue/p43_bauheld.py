# Pacchetto p43: scheda «Bauheld» nel Portfolio → Progetti personali con Claude (21/12/2026).
# Uso: python3 strumenti/lingue/p43_bauheld.py
import json,os,re
B=os.path.dirname(os.path.abspath(__file__))
L=['en', 'fr', 'de', 'es', 'pt', 'ru', 'ar', 'zh', 'ja', 'ko']
T={
"Un'app gratuita per imparare il tedesco tecnico dell'edilizia e degli impianti, pensata per chi lavora in Alto Adige.": [
"A free app for learning the technical German of construction and building services, designed for people who work in South Tyrol.",
"Une application gratuite pour apprendre l'allemand technique du bâtiment et des installations, pensée pour ceux qui travaillent dans le Haut-Adige.",
"Eine kostenlose App, um das technische Deutsch des Bauwesens und der Gebäudetechnik zu lernen, gedacht für alle, die in Südtirol arbeiten.",
"Una app gratuita para aprender el alemán técnico de la construcción y de las instalaciones, pensada para quien trabaja en el Alto Adigio.",
"Uma app gratuita para aprender o alemão técnico da construção e das instalações, pensada para quem trabalha no Alto Ádige.",
"Бесплатное приложение для изучения технического немецкого в строительстве и инженерных системах, созданное для тех, кто работает в Южном Тироле.",
"تطبيق مجاني لتعلّم الألمانية التقنية في البناء والتجهيزات، مصمَّم لمن يعمل في جنوب تيرول.",
"一款免费应用，用于学习建筑与设备工程的德语专业词汇，专为在南蒂罗尔工作的人设计。",
"建築と設備の技術ドイツ語を学ぶ無料アプリで、南チロルで働く人のために作られています。",
"건축과 설비 분야의 기술 독일어를 배우는 무료 앱으로, 남티롤에서 일하는 사람을 위해 만들었습니다."
],
"11 stanze tematiche (cartiglio, fasi di progetto, edificio, strutture, elettrico, termosanitario, antincendio, CasaClima, cantiere, BIM, riunione) con oltre 300 termini, ognuno con articolo e plurale, e ripasso a intervalli. Gli errori finiscono in una stanza apposta per ripassarli. Si installa dal browser su telefono, tablet e PC, funziona offline e non usa né account né cookie.": [
"11 themed rooms (title block, project phases, building, structures, electrical, heating and plumbing, fire safety, CasaClima, construction site, BIM, meeting) with more than 300 terms, each with its article and plural, and spaced review. Mistakes end up in a dedicated room so you can review them. It installs from the browser on phone, tablet and PC, works offline and uses no account and no cookies.",
"11 salles thématiques (cartouche, phases du projet, bâtiment, structures, électricité, chauffage et sanitaire, sécurité incendie, CasaClima, chantier, BIM, réunion) avec plus de 300 termes, chacun avec son article et son pluriel, et une révision espacée. Les erreurs vont dans une salle prévue pour les revoir. Elle s'installe depuis le navigateur sur téléphone, tablette et PC, fonctionne hors ligne et n'utilise ni compte ni cookies.",
"11 Themenräume (Plankopf, Projektphasen, Gebäude, Tragwerk, Elektro, Heizung und Sanitär, Brandschutz, KlimaHaus, Baustelle, BIM, Besprechung) mit über 300 Begriffen, jeweils mit Artikel und Plural, und Wiederholung in Abständen. Fehler landen in einem eigenen Raum zum Wiederholen. Sie wird im Browser auf Handy, Tablet und PC installiert, funktioniert offline und braucht weder Konto noch Cookies.",
"11 salas temáticas (cajetín, fases del proyecto, edificio, estructuras, electricidad, climatización y fontanería, protección contra incendios, CasaClima, obra, BIM, reunión) con más de 300 términos, cada uno con su artículo y su plural, y repaso espaciado. Los errores van a una sala propia para repasarlos. Se instala desde el navegador en el móvil, la tableta y el PC, funciona sin conexión y no usa ni cuentas ni cookies.",
"11 salas temáticas (legenda, fases do projeto, edifício, estruturas, eletricidade, AVAC e águas, segurança contra incêndio, CasaClima, obra, BIM, reunião) com mais de 300 termos, cada um com artigo e plural, e revisão espaçada. Os erros vão para uma sala própria para os rever. Instala-se a partir do navegador no telemóvel, tablet e PC, funciona offline e não usa contas nem cookies.",
"11 тематических комнат (штамп чертежа, стадии проекта, здание, конструкции, электрика, отопление и водоснабжение, пожарная безопасность, CasaClima, стройплощадка, BIM, совещание) — более 300 терминов, у каждого артикль и множественное число, и интервальное повторение. Ошибки попадают в отдельную комнату для повторения. Устанавливается из браузера на телефон, планшет и ПК, работает офлайн и не использует ни аккаунтов, ни cookie.",
"11 غرفة موضوعية (إطار اللوحة، مراحل المشروع، المبنى، الإنشاءات، الكهرباء، التدفئة والسباكة، الحماية من الحريق، CasaClima، الموقع، BIM، الاجتماع) تضم أكثر من 300 مصطلح، لكل منها أداة التعريف وصيغة الجمع، مع مراجعة متباعدة. تذهب الأخطاء إلى غرفة خاصة لمراجعتها. يُثبَّت من المتصفح على الهاتف واللوحي والحاسوب، ويعمل دون اتصال ولا يستخدم حسابات ولا ملفات تعريف الارتباط.",
"11 个主题房间（图签、项目阶段、建筑、结构、电气、暖通给排水、消防、CasaClima、工地、BIM、会议），共 300 多个术语，每个都附有冠词和复数形式，并采用间隔复习。答错的词会进入专门的房间供复习。可在手机、平板和电脑上通过浏览器安装，离线可用，不需要账户，也不使用 Cookie。",
"11 のテーマ別の部屋（図面の表題欄、設計段階、建物、構造、電気、空調・衛生、防火、CasaClima、現場、BIM、会議）に 300 以上の用語があり、それぞれ冠詞と複数形つきで、間隔をあけて復習します。間違えた語は復習用の専用の部屋に集まります。スマートフォン、タブレット、PC のブラウザからインストールでき、オフラインで動き、アカウントも Cookie も使いません。",
"11개의 주제별 방(도면 표제란, 설계 단계, 건물, 구조, 전기, 냉난방·위생, 화재 안전, CasaClima, 현장, BIM, 회의)에 300개가 넘는 용어가 있고, 각 용어에 관사와 복수형이 있으며 간격을 두고 복습합니다. 틀린 단어는 복습용 전용 방으로 모입니다. 휴대폰, 태블릿, PC에서 브라우저로 설치할 수 있고, 오프라인으로 작동하며 계정도 쿠키도 쓰지 않습니다."
],
"<b>Computer</b> (Windows, Mac, Linux): apri il link con Chrome, Edge o Brave e clicca l'icona di installazione nella barra degli indirizzi, oppure apri il menu e scegli «Installa Bauheld». Su Windows va bene anche Firefox, con il pulsante delle web app nella barra degli indirizzi. Su Mac con Safari: menu File, «Aggiungi al Dock». Opera, sul computer, non installa le app web: lì Bauheld si usa nel browser, oppure si installa con uno dei browser indicati.": [
"<b>Computer</b> (Windows, Mac, Linux): open the link in Chrome, Edge or Brave and click the install icon in the address bar, or open the menu and choose to install Bauheld. On Windows, Firefox works too, with the web apps button in the address bar. On a Mac with Safari: File menu, «Add to Dock». Opera on the computer does not install web apps: there, use Bauheld in the browser or install it with one of the browsers above.",
"<b>Ordinateur</b> (Windows, Mac, Linux) : ouvrez le lien avec Chrome, Edge ou Brave et cliquez sur l'icône d'installation dans la barre d'adresse, ou ouvrez le menu et choisissez d'installer Bauheld. Sous Windows, Firefox convient aussi, avec le bouton des applications web dans la barre d'adresse. Sur Mac avec Safari : menu Fichier, « Ajouter au Dock ». Opera, sur ordinateur, n'installe pas les applications web : utilisez-y Bauheld dans le navigateur, ou installez-la avec l'un des navigateurs indiqués.",
"<b>Computer</b> (Windows, Mac, Linux): Link in Chrome, Edge oder Brave öffnen und auf das Installationssymbol in der Adressleiste klicken oder im Menü Bauheld installieren. Unter Windows geht auch Firefox, mit der Web-App-Schaltfläche in der Adressleiste. Auf dem Mac mit Safari: Menü Ablage, „Zum Dock hinzufügen“. Opera installiert auf dem Computer keine Web-Apps: dort Bauheld im Browser nutzen oder mit einem der genannten Browser installieren.",
"<b>Ordenador</b> (Windows, Mac, Linux): abre el enlace con Chrome, Edge o Brave y haz clic en el icono de instalación de la barra de direcciones, o abre el menú y elige instalar Bauheld. En Windows también sirve Firefox, con el botón de las aplicaciones web en la barra de direcciones. En Mac con Safari: menú Archivo, «Añadir al Dock». Opera, en el ordenador, no instala aplicaciones web: allí Bauheld se usa en el navegador, o se instala con uno de los navegadores indicados.",
"<b>Computador</b> (Windows, Mac, Linux): abre o link no Chrome, no Edge ou no Brave e clica no ícone de instalação na barra de endereço, ou abre o menu e escolhe instalar o Bauheld. No Windows também serve o Firefox, com o botão das apps web na barra de endereço. No Mac com o Safari: menu Ficheiro, «Adicionar à Dock». O Opera, no computador, não instala apps web: aí o Bauheld usa-se no navegador, ou instala-se com um dos navegadores indicados.",
"<b>Компьютер</b> (Windows, Mac, Linux): откройте ссылку в Chrome, Edge или Brave и нажмите значок установки в адресной строке либо выберите в меню установку Bauheld. В Windows подойдёт и Firefox — кнопка веб-приложений в адресной строке. На Mac в Safari: меню «Файл», «Добавить в Dock». Opera на компьютере не устанавливает веб-приложения: там Bauheld можно использовать в браузере или установить через один из указанных браузеров.",
"<b>الحاسوب</b> (Windows وMac وLinux): افتح الرابط في Chrome أو Edge أو Brave وانقر أيقونة التثبيت في شريط العنوان، أو افتح القائمة واختر تثبيت Bauheld. على Windows يصلح أيضًا Firefox، بزر تطبيقات الويب في شريط العنوان. على Mac مع Safari: قائمة ملف، ثم الإضافة إلى Dock. متصفح Opera على الحاسوب لا يثبّت تطبيقات الويب: استخدم Bauheld داخل المتصفح أو ثبّته بأحد المتصفحات المذكورة.",
"<b>电脑</b>（Windows、Mac、Linux）：用 Chrome、Edge 或 Brave 打开链接，点击地址栏中的安装图标，或在菜单中选择安装 Bauheld。在 Windows 上也可以用 Firefox，点击地址栏中的网页应用按钮。Mac 上用 Safari：“文件”菜单，“添加到程序坞”。电脑版 Opera 不能安装网页应用：可以直接在浏览器中使用 Bauheld，或用上面列出的浏览器安装。",
"<b>パソコン</b>（Windows、Mac、Linux）：Chrome、Edge、Brave のいずれかでリンクを開き、アドレスバーのインストールアイコンをクリックするか、メニューから Bauheld をインストールする。Windows では Firefox も使え、アドレスバーのウェブアプリのボタンから追加できる。Mac の Safari では「ファイル」メニューの「Dock に追加」。パソコン版の Opera はウェブアプリをインストールできないので、ブラウザのまま使うか、上のいずれかのブラウザでインストールする。",
"<b>컴퓨터</b>(Windows, Mac, Linux): Chrome, Edge, Brave 중 하나로 링크를 열고 주소창의 설치 아이콘을 누르거나 메뉴에서 Bauheld 설치를 고른다. Windows에서는 Firefox도 되며, 주소창의 웹 앱 버튼을 쓴다. Mac의 Safari에서는 파일 메뉴의 ‘Dock에 추가’. 컴퓨터용 Opera는 웹 앱을 설치하지 못하므로 브라우저에서 그대로 쓰거나 위의 브라우저 중 하나로 설치한다."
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
for k2,v in T.items(): add(re.sub(r'<[^>]+>','',k2),k2,'html' if '<' in k2 else 'text',v)
json.dump(V,open(B+'/src/voci.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
open(B+'/src/p43.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p43.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
