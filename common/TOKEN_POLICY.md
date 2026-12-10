# Token policy (both channels) - owner copy: project doc `claude/token-policy.md`
Scripts do the work; AI only for judgment (editorial calls, headlines/scripts, translation tone, deciding from a script's summary).
1. Before an AI step ask: can a script do it? 2. Scripts print short summaries, not dumps. 3. Read only the part of a file needed; never re-read. 4. Batch into one script run. 5. Short replies. 6. Reuse existing scripts first.
7. `python3 common/registry.py find <keywords>` before any research, `claim` before work, `done` after - the other channel must not redo the same story, pictures or Special topic.
