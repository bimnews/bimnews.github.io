# Pacchetto p37: scheda «FriendlyMath» nel Portfolio → Progetti personali con Claude (13/12/2026).
# Uso: python3 strumenti/lingue/p37_friendlymath.py
import json,os
B=os.path.dirname(os.path.abspath(__file__))
L=['en','fr','de','es','pt','ru','ar','zh','ja','ko']
T={
"Matematica · sito":["Mathematics · website","Mathématiques · site","Mathematik · Website","Matemáticas · sitio","Matemática · site","Математика · сайт","الرياضيات · موقع","数学 · 网站","数学 · サイト","수학 · 사이트"],
"La matematica per chiunque: un Libro con tutti gli argomenti, una Palestra di esercizi e un Cammino da eroe nel Regno di Numeria. Si adatta al modo di imparare di ciascuno, dalla dislessia all'ADHD alle semplici preferenze, e i dati restano sul dispositivo.":[
"Mathematics for everyone: a Book with every topic, a Gym of exercises and a hero's Path through the Kingdom of Numeria. It adapts to how each person learns, from dyslexia to ADHD to simple preferences, and the data stays on the device.",
"Les mathématiques pour tous : un Livre avec tous les sujets, une Salle d'exercices et un Chemin de héros dans le Royaume de Numeria. Il s'adapte à la façon d'apprendre de chacun, de la dyslexie au TDAH aux simples préférences, et les données restent sur l'appareil.",
"Mathematik für alle: ein Buch mit allen Themen, ein Übungsraum und ein Heldenweg durch das Königreich Numeria. Es passt sich an die Lernweise jedes Einzelnen an, von Legasthenie über ADHS bis zu einfachen Vorlieben, und die Daten bleiben auf dem Gerät.",
"Las matemáticas para todos: un Libro con todos los temas, un Gimnasio de ejercicios y un Camino de héroe por el Reino de Numeria. Se adapta a la forma de aprender de cada uno, de la dislexia al TDAH a las simples preferencias, y los datos se quedan en el dispositivo.",
"A matemática para todos: um Livro com todos os temas, um Ginásio de exercícios e um Caminho de herói pelo Reino de Numeria. Adapta-se à forma de aprender de cada um, da dislexia à PHDA às simples preferências, e os dados ficam no dispositivo.",
"Математика для всех: Книга со всеми темами, Спортзал с упражнениями и Путь героя по Королевству Нумерия. Сайт подстраивается под то, как учится каждый, — от дислексии и СДВГ до простых предпочтений, — а данные остаются на устройстве.",
"الرياضيات للجميع: كتاب بكل الموضوعات، وصالة تمارين، ودرب بطل في مملكة نوميريا. يتكيف مع طريقة تعلم كل شخص، من عسر القراءة إلى اضطراب فرط الحركة إلى التفضيلات البسيطة، وتبقى البيانات على الجهاز.",
"人人都能学的数学：一本涵盖所有主题的书、一个练习馆，以及穿越努梅里亚王国的英雄之路。它会适应每个人的学习方式，从阅读障碍、多动症到简单的个人偏好，数据只保存在设备上。",
"だれもが学べる数学：すべての単元をまとめた本、練習のジム、ヌメリア王国をめぐる勇者の道。ディスレクシアや ADHD から単なる好みまで、一人ひとりの学び方に合わせて変えられ、データは端末の中に残る。",
"모두를 위한 수학: 모든 주제를 담은 책, 연습 체육관, 누메리아 왕국을 지나는 영웅의 길. 난독증과 ADHD부터 단순한 취향까지 각자의 학습 방식에 맞춰지며, 데이터는 기기에만 남는다."],
}
PUB=["Published","Publié","Veröffentlicht","Publicado","Publicado","Опубликовано","منشور","已发布","公開済み","게시됨"]
OP=["Open the website ↗","Ouvrir le site ↗","Website öffnen ↗","Abrir el sitio ↗","Abrir o site ↗","Открыть сайт ↗","افتح الموقع ↗","打开网站 ↗","サイトを開く ↗","사이트 열기 ↗"]
ST=["Your way of studying ↗","Votre façon d'étudier ↗","Deine Art zu lernen ↗","Tu forma de estudiar ↗","A tua forma de estudar ↗","Твой способ учиться ↗","طريقتك في الدراسة ↗","你的学习方式 ↗","あなたの学び方 ↗","나의 공부 방식 ↗"]
k='<span class="tag ok">Pubblicato</span><a class="man-btn" href="https://friendlymath.github.io/" target="_blank" rel="noopener">Apri il sito ↗</a><a class="man-btn ghost" href="https://friendlymath.github.io/studio/" target="_blank" rel="noopener">Il tuo modo di studiare ↗</a>'
H={k:['<span class="tag ok">%s</span><a class="man-btn" href="https://friendlymath.github.io/" target="_blank" rel="noopener">%s</a><a class="man-btn ghost" href="https://friendlymath.github.io/studio/" target="_blank" rel="noopener">%s</a>'%(PUB[i],OP[i],ST[i]) for i in range(10)]}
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
import re
for h,v in H.items(): add(re.sub(r'<[^>]+>','',h),h,'html',v)
json.dump(V,open(B+'/src/voci.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
open(B+'/src/p37.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p37.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
