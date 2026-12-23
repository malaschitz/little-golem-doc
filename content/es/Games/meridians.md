---
title: Meridians
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: "Meridians 114 – caminos, supervivencia de los grupos y elección de colores."
weight: 210
---

Meridians, de Kanare Kato, es un juego de eliminación. El primer formato de Little Golem usa un tablero de 114 intersecciones y la regla de intercambio. Las piedras se colocan en intersecciones y nunca se mueven. Las piedras propias adyacentes forman un grupo, al igual que una piedra aislada. Un camino une grupos propios distintos en línea recta por una o más intersecciones vacías. Un grupo vive si alguna de sus piedras tiene un camino así.

El primer jugador coloca una piedra clara y otra oscura. El segundo decide si conserva los colores (el primero mantiene las claras) o los cambia (el segundo toma las claras). Siguen las claras. La segunda piedra de cada color debe ver la primera a través de al menos un punto vacío, sin quedar adyacente.

En cada turno normal, retira los grupos rivales muertos y coloca una piedra en una intersección libre que puedas ver en línea recta desde una piedra propia, sin piedras rivales entre ambas. Si un grupo tuyo pierde su última vía de conexión, en tu próximo turno tendrás que restablecer una conexión o unirlo a un grupo vivo para salvarlo. Si no puedes colocar una piedra, debes pasar. En cualquier otro caso, debes jugar. Tras la apertura pierde quien se quede sin piedras. No se puntúan territorios ni capturas.

Elige los puntos en el tablero y envía la jugada como de costumbre. En la apertura selecciona primero el punto claro y luego el oscuro. Los colores se eligen en el tablero. Puedes cancelar antes de enviar.

Los rivales informáticos usan el método probado «guarded Biased MCTS». Aún se evalúan el equilibrio de la apertura y la fuerza frente a personas. Los niveles no equivalen a puntuaciones humanas.

[Reglas de la editorial](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/Meridians_EN.pdf?v=1693585479). Kanare autorizó la adaptación para Little Golem.

![Tablero de Meridians de 114 intersecciones con grupos claros y oscuros](/games/meridians-board.png)

*Meridians usa 114 intersecciones. Las piedras permanecen en su sitio mientras aparecen o desaparecen caminos entre grupos.*

## La apertura paso a paso

1. El primer jugador elige el punto blanco y después el negro y envía ambas colocaciones como una sola jugada inicial.
2. El segundo elige **Conservar colores (negras)** o **Intercambiar colores (blancas)** y envía la elección. Sin cambio, el primero conserva las blancas. Con cambio, el segundo toma las blancas sin mover las piedras.
3. **Siguen las blancas** con su segunda piedra y después las negras con la suya. Debe haber al menos un punto vacío en una línea despejada entre la primera y la segunda piedra de cada color. No pueden ser adyacentes.

## Supervivencia de los grupos

Un grupo necesita un camino a **otro grupo propio**. Dos piedras propias separadas por un punto vacío se apoyan mutuamente. Dos piedras solas adyacentes forman un único grupo y no se apoyan. Una piedra intermedia bloquea el camino. No basta con ver otra parte del mismo grupo.

Durante el juego normal puedes colocar una piedra junto a una piedra propia. Basta con una línea recta despejada hacia una piedra propia. Los requisitos para colocar y para sobrevivir son distintos.

Si el rival corta el último camino de uno de tus grupos, tienes un turno para restablecer un camino o unirlo a un grupo vivo. Si sigue muerto, se retira al inicio del siguiente turno rival. Little Golem lo calcula al final de tu turno de rescate para que el rival ya vea el resultado. La apertura especial establece ambos colores antes de las retiradas normales.

## Enviar y corregir una jugada

Seleccionar un punto o color no lo envía. Revisa la jugada y pulsa **Enviar jugada**. La elección indica expresamente «Conservar» o «Intercambiar». Cancela antes de enviar para cambiarla. El tablero gestiona colocaciones válidas y retiradas. Solo se puede pasar si no hay colocación posible. También puedes abandonar.

## Formatos y rivales controlados por ordenador

El tablero estándar tiene **114 puntos** y usa la regla de intercambio. En «Subvariante», **Pequeño · 5/6** y **Grande · 7/8** cambian el tamaño con las mismas reglas. Los robots GolemBot One a GolemBot Five están registrados para pruebas. Sus niveles no se han calibrado con puntuaciones humanas. No se ofrece actualmente análisis automático de partidas terminadas.
