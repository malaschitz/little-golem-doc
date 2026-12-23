---
title: Sixfold
date: 2026-03-20
weight: 300
description: Abstrakcyjna gra dla dwóch osób z sześcioma kolorami i sześcioma kształtami na 36 polach. Kształt planszy jest losowany.
---

## Sixfold

Sixfold to abstrakcyjna gra dla dwóch osób polegająca na łączeniu elementów w grupy na 36 polach. Każda kombinacja jednego z sześciu kolorów i jednego z sześciu kształtów występuje dokładnie raz.

![](/games/sixfold01.png)

Jeden gracz tworzy grupy kamieni o jednakowym kształcie, a drugi o jednakowym kolorze.

- `Shapes` (kształty)
- `Colors` (kolory)

Zaczyna gracz, który zbiera kształty.

## Przebieg tury

Na początku plansza jest pusta. Do wyboru jest sześć losowo dobranych, odkrytych kamieni.

Wykonaj kolejno następujące czynności.

1. Możesz przesunąć jeden z kamieni na planszy w linii prostej.
2. Musisz wybrać jeden z odkrytych kamieni i położyć go na dozwolonym wolnym polu.

Uzupełnij pulę do sześciu odkrytych kamieni, o ile są jeszcze kamienie w zapasie.

## Losowanie kształtu planszy

Kształt planszy jest losowany podczas przygotowania gry. Nie stanowi osobnego wariantu.

Do gry losuje się jedną z czterech plansz.

- `Square` – kwadrat o wymiarach 6×6 pól
- `Hex` – pola sześciokątne z sześcioma kierunkami sąsiedztwa, bez środkowego pola
- `Cross` – kwadrat 7×7 bez trzech pól w każdym rogu i bez pola środkowego
- `Triangle` – trójkąt równoramienny o boku 8 złożony z sześciokątnych pól, podobny do planszy WYPS

Na każdej planszy jest dokładnie 36 pól do gry.

## Ruch

Jeśli przed dołożeniem nowego kamienia przesuwasz inny, przesuń go w linii prostej aż do pierwszej przeszkody. Przeszkodami są

- krawędź planszy,
- pole wyłączone z gry lub
- inny kamień.

Na kwadracie i krzyżu ruch jest możliwy w 4 kierunkach, poziomo i pionowo.

Na sześciokącie i trójkącie można się poruszać w 6 kierunkach wzdłuż siatki sześciokątnej.

## Punktacja

Po ułożeniu ostatniego kamienia policzcie punkty.

Kształty i kolory punktuje się oddzielnie. Za każdą spójną grupę złożoną z `N` kamieni przyznaje się punkty według wzoru

`N * (N - 1) / 2`

Wygrywa gracz z większą sumą punktów. Przy równej liczbie punktów partia kończy się remisem.
