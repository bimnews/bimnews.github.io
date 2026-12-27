# Revisione 202 (27/12/2026): tolti dalle voci esistenti i riferimenti all'Alto Adige e ai parametri provinciali.
# Cambia le voci sul posto (stesso id): src/voci.json, src/pNN.txt e tr/<lingua>/pNN.txt. Uso: una volta sola.
import json,glob,os,re
B=os.path.dirname(os.path.abspath(__file__))
L=['en','fr','de','es','pt','ru','ar','zh','ja','ko']
# id: (sostituzione italiana, [sostituzione per lingua]); None = testo intero
S={
'v0028':(("dall'Alto Adige al resto del mondo","da tutto il mondo"),[("from South Tyrol to the rest of the world","from all over the world"),("du BIM, du Haut-Adige au reste du monde","du BIM dans le monde entier"),("von Südtirol bis in den Rest der Welt","aus der ganzen Welt"),("del Alto Adigio al resto del mundo","de todo el mundo"),("do Alto Ádige ao resto do mundo","de todo o mundo"),("от Южного Тироля до остального мира","со всего мира"),("من جنوب تيرول إلى بقية العالم","من جميع أنحاء العالم"),("从南蒂罗尔到世界各地的 BIM 新动态","来自世界各地的 BIM 新动态"),("南チロルから世界各地まで、BIM の","世界各地の BIM の"),("남티롤에서 세계 곳곳까지, 매주 모은 BIM 소식","세계 곳곳에서 매주 모은 BIM 소식")]),
'v0599':((", per esempio quelli della struttura dati provinciale",""),[(", for example those of the provincial data structure",""),(", par exemple ceux de la structure de données provinciale",""),(", etwa die der Datenstruktur der Provinz",""),(", por ejemplo los de la estructura de datos provincial",""),(", por exemplo os da estrutura de dados provincial",""),(", например параметры провинциальной структуры данных",""),("، مثل معاملات هيكل البيانات الخاص بالمقاطعة",""),("（例如省级数据结构中的参数）",""),("（たとえば県のデータ構造のもの）",""),("(예: 주 데이터 구조의 매개변수)","")]),
'v0613':(("l'elenco prezzi provinciale","il prezzario"),[("provincial price list","price list"),("bordereau de prix provincial","bordereau de prix"),("Preisverzeichnis der Provinz","Preisverzeichnis"),("banco de precios provincial","banco de precios"),("tabela de preços provincial","tabela de preços"),("провинциальному прейскуранту","прейскуранту"),("بقائمة أسعار المقاطعة","بقائمة الأسعار"),("省级价格表","价格表"),("県の単価表","単価表"),("주 단가표","단가표")]),
'v0627':(("con struttura dati provinciale","con la struttura dati del committente"),[("the provincial data structure","the client's data structure"),("la structure de données provinciale","la structure de données du maître d'ouvrage"),("der Datenstruktur der Provinz","der Datenstruktur des Auftraggebers"),("la estructura de datos provincial","la estructura de datos del promotor"),("a estrutura de dados provincial","a estrutura de dados do dono de obra"),("провинциальной структурой данных","структурой данных заказчика"),("هيكل بيانات المقاطعة","هيكل بيانات المالك"),("省级数据结构","业主数据结构"),("県のデータ構造","発注者のデータ構造"),("주 데이터 구조","발주처 데이터 구조")]),
'v0628':(("dalla Provincia di Bolzano","dal committente pubblico"),[("the Province of Bolzano","the public client"),("la Province de Bolzano","le maître d'ouvrage public"),("von der Provinz Bozen","vom öffentlichen Auftraggeber"),("la Provincia de Bolzano","el promotor público"),("pela Província de Bolzano","pelo dono de obra público"),("провинция Больцано","государственный заказчик"),("تطلبها مقاطعة بولزانو","يطلبها المالك العام"),("博尔扎诺自治省","公共业主"),("ボルツァーノ自治県","公共発注者"),("볼차노 자치주가","공공 발주처가")]),
'v1690':((", l'estensione della Provincia di Bolzano, una famiglia MEP vera e una"," e una"),[(", the extension of the Province of Bolzano, a real MEP family and one"," and one"),(", l'extension de la Province de Bolzano, une vraie famille MEP et une"," et une"),(", der Erweiterung der Provinz Bozen, einer echten MEP-Familie und einer"," und einer"),(", la extensión de la Provincia de Bolzano, una familia MEP real y una"," y una"),(", a extensão da Província de Bolzano, uma família MEP real e uma"," e uma"),(", расширением провинции Больцано, настоящим MEP-семейством и"," и"),("، وامتداد مقاطعة بولتسانو، وعائلة MEP حقيقية، وسؤال"," وسؤال"),("、博尔扎诺省的扩展、一个真实的 MEP 族，以及一个问题","，以及一个问题"),("、ボルツァーノ自治県の拡張、実際の MEP ファミリ、そして","、そして"),(", 볼차노 자치주의 확장, 실제 MEP 패밀리, 그리고",", 그리고")]),
'v1700':((", con quelle provinciali dell'Alto Adige, e dà"," e dà"),[(", together with the provincial rules of South Tyrol, and gives"," and gives"),(", avec celles de la province du Haut-Adige, et donne"," et donne"),(", ergänzt um die Landesbestimmungen Südtirols, und nennt"," und nennt"),(", con la provincial del Alto Adigio, y da"," y da"),(", com as provinciais do Alto Ádige, e dá"," e dá"),(" вместе с провинциальными правилами Южного Тироля и"," и"),("، مع القواعد الإقليمية لجنوب تيرول، ويذكر"," ويذكر"),("及南蒂罗尔的省级规定",""),("と南チロルの州規則",""),("과 남티롤 주 규정을","을")]),
'v1823':(("In Alto Adige","In Italia"),[("In South Tyrol","In Italy"),("Dans le Haut-Adige","En Italie"),("In Südtirol","In Italien"),("En el Alto Adigio","En Italia"),("No Alto Ádige","Em Itália"),("В Южном Тироле","В Италии"),("في جنوب تيرول","في إيطاليا"),("在南蒂罗尔","在意大利"),("南チロルで","イタリアで"),("남티롤에서","이탈리아에서")]),
'v1833':((("Bolzano e Vienna","Vienna"),("alla Riforma Abitare 2025 dell'Alto Adige","alla Costituzione")),[(("Bolzano and Vienna","Vienna"),("South Tyrol's 2025 housing reform","the Italian Constitution")),(("Bolzano et Vienne","Vienne"),("à la réforme du logement 2025 du Haut-Adige","à la Constitution italienne")),(("Bozen und Wien","Wien"),("zur Südtiroler Wohnreform 2025","zur italienischen Verfassung")),(("Bolzano y Viena","Viena"),("a la reforma de la vivienda 2025 del Alto Adigio","a la Constitución italiana")),(("Bolzano e Viena","Viena"),("à reforma da habitação 2025 do Alto Ádige","à Constituição italiana")),(("Больцано и Вена","Вена"),("жилищной реформы Южного Тироля 2025 года","Конституции Италии")),(("بولزانو وفيينا","فيينا"),("إصلاح السكن لعام 2025 في جنوب تيرول","الدستور الإيطالي")),(("博尔扎诺与维也纳","维也纳"),("南蒂罗尔2025年住房改革","意大利宪法")),(("ボルツァーノとウィーン","ウィーン"),("南チロルの2025年住宅改革","イタリア憲法")),(("볼차노와 빈","빈"),("남티롤 2025년 주택 개혁","이탈리아 헌법"))]),
'v1894':(("lavora in Alto Adige","lavora anche in tedesco"),[("people who work in South Tyrol","people who also work in German"),("ceux qui travaillent dans le Haut-Adige","ceux qui travaillent aussi en allemand"),("alle, die in Südtirol arbeiten","alle, die auch auf Deutsch arbeiten"),("quien trabaja en el Alto Adigio","quien trabaja también en alemán"),("quem trabalha no Alto Ádige","quem trabalha também em alemão"),("работает в Южном Тироле","работает и на немецком языке"),("لمن يعمل في جنوب تيرول","لمن يعمل بالألمانية أيضًا"),("专为在南蒂罗尔工作的人设计","专为也用德语工作的人设计"),("南チロルで働く人","ドイツ語でも仕事をする人"),("남티롤에서 일하는 사람","독일어로도 일하는 사람")]),
}
def ap(t,s,w):
    for a,b in (s if isinstance(s[0],tuple) else (s,)):
        if t.count(a)!=1: print('!!',w,repr(a),t.count(a))
        t=t.replace(a,b)
    return t
V=json.load(open(B+'/src/voci.json',encoding='utf-8'))
for o in V:
    if o['id'] in S:
        for c in ('k','h'): o[c]=ap(o[c],S[o['id']][0],o['id'])
json.dump(V,open(B+'/src/voci.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
def righe(f,j):
    t=open(f,encoding='utf-8').read().split('\n');ch=False
    for n,r in enumerate(t):
        i,_,x=r.partition('\t')
        if i in S and x: t[n]=i+'\t'+ap(x,S[i][0] if j is None else S[i][1][j],f[-12:]+i);ch=True
    if ch: open(f,'w',encoding='utf-8').write('\n'.join(t))
for f in glob.glob(B+'/src/p*.txt'): righe(f,None)
for j,l in enumerate(L):
    for f in glob.glob(B+'/tr/%s/p*.txt'%l): righe(f,j)
