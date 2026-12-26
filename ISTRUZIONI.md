# 40 Secondi di Scienza: come si produce un video

Pubblico: italiani 18-35, curiosi, non esperti. Una domanda di tutti i giorni, la risposta si VEDE succedere.

## Struttura (25-38 secondi, 5-7 scene, 65-95 parole)
1. Primo fotogramma: domanda scritta in grande e fenomeno gia in movimento. Niente saluti, niente logo.
2. Entro 5 secondi: cosa ci aspetteremmo, e perche e strano.
3. Il meccanismo, un passaggio per scena.
4. Un numero concreto e verificato.
5. Una conseguenza sorprendente. L'ultima frase si riaggancia alla prima, cosi il video riparte bene in loop.
- Frasi brevi, parole comuni, numeri scritti in lettere nel testo della voce.
- La domanda per i commenti sta nella descrizione (specifica, non "metti like").

## Fatti
- Almeno 2 fonti autorevoli e indipendenti (universita, enti, riviste, enciclopedie scientifiche) lette davvero. Se divergono, cambia tema.
- Attenzione anche al DISEGNO: proporzioni, direzioni, livelli devono essere corretti o segnati come "schema semplificato".
- Vietati: salute, farmaci, diete, sicurezza pericolosa da imitare, politica, religione, cronaca, persone reali, marchi, personaggi noti, contenuti per bambini piccoli.

## Varieta (obbligatoria: YouTube toglie i guadagni ai video fatti in serie)
- Leggi TUTTI gli episodi in coda.json: mai un tema o un meccanismo gia usato.
- Scrivi animazioni nuove. Si possono riusare font, sottotitoli e colori di base, MAI la stessa sequenza di scene.
- Cambia ambiente, inquadratura, colore dominante e forma del racconto (confronto, esperimento, zoom, viaggio, "e se...", mito da smentire).
- I 2 video dello stesso giorno: materie diverse.

## Passi
1. `pip install --break-system-packages kokoro-onnx soundfile cairocffi scipy pillow`
2. `episodi/ID/testo.json`  {"frasi": [["frase","frase"], ["..."]]}  una lista per scena
3. `episodi/ID/scene.py`  `from base import *`, una funzione(c,t,g,s) per scena in SC, effetti in FX (t: secondi nella scena, g: secondi totali, s: tempi). Esempio completo: episodi/perche-il-ghiaccio-galleggia
4. `python3 kit/monta.py episodi/ID --prova` e GUARDA prova.png: niente testi tagliati o sovrapposti, titoli tra y 200 e 460, disegno tra 480 e 1320, sottotitoli sotto 1340, nulla di importante sotto 1650 o oltre x 950 in basso.
5. `python3 kit/monta.py episodi/ID`, poi controlla alcuni fotogrammi del video finito.
6. `episodi/ID/scheda.json`: titolo (domanda, 40-70 caratteri, con #shorts), descrizione (2 frasi + domanda per i commenti), fonti (2+), tag (4-8).
7. `python3 kit/accoda.py episodi/ID`, poi commit e push su main.

Se un controllo non passa e non si risolve, NON accodare quel video.
