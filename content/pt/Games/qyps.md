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

Há uma cor a mais que o comprimento do lado. O número de peças é igual ao de casas.

No tabuleiro de lado cinco, usam-se seis cores, 15 peças e um suporte de três para cada jogador.

No tabuleiro de lado oito, usam-se nove cores, 36 peças e um suporte de cinco para cada jogador.

Após a distribuição inicial, escolha entre `swap` e `noswap`.

As pretas mantêm ou trocam os dois suportes iniciais inteiros. As brancas jogam primeiro e depois os jogadores se alternam. Coloque uma ou mais peças do suporte em casas vazias. Você pode incluir peças já colocadas. Todas as casas selecionadas devem formar um caminho único por lados comuns, sem repetição. Um símbolo de cor precisa aparecer em todas as peças do caminho. Combinar vizinhas por cores diferentes não basta.

![Caminho com uma cor em comum](/games/qyps02.png)

Também é possível usar peças já no tabuleiro. Num caminho com curvas, escolha uma das peças adversárias usadas e vire-a para o seu lado. Num caminho em linha reta, vire todas as peças adversárias usadas. Após cada turno, complete os dois suportes com peças do saco.

![Virada das peças adversárias](/games/qyps03.png)

Com o tabuleiro cheio, vence quem tiver um grupo conectado que toque os três lados do triângulo. O Little Golem marca com `+` uma jogada que cria essa conexão.

![Conexão dos três lados](/games/qyps04.png)
