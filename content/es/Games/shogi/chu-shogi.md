---
title: Chu Shogi
weight: 20
aliases:
- ../chu-shogi/
description: "El león, las promociones y las reglas de competición en el tablero de 12 × 12."
---

Cada jugador empieza con 46 piezas en un tablero de 12 × 12. Seleccione una pieza para ver a qué casillas puede ir. Las piezas capturadas quedan fuera de juego definitivamente. Gana al capturar o dar mate a la última pieza real del rival. El elefante ebrio promociona a príncipe heredero, que puede continuar la partida tras la caída del rey.

![Posición inicial con pictogramas internacionales. El león empieza al lado de la dama.](/games/chu-international.png)

## Reconocer las piezas

Abra **Aspecto del juego** bajo el tablero. En pantallas estrechas elija el diseño en **Acciones de juego (⋯)**. **Kanji** muestra los caracteres tradicionales y **Pictogramas internacionales** muestra cada pieza y su promoción con dibujos. Las abreviaturas se usan para anotar las jugadas. El **Diagrama de movimientos** se orienta en el sentido de avance de cada pieza. Un círculo indica un paso, una línea un desplazamiento libre de cualquier longitud y una estrella un salto. Para el león se muestran todas las casillas accesibles. A continuación se explican la doble captura y el regreso.

## Mover el león

El león puede saltar hasta dos casillas en cualquier dirección o dar dos pasos de rey en un turno. Puede capturar en el primer paso y regresar a su casilla inicial. Elija el destino y luego la captura si hay varias rutas. Para regresar, seleccione de nuevo la casilla del león. Volver por una casilla vacía equivale a pasar. Confirme la jugada completa con **Enviar jugada**.

Por ejemplo, un león en **f6** puede capturar una pieza rival en **g7** y otra en **h7** en un turno. También puede capturar en **g7** y volver a **f6**. Un salto directo de **f6** a **h7** deja intacta la pieza de **g7**.

Dos leones adyacentes pueden capturarse mutuamente. A dos casillas de distancia, un león solo puede capturar a un león rival defendido si en el primer paso captura una pieza distinta de un peón o un intermediario. Si otra pieza que no sea un león captura al león rival, los leones propios defendidos quedan protegidos de una recaptura inmediata.

## Promoción y repetición

Las cuatro filas más cercanas al rival forman la zona de promoción. Las piezas pueden promocionar al entrar. Si se rechaza la promoción, se permite al capturar desde dentro de la zona o al salir y volver a entrar. Los peones y, por correspondencia, también las lanzas tienen otra oportunidad en la última fila.

Quien inicia una secuencia repetida debe cambiar de jugada antes de la cuarta aparición de la posición. Tiene prioridad el jaque perpetuo, seguido del ataque unilateral. Si ambos pasan repetidamente sin cambiar de posición, debe variar su jugada quien haya pasado primero.

La federación ilustra las capturas del león y los finales. [Reglas de competición de la federación japonesa de Chu Shogi](https://www.chushogi-renmei.com/kouza/rule2007.htm)


Ilustraciones internacionales de CouchTomato87, rasterizadas para Little Golem. [Ilustraciones de Lishogi](https://github.com/WandererXII/lishogi/tree/268c10c7f11d64ad306090c397bb38319c8d8cd3/ui/%40build/pieces/assets/chushogi/intl) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

WinBoard también ofrece símbolos gráficos mnemotécnicos para Chu Shogi. [Guía ilustrada del autor de HaChu](https://hgm.nubati.net/HaChu.html)

## Guía de piezas

En todos los diagramas se avanza hacia **arriba**. La casilla oscura es la casilla de partida. Un **punto** indica una casilla accesible, una **flecha** un movimiento sin límite de distancia por una línea libre y un **rombo** un salto por encima de las piezas intermedias. El desplazamiento en línea no puede pasar de la primera casilla ocupada. Si hay una pieza rival en esa casilla, puede capturarla.

Las imágenes corresponden a **Pictogramas internacionales**. Si una pieza original y una promocionada se mueven igual, se muestran ambas imágenes. Una pieza promocionada conserva sus nuevos movimientos hasta el final. Solo puede promocionar una pieza original. Por ejemplo, una torre original puede convertirse en rey dragón, pero un general de oro ya promocionado a torre no puede volver a promocionar.

### Alfil · 角 (B)

{{< shogi-move "bishop" "Alfil · 角 (B)" "bishop" "leopard_promoted" >}}
Cualquier distancia en diagonal.

Promociona a **Caballo dragón**. Pieza de origen → Leopardo feroz.
{{< /shogi-move >}}

### Tigre ciego · 虎 (BT)

{{< shogi-move "blindTiger" "Tigre ciego · 虎 (BT)" "blindTiger" "" >}}
Una casilla en cualquier dirección salvo directamente hacia delante.

Promociona a **Ciervo volador**.
{{< /shogi-move >}}

### General de cobre · 銅 (C)

{{< shogi-move "copper" "General de cobre · 銅 (C)" "copper" "" >}}
Una casilla hacia delante en línea recta o en diagonal, o directamente hacia atrás.

Promociona a **Marchador lateral**.
{{< /shogi-move >}}

### Príncipe heredero · 太 (CP)

{{< shogi-move "crownPrince" "Príncipe heredero · 太 (CP)" "" "drunkElephant_promoted" >}}
Una casilla en cualquier dirección. Es una segunda pieza real. Si cae el príncipe o el rey, el otro puede continuar la partida.

No admite otra promoción. Pieza de origen → Elefante borracho.
{{< /shogi-move >}}

### Caballo dragón · 馬 (DH)

{{< shogi-move "dragonHorse" "Caballo dragón · 馬 (DH)" "dragonHorse" "bishop_promoted" >}}
Cualquier distancia en diagonal. También puede moverse una casilla en horizontal o vertical.

Promociona a **Halcón cornudo**. Pieza de origen → Alfil.
{{< /shogi-move >}}

### Rey dragón · 龍 (DK)

{{< shogi-move "dragonKing" "Rey dragón · 龍 (DK)" "dragonKing" "rook_promoted" >}}
Cualquier distancia en horizontal o vertical. También puede moverse una casilla en diagonal.

Promociona a **Águila planeadora**. Pieza de origen → Torre.
{{< /shogi-move >}}

### Elefante borracho · 象 (DE)

{{< shogi-move "drunkElephant" "Elefante borracho · 象 (DE)" "drunkElephant" "goBetween_promoted" >}}
Una casilla en cualquier dirección salvo directamente hacia atrás.

Promociona a **Príncipe heredero**. Pieza de origen → Intermediario.
{{< /shogi-move >}}

### Leopardo feroz · 豹 (FL)

{{< shogi-move "leopard" "Leopardo feroz · 豹 (FL)" "leopard" "" >}}
Una casilla hacia delante, hacia atrás o en diagonal.

Promociona a **Alfil**.
{{< /shogi-move >}}

### Buey volador · 牛 (FO)

{{< shogi-move "flyingOx" "Buey volador · 牛 (FO)" "" "verticalMover_promoted" >}}
Cualquier distancia en vertical o en diagonal.

No admite otra promoción. Pieza de origen → Marchador vertical.
{{< /shogi-move >}}

### Ciervo volador · 鹿 (FS)

{{< shogi-move "flyingStag" "Ciervo volador · 鹿 (FS)" "" "blindTiger_promoted" >}}
Cualquier distancia en vertical. Una casilla hacia un lado o en diagonal.

No admite otra promoción. Pieza de origen → Tigre ciego.
{{< /shogi-move >}}

### Jabalí libre · 猪 (FB)

{{< shogi-move "freeBoar" "Jabalí libre · 猪 (FB)" "" "sideMover_promoted" >}}
Cualquier distancia en horizontal o en diagonal.

No admite otra promoción. Pieza de origen → Marchador lateral.
{{< /shogi-move >}}

### Rey libre (dama) · 奔 (FK)

{{< shogi-move "queen" "Rey libre (dama) · 奔 (FK)" "queen" "phoenix_promoted" >}}
Cualquier distancia en horizontal, vertical o diagonal.

No admite otra promoción. Pieza de origen → Fénix.
{{< /shogi-move >}}

### Intermediario · 仲 (GB)

{{< shogi-move "goBetween" "Intermediario · 仲 (GB)" "goBetween" "" >}}
Una casilla directamente hacia delante o hacia atrás.

Promociona a **Elefante borracho**.
{{< /shogi-move >}}

### General de oro · 金 (G)

{{< shogi-move "gold" "General de oro · 金 (G)" "gold" "pawn_promoted" >}}
Una casilla hacia delante (en línea recta o en diagonal), hacia un lado o directamente hacia atrás.

Promociona a **Torre**. Pieza de origen → Peón.
{{< /shogi-move >}}

### Halcón cornudo · 鷹 (HF)

{{< shogi-move "hornedFalcon" "Halcón cornudo · 鷹 (HF)" "" "dragonHorse_promoted" >}}
Cualquier distancia por las cuatro diagonales, hacia los lados o directamente hacia atrás. Hacia delante puede dar un paso, saltar dos casillas o capturar en la casilla adyacente y luego avanzar una más o regresar. También puede avanzar a la casilla vacía contigua y regresar para pasar el turno.

No admite otra promoción. Pieza de origen → Caballo dragón.
{{< /shogi-move >}}

### Rey · 玉 (K)

{{< shogi-move "king" "Rey · 玉 (K)" "king" "" >}}
Una casilla en cualquier dirección. Es una pieza real.

No admite otra promoción.
{{< /shogi-move >}}

### Kirin · 麒 (Kr)

{{< shogi-move "kirin" "Kirin · 麒 (Kr)" "kirin" "" >}}
Una casilla en diagonal o un salto de exactamente dos casillas en horizontal o vertical, saltando la casilla intermedia.

Promociona a **León**.
{{< /shogi-move >}}

### Lanza · 香 (L)

{{< shogi-move "lance" "Lanza · 香 (L)" "lance" "" >}}
Cualquier distancia en línea recta hacia delante.

Promociona a **Caballo blanco**.
{{< /shogi-move >}}

### León · 獅 (Ln)

{{< shogi-move "lion" "León · 獅 (Ln)" "lion" "kirin_promoted" >}}
El león llega a cualquier casilla al alcance de dos pasos de rey. Puede saltar sobre una casilla ocupada o dar dos pasos cambiando de dirección. Puede capturar en el primer paso y volver a capturar o regresar en el segundo.

No admite otra promoción. Pieza de origen → Kirin.
{{< /shogi-move >}}

### Peón · 歩 (P)

{{< shogi-move "pawn" "Peón · 歩 (P)" "pawn" "" >}}
Una casilla directamente hacia delante. Captura en la misma dirección.

Promociona a **General de oro**.
{{< /shogi-move >}}

### Fénix · 鳳 (Ph)

{{< shogi-move "phoenix" "Fénix · 鳳 (Ph)" "phoenix" "" >}}
Una casilla en horizontal o vertical, o un salto de dos casillas en diagonal por encima de la casilla intermedia.

Promociona a **Rey libre (dama)**.
{{< /shogi-move >}}

### Carruaje inverso · 反 (RC)

{{< shogi-move "reverseChariot" "Carruaje inverso · 反 (RC)" "reverseChariot" "" >}}
Cualquier distancia directamente hacia delante o hacia atrás.

Promociona a **Ballena**.
{{< /shogi-move >}}

### Torre · 飛 (R)

{{< shogi-move "rook" "Torre · 飛 (R)" "rook" "gold_promoted" >}}
Cualquier distancia en horizontal o vertical.

Promociona a **Rey dragón**. Pieza de origen → General de oro.
{{< /shogi-move >}}

### Marchador lateral · 横 (SM)

{{< shogi-move "sideMover" "Marchador lateral · 横 (SM)" "sideMover" "copper_promoted" >}}
Cualquier distancia hacia los lados o una casilla directamente hacia delante o hacia atrás.

Promociona a **Jabalí libre**. Pieza de origen → General de cobre.
{{< /shogi-move >}}

### General de plata · 銀 (S)

{{< shogi-move "silver" "General de plata · 銀 (S)" "silver" "" >}}
Una casilla directamente hacia delante o en cualquiera de las cuatro diagonales.

Promociona a **Marchador vertical**.
{{< /shogi-move >}}

### Águila planeadora · 鷲 (SE)

{{< shogi-move "soaringEagle" "Águila planeadora · 鷲 (SE)" "" "dragonKing_promoted" >}}
Cualquier distancia en horizontal, vertical o por ambas diagonales hacia atrás. En diagonal hacia delante puede dar un paso, saltar dos casillas o capturar en la casilla adyacente y continuar por la misma diagonal o regresar. También puede avanzar a una casilla libre contigua en diagonal y volver para pasar.

No admite otra promoción. Pieza de origen → Rey dragón.
{{< /shogi-move >}}

### Marchador vertical · 竪 (VM)

{{< shogi-move "verticalMover" "Marchador vertical · 竪 (VM)" "verticalMover" "silver_promoted" >}}
Cualquier distancia en vertical o una casilla hacia un lado.

Promociona a **Buey volador**. Pieza de origen → General de plata.
{{< /shogi-move >}}

### Ballena · 鯨 (W)

{{< shogi-move "whale" "Ballena · 鯨 (W)" "" "reverseChariot_promoted" >}}
Cualquier distancia en vertical o en diagonal hacia atrás.

No admite otra promoción. Pieza de origen → Carruaje inverso.
{{< /shogi-move >}}

### Caballo blanco · 駒 (WH)

{{< shogi-move "whiteHorse" "Caballo blanco · 駒 (WH)" "" "lance_promoted" >}}
Cualquier distancia en vertical o en diagonal hacia delante.

No admite otra promoción. Pieza de origen → Lanza.
{{< /shogi-move >}}
