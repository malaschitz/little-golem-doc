---
title: Chu Shogi
weight: 20
aliases:
- ../chu-shogi/
description: Lew, promocje i zasady turniejowe na planszy 12 × 12.
---

Każdy gracz zaczyna z 46 bierkami na planszy 12 × 12. Wybierz bierkę, aby zobaczyć, na które pola może się ruszyć. Zbite bierki opuszczają grę na stałe. Aby wygrać, zbij lub zamatuj ostatnią figurę królewską rywala. Po promocji pijany słoń staje się następcą tronu, dzięki któremu można grać dalej nawet po stracie króla.

![Pozycja początkowa z międzynarodowymi ilustracjami bierek. Lew zaczyna obok wolnego króla.](/games/chu-international.png)

## Jak rozpoznać bierki

Pod planszą otwórz paletę **Wygląd gry**. Na wąskim ekranie otwórz **Opcje partii (⋯)** i wybierz wygląd. **Kanji** to tradycyjne znaki, a **Międzynarodowe ilustracje** przedstawiają każdą bierkę przed promocją i po niej. Skróty obok nazw bierek służą do zapisywania ruchów.

**Diagram ruchu** pokazuje, jak porusza się bierka, z uwzględnieniem jej kierunku gry. Kółko oznacza jeden krok, linia dowolną odległość bez przeszkód, a gwiazdka skok. Diagram lwa pokazuje wszystkie pola w jego zasięgu. Poniżej opisano podwójne bicie i powrót na pole wyjściowe.

## Ruch lwem

Lew może skoczyć na dowolne pole w zasięgu dwóch kroków króla albo wykonać dwa kroki króla w jednej turze. Może zbić bierkę w pierwszym kroku i wrócić na pole wyjściowe. Wybierz pole docelowe, a jeśli prowadzi do niego kilka dróg, wskaż bicie. Aby wrócić, ponownie wybierz pole lwa. Jeśli wyjdziesz na puste pole i wrócisz, oddajesz ruch rywalowi. Zatwierdź cały ruch przyciskiem **Wyślij ruch**.

Przykładowo lew z **f6** może w jednej turze zbić bierkę na **g7**, a następnie drugą na **h7**. Może też bić na **g7** i wrócić na **f6**. Bezpośredni skok z **f6** na **h7** pozostawia bierkę na **g7**.

Dwa sąsiadujące lwy mogą się nawzajem zbić. Z odległości dwóch pól lew może zbić bronionego lwa rywala tylko wtedy, gdy w pierwszym kroku zbije bierkę inną niż pion lub pośrednik. Jeśli lwa zbije inna bierka, rywal nie może w najbliższej turze odpowiedzieć zbiciem bronionego lwa bierką inną niż lew.

## Promocja i powtórzenie pozycji

Cztery początkowe rzędy przeciwnika tworzą strefę promocji. Bierkę można promować, gdy wchodzi do strefy. Jeśli zrezygnujesz z promocji, kolejna okazja nadarzy się przy biciu ze strefy lub po wyjściu z niej i ponownym wejściu. Pion, a w grze korespondencyjnej także lanca, ma dodatkową możliwość promocji w ostatnim rzędzie.

Gracz, który rozpoczął powtarzającą się sekwencję, musi zmienić ruch, zanim pozycja wystąpi po raz czwarty. Jeśli jednak jeden z graczy daje wiecznego szacha lub prowadzi jednostronny atak, to on musi zmienić ruch. Pierwszeństwo ma tu wieczny szach. Jeśli obaj gracze stale wracają na pole wyjściowe bez bicia, ruch musi zmienić ten, który pierwszy oddał w ten sposób kolejkę.

Zobacz ilustrowane przykłady bicia lwem i końcówek w [zasadach turniejowych Japońskiej Federacji Chu Shogi](https://www.chushogi-renmei.com/kouza/rule2007.htm).

Autorem międzynarodowych ilustracji bierek jest CouchTomato87. Na potrzeby Little Golem przekształcono je w obrazy rastrowe. [Grafika z Lishogi](https://github.com/WandererXII/lishogi/tree/268c10c7f11d64ad306090c397bb38319c8d8cd3/ui/%40build/pieces/assets/chushogi/intl) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

WinBoard oferuje również zestaw symboli ułatwiających zapamiętanie ruchów w Chu Shogi. [Ilustrowany przewodnik autora HaChu](https://hgm.nubati.net/HaChu.html).

## Przewodnik po bierkach

Na każdym diagramie ruch naprzód oznacza ruch **w górę**. Ciemne pole oznacza pozycję wyjściową. **Kropka** wskazuje pole w zasięgu bierki, **strzałka** oznacza ruch o dowolną liczbę pól po wolnej linii, a **romb** skok nad bierkami po drodze. Ruch po linii kończy się najpóźniej na pierwszym zajętym polu. Jeśli stoi tam bierka przeciwnika, można ją zbić.

Ilustracje obok diagramów odpowiadają opcji **Międzynarodowe ilustracje**. Jeśli tak samo poruszają się bierka pierwotna i bierka po promocji, widać oba rysunki.

Bierka po promocji zachowuje nowe ruchy do końca partii. Promować można tylko bierkę, która jeszcze nie przeszła promocji. Na przykład wieża z pozycji początkowej może zostać smoczym królem. Złoty generał, który stał się już wieżą, nie może się ponownie promować.

### Goniec · 角 (B)

{{< shogi-move "bishop" "Goniec · 角 (B)" "bishop" "leopard_promoted" >}}
Porusza się po przekątnej o dowolną liczbę pól.

Po promocji → **smoczy koń**. Przed promocją → **groźny lampart**.
{{< /shogi-move >}}

### Ślepy tygrys · 虎 (BT)

{{< shogi-move "blindTiger" "Ślepy tygrys · 虎 (BT)" "blindTiger" "" >}}
Idzie o jedno pole w dowolnym kierunku z wyjątkiem ruchu prosto naprzód.

Po promocji → **latający jeleń**.
{{< /shogi-move >}}

### Miedziany generał · 銅 (C)

{{< shogi-move "copper" "Miedziany generał · 銅 (C)" "copper" "" >}}
Idzie o jedno pole prosto lub ukośnie naprzód albo prosto w tył.

Po promocji → **bocznik**.
{{< /shogi-move >}}

### Następca tronu · 太 (CP)

{{< shogi-move "crownPrince" "Następca tronu · 太 (CP)" "" "drunkElephant_promoted" >}}
Idzie o jedno pole w dowolnym kierunku. Jest drugą figurą królewską. Po stracie króla lub następcy tronu możesz grać dalej, dopóki masz drugą z tych figur.

Nie podlega dalszej promocji. Przed promocją → **pijany słoń**.
{{< /shogi-move >}}

### Smoczy koń · 馬 (DH)

{{< shogi-move "dragonHorse" "Smoczy koń · 馬 (DH)" "dragonHorse" "bishop_promoted" >}}
Porusza się po przekątnej o dowolną liczbę pól. Może też wykonać jeden krok w pionie lub poziomie.

Po promocji → **rogaty sokół**. Przed promocją → **goniec**.
{{< /shogi-move >}}

### Smoczy król · 龍 (DK)

{{< shogi-move "dragonKing" "Smoczy król · 龍 (DK)" "dragonKing" "rook_promoted" >}}
Porusza się wzdłuż rzędów i kolumn o dowolną liczbę pól. Może też wykonać jeden krok po skosie.

Po promocji → **szybujący orzeł**. Przed promocją → **wieża**.
{{< /shogi-move >}}

### Pijany słoń · 象 (DE)

{{< shogi-move "drunkElephant" "Pijany słoń · 象 (DE)" "drunkElephant" "goBetween_promoted" >}}
Idzie o jedno pole w dowolnym kierunku z wyjątkiem ruchu prosto w tył.

Po promocji → **następca tronu**. Przed promocją → **pośrednik**.
{{< /shogi-move >}}

### Groźny lampart · 豹 (FL)

{{< shogi-move "leopard" "Groźny lampart · 豹 (FL)" "leopard" "" >}}
Idzie o jedno pole prosto naprzód, prosto w tył lub po dowolnej przekątnej.

Po promocji → **goniec**.
{{< /shogi-move >}}

### Latający wół · 牛 (FO)

{{< shogi-move "flyingOx" "Latający wół · 牛 (FO)" "" "verticalMover_promoted" >}}
Porusza się pionowo lub po przekątnej o dowolną liczbę pól.

Nie podlega dalszej promocji. Przed promocją → **pionowiec**.
{{< /shogi-move >}}

### Latający jeleń · 鹿 (FS)

{{< shogi-move "flyingStag" "Latający jeleń · 鹿 (FS)" "" "blindTiger_promoted" >}}
Porusza się o dowolną liczbę pól w swojej kolumnie. Może też wykonać jeden krok w bok lub po skosie.

Nie podlega dalszej promocji. Przed promocją → **ślepy tygrys**.
{{< /shogi-move >}}

### Wolny dzik · 猪 (FB)

{{< shogi-move "freeBoar" "Wolny dzik · 猪 (FB)" "" "sideMover_promoted" >}}
Porusza się w bok lub po przekątnej o dowolną liczbę pól.

Nie podlega dalszej promocji. Przed promocją → **bocznik**.
{{< /shogi-move >}}

### Wolny król (hetman) · 奔 (FK)

{{< shogi-move "queen" "Wolny król (hetman) · 奔 (FK)" "queen" "phoenix_promoted" >}}
Porusza się o dowolną liczbę pól wzdłuż rzędu, kolumny lub przekątnej.

Nie podlega dalszej promocji. Przed promocją → **feniks**.
{{< /shogi-move >}}

### Pośrednik · 仲 (GB)

{{< shogi-move "goBetween" "Pośrednik · 仲 (GB)" "goBetween" "" >}}
Idzie o jedno pole prosto naprzód lub prosto w tył.

Po promocji → **pijany słoń**.
{{< /shogi-move >}}

### Złoty generał · 金 (G)

{{< shogi-move "gold" "Złoty generał · 金 (G)" "gold" "pawn_promoted" >}}
Idzie o jedno pole prosto lub ukośnie naprzód, w bok albo prosto w tył.

Po promocji → **wieża**. Przed promocją → **pion**.
{{< /shogi-move >}}

### Rogaty sokół · 鷹 (HF)

{{< shogi-move "hornedFalcon" "Rogaty sokół · 鷹 (HF)" "" "dragonHorse_promoted" >}}
Porusza się o dowolną liczbę pól po wszystkich przekątnych, w bok lub prosto w tył. Prosto naprzód może zrobić krok, skoczyć o dwa pola albo zbić sąsiednią bierkę i przejść jeszcze o pole dalej lub wrócić na pole wyjściowe. Może też zrobić krok prosto naprzód na puste pole i wrócić, oddając ruch.

Nie podlega dalszej promocji. Przed promocją → **smoczy koń**.
{{< /shogi-move >}}

### Król · 玉 (K)

{{< shogi-move "king" "Król · 玉 (K)" "king" "" >}}
Idzie o jedno pole w dowolnym kierunku. Jest figurą królewską.

Nie podlega dalszej promocji.
{{< /shogi-move >}}

### Kirin · 麒 (Kr)

{{< shogi-move "kirin" "Kirin · 麒 (Kr)" "kirin" "" >}}
Idzie o jedno pole po skosie lub skacze dokładnie o dwa pola w pionie lub poziomie, omijając pole pośrednie.

Po promocji → **lew**.
{{< /shogi-move >}}

### Lanca · 香 (L)

{{< shogi-move "lance" "Lanca · 香 (L)" "lance" "" >}}
Porusza się prosto naprzód o dowolną liczbę pól.

Po promocji → **biały koń**.
{{< /shogi-move >}}

### Lew · 獅 (Ln)

{{< shogi-move "lion" "Lew · 獅 (Ln)" "lion" "kirin_promoted" >}}
Dociera na każde pole w zasięgu dwóch kroków króla. Może przeskoczyć zajęte pole albo zrobić dwa kolejne kroki, zmieniając między nimi kierunek. W pierwszym kroku może bić, a w drugim ponownie bić lub wrócić na pole wyjściowe.

Nie podlega dalszej promocji. Przed promocją → **kirin**.
{{< /shogi-move >}}

### Pion · 歩 (P)

{{< shogi-move "pawn" "Pion · 歩 (P)" "pawn" "" >}}
Idzie o jedno pole prosto naprzód. Bije w ten sam sposób.

Po promocji → **złoty generał**.
{{< /shogi-move >}}

### Feniks · 鳳 (Ph)

{{< shogi-move "phoenix" "Feniks · 鳳 (Ph)" "phoenix" "" >}}
Idzie o jedno pole w pionie lub poziomie albo skacze dokładnie o dwa pola po skosie, omijając pole pośrednie.

Po promocji → **wolny król (hetman)**.
{{< /shogi-move >}}

### Odwrócony rydwan · 反 (RC)

{{< shogi-move "reverseChariot" "Odwrócony rydwan · 反 (RC)" "reverseChariot" "" >}}
Porusza się prosto naprzód lub w tył o dowolną liczbę pól.

Po promocji → **wieloryb**.
{{< /shogi-move >}}

### Wieża · 飛 (R)

{{< shogi-move "rook" "Wieża · 飛 (R)" "rook" "gold_promoted" >}}
Porusza się o dowolną liczbę pól wzdłuż rzędu lub kolumny.

Po promocji → **smoczy król**. Przed promocją → **złoty generał**.
{{< /shogi-move >}}

### Bocznik · 横 (SM)

{{< shogi-move "sideMover" "Bocznik · 横 (SM)" "sideMover" "copper_promoted" >}}
Porusza się w bok o dowolną liczbę pól. Może też wykonać jeden krok prosto naprzód lub w tył.

Po promocji → **wolny dzik**. Przed promocją → **miedziany generał**.
{{< /shogi-move >}}

### Srebrny generał · 銀 (S)

{{< shogi-move "silver" "Srebrny generał · 銀 (S)" "silver" "" >}}
Idzie o jedno pole prosto naprzód lub po dowolnej przekątnej.

Po promocji → **pionowiec**.
{{< /shogi-move >}}

### Szybujący orzeł · 鷲 (SE)

{{< shogi-move "soaringEagle" "Szybujący orzeł · 鷲 (SE)" "" "dragonKing_promoted" >}}
Porusza się o dowolną liczbę pól w sześciu kierunkach, wzdłuż rzędów i kolumn oraz po obu przekątnych w tył. Po każdej przekątnej naprzód może zrobić krok, skoczyć o dwa pola albo zbić sąsiednią bierkę i przejść jeszcze o pole po tej samej przekątnej lub wrócić na pole wyjściowe. Może też zrobić krok po skosie naprzód na puste pole i wrócić, oddając ruch.

Nie podlega dalszej promocji. Przed promocją → **smoczy król**.
{{< /shogi-move >}}

### Pionowiec · 竪 (VM)

{{< shogi-move "verticalMover" "Pionowiec · 竪 (VM)" "verticalMover" "silver_promoted" >}}
Porusza się prosto naprzód lub w tył o dowolną liczbę pól. Może też zrobić jeden krok w bok.

Po promocji → **latający wół**. Przed promocją → **srebrny generał**.
{{< /shogi-move >}}

### Wieloryb · 鯨 (W)

{{< shogi-move "whale" "Wieloryb · 鯨 (W)" "" "reverseChariot_promoted" >}}
Porusza się o dowolną liczbę pól wzdłuż swojej kolumny lub po obu przekątnych w tył.

Nie podlega dalszej promocji. Przed promocją → **odwrócony rydwan**.
{{< /shogi-move >}}

### Biały koń · 駒 (WH)

{{< shogi-move "whiteHorse" "Biały koń · 駒 (WH)" "" "lance_promoted" >}}
Porusza się o dowolną liczbę pól wzdłuż swojej kolumny lub po obu przekątnych naprzód.

Nie podlega dalszej promocji. Przed promocją → **lanca**.
{{< /shogi-move >}}
