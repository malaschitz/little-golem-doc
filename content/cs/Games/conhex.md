---
title: "Conhex"
date: 2021-07-26
weight: 60
description: "Hra vynalezla Michail Antnow v roce 2006"
---

Conhex je dvou-hráč připojení hra vynalezl Michail Antonow. Cílem je nárokovat propojený řetězec mezer mezi hráčem dvě přidělené strany.
Deska je vyrobena z polygonálních prostor. Hráči neumisťují kameny přímo do prostoru, umísťují kameny na vrcholy kolem nich.

![Conhex v aplikaci Little Golem](/games/conhex-app.png)

![](/games/conhex01.png)

## Pravidla

Modré pohyby první. Pohyb se provádí umístěním jednoho kamene na prázdné hratelné vrcholu. Některé vizuální body na desce jsou mezery a nelze hrát.

Po umístění kamene, každý stále-nevybraný prostor je kontrolován. Hráč tvrdí, že prostor, jakmile tento hráč vlastní alespoň polovinu hratelné vrcholy kolem něj. Například, čtyřvertexový prostor je nárokován se dvěma vrcholy, a pět-vertex prostor je nárokován se třemi vrcholy. Jakmile prostor se tvrdí, že majitel.

První hráč, který spojuje své dvě protilehlé strany s připojenou skupinou prohlášených mezer vyhrává.

Na Little Golem:

- Modrá spojí spodní stranu s horní stranou.
- Červená spojí levou stranu s pravou stranou.
- Prostory jsou propojeny, když sdílejí alespoň jeden vrchol.
- Nakreslit nabídky jsou možné, ale hra sama o sobě nemá žádný normální stav kreslení.

## Přepnout pohyb

Conhex používá swapové pravidlo. Po prvním umístění Blue může hrát Red `swap`
Místo umístění normální kámen. Vyměněný kámen je přesunut do odraženého bodu používané Little Golem board geometrie, a barvy pokračovat odtamtud s Modrou pohybovat.

## Odkazy

- [Board Game Geek](https://boardgamegeek.com/boardgame/10989/conhex)

