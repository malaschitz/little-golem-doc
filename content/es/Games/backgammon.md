---
title: Backgammon
date: 2026-10-19
lastmod: 2026-10-30
weight: 20
description: "Reglas, controles, rivales virtuales y análisis de partidas."
---

El backgammon es una carrera para dos con fichas y dados. En los encuentros también se decide cuándo usar el cubo de doblar. El backgammon clásico tiene dos formatos principales.

| Formato | Tablero | Puntuación y doblaje |
| --- | --- | --- |
| Partida individual | Verde | Sin cubo. Gana quien saque primero sus quince fichas. |
| Encuentro a 7 puntos | Naranja | Varias partidas con cubo y regla de Crawford hasta que alguien alcance al menos siete puntos. |

Ambos formatos ofrecen rivales informáticos y análisis de partidas terminadas.

![Encuentro a siete puntos con fichas de ambos colores y el cubo](/games/backgammon-board.png)

*Encuentro a siete puntos en el tablero naranja. El cubo marca 2.*

## Posiciones iniciales alternativas

Elija la posición al crear la oferta de partida individual o encuentro a siete puntos. Cuente las puntas desde su cuadrante interior.

- **[Nackgammon](https://nackbg.com/nackgammon/)**, de Nack Ballard, empieza con dos fichas en cada punta 24 y 23, cuatro en la 13, tres en la 8 y cuatro en la 6. Debe sacar cuatro fichas del cuadrante interior rival.
- En **Hypergammon** cada jugador empieza con solo tres fichas, una en cada punta 24, 23 y 22. Saque las tres para ganar.

## Acey-Deucey

![Acey-Deucey en Little Golem con quince fichas en cada reserva](/games/acey-deucey.png)

Partida a un punto sin cubo. Cada jugador empieza con sus 15 fichas en reserva. Quien gana la tirada inicial vuelve a tirar ambos dados y puede empezar con dobles.

Introduzca las fichas de reserva como desde la barra. Puede mover fichas en juego aunque queden otras en reserva. Las capturadas deben volver a entrar primero.

Si juega **ambos dados de un 2–1**, elija un doble. El doble cuatro permite hasta cuatro movimientos de cuatro puntas. Si completa los cuatro, vuelva a tirar. Si solo puede hacer tres, termina su turno. Gana quien saque primero las 15 fichas.

[Más sobre Acey-Deucey](https://en.wikipedia.org/wiki/Acey-deucey) · [Backgammon en BoardGameGeek](https://boardgamegeek.com/boardgame/2397/backgammon)

## Mover las fichas en el backgammon clásico

Cada jugador mueve quince fichas hacia la punta 1. Desde su perspectiva empieza con dos en la 24, cinco en la 13, tres en la 8 y cinco en la 6. Cada uno tira un dado y se repite si empatan. Empieza quien saca más, usando ambos resultados. Después se tiran dos dados por turno. Los dobles permiten cuatro movimientos.

Puede caer en una punta vacía, con fichas propias o con una sola ficha rival. La ficha rival solitaria va a la barra y debe volver a entrar antes de mover otras de su bando. Dos o más fichas rivales bloquean una punta. Use tantos dados como sea posible. Si son distintos y solo puede usar uno, use el mayor si puede. Solo se empieza a sacar fichas cuando todas las que quedan están en el cuadrante interior. Un dado superior solo permite sacar la ficha más alejada de la salida. Gana quien saque primero todas sus fichas.

## Puntuación del encuentro y cubo de doblaje

En un encuentro a siete puntos, la victoria simple vale un punto, el gammon dos (el perdedor no ha sacado ninguna ficha) y el backgammon tres (además le queda alguna en la barra o en el cuadrante interior del ganador). Se multiplica por el valor del cubo. Antes de tirar puede ofrecer doblar si el cubo está en el centro o en su poder. Al aceptar, el valor se duplica y quien acepta recibe el cubo. Quien rechaza pierde la partida por el valor anterior. Si ese valor ya garantiza el encuentro a quien gane la partida, no se puede volver a doblar. Gana quien alcance primero al menos siete puntos.

### Regla de Crawford

Cuando alguien llega por primera vez a seis puntos, la siguiente partida es la de Crawford. Solo en ella se prohíbe doblar. Después vuelve el cubo. Cada partida empieza con el cubo centrado y valor uno. Little Golem no usa la regla de Jacoby, beavers ni doblajes automáticos.

## Jugar en Little Golem

### Lanzar los dados y elegir el orden

La tirada inicial es automática, al igual que las siguientes si no puede doblar. En caso contrario, elija entre el cubo y **Tirar** en el lugar habitual de los dados.

El dado mayor aparece primero. Toque los dados o haga clic para invertir el orden. Al reabrir la partida se conserva la tirada. No se puede volver a tirar ni doblar después.

### Hacer y enviar una jugada

1. Toque una ficha propia o haga clic en ella. Avanza con el primer dado disponible en el orden mostrado o con el otro si no se puede usar el primero desde esa punta. No hace falta elegir destino.
2. Use todos los dados posibles. Los usados se atenúan. Los dobles permiten cuatro movimientos.
3. Use **Deshacer** para corregir un movimiento sin enviar.
4. Confirme el turno con **Enviar jugada** bajo el tablero.

También puede arrastrar una ficha a un destino válido. Primero reintroduzca las fichas de la barra. Para sacar una ficha, tóquela o arrástrela a la bandeja **Fuera**. La interfaz exige usar el máximo de dados y respeta la regla del dado mayor. Si no puede mover, confirme el pase obligatorio con **Enviar jugada**.

Los movimientos preparan su turno y no se envían por separado al rival. La tirada se registra al instante.

### Proponer y responder a un doblaje

En un encuentro a 7 puntos, toque el cubo o haga clic en él antes de tirar y pulse **Enviar jugada**. **Cancelar** descarta la decisión sin enviar.

Ante una oferta de doblar, elija en el tablero.

- **Aceptar** asume el nuevo valor y toma el cubo.
- **Rechazar** concede la partida por el valor anterior.

Confirme con **Enviar jugada**. Si acepta, quien ofreció doblar reanuda su turno y tira los dados. Quien acepta no mueve de inmediato.

El cubo empieza en el centro. Al aceptar, pasa al lado de quien acepta e indica quién puede volver a doblar. Mientras se espera respuesta está centrado. En la partida de Crawford se desactiva y en partidas individuales no aparece.

## Jugar contra un bot

Little Golem ofrece cinco niveles de GNU Backgammon en ambos formatos. Inicie sesión, abra **Robots**, elija **Backgammon**, formato y rival y pulse **Jugar**.

Cada nivel usa distintos ajustes del motor. Las tarjetas muestran las puntuaciones actuales de Little Golem, sin garantizar un Elo fijo. Los robots respetan las mismas reglas que los humanos, incluido el cubo en encuentros a 7 puntos.

## Análisis de una partida terminada

GNU Backgammon analiza partidas individuales y encuentros a 7 puntos terminados. El proceso tarda un poco. Abra la partida terminada para ver la evaluación o busque los análisis disponibles en **Aprender → Mis análisis**. Si el panel está oculto, salga de la vista del tablero a pantalla completa.

Compare la jugada con la recomendación del motor y otras alternativas. En los encuentros también se evalúa si convenía tirar o doblar y aceptar o rechazar.

La **probabilidad de ganar el encuentro (MWC)** estima las opciones de victoria. En una partida individual se refiere a esa partida. En encuentros a 7 puntos considera también el marcador, el cubo y la situación de Crawford. El gráfico muestra la probabilidad del jugador 1. Las decisiones se comparan desde el punto de vista de quien las tomó.

La pérdida se mide en puntos porcentuales respecto a la opción preferida del motor con la misma posición y los mismos dados. Una variación tras una tirada también puede reflejar la suerte con los dados y no implica necesariamente un error.

**Analizar** abre un tablero local para probar jugadas, sin solicitar ni iniciar la evaluación de GNU Backgammon en el servidor.

Reglas de referencia de la [USBGF](https://usbgf.org/backgammon-basics-how-to-play/).
