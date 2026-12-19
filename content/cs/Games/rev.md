---
title: "Reversi"
date: 2026-07-08
weight: 280
description: "Disk-flipping strategie hra hrála na několika deskových velikostí."
---

Reversi je dvouhráč strategická hra hraná s černými a bílými disky.
Černé pohyby první.

## Pravidla

Na hrací desce hra začíná se čtyřmi disky uprostřed desky: dvě černé a dvě bílé na protilehlé diagonály.

Na každém zatáčce hráč umístí jeden disk své barvy na prázdném náměstí. Pohyb musí obletovat alespoň jednu přímou čáru soupeře disky. Řádka je přetažena, když nově umístěný disk a další disk pohybující se barvy uzavřít jeden nebo více soupeře disky horizontálně, vertikálně, nebo diagonálně.

Všechny obklíčené soupeře disky jsou přesměrovány do barvy pohybujícího se hráče.

Pokud hráč nemá žádný legální tah, projdou. Passing je legální pouze tehdy, když není k dispozici žádný pohyb. Hra končí, když ani jeden hráč nemá legální tah.

Hráč s více disky na desce vyhrává. Pokud oba hráči mají stejný počet disků, hra je losování.

## Varianty na Little Golem

| Varianta | Hrací deska |
| --- | --- |
| Velikost 6x6 | 6x6 |
| Velikost 8x8 | 8x8 |
| Velikost 10x10 | 10x10 |
| Velikost 12x12 | 12x12 |

Každá z těchto čtyř velikostí také nabízí **Roh** (jeden nehratelný čtverec v každém rohu) a **Diamant** (tři nehratelné čtverce na každém rohu). Ze standardní varianty 8×8 můžete místo toho vybrat plnou 14×14, 16×16, 18×18 nebo 20×20 desku.

### Antireversi

Vybrat **Antireversi** pod 8×8. Stále musíte hrát, pokud můžete a přehodit každý disk, který uzavřete. Hráč s **méně disků** na konci vyhrává. Rovné počty jsou losování. Tato varianta má své vlastní hodnocení.

### HexReversi

![HexReversi otevření s právními pohyby zvýrazněny v světle zelené](/games/hexreversi.png)

Šest disků obklopuje středovou díru a dva další sedět za tímto kroužkem. Deska má šest buněk podél každého okraje. Podívejte se na záběry podél některého ze šesti přímých směrů. Díra přeruší linii, takže nemůžete zachytit přes něj. Obvyklé pravidlo průchodu platí a větší počet disků vyhrává.

## Odkazy

- [Othello na paluběGameGeek](https://boardgamegeek.com/boardgame/2389/othello)

- [Reversi na Wikipedii](https://en.wikipedia.org/wiki/Reversi)
