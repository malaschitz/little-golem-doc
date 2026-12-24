---
title: Quantum Control
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: Quantum Control padrão, preparação, capturas e pontuação nas sete regiões.
weight: 260
---

Quantum Control, de Néstor Romeral Andrés e Kanare Kato, tem 49 casas jogáveis divididas em sete regiões de sete casas e 12 espaços que não podem ser ocupados. As pretas começam com uma pedra. A partir das brancas, os jogadores se alternam colocando duas pedras por turno, em regiões diferentes sempre que possível. Quando as 49 casas estiverem ocupadas, as brancas iniciam as capturas.

Quando as 49 casas estiverem ocupadas, as brancas começam. No seu turno, escolha Pass ou faça um salto com uma pedra sua. Conte as vizinhas da mesma cor antes do movimento, inclusive além das fronteiras. Salte exatamente esse número de passos em uma das seis direções retas até uma pedra adversária e retire-a. Passe por cima das pedras ou lacunas no caminho e conte cada lacuna como um passo. Uma pedra sem vizinhas da mesma cor não pode saltar.

Você pode escolher Pass mesmo quando houver uma captura disponível. A partida termina após dois passes seguidos ou quando ninguém puder saltar. Cada região pertence à cor com mais pedras restantes nela. Regiões empatadas ou vazias não pontuam. Vence quem tiver mais regiões. Se houver empate, vence quem fez a última captura.

O primeiro formato do Little Golem usa a disposição padrão sem Blitz nem troca. Selecione as colocações ou a origem e o destino da captura e use **Enviar jogada**. Você pode cancelar jogadas em preparação. **Pass** só está disponível durante as capturas.

Os adversários virtuais usam um motor alfa-beta aprimorado e testado de forma independente. No nível mais alto, a busca atinge uma profundidade de até 12 jogadas, com um limite de 200.000 nós e um limite de tempo flexível de 2 segundos. Os níveis inferiores não são calibrados com base nos ratings humanos. A análise de partidas encerradas é separada dos bots que escolhem as jogadas e não está disponível nesta implementação.

[Regras da editora](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/QuantumControl_QuantumLeap_EN.pdf?v=1782373284).

Richard confirmou o acordo com Néstor para a implementação.

![Tabuleiro de Quantum Control com sete regiões, espaços escuros e pedras das duas cores](/games/qcontrol-board.png)

*As sete regiões decidem o resultado. Os espaços escuros contam para a distância dos saltos, mas não podem conter pedras.*

## Preparação passo a passo

1. As pretas colocam **uma** pedra em qualquer casa jogável.

2. As brancas colocam **duas**, depois as pretas colocam duas e assim por diante, alternadamente.

3. As pedras devem ir para regiões diferentes se ainda houver espaço em pelo menos duas regiões. Só quando restar espaço numa única região é que as duas podem ir para lá.

4. Com as 49 casas ocupadas, as pretas têm 25 pedras e as brancas 24. **As brancas iniciam as capturas**, embora as pretas tenham iniciado a colocação.

Na colocação padrão, não é permitido passar nem trocar de cor. Os doze espaços escuros entre as regiões nunca podem ser ocupados.

## Exemplo de captura

Uma pedra com duas vizinhas da mesma cor salta exatamente dois passos em linha reta numa das seis direções até uma pedra adversária. Não pode saltar apenas um passo nem parar numa casa livre. Retire a pedra adversária e substitua-a pela pedra movida.

As pedras intermediárias não bloqueiam o salto. Os espaços vazios contam para a distância, mas não podem ser destinos. Conte as pedras vizinhas **antes** de mover, mesmo além das fronteiras. Sem vizinhas da mesma cor, a pedra não pode se mover. Capture uma única pedra por turno, sem sequências de capturas múltiplas.

## Passes, fim e pontuação

Durante as capturas, você pode passar mesmo que possa capturar e deve passar se não puder. Uma captura zera a contagem de passes consecutivos. A partida termina após dois passes seguidos ou assim que nenhuma das cores puder capturar.

Uma região com três brancas e duas pretas pertence às brancas. Uma região com uma de cada cor ou sem pedras não pertence a ninguém. Quatro regiões vencem três, independentemente do total de pedras. Em caso de empate em regiões, vence quem fez a **última captura**. Passar não muda o autor da última captura.

## Como enviar e corrigir uma jogada

Para colocar, escolha uma casa jogável vazia e depois a segunda, se necessário. Para capturar, selecione a sua pedra e depois o destino. Confira a jogada e pressione **Enviar jogada**. Selecionar as casas não envia o turno. Cancele antes do envio para escolher de novo. Na fase de captura, envie **Pass** como uma jogada normal. Também é possível desistir.

## Formatos e adversários virtuais

Escolha **Posição inicial aleatória** para que o servidor execute uma sequência válida de colocações e comece pela posição resultante. Caso contrário, os jogadores dispõem as peças. Esta é a versão padrão sem Blitz nem troca. Quantum Leap é um jogo distinto, com outras regras. Os bots GolemBot One a GolemBot Five estão cadastrados para partidas de teste. Os níveis não são calibrados com base nos ratings humanos. A análise de partidas encerradas ainda não está disponível.
