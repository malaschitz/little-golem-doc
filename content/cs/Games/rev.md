---
title: "Reversi"
date: 2026-07-08
weight: 280
description: "Strategická hra s otáčením kamenů na deskách různých velikostí."
---

Reversi je strategická hra pro dva hráče s černými a bílými kameny. Začíná černý.

## Pravidla

Na začátku partie leží uprostřed čtvercové desky čtyři kameny. Dva černé jsou na jedné úhlopříčce a dva bílé na druhé.

V každém tahu položte na volné pole jeden kámen své barvy. Novým kamenem musíte uzavřít alespoň jednu souvislou řadu soupeřových kamenů. Řada je uzavřená, pokud mezi nově položeným kamenem a jiným vaším kamenem leží vodorovně, svisle nebo šikmo jeden či více soupeřových kamenů bez mezer.

Všechny takto uzavřené soupeřovy kameny otočte na svou barvu.

Pokud nemáte žádný přípustný tah, musíte tah vynechat. V ostatních případech tah vynechat nesmíte. Jakmile nemůže táhnout ani jeden hráč, hra končí.

Vyhrává ten, kdo má na desce více kamenů. Při shodném počtu kamenů končí partie remízou.

## Varianty na Little Golemu

| Varianta | Hrací deska |
| --- | --- |
| Velikost 6 × 6 | 6 × 6 |
| Velikost 8 × 8 | 8 × 8 |
| Velikost 10 × 10 | 10 × 10 |
| Velikost 12 × 12 | 12 × 12 |

U všech čtyř velikostí můžete zvolit také variantu **Roh** (v každém rohu chybí jedno pole) nebo **Diamant** (v každém rohu chybějí tři pole). U standardní varianty 8 × 8 si můžete místo toho vybrat plnou desku o rozměrech 14 × 14, 16 × 16, 18 × 18 nebo 20 × 20.

### Antireversi

U velikosti 8 × 8 zvolte **Antireversi**. Stále platí, že musíte táhnout, kdykoli můžete, a otočit všechny uzavřené kameny. Vyhrává však ten, kdo má na konci **méně kamenů**. Při shodě končí partie remízou. Tato varianta má vlastní rating.

### HexReversi

![Úvodní pozice v HexReversi se světle zeleně vyznačenými možnými tahy](/games/hexreversi.png)

Šest kamenů obklopuje otvor uprostřed desky a další dva leží vně tohoto kruhu. Podél každé strany desky je šest polí. Soupeřovy kameny můžete uzavírat v kterémkoli ze šesti přímých směrů. Otvor řadu přerušuje, takže přes něj kameny uzavřít nelze. Tah se vynechává podle běžných pravidel a vítězí hráč s větším počtem kamenů.

## Odkazy

- [Othello na BoardGameGeeku](https://boardgamegeek.com/boardgame/2389/othello)
- [Reversi na Wikipedii](https://en.wikipedia.org/wiki/Reversi)
