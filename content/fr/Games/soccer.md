---
title: StreetSoccer
date: 2021-07-26
weight: 320
description: ''
lastmod: 2026-10-30
---

StreetSoccer est un jeu de football sur plateau pour deux créé par Corné van Moorsel. Sur Little Golem, un match se joue au tour par tour.

![StreetSoccer dans l'application Little Golem](/games/soccer-app.png)

## Mise en place

Les Jaunes commencent devant le but du bas et les Rouges devant celui du haut. Chaque équipe compte cinq joueurs, gardien compris. Le gardien et un joueur de champ sont déjà en place. La mise en place se fait en deux coups.

- Les Jaunes placent trois joueurs de champ supplémentaires sur des cases libres autorisées.
- Les Rouges placent trois joueurs de champ supplémentaires sur des cases libres autorisées.
- Chaque équipe doit placer au moins un joueur dans la moitié adverse.
- Le rond central doit rester libre.
- Seul le gardien peut occuper les deux cases devant son but, sauf si le ballon s’y trouve.

Les Jaunes donnent ensuite le coup d’envoi. La distance à parcourir correspond à la différence entre les résultats de deux dés. Si les deux dés donnent le même résultat, le lancer est répété. Seul le ballon se déplace. Il est impossible de marquer directement sur le coup d’envoi.

## Tour

À chaque tour normal, le dé indique un nombre de 1 à 6. Déplacez un de vos cinq joueurs horizontalement ou verticalement du nombre exact de pas indiqué. Vous pouvez changer de direction entre les pas, sans traverser de case occupée.

Si le joueur atteint le ballon avant d’avoir épuisé ses pas, il s’arrête sur le ballon et tire. Les pas restants déterminent la portée. Little Golem calcule toutes les destinations possibles du ballon.

## Déplacement du ballon

Le ballon suit l’une des huit directions droites ou diagonales. À chaque frappe, il peut changer une fois de direction, passant d’une ligne horizontale ou verticale à une diagonale ou inversement. Il ne peut traverser un adversaire.

Lorsqu’il atteint un coéquipier, celui-ci le redirige aussitôt. La distance restante se joue depuis sa case, avec un nouveau choix de direction et un changement possible. C’est le principe des passes.

Le ballon doit rester accessible à l’adversaire. Little Golem refuse les coups qui l’enferment au point de le rendre inaccessible.

## Buts et remise en jeu

Il y a but quand le ballon franchit la ligne de fond adverse dans la zone du but. Sur Little Golem, l’ouverture couvre les quatre colonnes centrales. La dernière case avant la ligne doit être l’une des deux cases juste devant le but.

Après un but, le tour suivant remet le ballon en jeu. Placez le gardien sur une de ses deux cases puis dégagez le ballon. Le dé de dégagement va de 2 à 6.

## Fin du match et points de tournoi

Le temps réglementaire dure 52 coups. L’équipe en tête gagne. À égalité, la prolongation dure au plus 20 coups et le premier but donne la victoire immédiate. Sans but en prolongation, la dernière équipe à avoir marqué gagne. Si aucun but n’a été marqué, le match est nul.

Les tournois suivent le barème historique de StreetSoccer.

- Victoire dans le temps réglementaire – 5 points au gagnant, 0 au perdant.
- Victoire en prolongation – 4 points au gagnant, 1 au perdant.
- Égalité avec buts – 3 points au dernier à avoir marqué, 2 à l’autre.
- Match nul sans but – 2 points chacun.

## Notation des coups

La notation est compatible avec la version Java.

- `Pabcdef` pour placer trois joueurs au départ.
- `Bxy` pour le coup d’envoi.
- `Mabcd` pour le déplacement d’un joueur seul.
- `Mabcd|Bxy` pour un déplacement suivi d’une frappe.
- `Pxy|Buv` pour le placement du gardien et le dégagement après un but.

## Liens

- [Board Game Geek](https://boardgamegeek.com/boardgame/3421/streetsoccer)
