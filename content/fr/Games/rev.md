---
title: Reversi
date: 2026-07-08
weight: 280
description: "Un jeu de stratégie où l’on retourne des disques, sur plusieurs tailles de plateau."
---

Reversi est un jeu de stratégie pour deux avec des disques noirs et blancs. Les noirs commencent.

## Règles

Sur un plateau carré, quatre disques occupent le centre au départ, deux noirs sur une diagonale et deux blancs sur l’autre.

À chaque tour, posez un disque de votre couleur sur une case libre. Il doit encadrer au moins une ligne de disques adverses. Pour cela, le nouveau disque et un autre de votre couleur doivent entourer un ou plusieurs disques adverses à l’horizontale, à la verticale ou en diagonale.

Retournez tous les disques adverses encadrés pour qu’ils prennent votre couleur.

Passez si et seulement si aucun coup n’est possible. La partie se termine quand les deux joueurs sont bloqués.

Le joueur qui a le plus de disques sur le plateau gagne. En cas d’égalité, la partie est nulle.

## Variantes sur Little Golem

| Variante | Plateau |
| --- | --- |
| Taille 6x6 | 6x6 |
| Taille 8x8 | 8x8 |
| Taille 10x10 | 10x10 |
| Taille 12x12 | 12x12 |

Chacune des quatre tailles propose aussi **Coin** (une case inutilisable par coin) et **Losange** (trois par coin). À partir du 8×8 standard, vous pouvez également choisir un plateau complet de 14×14, 16×16, 18×18 ou 20×20.

### Antireversi

Choisissez **Antireversi** sous 8×8. Vous devez toujours jouer si possible et retourner tous les disques encadrés. Le joueur qui termine avec **le moins de disques** gagne. À égalité, la partie est nulle. Cette variante a son propre classement.

### HexReversi

![Ouverture de HexReversi avec les coups autorisés en vert clair](/games/hexreversi.png)

Six disques entourent le trou central et deux autres se trouvent au-delà de cet anneau. Chaque côté compte six cases. Cherchez des prises dans les six directions rectilignes. Le trou interrompt les lignes et empêche de prendre à travers lui. La règle de passe habituelle s’applique. Le plus grand nombre de disques gagne.

## Liens

- [Othello sur BoardGameGeek](https://boardgamegeek.com/boardgame/2389/othello)

- [Reversi sur Wikipédia](https://en.wikipedia.org/wiki/Reversi)
