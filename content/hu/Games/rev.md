---
title: Reversi
date: 2026-07-08
weight: 280
description: Fogd közre és fordítsd át az ellenfél korongjait.
---

## Szabályok

6×6 · 8×8 · 10×10 · 12×12

A fenti méretű négyzetes tábla négy középső mezőjén két fekete és két fehér korong áll, az azonos színűek átlósan helyezkednek el. Fekete kezd. A végén legyen több korongod az ellenfelednél.

A Corner változatban a négy sarokmező hiányzik. A Diamond változatban minden sarok és két szélső szomszédja hiányzik. Hiányzó mezőre nem tehetsz és rajta át nem fordíthatsz. Csak a táblán lévő korongok számítanak.

A szokásos tábla 8 × 8-as. A nagyobb 14 × 14-es, 16 × 16-os, 18 × 18-as és 20 × 20-as táblák középső felállása azonos.

Tegyél korongot üres mezőre. A nyolc irány közül legalább egyben egy vagy több ellenséges korong álljon közvetlenül mellette, majd hézag nélkül egy saját. Minden így közrezárt sort fordíts meg az első saját korongig. A megfordítottak ebben a körben már nem váltanak ki további fordítást.

Felváltva lépjetek. Ha lehet rakni, kötelező. Különben passzolj (Pass), és újra az ellenfél jön. Ha egyikőtök sem tud lépni, üres mezők esetén is számoljátok meg a korongokat. Azonos szám döntetlen.

### Antireversi

A külön jelölt 8 × 8-as Antireversiben a lépések és kötelező fordítások azonosak. Kevesebb koronggal nyersz, egyenlőségnél döntetlen.

### HexReversi

![HexReversi kezdőállás, világoszölddel a szabályos lépések](/games/hexreversi.png)

A hatszög minden oldalán hat mező van. Középen lyuk van. Fekete kezd. A végén legyen több saját színű korongod.

Mindketten négy koronggal kezdtek. Hat váltakozó színű korong veszi körül a lyukat. Két további korong egymással szemben egy lépéssel kijjebb áll, ahogy az ábra mutatja. Csak az újonnan lerakott korong indít átfordítást.

Tegyél le egy korongot úgy, hogy közte és egy saját között legalább egy ellenséges korong legyen. Fordíts át minden közrefogott sort mind a hat irányban. Egy rés vagy a középső lyuk megszakítja a sort.

Csak lépés híján passzolj. Ha egyik fél sem léphet, számoljátok meg a korongokat. Egyenlőségnél döntetlen.

## Hivatkozások

[Othello · BoardGameGeek](https://boardgamegeek.com/boardgame/2389/othello) · [Wikipédia](https://en.wikipedia.org/wiki/Reversi)
