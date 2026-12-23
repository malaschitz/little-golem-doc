---
title: Shogi clásico
weight: 50
description: Tablero de 9 × 9 casillas. La zona de promoción abarca las tres últimas filas.
---

Cada jugador empieza con un rey, una torre, un alfil, dos generales de oro, dos generales de plata, dos caballos, dos lanzas y nueve peones.

Sente juega primero. En tu turno, mueve una pieza del tablero o coloca en una casilla libre una de las que tengas en la mano. Ganas al dar jaque mate. Tu rey no puede quedar en jaque después de la jugada. Si capturas una pieza promocionada, pasa a tu mano en su forma original.

Por defecto, en Little Golem la partida termina en tablas cuando se da la misma posición por cuarta vez. En competición pierde quien haya dado jaque en todos sus turnos de la secuencia repetida. En los demás casos, la cuarta aparición de la posición da lugar a tablas.

## Reintroducción y promoción

No puedes colocar un peón de la mano en la última fila ni en una columna que ya contenga un peón propio sin promocionar. Tampoco puedes dar mate inmediato al colocar un peón de la mano. No puedes colocar una lanza de la mano en la última fila ni un caballo en las dos últimas. Una pieza puede promocionar si su movimiento empieza o termina en la zona de promoción (las tres últimas filas). Las piezas se reintroducen siempre sin promocionar.

## Guía de piezas

En todos los diagramas se avanza hacia **arriba**. La casilla oscura es la casilla de partida. Un **punto** indica una casilla accesible, una **flecha**, un movimiento sin límite de distancia por una línea libre y un **rombo**, un salto por encima de las piezas intermedias. El desplazamiento en línea no puede pasar de la primera casilla ocupada. Si hay una pieza rival en esa casilla, puedes capturarla.

### Rey · 王 (K)

{{< shogi-move "king" "Rey · 王 (K)" >}}
Una casilla en cualquier dirección. Es una pieza real.

No puede promocionar.
{{< /shogi-move >}}

### Torre · 飛 (R)

{{< shogi-move "rook" "Torre · 飛 (R)" >}}
Cualquier distancia en horizontal o vertical.

Promociona a **Rey dragón**.
{{< /shogi-move >}}

### Alfil · 角 (B)

{{< shogi-move "bishop" "Alfil · 角 (B)" >}}
Cualquier distancia en diagonal.

Promociona a **Caballo dragón**.
{{< /shogi-move >}}

### General de oro · 金 (G)

{{< shogi-move "gold" "General de oro · 金 (G)" >}}
Una casilla hacia delante (en línea recta o en diagonal), hacia un lado o directamente hacia atrás.

No puede promocionar.
{{< /shogi-move >}}

### General de plata · 銀 (S)

{{< shogi-move "silver" "General de plata · 銀 (S)" >}}
Una casilla directamente hacia delante o en cualquiera de las cuatro diagonales.

Promociona a **General de plata promocionado**.
{{< /shogi-move >}}

### Caballo · 桂 (N)

{{< shogi-move "knight" "Caballo · 桂 (N)" >}}
Salta dos casillas hacia delante y una hacia un lado. Puede saltar sobre casillas ocupadas.

Promociona a **Caballo promocionado**. La promoción es obligatoria en las dos últimas filas.
{{< /shogi-move >}}

### Lanza · 香 (L)

{{< shogi-move "lance" "Lanza · 香 (L)" >}}
Cualquier distancia en línea recta hacia delante.

Promociona a **Lanza promocionada**. La promoción es obligatoria en la última fila.
{{< /shogi-move >}}

### Peón · 歩 (P)

{{< shogi-move "pawn" "Peón · 歩 (P)" >}}
Una casilla directamente hacia delante. Captura en la misma dirección.

Promociona a **Tokin**. La promoción es obligatoria en la última fila.
{{< /shogi-move >}}

### Rey dragón · 龍 (+R)

{{< shogi-move "dragonKing" "Rey dragón · 龍 (+R)" >}}
Cualquier distancia en horizontal o vertical. También puede moverse una casilla en diagonal.

Cuando se captura, pasa a la mano del rival en su forma original (**torre**).
{{< /shogi-move >}}

### Caballo dragón · 馬 (+B)

{{< shogi-move "dragonHorse" "Caballo dragón · 馬 (+B)" >}}
Cualquier distancia en diagonal. También puede moverse una casilla en horizontal o vertical.

Cuando se captura, pasa a la mano del rival en su forma original (**alfil**).
{{< /shogi-move >}}

### General de plata promocionado · 全 (+S)

{{< shogi-move "gold" "General de plata promocionado · 全 (+S)" >}}
Una casilla hacia delante (en línea recta o en diagonal), hacia un lado o directamente hacia atrás.

Cuando se captura, pasa a la mano del rival en su forma original (**general de plata**).
{{< /shogi-move >}}

### Caballo promocionado · 圭 (+N)

{{< shogi-move "gold" "Caballo promocionado · 圭 (+N)" >}}
Una casilla hacia delante (en línea recta o en diagonal), hacia un lado o directamente hacia atrás.

Cuando se captura, pasa a la mano del rival en su forma original (**caballo**).
{{< /shogi-move >}}

### Lanza promocionada · 杏 (+L)

{{< shogi-move "gold" "Lanza promocionada · 杏 (+L)" >}}
Una casilla hacia delante (en línea recta o en diagonal), hacia un lado o directamente hacia atrás.

Cuando se captura, pasa a la mano del rival en su forma original (**lanza**).
{{< /shogi-move >}}

### Tokin · と (+P)

{{< shogi-move "gold" "Tokin · と (+P)" >}}
Una casilla hacia delante (en línea recta o en diagonal), hacia un lado o directamente hacia atrás.

Cuando se captura, pasa a la mano del rival en su forma original (**peón**).
{{< /shogi-move >}}

## Lectura adicional

[Antecedentes y ejemplos en Wikipedia](https://en.wikipedia.org/wiki/Shogi)
