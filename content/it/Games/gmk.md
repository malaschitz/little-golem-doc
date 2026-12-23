---
title: Gomoku
date: 2021-07-26
weight: 160
description: Gioco classico originario dell’antica Cina.
---

Gomoku, noto anche come Cinque in fila, è un gioco di strategia astratto. Tradizionalmente si gioca con le pietre bianche e nere del Go su un goban. Di norma le pietre non si muovono né si tolgono, quindi si può giocare anche con carta e matita. È conosciuto con nomi diversi in molti paesi.

![Gomoku nell’app Little Golem](/games/gmk-app.png)

## Regole

Forma una fila ininterrotta del tuo colore su una riga, colonna o diagonale. Inizia il Nero. Dopo l’apertura alternatevi posando una pietra su un’intersezione libera. Le pietre restano ferme. La fila non può curvare né saltare spazi.

## Varianti

### Gomoku

Su 19 × 19 il Nero inizia al centro. Il Bianco risponde liberamente. La seconda pietra nera deve essere fuori dal quadrato centrale 7 × 7. Sono esclusi anche i quattro punti a quattro passi esatti in orizzontale o verticale dal centro. Poi il Bianco gioca liberamente e terminano le restrizioni.

Vince chi allinea almeno cinque pietre. Little Golem limita la partita a 150 mosse. Raggiunto il limite senza vincitore è patta.

![Zona vietata alla seconda pietra nera](/games/gmk01.png)

### Gomoku Pro

Usa 15 × 15 per Pro e 9 × 9 per Pro 9. Il primo giocatore posa da una a cinque pietre alternando i colori dal nero. Il secondo può scegliere lo scambio e prendere il colore del primo oppure proseguire. Dopo la disposizione continua ad alternare i colori.

Puoi scegliere lo scambio con `swap`. Poi si posa una pietra per turno.

Vince chi allinea almeno cinque pietre. Non esiste la patta. Perde chi non può più allineare cinque pietre. Cerca, anche ai bordi, un segmento di cinque intersezioni consecutive senza pietre avversarie.

![Posizione di Gomoku Pro](/games/gmk02.png)

### Gomoku Pro 9×9

Su 9×9 si applicano le stesse regole Pro. Nell’immagine vince il Nero.

![Vittoria del Nero in Gomoku Pro 9×9](/games/gmk03.png)

### Freestyle

Freestyle si gioca su 19 × 19. Il Nero può iniziare ovunque. Non sono previsti scambio, zone riservate o formazioni vietate.

Entrambi i colori vincono con almeno cinque. A tavoliere pieno senza vincitore è patta.

### Swap2

Swap2 si gioca su 15 × 15. Il primo giocatore posa tre pietre nell’ordine nero, bianco, nero. Il secondo sceglie un colore o aggiunge due pietre, bianca e nera nell’ordine. In tal caso sceglie il primo giocatore. L’altro prende il colore rimasto. Tocca al Bianco.

Per vincere, ciascun giocatore deve allineare esattamente cinque pietre. Una fila più lunga è legale ma non vince. A tavoliere pieno senza fila vincente è patta.

### Partite registrate di Renju

Il visualizzatore supporta anche il Renju su 15×15 con apertura Taraguchi-10. Il Nero vince con esattamente cinque ed è soggetto ai divieti di fila troppo lunga, doppio quattro e doppio tre. Il Bianco vince con almeno cinque. Questo formato è disponibile solo per rivedere le partite.

## Collegamenti

[Wikipedia](https://en.wikipedia.org/wiki/Gomoku#Tournament_Opening_Rules)
