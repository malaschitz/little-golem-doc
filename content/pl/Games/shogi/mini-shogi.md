---
title: Mini Shogi
weight: 25
description: Na planszy 5 × 5 strefą promocji jest tylko ostatni rząd.
---

Każdy gracz zaczyna z królem, złotym generałem, srebrnym generałem, gońcem, wieżą i pionem.

Zaczyna Sente. W każdej turze przesuń jedną bierkę na planszy lub wstaw bierkę z ręki na puste pole. Aby wygrać, zamatuj króla przeciwnika. Po Twoim ruchu król musi być bezpieczny. Zbita bierka traci promocję i trafia do Twojej ręki w pierwotnej postaci.

Domyślnie na Little Golem czwarte wystąpienie tej samej pozycji oznacza remis. Według turniejowych zasad powtórzeń przegrywa gracz, który szachował w każdej swojej turze powtarzanej sekwencji. W pozostałych przypadkach przy czwartym wystąpieniu pozycji wygrywa drugi gracz (gote).

## Wstawianie i promocja

Nie wolno wstawiać pionu w ostatnim rzędzie ani w kolumnie, w której stoi już Twój niepromowany pion. Nie wolno też dać mata przez wstawienie pionu. Możesz promować bierkę, jeśli jej ruch zaczyna się lub kończy w ostatnim rzędzie. Bierkę z ręki zawsze wstawiasz bez promocji.

## Przewodnik po bierkach

Na każdym diagramie ruch naprzód oznacza ruch **w górę**. Ciemne pole oznacza pozycję wyjściową. **Kropka** wskazuje pole w zasięgu bierki, **strzałka** oznacza ruch o dowolną liczbę pól po wolnej linii, a **romb** skok nad bierkami po drodze. Ruch po linii kończy się najpóźniej na pierwszym zajętym polu. Jeśli stoi tam bierka przeciwnika, można ją zbić.

### Król · 王 (K)

{{< shogi-move "king" "Król · 王 (K)" >}}
Idzie o jedno pole w dowolnym kierunku. Jest figurą królewską.

Nie podlega promocji.
{{< /shogi-move >}}

### Wieża · 飛 (R)

{{< shogi-move "rook" "Wieża · 飛 (R)" >}}
Porusza się o dowolną liczbę pól wzdłuż rzędu lub kolumny.

Po promocji → **smoczy król**.
{{< /shogi-move >}}

### Goniec · 角 (B)

{{< shogi-move "bishop" "Goniec · 角 (B)" >}}
Porusza się po przekątnej o dowolną liczbę pól.

Po promocji → **smoczy koń**.
{{< /shogi-move >}}

### Złoty generał · 金 (G)

{{< shogi-move "gold" "Złoty generał · 金 (G)" >}}
Idzie o jedno pole prosto lub ukośnie naprzód, w bok albo prosto w tył.

Nie podlega promocji.
{{< /shogi-move >}}

### Srebrny generał · 銀 (S)

{{< shogi-move "silver" "Srebrny generał · 銀 (S)" >}}
Idzie o jedno pole prosto naprzód lub po dowolnej przekątnej.

Po promocji → **promowany srebrny generał**.
{{< /shogi-move >}}

### Pion · 歩 (P)

{{< shogi-move "pawn" "Pion · 歩 (P)" >}}
Idzie o jedno pole prosto naprzód. Bije w ten sam sposób.

Po promocji → **tokin**. Promocja jest obowiązkowa w ostatnim rzędzie.
{{< /shogi-move >}}

### Smoczy król · 龍 (+R)

{{< shogi-move "dragonKing" "Smoczy król · 龍 (+R)" >}}
Porusza się wzdłuż rzędów i kolumn o dowolną liczbę pól. Może też wykonać jeden krok po skosie.

Po zbiciu trafia do ręki przeciwnika jako **wieża**.
{{< /shogi-move >}}

### Smoczy koń · 馬 (+B)

{{< shogi-move "dragonHorse" "Smoczy koń · 馬 (+B)" >}}
Porusza się po przekątnej o dowolną liczbę pól. Może też wykonać jeden krok w pionie lub poziomie.

Po zbiciu trafia do ręki przeciwnika jako **goniec**.
{{< /shogi-move >}}

### Promowany srebrny generał · 全 (+S)

{{< shogi-move "gold" "Promowany srebrny generał · 全 (+S)" >}}
Porusza się jak złoty generał, o jedno pole w dowolnym kierunku z wyjątkiem ruchów ukośnie w tył.

Po zbiciu trafia do ręki przeciwnika jako **srebrny generał**.
{{< /shogi-move >}}

### Tokin · と (+P)

{{< shogi-move "gold" "Tokin · と (+P)" >}}
Porusza się jak złoty generał, o jedno pole w dowolnym kierunku z wyjątkiem ruchów ukośnie w tył.

Po zbiciu trafia do ręki przeciwnika jako **pion**.
{{< /shogi-move >}}

## Więcej informacji

[Historia i przykłady w Wikipedii](https://en.wikipedia.org/wiki/Minishogi)
