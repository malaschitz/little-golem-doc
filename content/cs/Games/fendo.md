---
title: "Fendo"
date: 2023-04-30
weight: 120
description: "Moderní abstraktní desková hra Dietera Steina."
lastmod: 2026-10-30
---

## Informace

Fendo je pravděpodobně Dieter Stein nejlepší desková hra. Má všechny ingredience perfektní abstraktní hry: velmi jednoduchá pravidla, hluboká strategie a taktika. Kromě toho není možné čerpat ve hře. Fyzická hra je také krásně vyrobena ze dřeva.

![Fendo v aplikaci Little Golem](/games/fendo-app.jpg)

## Pravidla

Fendo se hraje na 7x7 čtvercové desce. Každý hráč má sedm kusů. Na Little Golem červená hráč začíná na střední čtverec levé hrany a modrý hráč začíná na středním náměstí na pravém okraji. Každý hráč má šest zbývajících kusů v ruce. Ploty jsou sdíleny oběma hráči.

Cílem je zavřít více deskových čtverců než soupeř. Uzavřenou oblastí je oblast čtverců obklopených hranami desky a ploty. Uzavřená plocha patří do barvy jednoho kusu uvnitř něj. Oblasti bez kusu, nebo s kousky obou hráčů, nejsou skórovány pro žádného hráče.

Hráč musí na otočce provést jednu z těchto akcí:

- Přesuňte jeden z jejich kousků do otevřeného prostoru a postavte jeden plot.
- Přidat jeden nový kus z ruky do prázdné právní čtverec.

Pohybovaný kus se pohybuje vodorovně nebo vertikálně přes prázdné čtverce. Může pohybovat jakoukoli vzdálenost a může provést na většině jednoho pravoúhlého otočení. Nesmí překročit plot, projít jiným kusem, vstoupit do uzavřené oblasti, nebo pohybovat diagonálně. Je legální udržet vybraný kus na svém aktuálním náměstí, za předpokladu, že právní plot může být pak postaven tam.

Po přesunutí kusu, hráč staví jeden plot na prázdné straně kus je finální náměstí. Plot musí udržet pozici deska legální: po přidání plotu nemusí být dvě samostatné otevřené plochy. Prakticky, uzavření oblasti je legální pouze tehdy, když nově uzavřený prostor obsahuje přesně jeden kus.

Nová skladba může být přidána na prázdné náměstí, které je možné dosáhnout jedním legálním Fendo přesunout z jednoho z hráčových kusů v otevřeném prostoru. Přidání kus nepřidává plot.

Hra končí, když žádná otevřená plocha zůstává a celá deska je rozdělena do uzavřených oblastí. Každý hráč skóruje celkový počet čtverců v oblastech ve vlastnictví jejich kusů. Vyšší skóre vyhrává.

## Malé Golemovy poznámky

Little Golem používá variantu 7x7. Zápis pohybu zobrazený ve hrách je:

- `A1-B1/e` Stylový displej pro pohyb kusu a stavbu plotu na východě
  strana místa určení.
- Jediná souřadnice pro přidání kusu z ruky.
- `Resign` okamžitě ukončí hru.

## Odkazy

- [spielstein. com](https://spielstein.com/games/fendo)
- [Pravidla pro spielstein.com](https://spielstein.com/games/fendo/rules)
- [Board Game Geek](https://boardgamegeek.com/boardgame/159333/fendo)
- [Online obchod](https://www.spielewerkstatt.eu/gb/strategy-tactics/100-fendo.html)
