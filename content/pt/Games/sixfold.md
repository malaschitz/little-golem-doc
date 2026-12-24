---
title: Sixfold
date: 2026-03-20
weight: 300
description: Um jogo abstrato para duas pessoas com 36 casas ativas, seis cores, seis formas e tabuleiro sorteado.
---

## Sixfold

Sixfold é um jogo de conexão e agrupamento para duas pessoas em 36 casas. Cada uma das 36 peças tem uma combinação única de forma e cor. Há seis formas e seis cores.

![Posição de Sixfold](/games/sixfold01.png)

Quem joga com as formas (`Shapes`) começa. O outro joga com as cores (`Colors`).

## Como jogar um turno

No início, o tabuleiro está vazio e há seis peças aleatórias à escolha.

Primeiro, se quiser, deslize uma peça já no tabuleiro em linha reta. Vá o mais longe possível, parando logo antes de outra peça, uma lacuna ou a borda. Independentemente disso, coloque uma peça da oferta em uma casa livre jogável. Reponha a oferta até seis enquanto houver peças na reserva. Passe a vez.

## Disposições aleatórias

A disposição é sorteada na preparação e não constitui uma variante distinta. Todos os formatos têm 36 casas ativas.

- `Square` — quadrado de 6×6.
- `Hex` — hexágono sem o centro e com seis direções de vizinhança.
- `Cross` — cruz de 7×7 sem as três casas de cada canto e a casa central.
- `Triangle` — triângulo isósceles de lado 8 composto de hexágonos, semelhante aos tabuleiros de WYPS.

## Movimento

Se decidir mover antes da colocação, deslize uma peça em linha reta até encontrar a borda, uma casa inativa ou outra peça. No quadrado e na cruz, use as quatro direções ortogonais. No hexágono e no triângulo, use as seis direções hexagonais.

## Pontuação

Após a última colocação, encontre os grupos conectados de cada forma, ignorando as cores. Repita para as cores, ignorando as formas. Cada grupo de n peças vale n × (n − 1) ÷ 2. Assim, uma vale 0, duas valem 1, três valem 3 e quatro valem 6. Some todos os grupos de cada jogador. Vence o maior total. Totais iguais dão empate.
