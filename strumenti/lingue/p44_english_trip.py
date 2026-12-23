# Pacchetto p44: scheda «English Trip» nel Portfolio → Progetti personali con Claude (21/12/2026).
# Uso: python3 strumenti/lingue/p44_english_trip.py
import json,os,re
B=os.path.dirname(os.path.abspath(__file__))
L=['en', 'fr', 'de', 'es', 'pt', 'ru', 'ar', 'zh', 'ja', 'ko']
T={
"Un'app gratuita per passare dal B1 al B2 nel parlato e nell'ascolto: un viaggio da Londra a Tokyo, una tappa alla volta. Senza account e senza pubblicità, funziona anche offline. Si installa su telefono, tablet e computer, anche Apple.": [
"A free app for moving from B1 to B2 in speaking and listening: a journey from London to Tokyo, one stop at a time. No account and no ads, it also works offline. It installs on phone, tablet and computer, Apple included.",
"Une application gratuite pour passer du B1 au B2 à l'oral et en compréhension : un voyage de Londres à Tokyo, une étape à la fois. Sans compte et sans publicité, elle fonctionne aussi hors ligne. Elle s'installe sur téléphone, tablette et ordinateur, Apple compris.",
"Eine kostenlose App, um beim Sprechen und Hören von B1 auf B2 zu kommen: eine Reise von London nach Tokio, Etappe für Etappe. Ohne Konto und ohne Werbung, funktioniert auch offline. Sie lässt sich auf Handy, Tablet und Computer installieren, auch auf Apple-Geräten.",
"Una app gratuita para pasar del B1 al B2 en expresión oral y comprensión auditiva: un viaje de Londres a Tokio, una etapa cada vez. Sin cuenta y sin publicidad, funciona también sin conexión. Se instala en el móvil, la tableta y el ordenador, también Apple.",
"Uma app gratuita para passar do B1 ao B2 na oralidade e na compreensão oral: uma viagem de Londres a Tóquio, uma etapa de cada vez. Sem conta e sem publicidade, funciona também offline. Instala-se no telemóvel, tablet e computador, incluindo Apple.",
"Бесплатное приложение, чтобы перейти от B1 к B2 в говорении и аудировании: путешествие из Лондона в Токио, этап за этапом. Без аккаунта и без рекламы, работает и офлайн. Устанавливается на телефон, планшет и компьютер, в том числе Apple.",
"تطبيق مجاني للانتقال من المستوى B1 إلى B2 في التحدث والاستماع: رحلة من لندن إلى طوكيو، مرحلة بعد مرحلة. بلا حساب وبلا إعلانات، ويعمل أيضًا دون اتصال. يُثبَّت على الهاتف واللوحي والحاسوب، ومنها أجهزة Apple.",
"一款免费应用，帮助你在口语和听力上从 B1 提升到 B2：一段从伦敦到东京的旅程，一站一站走。无需账户，没有广告，也能离线使用。可安装在手机、平板和电脑上，包括苹果设备。",
"話す・聞く力を B1 から B2 へ伸ばす無料アプリ。ロンドンから東京まで、一つずつ進む旅です。アカウント不要、広告なしで、オフラインでも動きます。Apple を含むスマートフォン、タブレット、パソコンにインストールできます。",
"말하기와 듣기를 B1에서 B2로 끌어올리는 무료 앱: 런던에서 도쿄까지 한 단계씩 떠나는 여행입니다. 계정도 광고도 없고 오프라인에서도 작동합니다. Apple을 포함해 휴대폰, 태블릿, 컴퓨터에 설치할 수 있습니다."
],
"È pensata per chi capisce l'inglese ma fa fatica a parlarlo. Il viaggio ha otto tappe: si parte dal molo, poi Londra, New York, Dublino, Edimburgo, Sydney, Singapore e infine Tokyo. Ogni città allena una situazione concreta: presentarsi, chiedere e risolvere, raccontare, dire la propria opinione, spiegare un problema tecnico in una riunione di cantiere, affrontare un colloquio o una negoziazione con colleghi di altri paesi.": [
"It is meant for people who understand English but struggle to speak it. The journey has eight stops: it starts from the pier, then London, New York, Dublin, Edinburgh, Sydney, Singapore and finally Tokyo. Each city trains a real situation: introducing yourself, asking and sorting things out, telling stories, giving your opinion, explaining a technical problem in a site meeting, facing a job interview or a negotiation with colleagues from other countries.",
"Elle s'adresse à ceux qui comprennent l'anglais mais ont du mal à le parler. Le voyage compte huit étapes : on part du quai, puis Londres, New York, Dublin, Édimbourg, Sydney, Singapour et enfin Tokyo. Chaque ville entraîne une situation concrète : se présenter, demander et régler un problème, raconter, donner son avis, expliquer un problème technique en réunion de chantier, affronter un entretien ou une négociation avec des collègues d'autres pays.",
"Sie ist für alle gedacht, die Englisch verstehen, sich aber beim Sprechen schwertun. Die Reise hat acht Etappen: Start am Hafenpier, dann London, New York, Dublin, Edinburgh, Sydney, Singapur und schließlich Tokio. Jede Stadt trainiert eine konkrete Situation: sich vorstellen, nachfragen und Probleme lösen, erzählen, die eigene Meinung sagen, ein technisches Problem in einer Baubesprechung erklären, ein Vorstellungsgespräch oder eine Verhandlung mit Kollegen aus anderen Ländern meistern.",
"Está pensada para quien entiende el inglés pero le cuesta hablarlo. El viaje tiene ocho etapas: se sale del muelle y luego Londres, Nueva York, Dublín, Edimburgo, Sídney, Singapur y por último Tokio. Cada ciudad entrena una situación concreta: presentarse, pedir y resolver, contar, dar la propia opinión, explicar un problema técnico en una reunión de obra, afrontar una entrevista o una negociación con colegas de otros países.",
"É pensada para quem percebe inglês mas tem dificuldade em falá-lo. A viagem tem oito etapas: parte-se do cais, depois Londres, Nova Iorque, Dublin, Edimburgo, Sydney, Singapura e por fim Tóquio. Cada cidade treina uma situação concreta: apresentar-se, pedir e resolver, contar, dar a própria opinião, explicar um problema técnico numa reunião de obra, enfrentar uma entrevista ou uma negociação com colegas de outros países.",
"Оно для тех, кто понимает английский, но с трудом на нём говорит. В путешествии восемь этапов: старт с причала, затем Лондон, Нью-Йорк, Дублин, Эдинбург, Сидней, Сингапур и, наконец, Токио. Каждый город тренирует конкретную ситуацию: представиться, спросить и решить вопрос, рассказать историю, высказать своё мнение, объяснить техническую проблему на совещании на стройке, пройти собеседование или переговоры с коллегами из других стран.",
"صُمِّم لمن يفهم الإنجليزية لكنه يجد صعوبة في التحدث بها. للرحلة ثماني محطات: الانطلاق من الرصيف، ثم لندن ونيويورك ودبلن وإدنبرة وسيدني وسنغافورة وأخيرًا طوكيو. كل مدينة تدرّب على موقف حقيقي: التعريف بالنفس، والسؤال وحل المشكلات، والسرد، وإبداء الرأي، وشرح مشكلة تقنية في اجتماع في الموقع، وخوض مقابلة عمل أو تفاوض مع زملاء من بلدان أخرى.",
"它面向能听懂英语却开不了口的人。旅程共有八站：从码头出发，然后是伦敦、纽约、都柏林、爱丁堡、悉尼、新加坡，最后是东京。每座城市训练一个真实场景：自我介绍、提问并解决问题、讲述经历、表达观点、在工地会议上解释技术问题、与其他国家的同事进行面试或谈判。",
"英語は分かるのに話すのが苦手な人のためのアプリです。旅は八つの段階：港を出発し、ロンドン、ニューヨーク、ダブリン、エディンバラ、シドニー、シンガポール、そして最後に東京。各都市で具体的な場面を練習します：自己紹介、尋ねて解決する、話を語る、意見を言う、現場の会議で技術的な問題を説明する、他国の同僚との面接や交渉に臨む。",
"영어를 알아듣지만 말하기가 어려운 사람을 위한 앱입니다. 여행은 여덟 단계입니다: 부두에서 출발해 런던, 뉴욕, 더블린, 에든버러, 시드니, 싱가포르, 그리고 마지막으로 도쿄. 도시마다 실제 상황을 연습합니다: 자기소개, 묻고 해결하기, 이야기하기, 의견 말하기, 현장 회의에서 기술 문제 설명하기, 다른 나라 동료와의 면접이나 협상."
],
"Ogni tappa parte da un dialogo da ascoltare, mostra le strutture che servono e poi chiede di parlare. Il ripasso è a intervalli e propone ogni giorno solo le frasi da riprendere. Ci sono anche gli «Specchi», i falsi amici che ingannano gli italiani (eventually, actually, consistent), e una Palestra vocale per allenarsi a colloqui, riunioni e telefonate.": [
"Each stop starts with a dialogue to listen to, shows the structures you need and then asks you to speak. Review is spaced and each day offers only the sentences to go back to. There are also the «Mirrors», the false friends that trick Italians (eventually, actually, consistent), and a voice Gym for practising interviews, meetings and phone calls.",
"Chaque étape part d'un dialogue à écouter, montre les structures utiles puis demande de parler. La révision est espacée et propose chaque jour seulement les phrases à reprendre. Il y a aussi les « Miroirs », les faux amis qui piègent les Italiens (eventually, actually, consistent), et une Salle vocale pour s'entraîner aux entretiens, réunions et appels.",
"Jede Etappe beginnt mit einem Dialog zum Anhören, zeigt die nötigen Strukturen und fordert dann zum Sprechen auf. Wiederholt wird in Abständen, jeden Tag nur die Sätze, die fällig sind. Dazu gibt es die „Spiegel“, die falschen Freunde, die Italiener in die Irre führen (eventually, actually, consistent), und einen Sprach-Trainingsraum für Vorstellungsgespräche, Besprechungen und Telefonate.",
"Cada etapa parte de un diálogo para escuchar, muestra las estructuras necesarias y luego pide hablar. El repaso es espaciado y cada día propone solo las frases que hay que retomar. También están los «Espejos», los falsos amigos que engañan a los italianos (eventually, actually, consistent), y un Gimnasio de voz para practicar entrevistas, reuniones y llamadas.",
"Cada etapa parte de um diálogo para ouvir, mostra as estruturas necessárias e depois pede para falar. A revisão é espaçada e propõe todos os dias apenas as frases a retomar. Há também os «Espelhos», os falsos amigos que enganam os italianos (eventually, actually, consistent), e um Ginásio de voz para treinar entrevistas, reuniões e telefonemas.",
"Каждый этап начинается с диалога для прослушивания, показывает нужные конструкции, а затем просит заговорить. Повторение интервальное: каждый день только те фразы, к которым пора вернуться. Есть и «Зеркала» — ложные друзья, которые подводят итальянцев (eventually, actually, consistent), — и голосовой Тренажёр для собеседований, совещаний и телефонных звонков.",
"تبدأ كل محطة بحوار للاستماع، وتعرض التراكيب اللازمة، ثم تطلب منك التحدث. المراجعة متباعدة وتقترح كل يوم فقط الجمل التي تحتاج إلى استعادتها. وهناك أيضًا «المرايا»، أي الكلمات المتشابهة المضلِّلة التي تخدع الإيطاليين (eventually وactually وconsistent)، وصالة صوتية للتدرّب على المقابلات والاجتماعات والمكالمات.",
"每一站从一段对话听力开始，展示所需的句型，然后请你开口说。复习采用间隔方式，每天只推送需要巩固的句子。还有“镜子”，即让意大利人上当的假朋友词（eventually、actually、consistent），以及一个语音练习馆，用来练习面试、会议和电话。",
"各段階は聞き取りの会話から始まり、必要な表現を示したうえで、話すように促します。復習は間隔をあけて行い、毎日やり直すべき文だけを出します。イタリア人がだまされる「偽の友」（eventually、actually、consistent）を集めた「鏡」と、面接・会議・電話を練習する音声ジムもあります。",
"각 단계는 들을 대화로 시작해 필요한 표현을 보여 주고, 그다음 직접 말하게 합니다. 복습은 간격을 두고 이루어지며 매일 다시 볼 문장만 제시합니다. 이탈리아인을 헷갈리게 하는 거짓 친구 단어(eventually, actually, consistent)를 모은 '거울'과 면접·회의·전화를 연습하는 음성 체육관도 있습니다."
],
"Non chiede registrazione, non usa cookie e tiene i dati solo sul dispositivo. Il feedback con l'intelligenza artificiale è facoltativo: si usa con una chiave personale e il costo è a carico di chi la usa. L'app non sostituisce la conversazione con le persone, ma prepara ad affrontarla.": [
"It needs no sign-up, uses no cookies and keeps data only on your device. Feedback with artificial intelligence is optional: it works with a personal key and the cost is paid by whoever uses it. The app does not replace conversation with people, but it prepares you for it.",
"Elle ne demande aucune inscription, n'utilise pas de cookies et garde les données uniquement sur l'appareil. Le retour par intelligence artificielle est facultatif : il fonctionne avec une clé personnelle et son coût est à la charge de l'utilisateur. L'application ne remplace pas la conversation avec les gens, mais elle y prépare.",
"Keine Registrierung, keine Cookies, die Daten bleiben nur auf dem Gerät. Feedback mit künstlicher Intelligenz ist optional: Es funktioniert mit einem persönlichen Schlüssel, die Kosten trägt, wer es nutzt. Die App ersetzt nicht das Gespräch mit Menschen, aber sie bereitet darauf vor.",
"No pide registro, no usa cookies y guarda los datos solo en el dispositivo. La respuesta con inteligencia artificial es opcional: funciona con una clave personal y el coste corre a cargo de quien la usa. La app no sustituye la conversación con las personas, pero prepara para ella.",
"Não pede registo, não usa cookies e guarda os dados apenas no dispositivo. O feedback com inteligência artificial é opcional: funciona com uma chave pessoal e o custo fica a cargo de quem o usa. A app não substitui a conversa com as pessoas, mas prepara para ela.",
"Регистрация не нужна, cookie не используются, данные хранятся только на устройстве. Отзыв с помощью искусственного интеллекта необязателен: он работает с личным ключом, и платит за него тот, кто им пользуется. Приложение не заменяет живого общения, но готовит к нему.",
"لا يطلب تسجيلًا، ولا يستخدم ملفات تعريف الارتباط، ويحفظ البيانات على جهازك فقط. الملاحظات بالذكاء الاصطناعي اختيارية: تعمل بمفتاح شخصي وتكلفتها على من يستخدمها. التطبيق لا يغني عن الحديث مع الناس، لكنه يهيّئ له.",
"无需注册，不使用 Cookie，数据只保存在你的设备上。人工智能反馈是可选的：需使用个人密钥，费用由使用者承担。这款应用不能取代与人交谈，但能帮你为此做好准备。",
"登録は不要で、Cookie を使わず、データは端末の中だけに保存されます。人工知能によるフィードバックは任意で、個人のキーで使い、費用は使う人の負担です。人との会話の代わりにはなりませんが、その準備になります。",
"가입이 필요 없고 쿠키를 쓰지 않으며 데이터는 기기에만 저장됩니다. 인공지능 피드백은 선택 사항으로, 개인 키로 사용하며 비용은 사용하는 사람이 부담합니다. 이 앱이 사람과의 대화를 대신하지는 않지만, 그 대화를 준비하게 해 줍니다."
],
"Come installarla ↗": [
"How to install it ↗",
"Comment l'installer ↗",
"So installierst du sie ↗",
"Cómo instalarla ↗",
"Como instalá-la ↗",
"Как установить ↗",
"طريقة التثبيت ↗",
"如何安装 ↗",
"インストール方法 ↗",
"설치 방법 ↗"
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
open(B+'/src/p44.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p44.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
