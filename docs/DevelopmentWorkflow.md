# DevelopmentWorkflow.md

# PortfolioLab - Development Workflow

Version: 1.0

Status: Active

---

# 1. Scopo del Documento

Questo documento definisce il processo ufficiale di sviluppo del progetto PortfolioLab.

L'obiettivo è garantire uno sviluppo:

- incrementale;
- prevedibile;
- verificabile;
- testabile;
- documentato;
- facilmente manutenibile.

Ogni Sprint dovrà seguire rigorosamente questo workflow.

---

# 2. Filosofia di Sviluppo

PortfolioLab viene sviluppato seguendo un approccio incrementale basato su Sprint.

L'obiettivo non è sviluppare rapidamente grandi quantità di codice, ma costruire progressivamente un software stabile e affidabile.

Ogni Sprint deve lasciare il progetto in uno stato funzionante.

Il ramo principale (`main`) deve essere sempre stabile.

---

# 3. Principi Operativi

Durante tutto il progetto valgono le seguenti regole.

- Mai sviluppare funzionalità troppo grandi.
- Mai iniziare uno Sprint senza obiettivi definiti.
- Mai terminare uno Sprint con codice non funzionante.
- Mai lasciare test falliti.
- Mai introdurre warning significativi.
- Mai rimandare il debugging allo Sprint successivo.
- Mai effettuare commit di codice incompleto.

---

# 4. Ciclo di Vita di uno Sprint

Ogni Sprint segue sempre lo stesso ciclo.

```
Architecture.md
        │
        ▼
Requirements.md
        │
        ▼
Roadmap.md
        │
        ▼
Definizione Sprint
        │
        ▼
Analisi dipendenze
        │
        ▼
Analisi rischi
        │
        ▼
Implementazione
        │
        ▼
Test automatici
        │
        ▼
Debug
        │
        ▼
Code Review
        │
        ▼
Aggiornamento documentazione
        │
        ▼
Commit Git
        │
        ▼
Sprint successivo
```

Nessuna fase può essere saltata.

---

# 5. Struttura di uno Sprint

Ogni Sprint deve produrre un risultato completamente funzionante.

Uno Sprint deve poter essere completato in poche ore.

Uno Sprint non deve mai lasciare codice incompleto.

Ogni Sprint deve implementare una sola capability.

---

# 6. Template Ufficiale dello Sprint

Ogni Sprint deve essere preparato utilizzando il seguente schema.

## Identificativo

Sprint XX

---

## Obiettivo

Descrizione della funzionalità da implementare.

---

## Requisiti coinvolti

Riferimenti ai requisiti presenti in Requirements.md.

---

## Dipendenze

Moduli già esistenti necessari.

---

## File da creare

Elenco completo.

---

## File da modificare

Elenco completo.

---

## Regole di implementazione

Vincoli particolari.

---

## Prompt per Copilot

Prompt limitato ad una singola responsabilità.

---

## Test da implementare

Unit Test

Integration Test

---

## Possibili bug attesi

Elenco dei problemi più probabili.

---

## Checklist finale

Verifica completamento Sprint.

---

## Commit Git

Messaggio del commit.

---

# 7. Regole per l'Implementazione

Ogni modifica deve essere:

- piccola;
- isolata;
- facilmente verificabile.

Mai modificare contemporaneamente moduli non correlati.

Le modifiche devono essere atomiche.

---

# 8. Gestione del Codice

Ogni nuova funzionalità segue il seguente ordine.

1.

Creazione dei modelli

↓

2.

Implementazione della logica

↓

3.

Implementazione dei test

↓

4.

Implementazione della UI

↓

5.

Debug

↓

6.

Review

---

La UI viene sempre implementata per ultima.

---

# 9. Gestione del Debug

Il debugging non è una fase finale.

È parte integrante dello Sprint.

Ogni bug deve essere:

- riprodotto;
- compreso;
- corretto;
- coperto da almeno un nuovo test.

Un bug corretto senza test è considerato un bug non corretto.

---

# 10. Gestione della Documentazione

Ogni Sprint aggiorna la documentazione coinvolta.

Architecture.md

solo modifiche architetturali.

Requirements.md

nuovi requisiti.

Roadmap.md

stato Sprint.

DomainModel.md

nuove entità.

FinancialEngineSpecification.md

nuovi algoritmi.

DecisionLog.md

decisioni permanenti.

CodingStandards.md

nuove convenzioni.

DevelopmentWorkflow.md

solo modifiche del processo di sviluppo.

---

# 11. Utilizzo degli Strumenti AI

Gli strumenti AI rappresentano un supporto allo sviluppo.

Non rappresentano la fonte di verità.

Ogni codice generato deve essere:

- letto;
- compreso;
- verificato;
- testato;
- eventualmente rifattorizzato.

Mai richiedere ad un modello AI implementazioni troppo estese.

Ogni richiesta deve riguardare una singola responsabilità.

---

# 12. Utilizzo di Copilot

Copilot viene utilizzato principalmente per:

- boilerplate;
- completamento automatico;
- codice ripetitivo;
- refactoring locale.

Copilot non viene utilizzato per:

- progettazione;
- architettura;
- algoritmi finanziari;
- formule matematiche;
- decisioni progettuali.

---

# 13. Utilizzo di ChatGPT

ChatGPT viene utilizzato per:

- progettazione;
- architettura;
- revisione del codice;
- debugging;
- progettazione database;
- algoritmi finanziari;
- refactoring complessi;
- review degli Sprint.

Ogni richiesta deve essere contestualizzata utilizzando la documentazione del progetto.

---

# 14. Strategia di Testing

Ogni componente pubblico deve essere testato.

L'ordine è il seguente.

Unit Test

↓

Integration Test

↓

Manual Test

Tutti i test devono essere superati prima del commit.

---

# 15. Logging

Il logging viene implementato fin dall'inizio del progetto.

Mai utilizzare print().

Ogni messaggio utilizza Loguru.

Livelli ammessi:

DEBUG

INFO

WARNING

ERROR

CRITICAL

---

# 16. Gestione di Git

Ogni Sprint prevede almeno due commit.

Commit iniziale

Creazione dello Sprint.

Commit finale

Sprint completato.

Ogni commit deve rappresentare uno stato stabile.

Mai effettuare commit con test falliti.

---

# 17. Code Review

Ogni Sprint termina con una review.

La review verifica:

- architettura;
- leggibilità;
- naming;
- modularità;
- copertura dei test;
- rispetto dei Coding Standards;
- rispetto dell'Architecture Document.

---

# 18. Criteri di Completamento dello Sprint

Uno Sprint è considerato completato esclusivamente se:

✅ Il codice compila.

✅ Tutti i test sono superati.

✅ Nessun warning significativo.

✅ Nessun TODO bloccante.

✅ Documentazione aggiornata.

✅ Logging verificato.

✅ Code Review completata.

✅ Commit Git effettuato.

Se uno solo dei punti precedenti non è soddisfatto, lo Sprint rimane aperto.

---

# 19. Definizione di "Done"

Una funzionalità è considerata completata solamente quando:

- implementazione completata;
- test automatici completati;
- bug corretti;
- documentazione aggiornata;
- review completata;
- commit Git eseguito.

Non esiste codice "quasi finito".

---

# 20. Principio Fondamentale

La velocità di sviluppo non rappresenta il successo del progetto.

Il successo del progetto è determinato dalla qualità del software, dalla stabilità dell'architettura e dalla capacità di evolvere nel tempo senza introdurre regressioni.

Ogni Sprint deve migliorare il progetto, mai complicarlo.