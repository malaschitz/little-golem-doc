---
title: "Gomoku"
date: 2021-07-26
weight: 160
description: "Klasická hra ze starověké Číny"
---
Gomoku, také nazývaný Pět v řadě, je abstraktní strategická desková hra. To se tradičně hraje s Go kousky (černé a bílé kameny) na Go palubě. Protože kusy jsou obvykle nejsou přesunuty nebo odstraněny z desky, gomoku může být také hrál jako papír-a-pencil hru. Hra je známá v několika zemích pod různými názvy.

![Gomoku v aplikaci Little Golem](/games/gmk-app.png)

## Pravidla

Hráči střídavě otáčejí umístěním kamene své barvy na prázdné křižovatce. Černá hraje první. Vítězem je první hráč, který tvoří nepřerušený řetězec pěti kamenů horizontálně, vertikálně nebo diagonálně. 

## Varianty

### Gomoku

- Hrajeme na desce 19x19.
- První černý kámen je vždy uprostřed.
- Černý druhý kámen musí být mimo vyznačenou oblast zobrazenou v
  aplikace.
- Vítězí řada pěti nebo více kamenů.
- Pokud hra dosáhne 150 tahů bez vítěze, Little Golem prohlašuje remízu.

![](/games/gmk01.png)

### Gomoku Pro

- Hra se hraje na desce 15x15.
- První hráč se otevře umístěním 1, 2, 3, 4 nebo 5 kamenů.
- Kameny v této otvírací alternativní barvy, počínaje černou.
- Druhý hráč může přijmout barvy nebo hrát `swap`.
- Po otevření a volitelné výměně, hráči umístit jeden kámen na otočku.
- Vítězí řada pěti nebo více kamenů.
- Neexistuje žádný tah. Pokud hráč se pohybovat nemůže již žádné pět v řadě
  kdekoliv na tabuli, ten hráč prohraje.

![](/games/gmk02.png)

### Gomoku Pro 9x9

Gomoku Pro 9x9 používá stejná Pro pravidla na desce 9x9. Na obrázku černá je vítěz.

![](/games/gmk03.png)

### Nahrané hry Renju

Prohlížeč replay také podporuje Renju na 15×15 desce s Taraguchi-10 otevření. Černá vyhraje s přesně pěti a má omezení na přetáčení, dvojité čtyřky a dvojité trojky. Bílá vyhrává s pěti nebo více. Tento formát je k dispozici pouze pro REPLAY.

## Odkazy

[Wikipedie](https://en.wikipedia.org/wiki/Gomoku#Tournament_Opening_Rules)
