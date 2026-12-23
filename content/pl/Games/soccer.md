---
title: StreetSoccer
date: 2021-07-26
weight: 320
description: ''
lastmod: 2026-10-30
---

StreetSoccer to piłkarska gra planszowa dla dwóch osób autorstwa Corné van Moorsela. Little Golem zachowuje przebieg rozgrywki znany z wersji online w Javie.

![StreetSoccer w aplikacji Little Golem](/games/soccer-app.png)

## Przygotowanie

Żółci zaczynają przy dolnej bramce, a czerwoni przy górnej. Każda drużyna składa się z pięciu zawodników, w tym bramkarza. Bramkarz i jeden zawodnik z pola już stoją na boisku. Ustawienie drużyn zajmuje dwie tury.

- Żółci ustawiają trzech pozostałych zawodników na dozwolonych wolnych polach.
- Czerwoni ustawiają trzech pozostałych zawodników na dozwolonych wolnych polach.
- Każda drużyna musi ustawić co najmniej jednego zawodnika na połowie przeciwnika.
- Koło środkowe pozostaje puste.
- Dwa pola bramkarskie przed własną bramką są zarezerwowane dla bramkarza, chyba że znajduje się tam piłka.

Następnie żółci rozpoczynają grę. Zasięg pierwszego kopnięcia to różnica między większą a mniejszą liczbą oczek na dwóch kościach. Przy dublecie rzut się powtarza. Podczas rozpoczęcia ustala się tylko pozycję piłki. Nie można wtedy zdobyć gola.

## Przebieg tury

W każdej kolejnej turze Little Golem losuje liczbę od 1 do 6. Przesuń jednego ze swoich pięciu zawodników o dokładnie tyle kroków w pionie lub poziomie. Między krokami możesz zmieniać kierunek. Nie wolno przechodzić przez zajęte pola.

Jeśli zawodnik dotrze do piłki przed ostatnim krokiem, zatrzymuje się i kopie piłkę. Pozostałe kroki wyznaczają zasięg kopnięcia. Little Golem oblicza wszystkie dozwolone pola docelowe piłki.

## Ruch piłki

Piłka może poruszać się w ośmiu kierunkach, prosto lub po skosie. Przy jednym kopnięciu może raz zmienić kierunek z prostego na ukośny lub odwrotnie. Nie wolno przerzucać jej nad zawodnikami przeciwnika.

Gdy piłka dotrze do kolegi z drużyny, ten od razu podaje ją dalej. Pozostały zasięg liczy się od jego pola. Możesz wybrać nowy kierunek i ponownie raz go zmienić. Tak wykonuje się podania.

Przeciwnik musi mieć możliwość dotarcia do piłki. Little Golem odrzuca ruchy, które blokują mu do niej dostęp.

## Gole i wznowienie gry

Gol pada, gdy piłka przekroczy linię końcową przeciwnika w obrębie bramki. Na Little Golem bramka obejmuje cztery środkowe kolumny. Ostatnie pole przed linią musi być jednym z dwóch pól bezpośrednio przed bramką.

Po golu grę wznawia drużyna, która straciła bramkę. W następnej turze ustawia bramkarza na jednym z dwóch pól bramkarskich i wykonuje wykop. Obowiązuje rzut od 2 do 6 oczek.

## Koniec meczu i punkty turniejowe

Regulaminowy czas gry kończy się po 52 ruchach. Wygrywa drużyna, która prowadzi. Przy remisie rozgrywa się najwyżej 20 dodatkowych ruchów. Pierwszy gol natychmiast kończy dogrywkę. Jeśli w dogrywce nie padnie gol, wygrywa zespół, który strzelił ostatnią bramkę. Bezbramkowy mecz kończy się remisem.

Punktacja turniejowa jest zgodna z dotychczasowym systemem StreetSoccer.

- Wygrana w regulaminowym czasie – 5 punktów dla zwycięzcy i 0 dla przegranego.
- Wygrana w dogrywce – 4 punkty dla zwycięzcy i 1 dla przegranego.
- Remis z bramkami – 3 punkty dla zespołu, który strzelił ostatnią bramkę, i 2 dla przeciwnika.
- Remis bezbramkowy – po 2 punkty.

## Zapis ruchów

Zapis ruchów jest zgodny z wersją w Javie.

- `Pabcdef` oznacza ustawienie trzech zawodników.
- `Bxy` oznacza rozpoczęcie meczu.
- `Mabcd` oznacza sam ruch zawodnika.
- `Mabcd|Bxy` oznacza ruch zakończony kopnięciem piłki.
- `Pxy|Buv` oznacza ustawienie bramkarza i wykop po golu.

## Odnośniki

- [Board Game Geek](https://boardgamegeek.com/boardgame/3421/streetsoccer)
