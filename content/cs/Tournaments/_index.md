---
title: "Turnaje"
linkTitle: "Turnaje"
weight: 8
description: "Popis turnaje"
lastmod: 2026-11-05
---

Little Golem běží turnaje pro každou hru:

* Mistrovství světa
* [Liga rychlosti](speed-league/) (přichází)
* Žebříček
* Uživatelské turnaje

Hráči mohou také použít Čekárna pro hodnocené příležitostné hry.

Viz [časové kontroly a dovolená](/cs/time/). Speed League používá své vlastní rychlejší hodiny.

## Mistrovství světa

Mistrovství je hlavní typ turnaje na LG.
Hráči jsou rozděleni do skupin v každé lize.
V první lize je jen jedna skupina.
Ve druhé lize jsou dvě skupiny.
Ve třetí lize jsou čtyři skupiny, a tak dále.
Mistrovství se hraje jako dvojitý round-robin.

Vítězem první ligy je šampion.

• **Top 2** hráči v každé skupině postupují do další vyšší ligy. 
Hráči končí tak nízko jako **pátý** zůstat ve své současné lize.

Nový šampionát začíná pro každou variantu dvakrát ročně. [kalendář](calendar/) uvádí počáteční data pro každou variantu.


## Liga rychlosti

Speed League je nadcházející opakující se soutěž pro hráče, kteří dávají přednost častější tahy. Plánovaný formát je pět hráčů skupin, se dvěma hrami proti každému soupeři, pomocí **72 hodiny + 24 hodin na otočku, limitováno 72 hodin**. **Žádná dovolená:** dovolená není prodloužení těchto hodin.
Cílem prvního startu je **15 listopad 2026**.
Viz [Liga rychlosti](speed-league/) pro návrh a podrobnosti, které mají být ještě oznámeny.

## Žebříček 

Každá hra má probíhající žebříček turnaj.
Hráči jsou zařazeni do seznamu.
Hráči mohou vyzvat soupeře až do CEIL(SQRT(pozice))) místa nad nimi.
Příklad:

| Poloha | CEIL(SQRT(pozice))) | Může to být výzva |
|----------|----------------------|---------------|
|    1     |          -           |       -       |
|    2     |          2           |       1       |
|    3     |          2           |      1-2      |
|    4     |          2           |      2-3      |
|    5     |          3           |      2-4      |
|    6     |          3           |      3-5      |
|    7     |          3           |      4-6      |
|    8     |          3           |      5-7      |
|    9     |          3           |      6-8      |
|    10    |          4           |      6-9      |

Pokud vyzyvatel vyhraje hru, vyzyvatel předběhne soupeře.
Každý hráč může vyzvat maximálně jednoho hráče a zároveň bránit dva hráče.
Nový žebříček hra se stejným soupeřem je možné pouze 21 dní po jejich předchozí hře.
Hra začíná okamžitě, když se hráč registruje pro turnaj.
Hry jsou spuštěny automaticky.
Hráči vždy vyzvou hráče v nejvyšší dostupné pozici.

## Čekárna

Čekárna se používá pro hodnocené příležitostné hry. Hra začíná, když jiný hráč přijímá otevřený požadavek.

## Uživatelské turnaje

Hráči si mohou vytvořit vlastní round-robin turnaje.
