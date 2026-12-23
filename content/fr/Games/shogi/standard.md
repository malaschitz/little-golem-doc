---
title: Shogi classique
weight: 50
description: Plateau de 9 × 9 cases. La zone de promotion comprend les trois dernières rangées.
---

Chaque joueur commence avec un roi, une tour, un fou, deux généraux d’or, deux généraux d’argent, deux cavaliers, deux lances et neuf pions.

Sente joue en premier. À chaque tour, déplacez une pièce ou parachutez sur une case libre une pièce de votre réserve. Le mat donne la victoire. Votre roi ne doit pas être en échec après votre coup. Une pièce promue que vous capturez rejoint votre réserve sous sa forme initiale.

Par défaut, sur Little Golem, la partie est nulle à la quatrième occurrence de la même position. En compétition, le joueur qui a donné échec à chacun de ses coups dans la séquence répétée perd. Sinon, la quatrième occurrence entraîne la nulle.

## Parachutage et promotion

Vous ne pouvez pas parachuter de pion sur la dernière rangée ni dans une colonne contenant déjà un de vos pions non promus. Vous ne pouvez pas non plus faire mat en parachutant un pion. Vous ne pouvez pas parachuter de lance sur la dernière rangée ni de cavalier sur les deux dernières. Une pièce peut être promue si son déplacement commence ou finit dans la zone de promotion (les trois dernières rangées). Une pièce parachutée ne peut pas être promue lors du parachutage.

## Guide des pièces

Dans tous les diagrammes, on avance vers le **haut**. La case sombre est la case de départ. Un **point** indique une case accessible, une **flèche** un déplacement sans limite de distance sur une ligne libre et un **losange** un saut par-dessus les pièces intermédiaires. Le déplacement en ligne s’arrête au plus tard sur la première case occupée. Vous pouvez y capturer une pièce adverse.

### Roi · 王 (K)

{{< shogi-move "king" "Roi · 王 (K)" >}}
Une case dans n’importe quelle direction. C’est une pièce royale.

Pas de promotion.
{{< /shogi-move >}}

### Tour · 飛 (R)

{{< shogi-move "rook" "Tour · 飛 (R)" >}}
Sans limite de distance sur une rangée ou une colonne.

Promotion en **Roi dragon**.
{{< /shogi-move >}}

### Fou · 角 (B)

{{< shogi-move "bishop" "Fou · 角 (B)" >}}
Sans limite de distance en diagonale.

Promotion en **Cheval dragon**.
{{< /shogi-move >}}

### Général d’or · 金 (G)

{{< shogi-move "gold" "Général d’or · 金 (G)" >}}
Une case en avant (tout droit ou en diagonale), sur le côté ou tout droit en arrière.

Pas de promotion.
{{< /shogi-move >}}

### Général d’argent · 銀 (S)

{{< shogi-move "silver" "Général d’argent · 銀 (S)" >}}
Une case tout droit en avant ou dans l’une des quatre directions diagonales.

Promotion en **Général d’argent promu**.
{{< /shogi-move >}}

### Cavalier · 桂 (N)

{{< shogi-move "knight" "Cavalier · 桂 (N)" >}}
Saute de deux cases en avant et d’une case sur le côté. Peut sauter par-dessus des cases occupées.

Promotion en **Cavalier promu**. La promotion est obligatoire sur les deux dernières rangées.
{{< /shogi-move >}}

### Lance · 香 (L)

{{< shogi-move "lance" "Lance · 香 (L)" >}}
Sans limite de distance tout droit vers l’avant.

Promotion en **Lance promue**. La promotion est obligatoire sur la dernière rangée.
{{< /shogi-move >}}

### Pion · 歩 (P)

{{< shogi-move "pawn" "Pion · 歩 (P)" >}}
Une case tout droit vers l’avant. La prise s’effectue dans la même direction.

Promotion en **Tokin**. La promotion est obligatoire sur la dernière rangée.
{{< /shogi-move >}}

### Roi dragon · 龍 (+R)

{{< shogi-move "dragonKing" "Roi dragon · 龍 (+R)" >}}
Sans limite de distance sur une rangée ou une colonne. Peut aussi avancer d’une case en diagonale dans les quatre directions.

Une fois capturée, la pièce rejoint la réserve adverse sous sa forme initiale (**tour**).
{{< /shogi-move >}}

### Cheval dragon · 馬 (+B)

{{< shogi-move "dragonHorse" "Cheval dragon · 馬 (+B)" >}}
Sans limite de distance en diagonale. Peut aussi se déplacer d’une case horizontalement ou verticalement.

Une fois capturée, la pièce rejoint la réserve adverse sous sa forme initiale (**fou**).
{{< /shogi-move >}}

### Général d’argent promu · 全 (+S)

{{< shogi-move "gold" "Général d’argent promu · 全 (+S)" >}}
Une case en avant (tout droit ou en diagonale), sur le côté ou tout droit en arrière.

Une fois capturée, la pièce rejoint la réserve adverse sous sa forme initiale (**général d’argent**).
{{< /shogi-move >}}

### Cavalier promu · 圭 (+N)

{{< shogi-move "gold" "Cavalier promu · 圭 (+N)" >}}
Une case en avant (tout droit ou en diagonale), sur le côté ou tout droit en arrière.

Une fois capturée, la pièce rejoint la réserve adverse sous sa forme initiale (**cavalier**).
{{< /shogi-move >}}

### Lance promue · 杏 (+L)

{{< shogi-move "gold" "Lance promue · 杏 (+L)" >}}
Une case en avant (tout droit ou en diagonale), sur le côté ou tout droit en arrière.

Une fois capturée, la pièce rejoint la réserve adverse sous sa forme initiale (**lance**).
{{< /shogi-move >}}

### Tokin · と (+P)

{{< shogi-move "gold" "Tokin · と (+P)" >}}
Une case en avant (tout droit ou en diagonale), sur le côté ou tout droit en arrière.

Une fois capturée, la pièce rejoint la réserve adverse sous sa forme initiale (**pion**).
{{< /shogi-move >}}

## Pour en savoir plus

[Contexte et exemples sur Wikipédia](https://en.wikipedia.org/wiki/Shogi)
