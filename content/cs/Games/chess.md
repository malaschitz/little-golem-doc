---
title: "Šachy"
date: 2021-07-12
weight: 50
description: "Klasická desková hra pro dva hráče."
lastmod: 2026-10-30
---

Šachy patří k nejoblíbenějším deskovým hrám na světě, zejména v Evropě a Americe.

![Šachová partie](/games/chess01.jpeg)
[Raffaello Sorbi](https://en.wikipedia.org/wiki/Raffaello_Sorbi) – La partita a scacchi (Šachová partie)

![Šachy v aplikaci Little Golem](/games/chess-app.png)

## Pravidla

Klasické šachy se hrají na šachovnici 8×8. Začíná bílý. Každý hráč má na začátku krále, dámu, dvě věže, dva střelce, dva jezdce a osm pěšců. Cílem je dát soupeřovu králi mat.

Jednotlivé kameny se pohybují podle běžných šachových pravidel.

- **Král** táhne o jedno pole kterýmkoli směrem. Při splnění obvyklých podmínek může provést rošádu.
- **Dáma** táhne o libovolný počet polí vodorovně, svisle nebo šikmo.
- **Věž** táhne o libovolný počet polí vodorovně nebo svisle.
- **Střelec** táhne o libovolný počet polí šikmo.
- **Jezdec** skáče do tvaru písmene L, tedy o dvě pole v jednom směru a o jedno pole kolmo k němu.
- **Pěšec** postupuje o jedno pole vpřed, z výchozího pole může i o dvě. Bere o jedno pole šikmo vpřed a může brát i mimochodem (en passant). Na poslední řadě se promění v jinou figuru.

Pokud hráč nemá žádný přípustný tah a jeho král je v šachu, dostal mat a prohrává. Nemá-li hráč žádný přípustný tah a jeho král v šachu není, nastal pat a partie končí remízou.

Podrobnější informace najdete na těchto stránkách.

- [Šachy na Wikipedii](https://en.wikipedia.org/wiki/Chess#Rules)
- [Pravidla šachu na Wikipedii](https://en.wikipedia.org/wiki/Rules_of_chess)
- [FIDE](https://www.fide.com/) – Mezinárodní šachová federace
- [chess.com](https://www.chess.com/learn-how-to-play-chess) – animace a videa

## Varianta Chess960

**Chess960** se také označuje jako **Fischerovy šachy** (Fischer random chess) nebo **Chess9LX**. Šachovnice, kameny i cíl hry jsou stejné jako v klasických šachách. Výchozí rozmístění figur na první a poslední řadě se losuje. Střelci každého hráče musí stát na polích opačných barev a král musí stát mezi oběma věžemi. Pěšci začínají jako obvykle na druhé a sedmé řadě.

I v této variantě lze provést rošádu. Král a věž po ní stojí na stejných polích jako v klasických šachách. Po krátké rošádě stojí král na sloupci g a věž na sloupci f, po dlouhé rošádě stojí král na sloupci c a věž na sloupci d. Platí obvyklé podmínky. Král ani příslušná věž se dosud nesměli pohnout. Král nesmí být v šachu, přejít přes napadené pole ani na něm skončit.

![Příklad výchozího postavení v Chess960](https://upload.wikimedia.org/wikipedia/commons/thumb/8/84/Chess960_example_init_position.png/1024px-Chess960_example_init_position.png)

Více na [Wikipedii](https://en.wikipedia.org/wiki/Fischer_random_chess).

## Varianta Crazyhouse

Crazyhouse je oblíbená šachová varianta podobná hře bughouse, ke které však stačí dva hráči. Kameny, které soupeři vezmete, můžete později nasadit zpět na šachovnici.

Sebrané kameny změní barvu a přejdou do vaší zálohy. V každém tahu můžete buď zahrát běžný šachový tah, nebo nasadit jeden kámen ze zálohy na volné pole.

Na Little Golemu platí obvyklá pravidla Crazyhouse.

- Pěšce nesmíte nasadit na první ani osmou řadu.
- Nasazeným kamenem můžete dát šach.
- Vezmete-li figuru, která vznikla proměnou pěšce, do zálohy získáte opět pěšce.
- Pro mat a remízu jinak platí stejná pravidla jako v klasických šachách.

Více na [Wikipedii](https://en.wikipedia.org/wiki/Crazyhouse).

## Varianta Grand Chess

Grand Chess je varianta šachu na velké šachovnici, kterou v roce 1984 vymyslel nizozemský autor her Christian Freeling. Velmistr Larry Kaufman o ní napsal, že „je to opravdu vynikající hra a zaslouží si více příznivců“.

![Šachovnice a figury pro Grand Chess](https://upload.wikimedia.org/wikipedia/commons/a/a6/Grand_Chess_set.jpg)

Hraje se na šachovnici 10×10. Kromě obvyklých šachových kamenů má každý hráč dva pěšce navíc a dvě figury, které kombinují pohyb jiných figur.

- **Maršál** táhne jako věž nebo jezdec.
- **Kardinál** táhne jako střelec nebo jezdec.

Rošáda není povolena. Pěšci mohou z výchozí řady postoupit o jedno nebo dvě pole a mohou brát mimochodem. Pěšec se smí proměnit pouze ve figuru své barvy, kterou už soupeř sebral. Na osmé nebo deváté řadě je proměna dobrovolná. Na desáté řadě je povinná, pokud je k dispozici některá sebraná figura.

O Grand Chess si nejlépe přečtete přímo na autorově webu [www.mindsports.nl](https://www.mindsports.nl/index.php/arena/grand-chess/23-about-grand-chess).

[Wikipedie](https://en.wikipedia.org/wiki/Grand_Chess)

## Varianta Seirawan Chess

Seirawanovy šachy (S-chess) vymysleli velmistr Yasser Seirawan a Bruce Harper. Platí pravidla klasických šachů, každý hráč však má navíc v záloze dvě figury známé z Capablancových šachů. Slon (kancléř) kombinuje pohyb věže a jezdce a silou se vyrovná dámě. Jestřáb (kardinál) kombinuje pohyb střelce a jezdce a je o něco slabší než dáma.

Když některá z figur poprvé opustí své výchozí pole na zadní řadě, můžete na právě uvolněné pole ihned nasadit jednu figuru ze zálohy. Přesun i nasazení tvoří jediný tah. Pokud této možnosti nevyužijete, na dané pole už později figuru ze zálohy nasadit nemůžete. Na pěšce se toto pravidlo nevztahuje.

Při rošádě lze figuru ze zálohy nasadit na pole uvolněné králem nebo věží. Pěšci se mohou proměnit i ve slona nebo jestřába.

[YouTube](https://www.youtube.com/watch?v=Nht2TqabPr0)
