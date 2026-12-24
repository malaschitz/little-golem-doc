---
title: Fendo
date: 2023-04-30
weight: 120
description: Dieter Stein 設計的抽象策略棋。
lastmod: 2026-10-30
---

![Fendo · Little Golem 應用程式](/games/fendo-app.jpg)

## 規則

在 49 格中圍住更多格子。紅從左邊中點開始，藍從右邊中點開始，各另有六枚棋子在手。紅先，輪流選擇移動並建圍欄，或放子而不建圍欄。

舊版 Little Golem 棋譜中也可能出現主動 Pass。標準規則要求能走必走。

選開放區中的一枚己子，可原地不動或沿橫豎線穿過任意個空格，最多直角轉彎一次。不能穿過圍欄、棋子或封閉區。隨後必須在終點與相鄰格之間的空邊建一段圍欄。

圍欄同時阻擋雙方。不跨過圍欄或盤邊，沿橫豎可到達的格子構成一個區域。Little Golem 原版中，只有一色棋子的區域即歸該方封閉，可含多子。無子或有兩色的區域保持開放。最多只能有一個開放區。封閉區內的棋子不可再動。

標準版中圍欄不能圍出無子區域。封閉區恰有一子。至多一個區域可含多子，即使同色也一樣。此版本無合法行動時必須 Pass。

也可從手中放一枚棋子到開放區內某己子一步能合法到達的空格。原棋子不動，本回合不建圍欄。

全部區域封閉後，區域主人每格得一分，包括有子的格。未用棋子不計分。分高者勝。共 49 格，不能和棋。

## 在 Little Golem 上游戲

Little Golem 採用 7×7 棋盤。記錄 A1-B1/e 表示從 A1 移到 B1，在 B1 東側築籬。單個座標表示從手中放子。Resign 立即認輸。

## 相關連結

[spielstein.com](https://spielstein.com/games/fendo) · [規則](https://spielstein.com/games/fendo/rules) · [Board Game Geek](https://boardgamegeek.com/boardgame/159333/fendo) · [線上商店](https://www.spielewerkstatt.eu/gb/strategy-tactics/100-fendo.html)
