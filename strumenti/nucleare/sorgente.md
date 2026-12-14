---
title: "Centrali nucleari: progettazione, tipologie, sicurezza, rifiuti, costi e il caso Italia"
subtitle: "Manuale tecnico-divulgativo per BIM News — versione 2.2"
date: 2026-12-14
author: BIM News
status: bozza viva, da integrare con trascrizioni e nuove fonti
---

# Centrali nucleari — il manuale

> **Come leggere questo documento.** È un manuale "vivo". La Parte I (capitoli 1–19) copre l'impianto generale con fonti verificate a dicembre 2026. La Parte II (capitoli 20–28, versioni 2.0–2.2) aggiunge la fisica del nocciolo (con il corso in tre lezioni dell'ing. Marco de Pietra, §20.10–20.23), i materiali e il calcestruzzo armato, pro e contro con i numeri (risparmi, ammortamento, urgenza), le tecnologie in sperimentazione le schede dei video del canale "L'Avvocato dell'Atomo" e, dalla versione 2.2, le sintesi dei corsi del MIT (§25), le generazioni dei reattori (§26), i requisiti strutturali per tipologia con mix design, controlli e certificazioni (§27) e il quadro delle leggi per paese (§28). Allegato: pagina interattiva `centrali-nucleari-animazioni.html` con animazioni e grafici. Ogni sezione ha un riquadro **Da approfondire**, dove andranno inserite le trascrizioni e le nuove fonti. I dati che cambiano nel tempo (numero di reattori, costi, leggi, stato dei cantieri) sono **datati**: prima di citarli altrove, ricontrollali.
>
> **Legenda affidabilità**
> - ✅ **Dato verificato** su fonte primaria o istituzionale (link nel testo)
> - 🟡 **Dato da fonte secondaria** (stampa specializzata o generalista): plausibile, da confermare sulla primaria
> - 🧭 **Valutazione/opinione** della redazione, distinta dai fatti

---

## Indice

1. [Il nucleare in una pagina](#1-il-nucleare-in-una-pagina)
2. [Come funziona una centrale](#2-come-funziona-una-centrale)
3. [Le tipologie di reattore: lo schema](#3-le-tipologie-di-reattore-lo-schema)
4. [Timeline: 1942–2040](#4-timeline-19422040)
5. [Progettazione: dal sito al collaudo](#5-progettazione-dal-sito-al-collaudo)
6. [Architettura e strutture: l'ingegneria civile del nucleare](#6-architettura-e-strutture-lingegneria-civile-del-nucleare)
7. [Quanto durano le centrali](#7-quanto-durano-le-centrali)
8. [Quanto sono sicure davvero](#8-quanto-sono-sicure-davvero)
9. [Qualità, controlli e certificazioni](#9-qualità-controlli-e-certificazioni)
10. [Come cambiano i controlli da paese a paese](#10-come-cambiano-i-controlli-da-paese-a-paese)
11. [Localizzazione e logistica](#11-localizzazione-e-logistica)
12. [Rifiuti radioattivi: quanti sono e come si gestiscono](#12-rifiuti-radioattivi-quanti-sono-e-come-si-gestiscono)
13. [Quanto costano](#13-quanto-costano)
14. [Lati positivi e lati negativi](#14-lati-positivi-e-lati-negativi)
15. [Come si potrebbe migliorare la tecnologia](#15-come-si-potrebbe-migliorare-la-tecnologia)
16. [Il futuro: SMR, Generazione IV, fusione](#16-il-futuro-smr-generazione-iv-fusione)
17. [Sezione Italia](#17-sezione-italia)
18. [Risorse: siti, manuali, norme, canali YouTube](#18-risorse-siti-manuali-norme-canali-youtube)
19. [Glossario](#19-glossario)
**Parte II — Approfondimenti (v2.0)**

20. [Dentro il reattore: cosa succede nel nocciolo](#20-dentro-il-reattore-cosa-succede-nel-nocciolo)
21. [Materiali e calcestruzzo armato: le caratteristiche richieste](#21-materiali-e-calcestruzzo-armato-le-caratteristiche-richieste)
22. [Pro e contro con i numeri: risparmi, ammortamento, urgenza](#22-pro-e-contro-con-i-numeri-risparmi-ammortamento-urgenza)
23. [Il futuro: le tecnologie in sperimentazione](#23-il-futuro-le-tecnologie-in-sperimentazione-stato-a-dicembre-2026)
24. [Il canale "L'Avvocato dell'Atomo": schede dei video](#24-il-canale-lavvocato-dellatomo-schede-dei-video)
25. [Le lezioni del MIT: cosa aggiungono al manuale](#25-le-lezioni-del-mit-cosa-aggiungono-al-manuale)
26. [Le "generazioni" dei reattori: chi le ha definite e con quale criterio](#26-le-generazioni-dei-reattori-chi-le-ha-definite-e-con-quale-criterio)
27. [Requisiti strutturali e architettonici per tipologia di impianto](#27-requisiti-strutturali-e-architettonici-per-tipologia-di-impianto)
28. [Leggi e autorità nei paesi che usano (o vogliono usare) il nucleare](#28-leggi-e-autorità-nei-paesi-che-usano-o-vogliono-usare-il-nucleare)
29. [Registro aggiornamenti e trascrizioni](#29-registro-aggiornamenti-e-trascrizioni)

---

## 1. Il nucleare in una pagina

- ✅ Secondo il database PRIS dell'AIEA (aggiornamento 17 luglio 2026) nel mondo operano **417 reattori di potenza** per circa **379,7 GW netti** ([IAEA PRIS – Age Distribution](https://pris.iaea.org/PRIS/WorldStatistics/OperationalByAge.aspx)). Il conteggio varia leggermente a seconda della fonte e della data: la World Nuclear Association, che include i reattori "operabili" ma fermi (es. Giappone), arrivava a 440 a fine 2024 ([WNA, World Nuclear Performance Report 2025](https://world-nuclear.org/images/articles/World%20Nuclear%20Performance%20Report%202025.pdf)).
- ✅ Nel 2024 il nucleare ha prodotto **2.667 TWh** di elettricità, in crescita rispetto ai 2.601 TWh del 2023 ([WNA](https://world-nuclear.org/information-library/current-and-future-generation/nuclear-power-in-the-world-today?level=1)).
- ✅ Il parco è vecchio: ad agosto 2026 l'età media dei reattori operabili era di **33 anni** e 46 unità superavano i 50 anni di servizio ([WNA, World Nuclear Outlook 2026](https://world-nuclear.org/our-association/publications/world-nuclear-outlook-report/global-highlights-for-2025-world-nuclear-outlook-report-2026)). Secondo l'AIEA due reattori su tre hanno passato i 30 anni e oltre il 45% i 40.
- ✅ La tecnologia dominante è il **reattore ad acqua in pressione (PWR)**, seguito da BWR e PHWR (stessa fonte WNA).
- ✅ I nuovi cantieri sono concentrati in Asia: tra le connessioni alla rete del 2026 figurano Taipingling 1 e 2, San'ao 1 e Changjiang 3, tutte in Cina; tra le nuove costruzioni Xuwei 1 (Cina), Kursk II-3 (Russia), Paks II-1 (Ungheria), Kaiga 5 (India) ([WNA](https://world-nuclear.org/information-library/current-and-future-generation/nuclear-power-in-the-world-today?level=1)).
- ✅ **Italia**: legge delega sul "nucleare sostenibile" approvata definitivamente dal Senato il 23 settembre 2026; il Governo ha 12 mesi per i decreti attuativi (vedi [§17](#17-sezione-italia)).

---

## 2. Come funziona una centrale

Una centrale nucleare è, nella sostanza, una **centrale termoelettrica** in cui il calore non viene dalla combustione ma dalla **fissione** di nuclei pesanti (uranio-235, plutonio-239). Il resto della catena — vapore, turbina, alternatore, condensatore, raffreddamento — è molto simile a quello di una centrale a carbone o a gas.

**La catena energetica, in sintesi:**

1. **Combustibile**: pastiglie di ossido di uranio arricchito (tipicamente 3–5% di U-235 nei reattori ad acqua leggera), impilate in barrette metalliche raccolte in "elementi di combustibile".
2. **Nocciolo (core)**: i neutroni rompono i nuclei di U-235, liberando energia e altri neutroni; la reazione a catena è tenuta stabile.
3. **Moderatore**: rallenta i neutroni per renderli più efficaci (acqua leggera, acqua pesante, grafite). I reattori "veloci" non lo usano.
4. **Barre di controllo**: materiali che assorbono neutroni (boro, cadmio, afnio) e regolano o spengono la reazione.
5. **Refrigerante**: porta via il calore dal nocciolo (acqua, gas, metallo liquido, sali fusi).
6. **Generatore di vapore / turbina / alternatore**: come in ogni centrale termica.
7. **Pozzo termico finale**: mare, fiume, lago o torri di raffreddamento. È un vincolo localizzativo forte (vedi [§11](#11-localizzazione-e-logistica)).

**Isola nucleare e isola convenzionale.** In progettazione si separa:
- l'**isola nucleare** (edificio reattore, contenimento, edificio combustibile, sistemi di sicurezza), soggetta ai requisiti nucleari più severi;
- l'**isola convenzionale** (sala macchine, turbina, alternatore), progettata in larga parte con norme industriali ordinarie;
- il **bilancio d'impianto** (opere di presa e scarico acqua, sottostazione elettrica, edifici ausiliari, depositi temporanei, viabilità).

> **Da approfondire**: inserire qui gli schemi di impianto dalle trascrizioni (PWR vs BWR), con disegno del circuito primario/secondario.

---

## 3. Le tipologie di reattore: lo schema

> 🎬 **Animazioni**: nella pagina interattiva, sezione "Le tipologie di impianto", ogni famiglia (PWR, BWR, PHWR, HTGR, SFR, LFR, MSR) ha uno schema animato dei circuiti con pro, contro ed esempi.

### 3.1 Schema per famiglie

```mermaid
flowchart TD
    A[Reattori a fissione] --> B[Neutroni termici<br/>con moderatore]
    A --> C[Neutroni veloci<br/>senza moderatore]
    B --> B1[Acqua leggera - LWR]
    B1 --> B1a[PWR / VVER<br/>acqua in pressione]
    B1 --> B1b[BWR<br/>acqua bollente]
    B --> B2[Acqua pesante - PHWR<br/>CANDU, uranio naturale]
    B --> B3[Grafite]
    B3 --> B3a[Gas - Magnox, AGR]
    B3 --> B3b[Acqua - RBMK]
    B3 --> B3c[Alta temperatura a gas - HTGR]
    B --> B4[Sali fusi termici - MSR]
    C --> C1[Sodio - SFR]
    C --> C2[Piombo o piombo-bismuto - LFR]
    C --> C3[Gas veloce - GFR]
    C --> C4[Sali fusi veloci]
    A --> D[Per taglia]
    D --> D1[Grandi: oltre 700 MWe]
    D --> D2[SMR: fino a circa 300 MWe]
    D --> D3[Micro: pochi MWe]
```

> Nota tecnica per il sito: il blocco `mermaid` viene disegnato automaticamente se il file è visualizzato su GitHub; su GitHub Pages serve includere la libreria mermaid.js nel layout. Le tabelle qui sotto riportano gli stessi contenuti in forma testuale.

### 3.2 Tabella comparativa

| Tipo | Moderatore | Refrigerante | Combustibile | Pro principali | Contro principali | Esempi |
|---|---|---|---|---|---|---|
| **PWR / VVER** | Acqua leggera | Acqua in pressione (~155 bar) | UO₂ arricchito | Tecnologia matura, la più diffusa, grande esperienza operativa | Alta pressione, vessel molto pesante, arricchimento necessario | EPR, AP1000, VVER-1200, Hualong One, Trino (IT) |
| **BWR** | Acqua leggera | Acqua che bolle nel nocciolo | UO₂ arricchito | Circuito unico, meno componenti | Turbina leggermente contaminata, circuito unico da schermare | ABWR, BWRX-300, Fukushima Daiichi, Caorso e Garigliano (IT) |
| **PHWR (CANDU)** | Acqua pesante | Acqua pesante in pressione | Uranio naturale | No arricchimento, ricarica in marcia | Costo acqua pesante, produzione di trizio | Darlington, Cernavoda |
| **GCR / Magnox / AGR** | Grafite | CO₂ | Uranio naturale o poco arricchito | Storicamente pionieristici | Grandi dimensioni, grafite irraggiata difficile da smaltire | Latina (IT), Calder Hall |
| **RBMK** | Grafite | Acqua bollente | Uranio poco arricchito | — | Coefficiente di vuoto positivo, assenza di contenimento robusto | Chernobyl |
| **HTGR** | Grafite | Elio | TRISO | Alte temperature (calore industriale, idrogeno), combustibile molto robusto | Bassa densità di potenza, filiera combustibile TRISO limitata | HTR-PM (Cina) |
| **SFR** | — | Sodio liquido | MOX / metallico | Chiude il ciclo, brucia attinidi | Sodio reattivo con acqua e aria | BN-800, Superphénix |
| **LFR** | — | Piombo / Pb-Bi | MOX / nitruri | Pressione atmosferica, piombo non reattivo | Corrosione, peso, solidificazione | BREST-300 (Russia), progetti newcleo |
| **MSR** | Grafite o nessuno | Sali fusi | Combustibile disciolto nel sale | Pressione bassa, flessibilità | Corrosione, chimica complessa, pochi dati di esercizio | Progetti dimostrativi |

### 3.3 Le "generazioni"

| Generazione | Periodo | Caratteristiche | Esempi |
|---|---|---|---|
| **I** | 1950–1965 | Prototipi e primi impianti commerciali | Calder Hall, Shippingport, Latina, Garigliano |
| **II** | 1965–1995 | Grandi reattori commerciali standard, quasi tutto il parco attuale | La maggior parte dei PWR e BWR in esercizio; Caorso |
| **III** | 1995–2010 | Evoluzione della II: più sicurezza, vita di progetto 60 anni | ABWR, System 80+ |
| **III+** | 2010– | Sistemi passivi, gestione incidenti severi (core catcher), resistenza all'impatto aereo | EPR, AP1000, VVER-1200, Hualong One, APR-1400 |
| **IV** | 2030– (in sviluppo) | Sostenibilità del combustibile, meno rifiuti di lunga vita, sicurezza intrinseca, resistenza alla proliferazione | I sei sistemi del Generation IV International Forum: SFR, LFR, GFR, MSR, VHTR, SCWR |

> 📌 **Perché si chiamano così e con quale criterio** (età, tecnologia o altro): vedi il §26.

> **Da approfondire**: schede singole per EPR, AP1000, BWRX-300, Hualong One, con dati di progetto (potenza termica/elettrica, vita utile, sistemi passivi).

---

## 4. Timeline: 1942–2040

| Anno | Evento |
|---|---|
| 1942 | Chicago Pile-1: Enrico Fermi ottiene la prima reazione a catena controllata |
| 1951 | EBR-I (USA): prima elettricità da fonte nucleare |
| 1954 | Obninsk (URSS): primo impianto collegato a una rete elettrica |
| 1956 | Calder Hall (Regno Unito): prima centrale su scala commerciale |
| 1957 | Nasce l'AIEA; Shippingport (USA), primo PWR commerciale |
| 1963–64 | Italia: entrano in funzione Latina, Garigliano e Trino; per un breve periodo l'Italia è tra i primi produttori mondiali |
| 1973 | Primo shock petrolifero: grande ondata di ordini nucleari |
| 1979 | Three Mile Island (USA): fusione parziale del nocciolo, rilasci limitati; nascono INPO e la cultura dell'esperienza operativa condivisa |
| 1986 | Chernobyl (URSS): incidente di livello 7 INES |
| 1987 | Italia: referendum dell'8–9 novembre; seguono la chiusura di Latina (dicembre 1987) e poi di Caorso e Trino (1990) |
| 1990–2000 | Stagnazione in Occidente, prime estensioni di vita |
| 2005 | Avvio del cantiere Olkiluoto 3 (Finlandia), primo EPR |
| 2011 | Fukushima Daiichi (Giappone): livello 7 INES; stress test europei; referendum italiano di giugno blocca il ritorno al nucleare |
| 2014 | Direttiva Euratom 2014/87 rafforza la sicurezza degli impianti in UE |
| 2015–2024 | Entrano in esercizio i primi Gen III+: Taishan (EPR, Cina), Vogtle 3 e 4 (AP1000, USA), Olkiluoto 3 (2023) |
| 2024 | Flamanville 3 collegato alla rete; ITER annuncia il nuovo piano: operazioni di ricerca dal 2034, deuterio-trizio dal 2039 |
| 2025 | Nasce Nuclitalia (Enel, Ansaldo Energia, Leonardo); OPG riceve la licenza di costruzione del primo BWRX-300 a Darlington |
| 2026 | Il governo finlandese rilascia la licenza d'esercizio a Onkalo, primo deposito geologico per combustibile esaurito; in Italia viene approvata la legge delega sul nucleare |
| 2030 circa | Previsto l'avvio di Hinkley Point C unità 1 (Regno Unito) e del primo BWRX-300 (Canada) — entrambi soggetti a ritardi annunciati |
| 2033–2035 | Primi SMR in Europa secondo la strategia UE; primo SMR italiano ipotizzato |
| 2039 | ITER: avvio previsto delle operazioni deuterio-trizio |

Fonti principali: [WNA – Italy](https://www.world-nuclear.org/information-library/country-profiles/countries-g-n/italy), [ITER](https://www.iter.org/node/28514), [Posiva/STUK via ANS](https://www.ans.org/news/article-8280/onkalo-snf-repository-passes-safety-assessment/), [CNSC – Darlington](https://www.cnsc-ccsn.gc.ca/eng/reactors/new-reactor-power-plant-projects/new-reactor-power-plant-facilities/darlington-new-nuclear-project/). Le date storiche pre-2000 sono di dominio consolidato.

---

## 5. Progettazione: dal sito al collaudo

### 5.1 Le fasi di un progetto nucleare

| Fase | Contenuto | Durata tipica 🧭 |
|---|---|---|
| 0. Politica energetica e quadro legale | Legge, autorità di sicurezza indipendente, regole su rifiuti e responsabilità civile | 3–10 anni per un paese "nuovo" |
| 1. Selezione del sito | Screening regionale → aree candidate → siti preferiti → caratterizzazione | 2–5 anni |
| 2. Scelta tecnologica | Selezione del reattore e del fornitore, adattamento alle norme nazionali | 1–3 anni |
| 3. Licenza di sito / VIA | Rapporto di sicurezza preliminare, valutazione d'impatto ambientale, consultazione pubblica | 2–4 anni |
| 4. Licenza di costruzione | Progetto di dettaglio, PSAR (Preliminary Safety Analysis Report) | 1–3 anni |
| 5. Costruzione | Opere civili, montaggi meccanici ed elettrici, controlli qualità continui | 5–10 anni (grandi), 3–5 obiettivo SMR |
| 6. Commissioning | Prove a freddo, prove a caldo, caricamento combustibile, prima criticità | 1–2 anni |
| 7. Esercizio | 40–80 anni, revisioni periodiche di sicurezza ogni 10 anni | — |
| 8. Decommissioning | Smantellamento e ritorno a "prato verde" | 15–40 anni |

### 5.2 I principi di progetto che contano

- **Difesa in profondità** (Defence in Depth): cinque livelli indipendenti, dalla prevenzione delle anomalie alla mitigazione delle conseguenze radiologiche esterne. È il principio cardine degli standard AIEA (SF-1 e SSR-2/1).
- **Barriere multiple**: matrice ceramica del combustibile → guaina → circuito primario → contenimento.
- **Ridondanza, diversità, separazione fisica**: più treni di sicurezza, tecnologie diverse per la stessa funzione, separati fisicamente per non subire lo stesso incendio o allagamento.
- **Fail-safe e sicurezza passiva**: nei Gen III+ e negli SMR alcune funzioni (raffreddamento, spegnimento) si basano su gravità, circolazione naturale, accumulo di pressione, senza pompe né intervento umano per un certo periodo (ad esempio 72 ore per l'AP1000).
- **Condizioni di progetto ed estensione del progetto**: dopo Fukushima gli standard chiedono di considerare esplicitamente gli eventi oltre il progetto (Design Extension Conditions), incluse le perdite prolungate di alimentazione elettrica.
- **Classificazione di sicurezza**: ogni struttura, sistema e componente (SSC) riceve una classe (sicurezza, sismica, qualità) che determina le norme di progetto, i materiali e i controlli. È il punto di contatto principale con il lavoro dell'ingegnere civile e del BIM coordinator.

### 5.3 Documenti chiave

- **Rapporto di sicurezza** (PSAR → FSAR): il "fascicolo" del progetto agli occhi dell'autorità.
- **PSA / PRA** (analisi probabilistica di sicurezza): stima la frequenza di danno al nocciolo (CDF) e di grandi rilasci (LRF). Per i Gen III+ gli obiettivi tipici sono nell'ordine di 10⁻⁵–10⁻⁷ per reattore-anno (🟡 ordine di grandezza da verificare per singolo progetto).
- **Specifiche tecniche di esercizio**.
- **Piano di emergenza esterno**.

> **Da approfondire**: aggiungere un esempio di Work Breakdown Structure e il ruolo del BIM/digital twin nell'intero ciclo di vita (vedi [§15](#15-come-si-potrebbe-migliorare-la-tecnologia)).

---

## 6. Architettura e strutture: l'ingegneria civile del nucleare

### 6.1 Gli edifici principali

| Edificio | Funzione | Requisiti strutturali tipici |
|---|---|---|
| **Edificio reattore / contenimento** | Ultima barriera fisica; resiste a pressione interna d'incidente, sisma, impatti esterni | Cemento armato precompresso, spesso con liner d'acciaio; nei Gen III+ doppio contenimento con pareti oltre 1 m |
| **Edificio combustibile** | Piscina del combustibile esaurito | Tenuta idraulica, resistenza sismica, protezione dall'impatto aereo |
| **Edifici di salvaguardia** | Sistemi di sicurezza ridondanti | Separazione fisica dei treni |
| **Edificio ausiliario nucleare** | Trattamento effluenti e rifiuti | Schermature, zonizzazione radiologica |
| **Sala macchine** | Turbina e alternatore | Strutture industriali, fondazioni dinamiche per il gruppo turbo-alternatore |
| **Diesel di emergenza / bunker** | Alimentazione di sicurezza | Protezione da allagamento e sisma |
| **Opere di presa e scarico** | Acqua di raffreddamento | Opere marittime o fluviali, protezione da tsunami/piene |

### 6.2 Norme strutturali di riferimento

- ✅ **ACI CODE-349-23** (USA): requisiti per le strutture in calcestruzzo "safety-related", interne ed esterne al contenimento; sostituisce l'edizione 2013 ed è stata pubblicata nell'ottobre 2024 ([ACI](https://concrete.org/Portals/0/Files/PDF/Previews/349-23_preview.pdf)).
- ✅ **ASME BPVC Section III, Division 2 = ACI 359** (USA, edizione 2023): codice per i contenimenti in calcestruzzo ([anteprima ASME/ACI](https://store.accuristech.com/asa/products/preview/2505253)).
- ✅ **ACI PRC-(349-359)-24**: guida per il progetto delle strutture nucleari soggette a carichi impulsivi e da impatto (es. impatto aereo, missili, esplosioni) ([ACI](https://concrete.org/Portals/0/Files/PDF/Previews/349-359-24_preview.pdf)).
- **ANSI/AISC N690**: strutture in acciaio e pareti composite acciaio-calcestruzzo (citata in ACI 349-23).
- **AFCEN RCC-CW** (Francia): codice per le opere civili delle centrali (EPR, EPR2). **RCC-M** per i componenti meccanici.
- **KTA** (Germania): regole tecniche, es. KTA 2201 per il sisma.
- **IAEA SSG-67** (progetto sismico) e **SSG-9** (pericolosità sismica del sito) — standard AIEA (🟡 numerazione da ricontrollare sull'ultima edizione del catalogo AIEA).
- 📌 Requisiti per **tipologia di impianto**, mix design, evoluzione storica, controlli di cantiere e certificazioni: §27. Codici per paese: §27.8.
- ⚠️ **Eurocodici**: l'Eurocodice 8 esclude dal proprio campo d'applicazione le centrali nucleari. Per le parti "non nucleari" (sala macchine, edifici di servizio) si applicano invece le norme ordinarie, a seconda della classificazione di sicurezza.

### 6.3 Azioni di progetto specifiche

- **Sisma di progetto** su due livelli (in USA OBE e SSE; in Europa terminologie simili), con spettri ricavati da studi di pericolosità sito-specifici e spesso probabilistici, per periodi di ritorno molto più lunghi rispetto agli edifici civili (tipicamente 10.000 anni come riferimento per il sisma di progetto) 🟡.
- **Impatto aereo commerciale**: dopo l'11 settembre negli USA è richiesta una valutazione specifica (10 CFR 50.150). La ricerca dimostra che il danno resta localizzato e che le grandi strutture a doppio contenimento, con pareti oltre il metro, mantengono la stabilità globale ([SMiRT/NCSU](https://repository.lib.ncsu.edu/server/api/core/bitstreams/b51af72c-2793-404a-8dbf-0ab165b19bef/content)).
- **Pressione e temperatura d'incidente** (LOCA), idrogeno, getti, colpi di frusta delle tubazioni.
- **Eventi esterni naturali**: alluvione, tsunami, vento estremo, tornado, neve, fulmini, temperature estreme.
- **Eventi esterni antropici**: esplosioni industriali vicine, nubi tossiche, rottura di dighe a monte, incidenti di trasporto.

### 6.4 Materiali e invecchiamento delle strutture

Il calcestruzzo di un contenimento deve durare quanto la centrale, cioè 60–80 anni. I meccanismi di degrado che si monitorano:
- perdita di precompressione dei cavi (rilassamento, fluage, ritiro) → misure di tensione periodiche e prove di tenuta del contenimento;
- reazione alcali-silice (ASR), carbonatazione, corrosione delle armature;
- irraggiamento e temperatura sul calcestruzzo dello schermo biologico vicino al vessel;
- degrado del liner d'acciaio.

Negli Stati Uniti questi aspetti rientrano nei programmi di gestione dell'invecchiamento richiesti per i rinnovi delle licenze (documenti GALL-SLR, NUREG-2191, e SRP-SLR, NUREG-2192) ([NRC](https://www.nrc.gov/reactors/operating/licensing/renewal/subsequent-license-renewal.html)).

### 6.5 Architettura: non solo bunker

🧭 L'architettura delle centrali è sempre stata trattata come "involucro tecnico", ma è un tema progettuale vero: le torri di raffreddamento sono diventate un'icona del paesaggio, e l'edificio reattore di Latina è ancora oggi un segno riconoscibile nella pianura pontina. Per i nuovi impianti, soprattutto SMR vicini alle città o ai poli industriali, conteranno inserimento paesaggistico, mitigazione visiva, accessibilità per visitatori e "centri informazione".

> **Da approfondire**: casi studio di inserimento paesaggistico; centrale di Latina e il ruolo di Morandi; confronto dimensionale EPR vs SMR (ingombro del sito in ettari).

---

## 7. Quanto durano le centrali

- **Vita di progetto**: 30–40 anni per la Generazione II, 60 anni per la III/III+ (alcuni SMR dichiarano 60–80).
- ✅ **Stati Uniti**: licenza iniziale di 40 anni, rinnovabile dalla NRC per periodi di 20 anni. A giugno 2026, **13 centrali (25 reattori)** avevano ottenuto il secondo rinnovo, per un'operatività fino a **80 anni** ([US DOE](https://www.energy.gov/ne/articles/80-club-celebrating-americas-longest-serving-nuclear-reactors)). La NRC definisce *subsequent license renewal* il passaggio da 60 a 80 anni ([NRC](https://www.nrc.gov/licensing-applications/operating-reactor-licensing/reactor-license-renewal/status-subsequent-license-renewal-applications)).
- **Europa**: in genere le licenze non hanno scadenza fissa, ma richiedono **revisioni periodiche di sicurezza (PSR) ogni 10 anni**: in Francia sono le "visite decennali".

**Cosa limita la vita di una centrale:**
1. il **vessel** del reattore (infragilimento per irraggiamento neutronico dell'acciaio): è il componente praticamente non sostituibile;
2. il **contenimento** in calcestruzzo (vedi §6.4);
3. i cavi elettrici, le tubazioni interrate e i sistemi di strumentazione e controllo (sostituibili ma costosi);
4. **l'economia**: spesso una centrale chiude perché non conviene più ammodernarla, non perché sia tecnicamente finita.

🧭 **Lettura sistemica**: l'estensione di vita (Long Term Operation) è oggi la forma di energia a basse emissioni più economica secondo l'OCSE-NEA (vedi [§13](#13-quanto-costano)). È anche un argomento sottovalutato nel dibattito italiano: il valore di un impianto nucleare dipende tanto dagli anni in cui produce quanto dal costo iniziale.

---

## 8. Quanto sono sicure davvero

### 8.1 Il dato statistico

✅ Secondo Our World in Data, che rielabora studi peer-reviewed, il nucleare causa per unità di energia il **99,9% di morti in meno della lignite, il 99,8% in meno del carbone, il 99,7% in meno del petrolio e il 97,6% in meno del gas**, con livelli paragonabili a eolico e solare, includendo Chernobyl e Fukushima ([OWID](https://ourworldindata.org/safest-sources-of-energy)).

⚠️ **Nota metodologica**: le morti attribuite al nucleare per cancro sono calcolate in modo teorico con il modello lineare senza soglia (LNT) ([metadati OWID](https://archive.ourworldindata.org/api/v1/indicators/1207282.57putx7wfl.metadata.json)). È un modello prudenziale: tende a sovrastimare più che a sottostimare.

### 8.2 Gli incidenti maggiori

| Incidente | Anno | Livello INES | Causa principale | Lezione |
|---|---|---|---|---|
| Three Mile Island | 1979 | 5 | Valvola bloccata aperta + strumentazione ambigua + errori di interpretazione | Fattore umano, sale controllo, formazione |
| Chernobyl | 1986 | 7 | Progetto RBMK instabile + test eseguito violando le procedure + nessun contenimento robusto | Cultura della sicurezza, progetto intrinsecamente stabile |
| Fukushima Daiichi | 2011 | 7 | Tsunami oltre il livello di progetto → perdita totale di alimentazione e raffreddamento | Eventi esterni estremi, indipendenza dell'autorità, sistemi passivi |

### 8.3 Sicurezza "percepita" vs sicurezza "misurata"

🧭 Il nucleare è un caso classico di rischio "a bassa probabilità e alte conseguenze": statisticamente molto sicuro, ma con eventi rari e drammatici che segnano la memoria collettiva (evacuazioni, aree interdette, costi enormi). Per un ingegnere la domanda corretta non è "è sicuro?", ma:
- sicuro **rispetto a cosa** (alternative reali di produzione)?
- con quale **governance** (autorità indipendente, trasparenza, cultura della sicurezza)?
- con quale **capacità di gestione del peggior caso** (evacuazione, risarcimenti, bonifiche)?

Fukushima ha mostrato che il punto debole spesso non è il reattore ma l'insieme **sito + organizzazione + autorità**.

### 8.4 Sicurezza nucleare (safety) e protezione fisica (security)

- **Safety**: prevenire guasti e incidenti.
- **Security**: proteggere da atti dolosi (sabotaggio, terrorismo, attacchi informatici).
- **Safeguards**: verificare che il materiale non venga deviato verso usi militari (ispezioni AIEA).

Il caso di Zaporizhzhia (Ucraina) dal 2022 ha posto un tema nuovo: una centrale in una zona di guerra.

> **Da approfondire**: scala INES spiegata; cybersecurity degli impianti; caso Zaporizhzhia.

---

## 9. Qualità, controlli e certificazioni

### 9.1 Perché la qualità nel nucleare è diversa

Nel nucleare la qualità non è un'attività di contorno: è un **requisito di licenza**. Ogni componente "importante per la sicurezza" deve essere tracciabile dalla materia prima all'installazione, con documentazione conservata per tutta la vita dell'impianto. Un difetto documentale può fermare un cantiere quanto un difetto fisico (è uno dei fattori dei ritardi di Flamanville e Olkiluoto 3).

### 9.2 Gli standard principali

| Standard | Ambito | Note |
|---|---|---|
| ✅ **IAEA GSR Part 2** | Leadership e sistema di gestione per la sicurezza | Riferimento internazionale; integra qualità, sicurezza e cultura della sicurezza |
| ✅ **ASME NQA-1-2022** | Requisiti di qualità per gli impianti nucleari (USA) | Secondo la NRC, NQA-1 e i suoi predecessori sono gli unici standard QA finora approvati dalla NRC per conformarsi a 10 CFR 50 Appendix B ([NRC](https://www.nrc.gov/docs/ML2516/ML25162A142.pdf)). ASME offre una **certificazione di terza parte** del programma QA ([ASME](https://www.asme.org/shop/certification-accreditation/nuclear-quality-assurance-nqa1-certification)) |
| ✅ **10 CFR 50 Appendix B** | 18 criteri di garanzia della qualità (USA) | Base legale per fornitori e operatori |
| ✅ **ISO 19443:2018** | Requisiti specifici per applicare ISO 9001:2015 nella filiera nucleare per prodotti e servizi importanti per la sicurezza (ITNS) ([ISO](https://www.iso.org/standard/64908.html)) | Molto diffusa in Europa; ponte naturale per chi già lavora con ISO 9001 |
| **ASME BPVC Section III** | Componenti meccanici nucleari | Certificazione "N-stamp" per i fabbricanti |
| **RCC-M / RCC-E / RCC-CW** (AFCEN) | Codici francesi per meccanica, elettrica e opere civili | Usati per EPR ed EPR2 |
| **KTA 1401** | Qualità (Germania) | 🟡 |

🧭 **Per chi è Lead Auditor ISO 9001**: ISO 19443 è il passaggio più naturale verso il settore nucleare. Le differenze principali rispetto a ISO 9001 riguardano la **cultura della sicurezza**, l'approccio graduato in base all'importanza per la sicurezza, la gestione degli articoli contraffatti, fraudolenti o sospetti (CFSI) e la tracciabilità.

✅ **Tendenza 2026**: la carenza di fornitori qualificati NQA-1 è considerata un collo di bottiglia. Nell'agosto 2026 il NEI (Nuclear Energy Institute) ha sottoposto alla NRC un documento (NEI 22-04 Rev. 1) per utilizzare fornitori certificati ISO 9001 e altri fornitori non nucleari in applicazioni di sicurezza ([NRC/NEI](https://www.nrc.gov/docs/ML2621/ML26219A186.pdf)).

### 9.3 Controlli in cantiere e in esercizio

- **Qualifica dei procedimenti e del personale**: saldatori, operatori di controlli non distruttivi (CND), getti di calcestruzzo di prova.
- **Controlli non distruttivi**: radiografia, ultrasuoni (anche phased array), liquidi penetranti, magnetoscopia, correnti indotte (tubi dei generatori di vapore).
- **Hold point e witness point**: punti in cui il lavoro si ferma finché ispettore, cliente o autorità non verificano.
- **Ispezione in servizio** (ISI, ad esempio ASME Section XI) e prove periodiche di tenuta del contenimento.
- **Peer review internazionali**: missioni AIEA OSART (esercizio), IRRS (autorità), ARTEMIS (rifiuti e decommissioning); revisioni WANO tra operatori.
- **Certificazione dei progetti tipo**: Design Certification negli USA (10 CFR Part 52), Generic Design Assessment nel Regno Unito.

> **Da approfondire**: checklist QA per un'impresa civile che vuole entrare nella filiera; confronto puntuale ISO 9001 / ISO 19443 / NQA-1.

---

## 10. Come cambiano i controlli da paese a paese

| Paese | Autorità | Approccio | Particolarità |
|---|---|---|---|
| **USA** | NRC | Prescrittivo e sempre più basato sul rischio (*risk-informed*) | Licenza in due fasi (Part 50) o combinata (Part 52); certificazione dei progetti tipo; nel 2026 rinnovi accelerati da nuove tempistiche federali |
| **Regno Unito** | ONR + Environment Agency | Basato su obiettivi (*goal-setting*): l'esercente deve dimostrare che i rischi sono ridotti "per quanto ragionevolmente praticabile" (ALARP) | Generic Design Assessment del progetto prima della scelta del sito |
| **Francia** | ASNR (dal 2025 riunisce ASN e IRSN) | Fortemente tecnico e centralizzato | Codici AFCEN (RCC-M, RCC-CW); visite decennali; flotta standardizzata |
| **Finlandia** | STUK | Guide YVL molto dettagliate | Elevata accettazione locale; primo deposito geologico al mondo |
| **Canada** | CNSC | Licenze per fasi con punti di blocco regolatori | Primo SMR "grid-scale" occidentale in costruzione |
| **Cina** | NNSA | Rapido, fortemente coordinato con l'industria statale | Ritmo di costruzione più alto al mondo |
| **UE (quadro comune)** | Euratom + WENRA | Direttive 2009/71 e 2014/87 (sicurezza), 2011/70 (rifiuti) | Livelli di riferimento WENRA per armonizzare i requisiti |
| **Italia** | ISIN | In ridefinizione con i decreti attuativi della legge delega | Vedi [§17](#17-sezione-italia) |

🧭 **La differenza vera** non è solo "più o meno severo", ma **prescrittivo vs per obiettivi**. Un approccio prescrittivo (USA, Francia) facilita la standardizzazione; uno per obiettivi (Regno Unito) lascia più libertà ma richiede dimostrazioni caso per caso e può allungare i tempi. Per l'Italia, che riparte quasi da zero, la scelta del modello di autorità è decisiva quanto quella del reattore.

> **Da approfondire**: tabella dei tempi medi di licenza per paese; armonizzazione europea degli SMR (European SMR Industrial Alliance).

---

## 11. Localizzazione e logistica

### 11.1 Criteri di sito

✅ Il riferimento internazionale è **IAEA SSR-1 – Site Evaluation for Nuclear Installations** (2019), in corso di revisione (DS557). Richiede di valutare i pericoli esterni naturali e antropici, gli effetti dell'impianto sull'ambiente e sulla popolazione, e la fattibilità dei piani di emergenza ([IAEA](https://www.iaea.org/publications/13413/site-evaluation-for-nuclear-installations)). La guida **SSG-79** tratta i pericoli di origine umana con un approccio a screening per distanza e probabilità ([IAEA](https://iaea.org/node/112697)).

**Criteri di esclusione e penalizzazione tipici:**
- faglie capaci e alta pericolosità sismica;
- vulcanismo;
- aree alluvionabili, rischio tsunami, instabilità dei versanti;
- terreni liquefacibili o carsici;
- alta densità di popolazione nelle zone di pianificazione d'emergenza;
- vicinanza ad aeroporti, industrie a rischio d'incidente rilevante, depositi esplosivi, dighe;
- aree protette e vincoli paesaggistici.

**Criteri favorevoli:**
- disponibilità d'acqua di raffreddamento (mare, grandi fiumi) oppure spazio per torri di raffreddamento;
- vicinanza alla rete di trasmissione ad alta tensione;
- accessibilità per i trasporti eccezionali (il vessel di un grande reattore pesa centinaia di tonnellate);
- siti nucleari o industriali dismessi (*brownfield*).

### 11.2 Logistica di cantiere

- **Componenti pesanti**: spesso via mare o fiume, con porti e banchine dedicati; per gli SMR la modularità punta al trasporto su strada o ferrovia.
- **Cantiere**: migliaia di addetti nelle fasi di picco; alloggi, mense, formazione (a Hinkley Point C sono stati creati campus dedicati, e uno è stato cancellato perché la forza lavoro è risultata inferiore al previsto ([NEI Magazine](https://www.neimagazine.com/news/hinkley-start-up-slips-to-2030/))).
- **Catena di fornitura qualificata** (vedi §9).
- **Combustibile**: trasporti in contenitori certificati; in esercizio, ricarica ogni 12–24 mesi.

### 11.3 Gli SMR cambiano la geografia

🧭 Una taglia più piccola permette, in teoria, siti vicino ai **poli industriali** (calore di processo, idrogeno) o **al posto di centrali a carbone dismesse** (rete elettrica già presente). Sogin stessa ipotizza di riutilizzare le aree delle ex centrali per data center, accumuli o futuri SMR, superando l'idea del "prato verde" ([Milano Finanza](https://www.milanofinanza.it/news/sogin-a-che-punto-e-il-decommissioning-nucleare-italiano-202607271519218670)). Restano però da definire le **zone di pianificazione d'emergenza**: quanto possono essere ridotte per un SMR è una delle questioni regolatorie più aperte.

> **Da approfondire**: mappa concettuale dei criteri di sito per l'Italia (sismicità, acqua, rete); confronto con i criteri CNAI per il Deposito Nazionale.

---

## 12. Rifiuti radioattivi: quanti sono e come si gestiscono

### 12.1 Classificazione e proporzioni

✅ Secondo la World Nuclear Association ([WNA](https://www.world-nuclear.org/nuclear-essentials/what-is-nuclear-waste-and-what-do-we-do-with-it.aspx)):
- circa il **90% del volume** è costituito da rifiuti a bassissima e bassa attività (attrezzi, indumenti, materiali poco contaminati);
- l'alta attività e il combustibile esaurito rappresentano **meno del 3% del volume**, ma il **95% della radioattività**;
- con il riprocessamento, una centrale da 1.000 MWe produce **circa 3 m³ di rifiuti solidi ad alta attività all'anno**;
- dall'inizio dell'era nucleare sono state prodotte circa **450.000 tonnellate** di combustibile esaurito;
- per confronto, una centrale a carbone della stessa taglia produce ogni anno circa 300.000 t di ceneri e oltre 6 milioni di t di CO₂ ([WNA](https://world-nuclear.org/nuclear-essentials/what-is-nuclear-waste-and-what-do-we-do-with-it)).

⚠️ **Il punto di vista critico**: un rapporto commissionato dal ministero austriaco ricorda che per alimentare un reattore da 1.000 MW per un anno si estraggono oltre 100.000 tonnellate di minerale di uranio, e che gli sterili di miniera dominano in volume e peso ([BMK Austria](https://bmk.gv.at/dam/jcr:2755122b-80fe-497c-9a95-791d55c8a143/18_nuclear_waste.pdf)). Il confronto "pochi metri cubi" vale per l'alta attività, non per l'intero ciclo del combustibile.

| Categoria (classificazione IAEA) | Tempi di decadimento indicativi | Destinazione |
|---|---|---|
| Esenti / VLLW (bassissima attività) | Mesi–decenni | Discariche dedicate o rilascio controllato |
| LLW (bassa attività) | Fino a ~300 anni | Depositi superficiali ingegnerizzati |
| ILW (media attività) | Secoli–millenni | Depositi a media profondità o geologici |
| HLW e combustibile esaurito (alta attività) | Decine di migliaia di anni | Deposito geologico profondo |

### 12.2 Le due strategie per il combustibile esaurito

1. **Ciclo aperto**: il combustibile esaurito è considerato un rifiuto e va in deposito geologico (USA, Finlandia, Svezia).
2. **Ciclo chiuso**: riprocessamento per recuperare uranio e plutonio (combustibile MOX), con vetrificazione dei residui (Francia, Russia, Giappone; l'Italia ha mandato il suo combustibile a riprocessare in Francia e Regno Unito).

### 12.3 Il deposito geologico: Onkalo

✅ Il governo finlandese ha concesso nell'ottobre 2026 a Posiva la licenza d'esercizio per Onkalo, il primo deposito geologico al mondo per combustibile esaurito, dopo 22 anni di costruzione e un investimento di circa 1 miliardo di euro ([Balkan Green Energy News](https://balkangreenenergynews.com/finland-greenlights-final-nuclear-waste-disposal-facility-first-on-earth/)). La data d'avvio non è ancora fissata: servono ultime prove e ispezioni di STUK ([CP24/AP](https://www.cp24.com/news/world/2026/10/22/finland-grants-licence-for-worlds-first-nuclear-waste-repository/)).
- Capacità: **6.500 tonnellate** di combustibile esaurito ([Euronews/AP](https://www.euronews.com/2026/04/09/in-finland-the-worlds-first-facility-to-bury-nuclear-waste-is-set-to-begin-operations)).
- Profondità: circa **450 m** nel granito; i fori di deposito sono profondi **8,4 m** con diametro di **1,75 m**, e un foro viene scartato se supera la deviazione consentita ([Exchange Monitor](https://www.exchangemonitor.com/key-borehole-drilling-underway-at-finland-waste-site/)).
- Metodo **KBS-3**: combustibile in canister di rame con inserto in ghisa, circondati da bentonite e sigillati nella roccia.
- Finanziamento: un fondo alimentato dagli operatori fin dall'avvio della produzione elettrica, pensato per esistere anche se le aziende fallissero (circa 2,5 miliardi di euro secondo Posiva) 🟡 ([heise](https://heise.de/-10191718)).

🧭 Onkalo è importante non solo per la tecnica ma per il **metodo sociale**: decenni di trasparenza, coinvolgimento locale e un'autorità credibile. È il modello che l'Italia non è ancora riuscita a replicare per il proprio Deposito Nazionale (vedi §17).

> **Da approfondire**: Cigéo (Francia), Forsmark (Svezia); trasmutazione degli attinidi con reattori veloci; quantità di rifiuti per TWh prodotto.

---

## 13. Quanto costano

### 13.1 Il costo livellato (LCOE): cosa dicono le fonti istituzionali

✅ Lo studio OCSE-NEA / EPRI **"The Costs of Generating Electricity 2025"** (21 paesi OCSE) indica ([ANS su NEA/EPRI](https://www.ans.org/news/2026-09-21/article-8415/neaepri-report-sheds-light-on-levelized-cost-of-electricity/)):

| Tecnologia | LCOE (USD/MWh) |
|---|---|
| **Estensione di vita (LTO) di centrali esistenti** | **39–64** |
| Grandi impianti nucleari "di serie" (NOAK) | 56–87 |
| Grandi impianti nucleari, progetti a breve termine | 95–168 |
| SMR, progetti a breve termine | 94–191 |
| SMR "di serie" (NOAK) | 64–121 |
| Fotovoltaico | 33–149 |
| Eolico onshore | 36–141 |
| Idroelettrico | 33–175 |

✅ Secondo la NEA, solo l'esercizio prolungato delle centrali esistenti, l'idroelettrico e — **se si escludono i costi di sistema** — eolico onshore e fotovoltaico producono sotto i 100 USD/MWh ([OECD-NEA](https://oecd-nea.org/jcms/pl_121713/the-costs-of-generating-electricity-2025)).

🟡 **Lazard (USA, 2025)**: il nuovo nucleare risulta la fonte più cara, tra 141 e 220 USD/MWh; eolico e solare utility-scale tra circa 37 e 86 USD/MWh (dati riportati da [ts2.tech](https://ts2.tech/en/solar-vs-coal-vs-nuclear-lazards-2025-report-reveals-the-cheapest-power-source/); originale [Lazard LCOE+ 2025](https://www.lazard.com/media/uounhon4/lazards-lcoeplus-june-2025.pdf)). È disponibile anche l'edizione 2026 (v19), da consultare per l'aggiornamento.

⚠️ **Come leggere l'LCOE**: non include i costi di sistema delle fonti intermittenti (accumuli, reti, backup) né il valore della produzione programmabile. Per questo NEA e Lazard hanno affiancato all'LCOE analisi di sistema e del costo di "firming". Un confronto onesto va fatto **a livello di sistema elettrico**, non di singolo impianto.

### 13.2 I grandi progetti europei: la realtà dei cantieri

| Progetto | Budget iniziale | Costo stimato più recente | Ritardo |
|---|---|---|---|
| ✅ Olkiluoto 3 (FI) | 3,2 mld € | ~11 mld € | da 4 a 18 anni di costruzione |
| ✅ Flamanville 3 (FR) | 3,3 mld € | **23,7 mld €** (Corte dei conti francese, euro 2023) | oltre 12 anni |
| ✅ Hinkley Point C (UK) | 18 mld £ (prezzi 2015) | **35 mld £** (EDF; prezzi 2015) | avvio unità 1 slittato al 2030 |

Fonti: [Statista](https://www.statista.com/chart/amp/36138/cost-overruns-and-construction-delays-of-epr-nuclear-reactors-in-europe/), [Cour des comptes via NEI Magazine](https://neimagazine.com/?p=92506), [AJ Bell/Reuters](https://www.ajbell.co.uk/news/articles/uks-hinkley-point-nuclear-plant-costs-raised-ps35-billion-edf), [NEI Magazine](https://www.neimagazine.com/news/hinkley-start-up-slips-to-2030/).

🧭 **Perché i "primi di serie" costano tanto**: progetto incompleto all'avvio del cantiere, filiera disabituata dopo decenni senza costruire, requisiti cambiati in corsa, documentazione di qualità non conforme, costo del capitale (con tassi alti, il tempo di costruzione pesa enormemente). Il contro-esempio citato spesso è la **Corea del Sud** (APR-1400), che costruisce in serie con squadre stabili. Sizewell C (UK) viene impostata come "copia" di Hinkley Point C proprio per sfruttare l'esperienza ([NEI Magazine](https://www.neimagazine.com/?p=102787)).

### 13.3 SMR: quanto potrebbe costare in Italia

🟡 Uno studio EY (aprile 2026) stima per un ipotetico SMR da 100 MW un investimento di circa **610 milioni di euro** e un costo medio di produzione di circa **107 €/MWh** ([PMI.it su EY](https://www.pmi.it/?p=452559)). È una simulazione basata su ipotesi, non un preventivo.

✅ **Primo segnale dal campo**: OPG ha dichiarato che il primo BWRX-300 di Darlington non rispetterà la tempistica e il costo previsti ([World Nuclear News](https://www.world-nuclear-news.org/articles/opg-to-revise-timeline-and-cost-of-first-smr-unit)). Anche gli SMR, almeno all'inizio, pagano il prezzo del "primo di serie".

### 13.4 Costi che spesso si dimenticano

- **Decommissioning e rifiuti**: per legge vanno accantonati durante l'esercizio (fondi dedicati).
- **Responsabilità civile**: convenzioni di Parigi e Vienna; massimali e garanzie statali.
- **Costo del capitale**: per un progetto da 10+ anni è spesso la voce più pesante; per questo si usano schemi come il **CfD** (contratto per differenza, Hinkley Point C) o il **RAB** (Regulated Asset Base, Sizewell C).

> **Da approfondire**: scomposizione del costo (overnight, interessi durante la costruzione, O&M, combustibile, fine vita); costo di sistema in un mix ad alta quota rinnovabile.

---

## 14. Lati positivi e lati negativi

> Questa sezione è la sintesi qualitativa. Numeri, stime di risparmio, ammortamento e argomenti sull'urgenza sono al [§22](#22-pro-e-contro-con-i-numeri-risparmi-ammortamento-urgenza).

### 14.1 Lati positivi ✅

| Aspetto | Perché conta |
|---|---|
| **Basse emissioni di CO₂ nel ciclo di vita** | Comparabili a eolico e idroelettrico (ordine di 10 gCO₂/kWh secondo le revisioni IPCC) |
| **Programmabilità e alto fattore di capacità** | Produce in modo costante (fattori di capacità spesso sopra il 90% negli USA); utile per la stabilità della rete (inerzia, regolazione) |
| **Alta densità energetica e poco suolo** | Molta energia da poco combustibile e su un'area ridotta |
| **Sicurezza statistica** | Tra le fonti con meno morti per TWh (vedi §8) |
| **Indipendenza dal prezzo del gas** | Il combustibile pesa poco sul costo totale; scorte di anni |
| **Vita lunga** | 60–80 anni: un investimento su più generazioni |
| **Rifiuti confinati e contabilizzati** | Volumi piccoli, gestiti e pagati dalla filiera |
| **Ricadute industriali e di ricerca** | Medicina nucleare, materiali, filiere ad alta specializzazione |

### 14.2 Lati negativi ⚠️

| Aspetto | Perché conta |
|---|---|
| **Costi e ritardi dei nuovi impianti** | I casi europei recenti hanno raddoppiato o triplicato budget e tempi |
| **Tempi lunghi** | Dal "sì" politico alla prima elettricità passano 10–15 anni in un paese che riparte |
| **Rifiuti a lunghissima vita** | Il deposito geologico funziona solo dove c'è consenso sociale; quasi tutti i paesi non lo hanno ancora |
| **Incidenti rari ma gravi** | Conseguenze territoriali, sociali ed economiche enormi |
| **Proliferazione e security** | Materiali e conoscenze a doppio uso; centrali come bersagli |
| **Uranio e catena di fornitura** | Concentrazione geopolitica di estrazione, conversione e arricchimento (ruolo della Russia) |
| **Uso dell'acqua e ondate di calore** | Le centrali fluviali possono dover ridurre la potenza in estate per limiti sulla temperatura dello scarico |
| **Rigidità** | Gli impianti grandi modulano peggio delle turbine a gas; conviene farli girare a pieno carico |
| **Accettazione sociale** | In Italia due referendum hanno detto no (1987, 2011) |
| **Competenze** | Decenni di stop hanno disperso il know-how, specie in Italia |

🧭 **Bilancio della redazione**: il nucleare non è né la soluzione né il nemico. È uno strumento con un **profilo di rischio economico** molto diverso dal suo profilo di rischio sanitario: sanitariamente è molto sicuro, finanziariamente è rischioso. Le politiche che funzionano lo trattano come un'infrastruttura di lungo periodo, con una regia pubblica e una costruzione in serie, non come un singolo progetto da appaltare.

---

## 15. Come si potrebbe migliorare la tecnologia

### 15.1 Progetto e costruzione

1. **Standardizzazione e costruzione in serie**: stesso progetto, stesse squadre, stessa filiera (il modello Corea, la flotta francese degli anni '80).
2. **Progetto completo prima di aprire il cantiere**: una delle lezioni chiave da Flamanville e Olkiluoto.
3. **Modularità e prefabbricazione**: moduli costruiti in fabbrica e assemblati in sito; pareti composite acciaio-calcestruzzo (SC) al posto del cemento armato tradizionale, con tempi di getto ridotti.
4. **BIM e digital twin lungo tutto il ciclo di vita** 🧭: modello informativo unico per progetto, costruzione, esercizio e decommissioning; tracciabilità QA collegata agli oggetti del modello; simulazione 4D/5D del cantiere; gestione della configurazione (che nel nucleare è un requisito di sicurezza). Un tema naturale per BIM News: **il nucleare è il settore in cui il "dato as-built" vale di più**, perché deve restare affidabile per 80 anni e oltre, fino allo smantellamento.
5. **Monitoraggio strutturale continuo**: sensori in fibra ottica nei contenimenti, monitoraggio della precompressione, integrazione con il digital twin per la gestione dell'invecchiamento.
6. **Regolazione armonizzata**: licenze reciprocamente riconosciute tra paesi (un progetto approvato in un paese più veloce da approvare altrove).

### 15.2 Reattore e combustibile

1. **Sicurezza passiva** più estesa (circolazione naturale, raffreddamento senza energia elettrica).
2. **Combustibili tolleranti agli incidenti** (ATF): guaine rivestite di cromo o in carburo di silicio, che producono meno idrogeno in caso d'incidente.
3. **Combustibile TRISO** per i reattori ad alta temperatura.
4. **Chiusura del ciclo** con reattori veloci per ridurre volume e durata dei rifiuti.
5. **Cogenerazione**: calore per teleriscaldamento, industria, idrogeno, dissalazione (il Linglong One cinese è progettato anche per questi usi ([NEI Magazine](https://neimagazine.com/?p=87357))).

### 15.3 Esercizio

- Manutenzione predittiva con IA; ispezioni robotizzate; sale controllo digitali (con il rischio di attacchi informatici da gestire).
- Funzionamento flessibile (*load following*) per convivere con molte rinnovabili.

---

## 16. Il futuro: SMR, Generazione IV, fusione

### 16.1 Prospettive di crescita

✅ La 46ª edizione delle proiezioni AIEA vede la capacità nucleare mondiale più che triplicata al 2060 nello scenario alto ([CIRNS Uzbekistan su IAEA](https://gov.uz/en/cirns/news/view/220116)) 🟡 (ricontrollare scenario e cifra sul documento AIEA originale, *Energy, Electricity and Nuclear Power Estimates for the Period up to 2060*).

### 16.2 SMR: dove siamo davvero (dicembre 2026)

| Progetto | Paese | Tipo | Stato |
|---|---|---|---|
| **BWRX-300 Darlington 1** | Canada | BWR, 300 MWe | ✅ In costruzione; OPG ha chiesto la licenza d'esercizio a marzo 2026 ([CNSC](https://www.cnsc-ccsn.gc.ca/eng/reactors/new-reactor-power-plant-projects/new-reactor-power-plant-facilities/darlington-new-nuclear-project/)); non rispetterà l'obiettivo del 2030 né il budget ([Power Engineering](https://www.power-eng.com/nuclear/smrs/darlington-smr-opg-delay-budget/)) |
| **ACP100 Linglong One** | Cina | PWR, 125 MWe | 🟡 Annunciato come primo SMR commerciale a terra; a maggio 2026 il database AIEA PRIS lo riportava ancora "in costruzione", senza date di criticità o connessione ([Vozpópuli](https://www.vozpopuli.com/indux/en/chinas-mini-reactor-does-not-look-like-a-giant-plant-but-it-can-power-homes-desalinate-water-and-change-remote-energy/5511/)). Da verificare |
| **BWRX-300 Clinch River** | USA | BWR | Lo staff NRC ha raccomandato il permesso di costruzione (luglio 2026) |
| **HTR-PM** | Cina | HTGR | In esercizio (dimostrativo) |
| **Akademik Lomonosov** | Russia | PWR galleggiante | In esercizio dal 2020 |

🧭 Gli SMR promettono costi più bassi grazie alla produzione in serie, ma **la serie ancora non esiste**: i primi esemplari costano per MW quanto o più dei grandi impianti (vedi i dati NEA al §13). La vera prova sarà la seconda, la terza e la decima unità dello stesso modello.

### 16.3 Generazione IV

Sei sistemi selezionati dal Generation IV International Forum: reattori veloci al sodio (SFR), al piombo (LFR), a gas (GFR), a sali fusi (MSR), a temperatura molto alta (VHTR) e ad acqua supercritica (SCWR). In Italia c'è una competenza storica sul piombo (ENEA, Ansaldo Nucleare, newcleo).

### 16.4 Fusione

✅ **ITER** (Cadarache, Francia): con il piano approvato nel 2024 le operazioni di ricerca partono nel **2034** con plasmi di idrogeno e deuterio; la fase deuterio-trizio, quella che dimostra la potenza da fusione, inizia nel **2039**; il ritardo costa circa **5 miliardi di euro** in più ([IAEA GC68 – ITER](https://iaea.org/sites/default/files/24/09/iter-gc68.pdf), [Physics World](https://physicsworld.com/a/iter-fusion-reactor-hit-by-massive-decade-long-delay-and-e5bn-price-hike/)).

🧭 La fusione è una prospettiva della seconda metà del secolo per la produzione elettrica commerciale. Non va confusa, nel dibattito pubblico, con la fissione di nuova generazione. La legge delega italiana include anche la fusione nel proprio perimetro.

> **Da approfondire**: start-up della fusione (Commonwealth Fusion Systems, Tokamak Energy, ecc.) e progetto DTT di Frascati.

---

## 17. Sezione Italia

### 17.1 Cosa c'era

✅ L'Italia ha avuto **quattro centrali**, con tre tipologie di reattore ([Sogin](https://www.sogin.it/SiteAssets/uploads/2024/Tavolo-della-Trasparenza-della-Campania-18-aprile-2024.pdf), [Wikipedia/IAEA PRIS](https://www.wikipedia.org/wiki/Nuclear_power_in_Italy)):

| Centrale | Luogo | Potenza (MWe) | Tipo | Esercizio | Note |
|---|---|---|---|---|---|
| **Latina** | Borgo Sabotino (LT) | 153 | GCR Magnox (grafite-gas) | 1963–1987 | Progetto britannico (TNPG) |
| **Garigliano** | Sessa Aurunca (CE) | 150 | BWR | 1964–1982 (fermo dal 1978) | Primo reattore ad acqua bollente realizzato in Europa |
| **Enrico Fermi** | Trino (VC) | 260 | PWR | 1964–1990 | |
| **Caorso** | Caorso (PC) | 860 | BWR | 1978–1990 | Seconda generazione, Enel–Ansaldo–GETSCO |

A queste si aggiunge il cantiere di **Montalto di Castro** (VT), fermato dopo il referendum del 1987 e convertito a centrale termoelettrica convenzionale.

Due referendum hanno segnato la storia: **1987** (dopo Chernobyl, abrogazione di alcune norme di incentivazione: di fatto, l'uscita dal nucleare) e **2011** (dopo Fukushima, blocco del programma di ritorno avviato nel 2008–2010).

### 17.2 Cosa c'è ancora: decommissioning e rifiuti

- ✅ **Sogin** (società pubblica, 100% Ministero dell'Economia) è responsabile dello smantellamento delle quattro centrali e degli impianti del ciclo del combustibile (EUREX di Saluggia, ITREC di Rotondella, Casaccia, Bosco Marengo), oltre che della realizzazione del Deposito Nazionale ([Sogin](https://www.sogin.it/SiteAssets/uploads/Sogin-Company-Profile-IT.pdf)).
- ✅ Quasi tutto il combustibile esaurito delle centrali italiane è stato inviato all'estero (Francia e Regno Unito) per il riprocessamento; i rifiuti risultanti devono rientrare in Italia.
- ✅ **Rifiuti presenti**: al 31 dicembre 2024 in Italia c'erano **33.766 m³** di rifiuti radioattivi, circa il 3% in più dell'anno precedente (dati ISIN riportati da [Il Post](https://www.ilpost.it/2026/04/29/rinvio-rientro-scorie-nucleari-italia-stoccate-estero/)). Il futuro Deposito Nazionale dovrà accoglierne circa **98.000 m³** complessivi, compresi quelli futuri da smantellamento, medicina, industria e ricerca ([Euronews](https://it.euronews.com/my-europe/2026/06/24/italia-dal-reattore-galileo-ai-depositi-temporanei-che-fine-fanno-le-scorie-nucleari)).
- ✅ **Rientro dall'estero rinviato**: ad aprile 2026 l'Italia ha concordato altri 15 anni per far rientrare i rifiuti oggi stoccati a La Hague e Sellafield, in attesa del Deposito Nazionale ([Il Post](https://www.ilpost.it/2026/04/29/rinvio-rientro-scorie-nucleari-italia-stoccate-estero/)).
- ✅ **Deposito Nazionale e Parco Tecnologico**: Sogin ha trasmesso la Carta Nazionale delle Aree Idonee (CNAI) a dicembre 2024 e attende la conclusione della VAS ([Milano Finanza](https://www.milanofinanza.it/news/sogin-a-che-punto-e-il-decommissioning-nucleare-italiano-202607271519218670)). 🟡 Secondo stime riportate dalla stampa, l'autorizzazione unica è prevista per il 2029 e l'opera potrebbe essere pronta entro il 2039 ([QuiFinanza](https://quifinanza.it/economia/nucleare-deposito-rifiuti-radioattivi/856892/amp/)).
- ⚠️ **Criticità**: l'ARERA, che controlla i costi del decommissioning pagati in bolletta (oneri nucleari), ha segnalato inefficienze di Sogin e sospeso alcuni acconti in attesa del "Piano a vita intera" del Deposito ([Regione Piemonte – Osservatorio](https://www.regione.piemonte.it/web/media/57601/download), [QualEnergia](https://www.qualenergia.it/articoli/energia-nucleare/)).
- ✅ **Autorità di sicurezza**: ISIN (Ispettorato nazionale per la sicurezza nucleare e la radioprotezione), istituito dal D.Lgs. 45/2014.

### 17.3 Il ritorno: la legge delega

✅ **Iter**:
- Il Senato ha approvato in via definitiva il 23 settembre 2026, con 81 voti favorevoli, 51 contrari e 7 astenuti, il disegno di legge delega sul "nucleare sostenibile" (A.S. 1924), già approvato dalla Camera a giugno ([AGI](https://www.agi.it/economia/news/2026-09-24/nucleare-cosa-cambia-italia-39215868/), [Senato](https://www.senato.it/leggi-e-documenti/disegni-di-legge/scheda-ddl?did=60187)).
- ✅ La legge è stata pubblicata nella Gazzetta Ufficiale n. 227 del 30 settembre 2026 come **Legge 29 settembre 2026, n. 169**, in vigore dal 15 ottobre 2026; da quella data decorrono i 12 mesi per i decreti legislativi ([Normattiva](https://www.normattiva.it/eli/id/2026/09/30/26G00189/ORIGINAL); [Camera dei deputati, A.C. 2669](https://www.camera.it/leg19/126?idDocumento=2669)). Le leggi degli altri paesi sono raccolte nel §28.
- I decreti dovranno disciplinare produzione di energia, impianti, sicurezza, combustibile, rifiuti e smantellamento, localizzazione e autorizzazioni, garanzie finanziarie ([PMI.it](https://www.pmi.it/impresa/normativa/491902/legge-sul-nucleare.html)). La legge prevede anche l'autocandidatura dei territori per i depositi e misure a favore dei territori ospitanti ([ItaliaOggi](https://www.italiaoggi.it/diritto-e-fisco/diritto-e-impresa/ritorno-al-nucleare-per-legge-e-una-raffica-di-decreti-per-realizzarlo-fbhn6c8w)).
- 🟡 Il Governo parla delle **prime centrali tra 2033 e 2034** ([LaPresse](https://www.lapresse.it/politica/2026/09/23/nucleare-sostenibile-via-libera-definitivo-al-ddl-del-governo-pichetto-prime-centrali-nel-2033-34/)); altri operatori del settore indicano il **2035 circa** per il primo SMR ([Milano Finanza](https://www.milanofinanza.it/news/tappe-forzate-per-i-reattori-italiani-202512092243106307)).

**Le posizioni** (per completezza e neutralità):
- **A favore**: maggioranza di governo e Azione; motivazioni dichiarate: sicurezza degli approvvigionamenti, indipendenza, bollette più stabili, decarbonizzazione.
- **Contro**: PD, M5S, AVS e le principali associazioni ambientaliste, che contestano tempi, costi e l'idea stessa di nucleare "sostenibile" ([Open](https://www.open.online/2026/09/23/legge-nucleare-voto-definitivo-senato-cosa-prevede/)).
- **Critiche da chi è favorevole al nucleare**: alcuni parlamentari pro-nucleare (es. Italia Viva) ritengono la legge insufficiente a risolvere i problemi concreti ([Il Fatto Quotidiano](https://www.ilfattoquotidiano.it/2026/09/23/legge-nucleare-senato-approvazione-notizie/8516069/)).
- **Incognita referendaria**: resta il tema di un possibile nuovo referendum ([Euronews](https://it.euronews.com/2026/09/23/litalia-torna-al-nucleare-approvata-la-legge-delega-quale-sara-la-tecnologia-lincognita-de)).

### 17.4 La filiera industriale

- ✅ **Nuclitalia**: società costituita nel 2025 da Enel (51%), Ansaldo Energia (39%) e Leonardo (10%) per valutare gli SMR ad acqua leggera e definire i requisiti per l'Italia ([audizione alla Camera](https://documenti.camera.it/leg19/documentiAcquisiti/COM10/Audizioni/leg19.com10.Audizioni.Memoria.PUBBLICO.ideGes.82342.17-02-2026-16-53-26.111.pdf)). 🟡 La rosa ristretta delle tecnologie è attesa **entro dicembre 2026** ([Milano Finanza](https://www.milanofinanza.it/news/ansaldo-energia-a-fine-anno-la-short-list-sui-reattori-2723172)); i candidati sono soprattutto statunitensi, francesi e britannici, e la scelta potrebbe tenere conto di criteri geopolitici e dei tempi di realizzazione ([Milano Finanza](https://www.milanofinanza.it/news/nuclitalia-sceglie-i-reattori-l-analisi-di-accenture-2722339)).
- **Ansaldo Nucleare**: esperienza su Cernavoda (Romania), componenti per ITER e reattori esteri.
- **newcleo**: start-up su reattori veloci al piombo (LFR), con sedi anche in Italia.
- **ENEA, università** (Politecnico di Milano, Politecnico di Torino, Pisa, Roma, Bologna, Palermo, Padova): competenze di ricerca e formazione che non si sono mai interrotte del tutto.
- **Formazione**: Sogin ha una scuola interna; Ansaldo Energia e RINA hanno firmato accordi di formazione ([Avvenire](https://www.avvenire.it/economia/lavoro/cosi-si-formano-i-nuovo-profili-del-nucleare_111928)).

### 17.5 Cosa si può recuperare

🧭 Valutazione della redazione, da discutere:
1. **I siti**: le ex centrali hanno già allaccio alla rete, acqua, studi geologici e una comunità abituata alla presenza nucleare. Sono candidati naturali per nuovi impianti o funzioni connesse (Sogin ipotizza già usi per SMR o data center).
2. **Le competenze di decommissioning**: Sogin ha accumulato un'esperienza vendibile anche all'estero.
3. **La filiera della componentistica**: molte aziende italiane forniscono componenti a centrali estere e a ITER.
4. **La ricerca su piombo e fusione** (ENEA, DTT di Frascati).
5. **Il capitale di fiducia**: è la risorsa più scarsa. Senza un Deposito Nazionale localizzato, il nuovo nucleare rischia di ripetere la storia del 2011.

### 17.6 Cosa si potrebbe fare (scenari)

| Scenario | Descrizione | Tempi 🧭 | Condizioni |
|---|---|---|---|
| **A – Solo filiera** | Nessun reattore in Italia; l'industria lavora per l'estero e per la fusione | Già in corso | Nessuna |
| **B – SMR dimostrativo** | 1–2 SMR su un sito ex nucleare o industriale | 2035+ | Autorità, decreti, scelta tecnologica, consenso locale |
| **C – Programma SMR in serie** | Una flotta dello stesso modello, anche per calore industriale | 2040+ | Serie industriale, finanziamento stabile (RAB/CfD), Deposito Nazionale |
| **D – Grandi reattori** | EPR2/AP1000 o simili | 2040+ | Investimenti molto alti, tema sismico e idrico più critico |

### 17.7 Il tema sismico italiano

🧭 L'Italia ha una sismicità diffusa e medio-alta. Non rende impossibile il nucleare (Giappone, California e Taiwan hanno costruito centrali in zone sismiche, ad esempio Diablo Canyon), ma **restringe le aree idonee**, aumenta i costi strutturali e alza l'asticella degli studi di sito. Per gli SMR, gli isolatori sismici alla base sono una soluzione studiata. Utile per il confronto: i criteri della CNAI per il Deposito Nazionale escludono già le aree a sismicità elevata.

> **Da approfondire**: testo della L. 169/2026 articolo per articolo; contenuti dei decreti attuativi appena usciranno; criteri CNAI; costi del decommissioning in bolletta; ruolo della Provincia di Bolzano (competenze in materia di energia e territorio dello Statuto di autonomia).

---

## 18. Risorse: siti, manuali, norme, canali YouTube

### 18.1 Siti istituzionali e fonti dati

| Fonte | Tipo | Cosa trovi | Nota sull'orientamento |
|---|---|---|---|
| [IAEA / AIEA](https://www.iaea.org) | Agenzia ONU | Standard di sicurezza, rapporti, notizie | Istituzionale; promuove l'uso pacifico del nucleare |
| [IAEA PRIS](https://pris.iaea.org/pris/) | Database | Tutti i reattori del mondo, dati ufficiali dichiarati dagli Stati | Fonte primaria per i numeri |
| [OECD-NEA](https://www.oecd-nea.org) | Agenzia OCSE | Costi, sicurezza, rifiuti, studi di sistema | Istituzionale |
| [US NRC](https://www.nrc.gov) | Autorità USA | Normativa, NUREG, archivio documenti ADAMS | Ricchissimo e gratuito |
| [ONR (UK)](https://www.onr.org.uk) | Autorità UK | Approccio per obiettivi, Generic Design Assessment | |
| [STUK (Finlandia)](https://stuk.fi) | Autorità | Guide YVL, Onkalo | |
| [CNSC (Canada)](https://www.cnsc-ccsn.gc.ca) | Autorità | Licenze SMR (Darlington) | |
| [WENRA](https://www.wenra.eu) | Associazione delle autorità europee | Livelli di riferimento di sicurezza | |
| [ISIN](https://www.isinucleare.it) | Autorità italiana | Inventario rifiuti, relazioni annuali | Fonte primaria per l'Italia |
| [Sogin](https://www.sogin.it) | Società pubblica | Decommissioning, Deposito Nazionale, opuscoli sulle centrali | |
| [ENEA](https://www.enea.it) | Ente di ricerca | Ricerca su fissione e fusione | |
| [ARERA](https://www.arera.it) | Autorità energia | Costi del decommissioning in bolletta | |
| [World Nuclear Association](https://world-nuclear.org) | Associazione industriale | Schede paese, dati, spiegazioni chiare | **Pro-nucleare**: ottima per i dati, da bilanciare |
| [World Nuclear Industry Status Report](https://www.worldnuclearreport.org) | Rapporto indipendente | Analisi critica di costi e ritardi | **Critico** verso il nucleare: utile per bilanciare |
| [Our World in Data](https://ourworldindata.org/nuclear-energy) | Università di Oxford | Sicurezza ed emissioni a confronto | Dati e metodi trasparenti |
| [IEA](https://www.iea.org) | Agenzia internazionale dell'energia | Scenari energetici, ruolo del nucleare | |
| [Lazard LCOE+](https://www.lazard.com) | Banca d'affari | Costi livellati annuali | Prospettiva di mercato USA |
| [ANS Nuclear Newswire](https://www.ans.org/news/) | Società scientifica | Notizie tecniche | Pro-nucleare |
| [World Nuclear News](https://www.world-nuclear-news.org) / [NEI Magazine](https://www.neimagazine.com) | Stampa di settore | Aggiornamenti dai cantieri | Settoriale |

### 18.2 Manuali e norme da avere in libreria

**Standard di sicurezza AIEA** (scaricabili gratuitamente):
- SF-1 *Fundamental Safety Principles*
- SSR-1 *Site Evaluation for Nuclear Installations*
- SSR-2/1 (Rev. 1) *Safety of Nuclear Power Plants: Design*
- GSR Part 2 *Leadership and Management for Safety*
- SSG-79 *Human Induced External Events*
- Guide sul sisma (pericolosità di sito e progetto sismico)

**USA**:
- 10 CFR Part 50 (incluso Appendix B, qualità) e Part 52
- NUREG-0800 *Standard Review Plan*
- NUREG-2191 / 2192 (gestione dell'invecchiamento e rinnovi a 80 anni)

**Codici tecnici**: ASME BPVC Section III (Div. 1 componenti, Div. 2 = ACI 359 contenimenti), ASME Section XI, ASME NQA-1-2022, ACI CODE-349-23, ACI PRC-(349-359)-24, ANSI/AISC N690, AFCEN RCC-M / RCC-CW, KTA, ISO 19443:2018.

**Europa e Italia**: Direttiva 2009/71/Euratom modificata dalla 2014/87/Euratom (sicurezza); Direttiva 2011/70/Euratom (rifiuti); D.Lgs. 45/2014; D.Lgs. 101/2020 (radioprotezione); D.Lgs. 31/2010 (localizzazione, parzialmente superato); Legge delega sul nucleare sostenibile 2026.

### 18.3 Canali YouTube (prima selezione)

> Verificati come esistenti in questa ricerca: **IAEA** ([video IAEA](https://unjobs.org/themes/nuclear-energy/videos), canale "IAEAvideo") ed **ENEA Channel** (descritto nel [rapporto tecnico ENEA RT-2024-17](https://iris.enea.it/retrieve/beab9573-1d00-4618-8ad1-3e8ae0227615/RT-2024-17-ENEA.pdf)). Gli altri sono canali istituzionali noti, ma **link e nomi esatti vanno ricontrollati** prima della pubblicazione.

| Canale | Tipo | Perché seguirlo |
|---|---|---|
| **IAEAvideo** (AIEA) | Istituzionale internazionale | Spiegazioni, conferenze, interventi del direttore generale |
| **ENEA Channel** | Istituzionale italiano | Ricerca italiana su fissione, fusione, radiofarmaci |
| **US NRC** (NRCgov) | Autorità USA | Come si fa il controllo regolatorio, incontri pubblici |
| **ITER Organization** | Progetto internazionale | Stato del cantiere della fusione |
| **OECD Nuclear Energy Agency** | Istituzionale | Webinar su costi, rifiuti, SMR |
| **MIT OpenCourseWare** | Universitario | Corsi completi di ingegneria nucleare: 22.01 (radiazioni e ingegneria nucleare), 22.091 (sicurezza dei reattori), 22.04 (problemi sociali), 22.033 (progetto di sistema). Sintesi al §25 |
| **Sogin** | Società pubblica italiana | Decommissioning, Deposito Nazionale |
| **US DOE – Office of Nuclear Energy** | Governativo USA | Reattori avanzati, programmi di ricerca |
| **Canali universitari italiani** (Politecnico di Milano, Politecnico di Torino) | Universitario | Lezioni e seminari sul nucleare |
| **[L'Avvocato dell'Atomo](https://www.youtube.com/@avvocatoatomico)** | Divulgazione indipendente, dichiaratamente pro-nucleare | Visite a impianti (Caorso, Chinon, Onkalo, Brasimone, Casaccia), lezioni tecniche lunghe, attualità italiana. Schede al §24 |

**Divulgatori** (non istituzionali, da valutare caso per caso): sono attivi diversi divulgatori e giornalisti indipendenti, italiani e internazionali, che parlano di nucleare; spesso hanno una posizione dichiarata (a favore o contro). Vanno usati come porta d'ingresso, verificando i dati sulle fonti istituzionali.

> **Da approfondire**: raccolta dei link diretti ai canali con verifica; playlist consigliate per argomento; trascrizioni da integrare (vedi §20).

---

## 19. Glossario

| Termine | Significato |
|---|---|
| **ALARP** | *As Low As Reasonably Practicable*: rischio ridotto per quanto ragionevolmente praticabile |
| **BWR** | Reattore ad acqua bollente |
| **CDF** | *Core Damage Frequency*: frequenza di danno al nocciolo |
| **CNAI** | Carta Nazionale delle Aree Idonee al Deposito Nazionale |
| **Contenimento** | Struttura che racchiude il reattore e trattiene i materiali radioattivi in caso d'incidente |
| **Decommissioning** | Smantellamento e bonifica di un impianto nucleare a fine vita |
| **Difesa in profondità** | Livelli di protezione successivi e indipendenti |
| **FOAK / NOAK** | Primo esemplare (*First Of A Kind*) / esemplare "di serie" (*Nth Of A Kind*) |
| **HLW / ILW / LLW / VLLW** | Rifiuti ad alta / media / bassa / bassissima attività |
| **INES** | Scala internazionale di gravità degli eventi nucleari (0–7) |
| **LCOE** | Costo livellato dell'energia |
| **LOCA** | Incidente per perdita di refrigerante |
| **LTO** | *Long Term Operation*: esercizio esteso oltre la vita di progetto |
| **MOX** | Combustibile a ossidi misti di uranio e plutonio |
| **PSA / PRA** | Analisi probabilistica di sicurezza |
| **PWR** | Reattore ad acqua in pressione |
| **SMR** | *Small Modular Reactor*: piccolo reattore modulare (fino a circa 300 MWe) |
| **SSC** | Strutture, sistemi e componenti |
| **TRISO** | Combustibile a particelle rivestite con tre strati, molto resistente alle alte temperature |
| **Vessel** | Recipiente in pressione che contiene il nocciolo |

---

---

# PARTE II — APPROFONDIMENTI (versione 2.0)

> **Allegato interattivo.** I capitoli 3, 20 e 22 sono accompagnati dalla pagina `centrali-nucleari-animazioni.html`, che contiene: la simulazione della reazione a catena con barre di controllo e moderatore regolabili, la fissione passo per passo, gli schemi animati di sette tipologie di impianto (PWR, BWR, PHWR, HTGR, SFR, LFR, MSR) sei grafici sui numeri del dibattito e un laboratorio di cinetica (periodo del reattore, xeno dopo lo spegnimento, calore residuo). La pagina è autonoma, con la libreria dei grafici incorporata, quindi si può caricare su GitHub così com'è e collegare da questo manuale.

---

## 20. Dentro il reattore: cosa succede nel nocciolo

> 🎬 **Animazioni collegate**: "Dentro il nocciolo" e "Una fissione al rallentatore" nella pagina interattiva.

### 20.1 La fissione, in una riga di fisica

Un nucleo di uranio-235 assorbe un neutrone, diventa uranio-236 eccitato, si deforma e si spezza in due frammenti di massa diversa (tipicamente uno attorno a numero di massa 90–100 e uno attorno a 135–145). Escono in media **2,4 neutroni**, raggi gamma e circa **200 MeV** di energia. Circa l'80–85% di questa energia è energia cinetica dei frammenti, che si fermano in pochi micrometri dentro la pastiglia di combustibile: è lì che nasce il calore.

Ordine di grandezza utile: **1 grammo di U-235 fissionato libera circa 1 MW·giorno di energia termica (≈ 24 MWh)**. Per confronto, servono circa 3 tonnellate di carbone per la stessa energia.

Non tutti gli impatti producono una fissione. Il video dell'Avvocato dell'Atomo sui rifiuti (§24) ricorda che, quando un neutrone termico viene assorbito dall'U-235, nell'82% circa dei casi si ha la fissione e nel restante 18% si forma U-236, che non è fissile e alimenta la catena degli attinidi minori. Questo spiega perché il combustibile irraggiato contiene, oltre ai prodotti di fissione, anche elementi transuranici a vita lunga.

### 20.2 La reazione a catena e il fattore di moltiplicazione

Si definisce **k** il rapporto tra i neutroni di una "generazione" e quelli della generazione precedente:

| k | Stato | Cosa succede |
|---|---|---|
| k < 1 | **Sottocritico** | La popolazione di neutroni si spegne |
| k = 1 | **Critico** | Potenza costante: è lo stato di esercizio normale |
| k > 1 | **Supercritico** | La potenza cresce (in modo controllato durante gli avviamenti) |

La **reattività** ρ = (k − 1)/k misura quanto ci si allontana dalla criticità.

**Il dettaglio che rende controllabile un reattore: i neutroni ritardati.** Circa lo 0,65% dei neutroni dell'U-235 (meno per il plutonio) non nasce subito, ma secondi o decine di secondi dopo, dal decadimento di alcuni prodotti di fissione. Senza di loro il tempo tra una generazione e l'altra sarebbe dell'ordine dei microsecondi e nessun sistema meccanico potrebbe controllare la potenza. Con loro la risposta si misura in secondi. Finché la reattività resta sotto la frazione dei ritardati (β), il reattore è "critico sui ritardati" e si governa con calma. La regola d'oro della progettazione neutronica è non superare mai β, cioè non entrare nella zona "pronto-critica". A Chernobyl la si superò.

### 20.3 Il ciclo di vita di un neutrone

1. **Nascita** da una fissione: neutrone **veloce** (~2 MeV, circa 20.000 km/s).
2. **Moderazione** (nei reattori termici): urti con nuclei leggeri lo rallentano fino a energie "termiche" (~0,025 eV, circa 2 km/s). Il paragone del biliardo usato dall'Avvocato dell'Atomo è efficace: una palla che urta un'altra palla di massa simile perde molta energia, mentre una che urta un muro rimbalza intatta. Per questo il miglior moderatore è l'idrogeno.
3. **Destino finale**, uno tra:
   - fissione (bene);
   - cattura nell'U-238, che porta al plutonio-239 (utile: è combustibile "nato" nel reattore);
   - cattura parassita nel moderatore, nella struttura, nei prodotti di fissione (perdita);
   - assorbimento nelle barre di controllo o nel boro disciolto (controllo);
   - fuga dal nocciolo (perdita, ridotta dai riflettori).

### 20.4 Moderatori: chiarire un equivoco frequente

Il moderatore **non** rallenta la reazione: **rallenta i neutroni** e così rende **più probabili** le fissioni dell'U-235. A rallentare o fermare la reazione sono gli **assorbitori** (boro, cadmio, afnio, argento-indio-cadmio, gadolinio).

| Moderatore | Pro | Contro | Reattori |
|---|---|---|---|
| Acqua leggera (H₂O) | Ottimo rallentamento, economica, fa anche da refrigerante | Cattura un po' di neutroni, quindi serve uranio arricchito | PWR, BWR |
| Acqua pesante (D₂O) | Cattura quasi nulla, quindi basta uranio naturale | Costosa da produrre, nocciolo più grande, trizio | CANDU, PHWR |
| Grafite (C) | Solida, regge alte temperature | Modera meno, nocciolo grande, grafite irraggiata da smaltire | Magnox (Latina), AGR, RBMK, HTGR |
| Berillio | Buon moderatore e riflettore | Tossico e costoso | Reattori di ricerca |
| Nessuno | Neutroni veloci: autofertilizzazione e bruciatura degli attinidi | Serve combustibile più arricchito (circa 15–20%) | SFR, LFR, GFR |

### 20.5 Come si controlla la potenza

- **Barre di controllo**: inserite dall'alto nei PWR (cadono per gravità in caso di SCRAM), dal basso nei BWR (perché la parte alta del nocciolo contiene vapore e lì le reazioni sono meno intense). A Caorso le barre avevano sezione a croce e si inserivano tra quattro elementi di combustibile.
- **Boro disciolto (acido borico)** nel primario dei PWR: compensa lentamente il consumo di combustibile durante il ciclo e permette manovre di potenza molto ampie. Nel video su Caorso si citano variazioni fino al 70% in poche ore, con rampe del 5% al minuto (dato da verificare sul singolo progetto).
- **Veleni bruciabili** nel combustibile (gadolinio, boro): si consumano nel ciclo e appiattiscono la reattività.
- **Ricircolo** nei BWR: più portata significa meno vapore nel nocciolo, quindi più moderazione e più potenza.
- **SCRAM**: inserimento rapido di tutte le barre (in pochi secondi). Oggi ogni reattore si spegne automaticamente se un parametro esce dai limiti. Quello che distingue un progetto più sicuro è la capacità di **raffreddarsi da solo dopo lo spegnimento**.

### 20.6 Coefficienti di reattività: la sicurezza intrinseca

Un buon reattore "si frena da solo" quando si scalda:
- **coefficiente Doppler** (combustibile): più temperatura significa più catture nell'U-238, quindi meno reattività. È sempre negativo e immediato;
- **coefficiente del moderatore / di vuoto**: nei reattori ad acqua leggera, se l'acqua si scalda o bolle, modera meno e la potenza cala. Negli RBMK di Chernobyl era **positivo**: più vapore significava più potenza. Questa è la radice fisica dell'incidente.

### 20.7 Il calore che resta: il calore di decadimento

Spento il reattore, i prodotti di fissione continuano a decadere e producono calore: circa **6–7% della potenza nominale subito dopo lo spegnimento**, circa **1% dopo qualche ora** e circa **0,5% dopo un giorno** (ordini di grandezza; curva standard ANS-5.1). Per un reattore da 3.000 MW termici, l'1% sono ancora 30 MW da smaltire. **Fukushima è stato un incidente di calore di decadimento**, non di reazione a catena: i reattori si erano spenti correttamente, ma senza energia elettrica non si poteva più raffreddarli. Per questo i progetti III+ e gli SMR puntano sul raffreddamento passivo (circolazione naturale, gravità, grandi riserve d'acqua) per 72 ore e oltre senza intervento.

### 20.8 Il combustibile nel tempo: burn-up, xeno, plutonio

- **Burn-up** (bruciamento): energia estratta per tonnellata di metallo pesante. Per i LWR moderni è tipicamente 45–60 GWd/tHM. Un elemento resta nel reattore 3–6 anni, con ricariche parziali ogni 12–24 mesi.
- **Xeno-135**: prodotto di fissione che assorbe moltissimi neutroni. Dopo una riduzione di potenza si accumula ("buco dello xeno") e può impedire per alcune ore il riavvio. La sua cattiva gestione è un altro fattore di Chernobyl.
- **Plutonio prodotto in situ**: a fine vita una parte significativa dell'energia viene dalla fissione del Pu-239 nato dall'U-238.
- **Composizione del combustibile esaurito** (LWR, ordine di grandezza): circa 93–95% uranio, circa 1% plutonio, circa 4–5% prodotti di fissione, circa 0,1–0,2% attinidi minori.

### 20.9 Temperature e pressioni tipiche

| Tipo | Pressione primario | Temperatura uscita refrigerante | Rendimento elettrico |
|---|---|---|---|
| PWR | ~155 bar | ~320–330 °C | ~33–37% |
| BWR | ~70 bar | ~285 °C | ~33–34% |
| PHWR (CANDU) | ~100 bar | ~310 °C | ~30–32% |
| HTGR | ~40–70 bar (elio) | ~700–950 °C | ~40–45% |
| SFR | ~1 bar | ~500–550 °C | ~40% |
| LFR | ~1 bar | ~480–550 °C | ~40–42% |
| MSR | ~1 bar | ~650–700 °C | ~40–45% |

🟡 Valori indicativi da letteratura tecnica generale; variano per progetto.

---

### 20.10 Il corso dell'ing. Marco de Pietra: fisica, cinetica e termoidraulica del reattore

> **Fonte.** I paragrafi da 20.10 a 20.23 sono la sintesi ragionata di tre lezioni in diretta sul canale "L'Avvocato dell'Atomo", tenute dall'**ing. Marco de Pietra**, ex operatore della centrale Enel di Trino ed esperto di radioprotezione (circa 6 ore e 20 minuti in tutto):
> 1. [La fisica del reattore](https://www.youtube.com/watch?v=_t4bgOHFnRE) (2 h 05)
> 2. [La cinetica del reattore nucleare](https://www.youtube.com/watch?v=wcsAhPQqXOQ) (2 h 04)
> 3. [La termoidraulica del reattore](https://www.youtube.com/watch?v=WuJe-vtroAA) (2 h 16)
>
> Il testo è stato ricavato dai sottotitoli automatici. Formule e numeri sono stati ricontrollati: dove il parlato o la trascrizione contenevano errori evidenti, la correzione è segnalata con ✏️. Lo stesso docente avverte che le slide possono contenere imprecisioni e invita a segnalarle. Gli esercizi sono ripresi dalle sue slide (calcolati da lui in Excel) e qui rifatti per verifica.
>
> 🎬 Il **laboratorio di cinetica** nella pagina interattiva permette di sperimentare il periodo del reattore, il transitorio dello xeno e il calore residuo con queste stesse formule.

#### 20.10.1 Il percorso logico del corso

| Lezione | Domanda a cui risponde | Concetti chiave |
|---|---|---|
| Fisica | Perché un nocciolo può essere critico? | Radioattività, sezioni d'urto, densità atomiche, diffusione, moderazione |
| Cinetica | Come evolve la potenza nel tempo e come la si controlla? | Fattore k, buckling, massa critica, periodo, reattività, neutroni ritardati, coefficienti di reattività |
| Termoidraulica | Come si porta via il calore senza danneggiare il combustibile? | Veleni neutronici, margine di spegnimento, calore residuo, fattori di picco, DNB, incidenti di riferimento, temperatura della pastiglia |

### 20.11 Radioprotezione: unità di misura e rischio

**Le grandezze da non confondere:**

| Grandezza | Unità SI | Cosa misura |
|---|---|---|
| Attività | **becquerel (Bq)** = 1 decadimento al secondo | Quanta sostanza radioattiva decade |
| Esposizione | coulomb/kg (di aria) | Ionizzazione dell'aria, cioè quello che misurano molti strumenti |
| Dose assorbita | **gray (Gy)** = 1 J/kg | Energia ceduta alla materia |
| Dose equivalente / efficace | **sievert (Sv)** = J/kg pesato | Effetto biologico, con fattori di peso per il tipo di radiazione (w_R) e per il tessuto (w_T) |

Gray e sievert hanno la stessa dimensione fisica, ma numeri diversi per via dei fattori di peso. È lo stesso errore concettuale che il docente rimprovera ai giornalisti quando scrivono "kW/h" o usano i kW (potenza) per l'energia (kWh).

**Le radiazioni:**
- **Alfa**: nucleo di elio, massiccio e con carica doppia. Viene fermata da un foglio di carta, ma è pericolosa se inalata o ingerita.
- **Beta**: elettrone (o positrone) emesso dal nucleo. Viene fermata da un foglio di alluminio.
- **Gamma**: radiazione elettromagnetica. Servono materiali densi o grandi spessori.
- **Neutroni**: neutri, quindi penetranti. Si rallentano con l'idrogeno (acqua, calcestruzzo, polietilene) e si catturano con il boro. Il legame con il §21.6 è diretto.

**Decadimento**: N(t) = N₀ · e^(−λt); attività A = λ·N. La carta dei nuclidi mostra la "valle di stabilità": oltre il piombo (Z = 82) non esistono nuclidi stabili. Le quattro famiglie radioattive naturali (torio, nettunio, uranio-238, uranio-235) finiscono tutte nel piombo.

**Il dibattito sul modello lineare senza soglia (LNT).** L'ICRP 60 (1990) adotta un rischio di tumore fatale di circa il **5% per sievert**, proporzionale alla dose e senza soglia. Il modello deriva soprattutto da Hiroshima e Nagasaki, cioè da dosi alte ricevute in tempi brevi. Il docente sottolinea che alle basse dosi il modello **non è verificabile**: la dimensione del campione necessario cresce come l'inverso del quadrato della dose, quindi servono migliaia di persone a 100 mSv, milioni a 10 mSv, miliardi a 1 mSv, e un numero impossibile ai microsievert/anno della vicinanza a una centrale. Cita l'ordine esecutivo USA del 23 maggio 2025, che critica l'uso dell'LNT nella regolazione e fissa l'obiettivo di 400 GW nucleari in 25 anni.

⚠️ **Nota della redazione**: l'LNT resta il riferimento di ICRP, UNSCEAR e normativa europea (Direttiva 2013/59/Euratom, recepita in Italia con il D.Lgs. 101/2020) come **modello prudenziale per la protezione**. Non è una legge biologica dimostrata. Il dibattito scientifico è reale, ma le norme in vigore in Europa non sono cambiate.

**Numeri sugli incidenti citati** (fonte indicata dal docente: rapporti UNSCEAR):
- **Chernobyl**: 2 morti immediati (più un infarto), 28 soccorritori morti per sindrome acuta da radiazione nei mesi successivi, altri decessi negli anni seguenti. Il calcolo LNT sui circa 600.000 liquidatori (circa 100 mSv medi × 5%/Sv) dà circa 3.000 morti teorici: è da qui che nascono le stime "statistiche".
- **Fukushima**: circa 20.000 morti per lo tsunami, contro un decesso per tumore riconosciuto a un lavoratore della centrale. ✏️ Precisazione emersa in diretta: i noccioli fusi sono tre. Le esplosioni sono state **chimiche** (idrogeno), non nucleari, e quella dell'edificio dell'unità 4 è stata causata da idrogeno proveniente dall'unità 3.

### 20.12 Sezioni d'urto e densità atomiche

**Sezione d'urto microscopica σ**: l'"area efficace" che un nucleo presenta a un neutrone per una data reazione. Si misura in **barn** (1 b = 10⁻²⁴ cm²). Il nome viene dall'espressione inglese *as big as a barn*, "grande come un granaio": l'aneddoto racconta che i fisici del Progetto Manhattan furono sorpresi da quanto fosse grande per l'uranio.

**Densità atomica**: N = ρ · N_A / M [atomi/cm³].
**Sezione macroscopica**: Σ = N · σ [cm⁻¹], la probabilità di interazione per unità di percorso. **Libero cammino medio**: λ = 1/Σ.

**Valori indicativi per neutroni termici** (0,025 eV, 2.200 m/s):

| Nuclide | Reazione | σ (barn) | Ruolo |
|---|---|---|---|
| U-235 | fissione | ~583 | Combustibile |
| U-235 | cattura (→ U-236) | ~99 | Origine degli attinidi minori |
| U-235 | scattering | ~10 | — |
| U-235 (neutroni veloci) | fissione | ~1 | Per questo i reattori veloci richiedono più arricchimento |
| B-10 | assorbimento | ~3.840 | Barre (B₄C) e acido borico |
| Gd-155 / Gd-157 | assorbimento | ~61.000 / ~255.000 | Veleni bruciabili nel combustibile |
| Sm-149 | assorbimento | ~42.000 | Veleno da prodotto di fissione |
| Xe-135 | assorbimento | ~2,6–3 milioni | Il veleno più importante |

Dal rapporto tra cattura e fissione dell'U-235 si ricava che circa l'**82–85%** degli assorbimenti produce una fissione. È il numero usato da Romano nel video sui rifiuti (§24.3.3).

**Esercizio 1 — barra di controllo in carburo di boro (B₄C)**
- ρ(B₄C) ≈ 2,52 g/cm³; M = 4 × 10,8 + 12 ≈ 55 g/mol.
- Molecole: 2,52 × 6,022·10²³ / 55 ≈ **2,75·10²² molecole/cm³**.
- Boro: × 4 ≈ 1,1·10²³ atomi/cm³, di cui B-10 (~20%) ≈ **2,2·10²²**, B-11 ≈ 8,8·10²². Carbonio ≈ 2,75·10²².
- ✏️ Nella trascrizione compaiono "12,52 g/cm³" e "11·10²²": la densità corretta del B₄C è circa 2,52 g/cm³ e i risultati del docente sono coerenti con questo valore.

**Esercizio 2 — pastiglia di UO₂ arricchita al 4%**
- ρ(UO₂) ≈ 10,5 g/cm³; M ≈ 270 g/mol.
- Molecole di UO₂: 10,5 × 6,022·10²³ / 270 ≈ **2,34·10²²/cm³**, quindi uranio 2,34·10²² e ossigeno 4,68·10²² atomi/cm³.
- U-235: circa il 4% degli atomi di uranio ≈ **9,5·10²⁰ ≈ 10²¹ atomi/cm³**.
- Il commento di Romano in diretta: quando si leggono notizie su "600 milioni di neutroni" prodotti in un esperimento di fusione, il numero va confrontato con questi ordini di grandezza (numero di Avogadro), lontanissimi da quelli di un reattore di potenza.

### 20.13 Diffusione e moderazione

**Dal trasporto alla diffusione.** Il flusso neutronico dipende da sette variabili: posizione (3), energia (1), direzione (2) e tempo (1). L'equazione del trasporto si risolve solo numericamente. Per i calcoli "a mano" si usa l'**approssimazione di diffusione** (analoga alla legge di Fick per i gas): J = −D ∇φ, con:
- coefficiente di diffusione **D = 1 / (3 Σ_tr)**;
- sezione di trasporto **Σ_tr = Σ_a + Σ_s (1 − μ̄)**;
- coseno medio dell'angolo di scattering **μ̄ = 2/(3A)**;
- lunghezza di diffusione **L = √(D/Σ_a)**.

**Rallentamento negli urti elastici** (la "fisica del biliardo"):
- parametro d'urto **α = [(A − 1)/(A + 1)]²**: dopo un urto l'energia è compresa tra αE ed E;
- decremento medio logaritmico (letargia) **ξ ≈ 2/(A + 2/3)** per A > 10. Indica la frazione media di energia persa per urto ed è indipendente dall'energia iniziale;
- **numero medio di urti** per passare da 2 MeV a 0,025 eV: n = ln(2·10⁶ / 0,025) / ξ ≈ **18,2 / ξ**.

| Moderatore | A | ξ | Urti per termalizzare | Rapporto di moderazione ξΣ_s/Σ_a |
|---|---|---|---|---|
| Idrogeno (H₂O) | 1 | 1,00 | **~18** | ~70 |
| Deuterio (D₂O) | 2 | 0,725 | **~25** | molto alto (migliaia: il valore dipende dalla purezza isotopica) |
| Berillio | 9 | 0,21 | ~86 | ~150 |
| Carbonio (grafite) | 12 | 0,158 | **~115** | ~170–200 |
| Piombo | 208 | ~0,01 | ~1.800 | — (il neutrone resta veloce) |

🟡 Valori ξ e numero di urti calcolati dalle formule; rapporti di moderazione da letteratura didattica, che il docente cita con ordini di grandezza simili (acqua circa 72, acqua pesante circa 12.000, grafite oltre il doppio dell'acqua).

**Cosa significa per il progetto:**
- **Acqua leggera**: modera in pochi urti, quindi il **nocciolo è compatto**. Però l'idrogeno cattura neutroni, e serve uranio arricchito.
- **Acqua pesante**: cattura quasi nulla, quindi si può usare **uranio naturale**. Ma rallenta peggio, e la calandria dei CANDU è grande.
- **Grafite**: servono molti urti, quindi noccioli grandi (Latina, RBMK, AGR).
- **Piombo o sodio**: il neutrone quasi non rallenta. Ecco il **reattore veloce**.
- Sotto circa 1 eV il neutrone "vede" la molecola d'acqua intera e non il singolo nucleo d'idrogeno: la sezione di scattering cresce per effetto dei legami chimici.

**Esercizio 3 — grafite**
- σ_s ≈ 4,8 b, ρ = 2,2 g/cm³, quindi N ≈ 1,1·10²³ atomi/cm³ e Σ_s ≈ 0,53 cm⁻¹ (un urto ogni ~2 cm circa).
- μ̄ = 2/(3·12) ≈ 0,056 (✏️ in diretta viene detto "0,55": il valore corretto è 0,056).
- D = 1/[3 · 0,53 · (1 − 0,056)] ≈ **0,67 cm**; cammino libero medio di trasporto λ_tr = 3D ≈ **2 cm**.

**Breve storia**: il neutrone fu scoperto da **James Chadwick nel 1932** bombardando berillio con particelle alfa del polonio. I neutroni emessi venivano rallentati nella paraffina, che espelleva protoni rilevabili.

**Spettro dei neutroni di fissione**: energia media circa 2 MeV, valore più probabile circa 0,7 MeV. L'U-238 ha **picchi di risonanza** tra circa 10 e 300 eV, dove cattura i neutroni in rallentamento. È il fattore p della formula dei quattro fattori.

### 20.14 Quando un nocciolo è critico

**Formula dei quattro fattori** (reattore infinito):

**k∞ = η · ε · p · f**

| Fattore | Nome | Significato |
|---|---|---|
| η | fattore di riproduzione | Neutroni prodotti per neutrone assorbito nel combustibile |
| ε | fissione veloce | Contributo delle fissioni dell'U-238 con neutroni veloci (>1) |
| p | probabilità di sfuggire alle risonanze | Neutroni che superano le catture dell'U-238 durante il rallentamento (<1) |
| f | utilizzazione termica | Frazione dei neutroni termici assorbita dal combustibile e non da moderatore e strutture (<1) |

**Reattore reale (finito): formula dei sei fattori**

**k_eff = k∞ · P_NL,veloce · P_NL,termica**

con P_NL,veloce ≈ 1/(1 + τB²) e P_NL,termica ≈ 1/(1 + L²B²). Combinandole, P_NL ≈ 1/(1 + M²B²), dove:
- **τ = età di Fermi** (cm²): √τ è la distanza media percorsa durante il rallentamento;
- **L²** è l'area di diffusione da neutrone termico;
- **M² = τ + L²** è l'area di migrazione. Per Pitagora, √M è la distanza media tra il punto in cui il neutrone nasce e quello in cui viene assorbito.

**Buckling geometrico B²**: descrive forma e dimensioni del nocciolo. Per un **cilindro** (forma usuale di PWR e BWR):

**B² = [π/(H + 2δ)]² + [2,405/(R + δ)]²**

Il flusso ha forma a **coseno** in senso assiale e di **funzione di Bessel J₀** in senso radiale. Lo si calcola fino a un "contorno estrapolato" oltre il bordo fisico, a una distanza δ ≈ 0,71 λ_tr. I **riflettori** rimandano i neutroni verso l'interno e appiattiscono il flusso.

**Perché i noccioli sono cilindrici**: la sfera ha le minori fughe a parità di volume, ma è difficile da costruire. Il cilindro è il miglior compromesso ingegneristico, realizzato accostando elementi di combustibile a sezione quadrata (17×17 nei PWR moderni). La pila CP-1 di Fermi, nel 1942, approssimava una forma sferoidale con mattoni di grafite.

**Esercizio 4 — massa critica di una sfera di uranio al 93%** (reattore veloce, senza moderatore e senza riflettore)
- ρ = 19 g/cm³; dai parametri nucleari si ottiene k∞ ≈ 2,2, D ≈ 1 cm, L ≈ 3,7 cm.
- Dalla condizione k_eff = 1 si ricavano il buckling, un raggio estrapolato di circa 10,5 cm e quindi un **raggio critico di circa 8,6 cm**.
- Volume ≈ 2.660 cm³, quindi **massa critica ≈ 50 kg**, contro un valore sperimentale di circa 49 kg citato dal docente. La teoria della diffusione a un gruppo dà già l'ordine di grandezza giusto.
- ✏️ Precisazione: "weapons grade" indica convenzionalmente un arricchimento di circa il 90% o più, e l'uranio altamente arricchito (HEU) parte dal 20%. In diretta si cita l'80%.

**Gli incidenti di criticità del "demon core"** (Los Alamos, nocciolo di plutonio): agosto 1945, con un mattone riflettore in carburo di tungsteno caduto sulla sfera, e maggio 1946, con una semisfera di berillio sostenuta da un cacciavite che scivolò. Entrambi gli operatori morirono. Da allora gli esperimenti critici si fanno con macchine telecomandate.

**Perché un reattore non può esplodere come una bomba.** Con il modello del docente, un sistema a **neutroni veloci** diventa critico solo sopra circa il 50% di arricchimento, mentre i reattori commerciali lavorano tra il 3 e il 5%. Un sistema **termico** è critico anche a basso arricchimento, persino con uranio naturale nei CANDU, ma in quel caso la reazione è "lenta", dominata dalla moderazione. Romano aggiunge un argomento decisivo: in una bomba un involucro (*tamper*) tiene il materiale compresso, mentre in un reattore il riscaldamento **dilata** il combustibile e lo riporta subito sotto la criticità. Un incidente di criticità produce un lampo (come a Tokaimura nel 1999), non un'esplosione nucleare.

### 20.15 Cinetica: come cambia la potenza nel tempo

**Periodo del reattore**: n(t) = n₀ · e^(t/T), con **T = ℓ*/Δk**, dove ℓ* è il tempo medio di generazione dei neutroni, che tiene conto dei ritardati.
- **Tempo di raddoppio** = T · ln 2 ≈ 0,69 T.
- **SUR** (*start-up rate*, decadi al minuto, l'indicatore sui banchi di comando) = **26 / T** (T in secondi). Un valore di SUR troppo alto fa scattare lo SCRAM ("scatto", nel gergo degli operatori di Trino).

**Reattività** ρ = (k − 1)/k, in pcm (1 pcm = 10⁻⁵), %Δk/k o **dollari**. Un dollaro = β, la frazione dei neutroni ritardati: circa 0,65% per l'U-235, cioè circa **650 pcm** (✏️ in diretta si dice "6,5%": il valore corretto è 0,65%). La regola d'oro è non avvicinarsi mai a un dollaro: le manovre si fanno "a centesimi". Oltre si entra nella zona **pronto-critica**, dove la potenza cresce con i tempi dei soli neutroni pronti.

**Esercizio 5 — estrazione di barre in un PWR**
- Inserimento di **+50 pcm** (Δk = 0,0005), ℓ* ≈ 0,1 s.
- T = 0,1 / 0,0005 = **200 s**; raddoppio ≈ **140 s**; SUR = 26/200 ≈ **0,13 decadi/min**.
- Con i coefficienti di reattività negativi (§20.17) la potenza non cresce all'infinito: si stabilizza a un nuovo livello.
- ✏️ Nella trascrizione compare "k = 1,005": con 50 pcm il valore corretto è 1,0005. Il risultato di 200 s è corretto.

**Equazione inhour** (forme approssimate):
- periodi lunghi (piccole reattività): **T ≈ (β − ρ) / (λ_eff · ρ)**;
- vicino al pronto-critico: **T ≈ ℓ_p / (ρ − β)**, con tempi brevissimi. È la situazione da evitare sempre.

### 20.16 L'avviamento: dal reattore sottocritico alla criticità

**Moltiplicazione sottocritica**: con una sorgente S, un nocciolo sottocritico porta la popolazione di neutroni a **S · M**, con **M = 1/(1 − k)**.
- k = 0,6: M = 2,5, quindi 100 n/s diventano 250.
- k = 0,9: M = 10, quindi 1.000 (equilibrio in circa 50 generazioni, circa 5 s).

**Sorgenti di neutroni**: servono a far sì che gli strumenti "vedano" il nocciolo anche quando è spento.
- **Primarie** (primo ciclo): polonio-berillio o radio-berillio. Le particelle alfa liberano neutroni dal Be-9. Romano ricorda anche il **californio-252** a fissione spontanea.
- **Secondarie**: antimonio-berillio. L'antimonio, attivato durante l'esercizio, emette gamma che liberano neutroni dal berillio, quindi funziona solo dopo un ciclo.

**Il metodo 1/M** (attribuito a Fermi), come lo si faceva a Trino:
1. Si estraggono i banchi di spegnimento (*shutdown*) e si diluisce il boro alla concentrazione calcolata dall'ingegneria del nocciolo.
2. Si estrae a passi il banco di controllo e si registrano i conteggi dei rivelatori esterni.
3. Si riporta su carta millimetrata 1/M (conteggio iniziale diviso conteggio attuale) in funzione della posizione delle barre. L'andamento è quasi una retta.
4. Si **estrapola** la retta a zero: è la posizione prevista di criticità (nell'esempio, il passo ~165). Serve a verificare la previsione del *nuclear design*.

### 20.17 Coefficienti di reattività: il reattore che si frena da solo

| Coefficiente | Segno richiesto | Ordine di grandezza | Note |
|---|---|---|---|
| **Moderatore** (α_M) | Negativo | Decine di pcm/°C | Si progetta il reticolo **sottomoderato**: se l'acqua si scalda e si dilata, la reattività cala. Un reticolo sovramoderato darebbe una controreazione positiva |
| **Doppler** (combustibile) | Sempre negativo | −2/−5 pcm/°C | I picchi di risonanza dell'U-238 si "allargano" con la temperatura. Sui ~1.500 °C di escursione della pastiglia valgono 3.000–7.500 pcm. È immediato |
| **Pressione** | Positivo (piccolo nei PWR) | — | Più pressione significa meno bolle e più moderazione |
| **Vuoto** | Deve essere negativo | Rilevante nei BWR | Negli RBMK era positivo: la causa fisica di Chernobyl |
| **Boro disciolto** | Fortemente negativo | pcm per ppm | Alto a inizio ciclo, quasi zero a fine ciclo |
| **Potenza** | Negativo | — | Riassume tutti i precedenti: curve nel *nuclear design* |

Anche nei PWR, sulla superficie delle guaine si forma una **ebollizione nucleata sottoraffreddata**: bollicine che si staccano e collassano nell'acqua più fredda, portando via molto calore.

### 20.18 Veleni neutronici: xeno e samario

**Evoluzione del combustibile**: con il burn-up (MWd/kgU) l'U-235 cala, il **Pu-239** cresce fino a un asintoto, e aumentano Pu-240 e Pu-241. Per questo i reattori "plutonigeni" militari scaricano il combustibile a burn-up bassissimo, quando il plutonio è quasi tutto Pu-239. La resa di fissione è **bimodale**: i frammenti hanno masse di circa 1/3 e 2/3, e le curve di U-235 e Pu-239 sono simili.

**Samario-149** (σ ≈ 42.000 b):
- nasce soprattutto dal decadimento Nd-149 → Pm-149 → Sm-149 (Pm-149 ha un'emivita di circa 53 h), con resa di circa 1,1%;
- arriva all'equilibrio in circa **20 giorni** e vale circa **600 pcm**;
- è stabile: dopo lo spegnimento cresce (perché il Pm continua a decadere) e resta lì finché il reattore non riparte e lo "brucia".

**Xeno-135** (σ ≈ 2,6–3 milioni di b), il più importante:
- resa totale circa **6,5%**: in gran parte via Te-135 → **I-135** (emivita ~6,6 h) → **Xe-135** (emivita ~9,1 h), più circa 0,25% diretto;
- all'equilibrio (circa **50 ore**) vale alcune migliaia di pcm. Nell'esempio del docente circa 2.500–3.000 pcm, e il valore dipende dalla potenza;
- **dopo lo spegnimento** lo iodio continua a produrre xeno, ma non c'è più flusso a bruciarlo. Lo xeno sale a un **picco dopo 6–10 ore** (nell'esempio circa +2.000 pcm), poi cala e dopo circa 20 ore scende sotto il valore di equilibrio;
- **l'aneddoto di Yankee Rowe** (USA), la centrale da cui deriva il progetto di Trino: dopo un blocco, se il riavvio tardava qualche ora gli operatori non riuscivano a tornare critici. Il capo centrale, arrivato ore dopo, ci riusciva senza problemi. Era il "buco dello xeno", allora non ancora compreso;
- **oscillazioni spaziali**: xeno e flusso sono accoppiati, e muovere troppo le barre può innescare oscillazioni locali di potenza. Per questo esistono limiti alla velocità di movimento delle barre. A Trino c'era un sistema elettromeccanico di interblocco dietro il banco di comando "a ferro di cavallo";
- **Chernobyl**: l'avvelenamento da xeno dopo una riduzione di potenza spinse gli operatori a estrarre troppe barre, in violazione delle procedure, su un reattore con coefficiente di vuoto positivo e senza edificio di contenimento.

### 20.19 Barre di controllo e margine di spegnimento

- Le barre sono divise in **banchi di spegnimento** (estratti per primi, completamente, e pronti a cadere in circa 1–1,5 s) e **banchi di controllo** (per regolare la potenza).
- **Margine di spegnimento ≥ 3%** (3.000 pcm, cioè k ≤ 0,97) **anche con la barra più efficace bloccata fuori** (criterio della *stuck rod*).
- Al margine si aggiunge il **difetto di potenza** (Doppler più moderatore, circa 2.500–3.000 pcm tra potenza zero e piena): le barre devono quindi valere complessivamente **oltre 6.000 pcm**.
- **Trino** fu la prima centrale al mondo a usare il **controllo chimico** (boro disciolto). Con meno barre inserite il flusso era più piatto, e la potenza salì dai circa 600 MW termici di progetto a quasi 900 (circa 270 MWe). Le barre di Trino erano a croce, in lega argento-indio-cadmio, e le guaine del combustibile erano in acciaio inossidabile, non in zirconio.

### 20.20 Dopo lo spegnimento: il calore residuo

Allo SCRAM il flusso neutronico crolla, ma i prodotti di fissione continuano a decadere (beta e gamma; l'energia dei neutrini si perde comunque).

| Tempo dopo lo SCRAM | Potenza residua in un reattore da 3.000 MWt (valori della lezione) | Formula di Way-Wigner, 1 anno di esercizio (calcolo della redazione) |
|---|---|---|
| 0 s | ~200 MW (~7%) | — |
| 1 s | ~170 MW | ~180 MW |
| 10 s | ~150 MW | ~110 MW |
| 1 minuto | ~100 MW | ~76 MW |
| 1 ora | — | ~30 MW |
| 1 giorno | ~15 MW | ~13 MW |
| 1 mese | ~6 MW | ~4 MW |

Formula di Way-Wigner: P/P₀ ≈ 0,0622 · [t^−0,2 − (t + T₀)^−0,2], con t e T₀ (durata dell'esercizio) in secondi. È un'approssimazione da ±30–50%: per il progetto si usano le curve ANS-5.1.

**Le soluzioni progettuali:**
- **Trino**: due delle quattro pompe primarie erano alimentate da un piccolo alternatore calettato sul gruppo turbo-alternatore. In caso di perdita della rete esterna (**LOOP**), l'inerzia della macchina in rallentamento manteneva la circolazione per le decine di secondi necessarie all'avvio dei diesel di emergenza.
- **AP1000**: un grande serbatoio d'acqua sul tetto del contenimento permette il raffreddamento **passivo**, per gravità e circolazione naturale, senza pompe.
- **Fukushima** è la dimostrazione al contrario: perdita della rete, diesel allagati dallo tsunami, nessuna circolazione. Il combustibile si è scaldato, lo zirconio delle guaine ha reagito con il vapore producendo idrogeno, gli sfiati hanno rilasciato l'idrogeno negli edifici e ci sono state le esplosioni.

### 20.21 Termoidraulica: portare via il calore senza danneggiare il combustibile

#### 20.21.1 Distribuzione di temperatura lungo il nocciolo

L'acqua entra dal basso a circa 280 °C e si scalda salendo. Con un flusso a coseno, la temperatura massima della **guaina** si raggiunge a circa 2/3 dell'altezza e quella del **combustibile** poco sopra la metà. Le condizioni non sono mai uniformi.

#### 20.21.2 Fattori di picco

- **F_Q** (*canale caldo*) = F_R · F_Z · fattore ingegneristico. Limita il punto più caldo in modo che, anche nel peggior incidente di perdita del refrigerante, la guaina non superi **1.204 °C (2.200 °F)**. Oltre questo valore la reazione zirconio-acqua accelera. È il criterio della norma USA 10 CFR 50.46.
- **F_ΔH**: garantisce che nessun canale si allontani dalle condizioni di ebollizione nucleata.

Curiosità del docente: molti limiti "strani" in gradi Celsius sono numeri tondi americani in Fahrenheit, come 1.204 °C = 2.200 °F e 28 °C/h = 50 °F/h.

#### 20.21.3 La crisi termica: DNB e dryout

- **Ebollizione nucleata**: bollicine piccolissime si staccano dalla guaina e collassano nell'acqua sottoraffreddata. È uno scambio termico molto efficiente.
- **DNB** (*departure from nucleate boiling*, PWR): le bolle si uniscono in un film di vapore che isola la guaina. Il coefficiente di scambio crolla di circa due ordini di grandezza. Siccome il calore generato è "imposto" dalla fissione, la temperatura di parete schizza in alto e la guaina può rompersi. Si innescano anche instabilità idrauliche.
- **Dryout** (BWR): nel flusso anulare il velo d'acqua sulla guaina si asciuga del tutto.
- Il progetto termoidraulico impone che queste crisi non si verifichino in nessun punto del nocciolo, con margini calcolati sui fattori di picco.

#### 20.21.4 Gli incidenti di riferimento di un PWR

| Sigla | Evento | Effetto |
|---|---|---|
| **LOCA** (*large/small break*) | Rottura di una tubazione del circuito primario | Perdita del refrigerante |
| **SLB** (*steam line break*) | Rottura di una linea vapore del secondario | Raffreddamento eccessivo del primario, quindi **reattività positiva** |
| **SGTR** | Rottura di un tubo del generatore di vapore | Il primario contamina il secondario, cioè vapore e turbina |
| **LOOP** | Perdita dell'alimentazione elettrica esterna | Dipendenza da diesel o sistemi passivi |

#### 20.21.5 Esercizio 6 — temperatura al centro della pastiglia (dati AP1000)

**Dati**: 3.400 MWt; 157 elementi da 264 barrette (griglia 17×17 = 289 posizioni, meno i tubi guida per le barre di controllo e la strumentazione); circa il 97% della potenza si genera nel combustibile (il resto nell'acqua, per assorbimento dei gamma); F_ΔH = 1,65.

| Grandezza | Risultato |
|---|---|
| Volume di UO₂ | ~9–10 m³ |
| Potenza volumica media q‴ | ~350 W/cm³ |
| Superficie di scambio totale | >5.000 m² |
| Flusso termico medio q″ | ~60 W/cm² |
| Potenza lineare media q′ | ~187 W/cm (18,7 kW/m) |
| Potenza lineare massima (× 1,65) | **~309 W/cm** |
| Temperatura esterna guaina | ~300 °C |
| Temperatura interna guaina | ~327 °C |
| Superficie della pastiglia | **~600 °C** (il salto più grande è nel sottile gioco tra pastiglia e guaina, riempito di elio) |
| **Centro della pastiglia** | **~1.600 °C**; oltre 1.800 °C con conducibilità del combustibile al limite basso |

**Perché il centro è così caldo**: l'UO₂ è una **ceramica**, un cattivo conduttore. Per far uscire il calore serve un forte gradiente, e il profilo di temperatura è parabolico.

**Cosa succede se si perde di colpo il raffreddamento** (stima di larga massima del docente): la temperatura si ridistribuisce senza scambio con l'esterno (*ridistribuzione adiabatica*) e la guaina tende verso la media tra centro e superficie della pastiglia, cioè circa 1.100 °C nel caso medio. Nel caso di bassa conducibilità ci si avvicina o si superano i **1.204 °C**. È esattamente il ragionamento con cui si fissano i limiti di F_Q e F_ΔH.

### 20.22 La sala manovra e l'esercizio: testimonianze da Trino

- **Due operatori** in turno, uno al reattore e uno al ciclo convenzionale (turbina), più un capoturno e un caposala. Gli operatori Enel facevano **un anno di scuola** (fisica del reattore, fisica nucleare, termoidraulica) a Piacenza.
- **Parallelo con la rete**: con il **sincronoscopio** si confrontano tensione, frequenza (50 Hz) e fase dell'alternatore con quelle della rete. L'interruttore va chiuso con l'alternatore leggermente più veloce, in modo che prenda subito qualche MW. Questo evita l'intervento della protezione di "antimotorizzazione", cioè l'alternatore trascinato dalla rete come un motore.
- **Presa di carico**: aprire le valvole della turbina richiede più vapore e raffredda il primario. L'operatore al reattore deve estrarre le barre per mantenere la temperatura media: i due "cantano in coro".
- **Rampa termica del vessel**: circa **28 °C/h** (50 °F/h) per non creare tensioni termiche nelle pareti spesse circa 30 cm.
- **Il filmato del 1992** (ultimo scarico del combustibile di Trino), commentato nella terza lezione:
  - doppie porte interbloccate di tipo navale all'ingresso del contenimento e un'uscita di emergenza;
  - gru polare da circa 150 t;
  - meccanismi di comando delle barre (elettromagneti esterni al tubo in pressione che "mordono" l'asta zigrinata);
  - cavità del reattore sotto circa 10 m d'acqua;
  - elementi di combustibile con scanalature per le barre a croce;
  - carrello di trasferimento verso la piscina, controllo del peso con cella di carico;
  - pompe primarie a rotore immerso (*canned motor*);
  - filtri "a gabbia" sul fondo del contenimento per il ricircolo dopo un LOCA;
  - docce (*spray*) del contenimento per abbassare la pressione e dilavare la contaminazione;
  - piscina del combustibile esaurito con caricamento dei contenitori di trasporto (*cask*) sott'acqua;
  - **telecamere AIEA di salvaguardia** sulla piscina;
  - deposito del combustibile fresco, maneggiabile senza schermatura.
- De Pietra racconta di essere stato lui, nel 1987, ad aprire l'interruttore di macchina di Trino: "l'ultimo megawatt nucleare" della centrale. E ricorda la **luce Čerenkov** blu visibile nella piscina subito dopo lo spegnimento, scomparsa nel filmato di cinque anni dopo.

### 20.23 Per studiare: i testi consigliati nelle lezioni

- **Carlo Lombardi, *Impianti nucleari*** (Politecnico di Milano): testo universitario consigliato da Romano per la chiarezza.
- **Colin Tucker, *How to Drive a Nuclear Reactor***: divulgativo ma tecnico, consigliato da de Pietra.
- Per i dati nucleari (sezioni d'urto, rese, decadimenti): la **carta dei nuclidi** interattiva (ad esempio quella della AIEA, *Live Chart of Nuclides*) 🟡.

> **Da approfondire con le lezioni del MIT**: la teoria della diffusione a più gruppi, l'equazione del trasporto, la cinetica con sei gruppi di neutroni ritardati e la termoidraulica bifase sono il passo successivo naturale. Il corso MIT 22.01 / 22.05 / 22.06 (OpenCourseWare) copre esattamente questi temi.

---

## 21. Materiali e calcestruzzo armato: le caratteristiche richieste

> Capitolo pensato per chi progetta e costruisce. Le norme citate sono quelle in vigore nei paesi di riferimento: in Italia il quadro tecnico per i nuovi impianti verrà definito dai decreti attuativi della legge delega e dall'autorità di sicurezza.

### 21.1 Il principio: la classificazione decide il materiale

Ogni struttura, sistema e componente (SSC) riceve una **classe di sicurezza**, una **categoria sismica** e un **livello di qualità**. Da queste dipendono il codice di calcolo, i requisiti dei materiali, la tracciabilità e i controlli. Un plinto della sala macchine e la platea dell'edificio reattore possono avere lo stesso calcestruzzo "a vista", ma requisiti, prove e documentazione completamente diversi.

### 21.2 Il combustibile e le sue guaine

| Elemento | Materiale | Requisiti chiave |
|---|---|---|
| Pastiglia | UO₂ sinterizzato (o MOX) | Stabilità fino a ~2.800 °C (fusione), ritenzione dei gas di fissione |
| Guaina | Leghe di zirconio (Zircaloy-4, ZIRLO, M5) | Bassissima cattura neutronica, resistenza a corrosione e creep. Sopra ~1.200 °C reagisce con il vapore e produce idrogeno (come a Fukushima) |
| Combustibili tolleranti agli incidenti (ATF) | Zirconio rivestito di cromo, guaine FeCrAl, carburo di silicio; pastiglie drogate | Più tempo prima del danno, meno idrogeno |
| TRISO (HTGR) | Kernel di UO₂/UCO + carbonio pirolitico + SiC | Integrità fino a ~1.600 °C |

### 21.3 Il vessel del reattore (RPV)

- **Acciai** ferritici a basso tenore di lega, forgiati (USA: ASME SA-508 Gr. 3; lamiere SA-533 Gr. B), con **rivestimento interno in acciaio inossidabile** saldato (cladding) contro la corrosione.
- **Infragilimento da irraggiamento**: i neutroni veloci spostano gli atomi del reticolo. La temperatura di transizione duttile-fragile sale, e il fenomeno è accentuato da rame, nichel e fosforo. Per questo la composizione chimica è controllata in modo strettissimo e il vessel ha **provini di sorveglianza** (Charpy, trazione, tenacità) estratti periodicamente.
- È il componente che di fatto **determina la vita della centrale** (vedi §7): non si sostituisce. Per i grandi forgiati la filiera mondiale ha pochissimi fornitori: è un collo di bottiglia della supply chain.

### 21.4 Interni, generatori di vapore, tubazioni

- **Interni del vessel**: acciai inossidabili austenitici (304L, 316L), soggetti a criccatura per corrosione sotto sforzo assistita dall'irraggiamento (IASCC).
- **Tubi dei generatori di vapore**: oggi **Alloy 690** (nichel-cromo-ferro), che ha sostituito l'Alloy 600 dopo i problemi di criccatura da corrosione nell'acqua primaria (PWSCC) emersi negli anni '80–'90.
- **Tubazioni**: acciai al carbonio e inossidabili. Il fenomeno della **corrosione-erosione accelerata dal flusso** (FAC) richiede programmi di misura degli spessori.

### 21.5 Materiali per la quarta generazione

| Refrigerante | Problema per i materiali | Soluzioni studiate |
|---|---|---|
| Piombo / piombo-bismuto | Corrosione e dissoluzione degli acciai ad alta temperatura; erosione | Controllo dell'ossigeno disciolto (strato di ossido protettivo), acciai alluminizzati, rivestimenti. Brasimone (ENEA–newcleo) fa esattamente queste prove: capsule di corrosione, loop, PRECURSOR |
| Sodio | Reattività con aria e acqua; carburazione/decarburazione | Acciai 316, 9Cr; circuito intermedio; rilevazione perdite |
| Elio (HTGR) | Alte temperature: creep | Leghe di nichel (Alloy 800H, 617), grafite nucleare di grado selezionato |
| Sali fusi | Corrosione fluoruri, infragilimento da tellurio | Hastelloy N e leghe di nichel modificate |
| Grafite | Variazioni dimensionali con il flusso, energia di Wigner (nei vecchi reattori a bassa temperatura) | Grafiti isotrope ad alta purezza, monitoraggio |

### 21.6 Il calcestruzzo armato nel nucleare

#### 21.6.1 Le funzioni (spesso contemporanee)

1. **Strutturale**: sostiene carichi statici, sismici, termici, di pressione, di impatto.
2. **Di tenuta**: il contenimento deve limitare le perdite a valori molto bassi alla pressione di progetto. Per questo si usano liner d'acciaio o una doppia parete con intercapedine in depressione.
3. **Di schermatura** (schermo biologico): attenua gamma e neutroni. L'**idrogeno** contenuto nell'acqua del calcestruzzo rallenta i neutroni, mentre la **densità** attenua i gamma.
4. **Di protezione** da eventi esterni: impatto aereo, missili generati da tornado, esplosioni.

#### 21.6.2 Codici di riferimento

| Codice | Ambito |
|---|---|
| ACI CODE-349-23 | Strutture in calcestruzzo nucleari *safety-related* (USA), interne ed esterne al contenimento |
| ASME BPVC Sez. III Div. 2 = ACI 359 (ed. 2023) | Contenimenti in calcestruzzo |
| ACI PRC-(349-359)-24 | Carichi impulsivi e da impatto |
| ACI 349.3R-18 | Valutazione e riparazione delle strutture esistenti |
| ANSI/AISC N690 | Acciaio e pareti composite acciaio-calcestruzzo (SC) |
| AFCEN RCC-CW | Opere civili (Francia: EPR, EPR2) |
| KTA 2201 / KTA 3401 | Sisma / contenimenti in acciaio (Germania) |
| IAEA SSG-67 e guide sui calcestruzzi | Progetto sismico, invecchiamento |

⚠️ Gli Eurocodici e le NTC 2018 non sono scritti per le strutture nucleari di sicurezza: l'EN 1998 (sisma) esclude esplicitamente le centrali dal proprio campo. Per le parti convenzionali dell'impianto restano invece riferimenti naturali. Quale combinazione verrà adottata in Italia dipende dai decreti attuativi: 🧭 è ragionevole attendersi l'uso di codici nucleari esteri (RCC-CW o ACI/ASME) collegato alla scelta del fornitore.

#### 21.6.3 Requisiti del calcestruzzo

| Aspetto | Requisito tipico | Perché |
|---|---|---|
| **Resistenza** | Classi medio-alte (indicativamente C40/50–C50/60 per contenimenti e strutture principali) 🟡 | Precompressione, carichi d'incidente, impatto |
| **Cemento** | A basso calore di idratazione, basso contenuto di alcali, solfato-resistente se serve | Getti massivi (platee di 3–6 m), controllo della fessurazione termica, prevenzione dell'ASR |
| **Aggregati** | Non reattivi (prove ASR documentate), con composizione chimica controllata | La reazione alcali-silice è uno dei degradi più insidiosi nel lungo periodo (casi documentati negli USA) |
| **Acqua legata** | Contenuto d'acqua controllato negli schermi | L'idrogeno dell'acqua serve a moderare e catturare i neutroni |
| **Calcestruzzi pesanti** | Aggregati di barite, magnetite, ematite; densità ~3,5–4,0 t/m³ (contro ~2,4 del normale) 🟡 | Schermature più sottili dove lo spazio è limitato |
| **Additivi borati / colemanite** | Aggiunta di boro | Cattura dei neutroni termici, meno attivazione |
| **Elementi da limitare** | Cobalto, europio, cesio negli aggregati e nelle armature vicine al nocciolo | Riducono l'attivazione, quindi rifiuti meno attivi al decommissioning |
| **Durabilità** | Vita di progetto 60–100 anni; bassa permeabilità; copriferri adeguati | Le strutture non si sostituiscono |
| **Temperatura** | Limiti di esercizio a lungo termine **65 °C** in generale e **93 °C** localmente (codici USA; 100 °C nelle norme canadesi). Per brevi periodi 175 °C su ampie superfici e fino a 345 °C localmente per getti di vapore | Degrado di resistenza e modulo; disidratazione (riassunto dei limiti: [studio SMiRT/NCSU](https://repository.lib.ncsu.edu/server/api/core/bitstreams/cb9c6bfa-4331-4edc-8323-580c50205672/content)) |
| **Irraggiamento** | La NRC segnala che fluenze neutroniche oltre **1×10¹⁹ n/cm² (E > 0,1 MeV)** possono degradare in modo significativo le proprietà del calcestruzzo; questo livello è superato sulla faccia esterna del vessel di tutti i PWR esaminati ([NUREG/CR-7280](https://www.nrc.gov/reading-rm/doc-collections/nuregs/contract/cr7280/index.html)) | Schermo biologico e supporti del vessel: tema critico per l'esercizio a 80 anni |

#### 21.6.4 Armature, precompressione, liner

- **Armature**: acciaio ad alta duttilità (in Europa l'equivalente della classe B450C/B500C). Le densità di armatura sono altissime, spesso oltre 200–300 kg/m³ nelle zone critiche 🟡: congestione, getti difficili, vibrazione complessa. Si usano **giunti meccanici** (manicotti) al posto delle sovrapposizioni, con qualifica dei giunti, e si studia la sequenza dei getti con **mock-up in scala reale**.
- **Precompressione del contenimento**: cavi post-tesi verticali, orizzontali e di cupola. Esistono due scuole:
  - **cavi non aderenti ingrassati**: ispezionabili e ritesabili; misure periodiche della forza (*lift-off test*);
  - **cavi iniettati**: protetti dalla malta ma non ritesabili; si monitorano con strumentazione annegata.

  La **perdita di precompressione** nel tempo (rilassamento, fluage, ritiro) va prevista e misurata: è uno dei parametri delle prove periodiche di tenuta del contenimento.
- **Liner d'acciaio**: lamiera saldata sul lato interno del contenimento (pochi millimetri, tipicamente ~6 mm 🟡), ancorata al calcestruzzo. Assicura la tenuta e fa da cassero a perdere. Va protetto dalla corrosione nella zona di contatto con il pavimento.
- **Pareti composite acciaio-calcestruzzo (SC)**: due lamiere collegate da connettori, riempite di calcestruzzo. Riducono casseri e armature in opera e si prefabbricano a moduli (AP1000, molti SMR). Normate da AISC N690.

#### 21.6.5 Getti massivi e controllo termico

Platee di base e pareti spesse fino a diversi metri generano gradienti termici di idratazione che possono fessurare il calcestruzzo. Le misure tipiche sono:
- piano dei getti e dei giunti di ripresa;
- calcestruzzi a basso calore, eventuale pre-raffreddamento degli impasti;
- termocoppie annegate con limiti sulle differenze tra cuore e superficie;
- maturazione controllata.

Il primo getto "nucleare" (*first nuclear concrete*) è per convenzione la data di inizio costruzione di un reattore nei database AIEA.

#### 21.6.6 Controllo qualità in cantiere (esempio di sequenza)

1. Qualifica dei materiali e dei fornitori (programma QA conforme a NQA-1, ISO 19443 o equivalente).
2. Studi di miscela e getti di prova; prove su ASR, ritiro, calore di idratazione, permeabilità.
3. Mock-up delle zone congestionate.
4. Piano dei controlli: hold point prima di ogni getto (armature, inserti, giunti, pulizia, documenti).
5. Prove in corso d'opera: consistenza, temperatura, aria, provini; tracciabilità lotto per lotto.
6. Controlli non distruttivi a indurimento avvenuto (ultrasuoni, georadar per armature e vuoti).
7. Documentazione as-built **collegata agli oggetti del modello** (🧭 è qui che il BIM diventa un requisito di sicurezza, non solo una comodità).

#### 21.6.7 Invecchiamento e gestione nel lungo periodo

Meccanismi da monitorare: perdita di precompressione, corrosione delle armature (carbonatazione, cloruri nei siti costieri), reazione alcali-silice, attacco solfatico, cicli gelo-disgelo, effetti di irraggiamento e temperatura vicino al vessel, corrosione del liner. Il riferimento USA per l'esercizio a 60–80 anni sono i programmi di gestione dell'invecchiamento (GALL-SLR, NUREG-2191). Per valutazione e riparazione: ACI 349.3R-18.

#### 21.6.8 Ordini di grandezza: Caorso

Il filmato d'epoca mostrato nella visita dell'Avvocato dell'Atomo a Caorso (§24) cita, per le sole opere civili della centrale da ~860 MWe, circa **180.000 m³ di calcestruzzo, 23.500 t di acciaio d'armatura e 60.000 t di cemento**. 🟡 Sono dati d'archivio, da confrontare con la documentazione Sogin.

### 21.7 Checklist per il progettista strutturale

- [ ] Classificazione di sicurezza e sismica di ogni struttura definita e condivisa con impianti e sicurezza
- [ ] Codice di riferimento unico per l'isola nucleare (non mescolare codici diversi senza una matrice di equivalenza)
- [ ] Spettri sismici sito-specifici e analisi di interazione terreno-struttura
- [ ] Combinazioni con carichi d'incidente (pressione, temperatura, getti, colpi d'ariete) e con carichi esterni estremi
- [ ] Verifiche a impatto (aereo, missili) dove richieste
- [ ] Specifica del calcestruzzo con requisiti di schermatura, durabilità, ASR e attivazione
- [ ] Piano getti massivi con controllo termico
- [ ] Dettagli di armatura costruibili (mock-up), giunti meccanici qualificati
- [ ] Sistema di precompressione ispezionabile e piano di sorveglianza
- [ ] Strumentazione per il monitoraggio strutturale lungo la vita utile
- [ ] Modello informativo as-built e gestione della configurazione

---
## 22. Pro e contro con i numeri: risparmi, ammortamento, urgenza

> 🎬 **Grafici collegati**: sezione "I numeri del dibattito" nella pagina interattiva (LCOE, mortalità, extracosti EPR, peso dell'uranio, rifiuti, scenario PNIEC).
>
> **Metodo.** In questo capitolo convivono tre tipi di contenuto, sempre segnalati: **dati** (✅/🟡), **argomenti dei sostenitori** e **argomenti dei critici**, e **calcoli della redazione** con le ipotesi scritte, così chiunque può rifarli. Sui risparmi in bolletta le stime serie divergono molto: il capitolo serve a capire perché.

### 22.1 Il quadro in una tabella

| Tema | A favore | Contro | Cosa dicono i dati |
|---|---|---|---|
| **Clima** | Emissioni nel ciclo di vita tra le più basse (ordine di 10 gCO₂/kWh) | Tempi lunghi: contribuisce dopo il 2035 | L'IPCC colloca il nucleare tra le fonti a più basse emissioni |
| **Sicurezza sanitaria** | 0,03 morti/TWh, come eolico e solare | Incidenti rari ma con forti impatti sociali ed economici | Our World in Data: 99,8% di morti in meno del carbone |
| **Costo di produzione** | Gli impianti esistenti prolungati sono i più economici (39–64 $/MWh) | Il nuovo nucleare "primo di serie" è caro (95–168 $/MWh grandi, 94–191 SMR) | OCSE-NEA/EPRI 2025 |
| **Prezzo in bolletta** | Stabilizza i prezzi, riduce l'esposizione al gas e i picchi serali | Se è sussidiato in bolletta, l'effetto può annullarsi | PNIEC: −17 mld al 2050; Banca d'Italia: effetto sui prezzi "non significativo" |
| **Sicurezza degli approvvigionamenti** | Uranio da paesi diversificati e alleati; il combustibile pesa ~2% sul costo | Arricchimento e combustibile concentrati (ruolo della Russia) | Red Book OCSE-NEA/AIEA |
| **Rifiuti** | Volumi minimi, confinati e contabilizzati; Onkalo autorizzato | Alta attività per decine di migliaia di anni; in Italia manca ancora il deposito | ISIN: 33.766 m³ in Italia a fine 2024 |
| **Suolo** | Altissima densità energetica | Zone di esclusione e di emergenza attorno al sito | — |
| **Tempi** | Emirati Arabi: 12 anni da zero alla prima criticità | Europa: EPR con 12–18 anni di cantiere | Vedi §13 |
| **Industria** | Filiera ad alto valore, competenze, ricerca | Rischio di dipendenza tecnologica da fornitori esteri | Banca d'Italia, QEF 947 |
| **Rete elettrica** | Inerzia, programmabilità, meno accumuli necessari | Rigido: conviene farlo girare a pieno carico | Studi di sistema (vedi 22.3) |

### 22.2 "Costo" e "prezzo": l'argomento centrale dei sostenitori

Nell'audizione alla Camera (vedi §24.3.1), l'Avvocato dell'Atomo distingue il **costo di produzione** (quello che interessa all'investitore e che misura l'LCOE) dal **prezzo in bolletta** (che dipende dal mercato elettrico, dagli oneri e dagli incentivi). La sua tesi:
1. le rinnovabili costano poco a chi le produce, ma quando la rete è satura il loro valore di mercato va verso zero o sotto zero, e servono **incentivi** per renderle comunque redditizie, pagati in bolletta;
2. quando sole e vento calano, servono **impianti di riserva**, pagati con il *capacity market*, anche questi in bolletta;
3. nelle ore serali di picco senza sole i prezzi possono esplodere. Cita la rete del Texas (ERCOT) con picchi fino a 3.000 $/MWh;
4. una quota di nucleare riduce lo scarto tra domanda di picco e produzione programmabile, e quindi **stabilizza i prezzi**.

A sostegno porta confronti tra paesi: bollette in Italia e Germania tra le più alte d'Europa nonostante grandi investimenti in rinnovabili (cita 220 miliardi per l'Italia e 600 per la Germania), Francia, Svezia e Finlandia con prezzi molto più bassi, e la California con bollette superiori di circa il 70% alla media USA. 🟡 Sono **affermazioni dell'autore**, non verificate per questo manuale. I confronti di prezzo tra paesi dipendono anche da tasse, reti, gas e struttura del mercato, quindi non dimostrano da soli un nesso causale.

**Il punto di vista critico.** La Banca d'Italia, nell'occasional paper *L'atomo fuggente* (QEF n. 947, giugno 2025), giudica **"non significativo"** l'impatto del nuovo nucleare sui prezzi elettrici, sottolinea le incertezze sui costi e la necessità di un sostegno pubblico, e invita a **non trascurare le rinnovabili** ([QualEnergia](https://www.qualenergia.it/articoli/ritorno-nucleare-scetticismo-bankitalia/), [Banca d'Italia](https://www.bancaditalia.it/pubblicazioni/qef/2025-0947/index.html)). Nella memoria alla Camera del febbraio 2026 aggiunge che, se i sussidi agli impianti venissero caricati sulle bollette, potrebbero **vanificare l'effetto sui prezzi finali**, e che anche ricerca dei siti, indennizzi ai territori e formazione generano oneri ([QualEnergia](https://www.qualenergia.it/articoli/dubbi-bankitalia-nucleare/)).

🧭 **Lettura della redazione.** Le due posizioni non si escludono del tutto. È vero che l'LCOE non cattura i costi di sistema, e la NEA stessa lo ricorda. È vero anche che il beneficio sui prezzi dipende da **come** il nucleare viene finanziato e remunerato. La domanda giusta non è "nucleare sì o no", ma: **con quale schema di finanziamento, quale quota del mix e quale costo del capitale il nucleare riduce il costo totale del sistema elettrico italiano?**

### 22.3 Quanto si risparmierebbe: le stime disponibili

| Studio | Scenario | Risultato | Tipo di fonte |
|---|---|---|---|
| **PNIEC 2024** (MASE, modello TIMES-RSE) | ~8 GW di nucleare tra 2035 e 2050, circa l'11% della domanda elettrica al 2050 | **Risparmio di circa 17 miliardi di euro** rispetto allo scenario senza nucleare | Governativo (riportato da [QN](https://www.quotidiano.net/economia/litalia-invia-il-piano-energia-allue-anche-il-nucleare-nel-mix-di-fonti-17df00ee), [Greenme](https://www.greenme.it/energia/nucleare-in-italia-report-banca-d-italia/), [Greenreport](https://greenreport.it/images/news/pdf/La%20chimera%20del%20nucleare.pdf)) 🟡 da verificare sul testo PNIEC |
| **Banca d'Italia, QEF 947** (2025) | Analisi del ritorno al nucleare | Effetto sui prezzi finali non significativo; costi incerti; serve sostegno pubblico | Istituzionale indipendente |
| **EY, "Nucleare Italia 2026"** | SMR da 100 MW | Investimento ~610 M€; costo medio ~107 €/MWh | Consulenza ([PMI.it](https://www.pmi.it/?p=452559)) 🟡 |
| **Studi di sistema con nucleare + rinnovabili** | Varie ottimizzazioni al 2050 | Un sistema 100% rinnovabile richiederebbe accumuli enormi; il nucleare ne ridurrebbe la necessità | Vari (es. [Agenda Digitale](https://www.agendadigitale.eu/smart-city/nucleare-e-rinnovabili-il-mix-per-unitalia-piu-sicura-al-2050/)) 🟡 |
| **Stime della filiera** | Costo pubblico del riavvio | Secondo intervistati di settore basterebbero meno di 20 miliardi per far ripartire il nucleare, contro circa 200 miliardi di incentivi alle rinnovabili in bolletta | Opinione ([ItaliaOggi](https://www.italiaoggi.it/economia-e-politica/attualita/nucleare-servono-20miliardi-qtalhvtk)) |

⚠️ Il risparmio di 17 miliardi va letto come **cumulato su circa 25 anni**, cioè dell'ordine di grandezza di **meno di 1 miliardo l'anno**, su una spesa energetica nazionale di decine di miliardi l'anno. È un beneficio reale ma non rivoluzionario. Ed è un risultato **di modello**: dipende fortemente dalle ipotesi sul costo degli impianti e sul costo del capitale.

### 22.4 Ammortamento: quanto tempo ci vuole perché un reattore "si ripaghi"

Calcolo della redazione, **ripetibile**, su un reattore da **1.000 MWe**.

**Ipotesi:**
- fattore di capacità 90%, quindi energia annua = 1.000 MW × 0,90 × 8.760 h ≈ **7,88 TWh/anno**;
- costi operativi, combustibile e accantonamenti per rifiuti e smantellamento: **30 €/MWh** (ordine di grandezza da letteratura per LWR) 🧭;
- vita economica 60 anni;
- spesa di costruzione distribuita uniformemente sugli anni di cantiere, con interessi capitalizzati (IDC);
- tre livelli di costo *overnight* (escluse le spese finanziarie): **5.000 €/kW** (flotta di serie efficiente, tipo Corea/Cina), **8.000 €/kW** (europeo "buono"), **12.000 €/kW** (primo di serie con problemi, livello Flamanville/Hinkley).

**Formula**: LCOE = (Capitale × CRF) / Energia annua + Costi operativi, con CRF = r(1+r)ⁿ / [(1+r)ⁿ − 1], dove r è il costo del capitale e n = 60 anni.

**Risultati: LCOE in €/MWh**

| Costo overnight | Tasso 3% (garanzia pubblica / RAB) | Tasso 6% | Tasso 9% (finanza privata, rischio alto) |
|---|---|---|---|
| 5.000 €/kW, 6 anni di cantiere | 55 | 77 | 105 |
| 5.000 €/kW, 10 anni | 57 | 83 | 121 |
| 8.000 €/kW, 6 anni | 70 | 105 | 150 |
| 8.000 €/kW, 10 anni | 73 | 115 | 176 |
| 12.000 €/kW, 6 anni | 90 | 143 | 210 |
| 12.000 €/kW, 10 anni | 94 | 158 | 249 |

**Ritorno semplice dell'investimento** (anni per recuperare il costo overnight con i margini operativi, senza interessi):

| Costo overnight | Prezzo di vendita 70 €/MWh | 90 €/MWh | 110 €/MWh |
|---|---|---|---|
| 5.000 €/kW (5 mld) | 15,9 anni | 10,6 anni | 7,9 anni |
| 8.000 €/kW (8 mld) | 25,4 anni | 16,9 anni | 12,7 anni |
| 12.000 €/kW (12 mld) | 38,1 anni | 25,4 anni | 19,0 anni |

**Cosa insegnano questi numeri:**
1. **Il costo del capitale pesa quanto il costo di costruzione.** Passare dal 3% al 9% fa più che raddoppiare il costo dell'energia. Per questo i paesi che costruiscono nucleare usano strumenti che abbassano il rischio per l'investitore: garanzie statali, **CfD** (Hinkley Point C), **RAB** (Sizewell C), prestiti pubblici agevolati (USA).
2. **Il cantiere lungo costa doppio**: più interessi e più anni senza ricavi.
3. **La costruzione in serie conta più della tecnologia**: la differenza tra 5.000 e 12.000 €/kW è la differenza tra un programma industriale e un prototipo.
4. **Dopo l'ammortamento**, un reattore che dura 60–80 anni produce per decenni a costi bassi (i 39–64 $/MWh dell'LTO secondo la NEA). È il "dividendo lungo" che spiega i prezzi bassi di paesi con flotte vecchie e ammortizzate.

⚠️ Questo è un **esempio didattico**, non una valutazione d'investimento. Mancano tasse, inflazione, profili di prezzo reali, costi di rete e rischio di extracosti. Prima di usarlo per una decisione va rifatto con un modello finanziario completo.

### 22.5 Quanto tempo ci vorrebbe in Italia

| Fase | Tempo stimato 🧭 | Note |
|---|---|---|
| Decreti attuativi della legge delega | entro ottobre 2027 | 12 mesi dall'entrata in vigore |
| Autorità di sicurezza operativa, regole tecniche, siti | 2027–2030 | Il collo di bottiglia vero è la capacità regolatoria |
| Scelta tecnologica e accordi industriali | 2026–2028 | Nuclitalia ha annunciato una rosa ristretta entro fine 2026 |
| Licenze del primo impianto | 2029–2032 | Dipende da quanto si potranno usare le licenze già rilasciate all'estero |
| Costruzione del primo SMR | 3–6 anni | I primi di serie occidentali stanno già slittando (Darlington) |
| **Prima elettricità realistica** | **2035–2040** | Il governo indica il 2033–34; altri operatori il 2035 circa |

Esempio citato spesso dai sostenitori: gli **Emirati Arabi Uniti** hanno avviato il programma nel 2008, aperto il cantiere di Barakah nel 2012 e raggiunto la prima criticità nel 2020, **circa 12 anni da zero**, affidandosi a un fornitore unico (Corea) con un progetto già collaudato.

### 22.6 Perché intervenire subito: gli argomenti e le obiezioni

**Gli argomenti di chi chiede di partire ora:**
1. **Tempi di consegna**: con 10–15 anni tra decisione ed esercizio, ogni anno di ritardo sposta il contributo oltre il 2040, quindi troppo tardi per gli obiettivi climatici al 2050.
2. **Competenze**: la generazione di tecnici formata prima del 1987 è in pensione. Formare operatori, ispettori e progettisti richiede un decennio. Il ritardo erode anche il vantaggio residuo dell'Italia (ENEA, università, Ansaldo, componentistica).
3. **Domanda crescente**: elettrificazione di trasporti, calore e industria, e data center. Diversi studi prevedono una forte crescita della domanda elettrica.
4. **Dipendenza dal gas** e volatilità dei prezzi: la crisi del 2022 ha mostrato il costo dell'esposizione.
5. **Finestra industriale**: in Europa si stanno scegliendo ora i modelli di SMR e le catene di fornitura. Chi entra tardi compra, chi entra presto può anche produrre.
6. **Rifiuti già esistenti**: l'Italia deve comunque costruire il Deposito Nazionale e far rientrare i rifiuti da Francia e Regno Unito. Un programma nucleare darebbe senso e competenze a un'infrastruttura che va realizzata in ogni caso.

**Le obiezioni:**
1. **Rinnovabili e accumuli sono più veloci da installare oggi** e costano meno per MWh prodotto: ogni euro speso nel nucleare nel prossimo decennio non riduce le emissioni prima del 2035 (argomento di opportunità).
2. **Rischio di extracosti**: i grandi progetti europei recenti hanno triplicato o quadruplicato i budget (§13).
3. **Rischio tecnologico degli SMR**: nessuno è ancora in esercizio commerciale in Occidente.
4. **Consenso**: due referendum contrari e un deposito nazionale ancora senza sito. Partire senza consenso rischia una terza interruzione.
5. **Prudenza della Banca d'Italia** sull'effetto in bolletta e sul rischio di trasferire i costi sui consumatori.

🧭 **Sintesi della redazione.** "Intervenire subito" ha senso soprattutto per le cose **a basso rimpianto**, utili qualunque sia la scelta finale: autorità di sicurezza indipendente e competente, formazione, Deposito Nazionale, partecipazione ai programmi europei, scelta dei siti, regole di finanziamento chiare. La decisione su **quanti** reattori costruire può e deve dipendere dai costi che emergeranno dai primi SMR in Canada, Stati Uniti ed Europa tra il 2028 e il 2032.

### 22.7 L'argomento più provocatorio: "basta reattori più sicuri"

In un video dell'Avvocato dell'Atomo (vedi §24.3.6) si sostiene che i reattori di terza generazione avanzata hanno frequenze stimate di danno al nocciolo tra 10⁻⁶ e 10⁻⁷ per reattore-anno, e di grandi rilasci ancora inferiori. Ogni euro in più speso per aumentare la sicurezza salverebbe quindi meno vite di quanto farebbe se speso altrove, oppure spendendolo per costruire più reattori e sostituire fonti più inquinanti.

🧭 È un **argomento di economia della sicurezza** con una logica comprensibile: rendimenti decrescenti della spesa marginale. Ha però due limiti: (1) i valori probabilistici sono stime di modello, non frequenze osservate; (2) il costo di un incidente grave è soprattutto **sociale ed economico** (evacuazioni, perdita di fiducia, fermo di intere flotte, come in Giappone e Germania dopo Fukushima), non solo sanitario. Una regolazione seria bilancia entrambe le cose: è il principio ALARP ("per quanto ragionevolmente praticabile") del Regno Unito.

---

## 23. Il futuro: le tecnologie in sperimentazione (stato a dicembre 2026)

### 23.1 Dalla carta al cantiere: i progetti avanzati

| Progetto | Tecnologia | Stato | Fonte |
|---|---|---|---|
| **TerraPower Natrium**, Kemmerer (Wyoming, USA) | Veloce al sodio, 345 MWe, con accumulo termico a sali fusi | ✅ Permesso di costruzione NRC del 4 marzo 2026, il primo per un reattore commerciale non ad acqua leggera; cantiere avviato il 23 aprile 2026; completamento atteso nel 2030 | [DOE](https://www.energy.gov/node/4856749), [POWER](https://www.powermag.com/terrapowers-kemmerer-1-enters-construction-timeline-of-the-natrium-projects-road-to-first-power/) |
| **Kairos Power Hermes 1 e 2**, Oak Ridge (Tennessee) | Combustibile TRISO, refrigerante a sali fluoruri | ✅ Hermes 1 (35 MWt) dimostrativo; Hermes 2 avviato ad aprile 2026, venderà 50 MW a un data center Google tramite TVA | [ANS](https://www.ans.org/news/article-7818/nrc-approves-terrapower-construction-permit), [NIA](https://nuclearinnovationalliance.org/us-nuclear-energy-project-tracker-update-may-2026) |
| **X-energy Xe-100**, Long Mott (Texas) per Dow | HTGR a elio, combustibile TRISO-X | ✅ Valutazione ambientale positiva (FONSI) a maggio 2026; decisione sul permesso di costruzione attesa nel primo semestre 2027; quotazione in borsa con oltre 1 miliardo raccolto | [ANS](https://www.ans.org/news/2026-08-17/article-8297/xenergy-terrapower-share-updates-on-advanced-reactor-projects/) |
| **BWRX-300**, Darlington (Canada) | SMR ad acqua bollente, 300 MWe | ✅ In costruzione; non rispetterà il 2030 né il budget | §16 |
| **HTR-PM**, Shidaowan (Cina) | HTGR a letto di sfere | In esercizio dimostrativo; test di raffreddamento passivo eseguito | §24.3.7 |
| **ACP100 Linglong One** (Cina) | SMR PWR, 125 MWe | 🟡 Stato commerciale da verificare su PRIS | §16 |
| **CFR-600** (Cina) | Veloce al sodio | Prossimo al completamento secondo l'Avvocato dell'Atomo 🟡 | §24.3.7 |
| **BREST-300** (Russia) | Veloce al piombo, ciclo chiuso in sito | In costruzione 🟡 | — |
| **newcleo LFR-30 / LFR-200** | Veloce al piombo | Ricerca e qualifica a Brasimone; simulatore PRECURSOR da 10 MW atteso per fine 2026; prototipo previsto in Francia | §24.3.8 |

### 23.2 Riaccendere i reattori spenti

Negli USA è nato un fenomeno nuovo: **riavviare centrali già in smantellamento**.
- **Palisades** (Michigan): ✅ è tornata allo stato di "esercizio" nell'agosto 2025, prima centrale USA a passare dal decommissioning all'esercizio ([CBS](https://www.cbsnews.com/detroit/news/palisades-nuclear-plant-michigan-authorized-fuel-restart-efforts)). A luglio 2026 non era però ancora stata annunciata la data di riavvio effettivo ([ANS](https://www.ans.org/news/2026-07-08/article-8187/palisades-restart-projects-holtec-ipo-lawsuit-dismissal-but-no-restart-date/)).
- **Crane Clean Energy Center** (ex Three Mile Island 1, 835 MWe): ✅ Constellation indica il 2027, con un prestito DOE da 1 miliardo di dollari ([POWER](https://www.powermag.com/nuclear-plant-restarts-show-what-government-can-do-with-a-clear-mandate/)).
- **Duane Arnold** (Iowa): ✅ prestito fino a 1,9 miliardi chiuso a settembre 2026.

🧭 Lezione per l'Italia: un impianto smantellato **non** si recupera (Caorso, Trino e Latina sono troppo avanzati nel decommissioning). Sono invece recuperabili i **siti**, le connessioni di rete e i dati di caratterizzazione.

### 23.3 Le tecnologie trasversali

1. **Combustibili tolleranti agli incidenti (ATF)**: guaine rivestite di cromo, FeCrAl, carburo di silicio. Più tempo prima del danno, meno idrogeno.
2. **HALEU** (uranio arricchito tra il 5 e il 20%): necessario per molti reattori avanzati. La filiera occidentale è in costruzione.
3. **TRISO**: micro-particelle di combustibile resistenti a temperature molto alte, per HTGR e alcuni microreattori.
4. **Microreattori** (sotto i 30 MWe circa): per siti isolati, basi, miniere, emergenze. Esempi: Project Pele (Difesa USA), Oklo (sostenuta da Sam Altman). Secondo l'Avvocato dell'Atomo hanno senso per usi **fuori rete**, non per alimentare una rete nazionale (§24.3.2).
5. **Reattori per la propulsione navale civile**: newcleo ha presentato un concetto alla Biennale di Venezia (video del canale, non trascritto).
6. **Torio e sali fusi**: la Cina sperimenta un piccolo MSR al torio (TMSR-LF1). Il torio è abbondante e produce meno attinidi a lunga vita, ma **non** è "più energetico" dell'uranio se si confronta con un ciclo veloce, e porta problemi di economia neutronica e di protoattinio (§24.3.7).
7. **Sistemi sottocritici guidati da acceleratore (ADS)**: l'idea dell'"amplificatore di energia" di Carlo Rubbia (video "Rubbiatron" del canale, non trascritto), oggi perseguita in Belgio con MYRRHA.
8. **Riciclo avanzato e trasmutazione**: reattori veloci per bruciare plutonio e attinidi minori e ridurre la durata dei rifiuti a qualche secolo (§24.3.4).
9. **Cogenerazione e idrogeno**: calore ad alta temperatura per l'industria chimica (Dow con X-energy), teleriscaldamento, dissalazione.
10. **Nucleare per i data center**: Google (Kairos), Amazon (X-energy), Microsoft (Crane), OpenAI/Sam Altman (Oklo). È un motore finanziario potente, ma secondo l'Avvocato dell'Atomo espone il settore al rischio di una **bolla dell'intelligenza artificiale**.
11. **Fusione**: ITER prevede l'avvio delle operazioni di ricerca nel 2034 e del deuterio-trizio nel 2039. L'uso commerciale realistico è nella seconda metà del secolo, come sostiene anche l'Avvocato dell'Atomo. Il progetto italiano DTT a Frascati e la ricerca sul piombo-litio a Brasimone (per produrre trizio) collegano fissione e fusione.
12. **Digitale**: digital twin di impianto, manutenzione predittiva con IA, sale controllo digitali, BIM esteso all'intero ciclo di vita fino allo smantellamento (vedi §15, e il video del canale sulla startup Graphicore per il decommissioning, non trascritto).

### 23.4 Cosa guardare nei prossimi cinque anni

| Indicatore | Perché conta |
|---|---|
| Costo finale e durata del cantiere del primo BWRX-300 a Darlington | Prima prova reale della promessa economica degli SMR in Occidente |
| Avvio di Natrium (2030) e Hermes 2 | Prima prova commerciale di reattori di quarta generazione in Occidente |
| Inizio dello smaltimento a Onkalo | Prima prova reale di deposito geologico |
| Seconda e terza unità di uno stesso SMR | La riduzione dei costi arriva solo con la serie |
| Decreti attuativi italiani e scelta di Nuclitalia | Definiscono il quadro italiano |
| Localizzazione del Deposito Nazionale | Condizione di credibilità di qualunque programma |

---
## 24. Il canale "L'Avvocato dell'Atomo": schede dei video

### 24.1 Il canale in breve

- **Canale**: [L'Avvocato dell'Atomo](https://www.youtube.com/@avvocatoatomico) (@avvocatoatomico). Al 13 dicembre 2026: **232 video, circa 53.400 iscritti**. Si descrive come un team di fisici, ingegneri energetici e nucleari e "ambientalisti scientifici" che parla di energia, clima e ambiente basandosi sulla letteratura scientifica.
- **Fondatore**: Luca Romano, nato a Torino nel 1988, laureato in fisica teorica all'Università di Torino, con un master in giornalismo scientifico a Ferrara. Ha aperto la pagina durante la pandemia ([Money.it](https://www.money.it/il-nucleare-puo-davvero-tornare-in-italia-intervista-a-luca-romano-l-avvocato-dell-atomo), [RSI](https://www.rsi.ch/info/svizzera/Per-latomo-%C3%A8-tempo-di-un-giusto-processo--1802262.html)). Ha scritto il libro *L'Avvocato dell'Atomo* (Fazi Editore).
- **Orientamento**: **dichiaratamente favorevole al nucleare**. Il nome stesso evoca un "giusto processo" in cui difendere l'imputato. I contenuti tecnici sono generalmente accurati e spesso girati con enti istituzionali (ENEA, Sogin, EDF, Posiva). Le parti di opinione e polemica politica sono esplicite e vanno lette come tali.
- **Sito web**: non ho trovato un sito del progetto con articoli propri. Per integrare i video ho usato interviste pubblicate su testate (Money.it, Il Foglio, RSI, Panorama) e le fonti istituzionali già citate nel manuale.

### 24.2 Come sono state fatte queste schede

1. **Elenco**: sono stati catalogati i 90 video più recenti dei 232 (circa gli ultimi due anni e mezzo). Molti sono dirette di 1–3 ore su temi non nucleari (politica, Ponte sullo Stretto, chimica, agricoltura), escluse da questo manuale.
2. **Trascrizione**: per 10 video chiave è stato letto il testo completo dei **sottotitoli automatici italiani** di YouTube (per il video di Brasimone, circa la prima metà). I sottotitoli automatici contengono errori su nomi e termini tecnici: le schede li correggono dove il senso è chiaro.
3. **Niente testo integrale**: il manuale non riporta le trascrizioni parola per parola. I contenuti appartengono all'autore del canale, e le schede sono **sintesi ragionate** in parole della redazione, con il link al video originale.
4. **Verifica**: ogni scheda distingue ciò che dice il video da ciò che la redazione ha controllato (✅ confermato da fonti indipendenti, 🟡 plausibile ma da verificare, ⚠️ opinione o dato contestabile).

### 24.3 Le schede

#### 24.3.1 "Il nucleare costa, ma abbassa le bollette" — audizione alla Camera
🔗 [youtube.com/watch?v=v4NS8wAi9J0](https://www.youtube.com/watch?v=v4NS8wAi9J0) · 23 min · audizione in commissione alla Camera (primavera 2024, secondo i riferimenti interni al video)

**Di cosa parla.** In cinque minuti di intervento e poi nelle risposte ai deputati, Romano costruisce l'argomento **costo contro prezzo** (sviluppato al §22.2).

**Punti chiave:**
- Le agenzie internazionali (UNECE, IPCC) collocano il nucleare tra le fonti più pulite. Uno studio dell'agenzia ambientale tedesca con valori più alti userebbe dati superati.
- Lazard mostra il calo dei costi delle rinnovabili, ma nelle reti con molte rinnovabili (es. la California) il costo di stabilizzarle supera quello dei reattori più cari.
- L'energia rinnovabile in eccesso (*curtailment*) va comunque remunerata con incentivi. Le centrali di riserva vanno pagate con il *capacity market*. Nel picco serale i prezzi esplodono (esempio del Texas).
- Confronti di bollette tra paesi (Italia, Germania, Francia, Svezia, Finlandia, California).
- La Germania in recessione per il calo dell'industria energivora. La Francia attrae investimenti esteri, ad esempio l'acciaieria elettrica ArcelorMittal a Dunkerque, vicino alla centrale di Gravelines.
- **Deposito nazionale**: serve ricostruire la fiducia con un'informazione capillare sul territorio. Esempi: Bure in Francia (in Champagne) e la Finlandia, dove l'approvazione del deposito è più alta tra chi ci vive vicino.
- **Tempi**: gli Emirati sono passati da zero alla prima criticità in 12 anni. Per l'Italia sarebbe possibile prima del 2040.
- **Siti**: le ex centrali e i siti di grandi centrali a gas, ad esempio Porto Tolle.
- **Uranio**: pesa circa il 2% sul costo del kWh (6% con l'arricchimento). I fornitori sono diversificati (Canada, Australia, Kazakistan, Namibia).
- **Fusione**: risultati commerciali non prima del 2050.

**Verifica della redazione:**
- ✅ La distinzione costo/prezzo e i costi di sistema sono riconosciuti anche da OCSE-NEA e Lazard (che oggi pubblica un'analisi sul costo del *firming*).
- ✅ Barakah: avvio del programma 2008, cantiere 2012, prima criticità 2020 (dati noti).
- 🟡 I confronti delle bollette e le cifre sugli incentivi vanno verificati su Eurostat/ARERA. La correlazione non dimostra da sola la causa.
- ⚠️ "Olkiluoto 3 ha dimezzato le bollette finlandesi" è un'affermazione forte: ci sono stati anche altri fattori (idroelettrico, eolico, domanda).
- ⚠️ La posizione della Banca d'Italia è opposta sull'effetto in bolletta (§22.2).

**Nel manuale**: §13, §22.

#### 24.3.2 "Facciamo un po' di chiarezza sugli SMR!"
🔗 [youtube.com/watch?v=_XGx11-KKQU](https://www.youtube.com/watch?v=_XGx11-KKQU) · 25 min

**Di cosa parla.** "SMR" è usato da politica e media come termine ombrello. Il video distingue tre famiglie:

| Sigla | Cosa sono | Esempi citati |
|---|---|---|
| **SMR** (terza generazione) | Reattori ad acqua leggera piccoli e medi (circa 30–300 MWe e oltre) | NuScale (77 MWe), Rolls-Royce SMR (~470 MWe lordi), BWRX-300, AP300, Nuward (in revisione), i-SMR coreano |
| **AMR** (Advanced Modular Reactors) | Quarta generazione: sodio, piombo, gas ad alta temperatura, sali fusi | HTR-PM (Cina, in esercizio), Natrium, newcleo, Xe-100 per Dow, Kairos |
| **MMR** (microreattori) | Sotto i ~30 MWe | Oklo |

**Punti chiave:**
- **Promesse**: meno capitale impegnato (più facile per i privati), tempi brevi, quindi meno rischio finanziario e tassi più bassi, e costruzione in fabbrica in serie.
- **Limite**: per MW installato il costo *overnight* degli SMR è **più alto** dei grandi reattori, perché ogni unità ha i propri scudi e sistemi di sicurezza. Lo dice anche un rapporto del Dipartimento dell'Energia USA.
- Gli SMR di terza generazione sono **versioni ridotte** di tecnologie note. Secondo l'autore, presentarli come "nucleare diverso" serve alla politica per aggirare l'ostilità dell'opinione pubblica.
- Gli AMR **non sostituiscono** i grandi reattori: servono a chiudere il ciclo del combustibile, a fornire calore industriale e idrogeno, al teleriscaldamento.
- Gli MMR hanno senso **fuori rete**: basi in Antartide, miniere, avamposti, aiuti dopo un terremoto con un reattore trasportato via nave. Per la rete nazionale ne servirebbero troppi.
- **Rischi**: oltre 120 aziende sviluppano SMR, quindi è probabile una **selezione dura**, simile a una bolla. Una catena di fornitura frammentata vanifica l'economia di serie. Esiste anche il legame con la **bolla dell'intelligenza artificiale**.
- **Europa**: l'alleanza industriale europea per gli SMR è positiva se porta a regole e componenti standardizzati.
- **Critica a Nuclitalia**: concentrarsi solo sugli SMR escluderebbe i grandi reattori, che secondo l'autore servono anche all'Italia. Inoltre, se la tecnologia va solo scelta, basterebbe una gara invece di una nuova società.

**Verifica della redazione:**
- ✅ Il maggior costo per MW nei primi SMR è confermato dai dati NEA (§13).
- ✅ Darlington in costruzione, con ritardi e costi rivisti (§16).
- 🟡 La potenza di NuScale è cambiata nel tempo tra le versioni del progetto (50, 77 MWe): verificare la versione di riferimento.

**Nel manuale**: §3, §16, §23.

#### 24.3.3 "Non si chiamano SCORIE" — parte 1
🔗 [youtube.com/watch?v=KypYeyXwI2Y](https://www.youtube.com/watch?v=KypYeyXwI2Y) · 16 min

**Punti chiave:**
- Il termine corretto è **combustibile irraggiato**. "Scorie" è un termine improprio.
- **Classificazione AIEA**: bassa attività (es. guanti usati in radiologia; nessuna schermatura, stoccaggio per anni), media attività (schermatura; decenni o secoli), alta attività (schermatura e raffreddamento iniziale).
- **Fisica**: barre arricchite al 3–6% di U-235. L'U-238 cattura neutroni e diventa Pu-239. L'U-235 colpito si fissiona nell'82% circa dei casi, nel resto diventa U-236 e genera attinidi minori (nettunio-237, plutonio-238, americio-241).
- **Prodotti di fissione**: perlopiù a vita breve. Il cesio-137 dura di più tra quelli abbondanti (30 anni di dimezzamento). Lo iodio-131 è il più pericoloso nell'immediato ma si dimezza in 8 giorni.
- **Attinidi**: vita lunga (Pu-239: 24.000 anni), emettitori alfa. Sono poco penetranti dall'esterno ma pericolosi se inalati o ingeriti, quindi vanno isolati da falde e catena alimentare.
- **Gestione**: depositi superficiali per bassa e media attività, **depositi geologici** per l'alta attività.
- **Riprocessamento**: separando plutonio e uranio il volume da smaltire cala di oltre il 90%. In Francia il combustibile MOX fa un solo "secondo giro" (*twice-through*).
- **Quantità**: in Francia circa 5 g di rifiuti ad alta attività per abitante all'anno. Una vita intera alimentata solo a nucleare produrrebbe un volume simile a una lattina.
- L'autore afferma che nel nucleare civile non si è mai verificato un caso di smaltimento scorretto del combustibile irraggiato (casi ci sono stati nel militare e nel sanitario).

**Verifica della redazione:**
- ✅ La classificazione e le emivite sono corrette.
- ✅ La riduzione dei volumi con il riprocessamento è coerente con la WNA (circa 3 m³/anno di alta attività per GW riprocessato).
- 🟡 La frazione 82/18% dipende dallo spettro neutronico (per neutroni termici il rapporto cattura/fissione dell'U-235 è circa 0,17–0,18, quindi il dato è coerente).
- ⚠️ "Mai un caso nel civile" è difficile da verificare in senso assoluto. Il deposito tedesco di Asse II (rifiuti di bassa e media attività con infiltrazioni d'acqua) è spesso citato come contro-esempio di cattiva gestione, sebbene non riguardi il combustibile irraggiato.

**Nel manuale**: §12.

#### 24.3.4 "Non si chiamano SCORIE" — parte 2
🔗 [youtube.com/watch?v=BIgSdkBZgU0](https://www.youtube.com/watch?v=BIgSdkBZgU0) · 11 min

**Punti chiave:**
- I **reattori veloci** non moderano i neutroni. Questi fissionano meno, ma vengono catturati di più e **trasmutano** gli elementi: l'U-238 diventa Pu-239, e il reattore può produrre più materiale fissile di quanto ne consuma.
- I neutroni veloci **consumano gli attinidi minori** (nettunio, americio, curio), cioè la parte dei rifiuti che dura più a lungo.
- **Svantaggi**: serve combustibile arricchito circa al 18–20% (HALEU); serve il **riprocessamento** periodico per togliere i "veleni neutronici"; il plutonio estratto è quasi puro e quindi sensibile per la **proliferazione**, motivo per cui il riprocessamento resta in mano agli Stati.
- **Vantaggi**: fino a circa **30 volte** più energia per barra, e **70–90 volte** contando anche l'uranio impoverito. Restano solo i prodotti di fissione, da custodire per circa **300 anni** invece che per centinaia di migliaia.
- Riciclare non è un obbligo: Finlandia, Svezia e Svizzera hanno scelto lo smaltimento diretto.

**Verifica della redazione:**
- ✅ Principi fisici corretti.
- 🟡 Il fattore 70–90 è un ordine di grandezza teorico per un ciclo chiuso completo (letteratura sul *breeding*: sfruttamento potenziale fino al ~60–100 volte dell'uranio naturale).

**Nel manuale**: §12, §20, §23.

#### 24.3.5 "Stiamo per finire l'uranio?"
🔗 [youtube.com/watch?v=xz9OICBITK8](https://www.youtube.com/watch?v=xz9OICBITK8) · 12 min

**Punti chiave:**
- L'uranio è circa 50 volte più abbondante dell'argento e 500 volte più dell'oro, quanto il piombo nella crosta terrestre.
- **Riserve contro risorse**: le riserve sono definite a un prezzo di riferimento. Circa 6 milioni di tonnellate sono estraibili sotto 130 $/kg, più altrettante risorse dedotte, più l'uranio dei fosfati (es. Marocco). A 250 $/kg si arriverebbe a circa 16 milioni di tonnellate.
- La materia prima pesa circa il **2% del costo del kWh**: raddoppiarne il prezzo alzerebbe il costo di qualche punto percentuale e la bolletta dell'1–2%.
- L'acqua di mare contiene 4–6 miliardi di tonnellate di uranio. I reattori veloci sfrutterebbero anche il 99,3% di U-238 oggi inutilizzato. Il torio è circa 4 volte più abbondante.
- La domanda è di circa 70.000 t/anno di uranio naturale. Il resto rispetto alla produzione mineraria arriva da scorte, smantellamento di armi e riciclo.
- **Geopolitica**: i grandi produttori sono Canada, Australia, Kazakistan e Namibia. La Russia conta nell'**arricchimento**, dove Francia, Regno Unito e USA stanno aumentando la capacità.
- Fonte dichiarata: il **Red Book** OCSE-NEA/AIEA.

**Verifica della redazione:**
- ✅ L'impostazione su riserve e risorse e il peso del combustibile sul costo sono coerenti con il Red Book e la WNA.
- 🟡 I numeri precisi (riserve, domanda, quota da fonti secondarie) vanno aggiornati all'edizione corrente del Red Book.

**Nel manuale**: §14, §22.

#### 24.3.6 "Basta con i reattori nucleari più sicuri!"
🔗 [youtube.com/watch?v=JQxJQylyXng](https://www.youtube.com/watch?v=JQxJQylyXng) · 11 min · **video di opinione, volutamente provocatorio**

**Tesi:** con frequenze di danno al nocciolo stimate tra 10⁻⁶ e 10⁻⁷ per reattore-anno nei progetti III+, ulteriori spese in sicurezza hanno un rendimento in vite salvate inferiore a quello di qualsiasi altra spesa pubblica, o di più reattori al posto di fonti più inquinanti. L'autore lo mostra con un calcolo ipotetico su 5.000 reattori e assunzioni molto pessimistiche. La frase finale: "il reattore più pericoloso è quello che non viene costruito".

**Verifica della redazione:** ⚠️ ragionamento di economia della sicurezza, discusso al §22.7 con i suoi limiti. Il video contiene anche giudizi molto duri sugli oppositori del nucleare, che sono opinioni dell'autore.

**Nel manuale**: §8, §22.7.

#### 24.3.7 "Fissione superata: in Cina arrivano le centrali al Torio…? No."
🔗 [youtube.com/watch?v=bWiJZliu6Hw](https://www.youtube.com/watch?v=bWiJZliu6Hw) · 12 min

**Punti chiave:**
- La Cina aveva appena approvato 11 nuovi reattori: quasi tutti **PWR convenzionali** (CAP1000 su licenza Westinghouse, Hualong One) più un HTR-PM.
- **HTR-PM di Shidaowan**: acceso a fine 2022. Nel 2024 un test ha mostrato che si raffredda senza pompe. Il motivo è la **bassa densità di potenza** e la piccola taglia, non il letto di sfere in sé. Concetti simili esistono in Occidente (X-energy, USNC).
- **Spegnersi da soli** lo fanno ormai tutti i reattori. La novità è **raffreddarsi da soli**.
- **Reattore al torio a sali fusi**: è un prototipo piccolo. Per taglie commerciali servirà comunque acqua per smaltire il calore. Il torio **non** contiene più energia dell'uranio se si confronta con un ciclo veloce. I vantaggi sono abbondanza, minore rischio di proliferazione e meno attinidi. I problemi: è fertile e non fissile, quindi l'economia neutronica è più stretta, e c'è il **protoattinio-233** che assorbe neutroni.
- La Cina costruisce anche il **CFR-600** al sodio. Molte tecnologie sono di origine europea: la ricerca sul sodio a Brasimone con il programma francese Phénix/Superphénix.

**Verifica della redazione:**
- ✅ Prova di raffreddamento passivo dell'HTR-PM riportata dalla stampa tecnica nel 2024.
- 🟡 Numeri di reattori in esercizio e in costruzione in Cina: aggiornare con PRIS.

**Nel manuale**: §3, §23.

#### 24.3.8 "Il nucleare di IV generazione: made in Italy a Brasimone"
🔗 [youtube.com/watch?v=9KIGD-6C0eg](https://www.youtube.com/watch?v=9KIGD-6C0eg) · 35 min · girato al Centro ricerche ENEA del Brasimone (BO), con newcleo · (scheda basata su circa la prima metà del video)

**Punti chiave:**
- newcleo investe nel centro **50 milioni di euro, che diventeranno 90 entro il 2030**. Circa 30 persone newcleo stabili e 65–70 ricercatori ENEA, con 200–250 accessi al giorno durante i lavori.
- **Perché il piombo**: alta temperatura, pressione atmosferica (tubazioni più sottili), nessuna moderazione dei neutroni (chiusura del ciclo) e nessuna reazione violenta con acqua e aria, a differenza del sodio.
- **Problemi**: il piombo è opaco, quindi le ispezioni sono difficili, e **corrode gli acciai** ad alta temperatura. Servono rivestimenti e acciai speciali, ed è esattamente quello che si prova a Brasimone.
- **Impianti**: **CIRCE** (piombo-bismuto, circa 1 MW, simula il sistema primario con generatore di vapore e pompa), prove di corrosione, e **PRECURSOR**: simulatore non nucleare da **10 MW** con circa **90 t di piombo**, turbina e connessione alla rete, atteso per **fine 2026**.
- **Piombo o piombo-bismuto**: il piombo-bismuto fonde a 125 °C (contro 327 °C) ma produce molto più **polonio-210** ed è costoso. Il piombo è più economico e meno corrosivo a parità di temperatura.
- **Scala**: prototipo LFR-30 (~30 MWe, ~190 MWt) in Francia; versione commerciale LFR-200 (~200 MWe, ~550 MWt) con vessel di circa 6 m di diametro.
- Il PEC, reattore costruito negli anni '80 e mai acceso, è il simbolo di un'occasione persa.
- Il centro ha aperto nuove posizioni per ricercatori, tesisti e dottorandi.

**Verifica della redazione:**
- 🟡 Cifre di investimento e tempi sono dichiarazioni degli intervistati, da confrontare con comunicati ENEA e newcleo.
- Ricordare il quadro più ampio: la stampa ha riportato anche difficoltà finanziarie e ridimensionamenti di newcleo ([L'Espresso](https://lespresso.it/c/economia/2025/10/14/nucleare-dubbi-benefici-aumento-costi-energia-atomica/57500)), da verificare con fonti aggiornate.

**Nel manuale**: §3, §17, §21.5, §23.

#### 24.3.9 "Visita all'ex centrale nucleare di Caorso"
🔗 [youtube.com/watch?v=c8rhqExxEL4](https://www.youtube.com/watch?v=c8rhqExxEL4) · 13 min · visita con Sogin

**Punti chiave:**
- Connessione alla rete nel 1978, esercizio commerciale dal 1981, un **record di operatività** nel 1984. Fermata per manutenzione nell'ottobre 1986, mai riavviata, chiusa definitivamente nel 1990.
- Costo indicato: 300 miliardi di lire (circa 1,5 miliardi di euro di oggi, secondo l'autore). Secondo l'autore, senza lo stop potrebbe essere in esercizio fino al 2050 e oltre.
- **BWR** da circa 860–890 MWe, raffreddato con acqua del Po senza torre evaporativa (il sito era predisposto per un raddoppio).
- **Barre di controllo a croce inserite dal basso** (spiegazione al §20.5).
- **Contenimento di tipo Mark II** (Fukushima aveva il Mark I).
- Oggi il sito ospita depositi temporanei: due per la bassa attività e uno per la media attività, adeguati agli standard moderni, con drenaggi, impianto antincendio, monitoraggio dell'aria e controllo dell'umidità. I fusti hanno taglie da 220 a 440 litri.
- **Sala controllo** analogica, a leve. Anche oggi si mantengono indicatori analogici come ridondanza.
- **Ricarica** del combustibile sotto battente d'acqua, che scherma la radiazione.
- **Perché il mondo preferisce i PWR**: radioattività confinata nel primario e regolazione con acido borico, che permette ampie manovre di potenza.
- Dosimetro a zero dopo oltre due ore di visita.
- Dati d'epoca sulle opere civili (vedi §21.6.8).

**Verifica della redazione:**
- ✅ Le date sono coerenti con PRIS e WNA.
- 🟡 Il costo in euro attuali è una stima dell'autore. La potenza netta di Caorso nei database è 860 MWe.

**Nel manuale**: §3, §17, §20.5, §21.6.8.

#### 24.3.10 "Capire la fissione: i moderatori neutronici"
🔗 [youtube.com/watch?v=wt84YZ52bSc](https://www.youtube.com/watch?v=wt84YZ52bSc) · 13 min

**Punti chiave:**
- Il moderatore **favorisce** le fissioni rallentando i neutroni, non le frena.
- **Analogia del biliardo**: un neutrone perde più energia urtando nuclei di massa simile.
- Rassegna degli elementi leggeri: **idrogeno** (il migliore, ma cattura neutroni, quindi serve arricchimento), **deuterio** (cattura quasi nulla, quindi basta uranio naturale, come nei CANDU; ad esempio Cernavoda in Romania), elio (gas troppo rarefatto), litio (assorbe neutroni; serve per produrre trizio nella fusione), **berillio** (buono ma tossico e costoso), boro (assorbitore: barre di controllo e acido borico), **carbonio/grafite** (l'ultimo moderatore utile).
- Senza moderatore si ottengono i **reattori veloci** a elio, sodio o piombo, quest'ultimo con nuclei oltre 200 volte più pesanti del neutrone.

**Verifica della redazione:** ✅ Contenuto corretto e didatticamente molto efficace. È la base del §20.4.

#### 24.3.11–13 Il corso dell'ing. Marco de Pietra (tre lezioni)
🔗 [Fisica](https://www.youtube.com/watch?v=_t4bgOHFnRE) · [Cinetica](https://www.youtube.com/watch?v=wcsAhPQqXOQ) · [Termoidraulica](https://www.youtube.com/watch?v=WuJe-vtroAA) · in tutto circa 6 h 20 min

Corso tecnico di un ex operatore della centrale di Trino: dalla radioprotezione alla massa critica, dalla cinetica allo xeno, fino alla temperatura al centro della pastiglia di un AP1000 e alle testimonianze di sala manovra. **Sintesi completa al §20.10–20.23**, con sei esercizi rifatti e le correzioni ai lapsus segnalate.

**Verifica della redazione:** ✅ impostazione e formule corrette (teoria della diffusione a un gruppo, cinetica a un gruppo di ritardati). ✏️ Alcuni lapsus orali o di trascrizione sono stati corretti (frazione dei ritardati, densità del B₄C, coseno medio di scattering, Δk dell'esempio). ⚠️ Le opinioni sul modello LNT e sull'ordine esecutivo USA sono del docente; il quadro normativo europeo resta basato sull'LNT.

### 24.4 Catalogo dei video da trascrivere nelle prossime versioni

| Video | Durata | Capitolo del manuale |
|---|---|---|
| [Lezioni: cinetica e termoidraulica](https://www.youtube.com/watch?v=xnzpXf8YHYk) | 2 h 01 | §20 |
| [Come si manovra un reattore? Con un operatore nucleare](https://www.youtube.com/watch?v=5U6U4vYuCYw) | 2 h 10 | §9, §20.5 |
| [Visita a Onkalo, primo deposito geologico](https://www.youtube.com/watch?v=R-ox22dLhHM) | 26 min | §12.3 |
| [Visita alla centrale di Chinon](https://www.youtube.com/watch?v=ZLucClU2plo) | 30 min | §3, §9 |
| [Reattori ENEA della Casaccia](https://www.youtube.com/watch?v=y15YXgOVTuA) | 26 min | §17 |
| [Torino nucleare: laboratori newcleo](https://www.youtube.com/watch?v=j73Q6tHp-8M) | 37 min | §23 |
| [Intervista a Stefano Buono (newcleo)](https://www.youtube.com/watch?v=rk4m3U-aJbU) | 15 min | §17, §23 |
| [SMR: sono una bolla? Il parere di un esperto](https://www.youtube.com/watch?v=D1sLTflzL4I) | 11 min | §16, §23 |
| [SMR: il Nuward di EDF](https://www.youtube.com/watch?v=89r2Pu1oj8w) | 7 min | §16 |
| [I segreti dell'uranio francese — Orano](https://www.youtube.com/watch?v=6HEk6m4PhiY) | 9 min | §12, §14 |
| [Deposito nazionale: intervista all'AD di Sogin](https://www.youtube.com/watch?v=CoAQkBfqP70) | 8 min | §17.2 |
| [Rifiuti: fallimento tedesco, dominio francese, incoerenza italiana](https://www.youtube.com/watch?v=85FgRkvlN7s) | 5 min | §12, §17 |
| [Rubbiatron: perché non abbiamo costruito il reattore "perfetto"?](https://www.youtube.com/watch?v=ViDmesUrNr4) | 10 min | §23.3 |
| [Graphicore e lo smantellamento delle centrali](https://www.youtube.com/watch?v=FyYlHaMq8qA) | 6 min | §15, §23.3 |
| [Reattori nucleari per le navi: newcleo alla Biennale](https://www.youtube.com/watch?v=JxrDxNrY1EA) | 10 min | §23.3 |
| [Tutto sulla fusione: diagnostica ed elettromagnetismo](https://www.youtube.com/watch?v=0p9LTkihWJM) | 15 min | §16.4 |
| [Tutto sulla fusione pt. 3: Test Blanket System](https://www.youtube.com/watch?v=UEyyXinkYIA) | 12 min | §16.4 |
| [Cosa prevede davvero il ddl? Con Carlo Stagnaro](https://www.youtube.com/watch?v=V72vBWjvo0o) | 1 h 36 | §17.3 |
| [La tier list dei reattori, con Leonardo Mariano](https://www.youtube.com/watch?v=PpYBEKtkCnY) | 1 h 51 | §3 |
| [World Nuclear Summit 2026 — Europe's Nuclear Renaissance](https://www.youtube.com/watch?v=iyjobqN5YGU) | 11 min | §16 |
| [Nuclear Advisory: i consulenti nucleari italiani](https://www.youtube.com/watch?v=CBfUdEnGbhE) | 10 min | §9, §17.4 |
| [Visita l'area più radioattiva d'Italia](https://www.youtube.com/watch?v=kLNkqvRimEc) | 4 min | §8 |

> Restano circa 140 video più vecchi non ancora catalogati, tra cui probabilmente le spiegazioni di base del canale (incidenti, generazioni di reattori, radioattività). Saranno l'oggetto della prossima tornata.

---
## 25. Le lezioni del MIT: cosa aggiungono al manuale

### 25.1 Le fonti

Questo capitolo sintetizza le trascrizioni di corsi pubblicati su **MIT OpenCourseWare** (licenza Creative Commons BY-NC-SA: uso non commerciale con attribuzione). Il testo è ricavato dai sottotitoli inglesi, con le traduzioni italiane come supporto.

| Corso | Docente / anno | Lezioni lette | Temi usati nel manuale |
|---|---|---|---|
| **22.01** *Introduction to Nuclear Engineering and Ionizing Radiation* | Prof. Michael Short (con l'intervento di Jake Hecla sul viaggio a Chernobyl) | 20 su 26 | Costruzione ed esercizio, transitori, Chernobyl, danno da radiazione, dosi, rischio, ormesi, usi non energetici |
| **22.091** *Nuclear Reactor Safety* | Prof. Andrew Kadak, 2008 | 6 su 6 | Analisi di sicurezza, incidenti di progetto, sistemi di emergenza, regolazione NRC, questioni aperte |
| **22.04** *Social Problems of Nuclear Energy* | Lezione 1 | 1 | Storia del nucleare 1900–1960 |
| **22.033** *Nuclear Systems Design Project* ("Nonconventional Reactors") | Lezioni e presentazioni degli studenti | 5 su 8 | Reattori non PWR/BWR, calore di processo, idrogeno |
| *Nuclear Technology 101* | Lezione introduttiva | 1 | Energia di legame, fissione e fusione |

**Metodo.** Data la mole (circa 1,8 milioni di caratteri), le lezioni sono state lette tramite **estratti delle parti tecniche**: le frasi con dati, numeri e concetti chiave. Le lezioni di 22.01 su trasporto e diffusione dei neutroni sono state solo scorse, perché ripetono teoria già coperta dal corso de Pietra (§20.10–20.23). Alcuni corsi hanno 10–15 anni: i dati sul parco reattori e sulle norme sono segnalati come **datati** quando lo sono. Restano i soliti simboli: ✏️ correzioni, ⚠️ opinioni o dati contestati, 🟡 da verificare.

---

### 25.2 La sicurezza operativa secondo il corso 22.091 (Kadak)

#### 25.2.1 L'idea di fondo: dalla fisica alle regole di esercizio

Il corso segue una catena logica che un progettista dovrebbe tenere sempre presente:

**fisica del nocciolo → asportazione del calore → analisi di sicurezza → base di progetto (*design basis*) → specifiche tecniche di esercizio → cosa può e non può fare l'operatore in sala controllo**

Kadak insiste su un punto che va oltre la tecnologia: reattori identici, dello stesso tipo e della stessa tecnologia, possono avere prestazioni di sicurezza molto diverse. La differenza la fa la **cultura della sicurezza** dell'organizzazione che li gestisce. È una conferma, da parte di un esperto del settore, del giudizio dato al §8.3.

#### 25.2.2 Parametri tipici di un PWR da circa 1.000 MWe (dati del corso, unità USA convertite)

| Parametro | Valore |
|---|---|
| Elementi di combustibile | circa 190–200, disposti in pianta quasi cilindrica (4 circuiti) |
| Portata del refrigerante | circa 138 milioni di libbre/ora (circa 17.400 kg/s) |
| Salto di temperatura medio nel nocciolo | circa 60 °F (circa 33 °C) |
| Durata del ciclo | 18–24 mesi (un tempo 12 mesi) |
| Quota di energia dal plutonio a fine vita dell'elemento | circa 30% |
| Arricchimento | da 0,7% naturale a 3–5% |
| Energia per fissione | circa 200 MeV |

✏️ **Densità energetica: due numeri diversi, entrambi corretti.** Nel corso 22.091 si dice che l'uranio vale "circa 28.000 volte" il carbone. Nel corso 22.01 si dice "3,5 milioni di volte". Il primo confronto riguarda il combustibile per reattori ad acqua leggera così com'è usato, cioè ossido poco arricchito, di cui si fissiona solo una parte. Il secondo riguarda l'U-235 puro, fissionato completamente. Nel manuale conviene citare entrambi, spiegando la differenza.

#### 25.2.3 Cinetica e controreazioni: tre idee nuove rispetto al capitolo 20

- **Sei gruppi di neutroni ritardati**: circa 20 precursori, raggruppati per calcolo in sei famiglie con emivite tra circa 0,2 e 55 secondi. È la versione "da progetto" del modello a un gruppo usato nel §20.15.
- **Non tutti i combustibili sono ugualmente facili da controllare**: la frazione di ritardati è circa 0,65% per l'U-235, ma molto più bassa per **U-233 e Pu-239**. I reattori al plutonio (veloci) o al torio (che producono U-233) hanno quindi meno margine di controllo: è un argomento tecnico raramente citato nel dibattito sul torio (§24.3.7).
- **L'esempio di Peach Bottom 1** (reattore a gas ad alta temperatura): abbassando di 68 °F la temperatura dell'elio in ingresso, la potenza sale a circa il **112%**, poi l'effetto Doppler del combustibile la stabilizza a un nuovo livello. È la dimostrazione numerica che un nocciolo ben progettato "si autoregola".
- **Il limite al valore di ogni singola barra**: uno degli incidenti di progetto è l'**espulsione di una barra di controllo**. Il valore di reattività di ogni barra va quindi limitato, in modo che la sua uscita improvvisa non danneggi più di una quota prestabilita di combustibile.
- **Rottura di una linea vapore**: aggiunge acqua più fredda al nocciolo e quindi **reattività positiva** (confermato anche da de Pietra, §20.21.4).
- **Boro e coefficiente del moderatore**: nei PWR la concentrazione massima di boro disciolto è limitata, perché troppo boro può rendere positivo il coefficiente di temperatura del moderatore.

#### 25.2.4 I sistemi di emergenza (ECCS) di un PWR e di un BWR

| Sistema | Funzione | Tipo |
|---|---|---|
| **Accumulatori** | Serbatoi d'acqua borata pressurizzati con azoto: si scaricano da soli nel primario quando la pressione crolla | **Passivo** |
| Iniezione ad alta pressione | Rabbocco per piccole rotture | Attivo (pompe) |
| Iniezione a bassa pressione | Allagamento del nocciolo per grandi rotture | Attivo |
| Serbatoio d'acqua borata di ricarica (RWST) | Riserva d'acqua per le iniezioni e lo spegnimento | — |
| **Ricircolo dal pozzetto** (*sump*) | Quando la riserva è finita, l'acqua raccolta sul fondo del contenimento viene ripompata nel nocciolo | Attivo |
| **Spruzzatori del contenimento** (*spray*) | Abbassano pressione e temperatura e "lavano" lo iodio e gli altri radionuclidi dall'atmosfera del contenimento | Attivo |
| BWR: **piscina di soppressione** (toro) | Il vapore di una rottura viene condensato in una grande vasca d'acqua a ciambella | Passivo |
| BWR: **depressurizzazione automatica** (ADS) | Abbassa la pressione del vessel per permettere l'uso dei sistemi a bassa pressione | Attivo/automatico |

#### 25.2.5 I criteri della sicurezza "all'americana"

- **"Ragionevole garanzia", non rischio zero**: la norma USA (10 CFR 50) chiede una *reasonable assurance* di protezione della salute pubblica. È la stessa filosofia dell'ALARP britannico, scritta in modo diverso.
- **Criteri generali di progetto** (Appendice A del 10 CFR 50), tra cui:
  - il **criterio del guasto singolo**: ogni funzione di sicurezza deve essere garantita anche se un componente qualsiasi si guasta;
  - la **protezione intrinseca del reattore**: le controreazioni nucleari devono compensare da sole i rapidi aumenti di reattività.
- **LOCA di progetto**: rottura "a ghigliottina a doppia estremità" della tubazione più grande del primario (diametro 24–36 pollici, cioè circa 60–90 cm), con l'acqua che esce da entrambi i monconi. Si analizza un intero spettro di rotture, dalla più piccola alla più grande, in posizioni diverse. Le regole di calcolo storiche sono quelle dell'Appendice K, con modelli conservativi.
- **Classi di incidente da 1 a 9**: da perdite banali dentro il contenimento fino agli incidenti oltre il progetto.
- **Zone attorno al sito**:
  - **zona a bassa popolazione**: chi si trova al suo confine per tutta la durata di un rilascio non deve superare **25 rem** (0,25 Sv);
  - **piani di evacuazione** fino a circa **10 miglia** (16 km);
  - **zona di sorveglianza degli alimenti** (*ingestion pathway*) fino a circa **50 miglia** (80 km).

  🟡 Sono i valori USA. Per gli SMR si discute di ridurli (§11.3).
- **Barriere di confinamento** viste dal lato del rilascio: pastiglia ceramica (trattiene gran parte dei prodotti di fissione), guaina, circuito primario, contenimento.

#### 25.2.6 Come funziona la regolazione negli Stati Uniti (vista dal corso)

| Strumento | Cosa fa |
|---|---|
| **10 CFR Part 50** | Percorso storico in due tempi: permesso di costruzione, poi, a cantiere quasi finito, licenza di esercizio con il rapporto finale di sicurezza |
| **10 CFR Part 52** | Percorso moderno: progetto certificato e **licenza combinata** di costruzione ed esercizio. Riduce l'incertezza per chi investe |
| **Atomic Safety and Licensing Board** | Collegio di tre membri (un giurista, un tecnico nucleare, un esperto ambientale) che decide sulle contestazioni degli oppositori al rilascio di una licenza |
| **Part 21** | Obbligo di segnalare all'NRC ogni difetto che potrebbe riguardare anche altri impianti, non solo il proprio |
| **Lettere 50.54(f)** | L'NRC può chiedere all'esercente di dimostrare perché deve continuare a operare |
| **Specifiche tecniche** (capitolo 16 del rapporto di sicurezza) | Limiti di esercizio: potenza, temperature, sistemi che devono essere disponibili |
| **Codici di calcolo** | Ogni codice usato nell'analisi di sicurezza deve essere approvato dall'NRC |
| **Documentazione della base di progetto** | Ogni impianto deve mantenere aggiornato il pacchetto con lo stato attuale e tutte le ipotesi delle analisi di incidente |
| **Reactor Oversight Process** | Sorveglianza "informata dal rischio e basata sulle prestazioni": indicatori come gli SCRAM non programmati, l'indisponibilità dei sistemi di sicurezza, le funzioni di sicurezza perse |
| **Provini di sorveglianza** | Ogni vessel ha capsule con campioni dello stesso acciaio e delle stesse saldature, estratte periodicamente per misurare l'infragilimento (§21.3) |

🧭 **Spunto per l'Italia e per il BIM.** La "documentazione della base di progetto", che va mantenuta aggiornata per 60–80 anni insieme alla gestione della configurazione, è esattamente ciò che un modello informativo ben gestito può garantire. È l'argomento più forte per collegare il nucleare a BIM News (§15).

#### 25.2.7 Le questioni di sicurezza ancora aperte (lezione 24, quadro NRC 2008)

1. **Infragilimento del vessel e shock termico in pressione** (*pressurized thermal shock*, PTS). Il caso più delicato è un vessel infragilito, sotto pressione, investito improvvisamente da acqua fredda di emergenza. **Il caso Yankee Rowe**, raccontato da Kadak, che vi lavorava:
   - per il rinnovo della licenza oltre i 40 anni servivano dati sul vessel, e si usarono quelli di un reattore belga costruito con lo stesso acciaio nello stesso periodo;
   - per attenuare lo shock la temperatura dell'acqua di emergenza fu alzata a circa 120 °F (circa 49 °C);
   - si dimostrò per via probabilistica che l'evento aveva una frequenza dell'ordine di 10⁻⁸;
   - un'ispezione del vessel sarebbe costata circa 28 milioni di dollari, difficili da giustificare per un impianto da 185 MW.

   Contromisure diffuse nel settore: **noccioli "a bassa fuga"** (si sistemano gli elementi più freschi al centro per ridurre i neutroni che colpiscono il vessel) e **ricottura** termica del vessel (praticata in Russia e in Belgio), che può dare circa 10 anni di vita in più.
2. **Intasamento del pozzetto di ricircolo**. Dopo un LOCA, isolanti e detriti trascinati dall'acqua possono intasare le griglie di aspirazione e arrivare persino al nocciolo. È una questione nota dal 1979 e ancora aperta nel 2008 (Generic Letter 85-22, Bulletin 2003-01). 🧭 È un tipico problema "da ingegnere civile": dipende da materiali di isolamento, geometrie e manutenzione.
3. **Criccature nelle saldature in lega di nichel** (Alloy 600/82/182) per corrosione sotto sforzo in acqua primaria. Si inizia a ispezionare negli anni '90, con il caso di Point Beach (1994) sui penetranti dei meccanismi delle barre. È la stessa famiglia di problemi che ha portato a sostituire i tubi dei generatori di vapore con l'Alloy 690 (§21.4).
4. **Security dopo l'11 settembre** e **cultura della sicurezza** (*safety conscious work environment*: chi segnala un problema non deve temere ritorsioni).

---

### 25.3 Chernobyl spiegato al MIT (Short e Hecla)

Le due lezioni di 22.01 sono la ricostruzione più dettagliata presente nel materiale raccolto. Integrano il §8.2 e il §20.18.

#### 25.3.1 Le caratteristiche dell'RBMK che hanno reso possibile l'incidente

- **Moderato a grafite, raffreddato ad acqua bollente, a canali**: ogni gruppo di combustibile sta in un proprio tubo in pressione. Non c'è un grande vessel (Hecla osserva che l'URSS evitava i grandi recipienti in pressione, difficili da produrre).
- **Nocciolo enorme**: circa **11,5 m di diametro**. Le parti lontane del nocciolo sono "neutronicamente disaccoppiate", e i rivelatori periferici non vedono le anomalie locali di potenza. Già nel **1982 l'unità 1 aveva subito una fusione locale** di alcuni canali.
- **L'acqua agiva più da assorbitore che da moderatore**, perché a moderare c'era già la grafite. Se l'acqua bolle, la potenza **sale**: coefficiente di vuoto positivo, particolarmente pericoloso **sotto circa il 20% della potenza**.
- **Barre di controllo con punta in grafite**: circa 15 cm di grafite all'estremità. Quando la barra scende, la punta sostituisce l'acqua (assorbitore) con grafite (moderatore) nella parte bassa del nocciolo, e nei primi secondi **aggiunge reattività invece di toglierla**. Le barre impiegavano **7–10 secondi** per l'inserimento completo.
- **Circa 200 barre**, con l'obbligo di tenerne un numero minimo sempre inserito (la cifra citata in lezione è 30) 🟡.
- **Uranio poco arricchito**: circa 2% 🟡 (in lezione si citano valori fino all'1,2% come minimo teorico).
- **Nessun edificio di contenimento** come quelli occidentali.

#### 25.3.2 La sequenza (26 aprile 1986)

1. **Il test**: verificare che la turbina, rallentando dopo lo stacco del vapore, producesse abbastanza elettricità per alimentare le pompe (circa 40 MW ciascuna) nei **60–70 secondi** necessari all'avvio dei diesel. Il test era obbligatorio per legge prima della messa in servizio, ma non era mai stato fatto dal 1983.
2. **Il ritardo**: il gestore della rete chiese di restare a piena potenza per ore in più (in lezione: circa 6 ore 🟡). Nel frattempo si accumularono i precursori dello xeno.
3. **Il crollo**: durante la discesa la potenza cadde a circa **30 MW termici** (contro i 3.200 nominali). Gli operatori estrassero quasi tutte le barre, ben oltre i limiti, per risalire a circa **200 MW**. Il reattore era tenuto "spento" solo dallo xeno.
4. **01:23:40**: viene premuto il pulsante di spegnimento di emergenza (AZ-5). Le punte di grafite entrano, la potenza locale esplode, l'acqua bolle, il coefficiente di vuoto spinge ancora. La potenza sale di **decine, forse cento volte** il valore nominale in pochi secondi.
   - ✏️ Le due lezioni danno stime diverse (circa 100 volte secondo Short, 10–20 volte la potenza massima secondo Hecla): le ricostruzioni ufficiali stesse hanno incertezze ampie.
5. **Esplosione di vapore**: solleva lo scudo superiore del reattore (Hecla cita circa 2.000 t), poi pochi secondi dopo un'**esplosione di idrogeno**. Ne seguono l'incendio della grafite e l'espulsione di combustibile.
6. **La scoperta**: l'URSS tace. La contaminazione viene rilevata su lavoratori di una centrale **svedese** (Forsmark), che prima cercano il guasto nel proprio impianto.

✏️ **Correzione**: in una lezione si dice che lo xeno-135 ha un'emivita di "circa 5 giorni". È di circa **9,1 ore** (§20.18).

#### 25.3.3 Le conseguenze radiologiche e il sito oggi

- I radionuclidi più rilevanti per la salute pubblica sono lo **iodio-131** (tiroide, soprattutto nei bambini, attraverso il latte) e il **cesio-137** (30 anni di emivita, chimicamente simile a sodio e potassio, quindi entra nella catena alimentare). Tutto lo xeno del nocciolo fu rilasciato.
- I dati sui **tumori della tiroide** dopo Chernobyl sono tra le principali fonti statistiche sul rischio da iodio radioattivo.
- **I soccorritori**: i pompieri e gli operatori sul tetto ricevettero in pochi minuti dosi letali. Le dosi locali erano di diversi sievert l'ora.
- **Il sito visitato da Hecla** (circa 2015–2016):
  - circa 3.000 persone ci lavorano ogni giorno;
  - il **New Safe Confinement**, un arco d'acciaio su rotaie fatto scorrere sopra il sarcofago, è più alto della Statua della Libertà;
  - le dosi in alcuni punti visitati sono scese dall'ordine di 5–10 rem/h durante l'incidente a circa 10 mrem/h;
  - Pripyat viene progressivamente riconquistata dalla vegetazione;
  - l'ospedale n. 126 conserva ancora punti contaminati.
- ✏️ Nella lezione si dice che "l'unità 2 è stata spenta nel 2000". Secondo le fonti ufficiali l'**unità 2 fu fermata nel 1991** dopo un incendio, l'**unità 1 nel 1996** e l'**unità 3 nel dicembre 2000**.

#### 25.3.4 Un incidente poco noto: Kyshtym (1957)

Nella lezione 33 Short cita l'**esplosione di Kyshtym** (impianto di Mayak, Urali, 1957): un serbatoio di rifiuti ad alta attività esplose per cause **chimiche**, con una potenza stimata di circa 70–100 t di TNT, contaminando la cosiddetta "traccia radioattiva degli Urali orientali". La considera il **terzo peggior incidente nucleare** dopo Chernobyl e Fukushima. Riguardò un impianto militare di produzione del plutonio, non una centrale elettrica. 🟡 Classificato livello 6 nella scala INES.

---

### 25.4 Materiali sotto irraggiamento (Short, lezioni 27 e 29)

Approfondisce il §21 dal punto di vista della **scienza dei materiali**.

#### 25.4.1 Come la radiazione danneggia un metallo

1. **Cascata di spostamenti**: un neutrone veloce (MeV) cede a un atomo del reticolo un'energia fino a circa 100 keV. Questo ne sposta a sua volta altri. Per un istante brevissimo una sacca di 3–5 nanometri raggiunge temperature dell'ordine di **10.000 K**.
2. **Difetti puntuali**: lacune (atomi mancanti) e interstiziali (atomi fuori posto).
3. **Aggregati**: le lacune si raggruppano in **cavità** (*voids*), gli interstiziali in anelli di dislocazione.
4. **Effetti macroscopici**:
   - **rigonfiamento** (*void swelling*): tubi che aumentano diametro e lunghezza fino al 20–30%. Se le barrette si gonfiano e si avvicinano, schiacciano il canale del refrigerante;
   - **indurimento e infragilimento**: le dislocazioni create dalla radiazione "si ingorgano" (*dislocation traffic jam*), il materiale diventa più duro ma meno duttile, e la **temperatura di transizione duttile-fragile sale**. È esattamente il problema del vessel (§21.3, §25.2.7);
   - **elio interno**: le reazioni (n, α) producono elio, che si raccoglie nelle cavità e ai bordi dei grani e infragilisce;
   - l'esempio di un elemento di un reattore veloce russo al sodio: al momento di estrarlo si scopre che le parti metalliche si rompono "come vetro". Spesso il danno si scopre solo al momento di smontare.

#### 25.4.2 La misura del danno: il DPA

Il **DPA** (*displacements per atom*) conta quante volte, in media, ogni atomo è stato spostato dalla sua posizione. Molti atomi tornano al loro posto, quindi non misura direttamente il danno residuo.

| Applicazione | DPA a fine vita (ordine di grandezza dal corso) |
|---|---|
| Componenti dei reattori ad acqua leggera | ~10 |
| Reattori veloci di progetto | centinaia |
| Reattore a onda viaggiante di TerraPower (concetto poi abbandonato) | ~500 |

**Il problema economico che ne deriva**, spiegato da Short:
- per qualificare un materiale a 500 DPA bisogna irraggiarlo in un reattore veloce di prova. Il riferimento citato è il BOR-60 russo, con circa 25 DPA/anno: servono **circa 20 anni**;
- un investitore dovrebbe aspettare 20 anni prima di iniziare a costruire e altri 20 per rientrare;
- anche la ripetibilità è un problema: esperimenti sullo stesso nichel, alla stessa temperatura e nello stesso reattore, ma con il 30% di intensità in meno, danno lo stesso rigonfiamento. La sola dose non basta a predire il comportamento.

🧭 **Lettura per il manuale**: è la ragione profonda per cui i reattori di quarta generazione arrivano lentamente. **Il collo di bottiglia non è la fisica del nocciolo, è la qualificazione dei materiali.** E per questo centri come Brasimone (§24.3.8) sono strategici.

#### 25.4.3 Radiolisi e corrosione

- La radiazione spezza le molecole d'acqua (**radiolisi**) in radicali e specie ossidanti (OH, H₂O₂, …). Il numero di specie prodotte per 100 eV di energia assorbita si chiama **valore G**.
- Esperimento citato: un campione metallico in acqua ad alta pressione e temperatura, con una zona irraggiata da protoni e una no, a meno di 100 micron di distanza. Lo **strato di ossido è visibilmente più spesso dove c'è radiazione**.
- **Contromisura**: si inietta **idrogeno disciolto** nel primario per spostare all'indietro le reazioni e ridurre le specie ossidanti. Nei VVER si citano circa 20–30 cm³ di idrogeno per kg d'acqua.

#### 25.4.4 Perché i reattori veloci usano refrigeranti che non bollono

Da 22.01, lezione 24: nei reattori **veloci** il refrigerante modera un po' i neutroni. Se bolle, lo spettro si "indurisce" e la reattività può **aumentare** (coefficiente di vuoto positivo). Per questo si scelgono refrigeranti con punto di ebollizione altissimo e reattori "a piscina", senza tubazioni che possano svuotarsi:
- sodio: circa 880 °C (✏️ in lezione "893 °C");
- piombo-bismuto: circa 1.670 °C;
- sali fusi: circa 1.400 °C.

Con piombo e sali, l'acciaio del reattore fonderebbe prima che il refrigerante bolla.

---

### 25.5 Dosi, rischio e il dibattito sulle basse dosi (Short, lezioni 30–34)

#### 25.5.1 Dal gray al sievert, in pratica

- **Fattori di peso per la radiazione**: 1 per fotoni ed elettroni; circa **20 per le particelle alfa**; per i neutroni dipende dall'energia, con un massimo intorno a 1 MeV. Il motivo: sopra circa 1–2 MeV la probabilità di interazione cala.
- Si calcola la dose a ogni tessuto, la si moltiplica per il fattore della radiazione, poi per il **fattore di peso del tessuto**, e si somma. Il risultato è la dose efficace al corpo intero.
- **Esempio della lezione**: con il radon, i figli di decadimento sono emettitori alfa inalati, quindi la dose si concentra sul polmone (nell'esempio 160 mSv equivalenti al polmone).
- **Limite per i lavoratori**: il corso cita i **50 mSv/anno** statunitensi (5 rem). ⚠️ In Europa e in Italia il limite è **20 mSv/anno** (Direttiva 2013/59/Euratom, D.Lgs. 101/2020): per il manuale vale il valore europeo.

#### 25.5.2 Gli effetti acuti (dosi alte, ricevute in breve tempo)

| Dose al corpo intero | Effetti (sintesi del corso) |
|---|---|
| < 0,25 Gy | Praticamente nessun effetto clinico |
| 1–2 Gy | Nausea, alterazioni del sangue |
| 2–5 Gy | Nausea, vomito, cefalea, poi una fase di apparente miglioramento e quindi la malattia conclamata |
| **~3,5 Gy** | **DL50**: dose letale per il 50% degli esposti **senza cure** |
| 3–6 Gy | Sindrome del midollo, mortalità elevata senza trattamento |
| > 10 Gy | Perdita di coscienza in minuti, esito quasi sempre fatale |

**Il tempo di comparsa del vomito** e degli altri sintomi è usato per **stimare la dose ricevuta** in un incidente quando non c'è un dosimetro, e quindi per decidere le cure.

#### 25.5.3 Fondo naturale e ordini di grandezza

- Circa **metà** della dose naturale media viene dal **radon**. Seguono raggi cosmici, terreno e corpo umano (potassio-40).
- **Una banana ≈ 0,1 µSv**: servirebbe circa un milione di banane per arrivare a 100 mSv.
- ✏️ In lezione si cita una soglia di "0,01 µSv" considerata trascurabile. Il riferimento internazionale per l'esenzione è **10 µSv/anno** (AIEA, Euratom): probabilmente un errore di trascrizione.

#### 25.5.4 LNT e ormesi: cosa dice davvero la scienza (lezione 34)

Short dedica un'intera lezione all'**ormesi** (l'ipotesi che basse dosi possano essere innocue o persino benefiche) con un approccio da laboratorio: divide la classe in due squadre, a favore e contro, e analizza gli studi. I punti emersi:

- **I dati di Hiroshima e Nagasaki** perdono significatività sotto qualche centinaio di mGy. Le dosi furono ricostruite a posteriori, perché nessuno portava un dosimetro. Analisi diverse della stessa popolazione (entro 3 km dall'ipocentro oppure tutti i sopravvissuti) danno conclusioni quasi opposte alle basse dosi, pur restando dentro gli intervalli di confidenza.
- **Studi sul radon nelle abitazioni** a livello di contea (circa 1.600 contee USA): mostrano una correlazione **negativa** tra radon e tumore del polmone, che i sostenitori dell'ormesi citano spesso. ⚠️ Nota della redazione: è lo studio di B. Cohen, criticato dalla comunità epidemiologica per la **fallacia ecologica** (dati medi di contea, non individuali, e il fumo non controllato a livello del singolo). Gli studi caso-controllo sul radon domestico, come le analisi raggruppate europee, mostrano invece un rischio crescente. Il radon è la seconda causa di tumore del polmone dopo il fumo secondo l'OMS.
- **Studi su topi**: risposta immunitaria più forte a dosi sotto 0,5 Gy, soppressa sopra 1 Gy. Sono campioni piccoli ed effetti grandi, da trattare con cautela.
- **La conclusione di Short**: alle dosi dell'ordine dei milligray **non ci sono prove sufficienti** per dire se la radiazione faccia male, bene o niente. La risposta razionale è accettare l'incertezza, non l'ansia.

🧭 **Posizione del manuale**: coerente con il §20.11. L'LNT è un **modello prudenziale di protezione**, non una legge dimostrata. L'ormesi è un'**ipotesi**, non un fatto accertato. Le norme europee restano basate sull'LNT.

#### 25.5.5 "Fiutare le sciocchezze nucleari": una checklist per valutare le fonti

Dalla lezione 32, in cui Short smonta un articolo divulgativo che citava 44 studi a sostegno di una tesi allarmistica. Le domande da farsi, utili per chiunque scriva o legga di nucleare:

1. **Quanto è grande il campione?** (uno studio su 29 persone non dimostra un aumento di tumori)
2. **C'è un gruppo di controllo** e sono stati controllati i fattori confondenti (fumo, età, esposizioni professionali)?
3. **Lo studio dice davvero quello che gli si attribuisce?** Spesso chi cita non ha letto l'originale.
4. **La dose è misurata o ricostruita?** In gray o in sievert? A quale organo?
5. **Quante volte e da chi è stato citato**, anche criticamente? Un articolo molto citato può esserlo perché è stato smentito.
6. **Il meccanismo proposto è fisicamente plausibile?**

🧭 Questa checklist si applica a tutte le fonti del manuale, comprese quelle favorevoli al nucleare.

---

### 25.6 La storia dalle origini (22.04 e 22.01)

| Anno | Evento | Nota dal corso |
|---|---|---|
| fine '800 | Il paradosso dell'età del Sole | Con le sole fonti note all'epoca il Sole sarebbe durato decine di milioni di anni, troppo pochi per la geologia: la soluzione era l'energia nucleare |
| 1919–1920 | Scoperta degli isotopi; **Arthur Eddington** intuisce che l'energia delle stelle è nucleare | Già nel 1920 prevede che quella energia potrà "illuminare il mondo" o distruggerlo |
| 1933 | **Leó Szilárd** concepisce la reazione a catena | Il corso gli attribuisce anche le idee di reattore, reattore autofertilizzante e ciclo chiuso del combustibile |
| 1934 | Esperimenti di **Fermi** sull'uranio bombardato con neutroni | — |
| dicembre 1938 | **Hahn e Strassmann**, con l'interpretazione di **Lise Meitner** e Otto Frisch, scoprono la fissione | — |
| marzo 1939 | **Joliot** dimostra che la fissione libera neutroni | Quindi la reazione a catena è possibile |
| 1939 | Lettera di Szilárd ed Einstein al presidente Roosevelt | — |
| 1942–1945 | Pila di Chicago, reattori di produzione di Hanford, Progetto Manhattan | Tutto in segreto |
| 1951 | **EBR-I**: prima elettricità nucleare | Era un reattore autofertilizzante |
| 1953 | **Atoms for Peace** (Eisenhower); prototipo navale Mark 1 | Inizio della propulsione navale, da cui deriva il PWR |
| 1957 | Kyshtym (Mayak) | §25.3.4 |
| 1960–1975 | Il "boom" degli ordini commerciali | — |
| 1975–2002 | Lungo declino negli USA | Dopo ogni incidente grave crollano le nuove messe in servizio |

🟡 **Dati datati**: la lezione 16 di 22.01 cita 99 reattori USA (circa 19–20% dell'elettricità) e circa 440 reattori nel mondo (14% dell'elettricità). Erano i dati di circa il 2016. Oggi la quota mondiale è intorno al **9%** (vedi §1 per i dati aggiornati). Il corso cita anche emissioni "75 volte inferiori al carbone e 35 volte inferiori al gas", ordini di grandezza coerenti con le stime IPCC sul ciclo di vita.

**Perché esistono i reattori autofertilizzanti** (dal corso): negli anni '50 e '60 si temeva che l'U-235 si esaurisse presto. Negli anni '60 si scoprirono molte più riserve, e l'urgenza calò. Lo stesso argomento è sviluppato al §24.3.5.

---

### 25.7 Fisica di base in poche righe (Nuclear Technology 101)

- **Energia di legame**: la curva dell'energia di legame per nucleone spiega perché si ottiene energia sia **fondendo** nuclei leggeri sia **spezzando** nuclei pesanti.
- **Fusione D-T**: deuterio più trizio danno elio-4 più un neutrone, con **17,6 MeV** per reazione. Serve confinare il plasma e portarlo a temperature dell'ordine di decine o centinaia di milioni di gradi.
- **Fissione**: circa **200 MeV** per evento. Poco per nucleone (circa 1 MeV), ma i nucleoni sono più di 200.
- **Quante generazioni servono**: con circa 2,5 neutroni per fissione bastano circa 35 generazioni per passare da una fissione alla potenza di un reattore. Senza i neutroni ritardati (§20.15) il controllo sarebbe impossibile.
- **Curiosità**: i generatori a radioisotopi (RTG) che alimentavano i fari sovietici nell'Artico, in zone inabitabili, con 10–20 anni di autonomia.

---

### 25.8 Progettare un reattore non convenzionale (22.033)

Il corso è un **progetto di sistema** svolto dagli studenti: un reattore non PWR/BWR che produce elettricità e **calore di processo** per idrogeno e biocarburanti. È una lezione di metodo prima che di tecnologia.

#### 25.8.1 La rassegna delle alternative (lezione 1)

| Tipo | Osservazioni del corso |
|---|---|
| **AGR** (gas CO₂, grafite) | Ricarica in marcia; la grafite si ossida nella CO₂ calda e richiede sistemi di raffreddamento dedicati; grande ingombro |
| **Letto di sfere (pebble bed)** | Sfere di circa 6 cm con centinaia di migliaia di particelle TRISO sotto il millimetro; raffreddamento per circolazione naturale. Restano incognite sulla tenuta meccanica delle sfere sotto il peso di quelle sovrastanti. Il prof. Kadak ne era un sostenitore |
| **VHTR** (altissima temperatura) | Obiettivi da 1.100 °C, probabilmente da ridurre a 900–950 °C per i limiti dei materiali |
| **CANDU** | Il moderatore freddo è un grande pozzo di calore di sicurezza. **L'acqua pesante vale circa il 25% del costo d'investimento.** Storia: dopo il test atomico indiano (1974; ✏️ in lezione "1973") il Canada interruppe la cooperazione |
| **RBMK** | Esempio negativo: coefficiente di reattività positivo |
| **Acqua supercritica** | Nessun cambio di fase, ciclo semplice, ma gravi problemi di corrosione dei materiali |
| **Sali fusi** | Corrosivi; centinaia di articoli di ricerca sui materiali |

**Vincolo realistico posto dal docente**: un progetto nuovo, anche se fisicamente perfetto, può impiegare decenni a ottenere una licenza.

#### 25.8.2 Il progetto finale degli studenti

| Scelta | Valore / motivazione |
|---|---|
| Tipo | **Reattore veloce refrigerato a piombo-bismuto (LBE)**, scelto per l'alta capacità termica del refrigerante. Il VHTR fu scartato perché troppo grande |
| Potenza | Da 750 a 1.000 MWt, obiettivo 1.200 MWt (circa 500 MWe) |
| Nocciolo | Ad anelli, 18 barre in carburo di boro, arricchimento a zone (20/15/10% dal basso verso l'alto e dal centro verso l'esterno) per appiattire il flusso; riflettore in MgO |
| Limite del refrigerante | Velocità dell'LBE ≤ **2,5 m/s**: oltre, corrosione ed erosione delle guaine. Densità circa 10.500 kg/m³, calore specifico circa 150 J/(kg·K) |
| Temperature | Uscita dal nocciolo circa 650 °C; secondario a **CO₂ supercritica** a circa 630 °C e 20 MPa; due turbine da circa 250 MWe |
| Combustibile | Temperatura massima circa 1.800 °C con il combustibile scelto. Con l'UO₂ l'analisi termica dava valori fisicamente impossibili, e da qui la scelta di un altro combustibile ad alta conducibilità |
| Limite di vita | Guaine limitate a circa **1,25 anni** dallo **scorrimento viscoso** (*creep*) a circa 700 °C: il problema dei materiali del §25.4 visto da un progettista |
| Calore di processo | Elio come fluido intermedio verso l'impianto a idrogeno (elettrolisi del vapore ad alta temperatura); accumulo termico in **cloruro di litio fuso** (circa 4.000 m³); scambiatori compatti a circuito stampato; leghe 617, 625 e Alloy 20 |
| Rifiuti | Il reattore è autofertilizzante ma **brucia attinidi minori**, utile per lo stoccaggio |

**La lezione di metodo** (lezione 3): nei sistemi con calore di processo il progetto va **dall'utente al nocciolo**, non viceversa. Prima si capisce a che temperatura serve il calore, poi si sceglie il reattore. Per l'idrogeno:
- l'**elettrolisi a bassa temperatura** perde circa 2/3 dell'energia nella conversione calore-elettricità;
- i **cicli termochimici** (zolfo-iodio, zolfo ibrido) richiedono circa **850 °C**.

🧭 È lo stesso approccio che un BIM manager usa con i requisiti informativi (EIR) del committente: si parte da cosa serve all'utente, non da cosa sa fare il progettista.

---

### 25.9 Non solo elettricità: gli altri usi della tecnologia nucleare

Dai corsi 22.01 (lezioni 2, 31 e 35):
- **Drogaggio del silicio per trasmutazione neutronica**: si irraggiano lingotti di silicio monocristallino per creare semiconduttori di tipo n. Fino a poco tempo fa copriva circa il 60% del bilancio operativo del reattore di ricerca del MIT.
- **Medicina nucleare**: diagnostica e terapia. Esempio: radiofarmaci che si legano al DNA delle cellule tumorali e concentrano la dose dove serve.
- **Irraggiamento degli alimenti**:
  - si sterilizza con dosi molto inferiori a quelle che servirebbero per "uccidere" tessuti complessi;
  - le particelle alfa non servono (penetrano pochi micron);
  - i protoni ad alta energia sono troppo costosi;
  - si usano gamma, elettroni o raggi X con energie tali da **non attivare** il cibo, cioè da non renderlo radioattivo.

  ⚠️ In Europa l'irraggiamento degli alimenti è regolato dalle Direttive 1999/2/CE e 1999/3/CE, con un elenco limitato di prodotti ammessi.
- **Zirconio e afnio**: lo zirconio delle guaine è quasi "trasparente" ai neutroni, ma in natura contiene il 3–4% di **afnio**, un forte assorbitore, che va separato. L'afnio è poi usato nelle barre di controllo.

---

### 25.10 Cosa cambia nel resto del manuale

| Capitolo | Integrazione dai corsi MIT |
|---|---|
| §4 Timeline | Szilárd 1933, fissione 1938, Joliot 1939, Atoms for Peace 1953, Kyshtym 1957 |
| §8 Sicurezza | Cultura della sicurezza (§25.2.1), Chernobyl dettagliato (§25.3), effetti acuti (§25.5.2) |
| §9–10 Controlli | Regolazione USA in pratica (§25.2.6) |
| §11 Localizzazione | Zone di emergenza USA (§25.2.5) |
| §20 Fisica | Sei gruppi di ritardati, frazione dei ritardati per U-233 e Pu-239, Peach Bottom (§25.2.3) |
| §21 Materiali | Danno da radiazione, DPA, radiolisi e idrogeno (§25.4) |
| §23 Futuro | La qualificazione dei materiali come collo di bottiglia della quarta generazione (§25.4.2); progetto LBE con calore di processo (§25.8) |
| §18 Risorse | MIT OpenCourseWare: 22.01, 22.04, 22.091, 22.033 |

> **Da approfondire**: le sei lezioni di 22.01 lette solo in parte (2, 3, 5–8, 12, 17–19, 21–23, 25) contengono teoria di base (stabilità nucleare, equazione Q, interazioni ione-materia, trasporto). Sono utili per un futuro "corso base" in appendice più che per l'articolo.

---

## 26. Le "generazioni" dei reattori: chi le ha definite e con quale criterio

### 26.1 Chi le ha inventate e perché

La suddivisione in generazioni non nasce da un ente normativo né da una legge. È una **classificazione di comodo** introdotta dal Dipartimento dell'Energia statunitense (DOE) tra il 2000 e il 2002, quando lanciò l'iniziativa "Generation IV". Insieme al **Generation IV International Forum** (GIF, inizialmente dieci paesi) pubblicò nel dicembre 2002 la *Technology Roadmap for Generation IV Nuclear Energy Systems* (GIF-002-00).

Lo scopo era **politico e programmatico**: dare un nome alla "prossima" famiglia di reattori da finanziare e collocarla in una storia ordinata. Per questo le generazioni precedenti sono state definite **a ritroso**. Il grafico della roadmap le dispone lungo un asse temporale dal 1950 al 2030:
- **Generazione I**: i prototipi (Shippingport, Dresden, Fermi I, Magnox);
- **Generazione II**: i reattori commerciali (PWR, BWR, CANDU, VVER/RBMK, AGR);
- **Generazione III**: i reattori ad acqua leggera avanzati (ABWR, System 80+, AP600, EPR);
- **Generazione III+**: i progetti evolutivi a breve termine;
- **Generazione IV**: sistemi descritti come molto economici, più sicuri, con pochi rifiuti e resistenti alla proliferazione.

### 26.2 Il criterio: né l'età né il tipo, ma la "maturità di progetto"

| Criterio | Conta? | Spiegazione |
|---|---|---|
| **Età dell'impianto** | ❌ No | Un reattore conserva la generazione del suo **progetto** anche se è stato costruito tardi o ha ottenuto proroghe. Un PWR di seconda generazione portato a 80 anni resta di seconda generazione, anche se è molto ammodernato |
| **Tipo di reattore** (PWR, BWR…) | ❌ Non da solo | Esistono PWR di generazione I (Shippingport), II (la maggior parte del parco), III (System 80+) e III+ (EPR, AP1000) |
| **Epoca e grado di maturità del progetto** | ✅ Sì | I: prototipi e dimostratori; II: prime serie commerciali standardizzate; III: evoluzione dei II con le lezioni di TMI e Chernobyl; III+: miglioramenti ulteriori di sicurezza ed economia; IV: tecnologie nuove ancora da dimostrare |
| **Obiettivi di sicurezza** (probabilistici) | ✅ Sì, implicitamente | Ogni salto di generazione riduce le frequenze stimate di danno al nocciolo e di rilascio (vedi §26.3) |
| **Ciclo del combustibile e obiettivi di sistema** | ✅ Per la IV | La quarta generazione è definita da **quattro aree di obiettivi**: sostenibilità (uso delle risorse e rifiuti), economicità, sicurezza e affidabilità, resistenza alla proliferazione e protezione fisica |

🧭 **In sintesi**: le generazioni sono **"ere tecnologiche"** definite a posteriori sulla base di progetto, obiettivi di sicurezza e ambizione tecnologica. Il confine tra III e III+ è il più sfumato e anche il più usato a fini commerciali: ogni fornitore tende a collocare il proprio reattore nella categoria più recente.

### 26.3 Le generazioni una per una

| Gen. | Periodo indicativo | Esempi | Cosa la caratterizza | Esempi italiani |
|---|---|---|---|---|
| **I** | anni '50–'60 | Shippingport (PWR, 1957), Dresden 1 (BWR), Fermi 1 (veloce), Magnox (UK), EBR-I | Prototipi e prime centrali dimostrative, spesso uniche nel loro genere; poca standardizzazione; analisi di sicurezza deterministiche e semplici | **Latina** (Magnox, 1963), **Garigliano** (BWR, 1964), **Trino** (PWR, 1964), tutte considerate di prima generazione 🟡 |
| **II** | 1965–1995 | La grande maggioranza del parco mondiale: PWR Westinghouse/Framatome, BWR GE (Mark I–III), CANDU, VVER-440/1000, RBMK, AGR | Serie commerciali standardizzate; sistemi di sicurezza **attivi** (pompe, diesel); vita di progetto 30–40 anni (oggi estesa a 60–80) | **Caorso** (BWR, 1978) |
| **III** | dalla metà degli anni '90 | ABWR (il primo a Kashiwazaki-Kariwa 6, 1996), System 80+, AP600 | Evoluzione delle II con le lezioni di TMI e Chernobyl: progetti certificati e standardizzati, controlli digitali, vita di progetto 60 anni, maggiore attenzione agli incidenti gravi | — |
| **III+** | dagli anni 2000 | EPR, AP1000, ESBWR, VVER-1200, APR-1400 (a volte classificato III), Hualong One, BWRX-300 (SMR) | Sistemi **passivi** o ridondanti, gestione degli incidenti con fusione del nocciolo (**core catcher**, ricombinatori di idrogeno, sfiato filtrato), resistenza all'impatto aereo, obiettivi probabilistici più stringenti | Progetto EPR di Enel e EDF, poi abbandonato con il referendum del 2011 |
| **IV** | dimostratori dal 2030 circa | **Sei sistemi GIF**: gas veloce (GFR), piombo (LFR), sali fusi (MSR), sodio (SFR), acqua supercritica (SCWR), altissima temperatura (VHTR) | Spettri veloci o temperature elevate, cicli chiusi, calore di processo, sicurezza intrinseca. Alcuni concetti esistono da decenni (sodio dagli anni '50) ma non hanno mai avuto una diffusione commerciale | Ricerca: ENEA Brasimone (LFR), newcleo |

### 26.4 I numeri della sicurezza tra le generazioni

Gli obiettivi probabilistici di sicurezza mostrano bene il salto da una generazione all'altra:
- **Frequenza di danno al nocciolo** (*core damage frequency*, CDF);
- **Frequenza di grande rilascio** (*large release frequency*, LRF).

| Generazione | CDF tipica (per reattore e per anno) | LRF | Fonte / nota |
|---|---|---|---|
| II (stime originali di progetto) | 10⁻⁴ – 10⁻⁵ | ~10⁻⁵ – 10⁻⁶ | Molti impianti hanno migliorato questi valori con modifiche successive 🟡 |
| III / III+ | **< 10⁻⁵** (spesso dichiarate 10⁻⁶ – 10⁻⁷) | **< 10⁻⁶** | Requisiti dei principali gestori europei (**European Utility Requirements**, EUR) e obiettivi della NRC per i nuovi reattori; valori dichiarati dai fornitori, da verificare caso per caso 🟡 |
| III+ (approccio europeo) | — | Rilasci "praticamente eliminati" | Obiettivi WENRA per i nuovi reattori (2010): le sequenze che possono portare a grandi rilasci precoci devono essere **praticamente eliminate** |

Uno studio dell'OCSE-NEA confronta proprio questi indici per mostrare come la sicurezza sia migliorata dalla generazione I alla III ([NEA, *Comparing Nuclear Accident Risks with Those from Other Energy Sources*](https://www.oecd.org/nuclear-energy/comparing-nuclear-accident-risks-with-those-from-other-energy-sources_9789264097995-en)).

⚠️ **Cautela**: queste sono **stime probabilistiche** da analisi PSA, sensibili alle ipotesi e agli eventi considerati (sismi, inondazioni, errori umani). Non sono misure. Fukushima ha mostrato che gli eventi esterni possono pesare più del previsto.

### 26.5 E gli SMR? Non sono una generazione

"SMR" (*small modular reactor*) indica la **taglia** (fino a circa 300 MWe) e il **metodo costruttivo** (modulare, in fabbrica), non una generazione.
- Un **BWRX-300** o un **NuScale** sono reattori ad acqua leggera di **III+**.
- Un **Natrium** (sodio), un **Xe-100** (gas, TRISO) o un **LFR** di newcleo sono **IV**, anche se piccoli.

Questa distinzione conta per l'Italia: la legge delega parla di "nucleare sostenibile" senza legarsi a una generazione specifica (§17).

---

## 27. Requisiti strutturali e architettonici per tipologia di impianto

> Questo capitolo approfondisce il §6 (architettura e strutture) e il §21.6 (calcestruzzo), dal punto di vista di chi deve progettare, costruire e controllare le opere civili. I valori numerici sui calcestruzzi sono **indicativi**: ogni progetto li fissa in una specifica approvata, collegata al codice adottato.

### 27.1 I requisiti comuni a tutte le tipologie

Qualunque sia il reattore, l'isola nucleare deve soddisfare alcuni requisiti strutturali e architettonici di base.

**Strutturali**
1. **Classificazione**: ogni struttura ha una **classe di sicurezza** e una **categoria sismica** (negli USA *Seismic Category I*), che determinano codice, verifiche, controlli e documentazione.
2. **Sisma**: terremoto di progetto sito-specifico, spesso con accelerazione di riferimento di almeno 0,1 g anche in zone poco sismiche, analisi di interazione terreno-struttura, spettri di piano per qualificare apparecchiature e tubazioni (IAEA SSG-67).
3. **Carichi d'incidente**: pressione e temperatura interne (LOCA), getti, reazioni dei tubi rotti, colpi d'ariete, carichi idrodinamici nelle piscine di soppressione dei BWR.
4. **Eventi esterni**: alluvioni, vento estremo e tornado con proiettili, esplosioni esterne, **impatto aereo** (negli USA obbligatorio per i nuovi progetti dal 2009, con 10 CFR 50.150; in Europa obiettivo WENRA per l'impatto intenzionale di un aereo commerciale).
5. **Tenuta e schermatura**: il contenimento come barriera finale; schermi biologici attorno al nocciolo e ai circuiti primari.
6. **Durabilità**: vita di progetto di 60 anni (III/III+) con obiettivo di 80–100, strutture difficilmente sostituibili, programmi di sorveglianza fin dalla progettazione.

**Architettonici e di layout**
1. **Zonizzazione radiologica**: aree controllate e sorvegliate, con zone a livelli di dose crescenti, filtri, spogliatoi e controlli di contaminazione in uscita.
2. **Separazione fisica dei treni di sicurezza**: ad esempio i quattro "quadranti" dell'EPR. Un incendio, un allagamento o un impatto non deve mettere fuori uso più di un treno.
3. **Ventilazione a cascata di pressioni**: le zone più contaminate sono in depressione rispetto alle meno contaminate (ISO 17873 per la ventilazione degli impianti nucleari diversi dai reattori; per i reattori, norme nazionali e IAEA).
4. **Compartimentazione antincendio** e vie di fuga compatibili con le esigenze di sicurezza (*security*).
5. **Strati di sicurezza fisica**: recinzioni, zone protette e zone vitali, controllo accessi, edifici progettati contro le intrusioni.
6. **ALARA e manutenibilità**: percorsi di manutenzione, spazi per sostituire i componenti grandi (generatori di vapore, coperchi del vessel), schermature mobili.
7. **Finiture decontaminabili**: rivestimenti qualificati (negli USA i *Service Level I* dentro il contenimento, RG 1.54) che non si stacchino in un LOCA e non intasino i filtri del pozzetto (§25.2.7).
8. **Progettare per lo smantellamento**: ridurre i materiali attivabili, prevedere accessi e vie di uscita per i grandi componenti, mantenere un modello aggiornato.

### 27.2 Requisiti specifici per tipologia

| Tipologia | Edificio reattore e contenimento | Requisiti strutturali chiave | Note architettoniche e di layout |
|---|---|---|---|
| **PWR / VVER (II)** | Contenimento "**large dry**" cilindrico con cupola, in **c.a. precompresso** (più raramente c.a. ordinario) con **liner d'acciaio**, oppure sfera d'acciaio con schermo in c.a. (progetti tedeschi KWU); tipicamente 0,9–1,3 m di spessore 🟡 | Pressione di progetto circa 4–5 bar; prova strutturale (SIT) e prova di tenuta integrale (ILRT); precompressione con cavi verticali, orizzontali e a cupola | Edifici annessi (combustibile, ausiliari) separati; piscina del combustibile spesso fuori dal contenimento |
| **PWR III+ (EPR, VVER-1200, Hualong One)** | **Doppia parete**: interna in c.a. precompresso con liner, esterna in c.a. (*shell*) contro l'impatto aereo e gli eventi esterni, con un'intercapedine ventilata in depressione | **Core catcher** sotto il vessel (vasca di raccolta del corium con raffreddamento); resistenza all'impatto aereo anche per edifici del combustibile e dei sistemi di sicurezza; platea comune molto spessa (EPR: circa 6 m 🟡) | Quattro divisioni di sicurezza in edifici separati; impianto **molto massiccio**: Hinkley Point C prevede circa 1 milione di m³ di calcestruzzo "nucleare" |
| **AP1000 (III+, passivo)** | **Contenimento in acciaio** (circa 4,4 cm 🟡) dentro uno **shield building** in **pareti composite acciaio-calcestruzzo (SC)**, con un serbatoio d'acqua sul tetto per il raffreddamento passivo | Il serbatoio sul tetto è un carico sismico importante; prima applicazione su larga scala delle SC (AISC N690); prefabbricazione a moduli | La convezione naturale dell'aria tra contenimento e shield building è parte del sistema di sicurezza: anche le prese d'aria sono "strutture di sicurezza" |
| **BWR (II)** | Contenimenti a **soppressione di pressione**: **Mark I** (toro d'acciaio, dry-well "a lampadina"), **Mark II** (c.a. con piscina sotto il dry-well), **Mark III** (contenimento in c.a. o acciaio con piscina anulare) | Carichi idrodinamici della condensazione del vapore nella piscina (*chugging*, *pool swell*), che sono una specialità dei BWR; volume del contenimento piccolo, quindi pressione e idrogeno sono più critici (lezione di Fukushima, Mark I) | Edificio reattore secondario (*reactor building*) con la piscina del combustibile **in alto**: a Fukushima le esplosioni di idrogeno hanno colpito proprio quella parte |
| **ABWR / ESBWR (III/III+)** | **RCCV** (*reinforced concrete containment vessel*): contenimento in c.a. con liner integrato nell'edificio reattore | Piscina di soppressione integrata; l'ESBWR ha piscine di raffreddamento passivo in alto, quindi grandi masse d'acqua in quota | Edificio reattore compatto e molto rigido |
| **BWRX-300 (SMR, III+)** | Contenimento e reattore in un **pozzo interrato** profondo circa 35 m 🟡 | Diaframmi e pareti interrate, spinta delle terre e della falda, sisma con interazione terreno-struttura dominante | Il volume fuori terra si riduce molto; aumenta il peso delle opere geotecniche e dell'impermeabilizzazione |
| **NuScale (SMR, III+)** | Moduli con **contenimento d'acciaio immerso in una grande piscina** in c.a. | La piscina è il pozzo di calore finale: tenuta, carichi idrodinamici sismici (*sloshing*), liner in acciaio inox | Edificio unico per più moduli; carroponte e movimentazione dei moduli |
| **PHWR / CANDU** | Contenimento in c.a. precompresso; nelle centrali multi-unità (Pickering, Darlington) un **edificio a vuoto** (*vacuum building*) comune | **Volta della calandria** (*calandria vault*) in calcestruzzo riempita d'acqua come schermo; grande precisione dimensionale per i tubi in pressione | Macchine per la ricarica in marcia su entrambi i lati: grandi spazi liberi davanti alle facce del reattore |
| **Magnox / AGR (gas, grafite)** | Le ultime Magnox (Oldbury, Wylfa) e tutte le AGR usano **recipienti in calcestruzzo precompresso** (PCPV): il calcestruzzo **è** il recipiente in pressione, con un liner d'acciaio raffreddato | Precompressione molto alta (anche cavi a fasci elicoidali), raffreddamento del liner, temperature del calcestruzzo controllate, monitoraggio continuo dei cavi | Nessun "contenimento" nel senso dei LWR: la protezione è affidata al PCPV e all'edificio |
| **RBMK** | **Nessun contenimento a pressione completo**: le strutture contenevano solo parte del circuito | — | Esempio di cosa **non** fare (§25.3) |
| **HTGR (III+/IV, es. HTR-PM, Xe-100)** | **Confinamento** a bassa pressione, spesso **ventilato** (non un contenimento a tenuta): la prima barriera è la particella **TRISO** | Cavità del reattore in c.a. con sistema di raffreddamento passivo delle pareti (RCCS); temperature elevate sul calcestruzzo, quindi pannelli raffreddati | Il vessel è molto alto e snello: il sisma governa i supporti |
| **SFR (sodio, IV)** | Reattore **a piscina** a bassa pressione; contenimento progettato contro gli **incendi di sodio** e la **reazione sodio-calcestruzzo** (l'acqua contenuta nel calcestruzzo reagisce con il sodio e produce idrogeno) | **Liner d'acciaio** sui pavimenti e nelle celle dove può esserci sodio; celle a gas inerte; possibile **isolamento sismico alla base** (previsto da diversi progetti) | Separazione rigorosa tra acqua e sodio nel layout: i generatori di vapore stanno in edifici dedicati |
| **LFR (piombo, IV)** | Reattore a piscina con circa **migliaia di tonnellate di piombo**: massa enorme concentrata | Il **sisma** è il problema strutturale principale (massa e *sloshing* del metallo liquido): l'**isolamento sismico alla base** è quasi obbligato; il piombo solidifica a 327 °C, quindi sono necessari sistemi di riscaldamento | Vessel corto e largo; nessuna reazione violenta con aria o acqua |
| **MSR (sali fusi, IV)** | Bassa pressione; **celle calde** schermate per il sale e i prodotti di fissione gassosi (*off-gas*) | Schermature pesanti attorno ai circuiti del sale (il combustibile circola); serbatoi di drenaggio; materiali resistenti alla corrosione dei sali | Gestione remota della manutenzione: architettura simile a un impianto di ritrattamento |
| **Strutture del ciclo** (piscine, depositi a secco, depositi di rifiuti) | Piscine in c.a. con liner in acciaio inox; contenitori in c.a. o acciaio per lo stoccaggio a secco; depositi superficiali o geologici | Tenuta delle piscine (rilevazione delle perdite tra liner e calcestruzzo); per i depositi, durabilità per **secoli** e bassa permeabilità | Deposito nazionale italiano: celle in c.a. con moduli e contenitori (vedi §12) |

### 27.3 I mix design: come si compone un calcestruzzo "nucleare"

#### 27.3.1 Come si arriva al mix

Nessuno usa una ricetta standard. Il **mix design** di un calcestruzzo nucleare nasce da una **campagna di qualifica** che dura spesso **anni** prima del primo getto. Per Hinkley Point C lo sviluppo del calcestruzzo nucleare è iniziato nel 2013 e ha richiesto circa tre anni di prove. Già in uno studio presentato alla conferenza SMiRT nel 2013 si raccomandava di condurre le prove di fattibilità sui calcestruzzi più critici **con largo anticipo** rispetto al primo getto, perché le opere civili del contenimento EPR sono sul **percorso critico** del cantiere.

La sequenza tipica è:
1. **Requisiti dal progetto**: resistenza, modulo, ritiro e viscosità (per la precompressione), calore di idratazione, densità (schermi), durabilità, contenuto d'acqua e di boro, impurità attivabili.
2. **Scelta e qualifica delle materie prime**: cave e cementerie qualificate, prove sulla reattività alcali-silice, analisi chimiche, piano di approvvigionamento per l'intera durata del cantiere (la variabilità dei materiali è un rischio).
3. **Prove di laboratorio**: diversi mix candidati, prove a 28 e 90 giorni (con le aggiunte minerali la resistenza si valuta spesso a 56–90 giorni).
4. **Prove sull'impianto di betonaggio del cantiere**: a Hinkley Point C l'umidità di sabbia e aggregati è controllata entro ±0,2%.
5. **Getti di prova e mock-up** in scala reale delle zone più armate.
6. **Approvazione** del mix da parte del committente e, dove previsto, dell'autorità; ogni modifica successiva richiede una nuova qualifica.

#### 27.3.2 Valori di riferimento per famiglia di getti

> 🧭 Tabella **orientativa**, ricostruita da letteratura tecnica e prassi pubblicate (SMiRT, ACI, guide RAEng e ONR). Non è una prescrizione: i valori reali dipendono dal codice, dal sito e dalle materie prime.

| Getto | Classe indicativa | Legante | Rapporto a/l | Aggregati | Additivi e note |
|---|---|---|---|---|---|
| **Contenimento precompresso** (pareti e cupola) | C40/50 – C50/60 | 350–450 kg/m³; cemento Portland o con loppa o cenere in quantità moderata (ritiro e viscosità devono essere prevedibili) | ≤ 0,40–0,45 | Ø max 20–25 mm, non reattivi, modulo elastico elevato | Superfluidificanti; ritiro e fluage misurati su provini per calcolare le perdite di precompressione |
| **Platea di base** (getto massivo, 3–6 m) | C30/37 – C40/50 | 300–380 kg/m³ con **alto tenore di loppa o ceneri** (cementi tipo CEM III/A o CEM II/B), a basso calore | ≤ 0,45–0,50 | Ø max fino a 31,5–40 mm | Ritardanti; **limiti termici**: temperatura massima e differenza tra cuore e superficie. In prequalifica si citano anche **≤ 50 °C** e **≤ 20 °C** di differenza (SMiRT 2025); getti per strati e conci, raffreddamento degli impasti |
| **Pareti e solai interni** in zone molto armate | C35/45 – C45/55 | 350–420 kg/m³ | ≤ 0,45 | Ø max 16–20 mm | Spesso **calcestruzzo autocompattante** (SCC, spandimento circa 600–750 mm) per riempire senza vibrare tra le armature congestionate |
| **Pareti composite SC** (AP1000, SMR) | C35/45 – C45/55 | come sopra | ≤ 0,45 | Ø max 10–16 mm | **SCC quasi obbligatorio**: non si può vibrare dentro le lamiere; attenzione al ritiro (distacco dalle lamiere) |
| **Schermo biologico pesante** | C30/37 – C40/50, **densità 3,2–4,0 t/m³** | 300–400 kg/m³ | 0,40–0,50 | **Magnetite, ematite, barite, ilmenite**; a volte con aggregati contenenti acqua legata (serpentino) per moderare i neutroni | Rischio di **segregazione** degli aggregati pesanti; trasporto e getto specifici, regolati da **ACI 304.3R-20** |
| **Calcestruzzo borato** | — | — | — | Aggiunta di **colemanite** o boro | Il boro **ritarda la presa**: serve una qualifica dedicata |
| **Piscine** (combustibile, soppressione) | C35/45 | 350–400 kg/m³ | ≤ 0,45 | — | Bassa permeabilità, liner in acciaio inox; controllo della fessurazione |
| **Opere marine e di presa** (siti costieri) | C40/50 | Cementi resistenti a cloruri e solfati, loppa | ≤ 0,40 | — | Esposizione **XS3** (zone di marea e spruzzi) secondo EN 206; copriferri elevati |
| **Contenitori e depositi di rifiuti** | C40/50 – C60/75 | Spesso con fumo di silice | ≤ 0,40 | — | Durabilità per secoli; bassissima permeabilità |

**Impurità da limitare** (per tutti i getti vicini al nocciolo): **cobalto**, **europio** e **cesio** negli aggregati e nell'acciaio, per ridurre l'attivazione e quindi la quantità di rifiuti allo smantellamento (§21.6.3).

**Temperature di esercizio**: 65 °C in generale e 93 °C localmente secondo i codici USA (§21.6.3). Per i reattori ad alta temperatura servono sistemi di raffreddamento della cavità.

#### 27.3.3 Il caso Olkiluoto 3: perché la qualifica conta

All'inizio del cantiere di Olkiluoto 3 (2005), l'autorità finlandese STUK rilevò che il calcestruzzo della **platea di base** non rispettava i requisiti di composizione (contenuto d'acqua e rapporto acqua/cemento) e chiese verifiche supplementari. 🟡 È uno degli episodi iniziali dei ritardi di OL3, spesso citato come esempio della distanza tra prassi edilizia ordinaria e requisiti nucleari: il calcestruzzo era stato prodotto "come al solito", ma la documentazione e le tolleranze richieste erano diverse.

### 27.4 Come si è evoluta la tecnologia strutturale

| Periodo | Strutture e calcestruzzo | Codici e regole | Spinte al cambiamento |
|---|---|---|---|
| **anni '50–'60** (Gen I) | Contenimenti **sferici in acciaio** (Dresden 1, Shippingport con schermi in c.a.); Magnox prima in acciaio, poi in **calcestruzzo precompresso** (Oldbury, Wylfa); calcestruzzo ordinario | Codici edilizi generali (ACI 318) adattati; poche regole specifiche | Prime esperienze; incidente di Windscale (1957) |
| **anni '60–'70** (Gen II) | Grandi contenimenti in **c.a. precompresso** con liner per i PWR; Mark I in acciaio per i BWR; prime platee massive | **ASME III Div. 2 / ACI 359** (dal 1975) per i contenimenti; **ACI 349** (dal 1976) per le altre strutture; prime regole sismiche (10 CFR 100 App. A, 1973); garanzia della qualità con 10 CFR 50 App. B (1970) | Scala industriale; dibattito sui terremoti di progetto |
| **anni '80** | Contenimenti più conservativi; attenzione all'**idrogeno** (ricombinatori, inertizzazione dei Mark I); prime ispezioni sistematiche della precompressione | NQA-1 (1979); in Francia i codici AFCEN (RCC-M dal 1980) | **TMI (1979)** e **Chernobyl (1986)**: gli incidenti gravi entrano nel progetto |
| **anni '90–2000** (Gen III/III+) | **RCCV** per l'ABWR; **doppia parete** e **core catcher** per l'EPR; calcestruzzi ad alte prestazioni con aggiunte minerali; prime pareti **SC** | Codice ETC-C dell'EPR, poi confluito in **AFCEN RCC-CW**; EUR; IAEA NS-R-1 | Volontà di standardizzare; obiettivi probabilistici più severi |
| **2001–2010** | **Impatto aereo** come requisito di progetto; edifici del combustibile più protetti | NRC 10 CFR 50.150 (2009); WENRA (2010) | Attentati dell'**11 settembre** |
| **anni 2010** | **SC modulari** su larga scala (Vogtle 3-4, VC Summer); stress test europei; protezione da alluvioni rialzata; sfiati filtrati | ACI 349-13, AISC N690-12, KTA aggiornati; stress test UE; NUREG-2191 per l'invecchiamento | **Fukushima (2011)**; lezioni dei cantieri in ritardo (OL3, Flamanville, Vogtle): costruibilità e catena di fornitura |
| **anni 2020** | SMR **interrati** (BWRX-300), **isolamento sismico** per i reattori a metallo liquido, SCC e calcestruzzi ad altissime prestazioni (UHPC) in studio, **gemelli digitali** e BIM per la configurazione, ricerca su calcestruzzi a basse emissioni | **ACI 349-23**, **ACI 359-23**, ACI PRC-349/359-24 sui carichi d'impatto, RCC-CW aggiornati; IAEA SSG-67 | Costi e tempi; decarbonizzazione del cemento; esercizio a 80 anni |

🧭 **La linea di tendenza**: dal calcestruzzo come semplice "materiale da costruzione" al calcestruzzo come **componente di sicurezza qualificato**, con requisiti, tracciabilità e sorveglianza paragonabili a quelli dei componenti meccanici. Oggi la sfida è opposta: **ridurre** volumi e tempi (moduli, interrati, SC) senza perdere quel livello di garanzia.

### 27.5 Controlli di qualità in cantiere: cosa si controlla, quando, da chi

#### 27.5.1 L'architettura dei controlli

- **Piano di controllo e prova** (ITP, *Inspection and Test Plan*): ogni attività ha una sequenza di controlli con **hold point** (il lavoro si ferma fino al benestare), **witness point** (il controllore va avvisato e può assistere) e **review point** (verifica documentale).
- **Tre livelli di controllo**:
  1. autocontrollo dell'impresa;
  2. sorveglianza del committente o dell'architetto-ingegnere;
  3. ispezione dell'autorità o di un **ispettore terzo** (negli USA l'*Authorized Nuclear Inspector* per i componenti ASME; in Francia organismi accreditati per le attrezzature in pressione nucleari).
- **Non conformità** (NCR): ogni scostamento viene registrato e risolto con una decisione documentata (accettare, riparare, rifare), che entra nella documentazione as-built.
- **Articoli contraffatti, fraudolenti o sospetti** (CFSI): procedure di prevenzione e ricerca, richieste da ISO 19443 e dall'NRC.

#### 27.5.2 Tabella dei controlli sulle opere in c.a.

| Fase | Controlli tipici | Riferimenti |
|---|---|---|
| **Materiali** | Certificati di cemento, aggiunte e additivi; prove periodiche sugli aggregati (granulometria, ASR, impurità); qualifica dell'impianto di betonaggio; tracciabilità dei lotti | ACI 349 / ACI 301; EN 206 + EN 12620; RCC-CW |
| **Armature** | Certificati di colata, tracciabilità del numero di colata fino al getto; prove di trazione e piegamento; **qualifica dei giunti meccanici** e prove a campione in produzione | ASME III Div. 2 (CC-4333); EN 10080 / B450C per l'Italia |
| **Prima del getto** (hold point) | Controllo di armature, copriferri, inserti, piastre e tasselli, giunti di ripresa, pulizia, casseri; verifica della documentazione | ITP del progetto |
| **Durante il getto** | Consistenza, temperatura, aria inglobata, densità (per i calcestruzzi pesanti) su ogni autobetoniera o a frequenza fissata; provini cubici o cilindrici con frequenza **maggiore** rispetto ai lavori civili 🟡; registrazione continua della posa (tempi, strati, vibrazione) | ACI 349 / ACI 311 (ispezione); EN 206 / EN 13670 (esecuzione) |
| **Getti massivi** | Termocoppie annegate e registrazione delle temperature; limiti tra cuore e superficie; maturazione controllata | Specifica di progetto |
| **Dopo il getto** | Controlli non distruttivi (ultrasuoni, georadar, sclerometro, carotaggi dove servono); rilievi geometrici; ispezione di vuoti e nidi di ghiaia | — |
| **Precompressione** | Qualifica del sistema e degli operatori; registrazione di forze e allungamenti per ogni cavo; per i cavi ingrassati, **prove di lift-off** periodiche | ASME XI **Subsection IWL** (ispezioni periodiche dei contenimenti in calcestruzzo) |
| **Liner e SC** | Qualifica dei saldatori e dei procedimenti; controlli non distruttivi sulle saldature (radiografia, ultrasuoni, liquidi penetranti); prova di tenuta delle saldature del liner | ASME III Div. 2 (CC) / AISC N690; ASME XI **Subsection IWE** |
| **Collaudo del contenimento** | **Prova strutturale** (SIT, a circa 1,15 volte la pressione di progetto) con misure di spostamenti e fessurazione; **prova di tenuta integrale** (ILRT) | 10 CFR 50 **App. J** (prove di tenuta); ASME III Div. 2 |
| **Esercizio** | Ispezioni periodiche IWE/IWL, sorveglianza di fessure, corrosione, perdita di precompressione; programmi di gestione dell'invecchiamento | NUREG-2191 (GALL-SLR); ACI 349.3R-18 |

#### 27.5.3 In Italia: cosa resterebbe valido delle regole "ordinarie"

Finché i decreti attuativi della legge delega non definiranno i codici, un progettista italiano può ragionare così (🧭):
- per le **opere convenzionali** del sito (turbina, uffici, opere marine, viabilità) si applicano le **NTC 2018**, con i controlli di accettazione del calcestruzzo (§11.2.5), le prove dei laboratori autorizzati e il collaudo statico;
- per l'**isola nucleare** si userà molto probabilmente il codice del fornitore (RCC-CW per un EPR, ACI/ASME per un AP1000 o un BWRX-300), con una matrice di equivalenza verso le norme europee (EN 206, EN 13670, EN 1992) e ISIN come autorità di controllo;
- figure come il **direttore dei lavori** e il **collaudatore** andranno coordinate con i ruoli dei sistemi nucleari (QA manager, ispettore indipendente, autorità).

### 27.6 Le certificazioni: chi deve averle

| Certificazione / qualifica | Chi la richiede | A chi serve | Note |
|---|---|---|---|
| **ISO 9001** | Prerequisito quasi universale | Tutti i fornitori | Base, non sufficiente per gli articoli importanti per la sicurezza |
| **ISO 19443:2018** | Committenti europei (EDF, Framatome) e sempre più autorità | Fornitori di prodotti e servizi importanti per la sicurezza (ITNS) | Aggiunge a ISO 9001 cultura della sicurezza, approccio graduato, CFSI, tracciabilità (§9.2) |
| **ASME NQA-1** (con certificazione di terza parte ASME) | USA, Canada, molti committenti internazionali | Progettisti, fornitori, laboratori, imprese | Collegato a 10 CFR 50 App. B |
| **Certificati ASME III** (N, NPT, NA, NS…) | USA e paesi che adottano i codici ASME | Fabbricanti e installatori di componenti meccanici e, per la Div. 2, dei contenimenti | Con ispettore autorizzato indipendente |
| **CSA N299** (fornitori) / **CSA N286** (gestori) | Canada | Fornitori e gestori | Livelli di qualità graduati da N299.1 a N299.4 |
| **KTA 1401** | Germania | Fornitori | Oggi solo per impianti in smantellamento |
| **Registrazione HAF 604** | Cina | Fornitori **esteri** di attrezzature di sicurezza | Rilasciata dall'autorità cinese NNSA |
| **Licenze Rostekhnadzor** | Russia | Progettisti, costruttori, fornitori | — |
| **ISO 3834** (qualità della saldatura) e **EN 1090** (strutture in acciaio, marcatura CE) | Europa | Carpenterie, fornitori di liner e SC | Per le strutture metalliche non nucleari è obbligatoria la marcatura CE |
| **ISO 9712** (in Europa) / **ASNT SNT-TC-1A** (USA) | Tutti | **Personale dei controlli non distruttivi** (livelli 1-2-3) | — |
| **ISO/IEC 17025** | Tutti | **Laboratori di prova** (calcestruzzo, acciaio, controlli non distruttivi) | In Italia, inoltre, i laboratori autorizzati per le prove sui materiali da costruzione |
| **ISO 14001** / **ISO 45001** | Richieste contrattuali | Imprese | Ambiente e sicurezza sul lavoro |
| **ISO/IEC 27001** + **IEC 62645** | Sempre più richieste | Sistemi digitali e strumentazione | Cybersicurezza |
| **SOA** (Italia) | Codice dei contratti pubblici | Imprese per lavori pubblici | Non specifica per il nucleare; resterà un requisito per eventuali appalti pubblici |

🧭 **Per chi viene dalla qualità e dal BIM** (Lead Auditor ISO 9001, BIM Coordinator, coordinatori della sicurezza): la combinazione ISO 9001 → **ISO 19443** → conoscenza di NQA-1 è il percorso naturale verso il ruolo di **auditor o QA nella filiera nucleare**. È una competenza che in Italia oggi quasi non esiste e che servirà ai fornitori se il programma partirà davvero.

### 27.7 Le norme internazionali ISO e IEC più usate

| Norma | Argomento |
|---|---|
| **ISO 19443:2018** | Sistemi di gestione per la qualità nella filiera nucleare (ITNS) |
| **ISO 12749** (serie) | Vocabolario dell'energia nucleare e della radioprotezione |
| **ISO 17873** | Ventilazione degli impianti nucleari diversi dai reattori |
| **ISO 26802** | Monitoraggio ambientale per l'esercizio delle centrali 🟡 |
| **ISO 9712**, **ISO 3834**, **ISO/IEC 17025** | Personale CND, saldatura, laboratori |
| **IEC 61513** | Strumentazione e controllo (I&C) importanti per la sicurezza: requisiti generali |
| **IEC 61226** | Classificazione delle funzioni di I&C |
| **IEC 60880** / **IEC 62138** | Software per i sistemi di I&C di categoria A / B e C |
| **IEC/IEEE 60780-323** | Qualifica ambientale delle apparecchiature elettriche |
| **IEC/IEEE 60980-344** | Qualifica sismica delle apparecchiature |
| **IEC 62645** | Cybersicurezza dei sistemi di I&C |
| **Standard di sicurezza AIEA** (GSR, SSR, SSG) | Non sono norme ISO ma sono il riferimento internazionale; molti paesi li recepiscono direttamente (SSR-2/1 per il progetto dei reattori, GSR Part 2 per il sistema di gestione, SSG-67 per il sisma) |

### 27.8 I codici strutturali nazionali per l'isola nucleare

| Paese | Codici per le opere civili | Note |
|---|---|---|
| **USA** | ACI 349-23, ACI 359-23 (= ASME III Div. 2), AISC N690, ASCE 4 (analisi sismica), ASCE 43 (criteri di progetto sismico); Regulatory Guide 1.136 (contenimenti) e 1.142 (altre strutture) | Il riferimento più usato al mondo |
| **Francia** | **AFCEN RCC-CW** (ex ETC-C); decreto INB del 7 febbraio 2012 | Usati anche per gli EPR esteri (Hinkley Point C, Taishan, OL3 in parte) |
| **Regno Unito** | Principi di valutazione della sicurezza dell'ONR (SAPs) e guide tecniche: NS-TAST-GD-017 (ingegneria civile) e **NS-TAST-GD-020** (contenimenti in c.a. e precompresso, inclusi i recipienti in calcestruzzo precompresso); Eurocodici + codice del fornitore | Approccio per obiettivi |
| **Finlandia** | Guide **YVL E.6** (edifici e strutture), YVL B.7 (eventi esterni) | Molto dettagliate |
| **Germania** | **KTA 2201** (sisma), KTA 3401 (contenimenti in acciaio), **DIN 25449** (strutture in c.a. negli impianti nucleari) | — |
| **Canada** | **CSA N287** (contenimenti in calcestruzzo), **CSA N291** (strutture di sicurezza) | — |
| **Giappone** | JEAG 4601 (sisma), norme JSCE/AIJ, JSME | Requisiti sismici tra i più severi |
| **Corea del Sud** | **KEPIC** (serie SN per le strutture) | Derivato da ASME/ACI |
| **Cina** | Norme GB e NB/T, tra cui GB 50267 (sisma delle centrali) 🟡 | Riprende ASME/RCC |
| **Russia** | Norme NP di Rostekhnadzor (es. NP-031 per il sisma) e SP 🟡 | Usate anche nei VVER esportati (Turchia, Egitto, Bangladesh, Ungheria) |
| **India** | Codici e guide AERB | — |
| **Unione Europea** | Eurocodici **non** applicabili all'isola nucleare (EN 1998-1 esclude le centrali); EUR per i requisiti dei gestori | Le parti convenzionali restano soggette agli Eurocodici |
| **Italia** | **Da definire** con i decreti attuativi della L. 169/2026; NTC 2018 per le opere convenzionali | Vedi §27.5.3 |

---

## 28. Leggi e autorità nei paesi che usano (o vogliono usare) il nucleare

> 🟡 **Avvertenza**: la tabella riporta le leggi quadro principali. In ogni paese esistono decine di regolamenti attuativi. Le leggi cambiano spesso: le date e lo stato sono verificati a dicembre 2026 solo per le voci segnate ✅; le altre vanno controllate sul testo ufficiale prima di citarle in un documento contrattuale.

### 28.1 Il quadro internazionale ed europeo (vale per tutti)

| Strumento | Contenuto |
|---|---|
| **Trattato Euratom** (1957) | Comunità europea dell'energia atomica: sicurezza, salvaguardie, approvvigionamento, ricerca |
| **Direttiva 2009/71/Euratom**, modificata dalla **2014/87/Euratom** | Quadro comunitario per la sicurezza nucleare degli impianti (introduce l'obiettivo di evitare i rilasci precoci e grandi e le revisioni tematiche tra pari) |
| **Direttiva 2011/70/Euratom** | Gestione responsabile del combustibile esaurito e dei rifiuti radioattivi |
| **Direttiva 2013/59/Euratom** | Norme di base di radioprotezione (limite per i lavoratori di 20 mSv/anno) |
| **Convenzione sulla sicurezza nucleare** (CNS, 1994) | Obblighi degli stati con centrali; revisioni periodiche tra pari |
| **Convenzione congiunta** (1997) | Sicurezza della gestione del combustibile esaurito e dei rifiuti |
| **Convenzioni sulla responsabilità civile**: Parigi (1960, con il protocollo 2004 in vigore dal 2022) e Bruxelles; Vienna (1963/1997); Convenzione sulla compensazione supplementare (CSC) | Responsabilità dell'esercente, limiti e assicurazioni |
| **Trattato di non proliferazione** (TNP) + accordi di salvaguardia AIEA e Protocollo aggiuntivo | Controlli sui materiali nucleari |
| **CPPNM** e il suo emendamento (2005) | Protezione fisica dei materiali e degli impianti |

### 28.2 Paesi con centrali in esercizio o in costruzione

| Paese | Leggi quadro principali | Autorità di sicurezza | Note 2025–2026 |
|---|---|---|---|
| **USA** | Atomic Energy Act 1954; Energy Reorganization Act 1974 (crea l'NRC); Price-Anderson Act (responsabilità); Nuclear Waste Policy Act 1982; **ADVANCE Act 2024**; regolamenti 10 CFR (Parts 20, 50, 52, 100) | **NRC** | Nel 2025 ordini esecutivi per accelerare le licenze 🟡 (§10) |
| **Canada** | Nuclear Safety and Control Act 1997; Nuclear Liability and Compensation Act 2015; Nuclear Fuel Waste Act 2002 | **CNSC** | Darlington New Nuclear (BWRX-300) |
| **Francia** | Code de l'environnement (vi è confluita la legge TSN del 2006 sulla trasparenza e la sicurezza nucleare); **loi n. 2023-491** di accelerazione delle nuove centrali; legge del 2024 sulla riorganizzazione dell'autorità | **ASNR** (dal 2025, fusione di ASN e IRSN) | Programma EPR2 |
| **Regno Unito** | Nuclear Installations Act 1965; Energy Act 2013 (crea l'ONR come ente statutario); Nuclear Energy (Financing) Act 2022 (modello RAB) | **ONR** + Environment Agency | Sizewell C; programma SMR |
| **Finlandia** | Ydinenergialaki (Legge sull'energia nucleare) 990/1987; Legge sulle radiazioni 859/2018 | **STUK** | Onkalo: licenza di esercizio (ottobre 2026, §23) |
| **Svezia** | Lag (1984:3) om kärnteknisk verksamhet (attività nucleari); Strålskyddslag (2018:396) | **SSM** | Abrogati i limiti sul numero di reattori; incentivi per nuove centrali 🟡 |
| **Svizzera** | Kernenergiegesetz (KEG) 2003 | **ENSI** | Divieto di nuove centrali dal 2017; nel 2024–2025 il governo propone di revocarlo 🟡 |
| **Germania** | Atomgesetz 1959 (modificato per l'uscita dal nucleare) | BASE / ministero federale + autorità dei Länder | Ultime centrali spente ad aprile 2023 |
| **Belgio** | Legge del 31 gennaio 2003 sull'uscita dal nucleare, **abrogata nei punti chiave con la legge del 17 maggio 2025** ("loi Bihet") ✅ | **AFCN/FANC** | La legge del 2025 elimina la scadenza di chiusura del 2025 e il divieto di costruire nuove centrali, e apre a proroghe ✅ |
| **Paesi Bassi** | Kernenergiewet 1963 | **ANVS** | Due nuove centrali previste a Borssele 🟡 |
| **Spagna** | Ley 25/1964 sobre energía nuclear; Ley 15/1980 (crea il CSN) | **CSN** | Calendario di chiusura 2027–2035 in discussione 🟡 |
| **Repubblica Ceca** | Atomový zákon (Legge atomica) 263/2016 | **SÚJB** | Dukovany II (KHNP) |
| **Slovacchia** | Atómový zákon 541/2004 | **ÚJD SR** | Mochovce 3-4 |
| **Ungheria** | Legge CXVI del 1996 sull'energia atomica | **HAEA (OAH)** | Paks II (VVER-1200) |
| **Slovenia** | ZVISJV-1 (Legge sulla radioprotezione e la sicurezza nucleare, 2017) | **URSJV** | Krško (condivisa con la Croazia); progetto JEK2 |
| **Romania** | Legge 111/1996 sulla sicurezza delle attività nucleari | **CNCAN** | Cernavodă 3-4; SMR NuScale a Doicești |
| **Bulgaria** | Legge sull'uso sicuro dell'energia nucleare (2002) | **BNRA** | Kozloduy 7-8 (AP1000) |
| **Polonia** | Prawo atomowe (Legge atomica, 2000) e legge speciale del 2011 sugli investimenti nucleari | **PAA** | Prima centrale (AP1000) in Pomerania |
| **Ucraina** | Legge sull'uso dell'energia nucleare e sulla sicurezza radiologica (1995) | **SNRIU** | Zaporizhzhia sotto occupazione |
| **Russia** | Legge federale 170-FZ (1995) sull'uso dell'energia atomica; legge 317-FZ (2007) su Rosatom | **Rostekhnadzor** | Primo esportatore mondiale di centrali |
| **Bielorussia** | Legge sull'uso dell'energia atomica (2008) | Gosatomnadzor | Ostrovets (VVER-1200) |
| **Armenia** | Legge sull'uso sicuro dell'energia atomica (1999) | ANRA | Metsamor |
| **Turchia** | **Legge 7381/2022** sulla regolamentazione nucleare (crea la NDK) | **NDK** | Akkuyu (VVER-1200) |
| **Cina** | Legge sulla sicurezza nucleare (2017); legge sulla prevenzione dell'inquinamento radioattivo (2003); **Legge sull'energia atomica**, approvata il 12 settembre 2025 e **in vigore dal 15 gennaio 2026** ✅ | **NNSA** | La nuova legge (62 articoli in otto capitoli) diventa il quadro di riferimento del settore ✅ |
| **Giappone** | Legge sulla regolamentazione dei materiali, dei combustibili e dei reattori (1957, la *Reactor Regulation Act*); legge del 2012 che istituisce la **NRA**; legge "GX" del 2023 (consente di superare i 60 anni escludendo dal conteggio i periodi di fermo) 🟡 | **NRA** | Riavvii progressivi |
| **Corea del Sud** | Legge sulla sicurezza nucleare (2011); Legge sulla promozione dell'energia atomica | **NSSC** | — |
| **India** | **SHANTI Act 2025**, che **abroga** l'Atomic Energy Act 1962 e la legge sulla responsabilità civile del 2010 e apre il settore ai privati ✅ | **AERB**, ora con status di legge ✅ | Obiettivo 100 GW entro il 2047 ✅ |
| **Pakistan** | PNRA Ordinance 2001 | **PNRA** | Reattori cinesi (Hualong One) |
| **Iran** | Leggi sull'Organizzazione per l'energia atomica | INRA 🟡 | Bushehr; contesto di sanzioni e salvaguardie |
| **Emirati Arabi Uniti** | Legge federale per decreto n. 6 del 2009 | **FANR** | Barakah (APR-1400), quattro unità |
| **Egitto** | Legge 7/2010 sulle attività nucleari e radiologiche 🟡 | ENRRA | El Dabaa (VVER-1200) |
| **Bangladesh** | Bangladesh Atomic Energy Regulatory Act 2012 | **BAERA** | Rooppur (VVER-1200) |
| **Argentina** | Ley 24.804 (1997) sull'attività nucleare | **ARN** | CAREM (SMR nazionale) |
| **Brasile** | Lei 4.118/1962 (politica nucleare); Lei 6.453/1977 (responsabilità); Lei 14.222/2021 (crea l'autorità ANSN) | **ANSN** (in costituzione, prima la CNEN) 🟡 | Angra 3 |
| **Messico** | Ley Reglamentaria del Artículo 27 Constitucional en Materia Nuclear (1985) | **CNSNS** | Laguna Verde |
| **Sudafrica** | National Nuclear Regulator Act 47/1999; Nuclear Energy Act 46/1999 | **NNR** | Koeberg |

### 28.3 Italia: le leggi da conoscere

| Atto | Contenuto | Stato |
|---|---|---|
| L. 1860/1962 | Impieghi pacifici dell'energia nucleare (legge storica, ancora in parte vigente) | — |
| Referendum del 1987 e del 2011 | Abrogazioni che portano all'uscita (1987) e al blocco del ritorno (2011) | Storico (§17) |
| **D.Lgs. 31/2010** | Localizzazione, Deposito Nazionale e Parco Tecnologico, procedure (in parte abrogato nel 2011) | Vigente per il Deposito Nazionale |
| **D.Lgs. 45/2014** | Attua la direttiva 2011/70; istituisce l'**ISIN** come autorità indipendente | Vigente |
| **D.Lgs. 137/2017** | Attua la direttiva 2014/87 sulla sicurezza degli impianti | Vigente |
| **D.Lgs. 101/2020** | Attua la direttiva 2013/59 (radioprotezione, radon, limiti di dose) | Vigente |
| **L. 29 settembre 2026, n. 169** — Delega al Governo in materia di energia nucleare sostenibile | Pubblicata nella **Gazzetta Ufficiale n. 227 del 30 settembre 2026**, **in vigore dal 15 ottobre 2026** ✅. Il Governo deve adottare entro **dodici mesi** uno o più decreti legislativi su produzione, impianti, sicurezza, combustibile, rifiuti e fusione ✅ | **Vigente**; decreti attuativi attesi entro ottobre 2027 |

✏️ **Aggiornamento rispetto al §17**: la legge delega, che nelle versioni precedenti del manuale era indicata come da verificare (🟡), risulta pubblicata in Gazzetta Ufficiale ed è citata qui con gli estremi ufficiali.

### 28.4 Cosa ne ricava un progettista

1. **Le leggi definiscono chi decide, i codici come si progetta.** In quasi tutti i paesi la legge quadro crea l'autorità e il sistema di licenze, mentre i requisiti tecnici stanno in regolamenti, guide e codici (10 CFR e Regulatory Guides, YVL, SAPs, RCC). In Italia questo secondo livello **non esiste ancora**: sarà il cuore dei decreti attuativi.
2. **Chi sceglie il reattore sceglie anche i codici.** Un EPR porta con sé RCC-M e RCC-CW; un AP1000 o un BWRX-300 porta ASME, ACI e AISC; un VVER porta le norme russe. 🧭 Per l'Italia sarà decisivo stabilire se l'autorità accetterà i codici del paese d'origine con una matrice di equivalenza o se richiederà un codice nazionale.
3. **La qualità è il vero lasciapassare per le imprese italiane.** Per entrare nella filiera servono soprattutto le certificazioni del §27.6, più delle norme di prodotto.

---

## 29. Registro aggiornamenti e trascrizioni

### Come integrare il materiale

Per ogni trascrizione o fonte nuova:
1. annotare **titolo, autore o canale, data, link**;
2. indicare la **sezione del manuale** da aggiornare;
3. separare **fatti verificabili** (da controllare su fonte primaria) da **opinioni** dell'autore;
4. aggiornare la data nel registro qui sotto.

### Registro

| Versione | Data | Modifiche |
|---|---|---|
| 1.0 | 13/12/2026 | Prima stesura: 20 sezioni, fonti verificate a dicembre 2026 |
| 2.1 | 13/12/2026 | Corso dell'ing. de Pietra (fisica, cinetica, termoidraulica) sintetizzato in §20.10–20.23 con sei esercizi; laboratorio di cinetica nella pagina interattiva |
| 2.2 | 14/12/2026 | §25 sintesi dei corsi MIT (22.01, 22.091, 22.04, 22.033, Nuclear Technology 101); §26 generazioni; §27 requisiti strutturali e architettonici per tipologia, mix design, evoluzione, controlli di cantiere, certificazioni, norme ISO/IEC, codici nazionali; §28 leggi e autorità per paese; L. 169/2026 verificata (§17) |
| 2.0 | 13/12/2026 | Parte II: capitoli 20–24 (fisica del nocciolo, materiali e c.a., pro e contro con i numeri, futuro, schede Avvocato dell'Atomo); allegato interattivo con animazioni e grafici |

### Trascrizioni ricevute

| # | Titolo | Fonte | Data | Sezioni impattate | Stato |
|---|---|---|---|---|---|
| 1 | Il nucleare costa, ma abbassa le bollette | L'Avvocato dell'Atomo | 2024 | §13, §22 | Sintetizzata (§24.3.1) |
| 2 | Facciamo un po' di chiarezza sugli SMR | L'Avvocato dell'Atomo | — | §16, §23 | Sintetizzata (§24.3.2) |
| 3 | Non si chiamano SCORIE pt. 1 | L'Avvocato dell'Atomo | — | §12 | Sintetizzata (§24.3.3) |
| 4 | Non si chiamano SCORIE pt. 2 | L'Avvocato dell'Atomo | — | §12, §20 | Sintetizzata (§24.3.4) |
| 5 | Stiamo per finire l'uranio? | L'Avvocato dell'Atomo | — | §14, §22 | Sintetizzata (§24.3.5) |
| 6 | Basta con i reattori più sicuri! | L'Avvocato dell'Atomo | — | §8, §22.7 | Sintetizzata (§24.3.6) |
| 7 | In Cina le centrali al torio? No. | L'Avvocato dell'Atomo | — | §3, §23 | Sintetizzata (§24.3.7) |
| 8 | Il nucleare di IV generazione a Brasimone | L'Avvocato dell'Atomo | — | §21.5, §23 | Sintetizzata in parte (§24.3.8) |
| 9 | Visita all'ex centrale di Caorso | L'Avvocato dell'Atomo | — | §17, §20, §21 | Sintetizzata (§24.3.9) |
| 10 | Capire la fissione: i moderatori | L'Avvocato dell'Atomo | — | §20.4 | Sintetizzata (§24.3.10) |
| 11 | La fisica del reattore (de Pietra) | L'Avvocato dell'Atomo | 2025 | §20.11–20.14 | Sintetizzata |
| 12 | La cinetica del reattore (de Pietra) | L'Avvocato dell'Atomo | 2025 | §20.14–20.17 | Sintetizzata |
| 13 | La termoidraulica del reattore (de Pietra) | L'Avvocato dell'Atomo | 2025 | §20.18–20.22 | Sintetizzata |
| 14 | MIT 22.091 Nuclear Reactor Safety, lezioni 1, 2, 3, 10, 13, 24 (Kadak, 2008) | MIT OpenCourseWare | 2008 | §8, §10, §20, §21 | Sintetizzata (§25.2) |
| 15 | MIT 22.01 lezioni 16, 24, 26, 28 (costruzione, transitori, Chernobyl, viaggio a Chernobyl) | MIT OpenCourseWare | 2016 circa | §4, §8, §20 | Sintetizzata (§25.3, §25.6) |
| 16 | MIT 22.01 lezioni 27, 29 (danno da radiazione nei materiali) | MIT OpenCourseWare | 2016 circa | §21 | Sintetizzata (§25.4) |
| 17 | MIT 22.01 lezioni 30–35 (dose, medicina nucleare, effetti biologici, rischio, ormesi, irraggiamento degli alimenti) | MIT OpenCourseWare | 2016 circa | §8, §20.11 | Sintetizzata (§25.5, §25.9) |
| 18 | MIT 22.01 lezioni 2, 20, 21, 23 (usi della radiazione, energia nucleare, trasporto, diffusione) | MIT OpenCourseWare | 2016 circa | §20 | Letta per estratti |
| 19 | MIT 22.04 lezione 1 (storia del nucleare) | MIT OpenCourseWare | — | §4 | Sintetizzata (§25.6) |
| 20 | Nuclear Technology 101, lezione 2 | MIT | — | §2, §20 | Sintetizzata (§25.7) |
| 21 | 22.033 Nonconventional Reactors: lezioni 1, 3; presentazioni 007, 008, 010 | MIT OpenCourseWare | — | §16, §23 | Sintetizzata (§25.8) |
| — | Restanti lezioni di 22.01 (3, 5–8, 12, 17–19, 22, 25) e presentazioni 009 di 22.033 | MIT OpenCourseWare | — | — | Da leggere |

---

### Avvertenza

Questo manuale ha scopo divulgativo e tecnico-informativo. Non sostituisce le norme, gli standard ufficiali e il giudizio di professionisti abilitati. I dati economici e normativi cambiano rapidamente: ogni cifra è accompagnata dalla fonte e dalla data di riferimento.
