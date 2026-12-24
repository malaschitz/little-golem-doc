---
title: Catchup
date: 2021-07-26
weight: 40
description: Nick Bentley 于 2010 年设计。
lastmod: 2026-10-30
---

## 规则

目标是组成最大的棋群。同色棋子通过共边连成一群，孤子也算一群。当前得分是自己最大棋群的子数，双方起始分均为一。

白先放一子。随后从黑方起，轮流在空格放一或两颗己子。只有对方上回合得分增加且现得分不低于你时，才可放第三子。放第一子前检查这两个条件。棋子不能移动或被吃。

棋盘填满后，依次比较双方最大、第二大、第三大等棋群。首次出现大小不同时，大者获胜；缺少的棋群算零。例如 8、5、2 胜过 8、4、4。

## 变体

### 标准版

正六边形每边五格，共 61 个可用格。

![Catchup · 图 1](/games/catchup01.png)

### 随机

每局生成不同的轮廓。只能在显示的格子落子，缺格不能连群，也不必填满。

![Catchup · 图 2](/games/catchup02.png)

### 7

较大的六边形每边七格，共 127 个可用格。

![Catchup · 图 3](/games/catchup03.png)

## 历史对局

旧版 **STANDARD** 中，如果全盘最大的一组变大，下一方最多可放 3 子，否则开局后最多放 2 子。**RANDOM** 保留原先生成的棋盘。

## 相关链接

[Nick Bentley](https://www.nickbentley.games/my-best-game-i-suspect-ketchup/) · [BoardGameGeek](https://boardgamegeek.com/boardgame/68199/catchup)
