---
title: Street Soccer
date: 2021-07-26
weight: 320
description: Regole e notazione del calcio da tavolo di Corné van Moorsel.
lastmod: 2026-10-30
---

StreetSoccer è un gioco di calcio da tavolo per due di Corné van Moorsel. Little Golem mantiene la sequenza di gioco online della versione Java originale.

![StreetSoccer nell’app Little Golem](/games/soccer-app.png)

## Disposizione

Il Giallo difende la porta in basso, il Rosso quella in alto. Ogni squadra ha cinque giocatori, compreso il portiere. Il portiere e un giocatore di movimento sono già in campo. La prima fase è condensata in due mosse.

- Il Giallo dispone altri tre giocatori di movimento su caselle libere consentite.
- Il Rosso fa altrettanto.
- Ogni squadra deve schierare almeno un giocatore nella metà avversaria.
- Non si può partire nel cerchio di centrocampo.
- Solo il portiere può occupare le due caselle davanti alla propria porta, salvo quando vi si trova la palla.

Il Giallo batte il calcio d’inizio. Il valore è la differenza assoluta fra i primi due dadi virtuali, ignorando lo zero. Si sposta solo la palla e non si può segnare.

## Turno

In ogni turno normale il risultato del lancio del dado è determinato in modo univoco ed è compreso tra 1 e 6. Scegli uno dei cinque giocatori e spostalo in orizzontale o in verticale di tanti passi quanti ne indica il dado. Puoi cambiare direzione tra i passi ma non attraversare caselle occupate.

Se raggiungi la palla prima di esaurire i passi, il giocatore si ferma sulla palla e tira. I passi rimasti determinano la distanza del tiro. Little Golem calcola tutte le destinazioni legali.

## Movimento della palla

Tira in una delle otto direzioni. Una volta per tiro puoi passare da una direzione ortogonale a una diagonale o viceversa. La palla non attraversa avversari. Un compagno che riceve un passaggio calcia subito per la distanza rimasta, scegliendo una nuova direzione e potendola cambiare ancora una volta.

La palla deve rimanere raggiungibile dagli avversari. Little Golem rifiuta le mosse che la circondano al punto di renderla irraggiungibile.

## Gol e ripresa del gioco

Supera la linea di fondo avversaria attraverso le quattro colonne centrali da una delle due caselle davanti alla porta. Chi subisce il gol mette il portiere su una delle due caselle riservate e rinvia con un tiro di dado da 2 a 6.

## Fine della partita e punti del torneo

I tempi regolamentari terminano dopo 52 mosse online. Vince chi è in vantaggio. In parità si giocano al massimo altre 20 mosse e il primo gol decide subito la partita. Se nessuno segna nei supplementari vince chi ha segnato l’ultimo gol. Se nessuna delle due squadre ha segnato, la partita finisce in pareggio.

Il punteggio segue il sistema originale di StreetSoccer.

- Vittoria nei tempi regolamentari — 5 punti al vincitore, 0 allo sconfitto.
- Vittoria ai supplementari — 4 al vincitore, 1 allo sconfitto.
- Parità con gol — 3 a chi ha segnato per ultimo, 2 all’altro.
- Pareggio senza gol — 2 punti a testa.

## Notazione delle mosse

La notazione compatibile con Java usa questi codici.

- `Pabcdef` per schierare tre giocatori.
- `Bxy` per il calcio d’inizio.
- `Mabcd` per il solo movimento del giocatore.
- `Mabcd|Bxy` per il movimento del giocatore seguito da un tiro.
- `Pxy|Buv` per la posizione del portiere e il rinvio dopo un gol.

## Collegamenti

- [Board Game Geek](https://boardgamegeek.com/boardgame/3421/streetsoccer)
