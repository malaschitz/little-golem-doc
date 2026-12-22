---
title: "Chu Shogi"
weight: 20
aliases: ["../chu-shogi/"]
description: "Pohyb lva, povyšování a soutěžní pravidla na desce 12×12."
---

Každý hráč začíná se 46 figurami na desce 12×12. Výběrem figury zobrazíte pole, na která může táhnout. Sebrané figury se už do hry nevracejí. Vítězíte, když seberete soupeřovu poslední královskou figuru nebo jí dáte mat. Povýšením opilého slona vznikne korunní princ, který může ve hře pokračovat i po pádu krále.

![Výchozí postavení s mezinárodními obrázkovými symboly. Lev začíná vedle dámy (volného krále).](/games/chu-international.png)

## Jak se vyznat ve figurách

Pod deskou otevřete nabídku **Vzhled hry**. Na úzkých obrazovkách otevřete **Herní akce (⋯)** a vyberte vzhled. Volba **Kandži** zobrazuje tradiční znaky. Při volbě **Mezinárodní obrázky** má každá figura i její povýšená podoba vlastní obrázkový symbol. Zkratky vedle názvů figur se používají v zápisu tahů.

**Diagram pohybu** ukazuje možné tahy figury z jejího pohledu ve směru vpřed. Kroužek znamená jeden krok, čára libovolnou vzdálenost po volné linii a hvězdička skok. U lva ukazuje diagram všechna dosažitelná pole. Jak může lev sebrat dvě figury nebo se vrátit na výchozí pole, vysvětluje následující oddíl.

## Jak táhnout lvem

Lev může v jediném tahu skočit až o dvě pole kterýmkoli směrem nebo udělat dva kroky jako král. Při prvním kroku může sebrat figuru a pak se vrátit na výchozí pole. Vyberte cílové pole. Pokud k němu vede více cest, zvolte, kterou figuru chcete sebrat. Chcete-li se vrátit na výchozí pole, vyberte znovu pole se lvem. Návratem přes prázdné pole vynecháte tah. Celý tah potvrďte tlačítkem **Odeslat tah**.

Například lev na **f6** může v jednom tahu sebrat soupeřovu figuru na **g7** a potom další na **h7**. Může také brát na **g7** a vrátit se na **f6**. Při přímém skoku z **f6** na **h7** zůstane figura na **g7** na místě.

Dva sousední lvi se mohou vzájemně brát. Ze vzdálenosti dvou polí může lev sebrat krytého soupeřova lva pouze tehdy, když při prvním kroku sebere jinou figuru než pěšce nebo prostředníka. Pokud soupeřova lva seberete jinou figurou než lvem, jsou vaši vlastní krytí lvi chráněni před okamžitým odvetným braním.

## Povyšování a opakování pozic

Zónu povýšení tvoří čtyři řady nejbližší soupeři. Figuru můžete povýšit při vstupu do této zóny. Pokud povýšení odmítnete, můžete ji později povýšit při braní zahájeném uvnitř zóny nebo poté, co zónu opustí a znovu do ní vstoupí. Pěšci a v korespondenčních partiích také kopí mají další možnost povýšení na poslední řadě.

Hráč, který zahájil opakující se posloupnost tahů, musí před čtvrtým výskytem stejné pozice zahrát jinak. Při určování, kdo má změnit tah, se nejprve posuzuje věčný šach a poté jednostranný útok. Pokud oba hráči opakovaně vynechávají tah návratem na původní pole, musí svůj tah změnit ten, kdo vynechal jako první.

Ilustrované příklady braní lvů a koncovek najdete v [soutěžních pravidlech Japonské federace Chu Shogi](https://www.chushogi-renmei.com/kouza/rule2007.htm).

Autorem mezinárodních obrázkových symbolů figur je CouchTomato87. Pro Little Golem byly převedeny do rastrové podoby. [Grafika z Lishogi](https://github.com/WandererXII/lishogi/tree/268c10c7f11d64ad306090c397bb38319c8d8cd3/ui/%40build/pieces/assets/chushogi/intl) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Také WinBoard nabízí sadu obrázků pro Chu Shogi, které pomáhají zapamatovat si pohyb figur. [Ilustrovaný průvodce od autora programu HaChu](https://hgm.nubati.net/HaChu.html)

## Přehled figur

Na všech diagramech znamená pohyb **nahoru** tah vpřed. Tmavé pole je výchozí. **Tečka** označuje pole, na které lze táhnout, **šipka** pohyb na libovolnou vzdálenost po volné linii a **kosočtverec** skok přes mezilehlé figury. Při pohybu po přímce se figura musí zastavit nejpozději na prvním obsazeném poli. Stojí-li na něm soupeřova figura, můžete ji sebrat.

Obrázky vedle diagramů odpovídají vzhledu **Mezinárodní obrázky**. Pohybují-li se původní a povýšená figura stejně, jsou zobrazeny oba obrázky. Povýšená figura si svůj nový způsob pohybu ponechá do konce partie. Povýšit lze pouze původní, dosud nepovýšenou figuru. Například původní věž se může povýšit na dračího krále. Zlatého generála, který se už povýšil na věž, však dále povýšit nelze.

### Střelec · 角 (B)

{{< shogi-move "bishop" "Střelec · 角 (B)" "bishop" "leopard_promoted" >}}
Táhne o libovolný počet polí po úhlopříčce.

Povyšuje se na **dračího koně**. Střelec může vzniknout také povýšením divokého levharta.
{{< /shogi-move >}}

### Slepý tygr · 虎 (BT)

{{< shogi-move "blindTiger" "Slepý tygr · 虎 (BT)" "blindTiger" "" >}}
Táhne o jedno pole všemi směry s výjimkou přímého kroku vpřed.

Povyšuje se na **létajícího jelena**.
{{< /shogi-move >}}

### Měděný generál · 銅 (C)

{{< shogi-move "copper" "Měděný generál · 銅 (C)" "copper" "" >}}
Táhne o jedno pole přímo vpřed, šikmo vpřed nebo přímo vzad.

Povyšuje se na **bočního jezdce**.
{{< /shogi-move >}}

### Korunní princ · 太 (CP)

{{< shogi-move "crownPrince" "Korunní princ · 太 (CP)" "" "drunkElephant_promoted" >}}
Táhne o jedno pole kterýmkoli směrem. Je druhou královskou figurou. Padne-li princ nebo král, druhá královská figura může ve hře pokračovat.

Vzniká povýšením opilého slona. Dále se nepovyšuje.
{{< /shogi-move >}}

### Dračí kůň · 馬 (DH)

{{< shogi-move "dragonHorse" "Dračí kůň · 馬 (DH)" "dragonHorse" "bishop_promoted" >}}
Táhne o libovolný počet polí po úhlopříčce. Může také táhnout o jedno pole vodorovně nebo svisle.

Povyšuje se na **sokola rohatého**. Dračí kůň může vzniknout také povýšením střelce.
{{< /shogi-move >}}

### Dračí král · 龍 (DK)

{{< shogi-move "dragonKing" "Dračí král · 龍 (DK)" "dragonKing" "rook_promoted" >}}
Táhne o libovolný počet polí po řadě nebo sloupci. Může také táhnout o jedno pole šikmo.

Povyšuje se na **vznášejícího se orla**. Dračí král může vzniknout také povýšením věže.
{{< /shogi-move >}}

### Opilý slon · 象 (DE)

{{< shogi-move "drunkElephant" "Opilý slon · 象 (DE)" "drunkElephant" "goBetween_promoted" >}}
Táhne o jedno pole všemi směry s výjimkou přímého kroku vzad.

Povyšuje se na **korunního prince**. Opilý slon může vzniknout také povýšením prostředníka.
{{< /shogi-move >}}

### Divoký levhart · 豹 (FL)

{{< shogi-move "leopard" "Divoký levhart · 豹 (FL)" "leopard" "" >}}
Táhne o jedno pole přímo vpřed, přímo vzad nebo kterýmkoli směrem po úhlopříčce.

Povyšuje se na **střelce**.
{{< /shogi-move >}}

### Létající vůl · 牛 (FO)

{{< shogi-move "flyingOx" "Létající vůl · 牛 (FO)" "" "verticalMover_promoted" >}}
Táhne o libovolný počet polí přímo vpřed, přímo vzad nebo kterýmkoli směrem po úhlopříčce.

Vzniká povýšením svislého jezdce. Dále se nepovyšuje.
{{< /shogi-move >}}

### Létající jelen · 鹿 (FS)

{{< shogi-move "flyingStag" "Létající jelen · 鹿 (FS)" "" "blindTiger_promoted" >}}
Táhne o libovolný počet polí oběma směry po svém sloupci. Může také táhnout o jedno pole do strany nebo kterýmkoli směrem po úhlopříčce.

Vzniká povýšením slepého tygra. Dále se nepovyšuje.
{{< /shogi-move >}}

### Volný kanec · 猪 (FB)

{{< shogi-move "freeBoar" "Volný kanec · 猪 (FB)" "" "sideMover_promoted" >}}
Táhne o libovolný počet polí do strany nebo kterýmkoli směrem po úhlopříčce.

Vzniká povýšením bočního jezdce. Dále se nepovyšuje.
{{< /shogi-move >}}

### Dáma (volný král) · 奔 (FK)

{{< shogi-move "queen" "Dáma (volný král) · 奔 (FK)" "queen" "phoenix_promoted" >}}
Táhne o libovolný počet polí po řadě, sloupci nebo úhlopříčce.

Vzniká povýšením fénixe. Dále se nepovyšuje.
{{< /shogi-move >}}

### Prostředník · 仲 (GB)

{{< shogi-move "goBetween" "Prostředník · 仲 (GB)" "goBetween" "" >}}
Táhne o jedno pole přímo vpřed nebo přímo vzad.

Povyšuje se na **opilého slona**.
{{< /shogi-move >}}

### Zlatý generál · 金 (G)

{{< shogi-move "gold" "Zlatý generál · 金 (G)" "gold" "pawn_promoted" >}}
Táhne o jedno pole přímo vpřed, šikmo vpřed, do strany nebo přímo vzad.

Povyšuje se na **věž**. Zlatý generál může vzniknout také povýšením pěšce.
{{< /shogi-move >}}

### Sokol rohatý · 鷹 (HF)

{{< shogi-move "hornedFalcon" "Sokol rohatý · 鷹 (HF)" "" "dragonHorse_promoted" >}}
Táhne o libovolný počet polí všemi čtyřmi směry po úhlopříčkách, do stran a přímo vzad. Přímo vpřed může postoupit o jedno pole, skočit o dvě pole nebo sebrat sousední figuru a pak pokračovat ještě o jedno pole vpřed či se vrátit na výchozí pole. Může také postoupit na volné sousední pole přímo před sebou a vrátit se, čímž vynechá tah.

Vzniká povýšením dračího koně. Dále se nepovyšuje.
{{< /shogi-move >}}

### Král · 玉 (K)

{{< shogi-move "king" "Král · 玉 (K)" "king" "" >}}
Táhne o jedno pole kterýmkoli směrem. Je to královská figura.

Nepovyšuje se.
{{< /shogi-move >}}

### Kirin · 麒 (Kr)

{{< shogi-move "kirin" "Kirin · 麒 (Kr)" "kirin" "" >}}
Táhne o jedno pole šikmo nebo skáče přesně o dvě pole po řadě či sloupci. Při skoku může mezilehlé pole přeskočit, i když je obsazené.

Povyšuje se na **lva**.
{{< /shogi-move >}}

### Kopí · 香 (L)

{{< shogi-move "lance" "Kopí · 香 (L)" "lance" "" >}}
Táhne o libovolný počet polí přímo vpřed.

Povyšuje se na **bílého koně**.
{{< /shogi-move >}}

### Lev · 獅 (Ln)

{{< shogi-move "lion" "Lev · 獅 (Ln)" "lion" "kirin_promoted" >}}
Může se přesunout na kterékoli pole v dosahu dvou kroků krále. Může přímo přeskočit obsazené pole nebo udělat dva kroky za sebou a mezi nimi změnit směr. Prvním krokem může vzít figuru, druhým může vzít další nebo se vrátit na výchozí pole.

Vzniká také povýšením kirina. Dále se nepovyšuje.
{{< /shogi-move >}}

### Pěšec · 歩 (P)

{{< shogi-move "pawn" "Pěšec · 歩 (P)" "pawn" "" >}}
Táhne o jedno pole přímo vpřed. Stejným způsobem i bere.

Povyšuje se na **zlatého generála**.
{{< /shogi-move >}}

### Fénix · 鳳 (Ph)

{{< shogi-move "phoenix" "Fénix · 鳳 (Ph)" "phoenix" "" >}}
Táhne o jedno pole vodorovně či svisle nebo skáče přesně o dvě pole šikmo. Při skoku mezilehlé pole přeskočí.

Povyšuje se na **dámu (volného krále)**.
{{< /shogi-move >}}

### Obrácený vůz · 反 (RC)

{{< shogi-move "reverseChariot" "Obrácený vůz · 反 (RC)" "reverseChariot" "" >}}
Táhne o libovolný počet polí přímo vpřed nebo vzad po svém sloupci.

Povyšuje se na **velrybu**.
{{< /shogi-move >}}

### Věž · 飛 (R)

{{< shogi-move "rook" "Věž · 飛 (R)" "rook" "gold_promoted" >}}
Táhne o libovolný počet polí po řadě nebo sloupci.

Povyšuje se na **dračího krále**. Věž může vzniknout také povýšením zlatého generála.
{{< /shogi-move >}}

### Boční jezdec · 横 (SM)

{{< shogi-move "sideMover" "Boční jezdec · 横 (SM)" "sideMover" "copper_promoted" >}}
Táhne o libovolný počet polí do strany. Může také táhnout o jedno pole přímo vpřed nebo vzad.

Povyšuje se na **volného kance**. Boční jezdec může vzniknout také povýšením měděného generála.
{{< /shogi-move >}}

### Stříbrný generál · 銀 (S)

{{< shogi-move "silver" "Stříbrný generál · 銀 (S)" "silver" "" >}}
Táhne o jedno pole přímo vpřed nebo kterýmkoli směrem po úhlopříčce.

Povyšuje se na **svislého jezdce**.
{{< /shogi-move >}}

### Vznášející se orel · 鷲 (SE)

{{< shogi-move "soaringEagle" "Vznášející se orel · 鷲 (SE)" "" "dragonKing_promoted" >}}
Táhne o libovolný počet polí v šesti směrech, a to po řadách a sloupcích a po obou úhlopříčkách vzad. Šikmo vpřed na kteroukoli stranu může postoupit o jedno pole, skočit o dvě pole nebo sebrat figuru na sousedním poli a poté pokračovat po stejné úhlopříčce o další pole či se vrátit na výchozí pole. Může také postoupit šikmo vpřed na volné sousední pole a vrátit se, čímž vynechá tah.

Vzniká povýšením dračího krále. Dále se nepovyšuje.
{{< /shogi-move >}}

### Svislý jezdec · 竪 (VM)

{{< shogi-move "verticalMover" "Svislý jezdec · 竪 (VM)" "verticalMover" "silver_promoted" >}}
Táhne o libovolný počet polí přímo vpřed nebo vzad. Může také táhnout o jedno pole do strany.

Povyšuje se na **létajícího vola**. Svislý jezdec může vzniknout také povýšením stříbrného generála.
{{< /shogi-move >}}

### Velryba · 鯨 (W)

{{< shogi-move "whale" "Velryba · 鯨 (W)" "" "reverseChariot_promoted" >}}
Táhne o libovolný počet polí oběma směry po svém sloupci a po obou úhlopříčkách vzad.

Vzniká povýšením obráceného vozu. Dále se nepovyšuje.
{{< /shogi-move >}}

### Bílý kůň · 駒 (WH)

{{< shogi-move "whiteHorse" "Bílý kůň · 駒 (WH)" "" "lance_promoted" >}}
Táhne o libovolný počet polí oběma směry po svém sloupci a po obou úhlopříčkách vpřed.

Vzniká povýšením kopí. Dále se nepovyšuje.
{{< /shogi-move >}}
