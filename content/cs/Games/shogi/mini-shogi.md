---
title: "Mini Shogi."
weight: 25
description: "5 × 5 desk. Propagační zóna pokrývá nejvzdálenější hodnost."
---

Každý hráč začíná jedním králem, zlatem, stříbrem, biskupem, věží a pěšákem.

Sente se pohybuje první. Každá otočka, přesunout jeden kousek z ruky na prázdné náměstí. Šachmat vítězí. Váš tah musí opustit svého krále v bezpečí. Chycení povýšený kus vrátí do své původní podobě ve vaší ruce.

Výchozí pravidla Little Golem kreslí čtyřnásobné opakování. S pravidlem opakování soutěže, hráč, který dal kontrolu na každé otočení opakované sekvence prohrává. Jinak druhý hráč (gote) vyhraje čtyřnásobné opakování.

## Kapky a propagace

Zastavárna kapka je nelegální na poslední hodnosti, na soubor obsahující jeden z vašich nevyprovokovaných pěšců, nebo pokud kapka dává okamžité checkmate. Kousek může podporovat, když jeho pohyb začíná nebo končí v propagační zóně (nejvzdálenější hodnost). Kapka umístí nepovzbuzený kus.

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

### Tokin · ∞ (+P)

{{< shogi-move "gold" "Tokin · と (+P)" >}}
Kroky jeden čtverec rovně vpřed, diagonálně dopředu, bokem nebo přímo dozadu.

Při zachycení se vrací soupeři ruku jako **pěšák**.
{{< /shogi-move >}}

## Další informace

[Pozadí a příklady na Wikipedii](https://en.wikipedia.org/wiki/Minishogi)
