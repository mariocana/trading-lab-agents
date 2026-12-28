# Il desk di ricerca: il disegno

Il desk fa tre cose a monte di `/lab`: **propone ipotesi, le contesta sulle fonti, e misura l'edge** prima che esista
una riga di EasyLanguage. L'obiettivo è qualsiasi idea che regga. Le istruzioni operative sono in `SKILL.md`; le
regole in vigore le dà il Lab (`python3 backtest-engine/lab/cliente.py --ruolo agente regole`).

## Il percorso di un'idea

| passo | chi | cosa | esce |
|---|---|---|---|
| 1 | `/ricerca` | nome, orizzonte e mercato; cosa è già stato fatto | l'idea nel Lab, o un rifiuto se è fuori perimetro |
| 2 | `ricerca-ricercatore` | ipotesi falsificabile, meccanismo, chi perde, fonti, regola eseguibile, soglia | `ipotesi` |
| 3 | `ricerca-critico` | riapre le fonti, filtro del tipo di fonte, conto dei costi | `critica`: GO o KILL, con una riga `RISERVA` |
| 4 | `ricerca-coder` | la regola come strategia del motore, senza vedere numeri | il codice e la meccanica |
| 5 | il Lab | la misura sull'in-sample | SOPRA o SOTTO SOGLIA |
| 6 | `/ricerca` | mette in fila ipotesi, critica e misura | `dossier` |
| 7 | Mario | se l'idea passa, decide se vale una SPEC | l'idea passa a `/lab` |

- La soglia si scrive al passo 2, prima di misurare: non può stare sotto i minimi del perimetro, può essere più severa.
- Ricercatore, critico e coder non vedono mai una misura, né la propria né quelle di altre idee.
- L'ordine dei caricamenti nel Lab è la prova: ipotesi prima della critica, critica prima del codice, codice prima della
  misura.
- Ogni idea entra nel Lab appena nasce, e ogni misura conta.

## Il perimetro

Sta nel Lab, come impostazione `perimetro` versionata, e lo cambia solo Mario. Orizzonti accesi, mercati con dati,
destinazioni, minimi e tetto si leggono solo da lì: questo file non li riporta.

## Le due porte

| | parte da | cosa fa il ricercatore |
|---|---|---|
| **user** | un'osservazione, un paper, una strategia di un praticante portata da Mario | la mette in forma |
| **researcher** | un tema, o una ricerca libera su paper e praticanti | propone l'ipotesi, nella stessa forma |

Dal passo 2 in poi il percorso è identico, e il critico non sa chi l'ha proposta. La variante di un'idea ferma è
un'idea nuova, con il riferimento alla madre.

## Cosa ferma un'idea

Il critico dà KILL solo per ragioni che la misura non può smentire: fuori perimetro, regola non eseguibile, conto dei
costi che non passa nemmeno nel caso favorevole, trade minimi irraggiungibili, dati che non abbiamo, variante non
dichiarata. Fonti deboli, nessun flusso obbligato e nessuno che perde sono punti deboli. Una fonte che non si apre è
«non verificato», non «no».

## Il dossier

| sezione | chi la scrive |
|---|---|
| Ipotesi, meccanismo, chi perde e perché non smette | ricercatore |
| Fonti: autore, anno, dove, pagina o post, cosa dice | ricercatore, verificate dal critico |
| I filtri del tipo di fonte, uno per riga, con sì / no / non verificato | critico |
| Cosa la ucciderebbe, e la soglia della misura | ricercatore, prima della misura |
| Controllo negativo: dove il vantaggio non deve esserci, e l'esito | ricercatore prima; il desk confronta dopo |
| Misura | il Lab |
| I punti deboli che la SPEC deve guardare | critico |

## La misura preliminare

Gira dai trade del motore, al netto di costi e slippage, **solo sull'in-sample** del perimetro. È uno sguardo ai dati:
conta nel tetto e nel totale delle idee. Non autorizza una strategia: al massimo la propone. Il resto (fuori campione,
robustezza, conti) è di `/lab`.
