---
title: "Versenyek"
linkTitle: "Versenyek"
weight: 8
description: "Versenytípusok és lebonyolítás"
lastmod: 2026-11-05
---

A Little Golem minden játékhoz szervez versenyeket. A váróteremben értékszámos barátságos játszmákat is játszhatsz. A [gondolkodási idő és szabadság](/hu/time/) általános szabályaitól eltér a [Gyorsliga](speed-league/) időbeosztása.

## Bajnokság

A bajnokság a fő verseny. Az első osztályban 1, a másodikban 2, a harmadikban 4 csoport van, azután is mindig kétszereződik a számuk. A csoportban mindenki kétszer játszik mindenkivel. Az első osztály győztese a bajnok.

Csoportonként az első kettő feljut, a 3–5. helyezettek maradnak az osztályukban. Minden változat bajnoksága évente kétszer indul. A dátumokat a [naptárban](calendar/) találod.

## Gyorsliga

A [Gyorsligát](speed-league/) a gyakrabban lépőknek szánjuk. A tervek szerint az ötfős csoportokban mindenki két játszmát játszik minden ellenfelével. A kezdőidő 72 óra. Lépésenként 24 órát kapsz, de a fennmaradó időd legfeljebb 72 óra lehet. Nincs szabadság. Az első tervezett kezdés 2026. november 15.

## Létra

Minden játékhoz tartozik egy folyamatos létraverseny. A helyezésed négyzetgyökét felfelé kerekítve kapod meg, legfeljebb hány hellyel előtted álló játékost hívhatsz ki. A képlet CEIL(SQRT(position)).

| Helyezés | CEIL(SQRT(position)) | Kihívható helyezések |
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

Ha a kihívó nyer, megelőzi az ellenfelét. Egyszerre egy játékost hívhatsz ki, és két kihívóval szemben védekezhetsz. Ugyanazzal az ellenféllel az előző parti után 21 nappal játszhatsz újra. A nevezéskor a játék automatikusan elindul a legmagasabb elérhető helyen álló ellenféllel.

## Váróterem

A váróteremben akkor indul az értékszámos barátságos játszma, ha valaki elfogadja a nyílt felhívásodat.

## Saját versenyek

A játékosok saját körversenyeket is rendezhetnek.
