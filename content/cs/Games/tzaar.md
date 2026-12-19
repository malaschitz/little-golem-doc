---
title: "Tzaar"
date: 2026-07-08
weight: 350
description: "GIFF Project hra o zachycení a posílení stohy."
---

TZAAR je dvouplayerová abstraktní strategická hra od Kris Burm. Je součástí projektu GIFF.

## kusy

Každý hráč má tři viditelné typy kusů:

| Typ | Počet |
| --- | --- |
| Tzaar | 6 |
| Tzarra | 9 |
| Totte. | 15 |

Stacks mohou obsahovat jakoukoli směs typů, ale pouze horní část typu záleží na "musí držet všechny tři typy" pravidlo.

## Pravidla

Little Golem používá náhodnou variantu nastavení. Bílá dělá první krok.

Prvním tahem hry je jeden dopad. Každý pozdější obrat má dva kroky:

1. První krok musí zachytit soupeře kus nebo zásobník.
2. Druhý krok může opět zachytit, stohovat na jeden z vašich vlastních kusů nebo
   stohy nebo průchody.

Všechen pohyb je v přímce podél deskové linie. Kousek nebo stoh se může pohybovat přes libovolný počet prázdných prostor, ale musí zastavit na prvním obsazeném prostoru v tomto směru. Nemůže skákat přes obsazený prostor.

Chcete-li zachytit, přesunout na soupeře stack. Stoh může zachytit pouze stoh stejné nebo nižší výšky. Zachycený zásobník je odstraněn a pohybující se zásobník udržuje svou výšku.

Chcete-li posílit, přesuňte se na jeden z vlastních stohů. Pohybující se stack je umístěn na vrcholu a výšky jsou přidány. Nesmíte posílit způsobem, který skrývá poslední viditelný kus jednoho z vašich tří typů.

## Vítězství

Vyhrajete, pokud váš soupeř:

- nemá žádný viditelný kus jednoho ze tří typů
- nemůže provést povinný dopad na začátku jejich natáčení

## Varianta na Little Golem

Little Golem podporuje `Random` nastavení.

## Odkazy

- [TZAAR na Wikipedii](https://en.wikipedia.org/wiki/TZAAR)
- [TZAAR na paluběGameGeek](https://boardgamegeek.com/boardgame/31999/tzaar)
