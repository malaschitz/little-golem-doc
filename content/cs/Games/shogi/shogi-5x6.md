---
title: "Shogi 5×6"
weight: 40
description: "5 × 6 desk. Propagační zóna pokrývá nejdál dvě řady."
---

Každý hráč začíná jedním králem, dvěma zlatými, dvěma stříbrnými a třemi pěšáky na tabuli.

Sente se pohybuje první. Každá zatáčka, přesunout jeden kus nebo kapka jeden z ruky na prázdné náměstí. Šachmat vyhrává. Váš tah musí opustit svého krále v bezpečí. Little Golem kreslí hru na čtyřnásobné opakování. Chycení povýšený kus vrátí do své původní podobě ve vaší ruce.

## Kapky a propagace

Pěšák kapka je nelegální na poslední hodnosti, na souboru obsahující jeden z vašich nepovzbuzených pěšců, nebo v případě, že pokles dává okamžité checkmate. Kousek může podporovat, když jeho pohyb začíná nebo končí v propagační zóně (nejdále dvě řady). Kapka umístí nepropagovaný kus.

## Průvodce kusem

Kupředu je **nahoru** Temná dlaždice je počáteční čtverec. **tečka** označuje dosažitelný náměstí, **šipka** znamená jakoukoli vzdálenost na jasné čáře a **diamant** značky skok přes zásahové kusy. Snímky zastavit na prvním obsazeném náměstí. Můžete zachytit protichůdný kus tam.

### King · (K)

{{< shogi-move "king" "Král · 王 (K)" >}}
Kroky jeden čtverec v každém směru. Je to královský kus.

Nepropaguje.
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
