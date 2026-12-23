---
title: Quantum Control
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: "Quantum Control – Setzen, Schlagen und Wertung der sieben Gebiete."
weight: 260
---

Quantum Control von Néstor Romeral Andrés und Kanare Kato hat 49 spielbare Felder in sieben Gebieten mit je 7 Feldern sowie 12 unbesetzbare Lücken. Schwarz setzt zuerst einen Stein. Danach setzen beide abwechselnd je zwei Steine, beginnend mit Weiß. Solange mehrere Gebiete freie Felder haben, muss jedes Paar auf zwei Gebiete verteilt werden. Sobald alle 49 Felder besetzt sind, beginnt Weiß die Schlagphase.

Springen Sie zum Schlagen in einer der sechs Richtungen genau so viele Felder weit, wie der Stein **vor** dem Zug eigene Nachbarsteine hat, auch über Gebietsgrenzen hinweg. Ohne eigene Nachbarn zieht er nicht. Am Ziel muss ein gegnerischer Stein liegen, den Sie entfernen. Steine und Lücken dürfen übersprungen werden. Jede Lücke zählt als ein Feld.

In der Schlagphase darf man auch bei möglichem Schlag passen. Zwei Passzüge in Folge oder fehlende Schlagmöglichkeiten beider Seiten beenden die Partie. Jedes Gebiet gehört der Farbe mit mehr verbliebenen Steinen. Leere Gebiete und Gleichstände zählen für niemanden. Wer mehr Gebiete hat, gewinnt. Bei Gleichstand entscheidet der letzte Schlag. Das erste Format auf Little Golem nutzt normales Setzen ohne Blitz oder Farbtausch.

Wählen Sie die Setzfelder oder Start und Ziel des Schlags und senden Sie den Zug wie gewohnt. Vor dem Senden können Sie abbrechen. Passen ist nur in der Schlagphase möglich.

Computergegner verwenden eine separat getestete, erweiterte Alpha-Beta-Suche. Die höchste Stufe hat Suchtiefe 12, ein Budget von 200.000 Knoten und ein kooperatives Zeitlimit von 2 Sekunden. Die unteren Stufen sind nicht auf menschliche Wertungszahlen abgestimmt. Eine gesonderte Analyse beendeter Partien gehört nicht zu dieser Implementierung der Spielbots.

[Regeln des Verlags](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/QuantumControl_QuantumLeap_EN.pdf?v=1782373284). Richard hat die Vereinbarung mit Néstor über die Umsetzung bestätigt.

![Quantum-Control-Brett mit sieben Gebieten, dunklen Lücken und Steinen beider Farben](/games/qcontrol-board.png)

*Die sieben Gebiete entscheiden die Partie. Dunkle Lücken zählen zur Sprungweite, dürfen aber nie besetzt werden.*

## Platzierung Schritt für Schritt

1. Schwarz setzt **einen** Stein auf ein beliebiges Spielfeld.
2. Weiß setzt **zwei**, Schwarz danach zwei und so weiter im Wechsel.
3. Haben noch mindestens zwei Gebiete freie Felder, müssen die Steine in verschiedene Gebiete. Nur wenn alle freien Felder im selben Gebiet liegen, dürfen beide dorthin.
4. Bei 49 besetzten Feldern hat Schwarz 25 und Weiß 24 Steine. **Weiß beginnt die Schlagphase**, obwohl Schwarz zuerst gesetzt hat.

Beim normalen Setzen sind Passen und Farbtausch verboten. Die zwölf dunklen Lücken zwischen den sieben Gebieten bleiben immer leer.

## Beispiel für einen Schlagzug

Mit zwei eigenen Nachbarn muss ein Stein genau zwei Felder in einer der sechs geraden Richtungen auf einen gegnerischen Stein springen. Ein einzelner Schritt oder ein leeres Ziel ist unzulässig. Entfernen Sie den gegnerischen Stein und besetzen Sie dessen Feld. Steine dazwischen blockieren den Sprung nicht. Lücken zählen zur Weite, sind aber kein Ziel. Zählen Sie eigene Nachbarn **vor** dem Zug, auch über Gebietsgrenzen hinweg. Ohne sie kann der Stein nicht ziehen. Jeder Schlagzug nimmt genau einen Stein. Mehrfachschläge gibt es nicht.

## Passen, Spielende und Wertung

In der Schlagphase dürfen Sie auch dann passen, wenn Sie schlagen können. Ist kein Schlag möglich, müssen Sie passen. Ein Schlag setzt den Passzähler zurück. Nach zweimaligem Passen in Folge oder sobald niemand mehr schlagen kann, endet die Partie.

Drei weiße gegen zwei schwarze Steine geben Weiß das Gebiet. Bei je einem oder keinem Stein bleibt es neutral. Vier Gebiete schlagen drei, unabhängig von der Gesamtsteinzahl. Bei Gleichstand gewinnt, wer **zuletzt geschlagen** hat. Passen ändert daran nichts.

## Züge senden und korrigieren

Wählen Sie beim Setzen ein freies Spielfeld und gegebenenfalls das zweite. Zum Schlagen wählen Sie Ihren Stein und dann das Ziel. Die Auswahl sendet noch nichts. Prüfen Sie den Zug und wählen Sie **Zug absenden** oder brechen Sie ab, um neu zu wählen. **Pass** steht nur in der Schlagphase zur Verfügung. Senden Sie den Passzug wie jeden anderen Zug. Sie dürfen auch aufgeben.

## Formate und Computergegner

Mit **Zufällige Aufstellung** spielt der Server eine zulässige Setzfolge und die Partie beginnt in der resultierenden Stellung. Sonst setzen die Spieler selbst.

Es gilt Standard-Quantum-Control ohne Blitz und Farbtausch. Quantum Leap ist ein eigenes Spiel mit anderen Regeln. GolemBot One bis Five sind für Testpartien registriert. Die Stufen entsprechen keinen menschlichen Wertungszahlen. Für abgeschlossene Partien gibt es derzeit keine Analyse.
