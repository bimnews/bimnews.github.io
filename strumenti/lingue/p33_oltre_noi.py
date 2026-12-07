# Pacchetto p33: scheda «Il mondo oltre noi» riscritta (7/12/2026) e voce della Mappa del sito.
# Uso: python3 strumenti/lingue/p33_oltre_noi.py <estratto.json>  (uscita di extract.js). Scrive solo le voci nuove in p33.
import json,sys,os
B=os.path.dirname(os.path.abspath(__file__))
L=['en','fr','de','es','pt','ru','ar','zh','ja','ko']
N=json.load(open(sys.argv[1],encoding='utf-8'))
C='<span translate="no">CNGEI</span>'
P1=["At a national assembly of the %s in Rome, the president asked us a question that has stayed with me ever since: what can we do, today, for the future?",
"Lors d'une assemblée nationale du %s, à Rome, le président nous a posé une question qui ne m'a plus quitté : que pouvons-nous faire, aujourd'hui, pour l'avenir ?",
"Auf einer Bundesversammlung des %s in Rom stellte uns der Präsident eine Frage, die mich seitdem nicht mehr loslässt: Was können wir heute für die Zukunft tun?",
"En una asamblea nacional del %s, en Roma, el presidente nos planteó una pregunta que ya no me ha abandonado: ¿qué podemos hacer nosotros, hoy, por el futuro?",
"Numa assembleia nacional do %s, em Roma, o presidente fez-nos uma pergunta que nunca mais me deixou: o que podemos fazer nós, hoje, pelo futuro?",
"На национальной ассамблее %s в Риме президент задал нам вопрос, который с тех пор меня не оставляет: что мы можем сделать сегодня для будущего?",
"في جمعية وطنية لـ %s في روما، طرح علينا الرئيس سؤالًا لم يفارقني منذ ذلك الحين: ماذا يمكننا أن نفعل، اليوم، من أجل المستقبل؟",
"在罗马举行的 %s 全国大会上，主席向我们提出了一个问题，此后一直萦绕在我心头：今天的我们，能为未来做些什么？",
"ローマで開かれた %s の全国総会で、会長が私たちに投げかけた問いが、今も頭を離れない。今日の私たちは、未来のために何ができるのか。",
"로마에서 열린 %s 전국 총회에서 회장이 우리에게 던진 질문이 그 뒤로 내내 마음에 남아 있다. 오늘의 우리는 미래를 위해 무엇을 할 수 있을까?"]
T={
"Per un'associazione che ha scelto l'educazione dei giovani, la risposta sta nel suo stesso scopo. Io mi sono chiesto quale sia per chi progetta. Si dice che il momento migliore per piantare un albero era vent'anni fa, e il secondo è adesso: la frase viene spesso chiamata proverbio cinese, ma la sua origine è incerta.":[
"For an association that has chosen the education of young people, the answer lies in its very purpose. I asked myself what it is for those who design. People say the best time to plant a tree was twenty years ago, and the second best is now: the line is often called a Chinese proverb, but its origin is uncertain.",
"Pour une association qui a choisi l'éducation des jeunes, la réponse se trouve dans sa raison d'être. Je me suis demandé quelle elle est pour ceux qui conçoivent. On dit que le meilleur moment pour planter un arbre, c'était il y a vingt ans, et que le deuxième, c'est maintenant : la phrase est souvent présentée comme un proverbe chinois, mais son origine est incertaine.",
"Für einen Verband, der sich der Erziehung junger Menschen verschrieben hat, liegt die Antwort in seinem Zweck selbst. Ich habe mich gefragt, wie sie für Planende lautet. Man sagt, der beste Zeitpunkt, einen Baum zu pflanzen, war vor zwanzig Jahren, der zweitbeste ist jetzt: Der Satz wird oft als chinesisches Sprichwort bezeichnet, seine Herkunft ist aber unsicher.",
"Para una asociación que ha elegido la educación de los jóvenes, la respuesta está en su propio propósito. Yo me pregunté cuál es para quien proyecta. Se dice que el mejor momento para plantar un árbol fue hace veinte años, y el segundo es ahora: la frase suele llamarse proverbio chino, pero su origen es incierto.",
"Para uma associação que escolheu a educação dos jovens, a resposta está no seu próprio propósito. Eu perguntei-me qual é para quem projeta. Diz-se que o melhor momento para plantar uma árvore foi há vinte anos, e o segundo é agora: a frase é muitas vezes chamada provérbio chinês, mas a sua origem é incerta.",
"Для организации, выбравшей воспитание молодёжи, ответ заключён в самой её цели. Я спросил себя, каков он для тех, кто проектирует. Говорят, что лучшее время посадить дерево было двадцать лет назад, а второе лучшее — сейчас: эту фразу часто называют китайской пословицей, но её происхождение неизвестно.",
"بالنسبة لجمعية اختارت تربية الشباب، يكمن الجواب في غايتها نفسها. وتساءلت ما هو الجواب لمن يصمّم. يُقال إن أفضل وقت لزراعة شجرة كان قبل عشرين عامًا، وثاني أفضل وقت هو الآن: كثيرًا ما تُسمّى هذه العبارة مثلًا صينيًا، لكن أصلها غير مؤكد.",
"对于一个选择了青少年教育的协会来说，答案就在它的宗旨之中。我问自己：对于做设计的人，答案又是什么？人们常说，种一棵树最好的时间是二十年前，其次是现在。这句话常被称为中国谚语，但其出处并不确定。",
"若者の教育を選んだ団体にとって、答えはその目的そのものにある。では設計する者にとっての答えは何か、と私は考えた。木を植えるのに最適な時は二十年前、次に良い時は今だ、という言葉がある。中国のことわざと呼ばれることが多いが、出典ははっきりしない。",
"청소년 교육을 선택한 단체에게 그 답은 단체의 목적 자체에 있다. 나는 설계하는 사람에게 그 답은 무엇인지 스스로 물었다. 나무를 심기에 가장 좋은 때는 20년 전이었고, 두 번째로 좋은 때는 지금이라는 말이 있다. 흔히 중국 속담이라고 하지만 그 출처는 확실하지 않다."],
"Prima di piantare, però, bisogna fare un passo indietro e capire che cosa possiamo davvero tramandare. La tecnologia cambia in fretta: i floppy sono già estinti, la carta sta pian piano scomparendo. Che cosa pensiamo di trovare dei nostri modelli tra 100 o 200 anni? Ci saranno nuovi modi di conservare le informazioni? Un disegno di Michelangelo si guarda ancora oggi: un nostro file si potrà ancora aprire? Forse si entra nella fantascienza, ma serve a capire la direzione che stiamo prendendo, in un mondo che corre verso l'automazione totale.":[
"Before planting, though, we need to take a step back and understand what we can really hand down. Technology changes fast: floppy disks are already extinct, and paper is slowly disappearing. What do we expect to find of our models in 100 or 200 years? Will there be new ways of keeping information? A Michelangelo drawing can still be looked at today: will one of our files still open? This may be science fiction, but it helps to see the direction we are taking, in a world racing towards total automation.",
"Avant de planter, il faut toutefois prendre du recul et comprendre ce que nous pouvons vraiment transmettre. La technologie change vite : les disquettes ont déjà disparu, le papier s'efface peu à peu. Que pensons-nous retrouver de nos maquettes dans 100 ou 200 ans ? Y aura-t-il de nouvelles façons de conserver l'information ? Un dessin de Michel-Ange se regarde encore aujourd'hui : un de nos fichiers pourra-t-il encore s'ouvrir ? On entre peut-être dans la science-fiction, mais cela aide à comprendre la direction que nous prenons, dans un monde qui court vers l'automatisation totale.",
"Bevor man pflanzt, muss man jedoch einen Schritt zurücktreten und verstehen, was wir wirklich weitergeben können. Die Technik ändert sich schnell: Disketten sind schon ausgestorben, Papier verschwindet nach und nach. Was erwarten wir in 100 oder 200 Jahren von unseren Modellen vorzufinden? Wird es neue Wege geben, Informationen aufzubewahren? Eine Zeichnung Michelangelos kann man heute noch betrachten: Wird sich eine unserer Dateien noch öffnen lassen? Vielleicht ist das Science-Fiction, aber es hilft, die Richtung zu verstehen, die wir einschlagen, in einer Welt, die auf die totale Automatisierung zurast.",
"Antes de plantar, sin embargo, hay que dar un paso atrás y entender qué podemos transmitir de verdad. La tecnología cambia deprisa: los disquetes ya se han extinguido, el papel desaparece poco a poco. ¿Qué pensamos encontrar de nuestros modelos dentro de 100 o 200 años? ¿Habrá nuevas formas de conservar la información? Un dibujo de Miguel Ángel se mira todavía hoy: ¿podrá abrirse aún uno de nuestros archivos? Quizá entremos en la ciencia ficción, pero sirve para entender la dirección que tomamos, en un mundo que corre hacia la automatización total.",
"Antes de plantar, porém, é preciso dar um passo atrás e perceber o que podemos realmente transmitir. A tecnologia muda depressa: as disquetes já estão extintas, o papel está a desaparecer aos poucos. O que pensamos encontrar dos nossos modelos daqui a 100 ou 200 anos? Haverá novas formas de guardar a informação? Um desenho de Miguel Ângelo ainda hoje se observa: um ficheiro nosso ainda se poderá abrir? Talvez entremos na ficção científica, mas ajuda a perceber a direção que estamos a tomar, num mundo que corre para a automação total.",
"Но прежде чем сажать, нужно сделать шаг назад и понять, что мы действительно можем передать. Технологии меняются быстро: дискеты уже исчезли, бумага понемногу уходит. Что мы рассчитываем найти от наших моделей через 100 или 200 лет? Появятся ли новые способы хранить информацию? На рисунок Микеланджело смотрят и сегодня: откроется ли тогда наш файл? Возможно, это уже фантастика, но она помогает понять, куда мы движемся в мире, который мчится к полной автоматизации.",
"لكن قبل الزراعة، علينا أن نعود خطوة إلى الوراء ونفهم ما الذي يمكننا حقًا أن نورّثه. التكنولوجيا تتغير بسرعة: الأقراص المرنة انقرضت، والورق يختفي شيئًا فشيئًا. ماذا نتوقع أن نجد من نماذجنا بعد 100 أو 200 عام؟ هل ستظهر طرق جديدة لحفظ المعلومات؟ رسم لمايكل أنجلو ما زال يُشاهَد اليوم: فهل سيمكن فتح ملف من ملفاتنا؟ ربما ندخل في الخيال العلمي، لكن ذلك يساعد على فهم الاتجاه الذي نسلكه، في عالم يركض نحو الأتمتة الشاملة.",
"不过在种下之前，需要先退后一步，弄清楚我们真正能传承的是什么。技术变化很快：软盘已经消失，纸张也在慢慢淡出。一两百年后，我们的模型还能留下什么？会出现保存信息的新方式吗？米开朗基罗的素描今天仍然可以观看：我们的文件那时还能打开吗？这或许已是科幻，但有助于看清我们前进的方向——在一个奔向全面自动化的世界里。",
"ただ、植える前に一歩引いて、私たちが本当に受け継げるものは何かを考える必要がある。技術の変化は速い。フロッピーはすでに消え、紙も少しずつ姿を消しつつある。100年後、200年後、私たちのモデルの何が残っているだろうか。情報を保存する新しい方法は生まれるだろうか。ミケランジェロの素描は今も見ることができる。私たちのファイルは、そのとき開けるだろうか。SFのような話かもしれないが、全面的な自動化へと突き進む世界で、私たちが向かう方向を理解する助けになる。",
"하지만 심기 전에 한 걸음 물러서서 우리가 정말로 물려줄 수 있는 것이 무엇인지 이해해야 한다. 기술은 빠르게 변한다. 플로피 디스크는 이미 사라졌고 종이도 조금씩 사라지고 있다. 100년, 200년 뒤 우리 모델에서 무엇이 남아 있을까? 정보를 보관하는 새로운 방법이 생길까? 미켈란젤로의 드로잉은 오늘날에도 볼 수 있다. 우리의 파일은 그때도 열릴까? 어쩌면 공상과학 같은 이야기지만, 완전한 자동화를 향해 질주하는 세상에서 우리가 어디로 가고 있는지 이해하는 데 도움이 된다."],
"Il mondo oltre noi, il futuro dell'edilizia":["The world beyond us, the future of building","Le monde au-delà de nous, l'avenir de la construction","Die Welt nach uns, die Zukunft des Bauens","El mundo más allá de nosotros, el futuro de la construcción","O mundo para além de nós, o futuro da construção","Мир после нас, будущее строительства","العالم من بعدنا، مستقبل البناء","我们之后的世界，建筑的未来","私たちの先の世界、建築の未来","우리 너머의 세계, 건축의 미래"],
}
LINK=["See also the article","Voir aussi l'article","Dazu passt der Artikel","Se relaciona con el artículo","Liga-se ao artigo","Связано со статьёй","يرتبط بمقال","相关文章：","関連記事：","관련 글:"]
IFC=["A hand-written IFC","Un IFC écrit à la main","Eine von Hand geschriebene IFC-Datei","Un IFC escrito a mano","Um IFC escrito à mão","IFC, написанный вручную","ملف IFC مكتوب يدويًا","手写的 IFC","手書きの IFC","손으로 쓴 IFC"]
H={
'A un\'assemblea nazionale del %s, a Roma, il presidente ci ha posto una domanda che non mi ha più lasciato: che cosa possiamo fare noi, oggi, per il futuro?'%C:[p%C for p in P1],
'Si lega all\'articolo <a href="#studio" data-goto-art="man-pro-14">Un IFC scritto a mano →</a>':['%s <a href="#studio" data-goto-art="man-pro-14">%s →</a>'%(LINK[i],IFC[i]) for i in range(10)],
}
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
open(B+'/src/p33.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p33.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
