---
title: QYPS
date: 2021-07-26
weight: 270
description: Juego inventado por Richard Malaschitz en 2016
lastmod: 2026-10-30
---

## Reglas

Se juega en un tablero triangular con fichas especiales. Cada ficha tiene una cara blanca y otra negra y lleva dos colores distintos. Se admite cualquier tamaño de tablero.

![QYPS en la aplicación Little Golem](/games/qyps-app.png)

![](/games/qyps01.png)

- El número de colores es el tamaño del tablero más uno.
- Se incluyen todas las combinaciones de colores.
- Hay tantas fichas como casillas.
- La capacidad del atril depende del tablero (3 para tamaño 5, 5 para tamaño 8).
- Cada jugador recibe sus fichas en el atril. Después se elige `swap` o `noswap`.
- Se pueden jugar varias fichas por turno. Al menos una debe proceder del atril.
- Las fichas usadas deben formar un solo camino conectado. Puede incluir fichas recién colocadas y otras ya presentes en el tablero.
- Todas deben compartir al menos un color.
- Tras la jugada se reponen ambos atriles con fichas de la bolsa.

![](/games/qyps02.png)

Puedes incluir fichas del tablero y dar la vuelta a una de las fichas rivales utilizadas para que muestre tu color. Si todas las fichas usadas están en línea recta, todas las fichas rivales de esa línea pasan a tu color.

![](/games/qyps03.png)

Se evalúa la partida al llenarse el tablero. El objetivo es acabar con un grupo conectado que toque los tres lados del triángulo. Little Golem marca con `+` las jugadas que crean esa conexión.

![](/games/qyps04.png)
