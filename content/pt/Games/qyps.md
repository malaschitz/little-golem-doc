---
title: QYPS
date: 2021-07-26
weight: 270
description: Jogo criado por Richard Malaschitz em 2016.
lastmod: 2026-10-30
---

## Regras

Joga-se num tabuleiro triangular com peças de duas faces, uma branca e uma preta. Cada peça mostra duas cores diferentes.

Forme um grupo conectado que toque os três lados do triângulo. Um canto conta para os dois lados adjacentes. A face da peça indica o dono. Os dois símbolos de cor determinam com que outras peças ela pode ser jogada. Cada par possível de cores diferentes aparece uma vez.

![QYPS no aplicativo Little Golem](/games/qyps-app.png)

![Peças de QYPS](/games/qyps01.png)

O número de cores é uma unidade maior que o número de casas de cada lado do triângulo. O número de peças é igual ao de casas.

No tabuleiro com cinco casas de lado, usam-se seis cores e 15 peças. Cada jogador tem um suporte para três peças.

No tabuleiro com oito casas de lado, usam-se nove cores e 36 peças. Cada jogador tem um suporte para cinco peças.

Após a distribuição inicial, escolha entre trocar os suportes (`swap`) e mantê-los (`noswap`).

As pretas mantêm ou trocam os dois suportes iniciais inteiros. As brancas jogam primeiro e depois os jogadores se alternam. Coloque uma ou mais peças do suporte em casas vazias. Você pode incluir peças já colocadas. Todas as casas selecionadas devem formar um caminho único por lados comuns, sem repetição. Um símbolo de cor precisa aparecer em todas as peças do caminho. Combinar vizinhas por cores diferentes não basta.

![Caminho com uma cor em comum](/games/qyps02.png)

Também é possível usar peças já no tabuleiro. Num caminho com curvas, você pode escolher uma das peças adversárias usadas e virá-la para o seu lado. Num caminho em linha reta, vire todas as peças adversárias usadas. Após cada turno, complete os dois suportes com peças do saco.

![Virada das peças adversárias](/games/qyps03.png)

Com o tabuleiro cheio, vence quem tiver um grupo conectado que toque os três lados do triângulo. O Little Golem marca com `+` uma jogada que cria essa conexão.

![Conexão dos três lados](/games/qyps04.png)
