---
title: Gomoku
date: 2021-07-26
weight: 160
description: Jeu classique de la Chine antique
---

Le gomoku, ou « cinq en ligne », est un jeu de stratégie abstrait connu sous divers noms dans plusieurs pays. On y joue traditionnellement avec des pierres de go noires et blanches sur un goban. Comme on ne déplace ni ne retire normalement les pierres, un crayon et du papier suffisent aussi.

![Gomoku dans l'application Little Golem](/games/gmk-app.png)

## Règles

Les Noirs commencent. À tour de rôle, posez une pierre de votre couleur sur une intersection libre. Le premier à aligner cinq pierres consécutives à l’horizontale, à la verticale ou en diagonale gagne.

## Variantes

### Gomoku

- Plateau de 19 × 19.
- La première pierre noire est toujours au centre.
- La deuxième pierre noire doit se trouver hors de la zone interdite indiquée dans l’application.
- Un alignement de cinq pierres ou plus gagne.
- Après 150 coups sans gagnant, Little Golem déclare la partie nulle.

![](/games/gmk01.png)

### Gomoku Pro

- Plateau de 15 × 15.
- Le premier joueur pose 1, 2, 3, 4 ou 5 pierres.
- Les couleurs alternent en commençant par le noir.
- Le second joueur peut accepter les couleurs ou jouer `swap` pour les échanger.
- Après l’ouverture et l’échange éventuel, chacun pose une pierre par tour.
- Un alignement de cinq pierres ou plus gagne.
- Pas de partie nulle. Si le joueur au trait ne peut plus former de ligne de cinq où que ce soit, il perd.

![](/games/gmk02.png)

### Gomoku Pro 9 × 9

Le Gomoku Pro 9 × 9 reprend les règles Pro sur un plateau de 9 × 9. Sur l’image, les Noirs gagnent.

![](/games/gmk03.png)

### Parties de Renju enregistrées

Les parties enregistrées de Renju sur 15 × 15 utilisent l’ouverture Taraguchi-10. Les Noirs gagnent avec exactement cinq pierres. Les lignes plus longues, doubles quatre et doubles trois font l’objet de restrictions. Les Blancs gagnent avec cinq pierres ou plus. Une fois les six premières pierres posées, chacun peut passer son tour (**Pass**). Deux passes consécutives donnent la nulle.

## Liens

[Wikipédia](https://en.wikipedia.org/wiki/Gomoku#Tournament_Opening_Rules)
