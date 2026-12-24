---
title: Backgammon
date: 2026-10-19
lastmod: 2026-10-30
weight: 20
description: "Règles, commandes, adversaires informatiques et analyse des parties."
---

Le backgammon est une course à deux avec des pions et des dés. En match, il faut aussi décider quand utiliser le videau. Deux formats principaux existent en backgammon classique.

| Format | Plateau | Score et doublement |
| --- | --- | --- |
| Partie simple | Vert | Sans videau. Gagne le premier qui sort ses quinze pions. |
| Match en 7 points | Orange | Plusieurs parties avec videau et règle de Crawford jusqu’à ce qu’un joueur atteigne au moins sept points. |

Les deux formats proposent des adversaires informatiques et l’analyse des parties terminées.

![Match en sept points avec les pions des deux couleurs et le videau](/games/backgammon-board.png)

*Match en sept points sur le plateau orange. Le videau indique 2.*

## Autres positions de départ

Pour une partie simple ou un match en sept points, choisissez la position en créant votre offre. Comptez les flèches depuis votre jan intérieur.

- Le **[Nackgammon](https://nackbg.com/nackgammon/)** de Nack Ballard commence avec deux pions sur chacune des flèches 24 et 23, quatre sur la 13, trois sur la 8 et quatre sur la 6. Il faut sortir quatre pions du jan intérieur adverse.
- En **Hypergammon**, chacun n’a que trois pions, sur les flèches 24, 23 et 22. Sortez les trois pour gagner.

## Acey-Deucey

![Acey-Deucey sur Little Golem avec quinze pions par réserve](/games/acey-deucey.png)

Partie en un point sans videau. Chacun a ses 15 pions en réserve. Le vainqueur du jet initial relance les deux dés et peut commencer par un double.

Entrez les pions de la réserve comme depuis la barre. Vous pouvez avancer ceux déjà en jeu sans vider la réserve. Les pions frappés doivent rentrer en premier.

Après avoir joué **les deux dés d’un 2–1**, choisissez un double. Un double quatre permet jusqu’à quatre déplacements de quatre cases. Si vous jouez les quatre, relancez. Si seuls trois sont possibles, le tour finit. Le premier à sortir ses 15 pions gagne.

[En savoir plus sur Acey-Deucey](https://en.wikipedia.org/wiki/Acey-deucey) · [Backgammon sur BoardGameGeek](https://boardgamegeek.com/boardgame/2397/backgammon)

## Déplacer les pions au backgammon classique

Chacun déplace quinze pions vers la flèche 1. De son point de vue, il en place deux sur la 24, cinq sur la 13, trois sur la 8 et cinq sur la 6. Chacun lance un dé. En cas d’égalité, on relance. Le joueur qui a obtenu le plus grand nombre commence en jouant les deux dés. Ensuite, lancez deux dés par tour. Un double permet quatre déplacements.

Vous pouvez arriver sur une flèche vide, occupée par vos pions ou par un seul pion adverse. Ce dernier est frappé, va sur la barre et doit rentrer avant tout autre déplacement de son camp. Deux pions adverses ou plus bloquent une flèche. Utilisez autant de dés que possible. Si deux dés différents ne permettent qu’un déplacement, jouez le plus élevé si possible. La sortie commence quand tous vos pions restants sont dans votre jan intérieur. Un dé trop élevé ne peut sortir que le pion le plus éloigné de la sortie. Le premier à sortir tous ses pions gagne.

## Score du match et videau

Une seule partie décide du match, sans videau. En jeu classique, si le perdant n’a sorti aucun pion, le gammon vaut deux points. S’il a aussi un pion sur la barre ou dans le jan intérieur du gagnant, le backgammon vaut trois points. Toute victoire suffit. Les parties simples de Nackgammon et d’Hypergammon valent un point.

En match en sept points, une victoire simple vaut un point, un gammon deux (le perdant n’a sorti aucun pion), un backgammon trois (il a aussi un pion sur la barre ou dans le jan intérieur du gagnant). Multipliez ce score par le videau. Avant de lancer les dés, on peut proposer de doubler si le videau est au centre ou en sa possession. Si l’adversaire accepte, l’enjeu double et le videau lui revient. S’il refuse, il perd la partie pour la valeur du videau avant la proposition. Si cette valeur suffit déjà à assurer le match quel que soit le vainqueur de la partie, on ne double plus. Le premier à atteindre au moins sept points gagne le match.

### Règle de Crawford

Lorsqu’un joueur atteint six points pour la première fois, la partie suivante est celle de Crawford. Il est interdit de doubler pendant cette partie uniquement. Le videau revient ensuite. Chaque partie commence avec le videau au centre, à un. Little Golem n’utilise ni règle de Jacoby, ni beavers, ni doubles automatiques.

## Jouer sur Little Golem

### Lancer les dés et choisir leur ordre

Le premier jet est automatique, tout comme les suivants si vous ne pouvez pas doubler. Sinon, choisissez le videau ou **Lancer** à l’emplacement habituel des dés.

Le dé le plus fort apparaît en premier. Cliquez ou touchez les dés pour inverser l’ordre. Rouvrir la partie conserve le jet, sans permettre de relancer ni de doubler après coup.

### Jouer et envoyer un coup

1. Touchez un pion ou cliquez dessus. Il avance selon le premier dé disponible dans l’ordre affiché ou le second si le premier est injouable depuis cette flèche. Inutile de choisir la destination.
2. Jouez tous les dés possibles. Les dés utilisés s’estompent. Un double permet quatre déplacements.
3. **Annuler le déplacement** permet de corriger un déplacement non envoyé.
4. Validez le tour avec **Envoyer le coup** sous le plateau.

Vous pouvez aussi faire glisser un pion vers une destination autorisée. Rentrez d’abord les pions de la barre. Pour sortir un pion, touchez-le ou glissez-le dans le bac **Sortie**. L’interface impose de jouer le maximum de dés, y compris la règle du dé supérieur. Si aucun déplacement n’est possible, passez avec **Envoyer le coup**.

Les déplacements préparent votre tour et ne sont pas transmis un par un à l’adversaire. Le jet est enregistré immédiatement.

### Proposer ou accepter un double

En match en 7 points, touchez le videau ou cliquez dessus avant le jet, puis sélectionnez **Envoyer le coup**. **Annuler** efface une décision non envoyée.

Quand l’adversaire propose de doubler, choisissez sur le plateau.

- **Accepter** prend le videau à sa nouvelle valeur.
- **Refuser** abandonne la partie à la valeur précédente.

Confirmez avec **Envoyer le coup**. Si vous acceptez, le joueur qui a proposé de doubler reprend son tour et lance les dés. Vous ne jouez pas immédiatement.

Le videau commence au centre. Après acceptation, il passe du côté du joueur qui a accepté et qui pourra proposer le prochain double. Il reste au centre en attente de réponse, est désactivé pendant la partie de Crawford et masqué en partie simple.

## Jouer contre un robot

Les deux formats proposent cinq niveaux basés sur GNU Backgammon. Connectez-vous, ouvrez **Robots**, choisissez **Backgammon**, le format et l’adversaire, puis **Jouer**.

Les réglages du moteur varient selon le niveau. Les fiches indiquent les classements actuels sur Little Golem, sans garantir un Elo fixe. Les robots suivent les mêmes règles que les humains, y compris pour le videau en match en 7 points.

## Analyser une partie terminée

GNU Backgammon analyse les parties simples et les matchs en 7 points une fois terminés. Prévoyez un délai de traitement. Ouvrez la partie terminée pour voir l’évaluation ou consultez **Apprentissage → Mes analyses** pour les analyses disponibles. Si le panneau est masqué, quittez le plein écran du plateau.

Comparez le coup joué à la recommandation du moteur et aux autres possibilités. En match, l’analyse évalue aussi les choix au videau, lancer ou doubler, accepter ou refuser.

La **probabilité de gagner le match (MWC)** estime vos chances de victoire. En partie simple, elle concerne cette seule partie. En match en 7 points, elle tient compte du score, du videau et de la situation de Crawford. Le graphique montre les chances du joueur 1. Chaque décision est comparée du point de vue de son auteur.

La perte s’exprime en points de pourcentage par rapport au choix préféré du moteur à position et dés identiques. Une variation après un jet peut aussi refléter la chance aux dés et n’indique pas forcément une erreur.

**Analyser** ouvre un plateau local pour essayer des coups, sans demander ni lancer l’évaluation de GNU Backgammon sur le serveur.

Règles de référence de l’[USBGF](https://usbgf.org/backgammon-basics-how-to-play/).
