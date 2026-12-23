---
title: Gomoku
date: 2021-07-26
weight: 160
description: Klasyczna gra ze starożytnych Chin.
---

Gomoku, zwane też „Pięć w rzędzie”, jest abstrakcyjną grą strategiczną. Tradycyjnie gra się czarnymi i białymi kamieniami na planszy do Go. Ponieważ zwykle kamieni się nie przesuwa ani nie usuwa, wystarczą też papier i ołówek. W różnych krajach gra jest znana pod różnymi nazwami.

![Gomoku w aplikacji Little Golem](/games/gmk-app.png)

## Zasady

Zaczyna czarny. Na przemian gracze kładą po jednym własnym kamieniu na wolnym przecięciu. Kto pierwszy ułoży pięć kolejnych kamieni poziomo, pionowo lub po skosie, wygrywa.

## Warianty

### Gomoku

- Plansza 19×19.
- Pierwszy czarny kamień zawsze leży na środku.
- Drugi czarny kamień musi leżeć poza zaznaczoną w aplikacji strefą zabronioną.
- Do wygranej potrzeba co najmniej pięciu kamieni w linii.
- Po 150 ruchach bez zwycięzcy Little Golem ogłasza remis.

![](/games/gmk01.png)

### Gomoku Pro

- Plansza 15×15.
- Na otwarcie pierwszy gracz kładzie od jednego do pięciu kamieni.
- Kolory zmieniają się na przemian, zaczynając od czarnego.
- Drugi gracz może przyjąć kolory albo zamienić je przez `swap`.
- Potem każdy gracz kładzie jeden kamień na turę.
- Do wygranej potrzeba co najmniej pięciu kamieni w linii.
- Nie ma remisu. Jeśli na początku swojej tury nie masz już żadnej możliwości utworzenia piątki, przegrywasz.

![](/games/gmk02.png)

### Gomoku Pro 9×9

Gomoku Pro 9×9 stosuje te same zasady Pro na planszy 9×9. Na ilustracji wygrywa czarny.

![](/games/gmk03.png)

### Freestyle

Czarny może umieścić pierwszy kamień w dowolnym punkcie planszy 19×19. Nie ma zamiany stron ani zakazanych układów. Do wygranej potrzeba co najmniej pięciu kamieni w linii. Pełna plansza bez zwycięzcy oznacza remis.

### Swap2

Na planszy 15×15 pierwszy gracz kładzie dwa czarne i jeden biały kamień w kolejności czarny, biały, czarny. Drugi wybiera kolor lub dokłada dwa kamienie, najpierw biały, potem czarny. W drugim przypadku kolor wybiera pierwszy gracz. Następny ruch wykonuje biały. Do zwycięstwa obie strony potrzebują dokładnie pięciu kamieni w linii. Dłuższa linia jest dozwolona, ale nie wygrywa.

### Renju

Na planszy 15×15 obowiązuje otwarcie Taraguchi-10. Czarny wygrywa dokładnie pięcioma kamieniami. Obowiązują ograniczenia dotyczące dłuższych linii, podwójnych czwórek i podwójnych trójek. Biały wygrywa pięcioma lub więcej kamieniami.

## Odnośniki

[Wikipedia](https://en.wikipedia.org/wiki/Gomoku#Tournament_Opening_Rules)
