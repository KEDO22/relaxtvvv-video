# Perché 8bit: come si produce un video

Canale YouTube @perche.8bit (ID UC_BOISHxW15vcMdZy7ArihQ). Fa vedere cosa c'è **dentro, sotto e intorno** alle cose del mondo, in pixel art, con voce italiana. È il filo del canale (è scritto nella copertina) e ogni video deve rispettarlo: la prova da superare è in TEMI.md. Pubblico: chiunque, non esperti. Questo progetto è separato da tutto il resto: si lavora SOLO dentro `perche8bit/`. Il resto dell'archivio non lo riguarda: non leggerlo, non usarlo, non modificarlo.

## La base, sempre uguale (decisa da Valentin il 30/12/2026)
- **Tutto in 8 bit:** disegni, scritte e musica in stile vecchio videogioco, fatti con gli strumenti di `kit/`. Mai foto, video veri o altri stili.
- **Voce italiana** che racconta, scritte a schermo a tempo con la voce, musichetta bassa sotto. L'inglese lo aggiunge YouTube da solo.
- **Dentro, sotto, intorno:** ogni video fa vedere cosa c'è dentro, sotto o intorno a una cosa del mondo. Mai temi che non c'entrano.
- **Format fisso "Cosa c'è sotto [città]":** ogni settimana uno Short su una città, con il terreno tagliato e mostrato strato per strato, e un video lungo ogni due con più città. Regole e lista in TEMI.md.

Uscite: Short lunedì, mercoledì, venerdì 18:30; video lungo domenica 14:00. Uno script Google legge `perche8bit/coda.json` ogni 15 minuti e pubblica all'orario scritto. Quindi mettere in coda = pubblicare.

## Racconto
**Short (45-75 secondi, 10-13 scene, 120-160 parole)**
1. Primo fotogramma: un'immagine strana già in movimento, che si capisce senza audio. La prima frase incuriosisce in meno di 3 secondi. Niente saluti, niente logo.
   Il viaggio dentro, sotto o intorno deve vedersi: almeno una scena chiave in sezione (la cosa tagliata a metà, gli strati, i raggi X).
2. Subito la posta in gioco: perché riguarda chi guarda.
3. Un passaggio per scena, con la cosa che SUCCEDE davanti agli occhi. Cambio di scena ogni 3-6 secondi, almeno una gag visiva e un colpo di scena a metà.
4. Un numero concreto e verificato.
5. Una cosa utile da fare o da raccontare.
6. Domanda facile per i commenti, e ultima immagine che si riaggancia alla prima (il video gira in tondo).

**Video lungo (8-10 minuti, 45-65 scene, 1.100-1.350 parole)**
- Apertura di 25 secondi con un assaggio di tutte le storie, poi 4-6 capitoli collegati (mappa, ascensore, viaggio...), un personaggio guida (Otto) e una chiusura che riprende tutto. Ogni capitolo ha la sua domanda, la sua sorpresa, il suo ambiente e la sua musica.
- In descrizione i capitoli con i minuti (il primo a 0:00).
- Deve superare gli 8 minuti senza allungare il brodo.

Lingua: parlata, frasi brevi, parole comuni, virgole dove si respira. Dai del tu. Numeri sempre in lettere. Mai "metti like".

## Fatti
- Ogni fatto con almeno 2 fonti autorevoli lette davvero (università, enti, riviste, istituzioni). Se divergono, usa la versione prudente o cambia tema. Tutto quello che è disegnato deve essere giusto, oppure segnato "non in scala" o "schema".
- Consigli di sicurezza (fuoco, mare, auto, truffe): solo se confermati da fonti ufficiali, meglio italiane (Vigili del Fuoco, Polizia di Stato, ACI, Guardia Costiera, Banca d'Italia).
- Vietati: medicina e diete, politica, religione, cronaca e tragedie (mai nominare Crans-Montana), persone reali, marchi, personaggi noti, canzoni o testi altrui, istruzioni per fare danni o truffe, contenuti pensati per bambini piccoli.
- Niente temi già trattati (coda.json, TEMI.md).

## Varietà (obbligatoria)
YouTube toglie i guadagni ai video che sembrano fatti in serie. Quindi ogni video ha testo, disegni, ambienti, colori, musica principale e forma del racconto NUOVI. Si possono riusare solo i mattoncini del kit (font, riquadro, palazzi, persone, cieli). Prima di disegnare guarda le `scene.py` degli ultimi 3 episodi e fai qualcosa di diverso. Meglio un video in meno che uno fotocopia.

## Voce
- Azione Zapier "Generate Audio" di Google AI Studio (Gemini): modello `gemini-3.8-flash-tts`, voce `Sulafat`, apiVersion `v1beta`. In "prompt" SOLO il testo di `_lavoro/parteN.txt`, identico.
- Una richiesta per lo Short, una per ogni parte del video lungo (di solito 3). Al massimo 1 nuovo tentativo in tutto. Limiti gratuiti: Gemini circa 10 richieste al giorno e 3 al minuto; Zapier 100 operazioni al mese. Questo canale deve usarne al massimo 35 al mese. Prima di generare la voce guarda quante operazioni restano (strumento Zapier show_task_usage_info): se sono meno di 20, avvisa Valentin nella prima riga del messaggio finale.
- Scarica il wav dal link in "url" con curl.
- Se la voce non si può generare: NON usare altre voci, NON mettere in coda, NON attivare niente a pagamento. Avvisa Valentin.

## Passi
0. `pip install --break-system-packages faster-whisper soundfile scipy pillow numpy`; serve anche ffmpeg. Lavora dentro `perche8bit/`.
1. `episodi/ID/testo.json` e `episodi/ID/scheda.json` (copia la forma da `episodi/topo-buco-matita`). ID: minuscole, numeri e trattini.
2. `python3 kit/voce.py episodi/ID --testo`: controlla lunghezze e numeri, scrive le parti da leggere.
3. Genera e scarica la voce, poi `python3 kit/voce.py episodi/ID audio0.wav [audio1.wav ...]`. Leggi le differenze stampate: se una parola è detta male davvero, rigenera.
4. `episodi/ID/scene.py`: una funzione per scena. Le regole sono in `kit/base.py`, i disegni pronti in `kit/arte.py` e `kit/mondo.py`, musica ed effetti in `kit/suono.py`. Esempi completi: `episodi/topo-buco-matita` (Short) e `episodi/cosa-ce-sotto-italia` (lungo). Per il lungo serve anche `miniatura()`. Scrivi e prova poche scene alla volta.
5. `python3 kit/motore.py episodi/ID prova 2 s1:.1,.5,.9 s2 ...` e GUARDA `_lavoro/prova.png`. Controlla: niente testi tagliati o sovrapposti, disegni riconoscibili, movimento vero dentro la scena, nessun fondo nero dimenticato dietro il riquadro.
   - Short, tela 180x320: riquadro del parlato tra y 30 e 90; disegno importante tra y 95 e 262; niente di importante sotto y 270 o oltre x 158 in basso (ci sono i pulsanti di YouTube).
   - Lungo, tela 320x180: riquadro in alto fino a y 40-50; disegno sotto.
6. `python3 kit/motore.py episodi/ID controlla`, poi `monta` (il lungo impiega 7 minuti: tempo massimo 10 minuti; se si interrompe rilancialo, riparte da dove era), poi `foto` e GUARDA `_lavoro/foto.png`. Volume attorno a -14 LUFS.
7. `python3 kit/accoda.py episodi/ID`: controlla tutto e sceglie il giorno. Non aggirare i suoi controlli.
8. Segna il tema in TEMI.md. Commit e push su main, solo file dentro `perche8bit/`. Verifica che `coda.json` e il video rispondano su raw.githubusercontent.com.

Titolo: 40-80 caratteri, dice la cosa strana e non la risposta, e fa capire che si guarda dentro, sotto o intorno; lo Short finisce con #shorts. Sempre anche titolo e descrizione in inglese naturale: YouTube doppia da solo in inglese.

L'archivio è pubblico: mai chiavi, password o dati personali.
