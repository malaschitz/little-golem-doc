---
title: Slither
date: 2021-07-26
weight: 310
description: "Un juego dinámico de conexión para dos de Corey L. Clark con una variante avanzada."
lastmod: 2026-10-30
---

## Slither (por Corey L. Clark)

Slither es un juego dinámico de conexión para dos, blancas y negras. Nació como solución sencilla a los cruces y bloqueos en los juegos de conexión de tablero cuadrado. Advanced Slither responde a algunos problemas del juego de alto nivel.

Ninguna versión admite empates. **Corey L. Clark** creó Slither en 2010 y lo revisó en 2018 con **Advanced Slither**.

Ambas versiones ofrecen a los principiantes numerosas posibilidades tácticas y estratégicas con muy pocas reglas.

---

Little Golem ofrece 9 × 9 y 13 × 13 con el mismo objetivo de conexión.

## Reglas

### Materiales

Usa un tablero cuadrado y piedras de dos colores, suficientes para que cada jugador cubra medio tablero. También puedes señalar los bordes de cada jugador.

### Objetivo

Une tus dos bordes con una cadena continua de piedras adyacentes en horizontal o vertical. Las negras conectan los bordes superior e inferior y las blancas, el izquierdo y el derecho.

![Fig. 1. Ejemplo de victoria de las blancas](slither-win.svg)

### Desarrollo de la partida

Se juega en las intersecciones. Empiezan las negras. En cada turno coloca una piedra de tu color en una intersección libre.

También puedes mover una piedra propia ya en juego a una intersección vecina en horizontal, vertical o diagonal. El orden es libre. Al final del turno, cada par de piedras propias adyacentes en diagonal debe compartir una vecina del mismo color adyacente a ambas en horizontal o vertical.

![Fig. 2. Posiciones válidas y no válidas tras una jugada de las negras](slither-legal-shapes.svg)

#### Pass obligatorio

En la variante con pase obligatorio debes pasar si no tienes ninguna jugada legal. La versión original de Little Golem no permite pasar.

---

## Advanced Slither

Tanto veteranos como principiantes pueden probar la versión avanzada con una condición adicional de movimiento. El juego es más estático, lo que quizá amplíe su alcance estratégico, y ofrece nuevas posibilidades tácticas. Advanced Slither tampoco admite empates.

### Reglas adicionales

**Movimiento**. En Advanced Slither, todo movimiento debe hacerse **antes** de colocar. Antes de moverse, la piedra debe pertenecer a un grupo conectado en horizontal o vertical que contenga ambos colores.

![Fig. 3. Piedras móviles e inmóviles en el turno de las negras](slither-mobile-stones.svg)

**Regla de intercambio**. La *regla de intercambio*, poco eficaz en el Slither clásico, se aplica aquí para reducir la ventaja de la piedra adicional de las negras. En su primer turno, las blancas pueden tomar las negras en vez de jugar con las piedras blancas.

---

## Estrategia

Crea formas flexibles y aprovecha la rigidez de las formas del rival.

La *fig. 2* muestra formas negras rígidas que las blancas amenazan con cortar. Separar las piedras por una intersección suele restar flexibilidad. En cambio, la distancia de un salto de caballo ofrece mucha flexibilidad.

Reparte el movimiento y la colocación entre dos lugares. Si una sola acción obliga al rival a colocar **y** mover para contrarrestarla, puedes usar la otra para lograr una ventaja local en otro lugar.

### Estrategia de Advanced Slither

En Advanced Slither también puedes aplicar estas estrategias.

- Aprovecha las piedras que el rival no pueda utilizar bien.
- Conecta a ellas un grupo grande de piedras propias para *«activarlas»* y poder moverlas en turnos posteriores.

Es especialmente eficaz si inmovilizas las piedras rivales para que no puedan alejarse y desactivar así las tuyas.

---

## Enlaces

- [Board Game Geek](https://boardgamegeek.com/boardgame/75957/slither)

© 2021 Corey Lapinas Clark
