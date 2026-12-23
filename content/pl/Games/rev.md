---
title: Reversi
date: 2026-07-08
weight: 280
description: Gra strategiczna z odwracaniem krążków na planszach różnej wielkości.
---

Reversi to gra strategiczna dla dwóch osób z czarnymi i białymi krążkami. Zaczyna czarny.

## Zasady

Na czterech środkowych polach kwadratowej planszy leżą dwa czarne i dwa białe krążki. Krążki tego samego koloru sąsiadują po skosie.

W każdej turze połóż jeden własny krążek na wolnym polu. Musisz zamknąć co najmniej jedną prostą linię krążków rywala. Między nowym a innym własnym krążkiem musi leżeć w poziomie, pionie lub po skosie co najmniej jeden krążek rywala.

Odwróć na swój kolor wszystkie zamknięte krążki rywala.

Jeśli możesz dołożyć krążek, musisz to zrobić. W przeciwnym razie wybierz **Pass**. Gdy żadna strona nie może dołożyć, partia się kończy.

Wygrywa ten, kto ma więcej krążków na planszy. Przy równej liczbie pada remis.

## Warianty na Little Golem

| Wariant | Plansza |
| --- | --- |
| Rozmiar 6×6 | 6×6 |
| Rozmiar 8×8 | 8×8 |
| Rozmiar 10×10 | 10×10 |
| Rozmiar 12×12 | 12×12 |

Dla wszystkich czterech rozmiarów dostępne są też **Narożnik** (jedno zablokowane pole w każdym rogu) i **Romb** (po trzy). W standardowym wariancie 8×8 możesz zamiast tego wybrać pełną planszę 14×14, 16×16, 18×18 lub 20×20.

### Antireversi

W rozmiarze 8×8 wybierz **Antireversi**. Nadal musisz zagrać, gdy jest to możliwe, i odwrócić wszystkie zamknięte krążki. Na koniec wygrywa ten, kto ma **mniej krążków**. Równa liczba oznacza remis. Wariant ma osobny ranking.

### HexReversi

![Ustawienie początkowe HexReversi z dozwolonymi ruchami zaznaczonymi jasnozielonym kolorem](/games/hexreversi.png)

Sześć krążków otacza otwór w środku, a dwa kolejne leżą poza tym pierścieniem. Każdy bok planszy ma sześć pól. Można zamykać krążki w sześciu prostych kierunkach. Otwór przerywa linię, więc nie da się przez niego odwracać krążków. Obowiązuje zwykła reguła pasowania. Wygrywa ten, kto na koniec ma więcej krążków.

## Odnośniki

- [Othello w BoardGameGeek](https://boardgamegeek.com/boardgame/2389/othello)

- [Reversi w Wikipedii](https://en.wikipedia.org/wiki/Reversi)
