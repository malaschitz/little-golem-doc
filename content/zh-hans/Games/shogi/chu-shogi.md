---
title: 中将棋
weight: 20
aliases:
- ../chu-shogi/
description: 12×12 棋盘上的狮子、升变和比赛规则。
---

先手朝第 12 横行先走，后手朝第 1 横行走。12 × 12 盘上双方各 46 枚棋子，轮流各走一枚。棋子尖端指向己方前进方向。不能落在己子上。被吃的敌子永久移除，没有打入。

吃掉对方最后一枚王族棋子或将死对方即胜。王将和太子均为王族。若两者都有，可牺牲其一继续对局。

![国际图标初始布局，狮子在奔王旁。](/games/chu-international.png)

## 棋子显示

在棋盘下方打开设计菜单，窄屏设备可用游戏操作（⋯）。可选汉字或国际图标，缩写用于棋谱。走法图按己方前进方向显示，圆圈表示一步，线段表示可沿线走任意格，星号表示跳跃。狮子的图显示所有可到达的格子。

## 狮子

狮子（獅）可向任意方向走一步或两步王步，自由转向，每步都能吃子。也可不管中间有无棋子，直接跳到以自身为中心的 5 × 5 区域外圈任一格。只有落点能吃子。

吃子后返回原格叫居食。走到相邻空格再原路返回且不吃子叫じっと。两者各算一手。若要分两步吃子而非跳跃，请选中中途被吃的棋子。

例如，f6 的狮子可以先吃 g7 再吃 h7，也可吃 g7 后回到 f6。直接跳到 h7 时，g7 的棋子仍留在原处。再点狮子所在格表示返回。选好完整走法后发送。

### 何时可以吃狮子？

狮子可吃相邻的狮子，即使对方有保护。要吃两格外的狮子，走完后目标必须没有保护，除非第一步还吃掉了步兵和仲人以外的棋子。离开起点后露出的保护线也算。

若非狮子棋子吃掉狮子，对方紧接着的一手不得以非狮子棋子回吃有保护的狮子，但仍可吃无保护的狮子。用狮子回应则按通常狮子规则。升变后的麒麟视同狮子。

## 升变区

对方底部四行为升变区。可升变的棋子进入该区、从区内出发吃子，或步兵和香车到达最底行时可升变。仅经过该区不算。若进入时放弃升变，在区内普通移动且不吃子不会获得新机会。可离开后重新进入。

走完后翻转棋子。已升变的棋子不可再升变。步兵或香车到最底行仍未升变则无法再动。

### 重复局面与终局

若循环会使同一局面第四次出现，责任方必须变着。先看是否长将，再看是否单方面连续进攻，否则由开启循环的一方变着。原地回合也计入。行棋方和临时的狮子限制均须考虑。

无合法走法者负。双方可协议和棋。计算子力时忽略最底行不能动的步兵和香车。双方各剩一个王族则和棋。两个王族对一个时，多者胜，除非对方能立即吃掉其中一个。双方各一王族而一方多一枚非步兵、非仲人的棋子，则多子方胜，除非对方能立即吃掉它。

[官方规则](https://www.chushogi-renmei.com/kouza/rule2007.htm) · CouchTomato87 · [Lishogi](https://github.com/WandererXII/lishogi/tree/268c10c7f11d64ad306090c397bb38319c8d8cd3/ui/%40build/pieces/assets/chushogi/intl) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) · WinBoard [HaChu](https://hgm.nubati.net/HaChu.html)

## 棋子走法

本页的走法图均以上方为前方。深色格为起点，圆点表示可到达的格子，箭头表示沿直线不限距离，菱形表示可越过棋子跳到该格。沿线走时不能越过遇到的第一枚棋子，若是对方棋子则可吃掉。

图旁是国际图标。走法相同时同时列出原棋与升变棋。每枚棋子只能升变一次。例如，原本的飞车可以升为龙王，但金将升成的飞车不能再升变。

### 角行 · 角 (B)

{{< shogi-move "bishop" "角行 · 角 (B)" "bishop" "leopard_promoted" >}}
沿斜线走任意格。

升变 → **龙马** · 升变前 ← **猛豹**
{{< /shogi-move >}}

### 盲虎 · 虎 (BT)

{{< shogi-move "blindTiger" "盲虎 · 虎 (BT)" "blindTiger" "" >}}
除正前方外，任一方向走一格。

升变 → **飞鹿**
{{< /shogi-move >}}

### 铜将 · 銅 (C)

{{< shogi-move "copper" "铜将 · 銅 (C)" "copper" "" >}}
向正前方、斜前方或正后方走一格。

升变 → **横行**
{{< /shogi-move >}}

### 太子 · 太 (CP)

{{< shogi-move "crownPrince" "太子 · 太 (CP)" "" "drunkElephant_promoted" >}}
任一方向走一格。太子是第二枚王棋，王将与太子只要还有一枚就可以继续下。

不能升变。 · 升变前 ← **醉象**
{{< /shogi-move >}}

### 龙马 · 馬 (DH)

{{< shogi-move "dragonHorse" "龙马 · 馬 (DH)" "dragonHorse" "bishop_promoted" >}}
沿斜线走任意格，或横竖走一格。

升变 → **角鹰** · 升变前 ← **角行**
{{< /shogi-move >}}

### 龙王 · 龍 (DK)

{{< shogi-move "dragonKing" "龙王 · 龍 (DK)" "dragonKing" "rook_promoted" >}}
横走或竖走任意格，或斜走一格。

升变 → **飞鹫** · 升变前 ← **飞车**
{{< /shogi-move >}}

### 醉象 · 象 (DE)

{{< shogi-move "drunkElephant" "醉象 · 象 (DE)" "drunkElephant" "goBetween_promoted" >}}
除正后方外，任一方向走一格。

升变 → **太子** · 升变前 ← **仲人**
{{< /shogi-move >}}

### 猛豹 · 豹 (FL)

{{< shogi-move "leopard" "猛豹 · 豹 (FL)" "leopard" "" >}}
沿纵线或任一斜线走一格。

升变 → **角行**
{{< /shogi-move >}}

### 飞牛 · 牛 (FO)

{{< shogi-move "flyingOx" "飞牛 · 牛 (FO)" "" "verticalMover_promoted" >}}
沿纵线或任一斜线走任意格。

不能升变。 · 升变前 ← **竖行**
{{< /shogi-move >}}

### 飞鹿 · 鹿 (FS)

{{< shogi-move "flyingStag" "飞鹿 · 鹿 (FS)" "" "blindTiger_promoted" >}}
竖走任意格，横走或斜走一格。

不能升变。 · 升变前 ← **盲虎**
{{< /shogi-move >}}

### 奔猪 · 猪 (FB)

{{< shogi-move "freeBoar" "奔猪 · 猪 (FB)" "" "sideMover_promoted" >}}
沿横线或任一斜线走任意格。

不能升变。 · 升变前 ← **横行**
{{< /shogi-move >}}

### 奔王 · 奔 (FK)

{{< shogi-move "queen" "奔王 · 奔 (FK)" "queen" "phoenix_promoted" >}}
沿横线、纵线或斜线走任意格。

不能升变。 · 升变前 ← **凤凰**
{{< /shogi-move >}}

### 仲人 · 仲 (GB)

{{< shogi-move "goBetween" "仲人 · 仲 (GB)" "goBetween" "" >}}
直进或直退一格。

升变 → **醉象**
{{< /shogi-move >}}

### 金将 · 金 (G)

{{< shogi-move "gold" "金将 · 金 (G)" "gold" "pawn_promoted" >}}
横走、竖走或斜向前走一格。

升变 → **飞车** · 升变前 ← **步兵**
{{< /shogi-move >}}

### 角鹰 · 鷹 (HF)

{{< shogi-move "hornedFalcon" "角鹰 · 鷹 (HF)" "" "dragonHorse_promoted" >}}
除正前方外，沿任一方向走任意格。向正前方可走一格、跳两格或吃掉相邻棋子后再前进一步或退回原位。也可走到前方空格再退回，算作 Pass。

不能升变。 · 升变前 ← **龙马**
{{< /shogi-move >}}

### 玉将 · 玉 (K)

{{< shogi-move "king" "玉将 · 玉 (K)" "king" "" >}}
王棋，可向任一方向走一格。

不能升变。
{{< /shogi-move >}}

### 麒麟 · 麒 (Kr)

{{< shogi-move "kirin" "麒麟 · 麒 (Kr)" "kirin" "" >}}
斜走一格，或横竖正好跳两格，可越过棋子。

升变 → **狮子**
{{< /shogi-move >}}

### 香车 · 香 (L)

{{< shogi-move "lance" "香车 · 香 (L)" "lance" "" >}}
向正前方走任意格。

升变 → **白驹**
{{< /shogi-move >}}

### 狮子 · 獅 (Ln)

{{< shogi-move "lion" "狮子 · 獅 (Ln)" "lion" "kirin_promoted" >}}
可走王棋的两步范围内任一点。可直接跳过棋子，也可走两步，中途可转向。第一步可吃子，第二步可再吃子或退回原位。

不能升变。 · 升变前 ← **麒麟**
{{< /shogi-move >}}

### 步兵 · 歩 (P)

{{< shogi-move "pawn" "步兵 · 歩 (P)" "pawn" "" >}}
向正前方走一格，吃子也一样。

升变 → **金将**
{{< /shogi-move >}}

### 凤凰 · 鳳 (Ph)

{{< shogi-move "phoenix" "凤凰 · 鳳 (Ph)" "phoenix" "" >}}
横走或竖走一格，或沿斜线正好跳两格，可越过棋子。

升变 → **奔王**
{{< /shogi-move >}}

### 反车 · 反 (RC)

{{< shogi-move "reverseChariot" "反车 · 反 (RC)" "reverseChariot" "" >}}
沿纵线向前或向后走任意格。

升变 → **鲸鲵**
{{< /shogi-move >}}

### 飞车 · 飛 (R)

{{< shogi-move "rook" "飞车 · 飛 (R)" "rook" "gold_promoted" >}}
横走或竖走任意格。

升变 → **龙王** · 升变前 ← **金将**
{{< /shogi-move >}}

### 横行 · 横 (SM)

{{< shogi-move "sideMover" "横行 · 横 (SM)" "sideMover" "copper_promoted" >}}
横走任意格，或竖走一格。

升变 → **奔猪** · 升变前 ← **铜将**
{{< /shogi-move >}}

### 银将 · 銀 (S)

{{< shogi-move "silver" "银将 · 銀 (S)" "silver" "" >}}
向正前方或任一斜线方向走一格。

升变 → **竖行**
{{< /shogi-move >}}

### 飞鹫 · 鷲 (SE)

{{< shogi-move "soaringEagle" "飞鹫 · 鷲 (SE)" "" "dragonKing_promoted" >}}
横、竖或斜向后走任意格。向任一斜前方可走一格、跳两格或吃掉相邻棋子后沿同一斜线再走一步或退回原位。也可走到斜前方空格再退回，算作 Pass。

不能升变。 · 升变前 ← **龙王**
{{< /shogi-move >}}

### 竖行 · 竪 (VM)

{{< shogi-move "verticalMover" "竖行 · 竪 (VM)" "verticalMover" "silver_promoted" >}}
竖走任意格，或横走一格。

升变 → **飞牛** · 升变前 ← **银将**
{{< /shogi-move >}}

### 鲸鲵 · 鯨 (W)

{{< shogi-move "whale" "鲸鲵 · 鯨 (W)" "" "reverseChariot_promoted" >}}
竖走或斜向后走任意格。

不能升变。 · 升变前 ← **反车**
{{< /shogi-move >}}

### 白驹 · 駒 (WH)

{{< shogi-move "whiteHorse" "白驹 · 駒 (WH)" "" "lance_promoted" >}}
竖走或斜向前走任意格。

不能升变。 · 升变前 ← **香车**
{{< /shogi-move >}}
