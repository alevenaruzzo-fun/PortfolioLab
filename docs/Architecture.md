# Architecture.md

# PortfolioLab - Software Architecture Document (SAD)

Version: 1.0

Status: Draft

---

# 1. Visione del Progetto

PortfolioLab è una piattaforma software per la progettazione, simulazione, analisi e monitoraggio di portafogli finanziari.

L'obiettivo del progetto è realizzare uno strumento professionale, modulare ed estendibile che consenta di analizzare portafogli di investimento con un livello di dettaglio superiore rispetto ai comuni portfolio tracker.

PortfolioLab non nasce come semplice applicazione di monitoraggio del patrimonio, ma come motore quantitativo indipendente dall'interfaccia grafica, progettato per crescere nel tempo mantenendo stabilità, testabilità ed elevata qualità del codice.

Il progetto verrà sviluppato seguendo un approccio incrementale basato su Sprint e Software Development Life Cycle (SDLC), mantenendo il software sempre in uno stato funzionante e completamente testabile.

---

# 2. Obiettivi Architetturali

L'architettura del progetto è progettata per soddisfare i seguenti obiettivi:

- Separazione completa tra interfaccia e logica di business.
- Elevata modularità.
- Estendibilità nel lungo periodo.
- Facilità di manutenzione.
- Testabilità completa.
- Indipendenza dal database.
- Indipendenza dall'interfaccia utente.
- Elevata riusabilità del codice.
- Possibilità futura di distribuzione desktop, web, mobile e cloud.

Ogni scelta progettuale dovrà rispettare questi principi.

---

# 3. Visione Architetturale

PortfolioLab è composto da tre layer completamente indipendenti.

```
Presentation Layer
        │
        ▼
Business Layer
        │
        ▼
Data Layer
```

Le dipendenze sono esclusivamente dall'alto verso il basso.

Nessun layer inferiore dovrà conoscere il layer superiore.

---

# 4. Architettura a Layer

## 4.1 Presentation Layer

Responsabilità:

- Interfaccia utente
- Navigazione
- Dashboard
- Grafici
- Tabelle
- Gestione input utente

Tecnologia iniziale:

- Streamlit

In futuro potrà essere sostituito con:

- React
- Flutter
- Desktop UI
- API REST

senza modificare la logica applicativa.

Il Presentation Layer non contiene alcuna logica finanziaria.

---

## 4.2 Business Layer

È il cuore dell'applicazione.

Contiene tutta la logica applicativa.

Esempi:

- Portfolio Engine
- Allocation Engine
- Risk Engine
- Performance Engine
- Simulation Engine
- Optimization Engine

Il Business Layer:

- non conosce Streamlit
- non conosce il database
- lavora esclusivamente con modelli di dominio

Ogni algoritmo finanziario sarà implementato esclusivamente in questo layer.

---

## 4.3 Data Layer

Responsabilità:

- Database
- Repository
- Importazione dati
- Esportazione dati
- Quotazioni
- Cache
- Storico prezzi

Il Data Layer non contiene alcuna logica finanziaria.

---

# 5. Principi Architetturali

Il progetto segue i seguenti principi.

## Single Responsibility Principle

Ogni modulo deve avere una sola responsabilità.

## Separation of Concerns

Interfaccia, logica e persistenza sono completamente separate.

## Modularità

Ogni componente deve poter essere sostituito senza modificare gli altri.

## Estendibilità

Nuove funzionalità devono poter essere aggiunte senza modificare il codice esistente quando possibile.

## Testabilità

Ogni componente deve poter essere testato in modo indipendente.

## Manutenibilità

Il codice deve privilegiare chiarezza e semplicità rispetto a ottimizzazioni premature.

---

# 6. Organizzazione dei Moduli

L'applicazione sarà suddivisa in moduli indipendenti.

Esempi:

- Database
- Repository
- Import/Export
- Market Data
- Portfolio Engine
- Allocation Engine
- Performance Engine
- Risk Engine
- Simulation Engine
- Optimization Engine
- Analytics
- UI

Ogni modulo comunicherà esclusivamente attraverso interfacce ben definite.

---

# 7. Flusso delle Dipendenze

Il flusso delle dipendenze è unidirezionale.

```
Utente

↓

Presentation Layer

↓

Business Layer

↓

Data Layer
```

Non sono consentite dipendenze inverse.

---

# 8. Tecnologie

| Componente | Tecnologia |
|------------|------------|
| Linguaggio | Python 3.13 |
| UI | Streamlit |
| Database | SQLite |
| ORM | SQLAlchemy 2.x |
| Migrazioni | Alembic |
| Data Analysis | Pandas |
| Numerical Computing | NumPy |
| Statistics | SciPy |
| Portfolio Optimization | PyPortfolioOpt |
| Interactive Charts | Plotly |
| Interactive Tables | streamlit-aggrid |
| Configuration | Pydantic |
| Logging | Loguru |
| Testing | pytest |

SQLite rappresenta il database iniziale.

L'architettura dovrà consentire una futura migrazione a PostgreSQL senza modificare il Business Layer.

---

# 9. Evoluzione Tecnologica

L'architettura è progettata per consentire future evoluzioni senza modificare il motore applicativo.

Esempi:

- sostituzione di Streamlit con React;
- sviluppo di applicazioni Flutter;
- API REST tramite FastAPI;
- sincronizzazione cloud;
- multiutente;
- autenticazione;
- distribuzione desktop.

Il Business Layer dovrà rimanere invariato.

---

# 10. Convenzioni Architetturali

Le seguenti regole sono permanenti.

- Il database non esegue calcoli.
- L'interfaccia non esegue calcoli.
- Tutti i calcoli sono eseguiti esclusivamente nel Business Layer.
- Nessun algoritmo finanziario deve essere implementato nella UI.
- Nessun algoritmo finanziario deve essere implementato nel Data Layer.
- Tutta la logica deve essere testabile tramite unit test.

---

# 11. Gestione dello Sviluppo

Lo sviluppo del progetto segue un approccio incrementale basato su Sprint.

Ogni Sprint deve produrre una versione funzionante dell'applicazione.

Le modalità operative degli Sprint, il workflow di sviluppo, la roadmap, il modello dati e le specifiche degli algoritmi sono documentati nei rispettivi documenti dedicati e non fanno parte del presente documento.

---

# 12. Documentazione del Progetto

La documentazione è suddivisa nei seguenti documenti:

- Architecture.md
- Requirements.md
- Roadmap.md
- DomainModel.md
- CodingStandards.md
- FinancialEngineSpecification.md
- DevelopmentWorkflow.md
- DecisionLog.md

Ogni documento possiede una singola responsabilità ed evita duplicazioni di informazioni.

Architecture.md costituisce il riferimento architetturale dell'intero progetto.

---

# 13. Stato del Documento

Questo documento descrive esclusivamente l'architettura permanente del sistema.

Non contiene:

- roadmap di sviluppo;
- sprint;
- dettagli implementativi;
- formule finanziarie;
- modello dati;
- workflow operativo.

Ogni modifica architetturale significativa dovrà essere registrata anche nel DecisionLog.md.