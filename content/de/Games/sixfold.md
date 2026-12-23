---
title: Sixfold
date: 2026-03-20
weight: 300
description: "Ein abstraktes Spiel für zwei mit sechs Farben und sechs Formen auf 36 Feldern. Die Brettform wird zufällig gewählt."
---

## Sixfold

Sixfold ist ein abstraktes Verbindungs- und Gruppenspiel für zwei auf 36 bespielbaren Feldern. Jede Kombination aus einer der sechs Farben und einer der sechs Formen kommt genau einmal vor.

![](/games/sixfold01.png)

Es gibt zwei Rollen.

- `Shapes` (Formen)
- `Colors` (Farben)

Der Spieler mit den Formen beginnt.

## Zugablauf

Das Brett ist anfangs leer. In der Auslage liegen 6 zufällig gezogene Steine offen.

So verläuft ein Zug.

1. Sie dürfen einen bereits liegenden Stein entlang einer geraden Brettlinie bewegen.
2. Sie müssen einen Stein aus der Auslage auf ein freies bespielbares Feld setzen.

Füllen Sie die Auslage danach wieder auf 6 Steine auf, solange noch Steine nachgezogen werden können.

## Zufällige Spielbrettformen

Die Brettform wird beim Aufbau zufällig bestimmt und ist keine eigene Variante.

Bei jedem Aufbau wird eine dieser 4 Formen gewählt.

- `Square` – Brett mit 6×6 Feldern
- `Hex` – Sechseckfelder mit 6 Nachbarrichtungen, ohne Mittelfeld
- `Cross` – 7×7 ohne die drei Felder jeder Ecke und ohne Mitte
- `Triangle` – gleichschenkliges Dreieck aus Sechseckfeldern mit Seitenlänge 8, ähnlich wie bei WYPS

Alle vier Formen haben genau 36 bespielbare Felder.

## Bewegung

Ziehen Sie vor dem Setzen einen Stein, gleitet er geradeaus bis zu einem Hindernis.

- Brettrand
- nicht bespielbares Feld
- anderer Stein

Auf Quadrat und Kreuz gibt es 4 waagerechte und senkrechte Zugrichtungen.

Auf Sechseck und Dreieck gibt es 6 Richtungen entlang des Sechseckrasters.

## Wertung

Nach dem letzten gesetzten Stein wird abgerechnet.

Formen und Farben zählen getrennt. Jede zusammenhängende Gruppe der Größe `N` bringt folgende Punktzahl.

`N * (N - 1) / 2`

Die höhere Summe gewinnt. Bei Gleichstand endet die Partie remis.
