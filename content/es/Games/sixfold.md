---
title: Sixfold
date: 2026-03-20
weight: 300
description: "Juego abstracto para dos con seis colores y seis formas en un tablero aleatorio de 36 casillas."
---

## Sixfold

Sixfold es un juego abstracto de conexión y agrupación para dos en exactamente 36 casillas activas. Cada una de las 36 fichas combina uno de los seis colores con una de las seis formas. No hay dos fichas iguales.

![](/games/sixfold01.png)

Hay dos papeles.

- `Shapes` (formas)
- `Colors` (colores)

Empieza quien juega con las formas.

## Desarrollo del turno

Al principio el tablero está vacío y se ofrecen 6 fichas al azar boca arriba.

En tu turno, sigue estos pasos.

1. Si quieres, mueve una ficha ya colocada en línea recta según la geometría del tablero.
2. Debes colocar una de las fichas ofrecidas en una casilla activa vacía.

Tras la colocación se repone la oferta hasta 6 fichas mientras queden fichas para robar.

## Tableros aleatorios

La disposición del tablero se elige al azar durante la preparación y no es una variante separada.

El tablero puede tener una de estas cuatro formas.

- `Square` – tablero de 6 × 6
- `Hex` – adyacencia hexagonal en 6 direcciones, sin casilla central
- `Cross` – tablero de 7 × 7 sin las tres casillas de cada esquina ni la central
- `Triangle` – triángulo isósceles de lado 8 con casillas hexagonales, parecido al tablero de WYPS

Las cuatro formas tienen exactamente 36 casillas activas.

## Movimiento

Si decides mover una ficha antes de colocar otra, deslízala en línea recta hasta llegar a uno de estos obstáculos.

- el borde del tablero,
- una casilla inactiva,
- otra ficha.

En el cuadrado y la cruz hay 4 direcciones ortogonales.

En el hexágono y el triángulo se usan las 6 direcciones de la cuadrícula hexagonal.

## Puntuación

Se puntúa tras colocar la última ficha.

Las formas y los colores puntúan por separado. Cada grupo conectado de tamaño `N` da la siguiente puntuación.

`N * (N - 1) / 2`

Gana el total más alto. Si son iguales, hay empate.
