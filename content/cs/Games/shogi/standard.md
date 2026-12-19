---
title: "Standardní Shogi"
weight: 50
description: "9 × 9 deska. Propagační zóna pokrývá nejdál tři řady."
---

Každý hráč začíná králem, věží, biskupem, dvěma zlatými, dvěma stříbrnými, dvěma rytíři, dvěma kopími a devíti pěšáky.

Sente se pohybuje první. Každá otočka, přesunout jeden kousek z ruky na prázdné náměstí. Šachmat vítězí. Váš tah musí opustit svého krále v bezpečí. Chycení povýšený kus vrátí do své původní podobě ve vaší ruce.

Výchozí Little Golem pravidla kreslí čtyřnásobné opakování. S pravidlem opakování soutěže, hráč, který dal kontrolu na každé otočení opakované sekvence prohrává; obyčejné čtyřnásobné opakování je losování.

## Kapky a propagace

Pěšák kapka je nelegální v poslední hodnosti, na souboru obsahující jeden z vašich nepovznesených pěšců, nebo pokud pokles dává okamžité checkmate. Lance nemůže spadnout na poslední hodnost, a rytíř nemůže klesnout na poslední dva. Kousek může podporovat, když jeho pohyb začíná nebo končí v propagační zóně (nejvzdálenější tři řady). Kapka umístí nepovzbuzený kus.

## Průvodce kusem

Kupředu je **nahoru** Temná dlaždice je počáteční čtverec. **tečka** označuje dosažitelný náměstí, **šipka** znamená jakoukoli vzdálenost na jasné čáře a **diamant** značky skok přes zásahové kusy. Snímky zastavit na prvním obsazeném náměstí. Můžete zachytit protichůdný kus tam.

### King · (K)

{{< shogi-move "king" "Král · 王 (K)" >}}
Kroky jeden čtverec v každém směru. Je to královský kus.

Nepropaguje.
{{< /shogi-move >}}

### Věž · Věž (R)

{{< shogi-move "rook" "Věž · 飛 (R)" >}}
Snímky jakékoliv vzdálenosti podél hodnosti nebo souboru.

Podporuje **Dračí král**.
{{< /shogi-move >}}

### Biskup · B)

{{< shogi-move "bishop" "Střelec · 角 (B)" >}}
Snímá jakoukoli vzdálenost podél diagonály.

Podporuje **Dračí kůň**.
{{< /shogi-move >}}

### Zlato obecné · ‹ (G)

{{< shogi-move "gold" "Zlatý generál · 金 (G)" >}}
Kroky jeden čtverec rovně vpřed, diagonálně dopředu, bokem nebo přímo dozadu.

Nepropaguje.
{{< /shogi-move >}}

### Stříbrný obecný · chlorethyl (S)

{{< shogi-move "silver" "Stříbrný generál · 銀 (S)" >}}
Kroky jeden čtverec rovně dopředu nebo podél jakékoli diagonální.

Podporuje **Podporované stříbro**.
{{< /shogi-move >}}

### Rytíř · (N)

{{< shogi-move "knight" "Jezdec · 桂 (N)" >}}
Skáče dva čtverce dopředu a jeden bokem. To může skočit přes obsazené čtverce.

Podporuje **Povýšený rytíř**. Propagace je povinná na jedné z posledních dvou řad.
{{< /shogi-move >}}

### Lance · L (L)

{{< shogi-move "lance" "Lance · 香 (L)" >}}
Snímky jakékoliv vzdálenosti rovně vpřed.

Podporuje **Podporované kopí**. Propagace je povinná na poslední pozici.
{{< /shogi-move >}}

### Pěšec · ? ? (P)

{{< shogi-move "pawn" "Pěšec · 歩 (P)" >}}
Kroky jedna čtverec rovně vpřed. Zachycuje stejně jako se pohybuje.

Podporuje **Tokin**. Propagace je povinná na poslední pozici.
{{< /shogi-move >}}

### Dračí král · (+R)

{{< shogi-move "dragonKing" "Dračí král · 龍 (+R)" >}}
Snímky podél hodnosti nebo souboru. Může také krok jeden čtverec diagonálně.

Při zachycení se vrací soupeři ruku jako **věž**.
{{< /shogi-move >}}

### Dračí kůň (+B)

{{< shogi-move "dragonHorse" "Dračí kůň · 馬 (+B)" >}}
Klouže podél jakékoli diagonální. Může také krok jeden čtverec horizontálně nebo vertikálně.

Při zachycení se vrací soupeři ruku jako **biskup**.
{{< /shogi-move >}}

### Podporováno stříbro · xxxx (+S)

{{< shogi-move "gold" "Podporované stříbro · 全 (+S)" >}}
Kroky jeden čtverec rovně vpřed, diagonálně dopředu, bokem nebo přímo dozadu.

Při zachycení se vrací soupeři ruku jako **Stříbro obecné**.
{{< /shogi-move >}}

### Povýšený rytíř ·  díry (+N)

{{< shogi-move "gold" "Povýšený rytíř · 圭 (+N)" >}}
Kroky jeden čtverec rovně vpřed, diagonálně dopředu, bokem nebo přímo dozadu.

Při zachycení se vrací soupeři ruku jako **rytíř**.
{{< /shogi-move >}}

### Podporované kopí

{{< shogi-move "gold" "Podporované kopí · 杏 (+L)" >}}
Kroky jeden čtverec rovně vpřed, diagonálně dopředu, bokem nebo přímo dozadu.

Při zachycení se vrací soupeři ruku jako **kopí**.
{{< /shogi-move >}}

### Tokin · ∞ (+P)

{{< shogi-move "gold" "Tokin · と (+P)" >}}
Kroky jeden čtverec rovně vpřed, diagonálně dopředu, bokem nebo přímo dozadu.

Při zachycení se vrací soupeři ruku jako **pěšák**.
{{< /shogi-move >}}

## Další informace

[Pozadí a příklady na Wikipedii](https://en.wikipedia.org/wiki/Shogi)
