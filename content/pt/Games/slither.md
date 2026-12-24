---
title: Slither
date: 2021-07-26
weight: 310
description: Jogo dinâmico de conexão para duas pessoas criado por Corey L. Clark, com uma variante avançada.
lastmod: 2026-10-30
---

## Slither, de Corey L. Clark

Slither é um jogo dinâmico de conexão para duas pessoas. Uma joga com as pedras brancas e a outra com as pretas. Surgiu como uma solução simples para os cruzamentos diagonais e os impasses nos jogos de conexão em grade quadrada. Advanced Slither trata de algumas dificuldades que surgiram nos níveis mais altos.

Nenhuma das versões pode terminar empatada. **Corey L. Clark** criou o Slither em 2010 e o revisou em 2018 com o **Advanced Slither**.

Com poucas regras, ambas as versões oferecem muitas possibilidades táticas e estratégicas até para iniciantes.

---

O Little Golem oferece tabuleiros de 9×9 e 13×13 com o mesmo objetivo.

## Regras

### Material

Use um tabuleiro quadrado e pedras de duas cores suficientes para que cada jogador cubra metade do tabuleiro. É possível marcar as bordas de cada lado.

### Objetivo

Crie uma cadeia ortogonal contínua da sua cor entre as bordas atribuídas. As pretas ligam a borda superior à inferior, e as brancas, a esquerda à direita.

![Fig. 1. Exemplo de vitória das brancas](slither-win.svg)

### Como jogar

Jogue nas interseções, começando pelas pretas. A cada turno, é obrigatório colocar uma pedra da sua cor numa interseção livre. Você também pode mover uma pedra sua já no tabuleiro até uma interseção vizinha livre na ortogonal ou na diagonal. As ações podem ocorrer em qualquer ordem. No fim do turno, duas pedras suas vizinhas na diagonal devem ter uma terceira pedra da sua cor que seja vizinha ortogonal de ambas.

![Fig. 2. Posições inválidas e válidas na jogada das pretas](slither-legal-shapes.svg)

#### Passe obrigatório

Na variante com passe obrigatório, no raro caso em que não houver turno válido, escolha **Pass**. Nos demais casos, é proibido passar. A versão original do Little Golem não prevê passe.

---

## Advanced Slither

Esta variante para experientes e iniciantes acrescenta uma restrição ao movimento. A posição é mais estável e pode oferecer maior profundidade estratégica e novas possibilidades táticas. Aqui também não há empate.

### Regras adicionais

**Movimento.** Mova a pedra **antes** da colocação. Só é permitido mover uma pedra se, antes da jogada, ela pertencer a um grupo conectado ortogonalmente que contenha as duas cores.

![Fig. 3. Pedras móveis e imóveis no turno das pretas](slither-mobile-stones.svg)

**Regra de troca.** Para compensar a vantagem da pedra extra das pretas, aplica-se a *pie rule*, que se mostrou pouco eficaz no Slither clássico. No primeiro turno, as brancas podem escolher jogar com as pretas em vez de fazer uma jogada com as brancas.

---

## Estratégia

Crie formas flexíveis e aproveite as formas rígidas do adversário.

A *fig. 2* mostra formas pretas rígidas que as brancas exploram ameaçando cortá-las. Pedras separadas por uma interseção geralmente têm pouca flexibilidade. As que estão a um salto de cavalo de distância são muito flexíveis.

Uma boa tática é distribuir o movimento e a colocação em duas áreas. Se uma das suas ações obrigar o adversário a usar tanto a colocação **quanto** o movimento para responder, você poderá usar a outra ação para obter vantagem local em outro ponto.

### Estratégia de Advanced Slither

Também é possível aproveitar pedras adversárias de pouca utilidade e ligar um grande grupo seu a elas para *ativar* as suas pedras e poder movê-las nos turnos seguintes. A estratégia é especialmente eficaz ao imobilizar as pedras adversárias para impedir que se afastem e desativem as suas.

---

## Links

- [Board Game Geek](https://boardgamegeek.com/boardgame/75957/slither)

© 2021 Corey Lapinas Clark
