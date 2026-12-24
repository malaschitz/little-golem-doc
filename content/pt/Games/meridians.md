---
title: Meridians
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: Meridians 114, caminhos, sobrevivência dos grupos e escolha das cores.
weight: 210
---

Meridians, de Kanare Kato, é um jogo de eliminação. O primeiro formato do Little Golem usa um tabuleiro de 114 pontos e a abertura com regra de troca. As pedras são colocadas nas interseções e não se movem. Pedras adjacentes da mesma cor formam um grupo. Uma pedra isolada também é um grupo.

Um caminho une grupos distintos da mesma cor por uma linha reta de uma ou mais interseções vazias. Um grupo vive se uma de suas pedras tiver um caminho assim.

O primeiro jogador coloca uma pedra branca e uma preta. O segundo pode manter as pretas, deixando as brancas com o primeiro, ou trocar e ficar com as brancas. As brancas jogam em seguida. A segunda pedra de cada cor deve estar em linha reta com a primeira, com pelo menos um ponto vazio entre elas e sem obstáculos.

A partir das brancas, retire primeiro todos os grupos adversários sem caminhos. Se não sobrar nenhuma pedra adversária, você vence de imediato. Caso contrário, coloque uma pedra em um ponto vazio visível a partir de uma pedra sua ao longo de uma linha da grade, sem pedras adversárias no meio. Agora é permitido colocar uma pedra ao lado de outra sua. Use Pass se e somente se não houver colocação possível. Território e número de capturas não valem pontos.

Selecione os pontos do tabuleiro e use **Enviar jogada**. Na abertura, selecione primeiro o ponto da pedra branca e depois o da preta. A escolha de cores fica no tabuleiro. Antes de enviar, você pode cancelar a jogada.

Os adversários virtuais usam a estratégia testada Biased MCTS com verificações adicionais. O equilíbrio da abertura e a força em relação aos jogadores humanos ainda estão em avaliação. Os níveis não equivalem a ratings humanos.

[Regras da editora](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/Meridians_EN.pdf?v=1693585479).

Kanare autorizou a implementação no Little Golem.

![Tabuleiro de Meridians 114 com grupos claros e escuros nas interseções](/games/meridians-board.png)

*Meridians usa 114 interseções. As pedras permanecem imóveis enquanto os grupos ganham ou perdem caminhos entre si.*

## Abertura passo a passo

1. O primeiro jogador seleciona o ponto das brancas e depois o das pretas. Envia as duas colocações numa única jogada inicial.

2. O outro escolhe **Manter cores (pretas)** ou **Trocar cores (brancas)** e envia a escolha. Manter as cores deixa as brancas com o primeiro jogador. A troca dá as brancas a quem escolhe, sem mover as pedras.

3. **As brancas jogam** a segunda pedra e depois as pretas fazem o mesmo. Deve haver pelo menos um ponto vazio numa linha livre entre a segunda pedra de cada cor e a primeira. Elas não podem ser adjacentes.

## Sobrevivência

Um grupo precisa de um caminho até **outro grupo da mesma cor**. Duas pedras da mesma cor separadas por um ponto vazio se sustentam. Duas pedras adjacentes sozinhas formam um grupo e não se sustentam. Uma pedra no meio bloqueia um caminho. Ver outra parte do mesmo grupo não basta.

No jogo normal, é permitido colocar uma pedra ao lado de outra sua. Basta uma linha reta livre até uma pedra da mesma cor já no tabuleiro. A validade da colocação e a sobrevivência são condições diferentes.

Quando o adversário corta o último caminho, você tem um turno para restaurá-lo ou unir o grupo a outro vivo. Se continuar morto, o grupo é retirado no início do turno adversário. O Little Golem resolve essa etapa no fim do seu turno de resgate, para que o outro jogador já veja as retiradas.

A abertura especial estabelece as duas cores antes das retiradas normais.

## Como enviar e corrigir uma jogada

Selecionar um ponto ou uma cor não envia a jogada. Confira e pressione **Enviar jogada**. A escolha de cores indica explicitamente se deseja mantê-las ou trocá-las. Cancele antes do envio para escolher de novo. O tabuleiro controla as colocações válidas e as retiradas. **Pass** só está disponível quando não há colocação válida. Você também pode desistir.

## Formatos e adversários virtuais

O tabuleiro padrão tem **114 pontos** e usa a regra de troca. Em **Subvariante**, escolha **Pequeno · 5/6** ou **Grande · 7/8** para mudar o tamanho com as mesmas regras. Os bots GolemBot One a GolemBot Five estão cadastrados para partidas de teste. Os níveis deles não são calibrados com base nos ratings humanos.

No momento, a análise automática de partidas encerradas não está disponível.
