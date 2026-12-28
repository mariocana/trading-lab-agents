# Come scegliere un paper prima di spenderci una misura

**Il problema:** molto di ciò che è pubblicato non regge.

- **McLean e Pontiff** (*Journal of Finance*, 2016), 97 predittori: rendimenti 26% più bassi fuori campione e 58% più
  bassi dopo la pubblicazione.
- **Hou, Xue e Zhang** (*Review of Financial Studies*, 2020), oltre 450 anomalie: una quota grande non si replica, e di
  più alzando l'asticella a t ≥ 3. Il numero esatto è contestato (Chen e Zimmermann), il fenomeno no.

«Pubblicato su una buona rivista» non basta. Serve un filtro che si applica senza scrivere codice.

## Il filtro: dieci domande

| # | domanda | perché |
|---|---|---|
| 1 | **È testato su futures**, o almeno sull'indice o sul sottostante che misuriamo? | un effetto su azioni singole o ETF può non trasferirsi |
| 2 | **È replicato** da autori indipendenti, o su molti mercati e periodi? | un solo paper su un solo mercato è il caso tipico che sparisce |
| 3 | **Ha un meccanismo di flusso forzato?** Hedging, ribilanciamenti, benchmark di esecuzione, fornitura di liquidità | un flusso obbligato non sparisce perché qualcuno l'ha pubblicato; un pattern comportamentale sì |
| 4 | **Riporta i costi**, e l'edge per trade è più grande del costo per trade? | un edge piccolo se lo mangiano i costi |
| 5 | **Rispetta i vincoli del suo orizzonte** in `PERIMETRO`? | fuori dai vincoli non si può misurare |
| 6 | **Quanti anni ha?** | dopo la pubblicazione l'edge cala: va pre-registrato aspettandosi anche zero |
| 7 | **Il t del paper è alto?** (in letteratura, per i test multipli, si chiede t ≥ 3) | dà il prior |
| 8 | **Il campione arriva oltre il 2021**, o un lavoro recente mostra l'effetto vivo dopo il 2021? | anche effetti solidi su riviste di primo livello si sono spenti: l'*overnight drift* è stato dichiarato scomparso dagli stessi autori |
| 9 | **I dati che il segnale richiede li abbiamo?** | un effetto condizionato su dati proprietari non è misurabile |
| 10 | **Il segnale è relativo** (A − B, long-short, cross-asset)? Allora tutte le gambe devono essere misurabili | con una gamba sola resta il timing meno il drift di quella gamba: il prior non è lo Sharpe del paper |

**Come si usa.** Le domande **1, 3 e 8** sono quelle che il critico chiama eliminatorie: se ne manca una, segna
`RISERVA`. La 5 e la 9 fermano l'idea solo se la regola è davvero fuori dai vincoli o i dati non si possono avere. Le
altre danno il prior: decidono quanto aspettarsi, e quindi la soglia da pre-registrare. A decidere è la misura: il
filtro serve a non spendere tempo su un'idea che parte già sbagliata.

## Dove cercare, in ordine di affidabilità

1. *Journal of Finance*, *Journal of Financial Economics*, *Review of Financial Studies*; poi *JFQA*, *Review of Finance*.
2. *Journal of Futures Markets* e *Journal of Financial Markets* (microstruttura e intraday).
3. Quantpedia, Alpha Architect, CXO Advisory: schede e verifiche critiche.
4. SSRN e arXiv: non referati. Guardare autori, citazioni, e se poi è stato pubblicato.
5. Google Scholar, «citato da»: chi l'ha replicato o smentito. È il modo più rapido per la domanda 2.

**Da sapere:** molta letteratura solida è a frequenza giornaliera o mensile, e gli effetti intraday ad altissima
frequenza richiedono dati di book e vengono mangiati dai costi.

## Fonti

- [McLean e Pontiff](https://www.gwern.net/doc/economics/2016-mclean.pdf)
- [Hou, Xue, Zhang, sintesi Alpha Architect](https://alphaarchitect.com/replicating-anomalies/)
