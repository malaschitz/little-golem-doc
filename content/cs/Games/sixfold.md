---
title: "Sixfold"
date: 2026-03-20
weight: 300
description: "Abstraktní hra pro dva hráče se šesti barvami a šesti tvary na náhodně vybrané desce s 36 hracími poli."
---

## Sixfold

V této abstraktní hře pro dva hráče spojujete kameny do skupin na desce s přesně 36 hracími poli. Každý z 36 kamenů představuje jedinečnou kombinaci jedné ze šesti barev a jednoho ze šesti tvarů.

![](/games/sixfold01.png)

Hráči si rozdělí dvě role.

- Tvary (`Shapes`)
- Barvy (`Colors`)

Začíná hráč, který hraje za tvary.

## Průběh tahu

Na začátku hry je deska prázdná a v nabídce je odkryto šest náhodných kamenů.

1. Nejprve můžete jeden kámen na desce přesunout v přímém směru podle tvaru desky.
2. Poté musíte na volné hrací pole položit jeden kámen z nabídky.

Po každém položení se nabídka doplní na šest kamenů, dokud zásoba kamenů nedojde.

## Náhodný výběr desky

Tvar desky se vybírá náhodně při přípravě hry. Jednotlivé tvary se samostatně jako varianty nevybírají.

V každé partii se použije jedna ze čtyř desek.

- Čtverec (`Square`) má rozměry 6 × 6 polí.
- Šestiúhelník (`Hex`) má šest směrů sousedství a chybí v něm středové pole.
- Kříž (`Cross`) vznikne z desky 7 × 7 odstraněním tří polí v každém rohu a jednoho pole uprostřed.
- Trojúhelník (`Triangle`) tvoří šestiúhelníková pole uspořádaná do rovnoramenného trojúhelníku o straně 8 polí, podobně jako ve hře WYPS.

Na všech čtyřech deskách je přesně 36 hracích polí.

## Pohyb

Pokud se před položením nového kamene rozhodnete přesunout kámen na desce, posuňte ho v přímém směru co nejdál. Zastaví ho až jedna z těchto překážek.

- Okraj desky
- Nehratelné pole
- Jiný kámen

Na čtvercové desce a na kříži se lze pohybovat ve čtyřech směrech, tedy vodorovně a svisle.

Na šestiúhelníkové a trojúhelníkové desce se lze pohybovat v šesti směrech podle šestiúhelníkové sítě.

## Bodování

Po položení posledního kamene se spočítají body.

Jeden hráč boduje za skupiny stejného tvaru, druhý za skupiny stejné barvy. Za každou souvislou skupinu `N` kamenů získá hráč tento počet bodů.

`N * (N - 1) / 2`

Vyhrává hráč s vyšším celkovým skóre. Při rovnosti bodů končí hra remízou.
