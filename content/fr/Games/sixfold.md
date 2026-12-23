---
title: Sixfold
date: 2026-03-20
weight: 300
description: "Un jeu abstrait pour deux avec six couleurs et six formes sur un plateau aléatoire de 36 cases."
---

## Sixfold

Sixfold est un jeu abstrait de connexion et de regroupement pour deux joueurs. Le plateau compte 36 cases jouables. Les 36 pions uniques combinent chacun une des 6 couleurs et une des 6 formes.

![](/games/sixfold01.png)

Il existe deux rôles.

- `Shapes` (formes)
- `Colors` (couleurs)

Le joueur des formes commence.

## Déroulement d’un tour

Au départ, le plateau est vide et 6 pions tirés au hasard sont proposés face visible.

Chaque tour comporte une action facultative suivie d’une pose obligatoire.

1. Vous pouvez déplacer un pion déjà en jeu en ligne droite selon la géométrie du plateau,
2. Posez ensuite un des pions proposés sur une case jouable libre.

Après la pose, complétez la sélection pour proposer à nouveau six pions tant que la pioche le permet.

## Plateaux aléatoires

La forme du plateau est tirée au sort à la mise en place et ne constitue pas une variante distincte.

La mise en place choisit une de ces 4 formes.

- `Square` – plateau de 6 × 6
- `Hex` – voisinage hexagonal à 6 directions, sans case centrale
- `Cross` – plateau de 7 × 7 sans les trois cases de chaque coin ni la case centrale
- `Triangle` – triangle isocèle de côté 8 à cases hexagonales, comme les plateaux triangulaires de WYPS

Les quatre formes ont exactement 36 cases actives.

## Mouvement

Si vous déplacez un pion avant la pose, il glisse en ligne droite jusqu’à rencontrer

- le bord du plateau,
- une case inactive,
- un autre pion.

Sur le carré et la croix, il y a 4 directions orthogonales.

Sur l’hexagone et le triangle, on suit les 6 directions de la grille hexagonale.

## Décompte des points

Le décompte se fait après la pose du dernier pion.

Les formes et les couleurs marquent séparément. Chaque groupe connecté de taille `N` rapporte le score suivant.

`N * (N - 1) / 2`

Le plus grand total gagne. En cas d’égalité, la partie est nulle.
