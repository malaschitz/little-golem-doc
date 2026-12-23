---
title: StreetSoccer
date: 2021-07-26
weight: 320
description: ''
lastmod: 2026-10-30
---

StreetSoccer es un juego de fútbol de mesa para dos creado por Corné van Moorsel. Little Golem mantiene la secuencia de juego en línea de la versión Java.

![StreetSoccer en la aplicación Little Golem](/games/soccer-app.png)

## Preparación

El amarillo empieza en la portería inferior y el rojo en la superior. Cada equipo tiene cinco jugadores, incluido el portero. El portero y un jugador de campo ya están colocados. La preparación se resume en dos jugadas.

- El amarillo coloca tres jugadores de campo más en casillas vacías válidas.
- El rojo coloca tres jugadores de campo más en casillas vacías válidas.
- Cada equipo debe colocar al menos un jugador en el campo rival.
- El círculo central debe quedar libre.
- Solo el portero puede ocupar las dos casillas delante de su portería, salvo si el balón está allí.

Después saca el amarillo. El valor del dado inicial es la diferencia absoluta entre los dos primeros dados virtuales, ignorando el cero. El saque inicial solo coloca el balón y no puede marcar gol.

## Turno

En cada turno normal el dado indica un número del 1 al 6. Mueve a uno de tus cinco jugadores en horizontal o vertical exactamente ese número de pasos. Puedes cambiar de dirección entre pasos, pero no atravesar casillas ocupadas.

Si el jugador alcanza el balón antes de agotar los pasos, se detiene allí y chuta. Los pasos restantes determinan el alcance. Little Golem calcula todos los destinos válidos del balón.

## Movimiento del balón

El balón puede seguir cualquiera de las ocho direcciones rectas o diagonales. En cada golpeo puede cambiar una vez de dirección, de recta a diagonal o al revés. No puede atravesar a un rival.

Cuando llega a un compañero, este lo redirige de inmediato. La distancia restante parte de su casilla, con nueva elección de dirección y otro cambio permitido. Así funcionan los pases.

El balón debe quedar al alcance del rival. Little Golem rechaza jugadas que lo rodeen hasta hacerlo inaccesible.

## Goles y reanudación del juego

Hay gol cuando el balón cruza la línea de fondo rival por la zona de la portería. En Little Golem la boca de la portería abarca las cuatro columnas centrales. La última casilla antes de la línea debe ser una de las dos situadas justo delante de la portería.

Tras un gol, el equipo que lo ha recibido reanuda el juego. Coloca al portero en una de sus dos casillas y saca el balón. El dado para el saque tras un gol va de 2 a 6.

## Fin del partido y puntos de torneo

El tiempo reglamentario termina tras 52 jugadas en línea. Gana quien vaya por delante. En caso de empate hay hasta 20 jugadas de prórroga a gol de oro. Si nadie marca en la prórroga, gana quien marcó el último gol. Si no hubo goles, hay empate.

La puntuación de los torneos sigue el sistema clásico de StreetSoccer.

- Victoria en tiempo reglamentario – 5 puntos para el ganador y 0 para el perdedor.
- Victoria en la prórroga – 4 puntos para el ganador y 1 para el perdedor.
- Empate con goles – 3 puntos para quien marcó el último y 2 para el otro.
- Empate sin goles – 2 puntos para cada jugador.

## Notación de las jugadas

La notación es compatible con la versión Java.

- `Pabcdef` para colocar tres jugadores al inicio.
- `Bxy` para el saque inicial.
- `Mabcd` para mover solo a un jugador.
- `Mabcd|Bxy` para un movimiento seguido de un golpeo.
- `Pxy|Buv` para colocar al portero y sacar tras un gol.

## Enlaces

- [Board Game Geek](https://boardgamegeek.com/boardgame/3421/streetsoccer)
