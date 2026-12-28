#!/usr/bin/env python3
"""L'elenco di ciò che esiste già, per il ricercatore di `/ricerca mattino`: solo nome e meccanismo in poche parole.

Legge il Lab in sola lettura (idee e strategie), una riga per gruppo (senza _es, _nq...), in ordine alfabetico: niente
esiti, stati, numeri di misura o ordine che li faccia capire. Scrive il file e stampa solo quante righe e quanti KB.
Uso, dalla radice di trading-lab:  python3 .claude/skills/ricerca/elenco_idee.py
"""
import json
import re
import subprocess
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parents[3]
USCITA = RADICE / "research-engine/idee/_gia_fatto/fonti/elenco.txt"    # in `fonti/`: il ricercatore può leggerlo
MASSIMO = 85                                                            # caratteri di meccanismo per riga

# «Bellelli 19:», «Probo FX 08:», «Defendi Vol.2 07 -»: autore e numero sono già nello slug
PREFISSO = re.compile(r"^[A-Z][A-Za-z'.]*(?: (?:FX|TP|AT|Vol\.\d|vol\.\d|\d{4}))* #?\d+ ?[:\-] *")
# Nomi il cui titolo non dice che cosa fa entrare: evento d'ingresso e motivo, presi dalla sola regola (SPEC, ipotesi
# o codice, mai dai risultati). Un nome nuovo e opaco si aggiunge qui.
MECCANISMI = {
    "vaultbreak": "rottura della noise area (apertura di sessione + quota di ATR giornaliero) col VWAP a favore: momentum intraday",
    "vaultbreak_v8": "rottura della noise area (apertura di sessione + quota di ATR giornaliero) col VWAP a favore: momentum intraday",
    "last_half_hour": "rendimento da ieri alle 14:30: ultima mezz'ora nello stesso verso (coperture obbligate)",
    "regime_hmm_last_half_hour": "ultima mezz'ora nel verso del giorno, solo in un regime di volatilità (HMM)",
    "rebalancing": "pesi 60/40 azioni/obbligazioni fuori soglia: contro lo scostamento (ribilanciamento dei fondi)",
    "on_reversal": "movimento notturno: all'apertura contro, verso un ritracciamento (liquidità impaziente)",
    "drift_pullback": "giornata già in drift: primo pullback, si entra nel verso del drift (momentum intraday)",
    "nq_first5": "direzione dei primi 5 minuti cash tenuta fino a chiusura (flusso di apertura)",
    "first5_preopen": "barra pre-apertura e prima barra cash concordi: in quel verso (flusso di apertura)",
    "es_counter": "falso breakout del minimo di ieri, chiusura di nuovo sopra: long (stop intrappolati)",
    "trend_following": "pattern sul giorno prima, stop sul massimo/minimo di oggi in orario europeo: breakout",
    "counter_trend": "rientro dentro le Bollinger in orario europeo, con pattern di sessione: contrarian",
    "gold_gapper": "apertura asiatica fuori dal range di ieri che rientra: si segue la chiusura del gap",
    "gold_asian_range": "rottura del range della sessione asiatica (il flusso di Londra/USA lo rompe)",
    "gold_asian_range_pct1": "rottura del range della sessione asiatica, con filtro sull'ampiezza",
    "asian_range_pct1": "rottura del range della sessione asiatica",
    "vwap_fade": "prezzo lontano dal VWAP oltre una banda di sigma: contro, verso il VWAP",
    "vwap_pullback": "dopo la rottura del range di apertura, primo ritorno al VWAP: nel verso della rottura",
    "vwap_pullback_adx": "primo ritorno al VWAP dopo la rottura del range di apertura, con filtro ADX",
    "orb_breakout": "chiusura oltre il range dei primi 30 minuti cash: continuazione",
    "overnight_bias_orb": "breakout del range di apertura a 15m solo nel verso detto dal range notturno",
    "btc_first30_short": "primi 30 minuti cash USA negativi: short fino al pomeriggio",
    "btc_first30_short_perp": "primi 30 minuti cash USA negativi: short fino al pomeriggio",
    "fx_fix": "attorno al fixing valutario: il dollaro sale prima e scende dopo (flusso obbligato)",
    "monday_long": "long dalla domenica sera al lunedì (giorno della settimana)",
    "monday_long_mc": "long dalla domenica sera al lunedì (giorno della settimana)",
    "picchi_ciclici_banda": "momentum a un estremo ciclico e prezzo oltre una banda di sigma: contro",
    "pullback_linreg15": "pendenza della regressione a 15 barre: limite a metà barra nel verso del trend",
    "saty_phase": "oscillatore (prezzo - EMA21)/ATR oltre soglia nel verso del giorno: momentum",
    "strategydemo_ema_atr": "incrocio EMA 12/26 orario con stop e target in ATR",
    "casario_03_fibonacci_stocastico": "ritracciamento di Fibonacci in trend con medie e stocastico, barre a 4 ore",
    "multi_tf_rsi": "RSI allineato su H4, H1 e M15: ingresso a più timeframe",
    "profili_volumetrici_poc": "il POC del profilo volumetrico mobile si sposta: confronto col balanced target",
    "vibrazioni_01_scalping": "incrocio medie 5/10 su 1-5 minuti (scalping)",
    "vibrazioni_02_day_trading": "rottura di supporti/resistenze o trend di giornata (discrezionale)",
    "vibrazioni_03_swing_trading": "trend following e ritracciamenti a 4 ore o daily (discrezionale)",
    "vibrazioni_05_breakout_trading": "rottura di livello o figura con volume in aumento (discrezionale)",
    "vibrazioni_06_mean_reversion": "lontano dalla media (Bollinger, RSI): contro, verso la media",
}
ASSET = r"(?:ES|NQ|CL|GC|BTCUSDT)"
SUFFISSO = re.compile(r"_(?:es|nq|cl|gc|btcusdt)$")
# code di titolo che dicono a che punto è un'idea o com'è andata
ESITI = re.compile(r"(?i)[,;:]?\s*\b(?:portata in /lab|passata a /lab|sotto il perimetro|per l'OOS|OOS\b|in[- ]sample|"
                   r"sotto soglia|sopra soglia|uccisa|scartata|bocciata|morta|viva|l'ora peggiore|e Sharpe|t ?= ?\d).*$")


def meccanismo(titolo: str) -> str:
    t = PREFISSO.sub("", ESITI.sub("", titolo))
    t = re.sub(r"\((?=[^()]*(?:tutti gli asset|\b" + ASSET + r"\b))[^()]*\)", "", t)    # asset e gruppo
    t = re.sub(r"\s+(?:su|on) " + ASSET + r"\b", "", t)
    t = re.sub(r"\s+", " ", t).strip(" ,;:-")
    if len(t) > MASSIMO:
        t = t[:MASSIMO].rsplit(" ", 1)[0]
        t = re.sub(r"\s*\([^()]*$", "", t).rstrip(" ,;:-")        # una parentesi tagliata a metà
    return t


def leggi(*opzioni: str) -> list[dict]:
    cmd = [sys.executable, str(RADICE / "backtest-engine/lab/cliente.py"), "--ruolo", "mario", "--json", "stato", *opzioni, "--tutti"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr.strip() or "il client del Lab non risponde")
    return json.loads(r.stdout)


gruppi: dict[str, str] = {}
for riga in sorted(leggi("--idee") + leggi(), key=lambda x: x["slug"]):
    nome = SUFFISSO.sub("", riga["slug"])
    testo = MECCANISMI.get(nome) or meccanismo(riga["titolo"] or "")
    if nome not in MECCANISMI and testo.startswith(nome):                   # il titolo è lo slug ripetuto
        testo = ""
    if not gruppi.get(nome):
        gruppi[nome] = testo
if not gruppi:
    sys.exit("il Lab non ha dato nessuna idea: elenco non scritto")
corpo = "".join(f"{n}: {t}\n" if t else f"{n}\n" for n, t in sorted(gruppi.items()))
USCITA.parent.mkdir(parents=True, exist_ok=True)
USCITA.write_text(corpo, encoding="utf8")
print(f"{USCITA.relative_to(RADICE)}: {len(gruppi)} righe, {len(corpo.encode()) / 1024:.1f} KB")
