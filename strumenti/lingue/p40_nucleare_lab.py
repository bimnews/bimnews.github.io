# Pacchetto p40: terzo pulsante «Il laboratorio interattivo» nella scheda #prop-02 (14/12/2026).
# Uso: python3 strumenti/lingue/p40_nucleare_lab.py   poi python3 strumenti/lingue/compila.py
import json,os,re
B=os.path.dirname(os.path.abspath(__file__))
L=['en','fr','de','es','pt','ru','ar','zh','ja','ko']
PUB=["Published","Publié","Veröffentlicht","Publicado","Publicado","Опубликовано","منشور","已发布","公開済み","게시됨"]
RD=["Read the manual","Lire le manuel","Handbuch lesen","Leer el manual","Ler o manual","Читать руководство","اقرأ الدليل","阅读手册","マニュアルを読む","매뉴얼 읽기"]
IT=["The case of Italy","Le cas de l'Italie","Der Fall Italien","El caso de Italia","O caso de Itália","Случай Италии","حالة إيطاليا","意大利的情况","イタリアの事例","이탈리아의 사례"]
LB=["The interactive lab","Le laboratoire interactif","Das interaktive Labor","El laboratorio interactivo","O laboratório interativo","Интерактивная лаборатория","المختبر التفاعلي","互动实验室","インタラクティブ・ラボ","인터랙티브 실험실"]
F='<span class="tag ok">%s</span><a class="man-btn" href="manuali/centrali-nucleari.html">%s</a><a class="man-btn ghost" href="manuali/centrali-nucleari.html#17-sezione-italia">%s</a><a class="man-btn ghost" href="manuali/centrali-nucleari-animazioni.html">%s</a>'
h=F%('Pubblicato','Leggi il manuale','Il caso Italia','Il laboratorio interattivo')
V=json.load(open(B+'/src/voci.json',encoding='utf-8'))
old={o['k'] for o in V}; nid=max(int(o['id'][1:]) for o in V)
k=re.sub(r'<[^>]+>','',h); src=[];tr={l:[] for l in L}
if k not in old:
    nid+=1; i='v%04d'%nid; V.append({'k':k,'m':'html','h':h,'tag':'P','id':i}); src.append(i+'\t'+h)
    for j,l in enumerate(L): tr[l].append(i+'\t'+F%(PUB[j],RD[j],IT[j],LB[j]))
json.dump(V,open(B+'/src/voci.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
open(B+'/src/p40.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p40.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
