---
title: "LYNGK"
date: 2026-07-08
weight: 200
description: "Hra z projektu GIPF, ve které stavíte sloupce kamenů a zabíráte si barvy."
---

LYNGK je abstraktní strategická hra pro dva hráče od Krise Burma. Na Little Golemu se hraje varianta `Stack6`.

## Výchozí postavení

Celá deska je zaplněná náhodně rozmístěnými kameny šesti barev. Kameny jsou bílé, černé, červené, modré, zelené a šedé. Šedá je neutrální a nelze si ji zabrat.

Začíná bílý.

## Zabírání barev

Každý hráč si během hry může zabrat až dvě barvy kromě šedé. Každá barva může patřit jen jednomu hráči.

Barvu si můžete zabrat současně s přesunem nebo s vynecháním tahu. Jakmile si barvu zaberete, patří vám všechny sloupce, které mají nahoře kámen této barvy.

## Pohyb

V každém tahu přesuňte jeden sloupec v přímé linii po čáře na desce k prvnímu dalšímu sloupci v daném směru. Volná pole můžete přejít, obsazená pole však nesmíte přeskočit.

Přesunout můžete dva druhy sloupců.

- Sloupce s horním kamenem jedné z barev, které jste si zabrali.
- Sloupce s horním kamenem dosud nezabrané barvy s výjimkou šedé.

Přesouvaný sloupec položte na cílový sloupec.

Ve spojeném sloupci se žádná barva kromě šedé nesmí opakovat. Šedých kamenů v něm může být více. Na Little Golemu smí mít sloupec nejvýše šest kamenů.

Neutrální sloupec nesmíte přesunout na vyšší sloupec.

Tah lze vynechat pouze tehdy, když nemáte žádný přípustný tah.

## Vítězství a bodování

Ve variantě `Stack6` okamžitě vítězíte, jakmile vytvoříte sloupec šesti kamenů, který má nahoře kámen jedné z vašich zabraných barev.

Jakmile jsou zabrané čtyři barvy a ani jeden hráč už nemůže táhnout, spočítají se body. Každému hráči se započítají sloupce s kamenem některé z jeho barev nahoře. Vyšší sloupce mají větší hodnotu.

| Výška sloupce | Body |
| --- | ---: |
| 1 | 1 |
| 2 | 10 |
| 3 | 100 |
| 4 | 1 000 |
| 5 | 10 000 |

Vítězí hráč s vyšším počtem bodů. Při shodě končí hra remízou.

## Varianta na Little Golemu

Little Golem podporuje variantu `Stack6`.

## Odkazy

- [BoardGameGeek](https://boardgamegeek.com/boardgame/217083/lyngk)
