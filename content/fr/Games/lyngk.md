---
title: LYNGK
date: 2026-07-08
weight: 200
description: "Un jeu d’empilement du projet GIPF où les joueurs s’attribuent des couleurs."
---

LYNGK est un jeu de stratégie abstrait pour deux de Kris Burm. Little Golem propose la variante `Stack6`.

## Mise en place

Le plateau est rempli au hasard de pions blancs, noirs, rouges, bleus, verts et gris. Le gris reste neutre et ne peut pas être revendiqué.

Les Blancs commencent.

## Attribution des couleurs

Chacun peut revendiquer jusqu’à deux couleurs autres que le gris. Une couleur ne peut appartenir qu’à un joueur.

Revendiquez une couleur en jouant ou en passant. Toutes les piles surmontées de cette couleur vous appartiennent alors.

## Mouvement

Déplacez une pile en ligne droite jusqu’à la première autre pile rencontrée. Vous pouvez traverser les cases libres mais pas sauter une pile.

Vous pouvez déplacer

- une pile dont le sommet est de l’une de vos couleurs,
- une pile dont le sommet est d’une couleur encore libre autre que le gris.

Posez la pile déplacée sur la pile d’arrivée.

La nouvelle pile ne peut contenir deux fois la même couleur, sauf le gris. Sur Little Golem, une pile compte au plus six pions.

Une pile dont la couleur n’a pas encore été attribuée ne peut pas se poser sur une pile plus haute.

Ne passez votre tour (**Pass**) que si aucun coup n’est possible.

## Victoire et décompte

En `Stack6`, former une pile de six pions surmontée d’une de vos couleurs donne la victoire immédiate.

Une fois quatre couleurs attribuées, si personne ne peut jouer, on compte les piles surmontées d’une couleur revendiquée. Les piles d’un à cinq pions valent respectivement 1, 10, 100, 1 000 et 10 000 points.

| Hauteur | Points |
| --- | --- |
| 1 | 1 |
| 2 | 10 |
| 3 | 100 |
| 4 | 1000 |
| 5 | 10000 |

Le score le plus élevé gagne. En cas d’égalité, la partie est nulle.

## Variante sur Little Golem

Little Golem propose `Stack6`.

## Liens

- [Board Game Geek](https://boardgamegeek.com/boardgame/217083/lyngk)
