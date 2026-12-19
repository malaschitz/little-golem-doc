---
title: "QYPS"
date: 2021-07-26
weight: 270
description: "Hra vynalezla Richard Malaschitz v roce 2016"
lastmod: 2026-10-30
---

## Pravidla

Hra se hraje na trojúhelníkové desce. Hra se hraje se speciálními kameny. Kameny mají dvě strany (bílé a černé). Každý kámen má dvě různé barvy. Hra lze hrát na jakékoliv desce velikosti:

![QYPS v aplikaci Little Golem](/games/qyps-app.png)

![](/games/qyps01.png)

- Počet barev je velikost desky plus jedna.
- Všechny barevné kombinace jsou součástí hry.
- Počet kamenů se rovná počtu prostor na desce.
- Velikost regálu každého hráče závisí na velikosti desky (3 pro velikost 5, 5 pro velikost 8).
- Každý hráč má své vlastní kameny na stojanu.
  počáteční volba je buď `swap` nebo `noswap`.
- Na jejich straně, hráč může umístit několik kamenů na tabuli.
  jeden kámen musí pocházet z hráčova stojanu.
- Kameny použité v jedné zatáčce musí tvořit jednu propojenou cestu.
  nově umístěné stojany a kameny již na desce.
- Všechny kameny použité v pořadí musí sdílet alespoň jednu společnou barvu.
- Po zatáčce se obě regály znovu naplní z pytle.

![](/games/qyps02.png)

Je také možné použít kameny již na desce. Hráč může explicitně přehodit jeden použitý protihráč kámen na jejich vlastní stranu. Pokud všechny kameny použité v pořadí jsou v přímé linii, pak všechny protihráče kameny v této linii jsou převráceny na straně pohybující se hráče.

![](/games/qyps03.png)

Hra se hodnotí, když je deska plná. Cílem je mít připojenou skupinu dotýká všechny tři strany trojúhelníkové desky na konci hry.
Little Golem označuje pohyb, který vytváří takové spojení s `+` v zobrazeném pohybu.

![](/games/qyps04.png)
