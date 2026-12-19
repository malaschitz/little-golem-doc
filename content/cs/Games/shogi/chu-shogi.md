---
title: "Chu Shogi."
weight: 20
aliases: ["../chu-shogi/"]
description: "Lví, propagační a soutěžní pravidla na 12 × 12 desce."
---

Každý hráč začíná s 46 kusy na 12 × 12 desce. Vyberte kus vidět své destinace. Zachycené kousky nechat hrát trvale. Chcete-li vyhrát, zachytit nebo spářit soupeřův poslední královský kousek. Podpora opilý slon vytváří korunního prince, který může pokračovat po králově pádu.

![Startovací pozice s mezinárodními obrazy. Lev začíná vedle volného krále.](/games/chu-international.png)

## Čtení kusů

Otevřít **Design hry** paleta pod prknem. Na úzkých obrazovkách otevřené **Herní akce (Základní akce)** a vyberte design. **Kanji.** používá tradiční znaky. **Mezinárodní fotky** používá piktogramy pro každý kus a jeho propagaci. Zkratky vedle jmen kusů jsou použity v pohybu notace. **Schéma pohybu** ukazuje, že kus se pohybuje směrem k vlastnímu směru dopředu. Kruh znamená jeden krok, přímka znamená každou nerušenou vzdálenost, a hvězda značí skok. Pro lev diagram zobrazuje všechny dostupné čtverce. Jeho dva záběry a návrat pohyb jsou vysvětleny níže.

## Hrát lev pohyb

Lev může skákat až na dvě čtverce v jakémkoli směru, nebo udělat dva kroky krále v jedné zatáčce. To může zachytit na prvním kroku a vrátit se na jeho počáteční náměstí. Vyberte cíl, pak vybrat dopad, pokud více než jedna cesta vede tam. Vyberte lví čtverec znovu pro návrat. Návrat přes prázdné náměstí prochází turn. Potvrďte kompletní tah s **Poslat pohyb**.

Například lev na **f6** může přijmout nepřítele na **g7**, pak nepřítel na **h7**, v jednom pořadí . To může také vzít na **g7** a vrátit se do **f6**. Přímý skok z **f6** do **h7** Nechá kus na **g7** na místě.

Dva přilehlí lvi se mohou chytit navzájem. Ze dvou čtverců pryč lev může vzít hájeného nepřátelského lva pouze tehdy, pokud jeho první krok zachytí kousek jiný než pěšec nebo prostředník. Ne-lion, který vezme nepřátelského leva také chrání své vlastní chráněné lvy před okamžitým znovuzachycením.

## Propagace a opakování

Nejbližší čtyři řady soupeře tvoří propagační zónu. Kousek může podporovat, jak vstoupí. Po poklesu, to může podporovat na zajetí z uvnitř zóny, nebo po odchodu a vstupu znovu. Pěšky a, v korespondenci hra, kopí mají další příležitost na poslední hodnosti.

Hráč, který iniciuje opakovanou sekvenci, se musí před čtvrtým výskytem lišit. Trvalá kontrola má přednost a následuje jednostranný útok. Když oba hráči opakovaně projdou na místě, první projít musí být různé.

Podívejte se na ilustrované příklady zachycení lvů a konečných her federace. [Japonská Chu Shogi Federace soutěžní pravidla](https://www.chushogi-renmei.com/kouza/rule2007.htm)


Mezinárodní umělecké dílo CouchTomato87, rasterized for Little Golem. [Lishogi umělecké dílo](https://github.com/WandererXII/lishogi/tree/268c10c7f11d64ad306090c397bb38319c8d8cd3/ui/%40build/pieces/assets/chushogi/intl) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

WinBoard také nabízí grafickou mnemonic set pro Chu Shogi. [HaChu autor; ilustrovaný průvodce](https://hgm.nubati.net/HaChu.html)

## Průvodce kusem

Kupředu je **nahoru** Temná dlaždice je počáteční čtverec. **tečka** označuje dosažitelný náměstí, **šipka** znamená jakoukoli vzdálenost na jasné čáře a **diamant** značky skok přes zásahové kusy. Snímky zastavit na prvním obsazeném náměstí. Můžete zachytit protichůdný kus tam.

Obrázky vedle každého diagramu odpovídají **Mezinárodní fotky** Design. Kde původní a povýšený kus sdílet pohyb, oba obrázky jsou zobrazeny. Propagovaný kus udržuje svůj nový pohyb pro zbytek hry. Pouze originální, nepovzbuzený kus může propagovat. Například, původní věž může stát dračím králem. Zlatý generál, který se již stal věž končí jeho propagace tam.

### Biskup · B)

{{< shogi-move "bishop" "Střelec · 角 (B)" "bishop" "leopard_promoted" >}}
Snímá jakoukoli vzdálenost podél diagonály.

Podporuje **Dračí kůň**. Dosáhla také podpory divokého leoparda.
{{< /shogi-move >}}

### Slepý tygr (BT)

{{< shogi-move "blindTiger" "tygr slepý · 虎 (BT)" "blindTiger" "" >}}
Kroky jeden čtverec v jakémkoli směru kromě přímé dopředu.

Podporuje **Létající jelen**.
{{< /shogi-move >}}

### Měď obecná · (C)

{{< shogi-move "copper" "Obecné mědi · 銅 (C)" "copper" "" >}}
Kroky jeden čtverec rovně vpřed, diagonálně dopředu nebo přímo dozadu.

Podporuje **Boční pohyb**.
{{< /shogi-move >}}

### Korunní princ · (CP)

{{< shogi-move "crownPrince" "Korunní princ · 太 (CP)" "" "drunkElephant_promoted" >}}
Pokud princ nebo král padnou, král může pokračovat ve hře.

Žádné další povýšení. Dosáhl tím, že podpořil opilého slona.
{{< /shogi-move >}}

### Dračí kůň · DH

{{< shogi-move "dragonHorse" "Dračí kůň · 馬 (DH)" "dragonHorse" "bishop_promoted" >}}
Klouže podél jakékoli diagonální. Může také krok jeden čtverec horizontálně nebo vertikálně.

Podporuje **sokol rohatý**. Dosáhli jsme také podpory biskupa.
{{< /shogi-move >}}

### Dračí král · drak (DK)

{{< shogi-move "dragonKing" "Dračí král · 龍 (DK)" "dragonKing" "rook_promoted" >}}
Snímky podél hodnosti nebo souboru. Může také krok jeden čtverec diagonálně.

Podporuje **orel brázdný**. Dosáhla také propagace věže.
{{< /shogi-move >}}

### Opilý slon · magnezit (DE)

{{< shogi-move "drunkElephant" "Opilý slon · 象 (DE)" "drunkElephant" "goBetween_promoted" >}}
Kroky jeden čtverec v jakémkoli směru, kromě přímo dozadu.

Podporuje **Korunní princ**. Dosaženo také podporou prostředníka.
{{< /shogi-move >}}

### Divoký levhart

{{< shogi-move "leopard" "levhart divoký · 豹 (FL)" "leopard" "" >}}
Kroky jeden čtverec rovně vpřed, rovně dozadu nebo podél jakékoli úhlopříčky.

Podporuje **Střelec**.
{{< /shogi-move >}}

### Létající vůl · (FO)

{{< shogi-move "flyingOx" "Létající býk · 牛 (FO)" "" "verticalMover_promoted" >}}
Snímky přímo vpřed, rovně dozadu nebo podél jakékoli úhlopříčky.

Žádné další povýšení. Dosáhl tím, že propagoval vertikální pohyb.
{{< /shogi-move >}}

### Létající jelen (FS)

{{< shogi-move "flyingStag" "Létající jelen · 鹿 (FS)" "" "blindTiger_promoted" >}}
Snímky v obou směrech na jeho souboru. Může také krok jeden čtverec bokem nebo na jakékoli diagonální.

Žádné další povýšení. Dosažen tím, že podporuje slepý tygr.
{{< /shogi-move >}}

### Volně žijící kance · (FB)

{{< shogi-move "freeBoar" "Volný kanec · 猪 (FB)" "" "sideMover_promoted" >}}
Proklouzne bokem nebo podél jakékoli úhlopříčky.

Žádné další povýšení. Dosáhl tím, že podporuje boční stěhovák.
{{< /shogi-move >}}

### Svobodný král (královna) · (FK)

{{< shogi-move "queen" "Svobodný král (královna) · 奔 (FK)" "queen" "phoenix_promoted" >}}
Snímky jakékoliv vzdálenosti podél hodnosti, souboru nebo diagonály.

Žádné další povýšení. Dosažen tím, že propaguje fénix.
{{< /shogi-move >}}

### Přechod · (GB)

{{< shogi-move "goBetween" "Přechod · 仲 (GB)" "goBetween" "" >}}
Kroky jeden čtverec rovně dopředu nebo přímo dozadu.

Podporuje **Opilý slon**.
{{< /shogi-move >}}

### Zlato obecné · ‹ (G)

{{< shogi-move "gold" "Zlatý generál · 金 (G)" "gold" "pawn_promoted" >}}
Kroky jeden čtverec rovně vpřed, diagonálně dopředu, bokem nebo přímo dozadu.

Podporuje **Věž**. Dosáhla také propagace pěšce.
{{< /shogi-move >}}

### sokol rohatý

{{< shogi-move "hornedFalcon" "sokol rohatý · 鷹 (HF)" "" "dragonHorse_promoted" >}}
Skluzavky na všech čtyřech diagonálích, bokem a rovně dozadu. Rovně vpřed může jednou skočit dva čtverce, nebo vzít sousední kus a pokračovat jeden další čtverec dopředu nebo vrátit domů. To může také krok k prázdné přilehlé náměstí v tomto směru a vrátit se, kolem zatáčky.

Žádné další povýšení. Dosáhl tím, že podpořil dračího koně.
{{< /shogi-move >}}

### King · (K)

{{< shogi-move "king" "Král · 玉 (K)" "king" "" >}}
Kroky jeden čtverec v každém směru. Je to královský kus.

Žádná další podpora.
{{< /shogi-move >}}

### Kirin ·  příplatek (kr)

{{< shogi-move "kirin" "Kirin · 麒 (Kr)" "kirin" "" >}}
Kroky jeden čtverec diagonálně, nebo skočí přesně dva čtverce podél hodnosti nebo souboru. Skok prochází přes intervenující náměstí.

Podporuje **Lev**.
{{< /shogi-move >}}

### Lance · L (L)

{{< shogi-move "lance" "Lance · 香 (L)" "lance" "" >}}
Snímky jakékoliv vzdálenosti rovně vpřed.

Podporuje **Kůň bílý**.
{{< /shogi-move >}}

### Lvi · Lvi (Ln)

{{< shogi-move "lion" "Lev · 獅 (Ln)" "lion" "kirin_promoted" >}}
Pohybuje se kdekoliv v rámci dvou královských schodů. Může skákat přímo přes obsazené náměstí, nebo udělat dva po sobě jdoucí kroky, měnící se směr mezi nimi. První krok může zachytit, druhý může zachytit znovu nebo vrátit na počáteční náměstí.

Žádné další povýšení. Dosažen tím, že podporuje kirin.
{{< /shogi-move >}}

### Pěšec · ? ? (P)

{{< shogi-move "pawn" "Pěšec · 歩 (P)" "pawn" "" >}}
Kroky jedna čtverec rovně vpřed. Zachycuje stejně jako se pohybuje.

Podporuje **Zlatý generál**.
{{< /shogi-move >}}

### Phoenix · DGM (Ph)

{{< shogi-move "phoenix" "Fénix · 鳳 (Ph)" "phoenix" "" >}}
Kroky jeden čtverec podél hodnosti nebo souboru, nebo skočí přesně dva čtverce diagonálně přes intervenující náměstí.

Podporuje **Svobodný král (královna)**.
{{< /shogi-move >}}

### Obrácený vůz · (RC)

{{< shogi-move "reverseChariot" "Zpětný vůz · 反 (RC)" "reverseChariot" "" >}}
Snímá jakoukoli vzdálenost přímo vpředu nebo dozadu podél jeho souboru.

Podporuje **Velryba**.
{{< /shogi-move >}}

### Věž · Věž (R)

{{< shogi-move "rook" "Věž · 飛 (R)" "rook" "gold_promoted" >}}
Snímky jakékoliv vzdálenosti podél hodnosti nebo souboru.

Podporuje **Dračí král**. Dosaženo také podporou generála zlata.
{{< /shogi-move >}}

### Boční smyčka · (SM)

{{< shogi-move "sideMover" "Boční pohyb · 横 (SM)" "sideMover" "copper_promoted" >}}
Posune jakoukoli vzdálenost bokem. Může také krok jeden čtverec rovně dopředu nebo dozadu.

Podporuje **Volný kanec**. Dosaženo také podporou generála mědi.
{{< /shogi-move >}}

### Stříbrný obecný · chlorethyl (S)

{{< shogi-move "silver" "Stříbrný generál · 銀 (S)" "silver" "" >}}
Kroky jeden čtverec rovně dopředu nebo podél jakékoli diagonální.

Podporuje **Vertikální posuvník**.
{{< /shogi-move >}}

### Orel vznášející se (SE)

{{< shogi-move "soaringEagle" "orel brázdný · 鷲 (SE)" "" "dragonKing_promoted" >}}
Snímky v šesti směrech: podél řad a souborů a na obou zadních diagonálí. Na obou předních úhlopříček může krok jednou, skok dva čtverce, nebo zachytit na sousedním náměstí a pokračovat na stejné úhlopříčce nebo vrátit domů. To může také krok k prázdné přilehlé náměstí v tomto směru a vrátit se, procházející odbočkou.

Žádné další povýšení. Dosažen tím, že propaguje dračího krále.
{{< /shogi-move >}}

### Vertikální posuvník · (VM)

{{< shogi-move "verticalMover" "Vertikální posuvník · 竪 (VM)" "verticalMover" "silver_promoted" >}}
Posune jakoukoli vzdálenost přímo dopředu nebo dozadu. Může také krok jeden čtverec bokem.

Podporuje **Létající býk**. Dosaženo také podporou stříbrného generála.
{{< /shogi-move >}}

### Velryba · Velryba (W)

{{< shogi-move "whale" "Velryba · 鯨 (W)" "" "reverseChariot_promoted" >}}
Snímky v obou směrech na jeho souboru a podél buď dozadu diagonální.

Žádné další povýšení. Dosáhl tím, že propagoval zadní vůz.
{{< /shogi-move >}}

### Bílý kůň · (WH)

{{< shogi-move "whiteHorse" "Kůň bílý · 駒 (WH)" "" "lance_promoted" >}}
Snímky v obou směrech na jeho souboru a podél buď dopředu diagonální.

Žádné další povýšení.
{{< /shogi-move >}}
