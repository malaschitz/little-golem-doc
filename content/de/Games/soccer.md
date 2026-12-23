---
title: StreetSoccer
date: 2021-07-26
weight: 320
description: ''
lastmod: 2026-10-30
---

StreetSoccer ist ein Fußballbrettspiel für zwei von Corné van Moorsel. Little Golem behält den bisherigen Online-Ablauf der Java-Version bei.

![StreetSoccer in der Little-Golem-App](/games/soccer-app.png)

## Aufbau

Gelb beginnt am unteren Tor, Rot am oberen. Jede Mannschaft hat fünf Spieler einschließlich Torwart. Torwart und ein Feldspieler stehen bereits auf dem Platz. Die Aufstellung erfolgt in zwei Zügen.

- Gelb stellt drei weitere Feldspieler auf zulässige freie Felder.
- Rot stellt drei weitere Feldspieler auf zulässige freie Felder.
- Jede Mannschaft muss mindestens einen Spieler in die gegnerische Hälfte stellen.
- Der Mittelkreis bleibt frei.
- Die beiden Torwartfelder vor dem eigenen Tor sind dem Torwart vorbehalten, außer wenn dort der Ball liegt.

Danach hat Gelb Anstoß. Die Differenz zwischen der höheren und der niedrigeren Augenzahl der beiden Würfel bestimmt die Weite des Anstoßes. Bei einem Pasch wird neu gewürfelt. Beim Anstoß wird nur der Ball platziert. Ein Tor ist dabei nicht möglich.

## Spielzug

Für jeden weiteren Zug bestimmt Little Golem eine Augenzahl von 1 bis 6. Bewegen Sie eine Ihrer fünf Figuren waagerecht oder senkrecht genau so viele Schritte. Die Richtung darf zwischen Schritten wechseln. Besetzte Felder dürfen nicht durchquert werden.

Erreicht der Spieler vor dem letzten Schritt den Ball, bleibt er dort stehen und schießt. Die übrigen Schritte bestimmen die Schussweite. Little Golem berechnet alle zulässigen Ballziele.

## Ballbewegung

Der Ball kann sich in allen acht geraden und diagonalen Richtungen bewegen. Pro Schuss darf er einmal von gerade zu diagonal oder umgekehrt wechseln. Er darf nicht über gegnerische Spieler hinwegfliegen.

Erreicht der Ball einen Mitspieler, leitet dieser ihn sofort weiter. Die verbleibende Schussweite wird von seinem Feld aus berechnet. Sie dürfen die Richtung neu wählen und erneut einmal wechseln. So funktionieren Pässe.

Der Ball muss für den Gegner erreichbar bleiben. Little Golem lehnt Züge ab, die den Ball unerreichbar einschließen.

## Tore und Wiederanstoß

Ein Tor fällt, wenn der Ball die gegnerische Grundlinie im Torbereich überquert. Bei Little Golem umfasst die Toröffnung die vier mittleren Spalten. Das letzte Feld vor der Linie muss eines der beiden Felder direkt vor dem Tor sein.

Nach einem Tor wird im nächsten Zug neu angespielt. Stellen Sie den Torwart auf eines der beiden Torwartfelder und bringen Sie den Ball mit einem Abstoß zurück ins Spiel. Dafür gilt eine Augenzahl von 2 bis 6.

## Spielende und Turnierpunkte

Die reguläre Spielzeit endet nach 52 Online-Zügen. Wer führt, gewinnt. Bei Gleichstand gibt es höchstens 20 weitere Züge. Das nächste Tor entscheidet sofort. Fällt in der Verlängerung kein Tor, gewinnt, wer zuletzt getroffen hat. Ohne Tore endet das Spiel unentschieden.

Die Turnierwertung folgt dem bisherigen StreetSoccer-System.

- Sieg in regulärer Spielzeit – 5 Punkte für den Sieger, 0 für den Verlierer.
- Sieg in der Verlängerung – 4 Punkte für den Sieger, 1 für den Verlierer.
- Gleichstand mit Toren – 3 Punkte für den letzten Torschützen, 2 für den Gegner.
- Torloses Unentschieden – je 2 Punkte.

## Zugnotation

Die Zugnotation ist mit der Java-Version kompatibel.

- `Pabcdef` für die Aufstellung dreier Spieler.
- `Bxy` für den Anstoß.
- `Mabcd` für eine reine Spielerbewegung.
- `Mabcd|Bxy` für Bewegung mit anschließendem Schuss.
- `Pxy|Buv` für Torwartaufstellung und Abstoß nach einem Tor.

## Links

- [Board Game Geek](https://boardgamegeek.com/boardgame/3421/streetsoccer)
