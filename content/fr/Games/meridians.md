---
title: Meridians
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: "Meridians 114 – chemins, survie des groupes et choix des couleurs."
weight: 210
---

Meridians, de Kanare Kato, est un jeu d’élimination. Le premier format de Little Golem utilise le plateau de 114 intersections et la règle d’échange. Les pierres posées aux intersections ne bougent jamais. Des pierres voisines de même couleur forment un groupe, tout comme une pierre isolée. Un chemin relie deux groupes distincts de même couleur en ligne droite par une ou plusieurs intersections libres. Un groupe vit si l’une de ses pierres possède un tel chemin.

Le premier joueur pose une pierre blanche puis une noire. Le second choisit de garder les Noirs ou de prendre les Blancs. Les Blancs jouent ensuite. La deuxième pierre de chaque couleur doit voir la première à travers au moins un point vide, sans lui être adjacente.

À chaque tour normal, retirez les groupes adverses morts puis posez une pierre sur une intersection libre visible le long d’une ligne depuis une de vos pierres sans adversaire entre les deux. Un groupe menacé dispose d’un tour pour rétablir un chemin ou rejoindre un groupe vivant. Si aucune pose n’est possible, vous devez passer votre tour (**Pass**). Sinon, vous devez jouer. Après l’ouverture, qui n’a plus de pierres perd. Territoire et prisonniers ne comptent pas.

Sélectionnez les points sur le plateau puis envoyez le coup comme d’habitude. À l’ouverture, choisissez le point clair puis le sombre. Le choix des couleurs se fait sur le plateau. Vous pouvez annuler avant l’envoi.

Les robots utilisent la méthode testée « guarded Biased MCTS ». L’équilibre de l’ouverture et le niveau face aux humains sont encore à l’étude. Les niveaux ne correspondent pas à des classements humains.

[Règles de l’éditeur](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/Meridians_EN.pdf?v=1693585479). Kanare a autorisé l’adaptation sur Little Golem.

![Plateau de Meridians à 114 intersections avec des groupes clairs et sombres](/games/meridians-board.png)

*Meridians utilise 114 intersections. Les pierres restent en place tandis que les chemins entre groupes apparaissent ou disparaissent.*

## L’ouverture pas à pas

1. Le premier joueur choisit le point blanc puis le point noir et envoie les deux placements en un seul coup d’ouverture.
2. Le second choisit **Garder les couleurs (noir)** ou **Échanger les couleurs (blanc)** puis valide. Le premier garde les Blancs sans échange. En cas d’échange, le second prend les Blancs sans déplacer les pierres.
3. **Les Blancs jouent ensuite** leur deuxième pierre, puis les Noirs la leur. Chaque deuxième pierre doit être séparée de la première par au moins un point vide sur une ligne dégagée. Elles ne peuvent être voisines.

## Survie des groupes

Un groupe a besoin d’un chemin vers un **autre groupe de sa couleur**. Deux pierres de même couleur séparées par un point vide se soutiennent. Deux pierres voisines seules forment un seul groupe et ne se soutiennent pas. Une pierre intermédiaire bloque le chemin. Voir une autre partie du même groupe ne suffit pas.

En jeu normal, vous pouvez poser une pierre à côté d’une des vôtres. Une ligne droite dégagée vers une pierre amie suffit. Les conditions de pose et de survie diffèrent.

Si l’adversaire coupe le dernier chemin d’un groupe, vous avez un tour pour rétablir un chemin ou relier le groupe à un groupe vivant. S’il reste mort, il est retiré au début du prochain tour adverse. Little Golem effectue ce calcul à la fin de votre tour de sauvetage pour que l’adversaire voie déjà le résultat. L’ouverture spéciale installe les deux couleurs avant les retraits ordinaires.

## Envoyer et corriger un coup

Choisir un point ou une couleur n’envoie rien. Vérifiez le coup puis sélectionnez **Envoyer le coup**. Le choix de couleur précise « Garder » ou « Échanger ». Annulez avant l’envoi pour modifier. Le plateau gère les poses autorisées et les retraits. On ne peut passer que si aucune pose n’est possible. Vous pouvez aussi abandonner.

## Formats et adversaires informatiques

Le plateau standard compte **114 intersections**. La règle d’échange s’applique à l’ouverture. Dans « Sous-variante », **Petit · 5/6** et **Grand · 7/8** changent la taille sans modifier les règles. GolemBot One à Five sont inscrits pour les essais. Leurs niveaux ne sont pas étalonnés sur les classements humains. L’analyse automatique des parties terminées n’est pas encore proposée.
