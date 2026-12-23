---
title: Reversi
date: 2026-07-08
weight: 280
description: Un gioco di strategia in cui si girano dischi su tavolieri di varie dimensioni.
---

Reversi è un gioco di strategia per due con dischi bianchi e neri. Inizia il Nero.

## Regole

Sul tavoliere quadrato si parte con quattro dischi al centro, due neri e due bianchi con colori uguali sulla stessa diagonale.

Posa un disco in una casella vuota. In almeno una delle otto direzioni devono esserci subito accanto uno o più dischi avversari seguiti senza interruzione da un tuo disco. Gira tutte le file così racchiuse. Fermati al primo disco del tuo colore. I dischi girati non ne fanno girare altri nello stesso turno.

I giocatori si alternano. Se puoi posare legalmente un disco devi farlo, altrimenti passa e lascia giocare ancora l’avversario. Quando nessuno può giocare conta i dischi anche se restano caselle vuote. A parità è patta.

Vince chi ha più dischi sul tavoliere.

## Varianti su Little Golem

| Variante | Tavoliere |
| --- | --- |
| Misura 6×6 | 6×6 |
| Misura 8×8 | 8×8 |
| Misura 10×10 | 10×10 |
| Misura 12×12 | 12×12 |

Ciascuna misura offre anche **Angolo** (una casella non giocabile per angolo) e **Rombo** (tre caselle non giocabili per angolo). Dalla variante standard 8×8 puoi anche scegliere un tavoliere intero 14×14, 16×16, 18×18 o 20×20.

### Antireversi

Scegli **Antireversi** sotto 8×8. Devi comunque giocare se puoi e girare ogni disco racchiuso. Vince chi ha **meno dischi** alla fine. A parità è patta. Questa variante ha un rating distinto.

### HexReversi

![Apertura di HexReversi con mosse legali evidenziate in verde chiaro](/games/hexreversi.png)

Ogni lato dell’esagono ha sei celle. Il centro è un foro. Inizia il Nero. Termina con più dischi del tuo colore.

Ciascuno inizia con quattro dischi. Sei circondano il foro a colori alterni. Altri due si fronteggiano un passo più all’esterno, come nel diagramma. Solo il disco appena posato avvia i capovolgimenti.

Posa un disco per intrappolare uno o più dischi avversari fra questo e un tuo disco. Gira tutte le file racchiuse nelle sei direzioni. Un vuoto o il foro centrale interrompe la fila.

Passa solo se non hai mosse legali. Quando nessuno può giocare conta i dischi. A parità è patta.

## Collegamenti

- [Othello su BoardGameGeek](https://boardgamegeek.com/boardgame/2389/othello)
- [Reversi su Wikipedia](https://en.wikipedia.org/wiki/Reversi)
