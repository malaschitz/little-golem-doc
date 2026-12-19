---
title: "Pouliční fotbal"
date: 2021-07-26
weight: 320
description: ""
lastmod: 2026-10-30
---

StreetSoccer je dvou-player fotbalová hra Corné van Moorsel. Little Golem používá odkaz online tok z Java implementace.

![StreetSoccer v aplikaci Little Golem](/games/soccer-app.png)

## Rozestavení

Žlutá začíná na spodní brance a červená začíná na vrcholu gólu. Každý hráč má pět hráčů na hřišti, včetně jednoho držitele. Na začátku, držitel a jeden hráč v poli jsou již umístěny. První fáze je komprimována do dvou tahů nastavení:

- Žlutá místa tři hráči navíc na legální prázdné pole.
- Červená místa tři extra hráči na poli legální prázdné pole.
- Každá sestava musí umístit alespoň jednoho hráče do soupeřovy poloviny.
- Hráči nemusí být umístěny do středu kruhu.
- Pouze strážce může obsadit dvě hlídací pole před vlastním cílem,
  kromě toho, kdy míč je tam.

Po obou nastavení se pohybuje, Žlutá odstartuje. Výkop zemře je generován z prvních dvou virtuálních kostek jako absolutní rozdíl mezi nimi, ignorující nula.
Výkop umísťuje pouze míč, nemůže skórovat gól.

## Tah

Každá normální zatáčka je poháněna deterministickým die rollem z 1 na 6. Hráč si vybere jeden ze svých pěti kousků a pohybuje se ortogonálně přesně podle hodnoty umírání. Pohybující se hráč může změnit směr mezi kroky, ale nesmí se pohybovat přes obsazená pole.

Pokud pohybující se hráč dosáhne míč před použitím všech schodů zemřít, hráč se zastaví na míčku a kopne ho.Nepoužitý pohyb určuje délku kopu;
Little Golem počítá všechny legální míčové destinace.

## Pohyb koule

Míč se může pohybovat v osmi rovných nebo diagonálních směrech. Během jednoho kopu to může udělat jeden směr změny: od přímé na diagonální, nebo od úhlopříčky k přímé. Míč nemusí projít přes soupeře.

Pokud míč dosáhne přátelského hráče, že hráč okamžitě přesměruje jej:
zbývající kick vzdálenost pokračuje z tohoto hráče pole, opět s novým výběrem směru a jednu povolenou změnu směru. Tak se zachází s průchody.

Pohyb musí také nechat míč dosažitelný pro soupeře. Little Golem odmítá pohyby, které obklopují míč tak pevně, že soupeř nemůže dosáhnout.

## Cíle a restart

Gól je vstřelen, když míč projde soupeře koncové čáře přes brankovou oblast. Na Little Golem, cíl ústa je čtyři centrální sloupce, a poslední pole před koncovou čárou musí být jedním ze dvou polí přímo před gólem.

Po gólu, další zatáčka je restart. Hlídač je umístěn na jednom ze dvou hlídacích polí a pak kopne míč zpět do hry. After-Goal kopy používají smrt od 2 do 6.

## Konec hry a turnaj bodů

Normální hra končí po 52 on-line tahy. Pokud skóre není svázané, vůdce vyhrává. Pokud je skóre vázáno, náhlá smrt začíná a trvá maximálně 20
Další pohyby. Jakýkoliv gól v náhlé smrti vyhraje okamžitě. Pokud nikdo skóre v náhlé smrti, hráč, který vstřelil poslední gól vyhrává; pokud nebyl žádný cíl, hra je kreslena.

Turnaj bodování následuje odkaz StreetSoccer systém:

- Normální-time vítězství: 5 turnaj ukazuje na vítěze, 0 na poraženého.
- Náhlá smrt výhra: 4 body vítězi, 1 poraženému.
- Nerozhodnutá hra s cíli: 3 body pro hráče, který vstřelil poslední, 2 na
  jiný hráč.
- Bezvýsledná nerozhodnutá hra: 2 body pro každého hráče.

## Zápis o pohybu

Zápis pohybu kompatibilní s Javou je:

- `Pabcdef` pro nastavení umístění tří hráčů.
- `Bxy` pro první výkop.
- `Mabcd` pro pohyb pouze pro hráče.
- `Mabcd|Bxy` pro pohyb hráče následovaný kopem míče.
- `Pxy|Buv` pro after-Goal brankář umístění a míč kop.

## Odkazy

- [Board Game Geek](https://boardgamegeek.com/boardgame/3421/streetsoccer)
