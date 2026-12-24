---
title: Utcai foci
date: 2021-07-26
weight: 320
description: Corné van Moorsel kétszemélyes focijátéka.
lastmod: 2026-10-30
---

![Utcai foci · Little Golem alkalmazás](/games/soccer-app.png)

## Felállás

A Little Golem a korábbi Java-változat játékmenetét követi. A kapussal együtt öt játékos van csapatonként. A felállás két lépésből áll. Előbb a sárga helyezi el egyszerre három játékosát, majd a piros a saját három játékosát.

Szerezz több gólt. Sárga alul, piros felül védekezik. Mindkét csapatnak már van egy kapusa és egy mezőnyjátékosa. Előbb sárga, majd piros tesz le még hármat a kezdőkörön kívüli üres mezőkre, legalább egyet az ellenfél térfelére. A kapud előtti két mezőt hagyd a kapusnak, kivéve, ha ott a labda.

A kezdőrúgást a sárga csapat végzi el. A rúgás hossza a két dobókocka értékének különbsége, amely nem lehet nulla. Csak a labda mozog. Közvetlenül nem lehet gólt lőni. Ezután felváltva dobtok egy kockával 1 és 6 között.

## Lépések

Egy játékossal lépd le a teljes dobást vízszintesen vagy függőlegesen, mezőnként. Fordulhatsz, de foglalt mezőn nem haladhatsz át. Ha előbb eléred a labdát, állj meg, és rúgd tovább a labdát a hátralévő távolságra. A labda mindig maradjon elérhető a másik csapatnak.

Nyolc irányba rúghatsz. Rúgásonként egyszer válthatsz egyenesről átlósra vagy fordítva. A labda nem haladhat át ellenfélen. A passzt kapó társ azonnal továbbrúgja a maradék távolságra, új irányban, és ismét egyszer irányt válthat.

A Little Golem kiszámítja a labda összes szabályos célmezőjét. Elutasítja azt a lépést, amely úgy zárja körül a labdát, hogy az ellenfél nem fér hozzá.

## Gól és újrakezdés

A kapu előtti két mező egyikéről a középső négy oszlopon át lépd át az ellenfél alapvonalát. A gólt kapó csapat kapusát az egyik kapusmezőre teszi és 2–6-os dobással kirúg.

## Pontozás

52 lépés után a vezető csapat 5–0-ra nyer versenypontokban. Döntetlennél legfeljebb 20 lépés hosszabbítás jön. Az első gól 4–1-es győzelmet ér. Ha továbbra is egyenlő, az utolsó gólt szerző nyer 3–2-re. Gól nélkül mindkét fél 2 pontot kap.

## Lépésjelölés

- `Pabcdef` – Három játékos elhelyezése
- `Bxy` – Kezdőrúgás
- `Mabcd` – Csak a játékos lép
- `Mabcd|Bxy` – Lépés és rúgás
- `Pxy|Buv` – Kapus elhelyezése és kirúgás gól után

## Hivatkozások

[Board Game Geek](https://boardgamegeek.com/boardgame/3421/streetsoccer)
