---
title: Gomoku
date: 2021-07-26
weight: 160
description: Klassiek spel uit het oude China.
lastmod: 2026-12-23
---

Gomoku of Vijf op een rij is een abstract strategiespel met verschillende namen per land. Traditioneel speel je het met zwarte en witte stenen op een gobord. Omdat stenen normaal blijven liggen, kan het ook met pen en papier.

![Gomoku in de Little Golem-app](/games/gmk-app.png)

## Spelregels

Maak een ononderbroken rechte lijn van je kleur, horizontaal, verticaal of diagonaal. Zwart begint. Leg na de opening om de beurt één steen op een vrij snijpunt. Stenen blijven liggen. Een lijn mag geen bochten of gaten hebben.

## Varianten

### Gomoku

Op 19 × 19 begint zwart in het midden. Wit antwoordt vrij. De tweede zwarte steen moet buiten het centrale vierkant van 7 × 7 liggen. Ook de vier punten precies vier stappen horizontaal of verticaal van het midden zijn verboden. Daarna speelt wit vrij en vervallen de beperkingen.

Vijf of meer op een rij wint. Little Golem stopt na 150 zetten. Zonder winnaar is het dan remise.

![Gomoku op 19×19](/games/gmk01.png)

### Gomoku Pro en Pro 9×9

Speel Pro op 15 × 15 en Pro 9 op 9 × 9. De eerste speler legt één tot vijf stenen in afwisselende kleuren, te beginnen met zwart. De tweede mag van kant wisselen of doorspelen. Zet na de opstelling de kleurvolgorde voort.

Vijf of meer op een rij wint. Er is geen remise. Wie nergens meer vijf kan maken, verliest. Zoek ook langs de randen naar een rij van vijf zonder vijandelijke steen.

De wisselzet heet `swap`.

![Gomoku Pro](/games/gmk02.png)

![Zwart wint in Gomoku Pro 9×9](/games/gmk03.png)

### Renju naspelen

Deze vorm is alleen beschikbaar om na te spelen.

Taraguchi-10 begint midden op 15 × 15. Steen twee t/m vijf komen respectievelijk in de centrale vierkanten van 3 × 3, 5 × 5, 7 × 7 en 9 × 9. Na elk van de eerste vijf plaatsingen mag de volgende speler eenmaal wisselen in plaats van te leggen. Dezelfde kleur blijft aan zet.

Na de vierde steen heeft zwart nog een optie naast wisselen of een vijfde steen leggen. Zwart mag verspreid over het bord tien geldige plaatsen voor de vijfde steen voorstellen. Geen twee plaatsen mogen door een symmetrie die de vier gekleurde stenen op hun plek laat gelijkwaardig zijn. Wit kiest er één voor zwart en legt daarna de zesde steen op een vrij punt naar keuze. Daarmee eindigt de opening.

Zwart wint met precies vijf. Anders mag zwart met één steen geen zes of meer, twee vieren of twee echte drieën vormen. Een vier kan in één zet vijf worden. Een echte drie kan met een geldige zet een rechte vier met twee open uiteinden worden. Twee winnende uiteinden van dezelfde vier tellen als één vier.

Wit wint met vijf of meer en heeft geen verboden patronen. Na zes stenen mag ieder passen. Twee passen op rij of een vol bord zonder winnaar geven remise.

## Meer informatie

[Wikipedia](https://en.wikipedia.org/wiki/Gomoku#Tournament_Opening_Rules)
