---
title: Quantum Control
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: "Quantum Control estándar – colocación, capturas y puntuación de las siete zonas."
weight: 260
---

Quantum Control, de Néstor Romeral Andrés y Kanare Kato, tiene 49 casillas jugables en siete zonas de 7 casillas y 12 huecos no ocupables. Las negras colocan una piedra. Después, empezando por las blancas, se colocan dos por turno. El par debe ocupar zonas distintas mientras haya casillas vacías en varias zonas. Una vez ocupadas las 49 casillas, las blancas inician las capturas.

Para capturar, salta en una de las seis direcciones tantas casillas como piedras propias adyacentes tenga la piedra antes de mover, incluso al otro lado de un límite de zona. Una piedra sin vecinas propias no puede moverse. El destino debe contener una piedra rival, que se retira. Puedes saltar piedras y huecos intermedios. Cada hueco cuenta como una unidad de distancia.

En la fase de capturas se puede pasar incluso si hay una captura disponible. La partida termina tras dos pases seguidos o si ningún bando puede capturar. Cada zona pertenece al color con más piedras restantes. Las zonas vacías o empatadas quedan sin dueño. Gana quien controle más zonas y desempata la última captura. El primer formato de Little Golem usa la colocación estándar, sin Blitz ni intercambio.

Selecciona las casillas de colocación o el origen y el destino de la captura y envía la jugada como de costumbre. Puedes cancelar antes del envío. Solo se puede pasar durante las capturas.

Los rivales informáticos usan un motor alfa-beta mejorado y probado de forma independiente. El nivel más alto usa una profundidad de búsqueda de 12, un presupuesto de 200.000 nodos y un límite cooperativo de 2 segundos. Los niveles inferiores no se han calibrado con puntuaciones humanas. El análisis de partidas terminadas es independiente de los robots que eligen jugadas y no se ofrece aquí.

[Reglas de la editorial](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/QuantumControl_QuantumLeap_EN.pdf?v=1782373284). Richard confirmó el acuerdo con Néstor para la adaptación.

![Tablero de Quantum Control con siete zonas, huecos oscuros y piedras de ambos colores](/games/qcontrol-board.png)

*Las siete zonas deciden el resultado. Los huecos oscuros cuentan para medir el salto, pero no pueden contener piedras.*

## Colocación paso a paso

1. Las negras colocan **una** piedra en cualquier casilla jugable.
2. Las blancas colocan **dos**, luego las negras dos y así sucesivamente.
3. Si quedan huecos jugables en al menos dos zonas, usa zonas distintas. Solo se pueden colocar ambas juntas si todas las casillas libres están en la misma zona.
4. Al ocuparse las 49 casillas, las negras tienen 25 piedras y las blancas 24. **Las blancas inician las capturas**, aunque las negras empezaron la colocación.

En la colocación estándar no se puede pasar ni cambiar de color. Los doce huecos oscuros entre las siete zonas quedan siempre vacíos.

## Ejemplo de captura

Una piedra con dos vecinas propias debe saltar exactamente dos casillas en una de las seis direcciones rectas sobre una piedra rival. No puede saltar solo una casilla ni caer en una vacía. Retira la piedra rival y coloca la tuya en su lugar. Las piedras intermedias no bloquean. Los huecos cuentan para la distancia, pero no pueden ser el destino. Cuenta las vecinas propias **antes** de mover, incluso al otro lado de un límite de zona. Sin vecinas propias no se puede mover. Cada captura retira una sola piedra y no se encadenan capturas.

## Pass, fin de la partida y puntuación

En la fase de capturas puedes pasar con **Pass**. Es obligatorio hacerlo si no hay ninguna captura disponible. Una captura reinicia el contador de pases. La partida termina tras dos pases seguidos o cuando ningún color puede capturar.

Una zona con tres piedras blancas y dos negras es blanca. Con una de cada color o ninguna queda neutral. Cuatro zonas ganan a tres sin importar el total de piedras. En caso de empate gana quien hizo la **última captura**. Pasar no cambia quién fue.

## Enviar y corregir una jugada

Para colocar, elige una casilla libre válida y luego la segunda si corresponde. Para capturar, selecciona tu piedra y el destino. Elegir casillas no envía la jugada. Revísala y pulsa **Enviar jugada** o cancela para cambiarla. El pase solo se permite durante las capturas y se envía como una jugada normal. También puedes abandonar.

## Formatos y rivales controlados por ordenador

Con **Posición aleatoria**, el servidor realiza una secuencia válida de colocaciones y se empieza desde la posición resultante. En otro caso, colocan los jugadores.

Se juega a Quantum Control estándar, sin Blitz ni intercambio. Quantum Leap es otro juego con reglas propias. Los robots GolemBot One a GolemBot Five están registrados para pruebas. Sus niveles no se han calibrado con puntuaciones humanas. No se ofrece actualmente análisis de partidas terminadas.
