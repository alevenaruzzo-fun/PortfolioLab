# DecisionLog.md

# PortfolioLab - Architecture Decision Log

Version: 1.0

Status: Active

---

# 1. Scopo del Documento

Questo documento registra tutte le decisioni architetturali, progettuali e tecnologiche del progetto PortfolioLab.

Non sostituisce Git.

Git registra **cosa è cambiato**.

DecisionLog registra **perché è cambiato**.

Ogni decisione significativa deve essere documentata prima o contestualmente alla sua implementazione.

L'obiettivo è garantire la tracciabilità delle decisioni durante tutto il ciclo di vita del progetto.

---

# 2. Quando Aggiornare il Documento

Il documento deve essere aggiornato quando viene presa una decisione riguardante:

- architettura;
- struttura del database;
- tecnologie utilizzate;
- algoritmi finanziari;
- organizzazione del codice;
- workflow di sviluppo;
- convenzioni di progetto;
- modifiche permanenti all'architettura.

Non è necessario registrare:

- bug fix;
- refactoring minori;
- modifiche di stile;
- aggiornamenti della documentazione.

---

# 3. Regole

Ogni decisione deve essere:

- numerata;
- datata;
- motivata;
- indipendente;
- immutabile.

Una decisione già registrata non deve essere modificata.

Se una decisione viene superata, deve essere creata una nuova decisione che la sostituisce.

---

# 4. Template Decisione

Ogni decisione utilizza il seguente formato.

---

## DEC-XXX

Data

Stato

Categoria

Titolo

### Contesto

Perché era necessario prendere questa decisione.

### Decisione

Decisione presa.

### Motivazione

Perché questa soluzione è stata scelta.

### Alternative Valutate

Elenco delle principali alternative considerate.

### Conseguenze

Vantaggi.

Svantaggi.

Impatto futuro.

---

# 5. Decisioni Iniziali

Le seguenti decisioni costituiscono la base architetturale del progetto.

---

## DEC-001

Data

2026-07-05

Stato

Accettata

Categoria

Architettura

Titolo

Architettura a tre layer

### Contesto

È necessario progettare un sistema facilmente estendibile e indipendente dall'interfaccia grafica.

### Decisione

Il software viene suddiviso in:

- Presentation Layer
- Business Layer
- Data Layer

### Motivazione

La separazione dei layer migliora:

- modularità;
- testabilità;
- manutenibilità;
- riutilizzo del codice.

### Alternative Valutate

Architettura monolitica.

### Conseguenze

La UI può essere sostituita senza modificare il Business Layer.

---

## DEC-002

Data

2026-07-05

Stato

Accettata

Categoria

UI

Titolo

Utilizzo iniziale di Streamlit

### Contesto

È necessario sviluppare rapidamente una prima versione funzionante.

### Decisione

La prima interfaccia verrà sviluppata utilizzando Streamlit.

### Motivazione

Permette uno sviluppo molto rapido mantenendo il focus sul motore finanziario.

### Alternative Valutate

- React
- PySide
- Flutter

### Conseguenze

In futuro Streamlit potrà essere sostituito senza modificare il Business Layer.

---

## DEC-003

Data

2026-07-05

Stato

Accettata

Categoria

Database

Titolo

SQLite come database iniziale

### Contesto

È necessario disporre di un database semplice durante le prime fasi dello sviluppo.

### Decisione

Il progetto utilizza SQLite.

### Motivazione

- configurazione minima;
- database locale;
- nessun server richiesto;
- ottimo per sviluppo e test.

### Alternative Valutate

PostgreSQL.

### Conseguenze

L'uso di SQLAlchemy consentirà una futura migrazione con impatto limitato.

---

## DEC-004

Data

2026-07-05

Stato

Accettata

Categoria

ORM

Titolo

Utilizzo di SQLAlchemy

### Contesto

È necessario mantenere indipendenza dal database.

### Decisione

Utilizzare SQLAlchemy 2.x come ORM.

### Motivazione

Permette di separare il modello dati dal database sottostante.

### Alternative Valutate

SQL diretto.

### Conseguenze

Maggiore portabilità e manutenibilità.

---

## DEC-005

Data

2026-07-05

Stato

Accettata

Categoria

Business Logic

Titolo

La logica finanziaria appartiene esclusivamente al Business Layer

### Contesto

Le formule finanziarie rappresentano il cuore del progetto.

### Decisione

Ogni algoritmo finanziario deve essere implementato esclusivamente nel Business Layer.

### Motivazione

Garantisce:

- testabilità;
- riutilizzo;
- indipendenza dalla UI.

### Alternative Valutate

Calcoli distribuiti tra UI e database.

### Conseguenze

Tutti gli algoritmi saranno centralizzati negli Engine.

---

## DEC-006

Data

2026-07-05

Stato

Accettata

Categoria

Sviluppo

Titolo

Sviluppo incrementale basato su Sprint

### Contesto

Il progetto è destinato ad evolvere nel tempo.

### Decisione

Lo sviluppo avviene tramite Sprint brevi e completamente testabili.

### Motivazione

Riduce il rischio di regressioni.

Mantiene sempre una versione funzionante.

### Alternative Valutate

Sviluppo per macro-fasi.

### Conseguenze

Ogni Sprint termina con test, review e commit Git.

---

## DEC-007

Data

2026-07-05

Stato

Accettata

Categoria

Testing

Titolo

Testing continuo

### Contesto

Gli algoritmi finanziari devono produrre risultati affidabili.

### Decisione

Ogni componente pubblico deve essere coperto da test automatici.

### Motivazione

I test rappresentano il principale strumento di verifica del motore finanziario.

### Alternative Valutate

Testing manuale.

### Conseguenze

Ogni bug corretto dovrà generare almeno un nuovo test.

---

## DEC-008

Data

2026-07-05

Stato

Accettata

Categoria

Documentazione

Titolo

Documentazione modulare

### Contesto

La documentazione crescerà insieme al progetto.

### Decisione

Ogni documento possiede una sola responsabilità.

### Motivazione

Riduce duplicazioni e incoerenze.

### Alternative Valutate

Un unico documento contenente tutte le specifiche.

### Conseguenze

Ogni modifica dovrà essere effettuata nel documento corretto.

---

# 6. Convenzioni

Gli identificativi utilizzano il formato

DEC-001

DEC-002

DEC-003

...

La numerazione è progressiva.

I numeri non vengono mai riutilizzati.

---

# 7. Stato del Documento

DecisionLog.md rappresenta la memoria storica delle decisioni progettuali.

Le decisioni registrate costituiscono il riferimento ufficiale dell'architettura del progetto fino a quando non vengono sostituite da una nuova decisione.