## 30. Nucleare o rinnovabili? Il confronto dei costi

Il capitolo 13 riporta i costi livellati (LCOE) delle diverse fonti. Questo capitolo li mette uno accanto all'altro con le altre voci che contano davvero: quanto produce un impianto in un anno, quanto dura, quanto ci vuole a costruirlo, dove vanno i soldi e quanto costa la rete che serve per usarlo.

### 30.1 Il costo del kWh, impianto per impianto

✅ Secondo lo studio NEA/EPRI *The Costs of Generating Electricity 2025* (§13.1), il nucleare esistente con la vita allungata costa 39–64 USD/MWh, il nuovo nucleare "di serie" 56–87, i primi progetti 95–168, gli SMR 94–191; fotovoltaico 33–149, eolico a terra 36–141, idroelettrico 33–175. I campi sono larghi perché cambiano con il paese, il sole, il vento e il costo del denaro.

⚠️ L'LCOE misura il costo di **un impianto**, non quello del **sistema**: non contiene gli accumuli, le reti e la riserva che servono quando il sole e il vento mancano.

### 30.2 Le differenze che l'LCOE non mostra

| Voce | Nucleare | Eolico a terra | Fotovoltaico | Fonte |
|---|---|---|---|---|
| Fattore di capacità (Stati Uniti, 2024) | 90,8% | 34,3% | 23,2% | [EIA, Electric Power Monthly, tab. 6.07.B](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_6_07_b) |
| Durata ipotizzata nei calcoli NEA | 60 anni | 25 anni | 25 anni | [NEA, The Costs of Decarbonisation, 2019](https://www.oecd.org/content/dam/oecd/en/publications/reports/2019/01/the-costs-of-decarbonisation_g1g9f42f/9789264312180-en.pdf) |
| Tempo di costruzione ipotizzato | 7 anni | 1 anno | 1 anno | stessa fonte |
| Quota dell'investimento sul costo di tutta la vita | circa 70% | circa 74% | quasi 80% | stessa fonte |
| Costi di rete e di sistema (Finlandia, quota 10% → 30%) | 2,37 → 2,20 USD/MWh | 17,79 → 23,56 | 46,67 → 54,22 | [NEA, System Effects, 2012, tab. ES.2](https://oecd-nea.org/upload/docs/application/pdf/2019-12/7056-system-effects.pdf) |

✅ **La durata.** Negli Stati Uniti la licenza di una centrale vale 40 anni e si rinnova di 20 anni alla volta ([NRC](https://www.nrc.gov/licensing-applications/operating-reactor-licensing/reactor-license-renewal/reactor-license-renewal-process)); alcune unità sono già autorizzate fino a 80 anni. Un impianto nucleare costruito oggi può quindi lavorare per due o tre "generazioni" di pannelli e pale.

✅ **I costi di sistema crescono con la quota di rinnovabili variabili.** Nello studio NEA del 2019 il costo di sistema delle fonti variabili sale da circa 7 USD/MWh con una quota del 10% a 17,5 con il 30%, 30 con il 50% e circa 50 con il 75% ([NEA, 2019](https://www.oecd.org/content/dam/oecd/en/publications/reports/2019/01/the-costs-of-decarbonisation_g1g9f42f/9789264312180-en.pdf); [sintesi](https://www.oecd-nea.org/upload/docs/application/pdf/2019-12/7335-system-costs-es.pdf)).

✅ **Il suolo.** Per unità di elettricità il nucleare usa 50 volte meno suolo del carbone e da 18 a 27 volte meno del fotovoltaico a terra ([Our World in Data](https://ourworldindata.org/land-use-per-energy-source)). Il fotovoltaico sui tetti, invece, non consuma suolo nuovo.

✅ **La potenza non è l'energia.** Servono quasi 800 turbine eoliche di taglia media per produrre in un anno quanto un reattore da 900 MW ([MIT Climate Portal](https://climate.mit.edu/ask-mit/how-many-wind-turbines-would-it-take-equal-energy-output-one-typical-nuclear-reactor)). La calcolatrice qui sotto rifà il conto.

<div class="calc-np" id="calc-np">
<h4>Calcolatrice: quanta potenza rinnovabile per la stessa energia?</h4>
<p class="calc-row"><label>Potenza nucleare (MW) <input type="number" id="cn-p" value="1000" min="1" step="10"></label>
<label>Fattore di capacità nucleare (%) <input type="number" id="cn-n" value="90.8" min="1" max="100" step="0.1"></label>
<label>Eolico (%) <input type="number" id="cn-w" value="34.3" min="1" max="100" step="0.1"></label>
<label>Fotovoltaico (%) <input type="number" id="cn-s" value="23.2" min="1" max="100" step="0.1"></label></p>
<div class="calc-out" id="cn-out" aria-live="polite"></div>
<p class="fig-cap">Formula: E = P · CF · 8.760 h; potenza equivalente P' = E / (CF' · 8.760). I fattori di capacità predefiniti sono quelli degli Stati Uniti nel 2024 (EIA); in Italia il sole e il vento danno valori diversi: cambiali per provare. Il conto riguarda solo l'energia di un anno: non dice <em>quando</em> l'energia arriva, che è il problema degli accumuli e della rete.</p>
</div>

<script>
(function(){
  var ids=["cn-p","cn-n","cn-w","cn-s"], o=document.getElementById("cn-out");
  function v(i){var x=parseFloat(document.getElementById(i).value);return isFinite(x)&&x>0?x:NaN;}
  function f(x,d){return x.toLocaleString("it-IT",{maximumFractionDigits:d||0});}
  function go(){
    var P=v("cn-p"),n=v("cn-n")/100,w=v("cn-w")/100,s=v("cn-s")/100;
    if(!(P&&n&&w&&s)){o.textContent="Inserisci valori positivi.";return;}
    var E=P*n*8760; // MWh
    o.innerHTML="<p><b>"+f(P)+" MW</b> di nucleare producono circa <b>"+f(E/1e6,2)+" TWh</b> in un anno.</p>"+
      "<p>Per la stessa energia servono circa <b>"+f(E/(w*8760))+" MW di eolico</b> ("+f(n/w,1)+" volte) oppure <b>"+f(E/(s*8760))+" MW di fotovoltaico</b> ("+f(n/s,1)+" volte).</p>";
  }
  ids.forEach(function(i){document.getElementById(i).addEventListener("input",go);});
  go();
})();
</script>

### 30.3 Pro e contro, in breve

| | Nucleare | Eolico e fotovoltaico |
|---|---|---|
| **Costruzione** | Lunga (anni) e rischiosa per i primi di serie (§13.2); molto capitale fermo a lungo | Rapida (mesi); moduli piccoli, rischio di cantiere basso |
| **Esercizio** | Produce quasi sempre, a potenza programmabile; combustibile poco influente sul costo | Costi d'esercizio bassi; produzione legata al meteo e all'ora |
| **Manutenzione** | Fermate programmate per la ricarica; personale molto qualificato; autorità di controllo | Semplice; ricambi e pulizia; repowering a fine vita |
| **Durata** | 60 anni, fino a 80 con le estensioni | 25 anni nelle ipotesi NEA |
| **Fine vita** | Smantellamento e rifiuti da accantonare durante l'esercizio (§13.4, §29) | Riciclo di pannelli e pale; volumi grandi ma non radioattivi |
| **Rete** | Pochi grandi nodi; costi di sistema bassi | Costi di sistema che crescono con la quota (§30.2) |
| **Suolo** | Minimo | Molto, salvo tetti e aree già costruite |

### 30.4 Quando conviene l'uno e quando l'altro

> 🧭 **Valutazione.** Le fonti istituzionali non dicono "o l'uno o l'altro". La NEA (2019) indica come mix realistico per molti paesi OCSE il **30–40% di eolico e solare** e il **40–60% di fonti programmabili a basse emissioni**, come il nucleare o l'idroelettrico ([NEA, 2019](https://www.oecd.org/content/dam/oecd/en/publications/reports/2019/01/the-costs-of-decarbonisation_g1g9f42f/9789264312180-en.pdf)). Da qui, in pratica:
>
> - **Conviene subito il rinnovabile** quando serve energia pulita in fretta, la quota di sole e vento è ancora bassa, ci sono tetti e aree già costruite, e il problema è ridurre il gas nelle ore di sole e di vento.
> - **Conviene il nucleare** quando la quota di rinnovabili variabili è già alta e i costi di sistema salgono, quando serve energia stabile per l'industria o per il calore, quando il suolo è scarso (come in montagna e nelle valli alpine), e quando lo Stato può garantire un quadro stabile per decenni, perché il costo del denaro pesa più di tutto il resto (§13.4).
> - **Conviene sempre** allungare la vita delle centrali esistenti: è l'energia pulita che costa meno (§13.1).
>
> Il nucleare non sostituisce le rinnovabili: fa il lavoro che le rinnovabili da sole fanno male, cioè esserci anche di notte e senza vento.
