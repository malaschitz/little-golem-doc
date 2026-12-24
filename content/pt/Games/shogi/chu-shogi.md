---
title: Chu Shogi
weight: 20
aliases:
- ../chu-shogi/
description: O leão, as promoções e as regras de competição no tabuleiro de 12 × 12.
---

Cada jogador começa com 46 peças em 12 × 12. Selecione uma peça para ver os destinos possíveis. As peças capturadas saem do jogo em definitivo. Vença capturando ou dando mate à última peça real adversária. Ao promover o elefante bêbado, você ganha um príncipe herdeiro que pode continuar após a queda do rei.

![Posição inicial com peças internacionais ilustradas. O leão começa ao lado do rei livre.](/games/chu-international.png)

## Como reconhecer as peças

Abra a paleta **Estilo do jogo** abaixo do tabuleiro. Em telas estreitas, abra **Ações da partida (⋯)** e escolha uma aparência. **Kanji** usa os caracteres tradicionais. **Ilustrações internacionais** usa pictogramas para cada peça e sua promoção. As abreviações ao lado dos nomes servem para a notação das jogadas. **Diagrama de movimento** mostra os movimentos orientados para a frente da peça. Um círculo representa um passo. Uma linha indica que a peça pode percorrer qualquer distância sem obstáculos e uma estrela indica um salto. Para o leão, o diagrama mostra todas as casas alcançáveis. As duas capturas e o retorno são explicados abaixo.

## Como mover o leão

O leão pode saltar até duas casas em qualquer direção ou dar dois passos de rei num turno. Pode capturar no primeiro passo e voltar à casa inicial. Selecione o destino e depois escolha a captura se houver vários caminhos. Para voltar, selecione novamente a casa do leão. Voltar por uma casa vazia equivale a passar a vez. Confirme a jogada completa com **Enviar jogada**.

Um leão em **f6** pode capturar uma peça adversária em **g7** e depois outra em **h7** no mesmo turno. Também pode capturar em **g7** e voltar a **f6**. Um salto direto de **f6** para **h7** deixa a peça em **g7** no lugar.

Um leão pode capturar um leão adjacente mesmo que esteja defendido. Para capturar um leão a duas casas de distância, o alvo deve ficar sem defesa após a jogada, a menos que o primeiro passo também capture uma peça que não seja peão nem intermediário. Uma linha descoberta ao sair da casa de origem conta como defesa.

Se outra peça capturar um leão, na resposta imediata o adversário não pode usar uma peça que não seja leão para capturar um leão defendido. Ainda se pode capturar um leão sem defesa. Se a resposta for de um leão, aplicam-se as regras normais do leão. Para essas regras, um kirin promovido é um leão.

## Promoção e repetição

As quatro fileiras mais próximas do adversário formam a zona de promoção. Uma peça pode ser promovida ao entrar nela. Se recusar, pode ser promovida ao capturar partindo de dentro da zona ou ao sair e entrar de novo. Os peões e, no jogo por correspondência, as lanças têm outra oportunidade na última fileira.

Quem inicia uma sequência repetida deve variar antes da quarta ocorrência. O xeque perpétuo tem prioridade, seguido do ataque unilateral. Se ambos passarem repetidamente sem se mover, deve variar quem passou primeiro.

Consulte os exemplos ilustrados da federação sobre capturas do leão e finais. [Regras de competição da Federação Japonesa de Chu Shogi](https://www.chushogi-renmei.com/kouza/rule2007.htm)

Peças internacionais ilustradas por CouchTomato87, rasterizadas para o Little Golem. [Ilustrações do Lishogi](https://github.com/WandererXII/lishogi/tree/268c10c7f11d64ad306090c397bb38319c8d8cd3/ui/%40build/pieces/assets/chushogi/intl) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

O WinBoard também oferece um conjunto gráfico mnemônico para Chu Shogi. [Guia ilustrado do autor do HaChu](https://hgm.nubati.net/HaChu.html)

## Guia das peças

Em todos os diagramas, o avanço é **para cima**. A peça escura indica a casa inicial. Um **ponto** indica uma casa que a peça pode alcançar. Uma **seta** indica que a peça pode percorrer qualquer distância numa linha livre e um **losango** indica um salto sobre as peças intermediárias. Ao deslizar uma peça, pare na primeira casa ocupada. Se houver uma peça adversária ali, você pode capturá-la.

As imagens ao lado de cada diagrama correspondem à aparência **Ilustrações internacionais**. Quando uma peça original e uma promovida têm o mesmo movimento, aparecem ambas. A peça promovida mantém o novo movimento até o fim da partida. Só uma peça original ainda não promovida pode ser promovida. Uma torre original pode virar rei dragão. Um general de ouro que já virou torre não pode ser promovido de novo.

### Bispo · 角 (B)

{{< shogi-move "bishop" "Bispo · 角 (B)" "bishop" "leopard_promoted" >}}
Desliza qualquer distância na diagonal.

Vira **cavalo dragão**. Também pode resultar da promoção do leopardo feroz.
{{< /shogi-move >}}

### Tigre cego · 虎 (BT)

{{< shogi-move "blindTiger" "Tigre cego · 虎 (BT)" "blindTiger" "" >}}
Dá um passo em qualquer direção, exceto diretamente para a frente.

Vira **cervo voador**.
{{< /shogi-move >}}

### General de cobre · 銅 (C)

{{< shogi-move "copper" "General de cobre · 銅 (C)" "copper" "" >}}
Dá um passo para uma das três casas à frente ou para a casa logo atrás.

Vira **movedor lateral**.
{{< /shogi-move >}}

### Príncipe herdeiro · 太 (CP)

{{< shogi-move "crownPrince" "Príncipe herdeiro · 太 (CP)" "" "drunkElephant_promoted" >}}
Dá um passo em qualquer direção. É uma segunda peça real. Se o príncipe ou o rei cair, o outro pode continuar.

Não é promovido de novo. Resulta da promoção do elefante bêbado.
{{< /shogi-move >}}

### Cavalo dragão · 馬 (DH)

{{< shogi-move "dragonHorse" "Cavalo dragão · 馬 (DH)" "dragonHorse" "bishop_promoted" >}}
Desliza em qualquer diagonal. Também pode dar um passo na horizontal ou vertical.

Vira **falcão de chifres**. Também pode resultar da promoção do bispo.
{{< /shogi-move >}}

### Rei dragão · 龍 (DK)

{{< shogi-move "dragonKing" "Rei dragão · 龍 (DK)" "dragonKing" "rook_promoted" >}}
Desliza por uma fileira ou coluna. Também pode dar um passo na diagonal.

Vira **águia ascendente**. Também pode resultar da promoção da torre.
{{< /shogi-move >}}

### Elefante bêbado · 象 (DE)

{{< shogi-move "drunkElephant" "Elefante bêbado · 象 (DE)" "drunkElephant" "goBetween_promoted" >}}
Dá um passo em qualquer direção, exceto diretamente para trás.

Vira **príncipe herdeiro**. Também pode resultar da promoção do intermediário.
{{< /shogi-move >}}

### Leopardo feroz · 豹 (FL)

{{< shogi-move "leopard" "Leopardo feroz · 豹 (FL)" "leopard" "" >}}
Dá um passo diretamente para a frente, para trás ou em qualquer diagonal.

Vira **bispo**.
{{< /shogi-move >}}

### Boi voador · 牛 (FO)

{{< shogi-move "flyingOx" "Boi voador · 牛 (FO)" "" "verticalMover_promoted" >}}
Desliza diretamente para a frente, para trás ou em qualquer diagonal.

Não é promovido de novo. Resulta da promoção do movedor vertical.
{{< /shogi-move >}}

### Cervo voador · 鹿 (FS)

{{< shogi-move "flyingStag" "Cervo voador · 鹿 (FS)" "" "blindTiger_promoted" >}}
Desliza nos dois sentidos da coluna. Também pode dar um passo para o lado ou em qualquer diagonal.

Não é promovido de novo. Resulta da promoção do tigre cego.
{{< /shogi-move >}}

### Javali livre · 猪 (FB)

{{< shogi-move "freeBoar" "Javali livre · 猪 (FB)" "" "sideMover_promoted" >}}
Desliza para os lados ou em qualquer diagonal.

Não é promovido de novo. Resulta da promoção do movedor lateral.
{{< /shogi-move >}}

### Rei livre (dama) · 奔 (FK)

{{< shogi-move "queen" "Rei livre (dama) · 奔 (FK)" "queen" "phoenix_promoted" >}}
Desliza qualquer distância por uma fileira, coluna ou diagonal.

Não é promovido de novo. Resulta da promoção da fênix.
{{< /shogi-move >}}

### Intermediário · 仲 (GB)

{{< shogi-move "goBetween" "Intermediário · 仲 (GB)" "goBetween" "" >}}
Dá um passo diretamente para a frente ou para trás.

Vira **elefante bêbado**.
{{< /shogi-move >}}

### General de ouro · 金 (G)

{{< shogi-move "gold" "General de ouro · 金 (G)" "gold" "pawn_promoted" >}}
Dá um passo para a frente em linha reta ou na diagonal, para o lado ou diretamente para trás.

Vira **torre**. Também pode resultar da promoção do peão.
{{< /shogi-move >}}

### Falcão de chifres · 鷹 (HF)

{{< shogi-move "hornedFalcon" "Falcão de chifres · 鷹 (HF)" "" "dragonHorse_promoted" >}}
Desliza nas quatro diagonais, para os lados ou diretamente para trás. Para a frente, pode dar um passo, saltar duas casas ou capturar a peça vizinha e seguir uma casa ou voltar ao início. Também pode avançar uma casa vazia e voltar, passando a vez.

Não é promovido de novo. Resulta da promoção do cavalo dragão.
{{< /shogi-move >}}

### Rei · 玉 (K)

{{< shogi-move "king" "Rei · 玉 (K)" "king" "" >}}
Dá um passo em qualquer direção. É uma peça real.

Não é promovido.
{{< /shogi-move >}}

### Kirin · 麒 (Kr)

{{< shogi-move "kirin" "Kirin · 麒 (Kr)" "kirin" "" >}}
Dá um passo na diagonal ou salta exatamente duas casas por uma fileira ou coluna. O salto passa sobre a casa intermediária.

Vira **leão**.
{{< /shogi-move >}}

### Lança · 香 (L)

{{< shogi-move "lance" "Lança · 香 (L)" "lance" "" >}}
Desliza qualquer distância diretamente para a frente.

Vira **cavalo branco**.
{{< /shogi-move >}}

### Leão · 獅 (Ln)

{{< shogi-move "lion" "Leão · 獅 (Ln)" "lion" "kirin_promoted" >}}
Alcança qualquer casa que esteja a um ou dois passos de rei. Pode saltar diretamente sobre uma casa ocupada ou dar dois passos consecutivos mudando de direção. Pode capturar no primeiro passo e no segundo capturar de novo ou voltar à casa inicial.

Não é promovido de novo. Resulta da promoção do kirin.
{{< /shogi-move >}}

### Peão · 歩 (P)

{{< shogi-move "pawn" "Peão · 歩 (P)" "pawn" "" >}}
Avança uma casa em linha reta. Captura da mesma forma.

Vira **general de ouro**.
{{< /shogi-move >}}

### Fênix · 鳳 (Ph)

{{< shogi-move "phoenix" "Fênix · 鳳 (Ph)" "phoenix" "" >}}
Dá um passo por uma fileira ou coluna ou salta exatamente duas casas na diagonal, passando sobre a casa intermediária.

Vira **rei livre (dama)**.
{{< /shogi-move >}}

### Carro reverso · 反 (RC)

{{< shogi-move "reverseChariot" "Carro reverso · 反 (RC)" "reverseChariot" "" >}}
Desliza qualquer distância diretamente para a frente ou para trás pela coluna.

Vira **baleia**.
{{< /shogi-move >}}

### Torre · 飛 (R)

{{< shogi-move "rook" "Torre · 飛 (R)" "rook" "gold_promoted" >}}
Desliza qualquer distância por uma fileira ou coluna.

Vira **rei dragão**. Também pode resultar da promoção do general de ouro.
{{< /shogi-move >}}

### Movedor lateral · 横 (SM)

{{< shogi-move "sideMover" "Movedor lateral · 横 (SM)" "sideMover" "copper_promoted" >}}
Desliza qualquer distância para os lados. Também pode dar um passo diretamente para a frente ou para trás.

Vira **javali livre**. Também pode resultar da promoção do general de cobre.
{{< /shogi-move >}}

### General de prata · 銀 (S)

{{< shogi-move "silver" "General de prata · 銀 (S)" "silver" "" >}}
Dá um passo diretamente para a frente ou em qualquer diagonal.

Vira **movedor vertical**.
{{< /shogi-move >}}

### Águia ascendente · 鷲 (SE)

{{< shogi-move "soaringEagle" "Águia ascendente · 鷲 (SE)" "" "dragonKing_promoted" >}}
Desliza em seis direções pelas fileiras, colunas e duas diagonais para trás. Nas diagonais para a frente, pode dar um passo, saltar duas casas ou capturar na casa vizinha e seguir na mesma diagonal ou voltar ao início. Também pode dar um passo para uma casa vazia nessa direção e voltar, passando a vez.

Não é promovida de novo. Resulta da promoção do rei dragão.
{{< /shogi-move >}}

### Movedor vertical · 竪 (VM)

{{< shogi-move "verticalMover" "Movedor vertical · 竪 (VM)" "verticalMover" "silver_promoted" >}}
Desliza qualquer distância diretamente para a frente ou para trás. Também pode dar um passo para o lado.

Vira **boi voador**. Também pode resultar da promoção do general de prata.
{{< /shogi-move >}}

### Baleia · 鯨 (W)

{{< shogi-move "whale" "Baleia · 鯨 (W)" "" "reverseChariot_promoted" >}}
Desliza nos dois sentidos da coluna e nas duas diagonais para trás.

Não é promovida de novo. Resulta da promoção do carro reverso.
{{< /shogi-move >}}

### Cavalo branco · 駒 (WH)

{{< shogi-move "whiteHorse" "Cavalo branco · 駒 (WH)" "" "lance_promoted" >}}
Desliza nos dois sentidos da coluna e nas duas diagonais para a frente.

Não é promovido de novo. Resulta da promoção da lança.
{{< /shogi-move >}}
