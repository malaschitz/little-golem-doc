---
title: 中將棋
weight: 20
aliases:
- ../chu-shogi/
description: 12×12 棋盤上的獅子、升變和比賽規則。
---

先手朝第 12 橫行先走，後手朝第 1 橫行走。12 × 12 盤上雙方各 46 枚棋子，輪流各走一枚。棋子尖端指向己方前進方向。不能落在己子上。被吃的敵子永久移除，沒有打入。

吃掉對方最後一枚王族棋子或將死對方即勝。王將和太子均為王族。若兩者都有，可犧牲其一繼續對局。

![國際圖示初始佈局，獅子在奔王旁。](/games/chu-international.png)

## 棋子顯示

在棋盤下方開啟設計選單，窄屏裝置可用遊戲操作（⋯）。可選漢字或國際圖示，縮寫用於棋譜。走法圖按己方前進方向顯示，圓圈表示一步，線段表示可沿線走任意格，星號表示跳躍。獅子的圖顯示所有可到達的格子。

## 獅子

獅子（獅）可向任意方向走一步或兩步王步，自由轉向，每步都能吃子。也可不管中間有無棋子，直接跳到以自身為中心的 5 × 5 區域外圈任一格。只有落點能吃子。

吃子後返回原格叫居食。走到相鄰空格再原路返回且不吃子叫じっと。兩者各算一手。若要分兩步吃子而非跳躍，請選中中途被吃的棋子。

例如，f6 的獅子可以先吃 g7 再吃 h7，也可吃 g7 後回到 f6。直接跳到 h7 時，g7 的棋子仍留在原處。再點獅子所在格表示返回。選好完整走法後傳送。

### 何時可以吃獅子？

獅子可吃相鄰的獅子，即使對方有保護。要吃兩格外的獅子，走完後目標必須沒有保護，除非第一步還吃掉了步兵和仲人以外的棋子。離開起點後露出的保護線也算。

若非獅子棋子吃掉獅子，對方緊接著的一手不得以非獅子棋子回吃有保護的獅子，但仍可吃無保護的獅子。用獅子回應則按通常獅子規則。升變後的麒麟視同獅子。

## 升變區

對方底部四行為升變區。可升變的棋子進入該區、從區內出發吃子，或步兵和香車到達最底行時可升變。僅經過該區不算。若進入時放棄升變，在區內普通移動且不吃子不會獲得新機會。可離開後重新進入。

走完後翻轉棋子。已升變的棋子不可再升變。步兵或香車到最底行仍未升變則無法再動。

### 重複局面與終局

若循環會使同一局面第四次出現，責任方必須變著。先看是否長將，再看是否單方面連續進攻，否則由開啟循環的一方變著。原地回合也計入。行棋方和臨時的獅子限制均須考慮。

無合法走法者負。雙方可協議和棋。計算子力時忽略最底行不能動的步兵和香車。雙方各剩一個王族則和棋。兩個王族對一個時，多者勝，除非對方能立即吃掉其中一個。雙方各一王族而一方多一枚非步兵、非仲人的棋子，則多子方勝，除非對方能立即吃掉它。

[官方規則](https://www.chushogi-renmei.com/kouza/rule2007.htm) · CouchTomato87 · [Lishogi](https://github.com/WandererXII/lishogi/tree/268c10c7f11d64ad306090c397bb38319c8d8cd3/ui/%40build/pieces/assets/chushogi/intl) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) · WinBoard [HaChu](https://hgm.nubati.net/HaChu.html)

## 棋子走法

本頁的走法圖均以上方為前方。深色格為起點，圓點表示可到達的格子，箭頭表示沿直線不限距離，菱形表示可越過棋子跳到該格。沿線走時不能越過遇到的第一枚棋子，若是對方棋子則可吃掉。

圖旁是國際圖示。走法相同時同時列出原棋與升變棋。每枚棋子只能升變一次。例如，原本的飛車可以升為龍王，但金將升成的飛車不能再升變。

### 角行 · 角 (B)

{{< shogi-move "bishop" "角行 · 角 (B)" "bishop" "leopard_promoted" >}}
沿斜線走任意格。

升變 → **龍馬** · 升變前 ← **猛豹**
{{< /shogi-move >}}

### 盲虎 · 虎 (BT)

{{< shogi-move "blindTiger" "盲虎 · 虎 (BT)" "blindTiger" "" >}}
除正前方外，任一方向走一格。

升變 → **飛鹿**
{{< /shogi-move >}}

### 銅將 · 銅 (C)

{{< shogi-move "copper" "銅將 · 銅 (C)" "copper" "" >}}
向正前方、斜前方或正後方走一格。

升變 → **橫行**
{{< /shogi-move >}}

### 太子 · 太 (CP)

{{< shogi-move "crownPrince" "太子 · 太 (CP)" "" "drunkElephant_promoted" >}}
任一方向走一格。太子是第二枚王棋，王將與太子只要還有一枚就可以繼續下。

不能升變。 · 升變前 ← **醉象**
{{< /shogi-move >}}

### 龍馬 · 馬 (DH)

{{< shogi-move "dragonHorse" "龍馬 · 馬 (DH)" "dragonHorse" "bishop_promoted" >}}
沿斜線走任意格，或橫豎走一格。

升變 → **角鷹** · 升變前 ← **角行**
{{< /shogi-move >}}

### 龍王 · 龍 (DK)

{{< shogi-move "dragonKing" "龍王 · 龍 (DK)" "dragonKing" "rook_promoted" >}}
橫走或豎走任意格，或斜走一格。

升變 → **飛鷲** · 升變前 ← **飛車**
{{< /shogi-move >}}

### 醉象 · 象 (DE)

{{< shogi-move "drunkElephant" "醉象 · 象 (DE)" "drunkElephant" "goBetween_promoted" >}}
除正後方外，任一方向走一格。

升變 → **太子** · 升變前 ← **仲人**
{{< /shogi-move >}}

### 猛豹 · 豹 (FL)

{{< shogi-move "leopard" "猛豹 · 豹 (FL)" "leopard" "" >}}
沿縱線或任一斜線走一格。

升變 → **角行**
{{< /shogi-move >}}

### 飛牛 · 牛 (FO)

{{< shogi-move "flyingOx" "飛牛 · 牛 (FO)" "" "verticalMover_promoted" >}}
沿縱線或任一斜線走任意格。

不能升變。 · 升變前 ← **豎行**
{{< /shogi-move >}}

### 飛鹿 · 鹿 (FS)

{{< shogi-move "flyingStag" "飛鹿 · 鹿 (FS)" "" "blindTiger_promoted" >}}
豎走任意格，橫走或斜走一格。

不能升變。 · 升變前 ← **盲虎**
{{< /shogi-move >}}

### 奔豬 · 猪 (FB)

{{< shogi-move "freeBoar" "奔豬 · 猪 (FB)" "" "sideMover_promoted" >}}
沿橫線或任一斜線走任意格。

不能升變。 · 升變前 ← **橫行**
{{< /shogi-move >}}

### 奔王 · 奔 (FK)

{{< shogi-move "queen" "奔王 · 奔 (FK)" "queen" "phoenix_promoted" >}}
沿橫線、縱線或斜線走任意格。

不能升變。 · 升變前 ← **鳳凰**
{{< /shogi-move >}}

### 仲人 · 仲 (GB)

{{< shogi-move "goBetween" "仲人 · 仲 (GB)" "goBetween" "" >}}
直進或直退一格。

升變 → **醉象**
{{< /shogi-move >}}

### 金將 · 金 (G)

{{< shogi-move "gold" "金將 · 金 (G)" "gold" "pawn_promoted" >}}
橫走、豎走或斜向前走一格。

升變 → **飛車** · 升變前 ← **步兵**
{{< /shogi-move >}}

### 角鷹 · 鷹 (HF)

{{< shogi-move "hornedFalcon" "角鷹 · 鷹 (HF)" "" "dragonHorse_promoted" >}}
除正前方外，沿任一方向走任意格。向正前方可走一格、跳兩格或吃掉相鄰棋子後再前進一步或退回原位。也可走到前方空格再退回，算作 Pass。

不能升變。 · 升變前 ← **龍馬**
{{< /shogi-move >}}

### 玉將 · 玉 (K)

{{< shogi-move "king" "玉將 · 玉 (K)" "king" "" >}}
王棋，可向任一方向走一格。

不能升變。
{{< /shogi-move >}}

### 麒麟 · 麒 (Kr)

{{< shogi-move "kirin" "麒麟 · 麒 (Kr)" "kirin" "" >}}
斜走一格，或橫豎正好跳兩格，可越過棋子。

升變 → **獅子**
{{< /shogi-move >}}

### 香車 · 香 (L)

{{< shogi-move "lance" "香車 · 香 (L)" "lance" "" >}}
向正前方走任意格。

升變 → **白駒**
{{< /shogi-move >}}

### 獅子 · 獅 (Ln)

{{< shogi-move "lion" "獅子 · 獅 (Ln)" "lion" "kirin_promoted" >}}
可走王棋的兩步範圍內任一點。可直接跳過棋子，也可走兩步，中途可轉向。第一步可吃子，第二步可再吃子或退回原位。

不能升變。 · 升變前 ← **麒麟**
{{< /shogi-move >}}

### 步兵 · 歩 (P)

{{< shogi-move "pawn" "步兵 · 歩 (P)" "pawn" "" >}}
向正前方走一格，吃子也一樣。

升變 → **金將**
{{< /shogi-move >}}

### 鳳凰 · 鳳 (Ph)

{{< shogi-move "phoenix" "鳳凰 · 鳳 (Ph)" "phoenix" "" >}}
橫走或豎走一格，或沿斜線正好跳兩格，可越過棋子。

升變 → **奔王**
{{< /shogi-move >}}

### 反車 · 反 (RC)

{{< shogi-move "reverseChariot" "反車 · 反 (RC)" "reverseChariot" "" >}}
沿縱線向前或向後走任意格。

升變 → **鯨鯢**
{{< /shogi-move >}}

### 飛車 · 飛 (R)

{{< shogi-move "rook" "飛車 · 飛 (R)" "rook" "gold_promoted" >}}
橫走或豎走任意格。

升變 → **龍王** · 升變前 ← **金將**
{{< /shogi-move >}}

### 橫行 · 横 (SM)

{{< shogi-move "sideMover" "橫行 · 横 (SM)" "sideMover" "copper_promoted" >}}
橫走任意格，或豎走一格。

升變 → **奔豬** · 升變前 ← **銅將**
{{< /shogi-move >}}

### 銀將 · 銀 (S)

{{< shogi-move "silver" "銀將 · 銀 (S)" "silver" "" >}}
向正前方或任一斜線方向走一格。

升變 → **豎行**
{{< /shogi-move >}}

### 飛鷲 · 鷲 (SE)

{{< shogi-move "soaringEagle" "飛鷲 · 鷲 (SE)" "" "dragonKing_promoted" >}}
橫、豎或斜向後走任意格。向任一斜前方可走一格、跳兩格或吃掉相鄰棋子後沿同一斜線再走一步或退回原位。也可走到斜前方空格再退回，算作 Pass。

不能升變。 · 升變前 ← **龍王**
{{< /shogi-move >}}

### 豎行 · 竪 (VM)

{{< shogi-move "verticalMover" "豎行 · 竪 (VM)" "verticalMover" "silver_promoted" >}}
豎走任意格，或橫走一格。

升變 → **飛牛** · 升變前 ← **銀將**
{{< /shogi-move >}}

### 鯨鯢 · 鯨 (W)

{{< shogi-move "whale" "鯨鯢 · 鯨 (W)" "" "reverseChariot_promoted" >}}
豎走或斜向後走任意格。

不能升變。 · 升變前 ← **反車**
{{< /shogi-move >}}

### 白駒 · 駒 (WH)

{{< shogi-move "whiteHorse" "白駒 · 駒 (WH)" "" "lance_promoted" >}}
豎走或斜向前走任意格。

不能升變。 · 升變前 ← **香車**
{{< /shogi-move >}}
