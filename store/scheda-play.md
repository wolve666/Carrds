# Carrds su Google Play

Materiale pronto da copiare nella Play Console. Account: FS-Creations (personale).
Pacchetto: `it.fscreations.carrds` · File da caricare: **Carrds-play.aab** dalla release su GitHub.

## Scheda dello store

**Nome dell'app** (max 30 caratteri)
Carrds – Tessere fedeltà

**Descrizione breve** (max 80 caratteri)
Le tue tessere fedeltà sempre pronte alla cassa. Veloce, offline, senza account.

**Descrizione completa**
Carrds raccoglie tutte le tessere fedeltà di supermercati e negozi in un portafoglio digitale veloce. Alla cassa apri l'app, tocchi la tessera e mostri il codice a barre: niente attese, niente caricamenti, niente account.

Perché è veloce
• Le tessere sono salvate sul telefono e si aprono all'istante, anche senza rete.
• Le tessere che usi di più salgono in cima da sole.
• Il widget per la schermata Home apre direttamente il codice della tessera che ti serve.

Aggiungere una tessera
• Inquadra il codice a barre con la fotocamera, leggilo da una foto oppure scrivi il numero.
• Riconosce EAN-13, EAN-8, UPC, Code 128, Code 39, ITF, Codabar e QR code.
• Cerca il logo del negozio o fotografa il fronte della tua tessera.

Alla cassa
• Tocchi la tessera e si allarga mostrando il codice a barre grande e nitido.
• Luminosità al massimo, se la attivi nelle impostazioni.
• Giri la tessera per cambiare colore, logo e preferiti.

Il tuo stile
• Tre temi: Rosso, Notte e Portafoglio.
• Backup su file da salvare o condividere, e ripristino su qualsiasi telefono.

Privacy
Carrds non raccoglie dati: niente account, pubblicità o statistiche. Le tue tessere restano solo sul tuo telefono.

I marchi e i loghi dei negozi appartengono ai rispettivi proprietari e servono solo a riconoscere le tue tessere personali.

**Categoria:** Shopping
**Tag:** tessere fedeltà, carte fedeltà, portafoglio
**Email di contatto:** (la tua email da sviluppatore)
**Informativa sulla privacy (URL):** https://wolve666.github.io/Carrds/privacy.html

**Grafica**
- Icona 512×512: `store/icon-512.png`
- Immagine in evidenza 1024×500: `store/feature-graphic.png`
- Screenshot del telefono: da 2 a 8, presi dal tuo telefono (formato verticale). Consigliati: griglia delle tessere, tessera aperta con il codice, retro della tessera, widget sulla Home, tema Portafoglio. Meglio usare tessere vere tue oppure di prova.

## Contenuti dell'app (sezione "Norme e programmi")

**Sicurezza dei dati**
- L'app raccoglie o condivide dati utente? **No**.
- Motivo: tutto resta sul dispositivo; la ricerca dei loghi invia solo il nome o il sito del negozio scritto dall'utente, senza dati personali.
- I dati sono crittografati in transito? **Sì** (tutte le connessioni sono HTTPS).
- L'utente può chiedere la cancellazione? I dati sono solo sul telefono: si cancellano eliminando le tessere o disinstallando l'app.

**Classificazione dei contenuti:** questionario IARC, categoria "Utilità, produttività, comunicazione o altro". Tutte le risposte **No** (niente violenza, acquisti, chat tra utenti, posizione condivisa). Risultato atteso: PEGI 3.

**Pubblico di destinazione:** 18 anni e oltre (evita i requisiti aggiuntivi per i minori).
**Annunci:** l'app **non** contiene annunci.
**Accesso all'app:** tutte le funzioni sono disponibili senza credenziali.
**App governative / finanziarie / sanitarie:** No.
**Autorizzazioni:** fotocamera (lettura codici), posizione solo in primo piano (tessera suggerita, facoltativa) e internet. Nessuna posizione in background: nessuna dichiarazione speciale richiesta. Sicurezza dei dati: la posizione resta sul dispositivo, quindi non è un dato raccolto.

## Percorso per un account personale nuovo

1. **Crea l'app** nella Play Console: nome "Carrds", lingua predefinita Italiano, App, Gratuita.
2. **Firma dell'app:** al primo caricamento accetta la firma gestita da Google Play. La chiave dei segreti `KEYSTORE_*` di Carrds diventa la tua *chiave di caricamento*: conservala.
3. **Test chiuso** (obbligatorio per gli account personali nuovi):
   - Test → Test chiuso → crea un canale, carica `Carrds-play.aab`.
   - Aggiungi almeno **12 tester** (elenco di email Gmail) e manda loro il link di adesione.
   - I 12 tester devono restare iscritti per **14 giorni consecutivi**.
4. Compila nel frattempo **scheda dello store** e **contenuti dell'app** (sopra).
5. Dopo i 14 giorni: **Richiedi l'accesso alla produzione** dalla Dashboard e rispondi alle domande sul test.
6. Approvato l'accesso: Produzione → nuova release → carica l'ultimo `Carrds-play.aab` → invia per la revisione (di solito da poche ore a qualche giorno).

## A ogni nuova versione

- Alza `APPV` (e `APPN` se cambia la parte Android) in `www/index.html` e carica su GitHub.
- Dalla release scarica `Carrds-play.aab` e caricalo nella Play Console.
- La versione Play si aggiorna solo dallo store; l'APK su GitHub continua ad aggiornarsi da solo per le tue prove.
