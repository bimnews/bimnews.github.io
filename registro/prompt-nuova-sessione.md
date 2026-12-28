# Prompt per aprire una nuova sessione di BIM News

Da incollare in una nuova conversazione di Claude Code (cloud), con il repository `bimnews/bimnews.github.io` selezionato.

```
Lavoriamo sul sito BIM News (repository bimnews/bimnews.github.io, pubblicato da main su https://bimnews.github.io/). Questa sessione sostituisce la precedente (session_01RJqKKKfgWnj7HponBQVcHe, il cui task settimanale trig_01MimRuFJK8Uyw3j6bukEwQM è DISATTIVATO dal 28/12/2026).

1. Collega il repository in scrittura: add_repo bimnews/bimnews.github.io con access "push" (e, solo se servono figure animate, anche bimnews/figure). Poi `git fetch origin main`, riparti da main aggiornato e fai la prova di push: `git push --dry-run origin HEAD:refs/heads/prova-accesso-rassegna`. Se è rifiutata, fermati e dimmi l'errore.
2. Leggi CLAUDE.md (stato, regole fisse, come si pubblica) e la skill .claude/skills/aggiornamento-bim-news/SKILL.md: valgono sempre.
3. Crea il task settimanale legato a QUESTA sessione (create_trigger senza persistent_session_id né create_new_session_on_fire, initiation human_request), nome «BIM News – rassegna settimanale», cron `CRON_TZ=Europe/Rome 13 0 * * 1`, con questo testo:
   «È la notte tra domenica e lunedì: fai la rassegna settimanale di BIM News per la settimana appena conclusa. Usa la skill aggiornamento-bim-news. Fai `git fetch origin main` e riparti da main aggiornato, prova il push con `git push --dry-run origin HEAD:refs/heads/prova-accesso-rassegna` (se è rifiutato fermati e scrivimi l'errore), poi esegui alla lettera `strumenti/task-settimanale.md` rispettando `CLAUDE.md`. Resoconto in `registro/aggiornamenti.md`, a me poche parole e il link.»
   Controlla con get_trigger che punti a questa sessione e che il prossimo giro sia lunedì alle 0:13 (ora di Roma). NON lanciarlo a mano per provarlo.
4. Aggiorna in CLAUDE.md la sezione «Attività programmate» con l'id della nuova sessione e del nuovo task, pubblica su main (PR e squash) e dimmi in due righe che è tutto pronto.

Lavori in sospeso, solo quando lo dico io: grafica (la testata compatta proposta il 24/12/2026 è accantonata, non riproporla finché non ho le idee chiare); manuale delle centrali nucleari da rendere visibile dopo la mia rilettura (togliere hidden da #prop-02, rimettere i due URL in sitemap.xml, togliere i noindex).
Portfolio: le schede 09 «Il viaggio del RUP» e 10 «Mnemoleev» sono della revisione 204–205; quando ti dico che il gioco del RUP ha capitoli nuovi, aggiorna la scheda (oggi dice «i primi tre capitoli su nove»).
Rispondimi in italiano, dammi del tu, riepiloghi brevi con il link https://github.com/bimnews/bimnews.github.io/blob/main/registro/aggiornamenti.md
```
