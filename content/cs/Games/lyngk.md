---
title: "Lyngk"
date: 2026-07-08
weight: 200
description: "GIFF projekt stohování hry s barevnými nároky."
---

LYNGK je dvou hráč abstraktní strategie hra od Kris Burm. Little Golem hraje `Stack6` varianta.

## Rozestavení

Tabule je naplněna náhodným mixem barevných kamenů. Barvy jsou bílé, černé, červené, modré, zelené a šedé. Šedá je neutrální a nelze tvrdit,.

White se pohybuje jako první.

## Barevné tvrzení

Během hry, každý hráč může nárokovat až dvě ne-šedé barvy. Barva může být nárokována pouze jedním hráčem.

Barevné tvrzení je provedeno spolu s pohybem nebo průchodem. Jakmile si nárokujete barvu, stohy topped podle této barvy jsou vaše.

## Pohyb

Na otočku, přesunout jeden stoh v přímé linii podél deskové linie na první obsazený stack v tomto směru. Prázdné prostory mohou být překračovány; obsazené stohy nemusí být skákat.

Můžete se pohybovat:

- stoh navrch jedné z vašich barev.
- stoh zakončený nevyzývanou nešedou barvou

Pohybující se stoh je umístěn na vrcholu cílového stacku.

Kombinovaný stack nemusí obsahovat stejnou ne-šedou barvu dvakrát. Šedé kameny mohou opakovat. Na Little Golem, stoh může obsahovat maximálně šest kamenů.

Je-li pohybující se stack je neutrální, nemusí být přesunut na vyšší stack.

Průchod je povolen pouze tehdy, není-li k dispozici žádný legální pohyb.

## Vítězství a bodování

V roce `Stack6`, hráč vyhraje okamžitě vytvořením stohu šesti kamenů navrch jednou ze svých barev.

Jakmile čtyři barvy byly uplatněny a ani jeden hráč nemá legální tah, hra je skórována stohy topped podle požadovaných barev. Taller stacks jsou cennější:

| Výška | Body |
| --- | --- |
| 1 | 1 |
| 2 | 10 |
| 3 | 100 |
| 4 | 1000 |
| 5 | 10000 |

Vyšší skóre vyhrává. Rovné skóre jsou losování.

## Varianta na Little Golem

Podpora malého Golema `Stack6`.

## Odkazy

- [Board Game Geek](https://boardgamegeek.com/boardgame/217083/lyngk)
