---
title: Reversi
date: 2026-07-08
weight: 280
description: "Ein Strategiespiel, bei dem Spielsteine umgedreht werden, mit mehreren Brettgrößen."
---

Reversi ist ein Strategiespiel für zwei mit schwarzen und weißen Scheiben. Schwarz beginnt.

## Regeln

In der Mitte eines quadratischen Bretts liegen anfangs vier Scheiben, je zwei schwarze und zwei weiße diagonal gegenüber.

Setzen Sie pro Zug eine eigene Scheibe auf ein freies Feld. Sie müssen mindestens eine gerade Reihe gegnerischer Scheiben einschließen. Dabei liegen waagerecht, senkrecht oder diagonal eine oder mehrere gegnerische Scheiben zwischen der neuen und einer anderen eigenen Scheibe.

Drehen Sie alle eingeschlossenen gegnerischen Scheiben auf Ihre Farbe.

Können Sie eine Scheibe legen, müssen Sie das tun. Andernfalls wählen Sie **Pass**. Kann keine Seite mehr legen, endet die Partie.

Wer mehr Scheiben auf dem Brett hat, gewinnt. Bei Gleichstand endet die Partie remis.

## Varianten auf Little Golem

| Variante | Spielbrett |
| --- | --- |
| Größe 6×6 | 6×6 |
| Größe 8×8 | 8×8 |
| Größe 10×10 | 10×10 |
| Größe 12×12 | 12×12 |

Für alle vier Größen gibt es auch **Ecke** (je ein gesperrtes Feld pro Ecke) und **Raute** (je drei). Bei der Standardvariante 8×8 können Sie stattdessen ein volles Brett mit 14×14, 16×16, 18×18 oder 20×20 Feldern wählen.

### Antireversi

Wählen Sie unter 8×8 **Antireversi**. Sie müssen weiterhin ziehen, wenn möglich, und alle eingeschlossenen Scheiben wenden. Am Ende gewinnt, wer **weniger Scheiben** hat. Gleichstand bedeutet Remis. Diese Variante hat eine eigene Wertung.

### HexReversi

![HexReversi-Startaufstellung mit hellgrün markierten zulässigen Zügen](/games/hexreversi.png)

Sechs Scheiben umgeben das Loch in der Mitte, zwei weitere liegen außerhalb dieses Rings. Jede Brettseite hat sechs Felder. Sie können in sechs geraden Richtungen einschließen. Das Loch unterbricht Linien, daher können Sie nicht darüber hinweg einschließen. Es gilt die normale Passregel. Wer am Ende mehr Scheiben hat, gewinnt.

## Links

- [Othello bei BoardGameGeek](https://boardgamegeek.com/boardgame/2389/othello)

- [Reversi auf Wikipedia](https://en.wikipedia.org/wiki/Reversi)
