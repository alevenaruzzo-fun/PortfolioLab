# DomainModel.md

# PortfolioLab - Domain Model

Version: 1.0

Status: Draft

---

# 1. Scopo del Documento

Questo documento descrive il modello di dominio di PortfolioLab.

Il Domain Model rappresenta il linguaggio comune dell'applicazione e definisce le entità, le relazioni e le regole fondamentali del dominio finanziario.

Questo documento è indipendente dall'implementazione.

Non descrive:

- il database;
- la UI;
- gli algoritmi;
- la roadmap;
- gli sprint.

La sua unica responsabilità è descrivere il dominio.

---

# 2. Principi del Modello

Il modello di dominio segue i seguenti principi.

- Ogni entità rappresenta un concetto reale del dominio.
- Ogni entità possiede una propria identità.
- Le relazioni sono esplicite.
- I dati derivati non vengono persistiti se possono essere ricalcolati.
- La logica di business non appartiene alle entità ma agli Engine del Business Layer.

---

# 3. Entità Principali

## ETF

Rappresenta uno strumento finanziario negoziabile.

Attributi principali

- ISIN
- Ticker
- Nome
- Provider
- Benchmark
- Replica
- Categoria
- Asset Class
- Valuta
- Mercato
- TER
- Data di lancio
- Stato

Relazioni

- possiede uno storico prezzi;
- può appartenere a più portafogli;
- possiede metadati geografici;
- possiede metadati settoriali;
- possiede composizione (holdings).

---

## Portfolio

Rappresenta un insieme di investimenti gestiti dall'utente.

Attributi principali

- Nome
- Descrizione
- Valuta base
- Benchmark
- Profilo di rischio
- Data di creazione

Relazioni

- contiene operazioni;
- genera posizioni;
- utilizza benchmark;
- produce analisi.

---

## Transaction

Rappresenta una singola operazione effettuata sul portafoglio.

Tipologie previste

- Acquisto
- Vendita
- Dividendo
- Commissione
- Movimento di cassa
- Rettifica (eventuale estensione futura)

Attributi principali

- Data
- Tipo
- Quantità
- Prezzo
- Commissioni
- Imposte
- Broker
- Note

Relazioni

- appartiene ad un portafoglio;
- riguarda un ETF.

---

## Position

Rappresenta la posizione corrente derivata dalle transazioni.

Non è modificabile manualmente.

Viene sempre calcolata.

Attributi derivati

- Quantità
- Costo medio
- Prezzo corrente
- Valore
- Plusvalenza
- Peso percentuale

---

## PriceHistory

Storico delle quotazioni.

Attributi

- Data
- Prezzo di chiusura
- Valuta

Relazioni

- appartiene ad un ETF.

---

## Broker

Intermediario utilizzato per le operazioni.

Attributi

- Nome
- Valuta
- Commissioni (informative)
- Note

---

## Benchmark

Indice di riferimento utilizzato per confrontare il portafoglio.

Attributi

- Nome
- Ticker
- Valuta
- Provider

---

## Currency

Valuta utilizzata nel sistema.

Attributi

- Codice ISO
- Nome
- Simbolo

---

## ExchangeRate

Tasso di cambio tra due valute.

Attributi

- Data
- Valuta origine
- Valuta destinazione
- Tasso

---

## CashMovement

Movimento di liquidità.

Attributi

- Data
- Importo
- Valuta
- Descrizione

---

## Dividend

Pagamento di dividendi.

Attributi

- Data
- Importo
- Valuta
- ETF

---

# 4. Entità di Supporto

Le seguenti entità descrivono metadati utilizzati dagli algoritmi di analisi.

## CountryExposure

Distribuzione geografica di un ETF.

## SectorExposure

Distribuzione settoriale.

## AssetClassExposure

Distribuzione per asset class.

## Holding

Composizione dell'ETF.

Può rappresentare:

- aziende;
- titoli obbligazionari;
- altri ETF.

---

# 5. Relazioni Principali

Portfolio

↓

Transaction

↓

ETF

↓

PriceHistory

Parallelamente

ETF

↓

CountryExposure

↓

SectorExposure

↓

Holding

---

# 6. Regole di Business (Invariants)

Le seguenti regole devono essere sempre rispettate.

Una Position non viene mai modificata manualmente.

Una Position deriva esclusivamente dalle Transaction.

Un ETF è identificato univocamente dal proprio ISIN.

Ogni Transaction appartiene ad un solo Portfolio.

Ogni PriceHistory appartiene ad un solo ETF.

Ogni Benchmark è indipendente dal Portfolio.

I dati storici non vengono modificati.

---

# 7. Dati Derivati

I seguenti valori non vengono persistiti come fonte primaria ma calcolati dal Business Layer.

- Valore del portafoglio
- Costo medio
- Performance
- Rendimento
- Peso percentuale
- Esposizione geografica
- Esposizione settoriale
- Esposizione valutaria
- Indicatori di rischio

---

# 8. Evoluzione del Modello

Nuove entità potranno essere aggiunte solo se rappresentano un nuovo concetto del dominio.

Le modifiche alle entità esistenti devono essere ridotte al minimo.

La stabilità del Domain Model è una priorità del progetto.

---

# 9. Stato del Documento

Questo documento rappresenta il modello concettuale del dominio.

Le implementazioni SQLAlchemy, i Repository, gli Engine e gli algoritmi dovranno rispettare quanto definito in questo documento.

Ogni modifica al modello di dominio dovrà essere registrata anche nel DecisionLog.md.