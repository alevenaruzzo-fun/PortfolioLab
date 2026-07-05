# FinancialEngineSpecification.md

# PortfolioLab - Financial Engine Specification

Version: 1.0

Status: Draft

---

# 1. Scopo del Documento

Questo documento definisce le specifiche funzionali e matematiche del motore finanziario di PortfolioLab.

L'obiettivo è descrivere in modo rigoroso:

- gli algoritmi finanziari;
- le metriche di performance;
- le metriche di rischio;
- i modelli quantitativi;
- le simulazioni;
- le regole di calcolo.

Questo documento non contiene implementazioni software.

Le implementazioni appartengono al Business Layer.

---

# 2. Obiettivi

Il motore finanziario deve garantire:

- correttezza matematica;
- riproducibilità dei risultati;
- determinismo (quando applicabile);
- modularità;
- testabilità;
- indipendenza dalla UI e dal database.

Ogni algoritmo implementato deve essere conforme alle specifiche qui definite.

---

# 3. Principi Generali

Tutti i calcoli devono rispettare i seguenti principi.

## Determinismo

A parità di input, il risultato deve essere identico.

---

## Riproducibilità

Gli algoritmi stocastici devono consentire l'impostazione di un seed.

---

## Separazione delle responsabilità

Gli algoritmi finanziari appartengono esclusivamente al Business Layer.

---

## Precisione

Le formule devono privilegiare la correttezza rispetto alle ottimizzazioni premature.

---

# 4. Struttura del Motore

Il motore finanziario è composto da moduli indipendenti.

Portfolio Engine

↓

Performance Engine

↓

Allocation Engine

↓

Risk Engine

↓

Simulation Engine

↓

Optimization Engine

Ogni motore possiede responsabilità indipendenti.

---

# 5. Portfolio Engine

Responsabilità

- costruzione delle posizioni;
- calcolo del costo medio;
- valore di mercato;
- plusvalenze e minusvalenze;
- peso percentuale;
- esposizioni.

Input

- Portfolio
- Transaction
- PriceHistory

Output

- Position
- Portfolio Summary

---

# 6. Performance Engine

Responsabilità

Calcolare le performance del portafoglio.

Metriche previste

- Valore iniziale
- Valore finale
- Profit/Loss
- Profit/Loss %
- Total Return
- Annualized Return (CAGR)
- Time Weighted Return (TWR)
- Money Weighted Return (MWR)
- Internal Rate of Return (IRR)
- Dividend Return
- Total Return comprensivo di dividendi

---

# 7. Allocation Engine

Responsabilità

Calcolare l'allocazione reale del portafoglio.

Analisi previste

- ETF
- Asset Class
- Paesi
- Settori
- Valute
- Benchmark
- Provider
- Replica
- Dimensione aziendale (Large/Mid/Small Cap)

L'allocazione deve essere calcolata considerando le esposizioni effettive degli ETF quando disponibili.

---

# 8. Risk Engine

Responsabilità

Calcolare il rischio del portafoglio.

Metriche previste

- Volatilità
- Downside Deviation
- Maximum Drawdown
- Sharpe Ratio
- Sortino Ratio
- Treynor Ratio
- Beta
- Alpha
- Tracking Error
- Information Ratio
- Value at Risk (VaR)
- Conditional Value at Risk (CVaR)
- Calmar Ratio
- Ulcer Index

Ogni metrica dovrà essere documentata con:

- definizione;
- ipotesi;
- input richiesti;
- output;
- eventuali limitazioni.

---

# 9. Correlation Engine

Responsabilità

Analizzare la dipendenza tra gli strumenti.

Metriche

- Correlation Matrix
- Covariance Matrix
- Rolling Correlation

---

# 10. Diversification Engine

Responsabilità

Analizzare il livello di diversificazione.

Metriche

- concentrazione per ETF;
- concentrazione geografica;
- concentrazione settoriale;
- concentrazione valutaria;
- concentrazione provider;
- concentrazione benchmark.

In futuro potranno essere aggiunti indicatori quantitativi dedicati alla concentrazione.

---

# 11. Simulation Engine

Responsabilità

Simulare scenari di investimento.

Funzionalità previste

- PAC
- Investimento una tantum
- Ribilanciamento
- Contributi periodici
- Prelievi periodici
- Inflazione
- Commissioni
- Tassazione (configurabile)

Le simulazioni devono essere completamente riproducibili.

---

# 12. Optimization Engine

Responsabilità

Ottimizzare l'allocazione del portafoglio.

Algoritmi previsti

- Efficient Frontier
- Mean-Variance Optimization
- Minimum Volatility
- Maximum Sharpe
- Risk Parity
- Black-Litterman
- Portfolio Constraints

---

# 13. Monte Carlo Engine

Responsabilità

Generare scenari probabilistici.

Caratteristiche

- numero simulazioni configurabile;
- seed configurabile;
- distribuzioni documentate;
- risultati statisticamente riassunti.

Output previsti

- distribuzione dei risultati;
- intervalli di confidenza;
- probabilità di raggiungimento degli obiettivi.

---

# 14. Stress Test Engine

Responsabilità

Valutare la resilienza del portafoglio.

Scenari previsti

- crisi finanziarie storiche;
- shock di mercato;
- variazioni dei tassi;
- inflazione elevata;
- deprezzamento valutario.

I parametri degli scenari dovranno essere configurabili.

---

# 15. Benchmark Engine

Responsabilità

Confrontare il portafoglio con uno o più benchmark.

Analisi previste

- rendimento relativo;
- tracking error;
- alpha;
- beta;
- information ratio;
- performance cumulata.

---

# 16. Gestione delle Valute

Tutti i calcoli devono essere coerenti con la valuta base del portafoglio.

Quando necessario, i valori devono essere convertiti utilizzando i tassi di cambio disponibili.

La logica di conversione deve essere centralizzata.

---

# 17. Precisione Numerica

Le operazioni devono minimizzare gli errori di arrotondamento.

Le regole di arrotondamento devono essere uniformi in tutto il progetto.

---

# 18. Gestione dei Dati Mancanti

Ogni algoritmo deve definire esplicitamente il comportamento in presenza di dati mancanti.

Le possibili strategie includono:

- interruzione del calcolo;
- esclusione controllata;
- interpolazione (solo se esplicitamente prevista).

Ogni scelta dovrà essere documentata.

---

# 19. Specifica degli Algoritmi

Ogni nuovo algoritmo aggiunto al progetto dovrà essere documentato utilizzando il seguente schema.

## Nome

## Scopo

## Input

## Output

## Ipotesi

## Formula matematica

## Limitazioni

## Complessità computazionale (se rilevante)

## Casi limite

## Test da implementare

---

# 20. Validazione

Ogni algoritmo implementato deve essere validato mediante:

- unit test;
- casi deterministici;
- confronto con esempi noti;
- verifica dei casi limite.

Quando possibile, i risultati dovranno essere confrontati con fonti autorevoli o strumenti di riferimento.

---

# 21. Estensibilità

Il motore finanziario è progettato per essere esteso nel tempo.

Nuovi algoritmi dovranno essere aggiunti senza modificare quelli esistenti.

Ogni estensione dovrà rispettare la struttura definita in questo documento.

---

# 22. Stato del Documento

Questo documento rappresenta la specifica ufficiale del motore finanziario di PortfolioLab.

Le implementazioni presenti nel Business Layer dovranno rispettare integralmente quanto qui definito.

Ogni modifica sostanziale alle regole di calcolo dovrà essere registrata anche nel DecisionLog.md.