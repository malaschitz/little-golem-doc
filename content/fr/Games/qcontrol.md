---
title: Quantum Control
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: "Quantum Control classique – pose, prises et décompte dans les sept zones."
weight: 260
---

Quantum Control, de Néstor Romeral Andrés et Kanare Kato, compte 49 cases jouables réparties en sept zones de 7 cases et 12 espaces interdits. Les Noirs posent une pierre. Puis chacun en pose deux à tour de rôle, en commençant par les Blancs. Les deux pierres doivent occuper des zones différentes tant qu’il reste des cases libres dans plusieurs zones. Lorsque les 49 cases sont occupées, les Blancs entament les prises.

Pour prendre, sautez dans une des six directions d’une distance égale au nombre de pierres voisines de votre couleur **avant** le déplacement, même au-delà des limites de zone. Une pierre isolée de sa couleur ne peut pas se déplacer. Retirez la pierre adverse qui doit occuper la destination. On peut sauter les pierres et les espaces interdits. Chaque espace compte pour une unité.

Pendant les prises, on peut passer même si une prise est possible. Deux passes de suite ou l’absence de prise pour les deux camps terminent la partie. Chaque zone revient à la couleur qui y conserve le plus de pierres. Les zones vides ou à égalité restent neutres. Le joueur qui contrôle le plus de zones gagne. La dernière prise départage les égalités. Le premier format de Little Golem utilise la pose standard, sans Blitz ni échange.

Sélectionnez les cases de pose ou le départ et l’arrivée de la prise, puis envoyez le coup comme d’habitude. Vous pouvez annuler avant l’envoi. On ne peut passer que pendant les prises.

Les robots utilisent un moteur alpha-bêta amélioré et testé séparément. Le niveau maximal utilise une profondeur de 12, un budget de 200 000 nœuds et une limite de recherche coopérative de 2 secondes. Les niveaux inférieurs ne sont pas étalonnés sur les classements humains. L’analyse des parties terminées est distincte du choix des coups par les robots et n’est pas proposée ici.

[Règles de l’éditeur](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/QuantumControl_QuantumLeap_EN.pdf?v=1782373284). Richard a confirmé l’accord avec Néstor pour l’adaptation.

![Plateau de Quantum Control avec sept zones, les espaces sombres et les pierres des deux couleurs](/games/qcontrol-board.png)

*Les sept zones décident du résultat. Les espaces sombres comptent dans la distance de saut mais ne peuvent accueillir de pierres.*

## Placement étape par étape

1. Les Noirs posent **une** pierre sur une case jouable au choix.
2. Les Blancs en posent **deux**, puis les Noirs deux, et ainsi de suite.
3. Si au moins deux zones ont encore des places libres, posez les pierres dans des zones distinctes. Elles ne peuvent aller ensemble que si une seule zone offre encore de la place.
4. Quand les 49 cases sont occupées, les Noirs ont 25 pierres et les Blancs 24. **Les Blancs commencent les prises**, même si les Noirs ont commencé la pose.

La pose standard ne permet ni passe ni échange de couleurs. Les douze espaces sombres entre les sept zones restent toujours vides.

## Exemple de prise

Une pierre avec deux voisines amies doit sauter exactement deux cases en ligne droite dans une des six directions sur une pierre adverse. Impossible de sauter une seule case ou d’arriver sur une case vide. Remplacez la pierre adverse par la vôtre. Les pierres intermédiaires ne bloquent pas le saut. Les espaces interdits comptent pour la distance mais ne peuvent servir d’arrivée. Comptez les voisines amies **avant** le déplacement, même au-delà d’une limite de zone. Sans voisine amie, la pierre ne bouge pas. Chaque prise retire une seule pierre, sans enchaînement.

## Passe, fin de partie et décompte des points

On peut passer même avec une prise disponible. Sans prise, on doit passer. Toute prise remet le compteur de passes à zéro. La partie finit après deux passes de suite ou dès qu’aucun camp ne peut prendre.

Avec trois pierres blanches et deux noires, la zone revient aux Blancs. Avec une de chaque couleur ou aucune, elle reste neutre. Quatre zones battent trois quel que soit le total de pierres. En cas d’égalité, l’auteur de la **dernière prise** gagne. Passer n’y change rien.

## Envoyer et corriger un coup

Pour poser, choisissez une case jouable libre puis la seconde si nécessaire. Pour prendre, sélectionnez votre pierre puis sa destination. La sélection seule n’envoie rien. Vérifiez le coup puis appuyez sur **Envoyer le coup** ou annulez pour recommencer. Pour passer votre tour, choisissez **Pass** puis validez le coup comme d’habitude. Cette action est disponible uniquement pendant la phase de prise. Vous pouvez aussi abandonner.

## Formats et adversaires informatiques

Avec **Placement aléatoire**, le serveur effectue une suite de poses légales et le jeu commence dans la position obtenue. Sinon les joueurs posent eux-mêmes les pierres.

Il s’agit de Quantum Control standard, sans Blitz ni échange. Quantum Leap est un autre jeu avec des règles différentes. GolemBot One à Five sont inscrits pour les essais. Leurs niveaux ne sont pas étalonnés sur les classements humains. L’analyse des parties terminées n’est pas proposée actuellement.
