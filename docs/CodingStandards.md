# CodingStandards.md

# PortfolioLab - Coding Standards

Version: 1.0

Status: Draft

---

# 1. Scopo del Documento

Questo documento definisce gli standard di sviluppo del progetto PortfolioLab.

Tutte le implementazioni devono rispettare queste regole.

L'obiettivo è ottenere un codice:

- leggibile;
- mantenibile;
- testabile;
- modulare;
- estendibile;
- coerente in tutto il progetto.

Le convenzioni definite in questo documento sono considerate vincolanti.

---

# 2. Filosofia di Sviluppo

PortfolioLab privilegia:

- semplicità;
- chiarezza;
- leggibilità;
- modularità;
- testabilità;

rispetto a:

- ottimizzazioni premature;
- codice "intelligente";
- soluzioni troppo complesse.

Una funzione semplice è preferibile ad una funzione compatta ma difficile da comprendere.

---

# 3. Principi di Programmazione

L'intero progetto segue i principi SOLID.

## Single Responsibility Principle

Ogni classe deve avere una sola responsabilità.

## Open / Closed Principle

Le nuove funzionalità devono essere aggiunte estendendo il codice, evitando modifiche ai componenti già consolidati.

## Liskov Substitution Principle

Le classi derivate devono poter sostituire le classi base senza alterarne il comportamento.

## Interface Segregation Principle

Le interfacce devono essere piccole e focalizzate.

## Dependency Inversion Principle

I moduli di alto livello non devono dipendere da implementazioni concrete.

---

# 4. Convenzioni Generali

## Python Version

Python 3.13

---

## Encoding

UTF-8

---

## Line Ending

LF

---

## Indentazione

4 spazi.

Mai utilizzare TAB.

---

## Lunghezza massima riga

100 caratteri.

Eccezioni solo quando migliorano la leggibilità.

---

# 5. Naming Convention

## File

snake_case

Esempi

portfolio_engine.py

allocation_service.py

risk_engine.py

---

## Cartelle

snake_case

---

## Variabili

snake_case

Corretto

portfolio_value

Non corretto

PortfolioValue

---

## Funzioni

snake_case

Esempio

calculate_portfolio_value()

---

## Classi

PascalCase

Esempio

PortfolioEngine

---

## Costanti

UPPER_CASE

Esempio

DEFAULT_CURRENCY

---

## Enum

PascalCase

Esempio

TransactionType

---

# 6. Type Hint

Ogni funzione pubblica deve utilizzare type hints.

Esempio

def calculate_value(portfolio: Portfolio) -> Decimal

L'uso dei type hint è obbligatorio.

---

# 7. Docstring

Ogni modulo pubblico deve contenere una docstring.

Ogni classe pubblica deve contenere una docstring.

Ogni funzione pubblica deve contenere una docstring.

Formato:

PEP-257

Le docstring devono descrivere:

- scopo;
- parametri;
- valore restituito;
- eventuali eccezioni.

---

# 8. Commenti

I commenti devono spiegare il "perché".

Mai spiegare il "cosa".

Esempio corretto

# Evitiamo il ricalcolo per migliorare le prestazioni.

Esempio scorretto

# Incrementa i.

---

# 9. Logging

Mai utilizzare print().

Tutti i messaggi devono utilizzare Loguru.

Livelli consentiti

DEBUG

INFO

WARNING

ERROR

CRITICAL

Ogni eccezione significativa deve essere registrata nel log.

---

# 10. Gestione delle Eccezioni

Mai utilizzare

except:

Utilizzare sempre eccezioni specifiche.

Ogni eccezione deve:

- essere registrata;
- essere gestita;
- propagata quando necessario.

Mai nascondere un errore.

---

# 11. Struttura delle Funzioni

Una funzione dovrebbe:

- svolgere una sola operazione;
- essere facilmente testabile;
- essere preferibilmente inferiore a 40 righe.

Se una funzione supera circa 60 righe deve essere valutata una rifattorizzazione.

---

# 12. Struttura delle Classi

Una classe deve rappresentare un singolo concetto.

Una classe non dovrebbe conoscere dettagli appartenenti ad altri layer.

---

# 13. Architettura dei Layer

La seguente dipendenza è obbligatoria.

Presentation Layer

↓

Business Layer

↓

Data Layer

Le dipendenze inverse sono vietate.

---

# 14. SQLAlchemy

Utilizzare SQLAlchemy 2.x.

Preferire ORM rispetto a SQL grezzo.

Ogni modello deve:

- avere type hint;
- utilizzare relazioni esplicite;
- evitare logica di business.

---

# 15. Repository Pattern

L'accesso al database deve avvenire esclusivamente tramite Repository.

È vietato interrogare direttamente il database dal Business Layer.

---

# 16. Business Logic

Tutta la logica finanziaria deve essere implementata nei Service o Engine.

Mai implementare formule nella UI.

Mai implementare formule nel database.

---

# 17. Streamlit

La UI deve limitarsi a:

- raccogliere input;
- chiamare i servizi;
- visualizzare risultati.

La UI non deve contenere logica finanziaria.

---

# 18. Configurazione

La configurazione deve essere centralizzata.

Utilizzare Pydantic Settings.

Mai utilizzare costanti duplicate.

---

# 19. Import

Ordine:

1 Standard Library

2 Librerie esterne

3 Moduli PortfolioLab

Separare i gruppi con una riga vuota.

---

# 20. Testing

Framework

pytest

Ogni modulo deve avere almeno un test.

Ogni bug corretto deve generare un nuovo test.

Le formule finanziarie devono essere testate con casi deterministici.

---

# 21. Struttura dei Test

Ogni test deve seguire il pattern

Arrange

Act

Assert

Ogni test deve essere indipendente.

Mai dipendere da altri test.

---

# 22. Refactoring

Il refactoring è incoraggiato.

Ogni refactoring deve:

- mantenere i test verdi;
- non modificare il comportamento esterno.

---

# 23. Code Review

Ogni Sprint termina con una review.

La review verifica:

- leggibilità;
- naming;
- rispetto dell'architettura;
- rispetto degli standard;
- copertura dei test.

---

# 24. Git

Ogni Sprint produce almeno due commit.

Inizio Sprint

Fine Sprint

Ogni commit deve rappresentare uno stato funzionante.

---

# 25. Documentazione

Ogni nuovo modulo pubblico deve essere documentato.

Ogni modifica architetturale deve aggiornare:

- Architecture.md

Ogni modifica del dominio deve aggiornare:

- DomainModel.md

Ogni nuova funzionalità deve aggiornare:

- Requirements.md

Ogni nuova formula deve aggiornare:

- FinancialEngineSpecification.md

Ogni decisione importante deve aggiornare:

- DecisionLog.md

---

# 26. Regole per Copilot e AI Assistant

Gli strumenti di AI devono essere utilizzati come supporto allo sviluppo, non come fonte di verità.

Ogni codice generato deve essere:

- verificato;
- compreso;
- testato;
- eventualmente rifattorizzato.

Non devono essere richieste implementazioni estese o non delimitate.

Ogni richiesta deve riguardare una singola responsabilità.

---

# 27. Regole per gli Sprint

Uno Sprint è considerato completato solo se:

- il codice compila;
- tutti i test superano;
- non esistono warning significativi;
- la documentazione è aggiornata;
- il codice rispetta questo documento;
- è stato effettuato il commit Git finale.

---

# 28. Principio Fondamentale

Il codice viene scritto una sola volta.

La manutenzione durerà anni.

Ogni scelta deve privilegiare la chiarezza rispetto alla velocità di sviluppo.

La qualità del codice è una funzionalità del software.