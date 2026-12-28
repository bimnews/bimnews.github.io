# Pacchetto p50: scheda «Mnemoleev» nel Portfolio → Progetti personali con Claude (28/12/2026).
# Uso: python3 strumenti/lingue/p50_mnemoleev.py
# Solo voci di testo: i pulsanti con i link si traducono come testi sciolti (vedi p45).
import json,os,re
B=os.path.dirname(os.path.abspath(__file__))
L=['en', 'fr', 'de', 'es', 'pt', 'ru', 'ar', 'zh', 'ja', 'ko']
T=json.load(open(B+'/p50_testi.json',encoding='utf-8'))
# istruzioni per il computer: le traduzioni di Bauheld (p43) con il nome cambiato, come in p45
g={'__file__':B+'/p43_bauheld.py'}
exec(open(B+'/p43_bauheld.py',encoding='utf-8').read().split('V=json.load')[0],g)
PC=[k for k in g['T'] if k.startswith('<b>Computer</b>')][0]
T[PC.replace('Bauheld','Mnemoleev')]=[v.replace('Bauheld','Mnemoleev') for v in g['T'][PC]]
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
open(B+'/src/p50.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p50.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
