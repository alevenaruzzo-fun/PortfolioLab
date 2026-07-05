# SprintTemplate.md

# Sprint XXX - <Titolo dello Sprint>

Version: 1.0

Status:

- Planned
- In Progress
- Completed

---

# 1. Informazioni Generali

## Sprint ID

Sprint XXX

## Epic

EPIC X - <Nome Epic>

## Milestone

Milestone X

## Responsabile

Developer + AI Assistant

## Data di creazione

YYYY-MM-DD

## Data completamento

-

---

# 2. Obiettivo

Descrivere chiaramente l'obiettivo dello Sprint.

Lo Sprint deve avere una sola responsabilità.

---

# 3. Motivazione

Perché questo Sprint è necessario.

Quale problema risolve.

Quale parte dell'architettura migliora.

---

# 4. Requisiti Coinvolti

Elencare i requisiti interessati.

Esempio

REQ-001

REQ-002

REQ-005

---

# 5. Dipendenze

Elencare tutti i moduli necessari.

Architecture.md

DomainModel.md

FinancialEngineSpecification.md

DecisionLog.md

Roadmap.md

CodingStandards.md

---

# 6. File da Creare

Elenco completo.

Esempio

portfolio.py

portfolio_service.py

portfolio_repository.py

test_portfolio.py

---

# 7. File da Modificare

Elenco completo.

---

# 8. Struttura del Lavoro

Suddividere sempre il lavoro in piccoli step.

Step 1

...

Step 2

...

Step 3

...

Ogni step deve essere verificabile.

---

# 9. Regole di Implementazione

Specificare eventuali regole particolari.

Esempi

- nessun accesso diretto al database
- usare SQLAlchemy ORM
- nessun print()
- usare logger centralizzato
- rispettare i Coding Standards

---

# 10. Piano di Implementazione

Descrivere l'ordine di sviluppo.

1.

...

↓

2.

...

↓

3.

...

↓

4.

Testing

↓

5.

Debug

↓

6.

Review

---

# 11. Prompt per Copilot

Prompt utilizzato per VSCode Copilot.

Limitare sempre il prompt ad una sola responsabilità.

Inserire il testo completo del prompt.

---

# 12. Prompt per ChatGPT

Prompt utilizzato per ChatGPT.

Specificare sempre:

- contesto
- file coinvolti
- obiettivo
- vincoli
- criteri di accettazione

Inserire il testo completo.

---

# 13. Test da Implementare

## Unit Test

-

-

-

## Integration Test

-

-

-

## Manual Test

-

-

-

---

# 14. Piano di Debug

Elencare i controlli da effettuare.

Esempio

- verificare output
- verificare eccezioni
- verificare logging
- verificare prestazioni
- verificare edge case

---

# 15. Possibili Bug Attesi

Elencare i bug più probabili.

Esempio

- errori di import
- mapping ORM
- gestione None
- errori di arrotondamento
- problemi di timezone
- duplicazione dati

---

# 16. Checklist Finale

## Codice

- [ ] Compila correttamente

- [ ] Nessun warning significativo

- [ ] Nessun TODO bloccante

---

## Testing

- [ ] Tutti gli Unit Test superati

- [ ] Integration Test superati

- [ ] Manual Test superati

---

## Logging

- [ ] Logging verificato

---

## Documentazione

- [ ] Documentazione aggiornata

- [ ] Docstring aggiunte

- [ ] DecisionLog aggiornato (se necessario)

---

## Architettura

- [ ] Nessuna dipendenza ciclica

- [ ] Rispetto dei Coding Standards

- [ ] Rispetto dell'Architecture Document

---

# 17. Criteri di Accettazione

Lo Sprint è considerato completato solamente se:

- tutti gli obiettivi sono soddisfatti;
- tutti i test sono superati;
- la documentazione è aggiornata;
- il codice è stabile;
- la review è completata.

---

# 18. Commit Git

## Commit iniziale

```text
chore(sprint-XXX): start sprint
```

## Commit finale

```text
feat(sprint-XXX): complete sprint
```

oppure

```text
fix(sprint-XXX): complete sprint
```

---

# 19. Decisioni Prese

Elencare eventuali decisioni progettuali emerse durante lo Sprint.

Se permanenti, aggiornare anche DecisionLog.md.

---

# 20. Retrospettiva

Rispondere alle seguenti domande.

Cosa ha funzionato bene?

...

Quali problemi sono emersi?

...

Cosa migliorare nello Sprint successivo?

...

---

# 21. Stato Finale

Versione del progetto

Es.

0.2.0

Sprint

Completed

Documentazione

Updated

Test

Passed

Review

Passed

Ready for next Sprint

✅ YES