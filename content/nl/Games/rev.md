---
title: Reversi
date: 2026-07-08
weight: 280
description: Een strategiespel voor twee waarin je schijven omdraait op borden van verschillende maten.
lastmod: 2026-12-23
---

## Spelregels

Gebruik de aangegeven bordmaat. Op de vier middenvelden liggen twee zwarte en twee witte schijven, gelijke kleuren diagonaal tegenover elkaar. Zwart begint. Eindig met meer eigen schijven dan de ander.

Bij Corner ontbreken de vier hoeken. Bij Diamond ontbreken ook de twee randburen van elke hoek. Je mag niet op ontbrekende velden spelen of eroverheen omdraaien. Tel alleen schijven op het bord.

Standaard speel je op 8 × 8. Op 14 × 14, 16 × 16, 18 × 18 en 20 × 20 geldt dezelfde middenopstelling.

Leg een schijf op een leeg veld. In minstens één van acht rechte richtingen moeten direct ernaast één of meer vijandelijke schijven liggen, zonder gat gevolgd door een eigen schijf. Draai al zulke ingesloten rijen om. Stop bij de eerste eigen schijf. Omgedraaide schijven veroorzaken deze beurt geen verdere omzettingen.

Speel om de beurt. Leg verplicht een schijf als het kan. Pas anders en laat de ander opnieuw spelen. Tel de schijven als niemand meer kan spelen, ook als er lege velden zijn. Bij een gelijke stand is het remise.

## Varianten op Little Golem

| Variant | Bord |
| --- | --- |
| Maat 6x6 | 6x6 |
| Maat 8x8 | 8x8 |
| Maat 10x10 | 10x10 |
| Maat 12x12 | 12x12 |

Alle vier maten bieden **Corner** en **Diamond**. Kies vanuit 8×8 eventueel ook een groter volledig bord.

### Antireversi

In de afzonderlijke variant Antireversi op 8 × 8 gelden dezelfde zetten en verplichte omzettingen. Hier wint het kleinste aantal schijven. Gelijk blijft remise.

Deze variant heeft een eigen rating.

### HexReversi

![Beginstand van HexReversi met geldige zetten in lichtgroen](/games/hexreversi.png)

De zeshoek telt zes velden per zijde. Het midden is een gat. Zwart begint. Eindig met meer eigen schijven.

Elke speler begint met vier schijven. Zes liggen in afwisselende kleuren om het gat. Twee liggen één stap verder tegenover elkaar zoals afgebeeld. Alleen vanuit de nieuwe schijf worden rijen omgedraaid.

Sluit tussen een nieuwe en een eigen schijf een of meer vijandelijke schijven in. Draai alle ingesloten rijen in de zes richtingen om. Een leeg veld of het middengat onderbreekt de rij.

Pas alleen als je geen zet hebt. Tel als niemand meer kan spelen. Bij een gelijke stand is het remise.

## Meer informatie

[Othello op BoardGameGeek](https://boardgamegeek.com/boardgame/2389/othello) · [Reversi op Wikipedia](https://en.wikipedia.org/wiki/Reversi)
