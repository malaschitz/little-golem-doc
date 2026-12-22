---
title: "Mini Shogi"
weight: 25
description: "Deska 5×5. Zónu povýšení tvoří nejvzdálenější řada."
---

Každý hráč začíná s králem, zlatým generálem, stříbrným generálem, střelcem, věží a pěšcem.

První tah má hráč označovaný jako sente. V každém tahu buď přesuňte jednu figuru na desce, nebo nasaďte jednu figuru z ruky na volné pole. Vyhráváte, když dáte soupeřovu králi mat. Váš vlastní král musí být po tahu v bezpečí. Když seberete povýšenou figuru, dostanete ji do ruky v původní podobě.

Podle výchozích pravidel na Little Golemu končí partie při čtvrtém výskytu stejné pozice remízou. Podle soutěžních pravidel pro opakování pozice prohrává hráč, který při každém svém tahu v opakované posloupnosti dával šach. V ostatních případech při čtvrtém výskytu stejné pozice vítězí druhý hráč (gote).

## Nasazování a povyšování

Pěšce nesmíte nasadit na poslední řadu ani do sloupce, ve kterém už máte nepovýšeného pěšce. Nasazením pěšce také nesmíte dát okamžitý mat. Figuru můžete povýšit, pokud její tah začíná nebo končí v zóně povýšení. Tu tvoří nejvzdálenější řada. Figuru z ruky nasazujete vždy nepovýšenou.

## Přehled figur

Na všech diagramech znamená pohyb **nahoru** tah vpřed. Tmavé pole je výchozí. **Tečka** označuje pole, na které lze táhnout, **šipka** pohyb na libovolnou vzdálenost po volné linii a **kosočtverec** skok přes mezilehlé figury. Při pohybu po přímce se figura musí zastavit nejpozději na prvním obsazeném poli. Stojí-li na něm soupeřova figura, můžete ji sebrat.

### Král · 王 (K)

{{< shogi-move "king" "Král · 王 (K)" >}}
Táhne o jedno pole kterýmkoli směrem. Je to královská figura.

Nepovyšuje se.
{{< /shogi-move >}}

### Věž · 飛 (R)

{{< shogi-move "rook" "Věž · 飛 (R)" >}}
Táhne o libovolný počet polí po řadě nebo sloupci.

Povyšuje se na **dračího krále**.
{{< /shogi-move >}}

### Střelec · 角 (B)

{{< shogi-move "bishop" "Střelec · 角 (B)" >}}
Táhne o libovolný počet polí po úhlopříčce.

Povyšuje se na **dračího koně**.
{{< /shogi-move >}}

### Zlatý generál · 金 (G)

{{< shogi-move "gold" "Zlatý generál · 金 (G)" >}}
Táhne o jedno pole přímo vpřed, šikmo vpřed, do strany nebo přímo vzad.

Nepovyšuje se.
{{< /shogi-move >}}

### Stříbrný generál · 銀 (S)

{{< shogi-move "silver" "Stříbrný generál · 銀 (S)" >}}
Táhne o jedno pole přímo vpřed nebo kterýmkoli směrem po úhlopříčce.

Po povýšení se pohybuje jako zlatý generál (viz **povýšený stříbrný generál**).
{{< /shogi-move >}}

### Pěšec · 歩 (P)

{{< shogi-move "pawn" "Pěšec · 歩 (P)" >}}
Táhne o jedno pole přímo vpřed. Stejným způsobem i bere.

Povyšuje se na **tokina**. Na poslední řadě je povýšení povinné.
{{< /shogi-move >}}

### Dračí král · 龍 (+R)

{{< shogi-move "dragonKing" "Dračí král · 龍 (+R)" >}}
Táhne o libovolný počet polí po řadě nebo sloupci. Může také táhnout o jedno pole šikmo.

Když ho soupeř sebere, dostane do ruky **věž**.
{{< /shogi-move >}}

### Dračí kůň · 馬 (+B)

{{< shogi-move "dragonHorse" "Dračí kůň · 馬 (+B)" >}}
Táhne o libovolný počet polí po úhlopříčce. Může také táhnout o jedno pole vodorovně nebo svisle.

Když ho soupeř sebere, dostane do ruky **střelce**.
{{< /shogi-move >}}

### Povýšený stříbrný generál · 全 (+S)

{{< shogi-move "gold" "Povýšený stříbrný generál · 全 (+S)" >}}
Táhne o jedno pole přímo vpřed, šikmo vpřed, do strany nebo přímo vzad.

Když ho soupeř sebere, dostane do ruky **stříbrného generála**.
{{< /shogi-move >}}

### Tokin · と (+P)

{{< shogi-move "gold" "Tokin · と (+P)" >}}
Táhne o jedno pole přímo vpřed, šikmo vpřed, do strany nebo přímo vzad.

Když ho soupeř sebere, dostane do ruky **pěšce**.
{{< /shogi-move >}}

## Další čtení

[Informace o hře a příklady na Wikipedii](https://en.wikipedia.org/wiki/Minishogi)
