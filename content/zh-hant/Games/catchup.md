---
title: Catchup
date: 2021-07-26
weight: 40
description: Nick Bentley 於 2010 年設計。
lastmod: 2026-10-30
---

## 規則

目標是組成最大的棋群。同色棋子透過共邊連成一群，孤子也算一群。當前得分是自己最大棋群的子數，雙方起始分均為一。

白先放一子。隨後從黑方起，輪流在空格放一或兩顆己子。只有對方上回合得分增加且現得分不低於你時，才可放第三子。放第一子前檢查這兩個條件。棋子不能移動或被吃。

棋盤填滿後，依次比較雙方最大、第二大、第三大等棋群。首次出現大小不同時，大者獲勝；缺少的棋群算零。例如 8、5、2 勝過 8、4、4。

## 變體

### 標準版

正六邊形每邊五格，共 61 個可用格。

![Catchup · 圖 1](/games/catchup01.png)

### 隨機

每局生成不同的輪廓。只能在顯示的格子落子，缺格不能連群，也不必填滿。

![Catchup · 圖 2](/games/catchup02.png)

### 7

較大的六邊形每邊七格，共 127 個可用格。

![Catchup · 圖 3](/games/catchup03.png)

## 歷史對局

舊版 **STANDARD** 中，如果全盤最大的一組變大，下一方最多可放 3 子，否則開局後最多放 2 子。**RANDOM** 保留原先生成的棋盤。

## 相關連結

[Nick Bentley](https://www.nickbentley.games/my-best-game-i-suspect-ketchup/) · [BoardGameGeek](https://boardgamegeek.com/boardgame/68199/catchup)
