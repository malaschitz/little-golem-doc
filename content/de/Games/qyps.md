---
title: QYPS
date: 2021-07-26
weight: 270
description: Spiel erfunden von Richard Malaschitz im Jahr 2016
lastmod: 2026-10-30
---

## Regeln

Gespielt wird auf einem Dreiecksbrett mit besonderen Steinen. Sie haben eine weiße und eine schwarze Seite und tragen jeweils zwei verschiedene Farben. Jede Brettgröße ist möglich.

![QYPS in der Little-Golem-App](/games/qyps-app.png)

![](/games/qyps01.png)

- Die Farbanzahl ist um eins größer als die Brettgröße.
- Alle Farbkombinationen kommen vor.
- Es gibt so viele Steine wie Felder.
- Die Ablagegröße hängt vom Brett ab (3 bei Größe 5, 5 bei Größe 8).
- Beide Spieler erhalten Steine auf ihre Ablage. Schwarz kann die beiden Ablagen vollständig tauschen (`swap`) oder unverändert lassen (`noswap`). Weiß legt zuerst.
- Pro Zug dürfen Sie mehrere Steine legen. Mindestens einer muss von Ihrer Ablage kommen.
- Alle verwendeten Steine bilden einen zusammenhängenden Weg aus neu gelegten und gegebenenfalls bereits liegenden Steinen.
- Alle müssen mindestens eine Farbe gemeinsam haben.
- Nach dem Zug werden beide Ablagen aus dem Beutel aufgefüllt.

![](/games/qyps02.png)

Sie können auch Steine auf dem Brett nutzen. Bei einem Weg mit Knick dürfen Sie einen der verwendeten gegnerischen Steine Ihrer Wahl umdrehen. Liegen alle verwendeten Steine in gerader Linie, werden alle gegnerischen Steine dieser Linie auf Ihre Seite gedreht.

![](/games/qyps03.png)

Gewertet wird bei vollem Brett. Ziel ist eine zusammenhängende Gruppe, die am Ende alle drei Seiten berührt. Little Golem markiert einen Zug, der eine solche Verbindung herstellt, mit `+`.

![](/games/qyps04.png)
