---
title: Reversi
date: 2026-07-08
weight: 280
description: "Un juego de estrategia en el que se voltean fichas, con varios tamaños de tablero."
---

Reversi es un juego de estrategia para dos con discos blancos y negros. Empiezan las negras.

## Reglas

En un tablero cuadrado se empieza con cuatro discos en el centro, dos negros en una diagonal y dos blancos en la otra.

En cada turno coloque un disco de su color en una casilla libre. Debe encerrar al menos una línea recta de discos rivales. Para ello, el disco nuevo y otro propio deben encerrar uno o más discos rivales en horizontal, vertical o diagonal.

Dé la vuelta a todos los discos rivales encerrados para mostrar su color.

Solo se pasa cuando no hay jugada válida. Si ninguno puede jugar, termina la partida.

Gana quien tenga más discos en el tablero. Si tienen los mismos, hay empate.

## Variantes en Little Golem

| Variante | Tablero |
| --- | --- |
| Tamaño 6x6 | 6x6 |
| Tamaño 8x8 | 8x8 |
| Tamaño 10x10 | 10x10 |
| Tamaño 12x12 | 12x12 |

Los cuatro tamaños también ofrecen **Esquina** (una casilla inutilizable en cada esquina) y **Rombo** (tres por esquina). Desde la variante estándar 8×8 también puede elegir un tablero completo de 14×14, 16×16, 18×18 o 20×20.

### Antireversi

Elija **Antireversi** en 8×8. Sigue siendo obligatorio jugar si puede y voltear todos los discos encerrados. Gana quien termine con **menos discos**. Si tienen los mismos, hay empate. La variante tiene puntuación propia.

### HexReversi

![Apertura de HexReversi con las jugadas válidas en verde claro](/games/hexreversi.png)

Seis discos rodean el hueco central y otros dos están fuera del anillo. Cada lado tiene seis casillas. Busque capturas en cualquiera de las seis direcciones rectas. El hueco interrumpe la línea e impide capturar a través de él. Se aplica la regla habitual de pase y gana quien tenga más discos.

## Enlaces

- [Othello en BoardGameGeek](https://boardgamegeek.com/boardgame/2389/othello)

- [Reversi en Wikipedia](https://en.wikipedia.org/wiki/Reversi)
