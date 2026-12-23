---
title: Connect6
date: 2021-07-26
weight: 70
description: Connect6 przedstawił w 2003 roku profesor I-Chen Wu.
---

## Zasady
Proste zasady Connect6 przypominają tradycyjne Gomoku.

- Jak w Go i Gomoku jedna strona gra czarnymi kamieniami, a druga białymi. Czarny zaczyna, biały gra drugi.
- Gra toczy się na kwadratowej siatce. Na każdym przecięciu mieści się jeden kamień. Teoretycznie można grać na planszy dowolnego rozmiaru od 1×1 wzwyż, nawet na planszy nieskończonej. Małe plansze dają niewiele możliwości strategicznych. Na planszach mniejszych niż 6×6 gra zawsze kończy się remisem. Ogromne lub nieskończone plansze są niepraktyczne. Dobrze sprawdza się plansza do Go z 19×19 przecięciami. Do dłuższych i trudniejszych partii zaleca się 59×59. Można ją złożyć z dziewięciu plansz do Go w kwadrat, wykorzystując styki jako dodatkowe linie siatki.
- Czarny kładzie najpierw jeden kamień na przecięciu. Potem na przemian biały i czarny kładą po dwa kamienie na dwóch różnych pustych przecięciach.
- Kto pierwszy ułoży co najmniej sześć własnych kamieni bez przerwy w poziomie, pionie lub po skosie, wygrywa. W tradycyjnym Gomoku musi ich być dokładnie pięć.

Zdaniem profesora Wu ograniczenie pierwszego ruchu czarnego do jednego kamienia zapewnia dość wyrównaną grę. W Gomoku i grze Cztery w rzędzie udowodniono dużą przewagę zaczynającego. W Connect6 dodatkowe wyrównanie może nie być potrzebne.

![](/games/connect6.png)
## Na Little Golem

Czarny zaczyna na środku planszy o 19×19 przecięciach. Zależnie od wariantu biały w pierwszej turze zaznacza dodatkowo jeden lub dwa wolne punkty. W wariancie bez blokady nie ma oznaczeń. Czarny nie może zająć oznaczonych punktów w najbliższej turze. Potem znów są wolne. Jeśli do końca 114. tury nikt nie wygra, pada remis.

## Odnośniki

- [Wikipedia](https://en.wikipedia.org/wiki/Connect6) – zasady i historia
- [Board Game Geek](https://boardgamegeek.com/boardgame/22847/connect6)
