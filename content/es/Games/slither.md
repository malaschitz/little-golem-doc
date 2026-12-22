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

Little Golem ofrece 9×9 y 13×13 con el mismo objetivo de conexión.

## Reglas

### Materiales

Use un tablero cuadrado y piedras de dos colores, suficientes para que cada jugador cubra medio tablero. También puede señalar los bordes de cada jugador.

### Objetivo

Una sus dos bordes con una cadena continua de piedras adyacentes en horizontal o vertical. Las negras unen arriba y abajo, las blancas izquierda y derecha.

![Fig. 1. Ejemplo de victoria de las blancas](slither-win.svg)

### Desarrollo de la partida

Se juega en las intersecciones. Empiezan las negras. En cada turno coloque una piedra de su color en una intersección libre.

También puede mover una piedra propia ya en juego a una intersección vecina en horizontal, vertical o diagonal. El orden es libre. Al final del turno, cada par de piedras propias adyacentes en diagonal debe compartir una vecina del mismo color adyacente a ambas en horizontal o vertical.

![Fig. 2. Posiciones válidas y no válidas tras una jugada de las negras](slither-legal-shapes.svg)

#### Pase obligatorio

En el improbable caso de no haber jugada válida, debe pasar. En los demás casos está prohibido pasar.

---

## Advanced Slither

Tanto veteranos como principiantes pueden probar la versión avanzada con una condición adicional de movimiento. El juego es más estático, lo que quizá amplíe su alcance estratégico, y ofrece nuevas posibilidades tácticas. Advanced Slither tampoco admite empates.

### Reglas adicionales

**Movimiento**. En Advanced Slither, todo movimiento debe hacerse **antes** de colocar. Antes de moverse, la piedra debe pertenecer a un grupo conectado en horizontal o vertical que contenga ambos colores.

![Fig. 3. Piedras móviles e inmóviles en el turno de las negras](slither-mobile-stones.svg)

**Regla de intercambio**. La *regla de intercambio*, poco eficaz en el Slither clásico, se aplica aquí para reducir la ventaja de la piedra adicional de las negras. En su primer turno, las blancas pueden tomar las negras en vez de jugar con las piedras blancas.

---

## Estrategia

Cree formas flexibles y aproveche la rigidez de las formas del rival.

La *fig. 2* muestra formas negras rígidas que las blancas amenazan con cortar. Separar las piedras por una intersección suele restar flexibilidad. En cambio, la distancia de un salto de caballo ofrece mucha flexibilidad.

Reparta el movimiento y la colocación entre dos lugares. Si una sola acción obliga al rival a colocar **y** mover para contrarrestarla, puede usar la otra para lograr una ventaja local en otro lugar.

### Estrategia de Advanced Slither

En Advanced Slither también puede aplicar estas estrategias.

- Aproveche las piedras que el rival no pueda utilizar bien.
- Conecte a ellas un grupo grande de piedras propias para *«activarlas»* y poder moverlas en turnos posteriores.

Es especialmente eficaz si inmoviliza las piedras rivales para que no puedan alejarse y desactivar así las suyas.

---

## Enlaces

- [Board Game Geek](https://boardgamegeek.com/boardgame/75957/slither)

© 2021 Corey Lapinas Clark
