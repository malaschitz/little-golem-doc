---
title: Gomoku
date: 2021-07-26
weight: 160
description: Juego clásico de la antigua China
---

El gomoku o cinco en raya es un juego de estrategia abstracta conocido con distintos nombres en varios países. Tradicionalmente se juega con piedras blancas y negras en un tablero de go. Como normalmente las piedras no se mueven ni se retiran, también basta con papel y lápiz.

![Gomoku en la aplicación Little Golem](/games/gmk-app.png)

## Reglas

Empiezan las negras. Por turnos, coloca una piedra de tu color en una intersección libre. Gana quien primero alinee cinco piedras consecutivas en horizontal, vertical o diagonal.

## Variantes

### Gomoku

- Tablero de 19 × 19.
- La primera piedra negra siempre va en el centro.
- La segunda piedra negra debe quedar fuera de la zona restringida marcada en la aplicación.
- Gana una línea de cinco piedras o más.
- Tras 150 jugadas sin ganador, Little Golem declara un empate.

![](/games/gmk01.png)

### Gomoku Pro

- Tablero de 15 × 15.
- El primer jugador coloca 1, 2, 3, 4 o 5 piedras.
- Los colores se alternan empezando por el negro.
- El segundo jugador puede aceptar los colores o intercambiarlos con `swap`.
- Tras la apertura y el posible intercambio se coloca una piedra por turno.
- Gana una línea de cinco piedras o más.
- No hay empates. Si al llegar su turno un jugador ya no puede formar ninguna línea de cinco, pierde.

![](/games/gmk02.png)

### Gomoku Pro 9 × 9

Gomoku Pro 9 × 9 aplica las mismas reglas Pro en un tablero de 9 × 9. En la imagen ganan las negras.

![](/games/gmk03.png)

### Partidas de renju grabadas

Solo para la reproducción de partidas se admite Renju en 15 × 15 con la apertura Taraguchi-10. Las negras ganan con cinco piedras exactas y tienen restricciones para las líneas más largas, los dobles cuatros y los dobles treses. Las blancas ganan con cinco o más.

## Enlaces

[Wikipedia](https://en.wikipedia.org/wiki/Gomoku#Tournament_Opening_Rules)
