# Raggruppa i reattori di GeoNuclearData (ODbL 1.0, dati aggiornati al 3/3/2024) per sito e scrive
# aggiunte/centrali.json, usato dalla mappa del manuale. Uso: python3 strumenti/nucleare/mappa_dati.py
import json,os,re,collections
B=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(B+'/dati/geonucleardata-reactors.json',encoding='utf-8'))
ST={'Operational':'op','Under Construction':'uc','Planned':'pl','Suspended Operation':'so','Suspended Construction':'uc','Shutdown':'sh','Decommissioning Completed':'sh','Cancelled Construction':'x','Never Commissioned':'x','Unknown':'x'}
siti=collections.OrderedDict()
for r in d:
    if r['Latitude'] is None or ST[r['Status']]=='x': continue
    nome=re.sub(r'\s*\(.*?\)','',r['Name'])
    nome=re.sub(r'[- ]?\d+[A-Z]?$','',nome).strip(' -')
    k=(nome,r['Country'])
    s=siti.setdefault(k,{'n':nome,'c':r['Country'],'la':r['Latitude'],'lo':r['Longitude'],'r':[]})
    s['r'].append([ST[r['Status']],r['ReactorType'] or '?',r['ReactorModel'] or '',r['Capacity'] or 0])
out=[]
for s in siti.values():
    out.append([s['n'],s['c'],round(s['la'],3),round(s['lo'],3),s['r']])
json.dump(out,open(B+'/aggiunte/centrali.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(out),'siti',sum(len(s[4]) for s in out),'reattori')
