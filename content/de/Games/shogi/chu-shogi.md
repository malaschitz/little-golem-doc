---
title: Chu Shogi
weight: 20
aliases:
- ../chu-shogi/
description: "Der Löwe, Beförderungen und Turnierregeln auf dem Brett mit 12 × 12 Feldern."
---

Jeder Spieler beginnt mit 46 Figuren auf 12 × 12 Feldern. Wählen Sie eine Figur, um ihre Zielfelder zu sehen. Geschlagene Figuren scheiden endgültig aus. Sie gewinnen, wenn Sie die letzte königliche Figur des Gegners schlagen oder mattsetzen. Der betrunkene Elefant wird bei der Beförderung zum Kronprinzen. Dieser kann nach dem Fall des Königs weiterspielen.

![Startaufstellung mit internationalen Symbolen. Der Löwe beginnt neben der Dame.](/games/chu-international.png)

## Figuren erkennen

Öffnen Sie unter dem Brett die Palette **Spielgestaltung**. Auf schmalen Bildschirmen wählen Sie das Design unter **Spielaktionen (⋯)**. **Kanji** zeigt traditionelle Schriftzeichen, die Option **Internationale Symbole** zeigt Bilder für jede Figur und ihre Beförderung. Die Abkürzungen neben den Figurennamen dienen der Zugnotation. Das **Zugdiagramm** zeigt die Züge aus Sicht der jeweiligen Figur. Ein Kreis bedeutet einen Schritt, eine Linie beliebige Entfernung auf freier Bahn und ein Stern einen Sprung. Beim Löwen zeigt das Diagramm alle erreichbaren Felder. Doppelschlag und Rückkehr werden weiter unten erklärt.

## Mit dem Löwen ziehen

Ein Löwe kann bis zu zwei Felder in jede Richtung springen oder zwei Königsschritte in einem Zug machen. Er darf beim ersten Schritt schlagen und auf sein Ausgangsfeld zurückkehren. Wählen Sie das Zielfeld und bei mehreren möglichen Wegen die gewünschte Schlagfolge aus. Zur Rückkehr wählen Sie das Feld des Löwen erneut. Die Rückkehr über ein leeres Feld entspricht einem Passzug. Bestätigen Sie mit **Zug absenden**.

Ein Löwe auf **f6** kann in einem Zug eine gegnerische Figur auf **g7** und dann eine auf **h7** schlagen. Er kann auch auf **g7** schlagen und nach **f6** zurückkehren. Bei einem direkten Sprung von **f6** nach **h7** bleibt die Figur auf **g7** stehen.

Zwei benachbarte Löwen können einander schlagen. Aus zwei Feldern Entfernung darf ein Löwe einen gedeckten gegnerischen Löwen nur schlagen, wenn er im ersten Schritt eine andere Figur als einen Bauern oder Vermittler schlägt. Schlagen Sie einen gegnerischen Löwen mit einer anderen Figur, darf Ihr Gegner im nächsten Zug einen Ihrer gedeckten Löwen nur mit einem Löwen schlagen.

## Beförderung und Wiederholung

Die vier Reihen auf der gegnerischen Seite bilden die Beförderungszone. Beim Betreten kann eine Figur befördert werden. Bei Verzicht ist dies später bei einem Schlag, der in der Zone beginnt, oder beim Verlassen und erneuten Betreten der Zone möglich. Bauern und im Fernspiel auch Lanzen haben auf der letzten Reihe eine weitere Gelegenheit.

Wer die Wiederholung einleitet, muss vor dem vierten Auftreten abweichen. Dauerschach hat Vorrang, danach ein einseitiger Angriff. Passen beide Spieler wiederholt auf der Stelle, muss derjenige abweichen, der zuerst gepasst hat.

Die Beispiele des Verbands zeigen Löwenschläge und Endspiele. [Wettkampfregeln des japanischen Chu-Shogi-Verbands](https://www.chushogi-renmei.com/kouza/rule2007.htm)


Internationale Figurengrafiken von CouchTomato87, für Little Golem gerastert. [Grafiken von Lishogi](https://github.com/WandererXII/lishogi/tree/268c10c7f11d64ad306090c397bb38319c8d8cd3/ui/%40build/pieces/assets/chushogi/intl) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

WinBoard bietet auch grafische Merkhilfen für Chu Shogi an. [Illustrierte Anleitung des HaChu-Autors](https://hgm.nubati.net/HaChu.html)

## Figurenübersicht

In allen Diagrammen ist **oben** die Vorwärtsrichtung. Das dunkle Feld ist das Ausgangsfeld. Ein **Punkt** kennzeichnet ein erreichbares Feld, ein **Pfeil** einen beliebig weiten Zug auf freier Linie und eine **Raute** einen Sprung über dazwischenstehende Figuren. Ein Zug auf einer Linie endet spätestens auf dem ersten besetzten Feld. Eine gegnerische Figur auf diesem Feld dürfen Sie schlagen.

Die Bilder entsprechen der Ansicht **Internationale Symbole**. Bei gleicher Zugweise werden sowohl die ursprüngliche als auch die beförderte Figur abgebildet. Eine beförderte Figur behält ihre Zugweise bis zum Ende. Nur eine ursprüngliche Figur kann befördert werden. Ein ursprünglicher Turm kann etwa zum Drachenkönig werden, ein bereits zum Turm beförderter Goldgeneral dagegen nicht.

### Läufer · 角 (B)

{{< shogi-move "bishop" "Läufer · 角 (B)" "bishop" "leopard_promoted" >}}
Beliebig weit diagonal.

Beförderung → **Drachenpferd**. Ausgangsfigur → Wilder Leopard.
{{< /shogi-move >}}

### Blinder Tiger · 虎 (BT)

{{< shogi-move "blindTiger" "Blinder Tiger · 虎 (BT)" "blindTiger" "" >}}
Ein Feld in jede Richtung außer gerade vorwärts.

Beförderung → **Fliegender Hirsch**.
{{< /shogi-move >}}

### Kupfergeneral · 銅 (C)

{{< shogi-move "copper" "Kupfergeneral · 銅 (C)" "copper" "" >}}
Ein Feld gerade oder diagonal vorwärts oder gerade rückwärts.

Beförderung → **Seitwärtszieher**.
{{< /shogi-move >}}

### Kronprinz · 太 (CP)

{{< shogi-move "crownPrince" "Kronprinz · 太 (CP)" "" "drunkElephant_promoted" >}}
Ein Feld in jede Richtung. Der Kronprinz ist eine zweite königliche Figur. Fällt der König oder der Prinz, kann die andere Figur weiterspielen.

Keine weitere Beförderung möglich. Ausgangsfigur → Betrunkener Elefant.
{{< /shogi-move >}}

### Drachenpferd · 馬 (DH)

{{< shogi-move "dragonHorse" "Drachenpferd · 馬 (DH)" "dragonHorse" "bishop_promoted" >}}
Beliebig weit diagonal. Zusätzlich ein Feld waagerecht oder senkrecht.

Beförderung → **Gehörnter Falke**. Ausgangsfigur → Läufer.
{{< /shogi-move >}}

### Drachenkönig · 龍 (DK)

{{< shogi-move "dragonKing" "Drachenkönig · 龍 (DK)" "dragonKing" "rook_promoted" >}}
Beliebig weit waagerecht oder senkrecht. Zusätzlich ein Feld diagonal.

Beförderung → **Aufsteigender Adler**. Ausgangsfigur → Turm.
{{< /shogi-move >}}

### Betrunkener Elefant · 象 (DE)

{{< shogi-move "drunkElephant" "Betrunkener Elefant · 象 (DE)" "drunkElephant" "goBetween_promoted" >}}
Ein Feld in jede Richtung außer gerade rückwärts.

Beförderung → **Kronprinz**. Ausgangsfigur → Vermittler.
{{< /shogi-move >}}

### Wilder Leopard · 豹 (FL)

{{< shogi-move "leopard" "Wilder Leopard · 豹 (FL)" "leopard" "" >}}
Ein Feld vorwärts, rückwärts oder diagonal.

Beförderung → **Läufer**.
{{< /shogi-move >}}

### Fliegender Ochse · 牛 (FO)

{{< shogi-move "flyingOx" "Fliegender Ochse · 牛 (FO)" "" "verticalMover_promoted" >}}
Beliebig weit senkrecht oder diagonal.

Keine weitere Beförderung möglich. Ausgangsfigur → Vertikalzieher.
{{< /shogi-move >}}

### Fliegender Hirsch · 鹿 (FS)

{{< shogi-move "flyingStag" "Fliegender Hirsch · 鹿 (FS)" "" "blindTiger_promoted" >}}
Beliebig weit senkrecht. Ein Feld seitwärts oder diagonal.

Keine weitere Beförderung möglich. Ausgangsfigur → Blinder Tiger.
{{< /shogi-move >}}

### Freier Eber · 猪 (FB)

{{< shogi-move "freeBoar" "Freier Eber · 猪 (FB)" "" "sideMover_promoted" >}}
Beliebig weit waagerecht oder diagonal.

Keine weitere Beförderung möglich. Ausgangsfigur → Seitwärtszieher.
{{< /shogi-move >}}

### Freier König (Dame) · 奔 (FK)

{{< shogi-move "queen" "Freier König (Dame) · 奔 (FK)" "queen" "phoenix_promoted" >}}
Beliebig weit waagerecht, senkrecht oder diagonal.

Keine weitere Beförderung möglich. Ausgangsfigur → Phönix.
{{< /shogi-move >}}

### Vermittler · 仲 (GB)

{{< shogi-move "goBetween" "Vermittler · 仲 (GB)" "goBetween" "" >}}
Ein Feld gerade vorwärts oder rückwärts.

Beförderung → **Betrunkener Elefant**.
{{< /shogi-move >}}

### Goldgeneral · 金 (G)

{{< shogi-move "gold" "Goldgeneral · 金 (G)" "gold" "pawn_promoted" >}}
Ein Feld gerade oder diagonal vorwärts, seitwärts oder gerade rückwärts.

Beförderung → **Turm**. Ausgangsfigur → Bauer.
{{< /shogi-move >}}

### Gehörnter Falke · 鷹 (HF)

{{< shogi-move "hornedFalcon" "Gehörnter Falke · 鷹 (HF)" "" "dragonHorse_promoted" >}}
Beliebig weit auf allen vier Diagonalen, seitwärts und gerade rückwärts. Gerade vorwärts ist ein Schritt oder ein Sprung um zwei Felder möglich. Nach einem Schlag auf dem Nachbarfeld darf der Falke ein Feld weiterziehen oder zurückkehren. Er darf auch das leere Feld vor sich betreten und zurückkehren, um zu passen.

Keine weitere Beförderung möglich. Ausgangsfigur → Drachenpferd.
{{< /shogi-move >}}

### König · 玉 (K)

{{< shogi-move "king" "König · 玉 (K)" "king" "" >}}
Ein Feld in jede Richtung. Dies ist eine königliche Figur.

Keine weitere Beförderung möglich.
{{< /shogi-move >}}

### Kirin · 麒 (Kr)

{{< shogi-move "kirin" "Kirin · 麒 (Kr)" "kirin" "" >}}
Ein Feld diagonal oder ein Sprung um genau zwei Felder waagerecht oder senkrecht über das Zwischenfeld hinweg.

Beförderung → **Löwe**.
{{< /shogi-move >}}

### Lanze · 香 (L)

{{< shogi-move "lance" "Lanze · 香 (L)" "lance" "" >}}
Beliebig weit gerade vorwärts.

Beförderung → **Weißes Pferd**.
{{< /shogi-move >}}

### Löwe · 獅 (Ln)

{{< shogi-move "lion" "Löwe · 獅 (Ln)" "lion" "kirin_promoted" >}}
Der Löwe erreicht jedes Feld innerhalb von zwei Königsschritten. Er kann direkt über ein besetztes Feld springen oder zwei Schritte mit Richtungswechsel machen. Er darf im ersten Schritt schlagen und im zweiten erneut schlagen oder zurückkehren.

Keine weitere Beförderung möglich. Ausgangsfigur → Kirin.
{{< /shogi-move >}}

### Bauer · 歩 (P)

{{< shogi-move "pawn" "Bauer · 歩 (P)" "pawn" "" >}}
Ein Feld gerade vorwärts. Schlägt in Zugrichtung.

Beförderung → **Goldgeneral**.
{{< /shogi-move >}}

### Phönix · 鳳 (Ph)

{{< shogi-move "phoenix" "Phönix · 鳳 (Ph)" "phoenix" "" >}}
Ein Feld waagerecht oder senkrecht oder ein diagonaler Sprung um zwei Felder über das Zwischenfeld hinweg.

Beförderung → **Freier König (Dame)**.
{{< /shogi-move >}}

### Umgekehrter Streitwagen · 反 (RC)

{{< shogi-move "reverseChariot" "Umgekehrter Streitwagen · 反 (RC)" "reverseChariot" "" >}}
Beliebig weit gerade vorwärts oder rückwärts.

Beförderung → **Wal**.
{{< /shogi-move >}}

### Turm · 飛 (R)

{{< shogi-move "rook" "Turm · 飛 (R)" "rook" "gold_promoted" >}}
Beliebig weit waagerecht oder senkrecht.

Beförderung → **Drachenkönig**. Ausgangsfigur → Goldgeneral.
{{< /shogi-move >}}

### Seitwärtszieher · 横 (SM)

{{< shogi-move "sideMover" "Seitwärtszieher · 横 (SM)" "sideMover" "copper_promoted" >}}
Beliebig weit seitwärts oder ein Feld gerade vorwärts oder rückwärts.

Beförderung → **Freier Eber**. Ausgangsfigur → Kupfergeneral.
{{< /shogi-move >}}

### Silbergeneral · 銀 (S)

{{< shogi-move "silver" "Silbergeneral · 銀 (S)" "silver" "" >}}
Ein Feld gerade vorwärts oder in eine der vier diagonalen Richtungen.

Beförderung → **Vertikalzieher**.
{{< /shogi-move >}}

### Aufsteigender Adler · 鷲 (SE)

{{< shogi-move "soaringEagle" "Aufsteigender Adler · 鷲 (SE)" "" "dragonKing_promoted" >}}
Beliebig weit waagerecht, senkrecht oder diagonal rückwärts. Diagonal vorwärts darf der Adler einen Schritt ziehen, zwei Felder springen oder auf dem Nachbarfeld schlagen und auf derselben Diagonalen weiterziehen oder zurückkehren. Ein Schritt diagonal vorwärts auf ein leeres Feld und zurück gilt als Passen.

Keine weitere Beförderung möglich. Ausgangsfigur → Drachenkönig.
{{< /shogi-move >}}

### Vertikalzieher · 竪 (VM)

{{< shogi-move "verticalMover" "Vertikalzieher · 竪 (VM)" "verticalMover" "silver_promoted" >}}
Beliebig weit senkrecht oder ein Feld zur Seite.

Beförderung → **Fliegender Ochse**. Ausgangsfigur → Silbergeneral.
{{< /shogi-move >}}

### Wal · 鯨 (W)

{{< shogi-move "whale" "Wal · 鯨 (W)" "" "reverseChariot_promoted" >}}
Beliebig weit senkrecht oder diagonal rückwärts.

Keine weitere Beförderung möglich. Ausgangsfigur → Umgekehrter Streitwagen.
{{< /shogi-move >}}

### Weißes Pferd · 駒 (WH)

{{< shogi-move "whiteHorse" "Weißes Pferd · 駒 (WH)" "" "lance_promoted" >}}
Beliebig weit senkrecht oder diagonal vorwärts.

Keine weitere Beförderung möglich. Ausgangsfigur → Lanze.
{{< /shogi-move >}}
