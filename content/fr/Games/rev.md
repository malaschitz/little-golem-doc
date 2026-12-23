---
title: Reversi
date: 2026-07-08
weight: 280
description: "Un jeu de stratégie où l’on retourne des pions, sur plusieurs tailles de plateau."
---

Reversi est un jeu de stratégie pour deux avec des pions noirs et blancs. Les Noirs commencent.

## Règles

Sur un plateau carré, quatre pions occupent le centre au départ, deux noirs sur une diagonale et deux blancs sur l’autre.

À chaque tour, posez un pion de votre couleur sur une case libre. Il doit encadrer au moins une ligne de pions adverses. Pour cela, le nouveau pion et un autre de votre couleur doivent entourer un ou plusieurs pions adverses à l’horizontale, à la verticale ou en diagonale.

Retournez tous les pions adverses encadrés pour qu’ils prennent votre couleur.

Ne passez votre tour (**Pass**) que si aucun coup n’est possible. La partie se termine quand les deux joueurs sont bloqués.

Le joueur qui a le plus de pions sur le plateau gagne. En cas d’égalité, la partie est nulle.

## Variantes sur Little Golem

| Variante | Plateau |
| --- | --- |
| Taille 6 × 6 | 6 × 6 |
| Taille 8 × 8 | 8 × 8 |
| Taille 10 × 10 | 10 × 10 |
| Taille 12 × 12 | 12 × 12 |

Chacune des quatre tailles propose aussi **Coin** (une case inutilisable par coin) et **Losange** (trois par coin). À partir du 8 × 8 standard, vous pouvez également choisir un plateau complet de 14 × 14, 16 × 16, 18 × 18 ou 20 × 20.

### Antireversi

Choisissez **Antireversi** sous 8 × 8. Vous devez toujours jouer si possible et retourner tous les pions encadrés. Le joueur qui termine avec **le moins de pions** gagne. À égalité, la partie est nulle. Cette variante a son propre classement.

### HexReversi

![Ouverture de HexReversi avec les coups autorisés en vert clair](/games/hexreversi.png)

Six pions entourent le trou central et deux autres se trouvent au-delà de cet anneau. Chaque côté compte six cases. Cherchez des prises dans les six directions rectilignes. Le trou interrompt les lignes et empêche de prendre à travers lui. La règle de passe habituelle s’applique. Le joueur qui a le plus de pions gagne.

## Liens

- [Othello sur BoardGameGeek](https://boardgamegeek.com/boardgame/2389/othello)

- [Reversi sur Wikipédia](https://en.wikipedia.org/wiki/Reversi)
