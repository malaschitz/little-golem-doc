---
title: "Shogi 5×6+"
weight: 41
description: "Deska 5×6. Zónu povýšení tvoří dvě nejvzdálenější řady."
---

Každý hráč má na začátku na desce krále, dva zlaté generály, dva stříbrné generály a tři pěšce. V ruce má navíc už od začátku kopí a jezdce.

První tah má hráč označovaný jako sente. V každém tahu buď přesuňte jednu figuru na desce, nebo nasaďte jednu figuru z ruky na volné pole. Vyhráváte, když dáte soupeřovu králi mat. Váš vlastní král musí být po tahu v bezpečí. Když seberete povýšenou figuru, dostanete ji do ruky v původní podobě. Na Little Golemu končí partie při čtvrtém výskytu stejné pozice remízou.

## Nasazování a povyšování

Pěšce nesmíte nasadit na poslední řadu ani do sloupce, ve kterém už máte nepovýšeného pěšce. Nasazením pěšce také nesmíte dát okamžitý mat. Kopí nesmíte nasadit na poslední řadu a jezdce na žádnou z posledních dvou řad. Figuru můžete povýšit, pokud její tah začíná nebo končí v zóně povýšení. Tu tvoří dvě nejvzdálenější řady. Figuru z ruky nasazujete vždy nepovýšenou.

## Přehled figur

Na všech diagramech znamená pohyb **nahoru** tah vpřed. Tmavé pole je výchozí. **Tečka** označuje pole, na které lze táhnout, **šipka** pohyb na libovolnou vzdálenost po volné linii a **kosočtverec** skok přes mezilehlé figury. Při pohybu po přímce se figura musí zastavit nejpozději na prvním obsazeném poli. Stojí-li na něm soupeřova figura, můžete ji sebrat.

### Král · 王 (K)

{{< shogi-move "king" "Král · 王 (K)" >}}
Táhne o jedno pole kterýmkoli směrem. Je to královská figura.

Nepovyšuje se.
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

### Kopí · 香 (L)

{{< shogi-move "lance" "Kopí · 香 (L)" >}}
Táhne o libovolný počet polí přímo vpřed.

Po povýšení se pohybuje jako zlatý generál (viz **povýšené kopí**). Na poslední řadě je povýšení povinné.
{{< /shogi-move >}}

### Jezdec · 桂 (N)

{{< shogi-move "knight" "Jezdec · 桂 (N)" >}}
Skáče o dvě pole vpřed a jedno do strany. Smí přeskakovat obsazená pole.

Po povýšení se pohybuje jako zlatý generál (viz **povýšený jezdec**). Na obou posledních řadách je povýšení povinné.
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

### Povýšené kopí · 杏 (+L)

{{< shogi-move "gold" "Povýšené kopí · 杏 (+L)" >}}
Táhne o jedno pole přímo vpřed, šikmo vpřed, do strany nebo přímo vzad.

Když ho soupeř sebere, dostane do ruky **kopí**.
{{< /shogi-move >}}

### Povýšený jezdec · 圭 (+N)

{{< shogi-move "gold" "Povýšený jezdec · 圭 (+N)" >}}
Táhne o jedno pole přímo vpřed, šikmo vpřed, do strany nebo přímo vzad.

Když ho soupeř sebere, dostane do ruky **jezdce**.
{{< /shogi-move >}}
