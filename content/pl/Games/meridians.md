---
title: Meridians
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: Meridians 114 – połączenia, przetrwanie grup i wybór koloru.
weight: 210
---

Meridians autorstwa Kanare Kato to gra eliminacyjna. W pierwszym wariancie na Little Golem gra się na planszy ze 114 przecięciami. Obowiązuje reguła zamiany. Kamienie kładzie się na przecięciach i nigdy nie przesuwa. Sąsiednie własne kamienie tworzą grupę, także pojedynczy kamień jest grupą. Ścieżka łączy różne własne grupy w linii prostej przez co najmniej jedno wolne przecięcie. Grupa żyje, jeśli co najmniej jeden jej kamień ma taką ścieżkę.

Pierwszy gracz kładzie biały i czarny kamień. Drugi może zachować kolory (biały zostaje u pierwszego) lub je zamienić (biały trafia do drugiego). Potem rusza biały. Drugi kamień każdego koloru musi widzieć pierwszy przez co najmniej jeden wolny punkt i nie może z nim sąsiadować.

Na początku normalnej tury usuń wszystkie martwe grupy rywala. Następnie połóż własny kamień na wolnym przecięciu widocznym od własnego kamienia wzdłuż linii siatki, bez kamienia rywala po drodze. Zagrożona grupa ma jedną własną turę na odzyskanie ścieżki lub dołączenie do żywej grupy. Tylko gdy nie można położyć kamienia, trzeba spasować. Kto po otwarciu nie ma już kamieni, przegrywa. Terytorium i jeńcy się nie liczą.

Wybierz punkty na planszy i wyślij ruch jak zwykle. W otwarciu wybierz najpierw punkt dla białego, potem dla czarnego. Wyboru koloru dokonujesz na planszy. Do chwili wysłania możesz anulować ruch.

Komputerowi przeciwnicy używają przetestowanej metody „guarded Biased MCTS”. Nadal badamy równowagę otwarcia i siłę gry w porównaniu z ludźmi. Poziomy nie odpowiadają rankingom ludzi.

[Zasady wydawcy](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/Meridians_EN.pdf?v=1693585479). Kanare zatwierdził implementację na Little Golem.

![Plansza Meridians ze 114 przecięciami oraz grupami jasnych i ciemnych kamieni](/games/meridians-board.png)

*Meridians ma 114 przecięć. Kamienie nie zmieniają położenia, a ścieżki między grupami powstają lub znikają.*

## Otwarcie krok po kroku

1. Pierwszy gracz wybiera punkt dla białego, potem dla czarnego. Wyślij oba razem jako ruch otwierający.
2. Drugi wybiera **Zachowaj kolory (czarne)** lub **Zamień kolory (białe)** i wysyła decyzję. Przy zachowaniu białe zostają u pierwszego gracza, przy zamianie dostaje je drugi. Kamienie pozostają na miejscu.
3. **Ruch białego**. Biały kładzie drugi kamień, potem czarny. Między pierwszym a drugim kamieniem tego samego koloru musi być na wolnej linii co najmniej jeden pusty punkt. Nie mogą sąsiadować.

## Przetrwanie grup

Grupa potrzebuje ścieżki do **innej własnej grupy**. Dwa własne kamienie z wolnym punktem pomiędzy wspierają się nawzajem. Dwa bezpośrednio sąsiadujące kamienie same tworzą jedną grupę i nie wspierają się. Kamień po drodze blokuje ścieżkę. Widoczność innej części tej samej grupy nie wystarczy.

W normalnej grze można położyć kamień obok własnego. Wystarczy wolna prosta linia do własnego kamienia. Warunki dołożenia i przetrwania są różne.

Jeśli rywal przetnie ostatnią ścieżkę grupy, masz jeden ruch na przywrócenie ścieżki lub połączenie z żywą grupą. Jeśli grupa pozostanie martwa, znika na początku następnej tury rywala. Little Golem oblicza to na koniec Twojego ruchu ratunkowego, więc rywal widzi już oczyszczoną pozycję. Normalne usuwanie zaczyna się dopiero po specjalnym dwukolorowym otwarciu.

## Wysyłanie i poprawianie ruchów

Sam wybór punktu lub koloru nie wysyła ruchu. Sprawdź przygotowany ruch i wybierz **Wyślij ruch**. Przy wyborze koloru widzisz wyraźnie „Zachowaj” lub „Zamień”. Aby zmienić decyzję, anuluj przed wysłaniem. Plansza sprawdza poprawność ustawienia i usuwa grupy. **Pass** jest dostępny tylko wtedy, gdy nie można położyć kamienia. Możesz też poddać partię.

## Formaty i komputerowi przeciwnicy

Standardowa plansza ma **114 punktów** i stosuje regułę zamiany. W opcji „Podwariant” ustawienia **Mały · 5/6** lub **Duży · 7/8** zmieniają tylko rozmiar. W partiach próbnych możesz wybrać jeden z pięciu botów, od GolemBot One do GolemBot Five. Ich poziomy nie odpowiadają rankingom graczy. Obecnie brak automatycznej analizy zakończonych partii.
