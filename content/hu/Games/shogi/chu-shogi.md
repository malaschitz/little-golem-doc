---
title: Csú sógi
weight: 20
aliases:
- ../chu-shogi/
description: Az oroszlán, az előléptetés és a versenyszabályok a 12×12-es táblán.
---

Szente kezd és a 12. sor felé halad. Gote az 1. sor felé halad. A 12 × 12-es táblán mindkét félnek 46 bábuja van. Felváltva egy bábuval léptek. A bábu keskeny vége jelzi, merre van előre az adott játékos számára. Saját bábura nem léphetsz. A leütött ellenséges bábu végleg lekerül a tábláról. Nincs visszahelyezés.

Üsd le az ellenfél utolsó királyi bábuját vagy adj mattot. A király és a trónörökös királyi bábu. Ha mindkettőd megvan, az egyiket feláldozhatod és folytathatod.

![Kezdőállás nemzetközi jelekkel. Az oroszlán a szabad király mellett van.](/games/chu-international.png)

## A figurák megjelenítése

A tábla alatt nyisd meg a megjelenést, keskeny képernyőn a játékműveleteket (⋯). Válassz írásjegyeket vagy nemzetközi jeleket. A rövidítések a lépésjegyzékben szerepelnek. Az alkalmazás ábráján a bábu menetiránya mutat előre. A kör egy lépést, a vonal tetszőleges távolságot, a csillag ugrást jelöl. Az oroszlánnál minden elérhető mező látszik.

## Az oroszlán

Az oroszlán 獅 egy vagy két királylépést tesz bármely irányba, szabadon irányt váltva. Mindkét lépéssel üthet. Közvetlenül a körülötte lévő 5 × 5-ös terület peremének bármely mezőjére is ugorhat a köztes bábutól függetlenül. Ugráskor csak az érkezési mezőn üt.

Ütés után a kiinduló mezőre visszatérni igui. Üres szomszédra lépni és ütés nélkül visszatérni jitto. Mindkettő egy-egy lépésnek számít. Jelöld ki a köztes áldozatot a kétlépcsős ütés és az ugrás megkülönböztetéséhez.

Az f6-on álló oroszlán üthet g7-en, majd h7-en is, vagy visszatérhet f6-ra. Ha egyből h7-re ugrik, a g7-en álló bábu megmarad. A visszatéréshez koppints ismét az oroszlán mezőjére, majd küldd el a teljes lépést.

### Mikor üthető az oroszlán?

Az oroszlán védett szomszédos oroszlánt is üthet. Két mezőnyire csak akkor üthet oroszlánt, ha a cél a lépés után védtelen, kivéve, ha az első lépésrész gyalogtól és közvetítőtől különböző bábut is üt. A kiinduló mező elhagyásával megnyíló vonal védelemnek számít.

Ha nem oroszlán üt oroszlánt, a másik fél a közvetlen válaszlépésben nem üthet védett oroszlánt nem oroszlán bábuval. Védtelen oroszlán üthető. Oroszlán válaszlépésére az oroszlán szokásos szabályai vonatkoznak. Az átváltozott kirin oroszlánnak számít.

## Átváltozási zóna

Az ellenfél négy otthoni sora az átváltozási zóna. A jogosult bábu belépéskor, a zónából indított ütéskor, illetve gyalogként vagy lándzsaként az utolsó sor elérésekor változhat át. Az áthaladás nem elég. Ha belépéskor nem változtatod át, zónán belüli ütés nélküli lépés nem ad új esélyt. Kiléphetsz és újra beléphetsz.

A lépés végén fordítsd meg a bábut. Az előléptetett bábu nem léphet újra elő. Az utolsó sorban maradt előléptetés nélküli gyalog vagy lándzsa mozdulatlan.

### Ismétlés és befejezés

Ha ugyanaz a ciklus negyedszer hozná vissza az állást, a felelősnek változtatnia kell. Elsőként a folyamatos sakkot adó, majd az egyoldalúan támadó, különben a ciklust kezdő fél köteles eltérni. A helyben maradó lépések számítanak. A soron következő fél és az oroszlán ideiglenes korlátozása is számít.

Aki nem tud lépni, veszít. Megállapodhattok döntetlenben. Az utolsó sor mozdulatlan gyalogjai és lándzsái nem számítanak az anyagba. Két magányos királyi bábu döntetlen. Kettő egy ellen nyer, kivéve, ha a magányos azonnal ütheti az egyiket. Egy-egy királyi bábu és egy további, gyalogtól és közvetítőtől eltérő bábu esetén annak gazdája nyer, ha az ellenfél nem ütheti le azonnal.

[Hivatalos szabályok](https://www.chushogi-renmei.com/kouza/rule2007.htm) · CouchTomato87 · [Lishogi](https://github.com/WandererXII/lishogi/tree/268c10c7f11d64ad306090c397bb38319c8d8cd3/ui/%40build/pieces/assets/chushogi/intl) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) · WinBoard [HaChu](https://hgm.nubati.net/HaChu.html)

## A figurák lépései

Az ábrákon a bábu felfelé halad előre. A sötét mező a kiindulópont. A pont elérhető mezőt, a nyíl akadálytalan vonalon tetszőleges távolságú lépést, a rombusz az ugrás célját jelöli. A vonalon haladva az első bábut nem lépheted át. Ha az ellenfélé, leütheted.

Az ábrák mellett a nemzetközi jelek láthatók. Ha az eredeti és az előléptetett bábu ugyanúgy lép, mindkettőt mutatjuk. Minden bábu csak egyszer léptethető elő. Az eredeti bástya például sárkánykirállyá válhat, az aranytábornokból lett bástya már nem.

### Futó · 角 (B)

{{< shogi-move "bishop" "Futó · 角 (B)" "bishop" "leopard_promoted" >}}
Átlósan tetszőleges távolságra lép.

Előléptetés → **Sárkányló** · Előléptetés előtt ← **Vad leopárd**
{{< /shogi-move >}}

### Vak tigris · 虎 (BT)

{{< shogi-move "blindTiger" "Vak tigris · 虎 (BT)" "blindTiger" "" >}}
Egyenesen előre nem léphet, minden más irányban egy mezőt lép.

Előléptetés → **Repülő szarvas**
{{< /shogi-move >}}

### Réztábornok · 銅 (C)

{{< shogi-move "copper" "Réztábornok · 銅 (C)" "copper" "" >}}
Egy mezőt lép előre egyenesen vagy átlósan, illetve egyenesen hátra.

Előléptetés → **Vízszintes lépő**
{{< /shogi-move >}}

### Trónörökös · 太 (CP)

{{< shogi-move "crownPrince" "Trónörökös · 太 (CP)" "" "drunkElephant_promoted" >}}
Bármely irányba egy mezőt lép. Második uralkodóként a király elvesztése után is folytathatja a játékot, és fordítva.

Nem léptethető elő. · Előléptetés előtt ← **Részeg elefánt**
{{< /shogi-move >}}

### Sárkányló · 馬 (DH)

{{< shogi-move "dragonHorse" "Sárkányló · 馬 (DH)" "dragonHorse" "bishop_promoted" >}}
Átlósan tetszőleges távolságra, vízszintesen vagy függőlegesen egy mezőt lép.

Előléptetés → **Szarvas sólyom** · Előléptetés előtt ← **Futó**
{{< /shogi-move >}}

### Sárkánykirály · 龍 (DK)

{{< shogi-move "dragonKing" "Sárkánykirály · 龍 (DK)" "dragonKing" "rook_promoted" >}}
Vízszintesen vagy függőlegesen tetszőleges távolságra, átlósan egy mezőt lép.

Előléptetés → **Szárnyaló sas** · Előléptetés előtt ← **Bástya**
{{< /shogi-move >}}

### Részeg elefánt · 象 (DE)

{{< shogi-move "drunkElephant" "Részeg elefánt · 象 (DE)" "drunkElephant" "goBetween_promoted" >}}
Egyenesen hátra nem léphet, minden más irányban egy mezőt lép.

Előléptetés → **Trónörökös** · Előléptetés előtt ← **Közvetítő**
{{< /shogi-move >}}

### Vad leopárd · 豹 (FL)

{{< shogi-move "leopard" "Vad leopárd · 豹 (FL)" "leopard" "" >}}
Függőlegesen vagy átlósan egy mezőt lép.

Előléptetés → **Futó**
{{< /shogi-move >}}

### Repülő ökör · 牛 (FO)

{{< shogi-move "flyingOx" "Repülő ökör · 牛 (FO)" "" "verticalMover_promoted" >}}
Függőlegesen vagy átlósan tetszőleges távolságra lép.

Nem léptethető elő. · Előléptetés előtt ← **Függőleges lépő**
{{< /shogi-move >}}

### Repülő szarvas · 鹿 (FS)

{{< shogi-move "flyingStag" "Repülő szarvas · 鹿 (FS)" "" "blindTiger_promoted" >}}
Függőlegesen tetszőleges távolságra, vízszintesen vagy átlósan egy mezőt lép.

Nem léptethető elő. · Előléptetés előtt ← **Vak tigris**
{{< /shogi-move >}}

### Szabad vadkan · 猪 (FB)

{{< shogi-move "freeBoar" "Szabad vadkan · 猪 (FB)" "" "sideMover_promoted" >}}
Vízszintesen vagy átlósan tetszőleges távolságra lép.

Nem léptethető elő. · Előléptetés előtt ← **Vízszintes lépő**
{{< /shogi-move >}}

### Szabad király (vezér) · 奔 (FK)

{{< shogi-move "queen" "Szabad király (vezér) · 奔 (FK)" "queen" "phoenix_promoted" >}}
Vízszintesen, függőlegesen vagy átlósan tetszőleges távolságra lép.

Nem léptethető elő. · Előléptetés előtt ← **Főnix**
{{< /shogi-move >}}

### Közvetítő · 仲 (GB)

{{< shogi-move "goBetween" "Közvetítő · 仲 (GB)" "goBetween" "" >}}
Egy mezőt lép egyenesen előre vagy hátra.

Előléptetés → **Részeg elefánt**
{{< /shogi-move >}}

### Aranytábornok · 金 (G)

{{< shogi-move "gold" "Aranytábornok · 金 (G)" "gold" "pawn_promoted" >}}
Egy mezőt lép vízszintesen, függőlegesen vagy átlósan előre.

Előléptetés → **Bástya** · Előléptetés előtt ← **Gyalog**
{{< /shogi-move >}}

### Szarvas sólyom · 鷹 (HF)

{{< shogi-move "hornedFalcon" "Szarvas sólyom · 鷹 (HF)" "" "dragonHorse_promoted" >}}
Egyenesen előre kivételével minden irányban tetszőleges távolságra lép. Előre léphet egyet, ugorhat kettőt, vagy leütheti az előtte állót, majd továbbléphet egyet vagy visszatérhet. Üres mezőre kilépve és visszalépve passzol.

Nem léptethető elő. · Előléptetés előtt ← **Sárkányló**
{{< /shogi-move >}}

### Király · 玉 (K)

{{< shogi-move "king" "Király · 玉 (K)" "king" "" >}}
Uralkodó. Bármely irányba egy mezőt lép.

Nem léptethető elő.
{{< /shogi-move >}}

### Kirin · 麒 (Kr)

{{< shogi-move "kirin" "Kirin · 麒 (Kr)" "kirin" "" >}}
Átlósan egy mezőt lép, vagy vízszintesen, illetve függőlegesen pontosan kettőt ugrik, bábu fölött is.

Előléptetés → **Oroszlán**
{{< /shogi-move >}}

### Lándzsa · 香 (L)

{{< shogi-move "lance" "Lándzsa · 香 (L)" "lance" "" >}}
Egyenesen előre tetszőleges távolságra lép.

Előléptetés → **Fehér ló**
{{< /shogi-move >}}

### Oroszlán · 獅 (Ln)

{{< shogi-move "lion" "Oroszlán · 獅 (Ln)" "lion" "kirin_promoted" >}}
A király két lépésén belül bárhova eljut. Átugorhat bábut vagy két lépés között irányt válthat. Az első lépésben üthet, a másodikban ismét üthet vagy visszatérhet.

Nem léptethető elő. · Előléptetés előtt ← **Kirin**
{{< /shogi-move >}}

### Gyalog · 歩 (P)

{{< shogi-move "pawn" "Gyalog · 歩 (P)" "pawn" "" >}}
Egy mezőt lép egyenesen előre. Ugyanígy üt.

Előléptetés → **Aranytábornok**
{{< /shogi-move >}}

### Főnix · 鳳 (Ph)

{{< shogi-move "phoenix" "Főnix · 鳳 (Ph)" "phoenix" "" >}}
Vízszintesen vagy függőlegesen egy mezőt lép, vagy átlósan pontosan két mezőt ugrik, akár bábu fölött is.

Előléptetés → **Szabad király (vezér)**
{{< /shogi-move >}}

### Fordított szekér · 反 (RC)

{{< shogi-move "reverseChariot" "Fordított szekér · 反 (RC)" "reverseChariot" "" >}}
Függőlegesen előre és hátra tetszőleges távolságra lép.

Előléptetés → **Bálna**
{{< /shogi-move >}}

### Bástya · 飛 (R)

{{< shogi-move "rook" "Bástya · 飛 (R)" "rook" "gold_promoted" >}}
Vízszintesen vagy függőlegesen tetszőleges távolságra lép.

Előléptetés → **Sárkánykirály** · Előléptetés előtt ← **Aranytábornok**
{{< /shogi-move >}}

### Vízszintes lépő · 横 (SM)

{{< shogi-move "sideMover" "Vízszintes lépő · 横 (SM)" "sideMover" "copper_promoted" >}}
Vízszintesen tetszőleges távolságra, függőlegesen egy mezőt lép.

Előléptetés → **Szabad vadkan** · Előléptetés előtt ← **Réztábornok**
{{< /shogi-move >}}

### Ezüsttábornok · 銀 (S)

{{< shogi-move "silver" "Ezüsttábornok · 銀 (S)" "silver" "" >}}
Egyenesen előre vagy bármely átlós irányban egy mezőt lép.

Előléptetés → **Függőleges lépő**
{{< /shogi-move >}}

### Szárnyaló sas · 鷲 (SE)

{{< shogi-move "soaringEagle" "Szárnyaló sas · 鷲 (SE)" "" "dragonKing_promoted" >}}
Vízszintesen, függőlegesen és átlósan hátra tetszőleges távolságra lép. Átlósan előre egyet léphet, kettőt ugorhat, vagy a szomszédos bábut leütheti, majd ugyanazon az átlón még egyet léphet vagy visszatérhet. Üres mezőre kilépve és visszalépve passzol.

Nem léptethető elő. · Előléptetés előtt ← **Sárkánykirály**
{{< /shogi-move >}}

### Függőleges lépő · 竪 (VM)

{{< shogi-move "verticalMover" "Függőleges lépő · 竪 (VM)" "verticalMover" "silver_promoted" >}}
Függőlegesen tetszőleges távolságra, vízszintesen egy mezőt lép.

Előléptetés → **Repülő ökör** · Előléptetés előtt ← **Ezüsttábornok**
{{< /shogi-move >}}

### Bálna · 鯨 (W)

{{< shogi-move "whale" "Bálna · 鯨 (W)" "" "reverseChariot_promoted" >}}
Függőlegesen vagy átlósan hátra tetszőleges távolságra lép.

Nem léptethető elő. · Előléptetés előtt ← **Fordított szekér**
{{< /shogi-move >}}

### Fehér ló · 駒 (WH)

{{< shogi-move "whiteHorse" "Fehér ló · 駒 (WH)" "" "lance_promoted" >}}
Függőlegesen vagy átlósan előre tetszőleges távolságra lép.

Nem léptethető elő. · Előléptetés előtt ← **Lándzsa**
{{< /shogi-move >}}
