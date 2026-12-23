---
title: Quantum Control
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: Quantum Control – ustawianie, bicie i punktacja siedmiu obszarów.
weight: 260
---

Quantum Control, którego autorami są Néstor Romeral Andrés i Kanare Kato, ma 49 dostępnych pól w siedmiu obszarach po 7 pól i 12 niedostępnych luk. Czarny najpierw kładzie jeden kamień. Potem obaj gracze na przemian kładą po dwa kamienie, zaczynając od białego. Dopóki wolne pola są w kilku obszarach, każdą parę trzeba rozdzielić między dwa obszary. Po zapełnieniu wszystkich 49 pól biały zaczyna fazę bicia.

Aby zbić, skocz w jednym z sześciu kierunków dokładnie o tyle pól, ilu własnych sąsiadów ma kamień **przed** ruchem, również za granicami obszarów. Bez własnych sąsiadów kamień nie może się ruszyć. Na polu docelowym musi być kamień rywala, który usuwasz. Możesz przeskakiwać kamienie i luki. Każda luka liczy się jako jedno pole.

W fazie bicia można spasować nawet przy możliwym biciu. Dwa kolejne pasy lub brak możliwości bicia u obu stron kończą partię. Obszar zdobywa gracz, któremu zostało w nim więcej kamieni. Puste i remisowe obszary nie liczą się dla nikogo. Wygrywa gracz z większą liczbą obszarów. Przy równości decyduje ostatnie bicie. Pierwszy format na Little Golem używa zwykłego ustawiania bez Blitza i zamiany kolorów.

Wskaż pola, na których chcesz położyć kamienie, lub pole początkowe i docelowe bicia. Wyślij ruch jak zwykle. Przed wysłaniem możesz go anulować. Pasowanie jest możliwe tylko w fazie bicia.

Komputerowi rywale używają osobno przetestowanego, rozszerzonego przeszukiwania alfa-beta. Najwyższy poziom ma głębokość 12, limit 200 000 węzłów i sprawdzany w trakcie obliczeń limit 2 sekund. Niższe poziomy nie są dopasowane do rankingów ludzi. Ta implementacja botów nie obejmuje osobnej analizy zakończonych partii.

[Zasady wydawcy](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/QuantumControl_QuantumLeap_EN.pdf?v=1782373284). Richard potwierdził porozumienie z Néstorem dotyczące implementacji.

![Plansza Quantum Control z siedmioma obszarami, ciemnymi lukami i kamieniami obu kolorów](/games/qcontrol-board.png)

*O partii decyduje siedem obszarów. Ciemne luki liczą się do długości skoku, ale nie można ich zajmować.*

## Ustawianie krok po kroku

1. Czarny kładzie **jeden** kamień na dowolnym polu.
2. Biały kładzie **dwa**, potem czarny dwa i tak dalej na przemian.
3. Gdy przynajmniej dwa obszary mają wolne pola, kamienie muszą trafić do różnych obszarów. Tylko gdy wszystkie wolne pola są w tym samym obszarze, oba mogą tam trafić.
4. Po zajęciu 49 pól czarny ma 25, a biały 24 kamienie. **Biały zaczyna fazę bicia**, mimo że czarny pierwszy kładł kamień.

W zwykłej fazie ustawiania zabronione są pasowanie i zamiana kolorów. Dwanaście ciemnych luk między siedmioma obszarami zawsze pozostaje pustych.

## Przykład bicia

Przy dwóch własnych sąsiadach kamień musi skoczyć dokładnie o dwa pola w jednym z sześciu prostych kierunków na kamień rywala. Pojedynczy krok lub puste pole docelowe są niedozwolone. Usuń kamień rywala i zajmij jego pole. Kamienie po drodze nie blokują skoku. Luki wliczają się do odległości, ale nie mogą być celem. Policz własnych sąsiadów **przed** ruchem, również za granicami obszarów. Bez nich kamień nie może się ruszyć. Każde bicie zabiera dokładnie jeden kamień. Nie ma wielokrotnego bicia.

## Pasowanie, koniec gry i punktacja

W fazie bicia możesz spasować nawet wtedy, gdy możesz bić. Jeśli nie można bić, musisz spasować. Bicie zeruje licznik pasów. Po dwóch kolejnych pasach lub gdy nikt już nie może bić, partia się kończy.

Trzy białe kamienie przeciw dwóm czarnym dają obszar białemu. Przy jednym kamieniu każdej strony lub braku kamieni obszar pozostaje neutralny. Cztery obszary wygrywają z trzema, niezależnie od łącznej liczby kamieni. Przy remisie wygrywa ten, kto **bił ostatni**. Pasowanie tego nie zmienia.

## Wysyłanie i poprawianie ruchów

Przy ustawianiu wybierz wolne pole i ewentualnie drugie. Aby zbić, wybierz swój kamień, potem cel. Sam wybór niczego nie wysyła. Sprawdź ruch i wybierz **Wyślij ruch** albo anuluj, by wybrać ponownie. **Pass** jest dostępny tylko w fazie bicia. Wyślij pas jak każdy inny ruch. Możesz też poddać partię.

## Formaty i komputerowi przeciwnicy

Przy opcji **Losowe ustawienie** serwer wykonuje dozwoloną sekwencję ustawiania i partia zaczyna się w powstałej pozycji. W przeciwnym razie gracze sami ustawiają kamienie.

Obowiązuje standardowe Quantum Control bez Blitza i zamiany kolorów. Quantum Leap to osobna gra z innymi zasadami. W partiach próbnych możesz wybrać jeden z pięciu botów, od GolemBot One do GolemBot Five. Ich poziomy nie odpowiadają rankingom graczy. Obecnie nie ma analizy zakończonych partii.
