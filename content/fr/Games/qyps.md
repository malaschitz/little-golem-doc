---
title: QYPS
date: 2021-07-26
weight: 270
description: Jeu inventé par Richard Malaschitz en 2016
lastmod: 2026-10-30
---

## Règles

On joue sur un plateau triangulaire avec des pions spéciaux. Chaque pion a une face blanche et une noire et porte deux couleurs différentes. Toute taille de plateau convient.

![QYPS dans l'application Little Golem](/games/qyps-app.png)

![](/games/qyps01.png)

- Le nombre de couleurs est égal à la taille du plateau plus un.
- Toutes les combinaisons de couleurs sont présentes.
- Il y a autant de pions que de cases.
- La capacité du chevalet dépend du plateau (3 pour la taille 5, 5 pour la taille 8).
- Chacun reçoit ses pions sur son chevalet. On choisit ensuite `swap` ou `noswap`.
- Vous pouvez jouer plusieurs pions par tour, dont au moins un de votre chevalet.
- Les pions utilisés doivent former un seul chemin continu. Il peut inclure des pions nouvellement posés et d’autres déjà sur le plateau.
- Ils doivent tous avoir au moins une couleur en commun.
- Après le coup, les deux chevalets sont regarnis depuis le sac.

![](/games/qyps02.png)

Vous pouvez utiliser des pions déjà en jeu et choisir un pion adverse utilisé à retourner de votre côté. Si tous les pions utilisés sont alignés, tous les pions adverses de la ligne passent de votre côté.

![](/games/qyps03.png)

Le résultat est évalué quand le plateau est plein. Le but est de finir avec un groupe connecté touchant les trois côtés du triangle. Little Golem marque d’un `+` les coups qui créent cette connexion.

![](/games/qyps04.png)
