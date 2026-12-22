---
title: "Gomoku"
date: 2021-07-26
weight: 160
description: "Klasická hra ze starověké Číny."
---

Gomoku, známé také jako pět v řadě nebo piškvorky, je abstraktní strategická desková hra. Tradičně se hraje na desce pro go s černými a bílými kameny. Položené kameny se obvykle nepřesouvají ani neodstraňují, takže si můžete zahrát i s tužkou a papírem. V různých zemích je hra známá pod různými názvy.

![Gomoku v aplikaci Little Golem](/games/gmk-app.png)

## Pravidla

Začíná černý. Hráči se střídají a v každém tahu položí kámen své barvy na volný průsečík. Vítězí ten, kdo jako první vytvoří souvislou řadu pěti vlastních kamenů vodorovně, svisle nebo šikmo.

## Varianty

### Gomoku

- Hraje se na desce 19×19.
- První černý kámen se vždy pokládá doprostřed desky.
- Druhý černý kámen musí ležet mimo zakázanou oblast vyznačenou v aplikaci.
- K vítězství stačí řada pěti nebo více kamenů.
- Pokud ani po 150 tazích nikdo nezvítězí, Little Golem vyhlásí remízu.

![](/games/gmk01.png)

### Gomoku Pro

- Hraje se na desce 15×15.
- První hráč při zahájení položí podle své volby 1, 2, 3, 4 nebo 5 kamenů.
- Začne černým kamenem a barvy střídá.
- Druhý hráč může přidělené barvy přijmout nebo je vyměnit tahem `swap`.
- Po zahájení a případné výměně barev pokládají hráči v každém tahu jeden kámen.
- Vítězí ten, kdo vytvoří řadu pěti nebo více kamenů.
- Remíza není možná. Pokud už hráč na tahu nemůže nikde na desce vytvořit řadu pěti kamenů, prohrává.

![](/games/gmk02.png)

### Gomoku Pro 9×9

Platí stejná pravidla jako v Gomoku Pro, hraje se však na desce 9×9. Na obrázku zvítězil černý.

![](/games/gmk03.png)

### Záznamy partií Renju

V prohlížeči partií si můžete přehrát také Renju na desce 15×15 se zahájením Taraguchi-10. Černý vítězí řadou přesně pěti kamenů a vztahují se na něj omezení pro delší řady, dvojité čtyřky a dvojité trojky. Bílému stačí k výhře pět nebo více kamenů v řadě. Tato varianta je k dispozici pouze pro přehrávání záznamů.

## Odkazy

[Wikipedie](https://en.wikipedia.org/wiki/Gomoku#Tournament_Opening_Rules)
