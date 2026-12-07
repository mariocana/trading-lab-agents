# EasyLanguage Essentials Programmers Guide

La guida di TradeStation (versione 8.3, 143 pagine), messa qui il 04/12/2026 perché il coder la consulti quando ha
un dubbio su un costrutto. Non è un manuale di MultiCharts.

- `EasyLanguage_Essentials.pdf`: l'originale.
- `EasyLanguage_Essentials.txt`: il testo estratto, con una riga `===== pagina N =====` per pagina del PDF. Si cerca
  con Grep e poi si legge la pagina giusta (nel txt, o nel PDF con `pages` se servono tabelle o figure).

**Pagine:** pagina del PDF = pagina stampata nel libro + 10.

## Cosa serve per le strategie (pagine del PDF)

| Argomento | Pagine |
|---|---|
| Struttura del programma, MaxBarsBack | 15–17 |
| Barre: BarType, BarInterval, CurrentBar, BarNumber | 18–19 |
| Prezzi, volumi, data e ora (Date, Time), multi-data, sessione | 20–26 |
| Elementi del linguaggio: punteggiatura, operatori, precedenza, parole riservate, skip words | 37–45 |
| Inputs, Variables, Arrays, IntrabarPersist, tipi numerici, riferimento storico `x[1]` | 46–55 |
| If/Then/Else, Begin/End, Once, Switch/Case | 56–58 |
| For, While, Repeat/Until | 59–60 |
| Print e file (per il debug) | 69–71 |
| **Strategie**: sintassi degli ordini, calcolo del motore, intrabar order generation, struttura, nomi dei segnali, size, `Open next bar` | 89–95 |
| MarketPosition, EntryPrice, BarsSinceEntry e simili; parole delle performance | 96–99 |
| Stop incorporati (SetStopLoss, SetProfitTarget, SetExitOnClose, ...) | 100 |
| Attributi del simbolo (BigPointValue, MinMove, PriceScale) | 101–102 |
| Legare uscita e ingresso (`From Entry`) | 103 |
| Proprietà della strategia | 110–112 |
| Funzioni: input, parametri numericref/series, memoria | 116–121 |

## MultiCharts non è TradeStation

PowerLanguage di MultiCharts è quasi tutto compatibile con EasyLanguage, ma:
- in MultiCharts non ci sono le parti della piattaforma TradeStation: TradeManager e Advanced Order Automation
  (104–109), Strategy Automation e i server di TradeStation (113–115), RadarScreen (131–133), OptionStation,
  GetFundData, Commentary;
- se la guida e il codice che già compila e replica in MultiCharts (`multicharts/strategies/*/`,
  `multicharts/lab/*/`, o con `esporta`) dicono cose diverse, vale il codice che gira in MultiCharts;
- per le parole che la guida non ha (Bar Magnifier, funzioni dei conti e simili) la guida non aiuta: si chiede al
  desk invece di inventare.
