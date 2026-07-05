# SprintProcess.md

# PortfolioLab - Sprint Process

Version: 1.0

Status: Active

---

# 1. Scopo del Documento

Questo documento definisce il processo ufficiale di progettazione, implementazione, verifica e completamento di uno Sprint.

Lo Sprint rappresenta la più piccola unità di lavoro del progetto.

Ogni Sprint deve produrre un incremento funzionante del software.

---

# 2. Obiettivi del Processo

Il processo di Sprint ha i seguenti obiettivi:

- sviluppo incrementale;
- elevata qualità del codice;
- riduzione delle regressioni;
- verificabilità completa;
- facilità di debugging;
- integrazione continua della documentazione.

Ogni Sprint deve essere indipendente e completamente verificabile.

---

# 3. Definizione di Sprint

Uno Sprint rappresenta un'attività di sviluppo limitata, focalizzata su una sola responsabilità funzionale.

Uno Sprint non è una fase del progetto.

Uno Sprint è un'unità atomica di sviluppo.

---

# 4. Proprietà Obbligatorie

Ogni Sprint deve rispettare le seguenti proprietà.

- completabile in poche ore;
- implementare una sola responsabilità;
- essere completamente testabile;
- non lasciare codice incompleto;
- produrre una versione stabile del progetto;
- non introdurre dipendenze cicliche;
- non introdurre regressioni.

Se una di queste condizioni non è soddisfatta, lo Sprint deve essere suddiviso.

---

# 5. Regole Fondamentali

Durante uno Sprint valgono sempre le seguenti regole.

Mai implementare più di una funzionalità.

Mai modificare componenti non coinvolti.

Mai introdurre TODO bloccanti.

Mai lasciare test falliti.

Mai effettuare commit con codice incompleto.

Mai rimandare bug allo Sprint successivo.

---

# 6. Ciclo di Vita dello Sprint

Ogni Sprint segue il seguente processo.

```
Analisi

↓

Progettazione

↓

Implementazione

↓

Test

↓

Debug

↓

Review

↓

Aggiornamento documentazione

↓

Commit

↓

Chiusura Sprint
```

Ogni fase è obbligatoria.

---

# 7. Input dello Sprint

Prima dell'inizio di ogni Sprint devono essere disponibili:

- Architecture.md
- DomainModel.md
- FinancialEngineSpecification.md
- CodingStandards.md
- DevelopmentWorkflow.md
- DecisionLog.md
- Roadmap.md

Lo Sprint deve inoltre conoscere:

- obiettivo;
- dipendenze;
- criteri di accettazione.

---

# 8. Output dello Sprint

Ogni Sprint deve produrre almeno:

- codice funzionante;
- test automatici;
- documentazione aggiornata;
- log delle decisioni (se necessario);
- commit Git.

---

# 9. Template Ufficiale dello Sprint

Ogni Sprint deve essere documentato utilizzando il seguente schema.

## Identificativo

Sprint XXX

---

## Titolo

---

## Obiettivo

---

## Motivazione

---

## Requisiti coinvolti

---

## Dipendenze

---

## File da creare

---

## File da modificare

---

## Regole particolari

---

## Piano di implementazione

---

## Prompt per Copilot

---

## Prompt per ChatGPT

---

## Test da implementare

---

## Debug previsto

---

## Possibili bug attesi

---

## Criteri di accettazione

---

## Checklist finale

---

## Commit Git

---

## Decisioni da registrare

---

# 10. Regole di Implementazione

L'implementazione deve procedere sempre nel seguente ordine.

1.

Definizione delle interfacce

↓

2.

Implementazione della logica

↓

3.

Implementazione dei test

↓

4.

Verifica

↓

5.

UI (se prevista)

↓

6.

Review finale

La UI viene sempre implementata dopo la logica di business.

---

# 11. Testing

Ogni Sprint deve prevedere:

Unit Test

Integration Test (quando applicabile)

Manual Test

I test devono essere sviluppati insieme al codice.

---

# 12. Debug

Il debugging è parte integrante dello Sprint.

Ogni bug corretto deve essere accompagnato da almeno un test che ne impedisca la ricomparsa.

Un bug corretto senza test è considerato non risolto.

---

# 13. Review

Prima della chiusura dello Sprint devono essere verificati:

- correttezza del codice;
- rispetto dei Coding Standards;
- copertura dei test;
- aggiornamento della documentazione;
- qualità del logging;
- leggibilità del codice.

---

# 14. Aggiornamento della Documentazione

Ogni Sprint aggiorna esclusivamente i documenti coinvolti.

Architecture.md

solo modifiche architetturali.

DomainModel.md

solo modifiche del dominio.

FinancialEngineSpecification.md

solo nuove specifiche finanziarie.

DecisionLog.md

solo decisioni permanenti.

Roadmap.md

solo avanzamento del progetto.

CodingStandards.md

solo nuove convenzioni.

DevelopmentWorkflow.md

solo modifiche del workflow.

---

# 15. Utilizzo degli Strumenti AI

Gli strumenti AI devono essere utilizzati in modo controllato.

Copilot viene utilizzato per:

- boilerplate;
- codice ripetitivo;
- completamento locale.

ChatGPT viene utilizzato per:

- progettazione;
- revisione;
- debugging;
- architettura;
- algoritmi;
- refactoring complessi.

Ogni richiesta deve riguardare una sola responsabilità.

---

# 16. Gestione dei Prompt

I prompt destinati agli strumenti AI devono:

- avere un solo obiettivo;
- fornire il contesto minimo necessario;
- indicare esplicitamente i file coinvolti;
- definire chiaramente i criteri di accettazione;
- evitare richieste troppo ampie.

---

# 17. Gestione del Versionamento

Ogni Sprint prevede almeno due commit.

Commit iniziale

Preparazione dello Sprint.

Commit finale

Sprint completato.

I commit devono rappresentare stati stabili del progetto.

---

# 18. Criteri di Accettazione

Uno Sprint può essere considerato completato solamente se:

- il codice compila;
- tutti i test sono superati;
- nessun warning significativo;
- documentazione aggiornata;
- logging verificato;
- review completata;
- commit eseguito.

---

# 19. Definition of Done

Uno Sprint è "Done" solamente quando:

- implementazione completata;
- test completati;
- bug corretti;
- documentazione aggiornata;
- review completata;
- commit effettuato.

Non esiste codice "quasi finito".

---

# 20. Principio Fondamentale

Uno Sprint non misura la quantità di codice scritto.

Misura la quantità di software stabile, verificato e mantenibile prodotta.

Ogni Sprint deve lasciare il progetto in uno stato migliore rispetto a quello precedente.