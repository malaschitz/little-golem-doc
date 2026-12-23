---
title: Slither
date: 2021-07-26
weight: 310
description: "Un jeu de connexion dynamique pour deux de Corey L. Clark avec une variante avancée."
lastmod: 2026-10-30
---

## Slither (par Corey L. Clark)

Slither est un jeu de connexion dynamique pour deux, les Blancs et les Noirs. Il a été conçu pour résoudre simplement les croisements et les impasses sur un plateau carré. Advanced Slither répond à certaines difficultés du jeu de haut niveau.

Aucune des deux versions ne permet de partie nulle. **Corey L. Clark** a créé Slither en 2010 puis l’a remanié en 2018 avec **Advanced Slither**.

Les deux versions offrent aux débutants de riches énigmes tactiques et stratégiques avec très peu de règles.

---

Little Golem propose les formats 9 × 9 et 13 × 13 avec le même objectif de connexion.

## Règles

### Matériel

Prévoyez un plateau carré et deux couleurs de pierres, assez pour que chacun couvre la moitié du plateau. Vous pouvez aussi marquer les bords de chaque joueur.

### Objectif

Reliez vos deux bords par une chaîne ininterrompue de pierres voisines horizontalement ou verticalement. Les Noirs relient le haut et le bas, les Blancs la gauche et la droite.

![Fig. 1. Exemple de victoire des Blancs](slither-win.svg)

### Déroulement de la partie

On joue aux intersections. Les Noirs commencent. À chaque tour, posez une pierre de votre couleur sur une intersection libre.

Vous pouvez aussi déplacer une pierre de votre couleur déjà en jeu vers une intersection voisine horizontalement, verticalement ou en diagonale. L’ordre est libre. En fin de tour, toute paire de vos pierres voisines en diagonale doit avoir une pierre commune de même couleur, voisine de chacune horizontalement ou verticalement.

![Fig. 2. Positions interdites et autorisées après un coup des Noirs](slither-legal-shapes.svg)

#### Passe obligatoire

Dans la variante avec passe obligatoire, vous devez passer votre tour (**Pass**) si vous ne pouvez jouer aucun coup légal. Sinon, vous devez jouer. La version d’origine de Little Golem ne permet pas de passer.

---

## Advanced Slither

Joueurs confirmés et débutants peuvent essayer une version avancée qui ajoute une condition au déplacement. Elle rend le jeu plus statique, ouvrant peut-être un champ stratégique plus vaste, tout en offrant de nouvelles possibilités tactiques. Advanced Slither exclut également la partie nulle.

### Règles supplémentaires

**Déplacement**. Dans Advanced Slither, tout déplacement doit se faire **avant** la pose. Avant de bouger, la pierre doit appartenir à un groupe de pierres reliées horizontalement ou verticalement qui contient les deux couleurs.

![Fig. 3. Pierres mobiles et immobiles au tour des Noirs](slither-mobile-stones.svg)

**Règle d’échange**. La *règle d’échange*, peu efficace dans le Slither classique, intervient ici pour réduire l’avantage de la pierre supplémentaire des Noirs. Au premier tour, les Blancs peuvent choisir les Noirs au lieu de jouer un coup avec les pierres blanches.

---

## Stratégie

Créez des formes souples et profitez des formes rigides de votre adversaire.

La *fig. 2* montre des formes noires rigides que les Blancs menacent de couper. Un intervalle d’une intersection entre les pierres rend souvent la forme rigide. À distance d’un saut de cavalier, les pierres sont au contraire très souples.

Répartissez déplacement et pose entre deux endroits. Si une seule de vos actions oblige l’adversaire à poser **et** déplacer une pierre pour la contrer, votre autre action peut obtenir un avantage local ailleurs.

### Stratégie pour Advanced Slither

Advanced Slither offre aussi ces possibilités stratégiques.

- Exploitez les pierres dont votre adversaire peut difficilement tirer parti.
- Rattachez-y un grand groupe de vos pierres pour les *« activer »* et pouvoir les déplacer aux tours suivants.

C’est particulièrement efficace si vous pouvez immobiliser les pierres adverses pour les empêcher de s’éloigner et de désactiver ainsi les vôtres.

---

## Liens

- [Board Game Geek](https://boardgamegeek.com/boardgame/75957/slither)

© 2021 Corey Lapinas Clark
