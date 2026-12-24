---
title: StreetSoccer
date: 2021-07-26
weight: 320
description: Regras e notação do futebol de tabuleiro de Corné van Moorsel.
lastmod: 2026-10-30
---

StreetSoccer é um jogo de futebol de tabuleiro para duas pessoas criado por Corné van Moorsel. O Little Golem mantém a sequência de jogo on-line da versão original em Java.

![StreetSoccer no aplicativo Little Golem](/games/soccer-app.png)

## Disposição

A equipe amarela defende o gol de baixo e a vermelha defende o de cima. Cada equipe tem cinco jogadores, incluindo o goleiro. O goleiro e um jogador de linha já estão em campo. A primeira fase se resume a duas jogadas.

- O amarelo posiciona mais três jogadores de linha em casas livres permitidas.
- O vermelho faz o mesmo.
- Cada equipe deve escalar pelo menos um jogador na metade adversária.
- Não se pode começar no círculo central.
- Só o goleiro pode ocupar as duas casas em frente ao próprio gol, exceto quando a bola estiver ali.

A equipe amarela dá a saída. A distância do chute é a diferença entre o maior e o menor valor dos dois dados virtuais. Resultados iguais são desconsiderados. Só a bola se move e não se pode marcar gol.

## Turno

Em cada turno normal, o jogo gera de forma determinística um resultado de 1 a 6 para o dado. Escolha uma das cinco peças e mova-a na horizontal ou vertical pelo número de passos indicado no dado. Você pode mudar de direção entre os passos, mas não atravessar casas ocupadas.

Se alcançar a bola antes de esgotar os passos, o jogador para na bola e chuta. Os passos restantes determinam a distância do chute. O Little Golem calcula todos os destinos válidos.

## Movimento da bola

Chute em qualquer uma das oito direções. Uma vez por chute, pode mudar de linha reta para diagonal ou de diagonal para linha reta. A bola não atravessa adversários. Um companheiro que recebe um passe chuta imediatamente pela distância restante, escolhendo outra direção e podendo mudá-la uma vez.

A bola deve ficar ao alcance dos adversários. O Little Golem rejeita jogadas que cerquem a bola a ponto de torná-la inacessível.

## Gol e reinício do jogo

Cruze a linha de fundo adversária pelas quatro colunas centrais, partindo de uma das duas casas logo à frente do gol. A equipe que sofreu o gol coloca o goleiro em uma das duas casas reservadas e repõe a bola com um resultado de 2 a 6 no dado.

## Fim da partida e pontos do torneio

O tempo regulamentar termina depois de 52 jogadas on-line. Vence quem estiver à frente. Em caso de empate, há uma prorrogação de até 20 jogadas. O primeiro gol decide a partida. Se ninguém marcar na prorrogação, vence quem marcou o último gol. Sem gols, há empate.

A pontuação segue o sistema original de StreetSoccer.

- Vitória no tempo regulamentar — 5 pontos para o vencedor, 0 para o perdedor.
- Vitória na prorrogação — 4 para o vencedor, 1 para o perdedor.
- Empate com gols — 3 para quem marcou por último, 2 para o outro.
- Empate sem gols — 2 pontos para cada um.

## Notação das jogadas

A notação compatível com Java usa estes códigos.

- `Pabcdef` para posicionar três jogadores.
- `Bxy` para o chute inicial.
- `Mabcd` para mover apenas o jogador.
- `Mabcd|Bxy` para o movimento do jogador seguido de um chute.
- `Pxy|Buv` para a posição do goleiro e a reposição da bola após um gol.

## Links

- [Board Game Geek](https://boardgamegeek.com/boardgame/3421/streetsoccer)
