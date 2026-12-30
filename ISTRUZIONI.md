# 40 Secondi di Scienza: come si produce un video

Pubblico: italiani 18-35, curiosi, non esperti. Una domanda di tutti i giorni, la risposta si VEDE succedere.

## Struttura (25-38 secondi, 5-7 scene, 65-95 parole)
1. Primo fotogramma (dal 28/12/2026, approvato da Valentin): l'IMMAGINE STRANA, gia in movimento entro mezzo secondo, con 3-5 parole a schermo. La prima frase della voce sorprende (un fatto o un'immagine), NON rilegge il titolo. Niente saluti, niente logo.
   Perche: con la domanda in apertura circa il 51% scorreva via subito. Le aperture devono essere vere, mai esagerate, e diverse tra loro. Esempi: gli occhi del gatto che si accendono nel nero; il palazzo di 40 piani sepolto dal sale.
2. Tra 4 e 10 secondi: la domanda, scritta in grande.
3. Il meccanismo, un passaggio per scena.
4. Un numero concreto e verificato.
5. Una conseguenza sorprendente, in una frase breve.
6. La domanda di domani (vedi sotto): e l'ultima scena, 4-6 secondi. Sostituisce la vecchia chiusura che si riagganciava alla prima frase.
- Frasi brevi, parole comuni, numeri scritti in lettere nel testo della voce.
- La domanda per i commenti e la domanda di domani: a voce, a schermo e nella descrizione, identica. Mai "metti like".

## Domanda di domani (chiesta da Valentin il 30/12/2026, dai video in uscita il 30/12)
Ogni video finisce con una domanda a cui risponde il video del giorno dopo: serve a far commentare e iscrivere.
- Esempio di chiusura: "E perche [domanda]? Scrivi la tua ipotesi. Domani, la risposta." A schermo la domanda in grande e, piu piccolo, "Iscriviti: domani la risposta". Cambia le parole da un video all'altro.
- Abbinamento: il primo video del giorno risponde al primo del giorno prima, il secondo al secondo.
- La domanda E il tema del video di domani. Quindi il tema va scelto e verificato ORA, con almeno 2 fonti lette, prima di annunciarlo: mai promettere una risposta non certa. Deve rispettare tutte le regole su fatti, temi vietati e varieta, e i 2 temi promessi devono essere di materie diverse.
- Non svelare la risposta, nemmeno nella descrizione.
- In scheda.json aggiungi: "domanda_domani": {"testo": "...", "id_previsto": "...", "risposta_breve": "...", "fonti": ["...", "..."]} e, se il video risponde a una promessa, "risponde_a": "ID del video che ha fatto la domanda". L'archivio e pubblico: "risposta_breve" di poche parole.
- A ogni produzione, per prima cosa leggi "domanda_domani" negli ultimi 2 video in coda.json: quelli sono i 2 temi da fare oggi, al posto della scelta libera. Si scelgono liberamente solo i temi da promettere per il giorno dopo. Se non c'e nessuna promessa (prima volta), scegli liberamente anche i temi di oggi.
- Il video che risponde lo dice in modo breve entro i primi 10 secondi (esempio a schermo: "La domanda di ieri"), ma l'apertura resta l'immagine strana e il video si capisce anche da solo.
- La descrizione finisce con la domanda di domani e "La risposta domani sul canale".
- Se una risposta promessa non si puo pubblicare il giorno dopo, falla nella prima produzione possibile e avvisa Valentin nella prima riga.
- Durata totale sempre 25-38 secondi e 65-95 parole, domanda compresa: accorcia il resto.

## Voce: Google Gemini TTS, tramite Zapier (scelta il 27/12/2026)
- Azione Zapier "Generate Audio" di Google AI Studio (Gemini): modello gemini-3.8-flash-tts, voce Sulafat, apiVersion v1beta. In "prompt" SOLO il testo da leggere, identico a testo.json: una riga vuota tra le scene, nessuna indicazione di regia.
- UNA sola richiesta al giorno con i testi dei 2 episodi di fila (Zapier gratuito: 100 operazioni al mese; Gemini gratuito: circa 10 richieste al giorno). Al massimo 1 nuovo tentativo.
- Scarica il wav dal link in "url" con curl (il dominio zapier-dev-files.s3.amazonaws.com e autorizzato), poi `python3 kit/voce.py AUDIO.wav episodi/ID1 episodi/ID2`: controlla che l'audio dica il testo e calcola i tempi. Leggi le differenze che stampa: se una parola e sbagliata davvero, rigenera.
- Se la voce non si puo generare o scaricare, NON usare altre voci e NON accodare: avvisa Valentin nella prima riga. Le voci sintetiche precedenti le ha bocciate.
- Mai scrivere chiavi o password nell'archivio: e pubblico.
- Frasi parlate e naturali, con virgole dove si respira.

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
1. `pip install --break-system-packages faster-whisper soundfile cairocffi scipy pillow`
2. `episodi/ID/testo.json`  {"frasi": [["frase","frase"], ["..."]]}  una lista per scena
3. `episodi/ID/scene.py`  `from base import *`, una funzione(c,t,g,s) per scena in SC, effetti in FX (t: secondi nella scena, g: secondi totali, s: tempi). Esempio completo: episodi/perche-il-ghiaccio-galleggia
4. Genera la voce (vedi "Voce") e lancia kit/voce.py; poi `python3 kit/monta.py episodi/ID --prova` e GUARDA prova.png: niente testi tagliati o sovrapposti, titoli tra y 200 e 460, disegno tra 480 e 1320, sottotitoli sotto 1340, nulla di importante sotto 1650 o oltre x 950 in basso.
5. `python3 kit/monta.py episodi/ID`, poi controlla alcuni fotogrammi del video finito.
6. `episodi/ID/scheda.json`: titolo (domanda, 40-70 caratteri, con #shorts), descrizione (2 frasi + domanda di domani), fonti (2+), tag (4-8), domanda_domani e, se serve, risponde_a.
7. `python3 kit/accoda.py episodi/ID`, poi commit e push su main.

Se un controllo non passa e non si risolve, NON accodare quel video.
