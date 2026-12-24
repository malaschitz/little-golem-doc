---
title: Quantum Control
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: Lerakás, ütés és pontozás hét területen.
weight: 260
---

Néstor Romeral Andrés & Kanare Kato · [Hivatalos szabályok](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/QuantumControl_QuantumLeap_EN.pdf?v=1782373284)

Richard megerősítette, hogy megállapodott Néstorral a játék megvalósításáról.

Szerezz több területen többséget. Hét terület van, mindegyiken hét hely. A tizenkét hézagra nem kerülhet kő, de az ugrás hosszába beleszámítanak.

![Hét terület, sötét rések és mindkét szín kövei](/games/qcontrol-board.png)

## Felállás

A Quantum Leap külön játék, más szabályokkal.

Fekete egy követ rak. Fehérrel kezdve felváltva két saját követ raktok üres helyekre. Amíg két területen van hely, különbözőket válassz. Csak akkor kerülhet mindkettő ugyanoda, ha már csak egy területen maradt hely. Felrakáskor nincs csere vagy passz.

Az alapjátékban nincs villámjáték vagy színcsere. Véletlen felállásnál a szerver helyezi le szabályosan a köveket. A lerakás végén sötétnek 25, világosnak 24 köve van.

## Lépések

Ha mind a 49 hely betelt, fehér kezd. Passzolj vagy ugorj egy kővel. Előtte számold meg azonos színű szomszédait a határokon túl is. Ugorj pontosan ennyi lépést a hat egyenes irány egyikében egy ellenfélre és vedd le. Köveket és hézagokat is átugorhatsz, minden hézag egy lépés. Saját szomszéd nélkül nem ugorhatsz.

Például egy két saját szomszéddal rendelkező kőnek pontosan két mezőt kell ugrania.

## Pontozás

Ütési lehetőségnél is passzolhatsz. Két egymást követő passz után vagy ha senki sem ugorhat, vége. Minden terület azé a színé, amelynek több köve maradt ott. Egyenlő és üres területekért nem jár pont. A több terület nyer, egyenlőségnél az utolsó ütés dönt.

Csak az ütési szakaszban passzolhatsz. Ha nincs ütés, kötelező passzolni. Lépésenként egy követ lehet ütni. Az ütés megszakítja a passzok sorozatát. A későbbi passzok nem változtatják meg, ki ütött utoljára.

Három világos és két sötét kő esetén világosé a terület. Ha mindkét színből egy van, vagy a terület üres, senki sem kapja meg.

Négy területtel legyőzöd azt, aki hármat szerzett, függetlenül a megmaradt kövek számától.

## Játék a Little Golemen

Válaszd ki a lerakás helyét vagy az ugrás kezdő- és végpontját. Ellenőrizd, majd küldd el. Elküldés előtt visszavonhatod.

A mező kiválasztásával még nem küldöd el a lépést. A Pass lépést is el kell küldened. Fel is adhatod a partit.

A GolemBot One–Five továbbfejlesztett alfa-béta keresést használ. A legmagasabb szinten a mélység 12, a keret 200 000 csomópont, a célidő 2 másodperc. A szintek nem emberi értékszámok. Automatikus elemzés még nincs.
