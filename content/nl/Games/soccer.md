---
title: StreetSoccer
date: 2021-07-26
weight: 320
description: Voetbal op een bord voor twee spelers.
lastmod: 2026-12-23
---

StreetSoccer is een voetbalspel van Corné van Moorsel. Little Golem gebruikt het bestaande online spelverloop van de Java-versie.

![StreetSoccer in de Little Golem-app](/games/soccer-app.png)

## Opstelling

Maak meer doelpunten dan de ander. Geel verdedigt onder, rood boven. Elke ploeg heeft al een keeper en een veldspeler. Eerst geel en dan rood zet er drie bij op vrije velden buiten de middencirkel, minstens één op de helft van de ander. Houd de twee velden vóór je doel vrij voor de keeper tenzij de bal daar ligt.

Elke ploeg telt daarmee vijf spelers inclusief de keeper. De twee opstellingszetten worden gevolgd door de aftrap van geel. Neem het absolute verschil van de eerste twee virtuele dobbelstenen en negeer nul.

Geel trapt af met het verschil tussen twee ongelijke dobbelstenen. Verplaats alleen de bal. Direct scoren kan niet. Gooi daarna om de beurt één dobbelsteen van 1 tot 6.

## Beurt

De gewone worp wordt deterministisch bepaald. Little Golem berekent alle geldige eindvelden van de bal.

Verplaats één speler de hele worp, telkens één veld horizontaal of verticaal. Afbuigen mag, bezette velden oversteken niet. Bereik je de bal met stappen over, stop daar en gebruik de rest om te schieten. Laat de bal altijd bereikbaar voor de ander.

## Balverplaatsing

Schiet in een van de acht richtingen. Per schot mag je eenmaal van recht naar diagonaal of andersom wisselen. De bal mag geen tegenstander passeren. Een ploeggenoot die de bal krijgt, schiet met de resterende afstand meteen door. Hij kiest opnieuw richting en mag weer eenmaal wisselen.

Little Golem weigert zetten die de bal zo insluiten dat de andere ploeg er niet meer bij kan.

## Doelpunten en spelhervattingen

Passeer de achterlijn van de ander door de middelste vier kolommen vanaf een van de twee velden direct vóór het doel. De ploeg met een tegendoelpunt zet de keeper op een van beide keepersvelden en trapt uit bij een worp van 2 t/m 6.

## Einde en toernooipunten

Na 52 zetten wint de leider met 5–0 in toernooipunten. Bij gelijkspel volgen maximaal 20 extra zetten. Het eerste doelpunt wint met 4–1. Blijft het gelijk, dan wint de ploeg die het laatst scoorde met 3–2. Zonder doelpunten krijgt elk 2 punten.

In de verlenging beslist het eerste doelpunt onmiddellijk. Valt er geen doelpunt en is ook in de gewone speeltijd niet gescoord, dan is het remise.

## Zetnotatie

De notatie is compatibel met de Java-versie.

- `Pabcdef` stelt drie spelers op.

- `Bxy` geeft de aftrap aan.

- `Mabcd` verplaatst alleen een speler.

- `Mabcd|Bxy` verplaatst een speler en schiet de bal.

- `Pxy|Buv` plaatst na een doelpunt de keeper en trapt uit.

## Meer informatie

[Board Game Geek](https://boardgamegeek.com/boardgame/3421/streetsoccer)
