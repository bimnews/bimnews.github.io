# Pacchetto p45: scheda «Omnijam» nel Portfolio → Progetti personali con Claude (21/12/2026).
# Uso: python3 strumenti/lingue/p45_omnijam.py
# Corregge anche la voce v1869 (p36): era un blocco HTML con il link di Japan Hero e il testo
# «PubblicatoApri l'app ↗», uguale a quello di Bauheld e Omnijam; il motore sostituiva i blocchi
# con lo stesso testo e metteva il link di Japan Hero anche nelle altre schede. Ora è il solo
# testo «Apri l'app ↗» («Pubblicato» ha già la sua voce), così ogni scheda tiene il suo link.
import json,os,re,importlib.util
B=os.path.dirname(os.path.abspath(__file__))
L=['en', 'fr', 'de', 'es', 'pt', 'ru', 'ar', 'zh', 'ja', 'ko']
# istruzioni per il computer: le traduzioni di Bauheld (p43, da p38 di Japan Hero) con il nome cambiato
src43=open(B+'/p43_bauheld.py',encoding='utf-8').read()
g={'__file__':B+'/p43_bauheld.py'}
exec(src43.split('V=json.load')[0],g)
PC=[k for k in g['T'] if k.startswith('<b>Computer</b>')][0]
T={
"Musica · app":["Music · app","Musique · app","Musik · App","Música · app","Música · app","Музыка · приложение","موسيقى · تطبيق","音乐 · 应用","音楽 · アプリ","음악 · 앱"],
"Accordi, accordatore e suoni per oltre cento strumenti musicali. Per chi suona con gli amici e per chi studia musica a casa: gratis, in 11 lingue, funziona anche senza connessione e non raccoglie dati.":[
"Chords, a tuner and sounds for more than a hundred musical instruments. For people who play with friends and for people who study music at home: free, in 11 languages, it also works offline and collects no data.",
"Accords, accordeur et sons pour plus de cent instruments de musique. Pour ceux qui jouent entre amis et pour ceux qui étudient la musique à la maison : gratuite, en 11 langues, elle fonctionne aussi hors ligne et ne collecte aucune donnée.",
"Akkorde, Stimmgerät und Klänge für über hundert Musikinstrumente. Für alle, die mit Freunden spielen, und für alle, die zu Hause Musik lernen: kostenlos, in 11 Sprachen, funktioniert auch offline und sammelt keine Daten.",
"Acordes, afinador y sonidos para más de cien instrumentos musicales. Para quien toca con los amigos y para quien estudia música en casa: gratis, en 11 idiomas, funciona también sin conexión y no recoge datos.",
"Acordes, afinador e sons para mais de cem instrumentos musicais. Para quem toca com os amigos e para quem estuda música em casa: grátis, em 11 línguas, funciona também sem ligação e não recolhe dados.",
"Аккорды, тюнер и звуки более чем ста музыкальных инструментов. Для тех, кто играет с друзьями, и для тех, кто занимается музыкой дома: бесплатно, на 11 языках, работает и без подключения и не собирает данные.",
"كوردات وموالف وأصوات لأكثر من مئة آلة موسيقية. لمن يعزف مع الأصدقاء ولمن يدرس الموسيقى في البيت: مجاني، بـ11 لغة، يعمل أيضًا دون اتصال ولا يجمع أي بيانات.",
"和弦、调音器和一百多种乐器的音色。适合和朋友一起演奏的人，也适合在家学习音乐的人：免费，支持 11 种语言，离线也能使用，不收集任何数据。",
"コード、チューナー、そして百種類以上の楽器の音。仲間と演奏する人にも、家で音楽を学ぶ人にも：無料、11 言語対応、オフラインでも動き、データを集めません。",
"코드, 튜너, 그리고 백 가지가 넘는 악기의 소리. 친구들과 연주하는 사람에게도, 집에서 음악을 공부하는 사람에게도: 무료이고 11개 언어를 지원하며 오프라인에서도 작동하고 데이터를 수집하지 않습니다."],
PC.replace('Bauheld','Omnijam'):[v.replace('Bauheld','Omnijam') for v in g['T'][PC]],
}
V=json.load(open(B+'/src/voci.json',encoding='utf-8'))
# correzione di v1869
for o in V:
    if o['id']=='v1869' and o['m']=='html':
        o.update(k="Apri l'app ↗",m='text',h="Apri l'app ↗",tag='A')
        for f in [B+'/src/p36.txt']+[B+'/tr/%s/p36.txt'%l for l in L]:
            t=open(f,encoding='utf-8').read().split('\n')
            t=[('v1869\t'+re.sub(r'<[^>]+>','',re.search(r'<a [^>]*>(.*?)</a>',x).group(1))) if x.startswith('v1869\t') else x for x in t]
            open(f,'w',encoding='utf-8').write('\n'.join(t))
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
open(B+'/src/p45.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p45.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
