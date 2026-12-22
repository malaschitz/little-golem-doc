---
title: Chu Shogi
weight: 20
aliases:
- ../chu-shogi/
description: "Le lion, les promotions et les règles de compétition sur un plateau de 12 × 12 cases."
---

Chaque joueur commence avec 46 pièces sur un plateau de 12 × 12 cases. Sélectionnez une pièce pour voir ses destinations. Les pièces capturées quittent définitivement la partie. Capturez ou matez la dernière pièce royale adverse pour gagner. L’éléphant ivre promu devient un prince héritier qui peut poursuivre la partie après la chute du roi.

![Position initiale avec les pictogrammes internationaux. Le lion commence à côté de la dame.](/games/chu-international.png)

## Reconnaître les pièces

Ouvrez **Apparence du jeu** sous le plateau. Sur les écrans étroits, choisissez l’apparence dans **Actions de jeu (⋯)**. **Kanji** affiche les caractères traditionnels. L’option **Pictogrammes internationaux** illustre chaque pièce et sa promotion. Les abréviations servent à noter les coups. Le **Diagramme des déplacements** est orienté dans le sens de marche de la pièce. Un cercle indique un pas, une ligne un trajet libre de longueur quelconque et une étoile un saut. Pour le lion, le diagramme montre toutes les cases accessibles. La double prise et le retour sont expliqués ci-dessous.

## Jouer le lion

Le lion peut sauter jusqu’à deux cases dans toute direction ou faire deux pas de roi en un coup. Il peut capturer au premier pas et revenir à son point de départ. Sélectionnez la destination, puis la prise si plusieurs chemins y mènent. Pour revenir, sélectionnez à nouveau la case du lion. Revenir par une case libre équivaut à passer son tour. Confirmez le coup complet avec **Envoyer le coup**.

Par exemple, en un seul coup, un lion en **f6** peut prendre une pièce adverse en **g7** puis une autre en **h7**. Il peut aussi prendre en **g7** et revenir en **f6**. Un saut direct de **f6** à **h7** laisse la pièce de **g7** en place.

Deux lions adjacents peuvent se prendre mutuellement. À deux cases de distance, un lion ne peut prendre un lion adverse protégé que s’il capture au premier pas une pièce autre qu’un pion ou un intermédiaire. La prise d’un lion par une autre pièce qu’un lion protège aussi les lions défendus du même camp d’une reprise immédiate.

## Promotion et répétition

La zone de promotion comprend les quatre rangées les plus proches de l’adversaire. La pièce peut être promue en y entrant. En cas de refus, elle peut encore être promue lors d’une prise depuis la zone ou en y entrant à nouveau après en être sortie. Les pions et, par correspondance, les lances ont une autre possibilité sur la dernière rangée.

Le joueur qui déclenche la répétition doit changer de coup avant la quatrième occurrence. L’échec perpétuel est prioritaire, suivi de l’attaque unilatérale. Si les deux joueurs passent à répétition sans changer de place, celui qui a passé le premier doit varier son jeu.

La fédération illustre les prises du lion et les finales. [Règles de compétition de la fédération japonaise de Chu Shogi](https://www.chushogi-renmei.com/kouza/rule2007.htm)


Illustrations internationales de CouchTomato87, converties en images matricielles pour Little Golem. [Illustrations de Lishogi](https://github.com/WandererXII/lishogi/tree/268c10c7f11d64ad306090c397bb38319c8d8cd3/ui/%40build/pieces/assets/chushogi/intl) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

WinBoard propose aussi des symboles mnémotechniques pour Chu Shogi. [Guide illustré de l’auteur de HaChu](https://hgm.nubati.net/HaChu.html)

## Guide des pièces

Dans tous les diagrammes, on avance vers le **haut**. La case sombre est la case de départ. Un **point** indique une case accessible, une **flèche** un déplacement sans limite de distance sur une ligne libre et un **losange** un saut par-dessus les pièces intermédiaires. Le déplacement en ligne s’arrête au plus tard sur la première case occupée. Vous pouvez y capturer une pièce adverse.

Les images correspondent à l’option **Pictogrammes internationaux**. Si une pièce initiale et une pièce promue ont les mêmes déplacements, les deux images sont visibles. La pièce promue conserve ses nouveaux déplacements jusqu’à la fin du jeu. Seule une pièce initiale peut être promue. Une tour initiale peut ainsi devenir roi dragon, mais un général d’or déjà promu en tour ne peut plus être promu.

### Fou · 角 (B)

{{< shogi-move "bishop" "Fou · 角 (B)" "bishop" "leopard_promoted" >}}
Sans limite de distance en diagonale.

Promotion en **Cheval dragon**. Pièce d’origine → Léopard féroce.
{{< /shogi-move >}}

### Tigre aveugle · 虎 (BT)

{{< shogi-move "blindTiger" "Tigre aveugle · 虎 (BT)" "blindTiger" "" >}}
Une case dans toutes les directions sauf droit devant.

Promotion en **Cerf volant**.
{{< /shogi-move >}}

### Général de cuivre · 銅 (C)

{{< shogi-move "copper" "Général de cuivre · 銅 (C)" "copper" "" >}}
Une case en avant tout droit ou en diagonale, ou tout droit en arrière.

Promotion en **Marcheur horizontal**.
{{< /shogi-move >}}

### Prince héritier · 太 (CP)

{{< shogi-move "crownPrince" "Prince héritier · 太 (CP)" "" "drunkElephant_promoted" >}}
Une case dans toute direction. C’est une deuxième pièce royale. Si le roi ou le prince tombe, l’autre peut poursuivre la partie.

Pas de promotion supplémentaire. Pièce d’origine → Éléphant ivre.
{{< /shogi-move >}}

### Cheval dragon · 馬 (DH)

{{< shogi-move "dragonHorse" "Cheval dragon · 馬 (DH)" "dragonHorse" "bishop_promoted" >}}
Sans limite de distance en diagonale. Peut aussi se déplacer d’une case horizontalement ou verticalement.

Promotion en **Faucon cornu**. Pièce d’origine → Fou.
{{< /shogi-move >}}

### Roi dragon · 龍 (DK)

{{< shogi-move "dragonKing" "Roi dragon · 龍 (DK)" "dragonKing" "rook_promoted" >}}
Sans limite de distance sur une rangée ou une colonne. Peut aussi avancer d’une case en diagonale dans les quatre directions.

Promotion en **Aigle planant**. Pièce d’origine → Tour.
{{< /shogi-move >}}

### Éléphant ivre · 象 (DE)

{{< shogi-move "drunkElephant" "Éléphant ivre · 象 (DE)" "drunkElephant" "goBetween_promoted" >}}
Une case dans toutes les directions sauf tout droit en arrière.

Promotion en **Prince héritier**. Pièce d’origine → Intermédiaire.
{{< /shogi-move >}}

### Léopard féroce · 豹 (FL)

{{< shogi-move "leopard" "Léopard féroce · 豹 (FL)" "leopard" "" >}}
Une case en avant, en arrière ou en diagonale.

Promotion en **Fou**.
{{< /shogi-move >}}

### Bœuf volant · 牛 (FO)

{{< shogi-move "flyingOx" "Bœuf volant · 牛 (FO)" "" "verticalMover_promoted" >}}
Sans limite de distance à la verticale ou en diagonale.

Pas de promotion supplémentaire. Pièce d’origine → Marcheur vertical.
{{< /shogi-move >}}

### Cerf volant · 鹿 (FS)

{{< shogi-move "flyingStag" "Cerf volant · 鹿 (FS)" "" "blindTiger_promoted" >}}
Sans limite de distance à la verticale. Une case sur le côté ou en diagonale.

Pas de promotion supplémentaire. Pièce d’origine → Tigre aveugle.
{{< /shogi-move >}}

### Sanglier libre · 猪 (FB)

{{< shogi-move "freeBoar" "Sanglier libre · 猪 (FB)" "" "sideMover_promoted" >}}
Sans limite de distance à l’horizontale ou en diagonale.

Pas de promotion supplémentaire. Pièce d’origine → Marcheur horizontal.
{{< /shogi-move >}}

### Roi libre (dame) · 奔 (FK)

{{< shogi-move "queen" "Roi libre (dame) · 奔 (FK)" "queen" "phoenix_promoted" >}}
Sans limite de distance à l’horizontale, à la verticale ou en diagonale.

Pas de promotion supplémentaire. Pièce d’origine → Phénix.
{{< /shogi-move >}}

### Intermédiaire · 仲 (GB)

{{< shogi-move "goBetween" "Intermédiaire · 仲 (GB)" "goBetween" "" >}}
Une case tout droit en avant ou en arrière.

Promotion en **Éléphant ivre**.
{{< /shogi-move >}}

### Général d’or · 金 (G)

{{< shogi-move "gold" "Général d’or · 金 (G)" "gold" "pawn_promoted" >}}
Une case en avant (tout droit ou en diagonale), sur le côté ou tout droit en arrière.

Promotion en **Tour**. Pièce d’origine → Pion.
{{< /shogi-move >}}

### Faucon cornu · 鷹 (HF)

{{< shogi-move "hornedFalcon" "Faucon cornu · 鷹 (HF)" "" "dragonHorse_promoted" >}}
Sans limite de distance dans les quatre directions diagonales, sur les côtés et tout droit en arrière. Droit devant, le faucon peut avancer d’une case, sauter de deux cases ou prendre la pièce adjacente puis avancer d’une case supplémentaire ou revenir. Il peut aussi faire un aller-retour sur la case libre devant lui pour passer son tour.

Pas de promotion supplémentaire. Pièce d’origine → Cheval dragon.
{{< /shogi-move >}}

### Roi · 玉 (K)

{{< shogi-move "king" "Roi · 玉 (K)" "king" "" >}}
Une case dans n’importe quelle direction. C’est une pièce royale.

Pas de promotion supplémentaire.
{{< /shogi-move >}}

### Kirin · 麒 (Kr)

{{< shogi-move "kirin" "Kirin · 麒 (Kr)" "kirin" "" >}}
Une case en diagonale ou un saut de deux cases en ligne ou en colonne par-dessus la case intermédiaire.

Promotion en **Lion**.
{{< /shogi-move >}}

### Lance · 香 (L)

{{< shogi-move "lance" "Lance · 香 (L)" "lance" "" >}}
Sans limite de distance tout droit vers l’avant.

Promotion en **Cheval blanc**.
{{< /shogi-move >}}

### Lion · 獅 (Ln)

{{< shogi-move "lion" "Lion · 獅 (Ln)" "lion" "kirin_promoted" >}}
Le lion atteint toute case située à deux pas de roi au plus. Il peut sauter par-dessus une case occupée ou faire deux pas en changeant de direction. Il peut capturer au premier pas, puis capturer à nouveau ou revenir à son point de départ.

Pas de promotion supplémentaire. Pièce d’origine → Kirin.
{{< /shogi-move >}}

### Pion · 歩 (P)

{{< shogi-move "pawn" "Pion · 歩 (P)" "pawn" "" >}}
Une case tout droit vers l’avant. La prise s’effectue dans la même direction.

Promotion en **Général d’or**.
{{< /shogi-move >}}

### Phénix · 鳳 (Ph)

{{< shogi-move "phoenix" "Phénix · 鳳 (Ph)" "phoenix" "" >}}
Une case horizontalement ou verticalement ou un saut de deux cases en diagonale par-dessus la case intermédiaire.

Promotion en **Roi libre (dame)**.
{{< /shogi-move >}}

### Chariot arrière · 反 (RC)

{{< shogi-move "reverseChariot" "Chariot arrière · 反 (RC)" "reverseChariot" "" >}}
Sans limite de distance tout droit en avant ou en arrière.

Promotion en **Baleine**.
{{< /shogi-move >}}

### Tour · 飛 (R)

{{< shogi-move "rook" "Tour · 飛 (R)" "rook" "gold_promoted" >}}
Sans limite de distance sur une rangée ou une colonne.

Promotion en **Roi dragon**. Pièce d’origine → Général d’or.
{{< /shogi-move >}}

### Marcheur horizontal · 横 (SM)

{{< shogi-move "sideMover" "Marcheur horizontal · 横 (SM)" "sideMover" "copper_promoted" >}}
Sans limite de distance sur les côtés ou une case droit devant ou derrière.

Promotion en **Sanglier libre**. Pièce d’origine → Général de cuivre.
{{< /shogi-move >}}

### Général d’argent · 銀 (S)

{{< shogi-move "silver" "Général d’argent · 銀 (S)" "silver" "" >}}
Une case tout droit en avant ou dans l’une des quatre directions diagonales.

Promotion en **Marcheur vertical**.
{{< /shogi-move >}}

### Aigle planant · 鷲 (SE)

{{< shogi-move "soaringEagle" "Aigle planant · 鷲 (SE)" "" "dragonKing_promoted" >}}
Sans limite de distance à l’horizontale, à la verticale ou sur les deux diagonales arrière. En diagonale avant, l’aigle peut faire un pas, sauter de deux cases ou prendre sur la case adjacente puis continuer sur la même diagonale ou revenir. Il peut aussi faire un aller-retour sur une case libre en diagonale avant pour passer son tour.

Pas de promotion supplémentaire. Pièce d’origine → Roi dragon.
{{< /shogi-move >}}

### Marcheur vertical · 竪 (VM)

{{< shogi-move "verticalMover" "Marcheur vertical · 竪 (VM)" "verticalMover" "silver_promoted" >}}
Sans limite de distance à la verticale ou une case sur le côté.

Promotion en **Bœuf volant**. Pièce d’origine → Général d’argent.
{{< /shogi-move >}}

### Baleine · 鯨 (W)

{{< shogi-move "whale" "Baleine · 鯨 (W)" "" "reverseChariot_promoted" >}}
Sans limite de distance à la verticale ou en diagonale arrière.

Pas de promotion supplémentaire. Pièce d’origine → Chariot arrière.
{{< /shogi-move >}}

### Cheval blanc · 駒 (WH)

{{< shogi-move "whiteHorse" "Cheval blanc · 駒 (WH)" "" "lance_promoted" >}}
Sans limite de distance à la verticale ou en diagonale avant.

Pas de promotion supplémentaire. Pièce d’origine → Lance.
{{< /shogi-move >}}
