---
title: "Hodnocení"
date: 2023-04-28
weight: 10
description: "Jak jsou ratingy vypočteny na LG"
lastmod: 2026-10-30
---

Pro výpočet ratingů se používá standardní systém hodnocení Elo. Jedná se o metodu, která byla poprvé použita v šachu. Podrobný popis je k dispozici na <https://en.wikipedia.org/wiki/Elo_rating_system>.

Pro implementaci na serveru Little Golem se použije počáteční rating 1500. Faktor K je určen počtem odehraných her. V první hře se tento koeficient rovná 60 a po každé hře se koeficient snižuje o 1. Minimální faktor K je 30; poté již neklesá. Hodnocení nemůže klesnout pod 1000. Hodnocení se počítá na čtyři desetinná místa (zobrazuje se jedno desetinné místo). Změna hodnocení v každé dokončené hře se zobrazí vedle hodnocení hráče.

Hodnocení jít nahoru a dolů a nemají trvalou hodnotu jako Velmistr tituly v šachu. Proto, Little Golem také má stálé řady inspirované Go řad. Více informací o Dan a Kyu řad je k dispozici na <https://en.wikipedia.org/wiki/Dan_(rank)>.

Pořadí začíná na 20. kyu. Když jsou splněny podmínky hodnocení a výhry-count, vyšší hodnost je získána. Pořadí po 1. kyu je 1. dan. Jakmile získal, hodnost se koná **trvale** a nikdy se nezmenšuje.

Předpokladem pro 19. kyu je hodnocení 1250 a alespoň jedno vítězství. Pro 18. kyu se požadavky zvyšují o 50 ratingových bodů, na 1300 a dvě další výhry, na minimálně tři výhry celkem. Stejný vzor pokračuje. Například, podmínka pro 1. dan je rating 2200 a nejméně 210 vítězství.

V pravém dolním rohu herní stránky je tlačítko, které umožňuje přepínat mezi hodnocením a zobrazením hodnosti. Přepínání se vztahuje na všechny stránky LG serveru. Můžete také vidět hodnost v hodnocení **tooltip**.

Hodnocení se vypočítá zvlášť pro každou hru a variantu.

## Tabulka

Níže uvedená tabulka shrnuje požadavky na každou hodnost.

| Pořadí  | Hodnocení  | Počet výher  |
|:---:|:---:|---:|
| 19k | 1250 | 1 |
| 18k | 1300 | 3 |
| 17k | 1350 | 6 |
| 16k | 1400 | 10 |
| 15k | 1450 | 15 |
| 14k | 1500 | 21 |
| 13k | 1550 | 28 |
| 12k | 1600 | 36 |
| 11k | 1650 | 45 |
| 10k | 1700 | 55 |
| 9k | 1750 | 66 |
| 8k | 1800 | 78 |
| 7k | 1850 | 91 |
| 6k | 1900 | 105 |
| 5k | 1950 | 120 |
| 4k | 2000 | 136 |
| 3k | 2050 | 153 |
| 2k | 2100 | 171 |
| 1k | 2150 | 190 |
| 1d | 2200 | 210 |
| 2d | 2250 | 231 |
| 3d | 2300 | 253 |
| 4d | 2350 | 276 |
| 5d | 2400 | 300 |
| 6d | 2450 | 325 |
| 7d | 2500 | 351 |
| 8d | 2550 | 378 |
| 9d | 2600 | 406 |
| 10d | 2650 | 435 |
| 11d | 2700 | 465 |
| 12d | 2750 | 496 |
| 13d | 2800 | 528 |
