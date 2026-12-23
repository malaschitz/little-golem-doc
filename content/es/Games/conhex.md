---
title: Conhex
date: 2021-07-26
weight: 60
description: Juego inventado por Michail Antonow en 2006
---

Conhex es un juego de conexión para dos de Michail Antonow. El objetivo es unir los dos lados asignados mediante una cadena de casillas propias. Las casillas son polígonos y las piedras se colocan en sus vértices, no en el interior.

![Conhex en la aplicación Little Golem](/games/conhex-app.png)

![](/games/conhex01.png)

## Reglas

Empieza el azul. Coloca una piedra en cualquier vértice libre y jugable. Algunos puntos visibles son huecos donde no se puede jugar.

Tras cada colocación se revisan las casillas sin dueño. Ganas una casilla al ocupar al menos la mitad de sus vértices jugables. Bastan dos de cuatro o tres de cinco. Una vez ganada, la casilla sigue siendo tuya.

Gana quien primero conecte sus dos lados opuestos con casillas propias.

En Little Golem se aplican las siguientes reglas.

- El azul une el borde inferior con el superior.
- El rojo une el borde izquierdo con el derecho.
- Dos casillas están conectadas si comparten al menos un vértice.
- Solo se puede empatar de mutuo acuerdo.

## Cambio de bando

Tras la primera jugada del azul, el rojo puede elegir `swap` en lugar de colocar una piedra. La piedra cambia de color y se traslada al punto simétrico correspondiente del tablero de Little Golem. Después juega el azul.

## Enlaces

- [Board Game Geek](https://boardgamegeek.com/boardgame/10989/conhex)
