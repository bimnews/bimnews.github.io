---
name: aggiornamento-bim-news
description: Aggiornamento BIM News. Usala per ogni modifica o pubblicazione del sito https://bimnews.github.io/ (repository bimnews/bimnews.github.io) e per la rassegna settimanale della domenica notte. Contiene i criteri di Marco, la procedura di pubblicazione, i controlli e la regola del riepilogo breve con il link al registro.
---

# Aggiornamento BIM News

Fonte delle regole: `CLAUDE.md` (stato, decisioni, regole fisse) e, per la rassegna, `strumenti/task-settimanale.md`. Rileggili sempre: possono cambiare. Se questa skill e quei file non concordano, valgono quei file.

## Criteri di Marco (in breve)

- Italiano, del tu, si parte dalla risposta. Mai inventare: ogni notizia, data, numero e link si verifica aprendo la pagina.
- Sito gratis per tutti, nessun cookie di tracciamento, nessuna richiesta a domini esterni prima di un clic.
- Fonti: istituzionali, stampa autorevole, grandi aziende. Mai blog, social, lanci di prodotti, cronaca locale. Niente servizi che chiedono un'email (OpenAlex no, Crossref sì); mai l'email di Marco verso servizi esterni.
- Nelle pagine solo ciò che è vero oggi per chi legge: nessuna frase sul nostro lavoro interno o sui lavori futuri (vale anche per il memo `m`).
- **Niente Alto Adige né norme provinciali (Marco, 27/12/2026):** nei testi del sito e nei manuali niente riferimenti che facciano ruotare tutto attorno all'Alto Adige, e niente parametri, strutture dati o leggi provinciali: si usano norme nazionali o internazionali ed esempi neutri. Il taglio del sito è generico: un confronto tra l'Italia e il resto del mondo. Una notizia locale entra solo se ha un contributo concreto al BIM, come per qualsiasi altra regione.
- Cambiamenti grandi alla grafica: prima un'anteprima (screenshot) e il sì di Marco.
- Non lanciare `strumenti/faq.py`; non lanciare a mano il task settimanale; non pubblicare «Suoni per chitarra con il modeler» né la bozza «La prima routine».

## Procedura di un aggiornamento

1. `git fetch origin main` e riparti da main aggiornato.
2. Fai la modifica. Dati delle notizie solo con script (`strumenti/add_news.py`). Testi nuovi del sito: pacchetto di traduzione `strumenti/lingue/pNN_*.py`, `extract.js` (server su 8765), `compila.py`.
3. Aumenta la revisione `<meta name="revisione" content="N · GG/MM/AAAA">` (controlla l'ultima su main: altre sessioni possono averla già usata).
4. Dopo ogni modifica di `index.html`, di `assets/notizie.json` o di un manuale: `python3 strumenti/lingue/pagine.py` (per ultimo). Genera pagine in lingua, `/notizie/`, dati SEO dei manuali e `sitemap.xml`. Un manuale nuovo va prima aggiunto a `TITOLI` e `PUBBLICATI` in `strumenti/seo_manuali.py`.
5. Controlla con Playwright su `python3 -m http.server 8765`: nessun errore JS, viste toccate a posto, telefono senza scorrimento orizzontale, `#fc-strip` intera a 1280×650 se tocchi la home.
6. Pubblica: lavoro normale = ramo, PR con `gh api`, merge squash; rassegna settimanale = commit diretto su main.
7. Aggiorna `CLAUDE.md` (stato dei lavori) e il registro (sotto).

## Riepilogo: registro + poche parole

- Il resoconto completo va in cima a `registro/aggiornamenti.md` (data, revisione, cosa è cambiato, cosa deve sapere o decidere Marco), nello stesso commit dell'aggiornamento.
- A Marco in chat al massimo poche decine di parole: l'esito, ciò che deve decidere, e il link https://github.com/bimnews/bimnews.github.io/blob/main/registro/aggiornamenti.md
- Se la pubblicazione fallisce, dillo chiaramente in chat (il registro non è su main).
