---
title: "StreetSoccer"
date: 2021-07-26
weight: 320
description: ""
lastmod: 2026-10-30
---

StreetSoccer je fotbalová desková hra pro dva hráče. Jejím autorem je Corné van Moorsel. Na Little Golemu se hraje podle původní online verze v Javě.

![StreetSoccer v aplikaci Little Golem](/games/soccer-app.png)

## Rozestavení

Žlutí začínají u dolní branky, červení u horní. Každý tým má na hřišti pět fotbalistů včetně brankáře. Brankář a jeden hráč v poli už stojí na svých místech. K dokončení rozestavení stačí dva úvodní tahy.

- Žlutí rozmístí na povolená volná pole tři další hráče v poli.
- Červení rozmístí na povolená volná pole tři další hráče v poli.
- Každý tým musí umístit alespoň jednoho hráče na soupeřovu polovinu.
- Do středového kruhu hráče umístit nesmíte.
- Na dvou brankářských polích přímo před vlastní brankou smí stát jen brankář. Výjimkou je situace, kdy je na daném poli míč.

Po obou úvodních tazích vykopávají žlutí. Hodnota pro výkop se určí jako absolutní rozdíl výsledků prvních dvou virtuálních kostek. Nulový rozdíl se nepočítá. Při výkopu se pouze umístí míč a nelze vstřelit gól.

## Tah

Každý běžný tah určuje hod kostkou od 1 do 6, jehož výsledek se počítá deterministicky. Vyberte jednu ze svých pěti figurek a posuňte ji vodorovně nebo svisle o přesný počet kroků podle hodu. Mezi kroky můžete měnit směr, ale nesmíte procházet přes obsazená pole.

Pokud figurka dorazí k míči dříve, než vyčerpá všechny kroky, zastaví se na poli s míčem a kopne do něj. Počet zbývajících kroků určuje délku kopu. Little Golem vypočítá všechna přípustná cílová pole pro míč.

## Pohyb míče

Míč se může pohybovat v osmi směrech, tedy vodorovně, svisle i šikmo. Během jednoho kopu může jednou změnit směr z přímého na šikmý nebo naopak. Nesmí projít přes soupeřovu figurku.

Pokud míč dorazí ke spoluhráči, ten ho okamžitě pošle dál. Zbývající vzdálenost se počítá od jeho pole. Směr kopu můžete zvolit znovu a opět ho jednou změnit. Takto fungují přihrávky.

Po tahu musí míč zůstat dostupný i pro soupeře. Little Golem odmítne tah, kterým byste míč obklíčili tak těsně, že by se k němu soupeř nemohl dostat.

## Góly a rozehrávka

Gól vstřelíte, když míč překročí soupeřovu koncovou čáru v prostoru branky. Na Little Golemu zabírá branka čtyři prostřední sloupce. Posledním polem míče před překročením čáry musí být jedno ze dvou polí přímo před brankou.

Po gólu následuje rozehrávka. Brankáře postavíte na jedno ze dvou brankářských polí a odtud vykopnete míč zpět do hry. Pro výkop po gólu se používá kostka s hodnotami od 2 do 6.

## Konec hry a turnajové body

Základní hrací doba v online verzi končí po 52 tazích. Vyhrává tým, který vede. Při nerozhodném skóre následuje prodloužení na nejvýše 20 dalších tahů. První gól v prodloužení okamžitě rozhodne o vítězi. Pokud v prodloužení gól nepadne, vyhrává tým, který skóroval jako poslední v základní hrací době. Zápas bez gólu končí remízou.

Turnajové body se přidělují podle původních pravidel hry StreetSoccer.

- Výhra v základní hrací době přináší vítězi 5 bodů a poraženému 0.
- Za výhru gólem v prodloužení získá vítěz 4 body a poražený 1.
- Při nerozhodném skóre s góly získá hráč, který skóroval jako poslední, 3 body a soupeř 2.
- Při bezbrankové remíze získají oba hráči po 2 bodech.

## Zápis tahů

Zápis je kompatibilní s původní verzí v Javě.

- `Pabcdef` označuje úvodní rozmístění tří hráčů.
- `Bxy` označuje první výkop.
- `Mabcd` označuje samotný pohyb hráče.
- `Mabcd|Bxy` označuje pohyb hráče následovaný kopem do míče.
- `Pxy|Buv` označuje umístění brankáře a výkop po gólu.

## Odkazy

- [BoardGameGeek](https://boardgamegeek.com/boardgame/3421/streetsoccer)
