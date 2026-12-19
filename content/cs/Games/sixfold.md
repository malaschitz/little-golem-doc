---
title: "Sixfold"
date: 2026-03-20
weight: 300
description: "Dvou-hráč abstraktní hra na 36 aktivních buněk se šesti barvami, šest tvarů, a náhodně vybrané uspořádání desky."
---

## Šestkrát.

Sixfold je dvou-player abstraktní připojení a seskupování hra hraná na přesně 36 aktivních buněk.
Ve hře je 36 unikátních kamenů, každý tvořený jednou ze 6 barev a jedním z 6 tvarů.

![](/games/sixfold01.png)

Tyto dvě role jsou:

- `Shapes`
- `Colors`

The Shapes player se pohybuje první.

## Otočit strukturu

Na začátku hry je deska prázdná a 6 náhodných kamenů je odhaleno v nabídce.

Na každém kroku hráč:

1. může volitelně přesunout jeden kámen již na desce v přímce podél aktuální geometrie desky
2. musí jeden z nabízených kamenů umístit do prázdné aktivní buňky

Po umístění je nabídka znovu naplněna na 6 kamenů, dokud není vyčerpána sekvence losování.

## Náhodné uspořádání tabule

Rozložení desky není samostatná varianta.
Je vybrána náhodně jako součást tahu nastavení.

Každé šestinásobné náhodné nastavení používá jeden z těchto 4 rozložení:

- `Square`: 6x6 deska
- `Hex`: hex-styl adjacency v 6 směrech, se střed buňky odstraněny
- `Cross`: 7x7 deska s rohové triády odstraněny a střed buňky odstraněny
- `Triangle`: trojúhelníková deska na bázi hexagonu s boční délkou 8, podobně jako desky trojúhelníku WYPS

Všechny čtyři rozvržení obsahují přesně 36 aktivních buněk.

## Pohyb

Pokud se hráč rozhodne přesunout kámen před umístěním, kámen se pohybuje rovně až do zablokování:

- hrana desky
- neaktivní buňka
- další kámen.

Na čtvercové a příčné desky pohyb používá 4 ortogonální směry.

Na hex a trojúhelníkových deskách, pohyb používá 6 hex-styl směru.

## Bodování

Scoring je hodnocen po umístění posledního kamene.

Tvary a barvy skóre nezávisle.
Pro každou připojenou skupinu velikostí `N`, skóre je:

`N * (N - 1) / 2`

Hráč s vyšším celkovým skóre vyhrává.
Pokud jsou obě součty stejné, hra je losování.
