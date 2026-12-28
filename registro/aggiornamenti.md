# Registro degli aggiornamenti di BIM News

Resoconto di ogni aggiornamento del sito, il più recente in alto. In chat Marco riceve solo poche righe e il link a questa pagina.

## 28/12/2026 · revisione 206 · SEO

- **Home:** `/` è sempre in italiano, qualunque sia la lingua del browser o quella salvata. Chi usa un'altra lingua vede un avviso richiudibile con il link alla sua versione; il selettore porta a `/en/`, `/de/` e così via. Sostituisce la regola del 24/11.
- **Notizie:** nuove pagine leggibili senza JavaScript, solo in italiano, con le 141 notizie del 2026: indice `/notizie/`, quattro periodi (gennaio–marzo, aprile–giugno, luglio–settembre, ottobre) e una pagina a settimana dal 2 novembre. Link nel piè di pagina. I vecchi indirizzi con `#` funzionano. La rassegna settimanale genera la pagina nuova da sola.
- **Manuali:** title nuovi e canonical nei 44 manuali pubblicati, «Manuali affini» in 14. Le 27 figure animate isolate hanno `noindex`: si leggono dentro i manuali.
- **Quattro title diversi dalla tabella approvata**, perché il termine non era nel testo della pagina:
  - `dati-pubblici`: «Parametri BIM per committenti pubblici: dizionario, IFC e IDS» (invece di «opere pubbliche»);
  - `termosanitario-01`: «Fabbisogno e carico termico: calcolo per l'impianto»;
  - `problemi-08`: «Verifiche normative in BIM: i controlli automatici» (tolto «code checking»);
  - `problemi-11`: «As-built e gestione dell'opera: i dati BIM a fine lavori» (tolto «facility management»).
- **Rifiniture:** un solo h1 in home, Open Graph con un'immagine del globo, dati strutturati (WebSite e Person in home, Article nei manuali; il convertitore è indicato come applicazione web). Nei manuali sei indicato come curatore e non come autore, perché molti testi sono scritti con Claude. `x-default` punta a `/en/`.
- **Sitemap:** 69 indirizzi; la data cambia solo quando cambia il contenuto.
- **Versioni in lingua:** le traduzioni ora sono scritte nell'HTML delle 10 pagine, non più aggiunte solo dal JavaScript.
- **Tolte** cinque schermate di prova (`om_*.png`) rimaste nella cartella principale.
- **Da fare in Search Console:** inviare di nuovo `sitemap.xml`, poi chiedere l'indicizzazione di questi indirizzi, dal più importante:
  1. https://bimnews.github.io/
  2. https://bimnews.github.io/notizie/
  3. https://bimnews.github.io/notizie/2026-12-21/
  4. https://bimnews.github.io/notizie/2026-12-14/
  5. https://bimnews.github.io/manuali/ifc-da-zero.html
  6. https://bimnews.github.io/manuali/libreria-ifc.html
  7. https://bimnews.github.io/manuali/property-set-ifc-revit.html
  8. https://bimnews.github.io/manuali/georeferenziazione-ifc.html
  9. https://bimnews.github.io/manuali/convertitore-georeferenziazione.html
  10. https://bimnews.github.io/en/
- **Non verificabile da qui:** come Google leggerà le pagine e quando le indicizzerà.

## 28/12/2026 · revisione 205 · Portfolio, «Mnemoleev»

- **Portfolio → Progetti personali con Claude:** nuova scheda 10 «Mnemoleev», l'app per imparare a memoria la tavola periodica, con «Apri l'app», le istruzioni per installarla e i crediti. Tradotta nelle 11 lingue.
- **La tua email non è nella scheda:** sul sito compare solo nell'informativa privacy, per scelta contro lo spam, e le altre schede non indicano l'autore.
- **Rassegna settimanale:** il task di questa sessione è disattivato (28/12/2026), in vista della sessione nuova. Il prompt per aprirla è in `registro/prompt-nuova-sessione.md`. Finché la nuova sessione non crea il suo task, la rassegna non parte: il prossimo giro sarebbe lunedì 4 gennaio.

## 28/12/2026 · revisione 204 · Portfolio, «Il viaggio del RUP»

- **Portfolio → Progetti personali con Claude:** nuova scheda 09 «Il viaggio del RUP», gioco didattico sugli appalti, con il pulsante «Gioca» che lo apre in una nuova scheda. Tradotta nelle 11 lingue.
- **Senza link al codice:** il repository del gioco è privato, chi clicca troverebbe un errore.
- **Diverso dalla descrizione di partenza:** nel gioco online si giocano i primi tre capitoli su nove, e la scheda lo dice; Brunelleschi non è citato perché nel gioco ancora non c'è. Da aggiornare quando arrivano i capitoli nuovi.

## 28/12/2026 · revisione 203 · rassegna 21–27/12

Settimana di Natale: poche notizie, tutte con la fonte aperta e letta.

- **5 notizie nuove:**
  - Italia: la UNI 11337-14, sulla gestione informativa digitale nei contratti pubblici, è in inchiesta pubblica finale fino al 15 febbraio 2027.
  - Giappone: strategia digitale per tutta la vita degli edifici; confermata per la primavera 2029 la verifica dei permessi sui dati IFC.
  - Cina: più BIM e norme per la costruzione intelligente tra le priorità del 2027.
  - Turchia: permessi di costruire elettronici dal 1° luglio 2027.
  - Corea del Sud: progetto esecutivo tutto in BIM per il quartiere pubblico di Hwaseong Jinan.
- **BIM Accademia:** 20 articoli nuovi (199 in tutto), da Messico, Perù, Malesia, Indonesia, Turchia, Spagna, Italia e altri paesi.
- **Agenda:** 4 appuntamenti (conferenze gratuite a Hannover, corso gratuito a Tokyo, Construction Summit di Amburgo, DCS Assembly di Dubai). **Scadenze:** il 15 febbraio 2027 per commentare la UNI 11337-14. **Video:** 6 webinar italiani di buildingSMART Italia e ASSOBIM.
- **Da sapere:**
  - Giappone: la pagina del ministero non riporta il giorno di pubblicazione; ho usato il 25 dicembre, data dell'elenco dei membri. È spiegato nella scheda.
  - Turchia: il testo in Gazzetta ufficiale non cita il BIM; il collegamento lo riporta l'agenzia DHA. È spiegato nella scheda, e per questo non è tra le scadenze.
  - Cina: il sito del ministero non rispondeva; le fonti sono due testate che riportano la conferenza.
  - UNI 11337-14: la fonte è BibLus, non la scheda UNI.
- **Cercati senza notizie valide della settimana:** Germania, Austria, Svizzera, Francia, Paesi Bassi, paesi nordici e baltici, Polonia, Cechia, Slovenia, Croazia, Serbia, Romania, Ucraina, Russia, Portogallo, Spagna, Regno Unito, Stati Uniti, Canada, Australia, Nuova Zelanda, Brasile, Cile, Perù, India, Vietnam, Taiwan, Hong Kong, Singapore, Sud-est asiatico, Kazakistan, Uzbekistan, paesi del Golfo, Africa orientale, occidentale e meridionale.

## 27/12/2026 · revisione 202 · Via l'Alto Adige e le norme provinciali

- **Home, BIM News e risultati di Google:** «dall'Alto Adige al mondo» diventa «da tutto il mondo», in tutte le 11 lingue.
- **Schede del curatore:** famiglie Revit, Property Set, i-project, antincendio, dizionario dei dati, articolo Zen e Bauheld non citano più la provincia.
- **Guida antincendio:** segue solo le norme italiane. Tolta l'opzione «Alto Adige»; resta un avviso che alcune regioni e province autonome hanno regole proprie, da chiedere all'ufficio competente. Senza, chi la usa per un edificio in quelle zone avrebbe indicazioni sbagliate.
- **Dizionario dei dati pubblici, versione 0.2:** restano i 28 parametri nazionali; tolti l'estensione provinciale (8 parametri), il capitolo che la spiegava e quello sulla famiglia «Punto luce» bilingue. Rifatti Excel, JSON e IDS.
- **Altri manuali:** checklist BIM-MEP, Property Set (con il file di esempio e il PDF), i-project (con il PDF), famiglie Revit, georeferenziazione, convertitore, esodo e sette articoli dei «Problemi della progettazione». Nell'articolo Zen tolta la parte sulla Riforma Abitare.
- **Rimasti:** dove lavori e il tuo percorso nel Profilo, lo scautismo e il kung fu, le competenze e il progetto CasaClima, il paragrafo sui prezzi delle case a Bolzano nell'articolo Zen, le due notizie di BIM News sull'Alto Adige e i due eventi di Bolzano in agenda.
- **Taglio del sito (deciso il 27/12/2026):** più generico, un confronto tra l'Italia e il resto del mondo. Le due notizie e i due eventi restano.
- **Da ora in poi:** la regola vale anche per la rassegna settimanale, che non cerca più tra le fonti della provincia.

## 24/12/2026 · revisione 201 · Portfolio, tolta la scheda del software per gli impianti

- **Portfolio → Progetti personali con Claude:** tolta per ora la scheda 04 «Il software per disegnare gli impianti». Le schede ora sono 8: 04 Japan Hero, 05 Archimede BIM, 06 Bauheld, 07 English Trip, 08 Omnijam.
- Tolta in tutte le lingue; le traduzioni restano conservate, così si può rimettere in fretta.

## 24/12/2026 · nessuna revisione · Nuova sessione per la rassegna settimanale

- La rassegna del lunedì passa a una conversazione nuova («BIM News rassegna settimanale»), con un task nuovo alla stessa ora: primo giro lunedì 28/12/2026 alle 0:13 (ora di Roma). Il task precedente resta disattivato.
- Scrittura sul repository provata e riuscita. Il sito non cambia; aggiornata solo la sezione «Attività programmate» di `CLAUDE.md`.

## 24/12/2026 · revisione 200 · Pedal Lab, beta pubblica

- **Portfolio → Progetti personali con Claude, scheda 03:** «Il software per l'effettistica» (Work in progress) diventa **Pedal Lab**: pedaliera virtuale per chitarra, gratuita e open source (AGPLv3), per Windows. Cosa contiene, cosa serve per usarla, le avvertenze (beta non ancora provata a fondo, interfaccia in italiano, programma non firmato) e come si aggiorna dal programma.
- **Pulsanti:** «Scarica la beta ↗» scarica sempre l'ultima versione (`releases/latest/download/PedalLab-Setup.exe`), quindi a ogni nuova versione il sito non va toccato; «Segnalazioni e idee ↗» e «Codice sorgente ↗» portano al repository.
- Come Archimede BIM, non entra in BIM News: le regole escludono i lanci di prodotti.
- Tradotta nelle 10 lingue (pacchetto p47, solo voci di testo).

## 24/12/2026 · revisione 199 · Archimede BIM, beta pubblica

- **Portfolio → Progetti personali con Claude, scheda 06:** «Il software BIM» (Work in progress) diventa **Archimede BIM**, con il testo dell'annuncio della beta: programma BIM per Windows, gratuito, licenza MPL-2.0, in italiano, inglese e tedesco; cosa fa già (modellazione, IFC/IDS/BCF, nuvole di punti, DWG, lavoro in team, nodi, assistente AI) e le avvertenze (beta, programma non firmato, aggiornamenti automatici). Etichetta «Beta», pulsanti «Scarica la beta ↗» (release più recente, oggi v0.2.0 del 24/12/2026, verificata aperta) e «Segnalazioni e idee ↗» (issues del repository delle release).
- **«Open source» tolto:** il codice sorgente non è pubblico, quindi la scheda scrive solo «gratuito, con licenza MPL-2.0». Se il codice verrà aperto si può aggiungere.
- Archimede BIM non entra in BIM News: le regole escludono i lanci di prodotti.
- Tradotta nelle 10 lingue (pacchetto p46, solo voci di testo, così i link non si scambiano), provata in italiano, inglese, tedesco, giapponese e arabo, su computer e telefono: si apre e si chiude, nessuno sbordo, nessun errore.

## 23/12/2026 · revisione 198 · Bauheld, English Trip e Omnijam nel Portfolio

- **Portfolio → Progetti personali con Claude**, tre schede di app pubblicate, tutte con «Apri l'app ↗» e provate dal vivo (pagina 200, service worker, nessun cookie, nessuna richiesta ad altri domini):
  - **07 Bauheld** (al posto di «L'app per il tedesco»), https://bauheld.marco-scigliuolo.workers.dev, con le istruzioni d'installazione di Japan Hero. Nell'elenco delle stanze aggiunte «edificio» e «riunione»: l'app ne ha 11, il testo ne nominava 9. Pacchetto p43.
  - **08 English Trip**, https://english-trip.marco-scigliuolo.workers.dev/, con il secondo pulsante «Come installarla ↗» che porta alla pagina d'installazione dell'app (`#/installa`). Le «otto tappe» sono il molo di partenza più le 7 città: scritto così. Pacchetto p44.
  - **09 Omnijam** (Musica · app), https://omnijam.marco-scigliuolo.workers.dev, con le istruzioni d'installazione di Japan Hero. Verificati sull'app: 11 lingue dell'interfaccia, 66 suoni, informativa «nessun dato personale». Il numero «oltre cento strumenti» viene dalla descrizione dell'app stessa e non è stato contato uno per uno. «Il software per l'effettistica» resta una scheda a parte, non toccata. Pacchetto p45.
- **Corretto un errore delle traduzioni:** nelle 10 lingue diverse dall'italiano il pulsante di Bauheld portava a Japan Hero (il motore sostituiva il blocco con lo stesso testo «Pubblicato · Apri l'app» usando il link di Japan Hero). Ora «Apri l'app ↗» si traduce come testo semplice e ogni scheda tiene il suo link; provato in italiano, inglese, tedesco, giapponese e arabo. Tradotto anche il pulsante di English Trip, che restava in italiano.
- **Arabo:** nelle schede del Portfolio il triangolo di apertura copriva la prima parola dell'etichetta (per esempio «لغات» in Japan Hero); ora l'etichetta lascia lo spazio al triangolo. Schede provate su telefono (390 px) e computer: si aprono e si chiudono, nessuno sbordo, nessun errore.

## 21/12/2026 · revisione 197 · descrizione del software BIM

- **Portfolio → Progetti personali con Claude, scheda «Il software BIM»:** la descrizione ora è «Uno strumento gratuito e didattico per imparare il metodo BIM, a disposizione di tutti. Un'alternativa ai maggiori software BIM in commercio.» (tolto il riferimento a Revit e Civil; aggiunta una virgola dopo «BIM» per la lettura). Tradotta nelle 10 lingue (pacchetto p42), provata in italiano e tedesco, nessun errore.

## 21/12/2026 · revisione 196 · feste eliminate, lingue in verifica solo come riferimento

- **Animazioni stagionali eliminate** (richiesta di Marco): tolti dal sito il codice e gli stili di tutte le feste (Natale, Hanukkah, Capodanno lunare, Ramadan, Eid, Pasqua, Vesak, Diwali) e l'anteprima `?stagione=`. Il pulsante delle giornate mondiali della tecnologia resta e funziona come prima (provato con `?giornata=10-14`).
- **Lingue in verifica:** non si cercano più nella rassegna settimanale. Nella FAQ l'elenco resta con il titolo «Altre lingue nazionali (34)» e la frase «Sono elencate solo come riferimento: la ricerca delle notizie non le usa»; corrette anche l'introduzione e «Come avete scelto queste lingue?». In BIM News resta solo l'elenco delle 42 lingue della ricerca. Testi tradotti nelle 10 lingue (pacchetto p41). Istruzioni della rassegna aggiornate.
- **Controlli:** nessun errore JavaScript; home a 1280×650 con la striscia degli eventi intera; nessuno sbordamento a 390 px; FAQ in tedesco tradotta.

## 21/12/2026 · revisione 195 · rassegna 14–20/12

- **Notizie pubblicate (10, n421–n430):**
  - Italia: dossier della Camera sul regolamento UE degli appalti, soglia BIM europea (25 milioni, art. 65) a confronto con quella italiana (art. 43, oltre 2 milioni).
  - Uzbekistan: memorandum con il Regno Unito su BIM e costruzioni digitali (firmato a novembre, annunciato il 15/12; giorno della firma non indicato, spiegato nel memo).
  - Giappone: gruppo di lavoro MLIT, verso la verifica dei permessi di costruire sui file IFC dalla primavera 2029, con le questioni aperte (IDS, conservazione 15 anni).
  - Perù: studio CAPECO, il 71,3% delle organizzazioni usa il BIM ma solo il 38,9% consegna in IFC.
  - India: rapporto FICCI-KPMG che chiede uno standard BIM nazionale e permessi su modelli aperti (proposta, non atto).
  - Germania: l'associazione dei costruttori di condotte (rbv) pubblica 20 schede sugli usi del BIM per le reti interrate.
  - Brasile: Infra S.A. lancia «BIM em Movimento» per i progetti ferroviari pubblici (tag AI tolto: non è il tema principale).
  - Cechia: guida dell'agenzia ČAS per gli enti pubblici prima dell'obbligo del 1/1/2027. **Data incerta:** i PDF riportano solo «dicembre 2026», usata la data dei file (memo).
  - Svizzera: CRB e impresari costruttori (SBV) provano a usare i dati del modello per il preventivo.
  - Cina · Ningxia (regione nuova sulla mappa): progettazione nativa in BIM per tutte le discipline e controllo modello-disegni nella verifica dei progetti.
  - Nessuna notizia BIM & AI questa settimana.
- **Scartate:** prezzario della Camera di Commercio di Milano in IFC (unica fonte il blog promozionale dell'editore), DIHCUBE 2.0 dell'ANCE (il comunicato non parla di BIM), rinnovo ISO 19650 delle ferrovie coreane (fatto minore), mozione PD sul BIM in consiglio provinciale di Bolzano (solo depositata), Duisburg (fuori settimana), annunci, webinar, prodotti e notizie già in archivio.
- **Paesi cercati senza risultati validi:** Francia, Portogallo, Austria, Norvegia, Danimarca, Finlandia, Paesi Bassi, Polonia, Turchia, Croazia, Estonia, Ucraina, Singapore, Tailandia, Filippine, Emirati, Arabia Saudita, Qatar, Israele, Iran, Australia, Nuova Zelanda, Stati Uniti, Colombia, Messico, Uruguay, Ecuador, Sud Africa, Nigeria, Kenya, Egitto, Ruanda, Etiopia.
- **Lingue in verifica provate, nessuna fonte valida:** afrikaans, irlandese (in Irlanda «BIM» è quasi sempre l'ente della pesca), kinyarwanda, lao, malgascio, marathi, somalo, yoruba, zulu. Con le settimane precedenti tutte le 34 lingue in verifica sono state provate almeno una volta senza esito: **da decidere** se toglierle dall'elenco o tenerle.
- **BIM Accademia:** +20 articoli (ora 179), tutti del 2026, uno in portoghese; candidati di riserva nel file di lavoro della sessione (non nel repository).
- **Agenda:** +11 (webinar JCITC su BIM/CIM 21/1; buildingSMART USA «openBIM Workflows» 2/2; BUILD DAY Ginevra 4/2; Cumbre AIE Medellín 10–12/2; convegno FLL Osnabrück 11–12/2; corso gratuito Scuola Edile di Bologna dal 18/2, solo per imprese dell'Emilia-Romagna; Ordine Architetti Brescia 24/2; webinar Promo PA dal 2/3; Baufachtagung Vienna 4/3; BIM-Tagung ÖPNV Braunschweig 16–17/3; BIM Globe Vienna 18/3).
- **Scadenze:** +3 (Irlanda 1/1/2028, BIM anche sotto 1 milione; Kazakistan 1/1/2028 e 1/1/2030, ordine ministeriale 114/2026). Nessun rinvio: confermate Irlanda 2027 e la soglia spagnola; la circolare di Singapore (1/10/2027) oggi risponde 404, da ricontrollare.
- **Video:** +6 (IBIMI sulla revisione della UNI 11337-7, Digital Building Permit Conference TUM, BIM nel governo delle Baleari, buildingSMART USA su AI e standard aperti, nima «One Voice» Conference, buildingSMART USA sull'IFC per i ponti); universitari +1 (Brilakis; l'altro era già presente); canale buildingSMART Italia.
- **Controlli:** JSON validi, paesi e regioni sulla mappa, settimane, DOI unici; Playwright su home, BIM News, BIM & AI, Accademia, Agenda, Video, FAQ, Mappa senza errori JS; striscia della home intera a 1280×650.

## 20/12/2026 · revisione 194 · Portfolio con la grafica delle altre schede e diviso in due

- **Grafica:** tolto il vecchio riquadro `pf-hero` (titolo «Progetti» su fondo blu con disegno) e le schede `article.job` con la barra delle fasi. Ora il Portfolio è come «Nello studio», «MEP» e «Fuori dallo studio»: titolo «Portfolio», frase iniziale (`lead`), schede `st-item` numerate con l'etichetta dell'area sopra il titolo (`.pf-k`, nuova regola CSS) e lo stato in basso.
- **Fasi:** al posto della barra Idea/Sviluppo/Test c'è solo la fase attuale come etichetta («Test»; per le verifiche da checklist «Sviluppo» e «Test»).
- **Due linguette separate:** «Il mio lavoro» (4 voci) e «Progetti personali con Claude» (7 voci, 3 pubblicati), con lo stesso script delle altre sezioni (aggiunto `portfolio` all'elenco e le due icone in `IC`). Le schede con link (BIM News, FriendlyMath, Japan Hero) si aprono e si chiudono come le altre; quelle con solo «Work in progress» restano aperte.
- **Traduzioni:** nessun testo nuovo, le voci esistenti si traducono già (provato in tedesco).
- **Controlli:** Playwright a 1280 e 390 px, nessun errore JS, nessuno scorrimento orizzontale. Rigenerate le pagine per lingua.

## 14/12/2026 · revisione 193 · Centrali nucleari: manuale nascosto e ampliato

- **Nascosto dal sito per la rilettura:** scheda `#prop-02` nascosta in «Le mie proposte», i due URL tolti da `sitemap.xml`, `noindex` sul manuale e sul laboratorio. Le pagine restano raggiungibili con il link diretto: https://bimnews.github.io/manuali/centrali-nucleari.html
- **Intestazione:** riquadro «Perché questo manuale» (Marco sostenitore del nucleare; il manuale serve a scardinare i dubbi con numeri e fonti); il riquadro iniziale cita la nuova Parte III.
- **3.1:** lo schema mermaid (che sul sito non si disegnava) è ora un albero in HTML: neutroni termici e veloci, famiglie, esempi, taglie.
- **3.4 nuovo, «Le taglie a confronto»:** pianta alla stessa scala con tre livelli di zoom: palestre scolastiche A1 e B1 (D.M. 18/12/1975), MARVEL, HOLOS-QUAD, modulo NuScale, BWRX-300 (blocco degli edifici e area recintata), Rolls-Royce SMR. Riquadro «Ci sta in una palestra?»: un microreattore sì; un SMR da 300 MWe no.
- **Capitolo 4:** la tabella diventa una linea del tempo a colori (mondo, Italia, incidenti, previsioni), generata dalla tabella di Marco.
- **1.1 nuovo, la mappa:** 318 siti e 752 reattori da GeoNuclearData (dati WNA e IAEA PRIS, versione del 3/3/2024, licenza ODbL), con colore per tipologia, filtri per stato, zoom e scheda del sito. Confini dalla mappa del sito, nessuna richiesta esterna. Dati in `strumenti/nucleare/dati/`, script `strumenti/nucleare/mappa_dati.py`.
- **17.2 e 17.3:** link ufficiali (MASE, depositonazionale.it, VAS) per le 51 aree del Deposito Nazionale; riquadro: **non esiste un elenco ufficiale dei siti per le nuove centrali** (la L. 169/2026 lo rimanda ai decreti). **Corretta una frase del testo di Marco:** la CNAI non è stata «trasmessa a dicembre 2024»; la proposta è del 15/3/2022, l'elenco delle 51 aree del 13/12/2023, la VAS è partita il 26/11/2024.
- **27.2:** sezioni delle pareti per sei tipologie (PWR II, EPR, AP1000, BWRX-300, NuScale, AGR) con legenda e animazione dei raggi gamma nel calcestruzzo (spessori di dimezzamento OSHA; calcestruzzo pesante stimato 🟡). Non trovati: lo spessore del guscio esterno dell'EPR e dello shield building dell'AP1000 (non quotati nel disegno).
- **Parte III nuova:** capitolo 29 «Rifiuti radioattivi e paure del nucleare» (pericolosità nel tempo, depositi, riciclo e MOX, bomba e centrale, guerra con art. 56 e pilastri IAEA, terremoti e tsunami, tabella dei disastri nucleari e industriali, morti per TWh, valutazione 🧭) e capitolo 30 «Nucleare o rinnovabili?» (LCOE, fattori di capacità, durata, costi di sistema, suolo, calcolatrice della potenza equivalente, quando conviene cosa 🧭). Rimandi dai capitoli 9, 13 e 14.
- **Come si rigenera:** le aggiunte stanno in `strumenti/nucleare/aggiunte/` e `genera.py` le inserisce da solo: se Marco manda una nuova versione di `sorgente.md`, basta sostituirla e rilanciare (gli `assert` avvisano se un titolo è cambiato).
- **Da decidere:** quando la rilettura è finita, riaccendere la scheda, rimettere gli URL nella sitemap e togliere il `noindex`.

## 14/12/2026 · revisione 190 · rassegna 7–13/12

- **Notizie (7):** Svezia (BIM Alliance, soglia UE a 10 milioni), Stoccarda (BIM Award, BIM obbligatorio nei progetti comunali entro il 2030), Giappone (aiuti alle grandi opere legati a BIM e AI, anche BIM & AI), Corea (1.214 norme tecniche come dati verificabili, anche BIM & AI), Malesia (14 laboratori BIM del JKR), Brasile (1° Congresso ibero-latinoamericano di openBIM a Niterói), Cina, Jinan (BIM nelle verifiche oltre 30.000 m²; data incerta, spiegata nel memo).
- **Agenda** +12, **scadenze** +2 (Brasile 1/1/2028, Portogallo 1/1/2030), soglia spagnola corretta a 5.404.000 €. **BIM Accademia** +20 (159). **Video** +6, universitari +1.
- Nessun paese nuovo; 17 lingue in verifica provate senza esito.
- Da riprendere: riunione MLIT (Giappone) del 15/12, quando escono i documenti.
