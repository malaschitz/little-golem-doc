---
title: Tumbleweed
date: 2022-08-12
weight: 330
description: Juego moderno inventado por Mike Zapawa durante la pandemia de COVID
lastmod: 2026-10-30
---

**Tumbleweed** se juega entre dos con fichas apilables en un tablero hexagonal de casillas hexagonales.

![Tumbleweed en la aplicación Little Golem](/games/tumbleweed-app.png)

Una pila «ve» una casilla si ninguna otra pila interrumpe la línea recta entre ambas. Por turnos, coloque una pila en una casilla visible desde al menos una pila propia. Su altura equivale al número de pilas propias que ven la casilla. Una pila más alta puede sustituir a otra para capturar una pila rival o reforzar una propia.

El anfitrión prepara el tablero y el invitado elige bando. En Little Golem hay una pila neutra de altura 2 en el centro. El primer jugador coloca una pila negra y otra blanca en dos casillas libres. El segundo acepta los colores o los intercambia con `swap`.

Luego se coloca o sustituye una pila por turno. Para calcular la altura, cuente las pilas propias visibles en las seis direcciones. El cero no está permitido. Si la casilla está ocupada, la nueva pila debe ser más alta.

Tras dos pases seguidos termina la partida. Little Golem suma las casillas ocupadas y las vacías controladas. Controla una casilla vacía quien tiene más pilas visibles desde ella. Gana el mayor total. Si son iguales, hay empate.

## Enlaces

El mejor artículo sobre Tumbleweed está en [Abstract Games](https://www.abstractgames.org/tumbleweed.html).

[Tumbleweed en BoardGameGeek](https://boardgamegeek.com/boardgame/318702/tumbleweed)

## Variantes

Little Golem ofrece cuatro tamaños de tablero, 4, 6, 8 y 11.

![tablero](/games/tw01.png)
