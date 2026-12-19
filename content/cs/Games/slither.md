---
title: "Slither"
date: 2021-07-26
weight: 310
description: "Dynamická hra pro připojení dvou hráčů od Coreyho L. Clarka, která má také pokročilou variantu."
lastmod: 2026-10-30
---

## Slither (od Corey L. Clark)

Slither je dynamické připojení hra pro dva hráče, White a Black. Slither byl koncipován jako jednoduché řešení problému crosscuts nebo slepé uličky ve hře náměstí-board připojení. Pokročilý Slither byl navržen jako způsob, jak se vypořádat s některými problémy hry Slither na vysoké úrovni hry.

Žádná verze Slither nemůže skončit v remíze. Slither byl navržen **Corey L. Clark** v roce 2010 a později revidován jeho vynálezem **Advanced Slither** v roce 2018.

Pro nového hráče, každá verze Slither otevře svět zmatených taktických a strategických možností, s minimální sadou pravidel.

---

Little Golem nabízí 9×9 a 13×13 desek. Stejný cíl připojení platí pro oba.

## Pravidla

### Materiály

Použijte čtvercovou desku a dodávku kamenů ve dvou barvách, s dostatkem kamenů pro každého hráče pokrýt polovinu desky. Můžete také najít něco k označení hrany hráče.

### Cíl hry

Cílem Slither je vytvořit nepřerušený ortogonální řetězec kusů spojující vaše označené hrany desky. Černá si klade za cíl spojit horní a dolní část a bílá se snaží propojit levé a pravé strany.

![fig 1. Příklad hry, kde White vyhrál](slither-win.svg)

### Hra

Hra se hraje na křižovatkách desky. Začneme s Blackem, na otočce, hráč musí umístit kámen své barvy na prázdné křižovatce desky.

Hráč může také volitelně přesunout kámen své barvy, který je již na desce do ortogonálně nebo diagonálně přilehlé průsečíku. Tyto akce mohou být prováděny v jakémkoli pořadí, ale na konci zatáčky, všechny dva diagonálně přilehlé kameny barvy hráče musí být ortogonálně přilehlé k podobné-barevné běžné kámen.

![Obr. 2. Nelegální a právní pozice pro Blackův pohyb](slither-legal-shapes.svg)

#### Nucený průchod

V (spíše nepravděpodobné) případě, že hráč nemá žádný legální pohyb na své straně, musí projít jejich tah. Průchod je jinak přísně zakázáno.

---

## Advanced Slither

Sezónní hráči Slither nebo dokonce nováčci mohou chtít vyzkoušet pokročilou formu Slither, která přidává podmínku v kamenném pohybu. Tato forma hry oba přidává statičtější charakter hrát flexibilnější možná větší strategický rozsah a dodává mnoho taktické dynamiky chybí z originálu. Pokročilý Slither, stejně jako jeho předchůdce, nemůže skončit losováním.

### Dodatečná pravidla

**Pohyb:**  
V Advanced Slither, kameny musí být vždy přesunuty **předchozí** na umístění. Kámen se může pohybovat pouze tehdy, pokud před jeho pohybem, je ve skupině (orthogonally contiguous set) z kamenů skládajících se z barev obou hráčů.

![fig 3. Příklady mobilních a imobilních kamenů na Black's rund](slither-mobile-stones.svg)

**Pie Rule:**  
Vzhledem ke svému prokázanému nedostatku účinnosti v klasickém Slither, *Pie Rule* se objeví zde. Toto pravidlo snižuje výhodu Black s extra kámen na desce. Na první otočce, White Player může rozhodnout hrát jako Černá místo toho, aby jejich vlastní pohyb pomocí bílých kusů.

---

## Strategie

Dobrá strategie ve Slitheru je vytvořit flexibilní tvary pro sebe při využívání nepružných tvarů svého soupeře.

*Obr. 2* ukazuje některé příklady velmi nepružných tvarů pro Černou, které White využívá tím, že hrozí, že prořízne. Obecně platí, neflexibilita pochází z toho, že vaše kameny rozprostírá jeden průsečík. Kameny rytířský pohyb od sebe jsou velmi flexibilní kontrastem.

Dobrá taktika ve Slither je rozdělit váš pohyb a umístění akce mezi dvě místa. Pokud můžete přesunout kámen nebo umístit kámen v pozici, kde to bude trvat jak umístění **a** pohyb vašeho soupeře proti němu, budete moci použít svůj druhý tah získat místní výhodu někde jinde.

### Pokročilá strategie Slither

Pokud hrajete Advanced Slither, existují také strategické pojmy:

- využívání kamenů váš soupeř nemůže dobře využít, a  
- k nim připevnit velkou skupinu vlastních kamenů, aby ** aktivovaly * * tyto kameny, což umožňuje jejich pohyb v následných zatáčkách.

To je obzvláště efektivní, pokud můžete přišít tyto kameny dolů, takže nemohou deaktivovat vaše kameny tím, že se od nich vzdálí.

---

## Odkazy

- [Board Game Geek](https://boardgamegeek.com/boardgame/75957/slither)

© 2021 Corey Lapinas Clark
