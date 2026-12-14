# App-Lab

Sito vetrina di **App-Lab – laboratorio di applicazioni web**: app utili per tutti, a prezzo minimo (l'equivalente di un caffè al mese). La tecnologia deve semplificare alcuni lavori e aiutarci a gestire meglio il tempo, ed essere alla portata di tutti.

Sito statico (HTML + CSS + un po' di JS): per pubblicarlo non serve nessuna compilazione, basta servire la cartella con un web server. Le pagine HTML si rigenerano con `python3 tools/build.py`.

## Da completare prima della pubblicazione
- Sostituire l'email `info@example.com` (in `contatti.html`)
- Completare `privacy.html` con i dati del titolare
- Confermare l'indirizzo di Timone e le descrizioni delle app in arrivo (in `tools/build.py`)
- Aggiungere il logo definitivo e le schermate delle app quando disponibili

## Pubblicazione
Il sito si pubblica con GitHub Pages tramite `.github/workflows/pages.yml` a ogni push su `main`.
Una tantum: Settings → Pages → Source: **GitHub Actions**.

## Pagine
Le pagine HTML sono generate da `tools/build.py` (`python3 tools/build.py`). Le vecchie pagine `servizi`, `esempi` e `come-lavoriamo` rimandano alle nuove.
