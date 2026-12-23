---
title: Sixfold
date: 2026-03-20
weight: 300
description: Abstrakcyjna gra dla dwóch osób z sześcioma kolorami i sześcioma kształtami na 36 polach. Kształt planszy jest losowany.
---

## Sixfold

Sixfold to abstrakcyjna gra dla dwóch osób polegająca na łączeniu elementów w grupy na 36 polach. Każda kombinacja jednego z sześciu kolorów i jednego z sześciu kształtów występuje dokładnie raz.

![](/games/sixfold01.png)

Gracze mają dwie różne role.

- `Shapes` (kształty)
- `Colors` (kolory)

Zaczyna gracz, który zbiera kształty.

## Przebieg tury

Na początku plansza jest pusta. Do wyboru jest 6 losowo dobranych odkrytych płytek.

Wykonaj kolejno następujące czynności.

1. Możesz przesunąć jedną z płytek na planszy w linii prostej.
2. Musisz wybrać jedną z odkrytych płytek i położyć ją na dozwolonym wolnym polu.

Uzupełnij wybór do 6 odkrytych płytek, o ile w zapasie są jeszcze płytki.

## Losowanie kształtu planszy

Kształt planszy jest losowany podczas przygotowania gry. Nie stanowi osobnego wariantu.

Gra toczy się na jednej z 4 plansz.

- `Square` – kwadrat o wymiarach 6×6 pól
- `Hex` – pola sześciokątne z sześcioma kierunkami sąsiedztwa, bez środkowego pola
- `Cross` – kwadrat 7×7 bez trzech pól w każdym rogu i bez pola środkowego
- `Triangle` – trójkąt równoramienny o boku 8 złożony z sześciokątnych pól, podobny do planszy WYPS

Na każdej planszy jest dokładnie 36 pól do gry.

## Ruch

Jeśli przed dołożeniem nowej płytki przesuwasz inną, ślizga się ona prosto aż do napotkania przeszkody.

- krawędź planszy
- pole wyłączone z gry
- inna płytka

Na kwadracie i krzyżu ruch jest możliwy w 4 kierunkach, poziomo i pionowo.

Na sześciokącie i trójkącie można się poruszać w 6 kierunkach wzdłuż siatki sześciokątnej.

## Punktacja

Po ułożeniu ostatniej płytki policzcie punkty.

Kształty i kolory punktuje się oddzielnie. Za każdą spójną grupę złożoną z `N` płytek przyznaje się punkty według wzoru

`N * (N - 1) / 2`

Wygrywa gracz z większą sumą punktów. Przy równej liczbie punktów partia kończy się remisem.
