# Genera manuali/centrali-nucleari.html dal testo di Marco (strumenti/nucleare/sorgente.md, v2.2 del 14/12/2026).
# Toglie le parti di lavoro interno (riquadri «Da approfondire», registro, catalogo «da trascrivere», rimandi alla
# pagina di animazioni non pubblicata), poi converte con pandoc (gfm) e impagina nello stile dei manuali.
# Uso: python3 strumenti/nucleare/genera.py   (servono pandoc e bs4)
import os,re,subprocess
from bs4 import BeautifulSoup
B=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(B))
md=open(B+'/sorgente.md',encoding='utf-8').read()
md=re.sub(r'\A---\n.*?\n---\n','',md,flags=re.S)                      # front matter
md=re.sub(r'^# Centrali nucleari — il manuale\n','',md,flags=re.M)
md=re.sub(r'^> \*\*Come leggere questo documento\.\*\*.*?\n','',md,flags=re.M)
md=re.sub(r'^## Indice\n.*?\n---\n','',md,flags=re.S|re.M)
# riquadri di lavoro interno (una riga o più righe di blockquote)
md=re.sub(r'^> \*\*Da approfondire[^\n]*\n(>[^\n]*\n)*','',md,flags=re.M)
# rimandi al laboratorio interattivo (strumenti/nucleare/animazioni.html → manuali/centrali-nucleari-animazioni.html)
LAB={
 '> 🎬 **Animazioni**: nella pagina interattiva, sezione "Le tipologie di impianto", ogni famiglia':'> 🎬 **Animazioni**: nel [laboratorio interattivo](centrali-nucleari-animazioni.html#tipologie), sezione «Le tipologie di impianto», ogni famiglia',
 '> 🎬 **Animazioni collegate**: "Dentro il nocciolo" e "Una fissione al rallentatore" nella pagina interattiva.':'> 🎬 **Animazioni collegate**: [«Dentro il nocciolo»](centrali-nucleari-animazioni.html#nocciolo) e [«Una fissione al rallentatore»](centrali-nucleari-animazioni.html#fissione) nel laboratorio interattivo.',
 '> 🎬 Il **laboratorio di cinetica** nella pagina interattiva permette':'> 🎬 Il [**laboratorio di cinetica**](centrali-nucleari-animazioni.html#cinetica) permette',
 '> 🎬 **Grafici collegati**: sezione "I numeri del dibattito" nella pagina interattiva':'> 🎬 **Grafici collegati**: [«I numeri del dibattito»](centrali-nucleari-animazioni.html#grafici) nel laboratorio interattivo',
}
for a,b in LAB.items():
    assert a in md, a; md=md.replace(a,b)
md=re.sub(r'^> \*\*Allegato interattivo\.\*\*[^\n]*\n','> **Laboratorio interattivo.** I capitoli 3, 20 e 22 hanno una pagina compagna, il [laboratorio interattivo](centrali-nucleari-animazioni.html): la reazione a catena con barre di controllo e moderatore regolabili, la fissione passo per passo, gli schemi animati di sette tipologie di impianto (PWR, BWR, PHWR, HTGR, SFR, LFR, MSR), sei grafici sui numeri del dibattito e un laboratorio di cinetica (periodo del reattore, xeno dopo lo spegnimento, calore residuo, rallentamento dei neutroni).\n',md,flags=re.M)
md=md.replace('# PARTE II — APPROFONDIMENTI (versione 2.0)','# Parte II — Approfondimenti')
md=md.replace(' (video del canale, non trascritto)',' (video del canale)').replace(' (video \"Rubbiatron\" del canale, non trascritto)',' (video «Rubbiatron» del canale)')
md=md.replace(', non trascritto)',')')
md=re.sub(r'^- \*\*Sito web\*\*: non ho trovato[^\n]*\n','',md,flags=re.M)
md=re.sub(r'^1\. \*\*Elenco\*\*:[^\n]*\n','',md,flags=re.M)
md=md.replace('### 24.2 Come sono state fatte queste schede','### 24.2 Come leggere queste schede')
md=md.replace('### 24.4 Catalogo dei video da trascrivere nelle prossime versioni','### 24.4 Altri video del canale sui temi del manuale')
md=re.sub(r'^> Restano circa 140 video[^\n]*\n','',md,flags=re.M)
md=re.sub(r'^\*\*Metodo\.\*\* Data la mole[^\n]*?(Alcuni corsi hanno)',r'\1',md,flags=re.M)
md=md.replace('| Lezioni lette |','| Lezioni usate |')
md=md.replace('### 25.10 Cosa cambia nel resto del manuale','### 25.10 Dove si collegano al resto del manuale')
md=re.sub(r'^✏️ \*\*Aggiornamento rispetto al §17\*\*[^\n]*\n','',md,flags=re.M)
md=md.replace(': verificare la versione di riferimento.',': il dato dipende dalla versione del progetto.')
md=md.replace('> - 🧭 **Valutazione/opinione** della redazione, distinta dai fatti\n','> - 🧭 **Valutazione/opinione** della redazione, distinta dai fatti\n> - ⚠️ **Opinione o dato contestabile** (soprattutto nelle schede dei video)\n> - ✏️ **Correzione** di un lapsus o di un errore di trascrizione nella fonte\n',1)

# link aggiornati o non più raggiungibili (controllo del 14/12/2026)
md=md.replace('https://world-nuclear.org/images/articles/World%20Nuclear%20Performance%20Report%202025.pdf','https://world-nuclear.org/images/articles/World_Nuclear_Performance_Report_2025_ec7e189b.pdf')
md=md.replace('(dati riportati da [ts2.tech](https://ts2.tech/en/solar-vs-coal-vs-nuclear-lazards-2025-report-reveals-the-cheapest-power-source/); originale [Lazard LCOE+ 2025](https://www.lazard.com/media/uounhon4/lazards-lcoeplus-june-2025.pdf)). È disponibile anche l\'edizione 2026 (v19), da consultare per l\'aggiornamento.','([Lazard LCOE+ 2025](https://www.lazard.com/media/5tlbhyla/lazards-lcoeplus-june-2025-_vf.pdf)).')
md=md.replace(' ([BMK Austria](https://bmk.gv.at/dam/jcr:2755122b-80fe-497c-9a95-791d55c8a143/18_nuclear_waste.pdf))',' (BMK, Austria; il documento non è più raggiungibile sul sito del ministero a dicembre 2026)')
md=md.replace(' ([Vozpópuli](https://www.vozpopuli.com/indux/en/chinas-mini-reactor-does-not-look-like-a-giant-plant-but-it-can-power-homes-desalinate-water-and-change-remote-energy/5511/)). Da verificare',' (fonte: Vozpópuli, articolo non più raggiungibile a dicembre 2026). Da verificare su PRIS')
md=md.replace('### 18.3 Canali YouTube (prima selezione)','### 18.3 Canali YouTube')
md=re.sub(r'^> Verificati come esistenti in questa ricerca[^\n]*\n','',md,flags=re.M)
for bad in ['ts2.tech','uounhon4','18_nuclear_waste','vozpopuli.com','in questa ricerca']:
    assert bad not in md, bad
# registro: si tiene solo l'avvertenza
md=re.sub(r'^## 29\. Registro aggiornamenti e trascrizioni\n.*?(?=^### Avvertenza)','',md,flags=re.S|re.M)
md=md.replace('### Avvertenza','## Avvertenza')
for bad in ['Da approfondire','pagina interattiva','prossime versioni','versioni precedenti','non ho trovato']:
    assert bad not in md, bad
html=subprocess.run(['pandoc','-f','gfm','-t','html5','--wrap=none'],input=md,capture_output=True,text=True,check=True).stdout
S=BeautifulSoup(html,'html.parser')
for hr in S.find_all('hr'): hr.decompose()
for a in S.find_all('a',href=True):
    if a['href'].startswith('http'): a['target']='_blank'; a['rel']='noopener'
for t in S.find_all('table'):
    w=S.new_tag('div',attrs={'class':'tbl'}); t.wrap(w)
for q in S.find_all('blockquote'):
    q.name='div'; q['class']='box tip'
# capitoli: ogni h2 apre una section.ch; h1 diventa un separatore di parte
out=[]; toc=[]; cur=None
for el in list(S.contents):
    if getattr(el,'name',None)=='h1':
        cur=None; out.append('<div class="part"><span>%s</span></div>'%el.get_text()); toc.append('<li class="tp">%s</li>'%el.get_text()); continue
    if getattr(el,'name',None)=='h2':
        txt=el.get_text(); m=re.match(r'(\d+)\.\s*(.*)',txt)
        n,t=(m.group(1),m.group(2)) if m else ('≡',txt)
        cid=el.get('id') or 'avvertenza'
        cur=[]; out.append(cur)
        cur.append('<section class="ch" id="%s">\n<div class="ch-h"><span class="ch-n">%s</span><h2>%s</h2></div>'%(cid,n,t))
        toc.append('<li><a href="#%s">%s · %s</a></li>'%(cid,n,t)); continue
    if cur is None:
        if str(el).strip(): out.append(str(el))
    else: cur.append(str(el))
body=''
for o in out:
    body+=('\n'.join(o)+'\n</section>\n') if isinstance(o,list) else o+'\n'
# h3/h4 numerati restano; i sottotitoli h4 diventano h4, gli h5 non servono
tpl=open(B+'/modello.html',encoding='utf-8').read()
page=tpl.replace('{{TOC}}','\n'.join(toc)).replace('{{BODY}}',body)
open(R+'/manuali/centrali-nucleari.html','w',encoding='utf-8').write(page)
lab=open(B+'/animazioni.html',encoding='utf-8').read()
k='<div class="kicker">BIM News · Manuale sulle centrali nucleari · allegato interattivo</div>'
assert k in lab
lab=lab.replace(k,'<div class="kicker"><a href="centrali-nucleari.html" style="color:inherit">← Centrali nucleari: il manuale</a> · laboratorio interattivo</div>')
open(R+'/manuali/'+'centrali-nucleari-animazioni.html','w',encoding='utf-8').write(lab)
print('scritto',len(page),'byte,',len([t for t in toc if 'href' in t]),'capitoli')
