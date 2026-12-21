# Pacchetto p42: descrizione della scheda «Il software BIM» nel Portfolio (21/12/2026).
# Uso: python3 strumenti/lingue/p42_software_bim.py
import json,os
B=os.path.dirname(os.path.abspath(__file__))
L=['en','fr','de','es','pt','ru','ar','zh','ja','ko']
T={
"Uno strumento gratuito e didattico per imparare il metodo BIM, a disposizione di tutti. Un'alternativa ai maggiori software BIM in commercio.": [
"A free, educational tool for learning the BIM method, available to everyone. An alternative to the major commercial BIM software.",
"Un outil gratuit et pédagogique pour apprendre la méthode BIM, à la disposition de tous. Une alternative aux principaux logiciels BIM du commerce.",
"Ein kostenloses Lernwerkzeug, um die BIM-Methode zu lernen, für alle zugänglich. Eine Alternative zu den großen kommerziellen BIM-Programmen.",
"Una herramienta gratuita y didáctica para aprender el método BIM, a disposición de todos. Una alternativa a los principales programas BIM comerciales.",
"Uma ferramenta gratuita e didática para aprender o método BIM, à disposição de todos. Uma alternativa aos principais softwares BIM comerciais.",
"Бесплатный учебный инструмент для изучения метода BIM, доступный каждому. Альтернатива крупнейшим коммерческим программам BIM.",
"أداة مجانية وتعليمية لتعلّم منهجية BIM، متاحة للجميع. بديل عن أبرز برامج BIM التجارية.",
"一个免费的教学工具，用于学习 BIM 方法，人人可用。它是主流商业 BIM 软件之外的另一种选择。",
"BIM の手法を学ぶための無料の教育用ツールで、だれでも使えます。主要な市販 BIM ソフトに代わる選択肢です。",
"BIM 방법을 배우기 위한 무료 교육용 도구로, 누구나 쓸 수 있습니다. 주요 상용 BIM 소프트웨어의 대안입니다."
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
for k2,v in T.items(): add(k2,k2,'text',v)
json.dump(V,open(B+'/src/voci.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
open(B+'/src/p42.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p42.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
