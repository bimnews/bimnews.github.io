# Registro degli aggiornamenti di BIM News

Resoconto di ogni aggiornamento del sito, il più recente in alto. In chat Marco riceve solo poche righe e il link a questa pagina.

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
