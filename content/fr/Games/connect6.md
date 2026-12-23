---
title: Connect6
date: 2021-07-26
weight: 70
description: Connect6 présenté en 2003 par le professeur I-Chen Wu
---

## Règles
Les règles très simples de Connect6 sont proches de celles du gomoku traditionnel.

- Deux joueurs utilisent des pierres noires et blanches, comme au go et au gomoku. Les Noirs commencent, puis les Blancs jouent.
- Le plateau carré est quadrillé et chaque intersection peut recevoir une pierre. En théorie, toute taille entière à partir de 1 × 1 convient, et même un plateau infini. Les petits plateaux limitent la stratégie et en dessous de 6 × 6 la partie est forcément nulle. Un plateau immense ou infini est peu pratique. Un plateau de go de 19 × 19 convient bien. Pour une partie plus longue et plus exigeante, essayez le format 59 × 59 en réunissant neuf plateaux de go en carré et en utilisant les jointures comme lignes supplémentaires.
- Les Noirs posent d’abord une pierre sur une intersection. Puis les Blancs et les Noirs posent à tour de rôle deux pierres sur deux intersections libres distinctes.
- Le premier à aligner au moins six pierres horizontalement, verticalement ou en diagonale gagne. Le gomoku traditionnel exige exactement cinq pierres.

Selon le professeur Wu, limiter les Noirs à une pierre au premier tour équilibre assez bien le jeu. Au gomoku et à Puissance 4, l’avantage important du premier joueur a été démontré. Connect6 pourrait se passer de compensation supplémentaire.

![](/games/connect6.png)
## Sur Little Golem

Les Noirs ouvrent au centre du plateau de 19 × 19 intersections. Selon l’ouverture choisie, les Blancs marquent zéro, une ou deux intersections libres en plus de leurs deux pierres. Les Noirs ne peuvent pas jouer sur les intersections marquées au tour suivant. La restriction disparaît ensuite. Après 114 tours sans vainqueur, la partie est nulle.

## Liens

- [Wikipédia](https://en.wikipedia.org/wiki/Connect6) – règles et histoire
- [Board Game Geek](https://boardgamegeek.com/boardgame/22847/connect6)
