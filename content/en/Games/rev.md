---
title: "Reversi"
date: 2026-07-08
weight: 280
description: >
  A disk-flipping strategy game played on several board sizes.
---

Reversi is a two-player strategy game played with black and white disks.
Black moves first.

## Rules

On a square board the game starts with four disks in the center of the board: two black and two
white on opposite diagonals.

On each turn, a player places one disk of their color on an empty square. The
move must outflank at least one straight line of opponent disks. A line is
outflanked when the newly placed disk and another disk of the moving color
enclose one or more opponent disks horizontally, vertically, or diagonally.

All outflanked opponent disks are flipped to the moving player's color.

If a player has no legal move, they pass. Passing is only legal when no move is
available. The game ends when neither player has a legal move.

The player with more disks on the board wins. If both players have the same
number of disks, the game is a draw.

## Variants on Little Golem

| Variant | Board |
| --- | --- |
| Size 6x6 | 6x6 |
| Size 8x8 | 8x8 |
| Size 10x10 | 10x10 |
| Size 12x12 | 12x12 |

Each of these four sizes also offers **Corner** (one unplayable square at each corner) and **Diamond** (three unplayable squares at each corner). From the standard 8×8 variant you can instead select a full 14×14, 16×16, 18×18 or 20×20 board.

### Antireversi

Choose **Antireversi** under 8×8. You still have to play if you can and flip every disk you enclose. The player with **fewer disks** at the end wins. Equal counts are a draw. This variant has its own rating.

### HexReversi

![HexReversi opening with the legal moves highlighted in light green](/games/hexreversi.png)

Six disks surround the centre hole and two more sit beyond that ring. The board has six cells along each edge. Look for captures along any of the six straight directions. The hole interrupts a line, so you cannot capture across it. The usual passing rule applies and the larger disk count wins.

## Links

- [Othello on BoardGameGeek](https://boardgamegeek.com/boardgame/2389/othello)

- [Reversi on Wikipedia](https://en.wikipedia.org/wiki/Reversi)
