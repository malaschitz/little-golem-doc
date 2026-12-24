---
title: Reversi
date: 2026-07-08
weight: 280
description: Um jogo de estratégia em que se viram discos em tabuleiros de vários tamanhos.
---

Reversi é um jogo de estratégia para duas pessoas com discos brancos e pretos. As pretas começam.

## Regras

No tabuleiro quadrado, comece com quatro discos no centro, dois pretos e dois brancos, com os da mesma cor na mesma diagonal.

Coloque um disco em uma casa vazia. Em pelo menos uma das oito direções retas, deve haver um ou mais discos adversários imediatamente ao lado, seguidos de um seu, sem lacunas. Vire todas as linhas assim presas. Pare no primeiro disco da sua cor. Os discos virados não provocam outras viradas nesse turno.

Os jogadores se alternam. Se houver uma colocação válida, ela é obrigatória. Caso contrário, use Pass e deixe o adversário jogar de novo. Quando nenhum dos dois puder jogar, mesmo que restem casas vazias, conte os discos. Contagens iguais dão empate.

Vence quem tiver mais discos no tabuleiro.

## Variantes no Little Golem

| Variante | Tabuleiro |
| --- | --- |
| Tamanho 6×6 | 6×6 |
| Tamanho 8×8 | 8×8 |
| Tamanho 10×10 | 10×10 |
| Tamanho 12×12 | 12×12 |

Cada tamanho também oferece as variantes **Canto** (uma casa indisponível por canto) e **Losango** (três casas indisponíveis por canto). Na variante padrão de 8×8, você também pode escolher um tabuleiro inteiro de 14×14, 16×16, 18×18 ou 20×20.

### Antireversi

Escolha **Antireversi** em 8×8. Você ainda deve jogar se puder e virar todos os discos cercados. Vence quem tiver **menos discos** no fim. Contagens iguais dão empate. Esta variante tem rating próprio.

### HexReversi

![Abertura de HexReversi com jogadas válidas destacadas em verde-claro](/games/hexreversi.png)

Cada lado do hexágono tem seis casas. Há um buraco no centro. As pretas começam. Termine com mais discos da sua cor.

Cada jogador começa com quatro discos. Seis discos cercam o buraco em cores alternadas. Dois ficam frente a frente, uma casa mais para fora, como no diagrama. Só o disco recém-colocado inicia viradas.

Coloque um disco para cercar um ou mais discos adversários entre ele e um disco seu. Vire todas as linhas cercadas nas seis direções. Um espaço vazio ou o buraco central interrompe a linha.

Passe apenas quando não houver jogada. Quando nenhum dos lados puder jogar, conte os discos. Contagens iguais dão empate.

## Links

- [Othello no BoardGameGeek](https://boardgamegeek.com/boardgame/2389/othello)
- [Reversi na Wikipédia](https://en.wikipedia.org/wiki/Reversi)
