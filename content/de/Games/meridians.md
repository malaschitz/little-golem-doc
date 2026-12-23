---
title: Meridians
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: "Meridians 114 – Verbindungen, Überleben von Gruppen und Farbwahl."
weight: 210
---

Meridians von Kanare Kato ist ein Eliminationsspiel. Das erste Format auf Little Golem nutzt das Brett mit 114 Schnittpunkten und die Tauschregel. Steine werden auf Schnittpunkte gesetzt und nie bewegt. Benachbarte eigene Steine bilden eine Gruppe, auch ein einzelner Stein gilt als Gruppe. Ein Weg verbindet verschiedene eigene Gruppen in gerader Linie über einen oder mehrere freie Schnittpunkte. Eine Gruppe lebt, wenn mindestens einer ihrer Steine einen solchen Weg hat.

Der erste Spieler setzt einen weißen und einen schwarzen Stein. Der zweite kann die Farben behalten (Weiß bleibt beim ersten Spieler) oder tauschen (der zweite erhält Weiß). Danach ist Weiß am Zug. Der zweite Stein jeder Farbe muss den ersten über mindestens einen freien Punkt sehen und darf ihm nicht benachbart sein.

Entfernen Sie zu Beginn eines normalen Zuges alle toten gegnerischen Gruppen. Setzen Sie dann einen eigenen Stein auf einen freien Schnittpunkt, der von einem eigenen Stein entlang einer Gitterlinie ohne gegnerischen Stein dazwischen sichtbar ist. Eine bedrohte Gruppe hat einen eigenen Zug Zeit, einen Weg wiederherzustellen oder sich einer lebenden Gruppe anzuschließen. Nur wenn kein Setzen möglich ist, müssen Sie passen. Wer nach der Eröffnung keine Steine mehr hat, verliert. Gebiet und Gefangene zählen nicht.

Wählen Sie Punkte auf dem Brett und senden Sie den Zug wie gewohnt. In der Eröffnung wählen Sie zuerst den Punkt für Weiß und dann den für Schwarz. Die Farbwahl erfolgt auf dem Brett. Bis zum Senden können Sie den Zug abbrechen.

Computergegner verwenden das getestete Verfahren „guarded Biased MCTS“. Eröffnungsgleichgewicht und Spielstärke im Vergleich zu Menschen werden noch untersucht. Die Stufen entsprechen keinen menschlichen Wertungszahlen.

[Regeln des Verlags](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/Meridians_EN.pdf?v=1693585479). Kanare hat die Umsetzung auf Little Golem genehmigt.

![Meridians-Brett mit 114 Schnittpunkten und hellen und dunklen Gruppen](/games/meridians-board.png)

*Meridians hat 114 Schnittpunkte. Die Steine bleiben stehen, während Wege zwischen ihren Gruppen entstehen oder verschwinden.*

## Die Eröffnung Schritt für Schritt

1. Der erste Spieler wählt den weißen, dann den schwarzen Punkt. Senden Sie beide zusammen als Eröffnungszug.
2. Der zweite wählt **Farben behalten (Schwarz)** oder **Farben tauschen (Weiß)** und sendet die Wahl. Beim Behalten bleibt Weiß beim ersten Spieler, beim Tauschen erhält der zweite Weiß. Die Steine bleiben stehen.
3. **Weiß ist am Zug** und setzt den zweiten Stein, danach Schwarz. Zwischen erstem und zweitem Stein derselben Farbe muss auf freier Linie mindestens ein leerer Punkt liegen. Sie dürfen nicht benachbart sein.

## Überleben von Gruppen

Eine Gruppe braucht einen Weg zu einer **anderen eigenen Gruppe**. Zwei eigene Steine mit einem freien Punkt dazwischen stützen sich gegenseitig. Zwei direkt benachbarte Steine bilden allein eine einzige Gruppe und stützen sich nicht. Ein Stein dazwischen blockiert den Weg. Sichtkontakt zu einem anderen Teil derselben Gruppe reicht nicht.

Im normalen Spiel darf ein Stein neben einen eigenen Stein gesetzt werden. Eine freie gerade Linie zu einem eigenen Stein genügt. Die Voraussetzungen für Setzen und Überleben sind verschieden.

Trennt der Gegner den letzten Weg einer Gruppe, haben Sie einen Zug Zeit, einen Weg wiederherzustellen oder die Gruppe mit einer lebenden zu verbinden. Bleibt die Gruppe tot, wird sie zu Beginn des nächsten gegnerischen Zuges entfernt. Little Golem berechnet dies am Ende Ihres Rettungszugs, sodass der Gegner die bereinigte Stellung sieht. Erst nach der besonderen Eröffnung mit beiden Farben beginnt das normale Entfernen.

## Züge senden und korrigieren

Mit der Auswahl eines Punkts oder einer Farbe wird noch kein Zug gesendet. Prüfen Sie den vorbereiteten Zug und wählen Sie **Zug absenden**. Bei der Farbwahl steht ausdrücklich „Behalten“ oder „Tauschen“. Zum Ändern brechen Sie vor dem Senden ab. Das Brett prüft das Setzen und entfernt Gruppen. **Pass** ist nur verfügbar, wenn Sie keinen Stein setzen können. Sie können auch aufgeben.

## Formate und Computergegner

Das Standardbrett hat **114 Punkte** und verwendet die Tauschregel. Unter „Untervariante“ ändern **Klein · 5/6** oder **Groß · 7/8** nur die Größe. GolemBot One bis Five stehen für Testpartien bereit. Ihre Stufen sind nicht auf menschliche Wertungszahlen abgestimmt. Eine automatische Analyse abgeschlossener Partien gibt es derzeit nicht.
