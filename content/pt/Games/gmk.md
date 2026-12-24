---
title: Gomoku
date: 2021-07-26
weight: 160
description: Jogo clássico da China antiga.
---

Gomoku, também conhecido como Cinco em linha, é um jogo abstrato de estratégia. Tradicionalmente se joga com as pedras brancas e pretas e o tabuleiro de Go. Como em geral as pedras não são movidas nem retiradas, também é possível jogar com lápis e papel. O jogo é conhecido por nomes diferentes em muitos países.

![Gomoku no aplicativo Little Golem](/games/gmk-app.png)

## Regras

Forme uma linha contínua da sua cor na horizontal, vertical ou diagonal. As pretas começam. Após a abertura, os jogadores se alternam colocando uma pedra por turno em uma interseção vazia. As pedras ficam onde foram colocadas. A linha não pode dobrar nem saltar lacunas.

## Variantes

### Gomoku

No tabuleiro de 19 × 19, as pretas começam no centro. As brancas respondem livremente. A segunda pedra preta deve ficar fora do quadrado central de 7 × 7. Também são excluídos os quatro pontos a exatamente quatro passos do centro na horizontal ou vertical. As brancas jogam livremente e as restrições terminam.

Cinco ou mais pedras em linha vencem. O Little Golem limita a partida a 150 jogadas. Ao atingir o limite sem vencedor, há empate.

![Zona proibida para a segunda pedra preta](/games/gmk01.png)

### Gomoku Pro

Use 15 × 15 para Pro e 9 × 9 para Pro 9. O primeiro jogador coloca de uma a cinco pedras alternando cores a partir do preto. O segundo pode trocar de lado com o primeiro ou continuar. Mantenha a sequência de cores após a preparação.

Para trocar de lado, escolha **Trocar** (`swap`). Depois, coloque uma pedra por turno.

Cinco ou mais pedras em linha vencem. Não há empate. Quem já não puder alinhar cinco perde. Procure um segmento de cinco sem nenhuma pedra adversária, inclusive nas bordas.

![Posição de Gomoku Pro](/games/gmk02.png)

### Gomoku Pro 9×9

No tabuleiro de 9×9, valem as mesmas regras da versão Pro. Na imagem, as pretas vencem.

![Vitória das pretas em Gomoku Pro 9×9](/games/gmk03.png)

### Freestyle

O Gomoku livre (Freestyle) usa um tabuleiro de 19 × 19. As pretas podem começar em qualquer lugar. Não há troca, áreas restritas nem formações proibidas para nenhum dos lados.

Qualquer cor vence com cinco ou mais pedras em linha. Se o tabuleiro encher sem vencedor, há empate.

### Swap2

Swap2 usa 15 × 15. O primeiro jogador coloca uma preta, uma branca e uma preta. O segundo escolhe uma cor ou acrescenta duas pedras, primeiro uma branca e depois uma preta. Nesse caso, o primeiro escolhe a cor. O outro fica com a cor restante. As brancas jogam a seguir.

As duas cores precisam de exatamente cinco. Uma linha mais longa é permitida, mas não vence. Se o tabuleiro encher sem linha vencedora, há empate.

### Partidas gravadas de Renju

O visualizador também aceita Renju em 15×15 com abertura Taraguchi-10. As pretas vencem com exatamente cinco pedras e não podem fazer uma linha mais longa, um duplo quatro ou um duplo três. As brancas vencem com pelo menos cinco. Esse formato só está disponível para rever partidas.

## Links

[Wikipedia](https://en.wikipedia.org/wiki/Gomoku#Tournament_Opening_Rules)
