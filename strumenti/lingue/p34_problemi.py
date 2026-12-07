# Pacchetto p34 (riscritto il 7/12/2026 per la pubblicazione ufficiale): «I problemi della progettazione» (Nello studio): introduzione e pulsante «Leggi la bozza» delle 12 schede.
# Il pulsante si traduce come testo sciolto (non come blocco HTML), così i 12 link non si scambiano tra loro.
# Uso: python3 strumenti/lingue/p34_problemi.py
import json,os
B=os.path.dirname(os.path.abspath(__file__))
L=['en','fr','de','es','pt','ru','ar','zh','ja','ko']
T={
"Per ogni problema un articolo: i dati e le soluzioni già adottate nel mondo, con le fonti, poi una mia proposta concreta per uno studio.":[
"One article per problem: the data and the solutions already adopted around the world, with sources, then my own concrete proposal for a design practice.",
"Un article par problème : les données et les solutions déjà adoptées dans le monde, avec les sources, puis ma proposition concrète pour un bureau d'études.",
"Ein Artikel pro Problem: Daten und bereits weltweit umgesetzte Lösungen, mit Quellen, dann mein konkreter Vorschlag für ein Planungsbüro.",
"Un artículo por problema: los datos y las soluciones ya adoptadas en el mundo, con las fuentes, y después mi propuesta concreta para un estudio.",
"Um artigo por problema: os dados e as soluções já adotadas no mundo, com as fontes, e depois a minha proposta concreta para um gabinete de projeto.",
"По статье на каждую проблему: данные и решения, уже принятые в мире, с источниками, а затем моё конкретное предложение для проектного бюро.",
"مقال لكل مشكلة: البيانات والحلول المعتمدة في العالم، مع المصادر، ثم اقتراحي العملي لمكتب التصميم.",
"每个问题一篇文章：数据和世界各地已采用的解决方案，附来源，然后是我为设计事务所提出的具体建议。",
"問題ごとに一つの記事。データと世界ですでに採用されている解決策を出典つきで紹介し、設計事務所のための私の具体的な提案を示す。",
"문제마다 글 한 편: 데이터와 세계에서 이미 채택된 해법을 출처와 함께 소개하고, 설계 사무소를 위한 나의 구체적인 제안을 덧붙인다."],
"Pubblicato":["Published","Publié","Veröffentlicht","Publicado","Publicado","Опубликовано","منشور","已发布","公開済み","게시됨"],
"Leggi l'articolo":["Read the article","Lire l'article","Artikel lesen","Leer el artículo","Ler o artigo","Читать статью","اقرأ المقال","阅读文章","記事を読む","글 읽기"],
"Leggi la bozza":["Read the draft","Lire le brouillon","Entwurf lesen","Leer el borrador","Ler o rascunho","Читать черновик","اقرأ المسودة","阅读草稿","下書きを読む","초안 읽기"],
}
V=json.load(open(B+'/src/voci.json',encoding='utf-8'))
old={o['k'] for o in V}; nid=max(int(o['id'][1:]) for o in V)
src=[];tr={l:[] for l in L}
for k,vals in T.items():
  if k in old: continue
  nid+=1; o={'k':k,'m':'text','h':k,'tag':'P','id':'v%04d'%nid}; V.append(o)
  src.append(o['id']+'\t'+k)
  for i,l in enumerate(L): tr[l].append(o['id']+'\t'+vals[i])
json.dump(V,open(B+'/src/voci.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
open(B+'/src/p34.txt','w',encoding='utf-8').write('\n'.join(src)+'\n')
for l in L: open(B+'/tr/%s/p34.txt'%l,'w',encoding='utf-8').write('\n'.join(tr[l])+'\n')
print(len(src),'voci nuove')
