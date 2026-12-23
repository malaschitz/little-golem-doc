---
title: QYPS
date: 2021-07-26
weight: 270
description: Jeu inventé par Richard Malaschitz en 2016
lastmod: 2026-10-30
---

## Règles

On joue sur un plateau triangulaire avec des tuiles spéciales. Chaque tuile a une face blanche et une noire et porte deux symboles de couleurs différentes. Toute taille de plateau convient.

![QYPS dans l'application Little Golem](/games/qyps-app.png)

![](/games/qyps01.png)

- Le nombre de couleurs est égal à la taille du plateau plus un.
- Toutes les combinaisons de couleurs sont présentes.
- Il y a autant de tuiles que de cases.
- La capacité du chevalet dépend du plateau (3 pour la taille 5, 5 pour la taille 8).
- Chacun reçoit ses tuiles sur son chevalet. On choisit ensuite `swap` ou `noswap`.
- Vous pouvez jouer plusieurs tuiles par tour, dont au moins une de votre chevalet.
- Les tuiles utilisées doivent former un seul chemin continu. Il peut inclure des tuiles nouvellement posées et d’autres déjà sur le plateau.
- Elles doivent toutes avoir au moins une couleur en commun.
- Après le coup, les deux chevalets sont regarnis depuis le sac.

![](/games/qyps02.png)

Si le chemin change de direction, vous pouvez retourner à votre couleur une des tuiles adverses utilisées. En ligne droite, toutes les tuiles adverses du chemin passent à votre couleur.

![](/games/qyps03.png)

Le résultat est évalué quand le plateau est plein. Le but est de finir avec un groupe connecté touchant les trois côtés du triangle. Little Golem marque d’un `+` les coups qui créent cette connexion.

![](/games/qyps04.png)
