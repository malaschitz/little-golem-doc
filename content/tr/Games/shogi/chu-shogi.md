---
title: Çu Şogi
weight: 20
aliases:
- ../chu-shogi/
description: 12×12 tahtada aslan, terfi ve turnuva kuralları.
---

Sente ilk oynar ve 12. sıraya, Gote 1. sıraya ilerler. 12 × 12 tahtada iki tarafın da 46 taşı vardır. Sırayla bir taş oynayın. Dar uç sahibine göre ileri bakar. Kendi taşınızın üzerine gelemezsiniz. Alınan rakip taşı kalıcı olarak çıkar. Elden taş bırakılmaz.

Rakibin son hükümdar taşını alın veya mat edin. Şah ve veliaht hükümdar taşlarıdır. İkisi de varsa birini feda edip devam edebilirsiniz.

![Uluslararası simgelerle başlangıç dizilişi. Aslan serbest şahın yanında.](/games/chu-international.png)

## Taş görünümü

Tahtanın altındaki tasarım menüsünü, dar ekranda oyun işlemlerini (⋯) açın. Kanji veya uluslararası simgeleri seçin. Kısaltmalar hamle kaydında kullanılır. Şema taşın ileri yönüne göre çizilir. Daire bir adımı, çizgi serbest mesafeyi, yıldız sıçramayı gösterir. Aslan için tüm hedefler gösterilir.

## Aslan

Aslan 獅 istediği yönde bir veya iki şah adımı atar ve serbestçe yön değiştirebilir. İki adımda da taş alabilir. Aradaki taşa bakmadan çevresindeki 5 × 5 alanın dış çizgisindeki herhangi bir kareye doğrudan da atlayabilir. Atladığında yalnızca indiği karede taş alır.

Taş alıp başlangıç karesine dönmek igui, boş komşuya gidip taş almadan dönmek jitto’dur. İkisi de birer hamledir. İki aşamalı alışı atlayıştan ayırmak için arada alınacak taşı seçin.

Örneğin f6'daki aslan g7'yi aldıktan sonra h7'yi alabilir veya f6'ya dönebilir. Doğrudan h7'ye sıçrarsa g7 kalır. Dönmek için aslanın karesine tekrar dokunun. Tam hamleyi gönderin.

### Aslan ne zaman alınabilir?

Aslan korunan komşu aslanı bile alabilir. İki kare uzaktaki aslanın alınabilmesi için hamleden sonra hedef savunmasız olmalıdır. İlk adımda piyon ve aracı dışında bir taş da alınırsa bu koşul aranmaz. Başlangıç karesi boşalınca açılan hat savunma sayılır.

Aslan olmayan bir taş aslan alırsa rakip hemen sonraki hamlede korunan bir aslanı yalnızca kendi aslanıyla alabilir. Korunmayan aslan alınabilir. Aslanla yanıt verilirse olağan aslan kuralları geçerlidir. Terfi etmiş kirin aslan sayılır.

## Terfi bölgesi

Rakibin ilk dört sırası terfi bölgesidir. Uygun taş bölgeye girerken, bölgenin içinden taş alırken veya piyon ya da mızrak olarak son sıraya varırken terfi edebilir. Üzerinden geçmek yetmez. Girişte reddederseniz içeride taş almadan sıradan bir hamle yeni hak vermez. Çıkıp yeniden girebilirsiniz.

Hamle sonunda taşı çevirin. Terfi eden taş tekrar terfi etmez. Son sırada terfisiz kalan piyon veya mızrak hareket edemez.

### Tekrar ve oyun sonu

Aynı döngü konumu dördüncü kez geri getirecekse sorumlu oyuncu değişiklik yapmalıdır. Sorumluluk öncelikle sürekli şah çeken oyuncuya, böyle biri yoksa tek taraflı saldıran oyuncuya, aksi hâlde döngüyü başlatan oyuncuya aittir. Yerinde kalan hamleler sayılır. Sıradaki taraf ve geçici aslan kısıtı önemlidir.

Geçerli hamlesi olmayan kaybeder. Beraberlikte anlaşılabilir. Taş sayarken son sıradaki hareketsiz piyon ve mızrakları yok sayın. İki yalnız hükümdar berabere kalır. İkiye karşı birde yalnız hükümdar hemen birini alamıyorsa ikili kazanır. İki tarafta birer hükümdar ve ayrıca piyon veya aracı dışında tek bir taş varsa rakip o taşı hemen alamıyorsa sahibi kazanır.

[Resmî kurallar](https://www.chushogi-renmei.com/kouza/rule2007.htm) · CouchTomato87 · [Lishogi](https://github.com/WandererXII/lishogi/tree/268c10c7f11d64ad306090c397bb38319c8d8cd3/ui/%40build/pieces/assets/chushogi/intl) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) · WinBoard [HaChu](https://hgm.nubati.net/HaChu.html)

## Taşların hareketi

Her şemada ileri yön yukarıdır. Koyu kare başlangıcı, nokta gidilebilecek kareyi, ok engelsiz bir hat boyunca sınırsız hareketi, baklava işareti ise aradaki taşların üzerinden sıçrayarak ulaşılabilecek kareyi gösterir. Hat boyunca ilerlerken ilk taşı aşamazsınız. Bu taş rakibinize aitse onu alabilirsiniz.

Şemaların yanında uluslararası simgeler bulunur. Aynı hareketi kullanan asıl ve terfi etmiş taşlar birlikte gösterilir. Her taş yalnız bir kez terfi eder. Örneğin asıl kale ejder krala terfi edebilir, altın generalden gelen kale edemez.

### Fil · 角 (B)

{{< shogi-move "bishop" "Fil · 角 (B)" "bishop" "leopard_promoted" >}}
Çaprazda istediği kadar ilerler.

Terfi → **Ejder at** · Terfi öncesi ← **Azgın leopar**
{{< /shogi-move >}}

### Kör kaplan · 虎 (BT)

{{< shogi-move "blindTiger" "Kör kaplan · 虎 (BT)" "blindTiger" "" >}}
Tam önü hariç her yöne bir kare gider.

Terfi → **Uçan geyik**
{{< /shogi-move >}}

### Bakır general · 銅 (C)

{{< shogi-move "copper" "Bakır general · 銅 (C)" "copper" "" >}}
Düz ileri, çapraz ileri veya düz geri bir kare gider.

Terfi → **Yatay yürüyen**
{{< /shogi-move >}}

### Veliaht · 太 (CP)

{{< shogi-move "crownPrince" "Veliaht · 太 (CP)" "" "drunkElephant_promoted" >}}
Her yöne bir kare gider. İkinci hükümdardır. Şah veya veliahttan biri kaldıkça oyun sürebilir.

Terfi edemez. · Terfi öncesi ← **Sarhoş fil**
{{< /shogi-move >}}

### Ejder at · 馬 (DH)

{{< shogi-move "dragonHorse" "Ejder at · 馬 (DH)" "dragonHorse" "bishop_promoted" >}}
Çaprazda istediği kadar, yatay veya dikey bir kare gider.

Terfi → **Boynuzlu doğan** · Terfi öncesi ← **Fil**
{{< /shogi-move >}}

### Ejder kral · 龍 (DK)

{{< shogi-move "dragonKing" "Ejder kral · 龍 (DK)" "dragonKing" "rook_promoted" >}}
Yatay veya dikey istediği kadar, çaprazda bir kare gider.

Terfi → **Süzülen kartal** · Terfi öncesi ← **Kale**
{{< /shogi-move >}}

### Sarhoş fil · 象 (DE)

{{< shogi-move "drunkElephant" "Sarhoş fil · 象 (DE)" "drunkElephant" "goBetween_promoted" >}}
Tam arkası hariç her yöne bir kare gider.

Terfi → **Veliaht** · Terfi öncesi ← **Aracı**
{{< /shogi-move >}}

### Azgın leopar · 豹 (FL)

{{< shogi-move "leopard" "Azgın leopar · 豹 (FL)" "leopard" "" >}}
Dikey veya çapraz bir kare gider.

Terfi → **Fil**
{{< /shogi-move >}}

### Uçan öküz · 牛 (FO)

{{< shogi-move "flyingOx" "Uçan öküz · 牛 (FO)" "" "verticalMover_promoted" >}}
Dikey veya çapraz istediği kadar gider.

Terfi edemez. · Terfi öncesi ← **Dikey yürüyen**
{{< /shogi-move >}}

### Uçan geyik · 鹿 (FS)

{{< shogi-move "flyingStag" "Uçan geyik · 鹿 (FS)" "" "blindTiger_promoted" >}}
Dikey istediği kadar, yatay veya çapraz bir kare gider.

Terfi edemez. · Terfi öncesi ← **Kör kaplan**
{{< /shogi-move >}}

### Serbest yaban domuzu · 猪 (FB)

{{< shogi-move "freeBoar" "Serbest yaban domuzu · 猪 (FB)" "" "sideMover_promoted" >}}
Yatay veya çapraz istediği kadar gider.

Terfi edemez. · Terfi öncesi ← **Yatay yürüyen**
{{< /shogi-move >}}

### Serbest şah (vezir) · 奔 (FK)

{{< shogi-move "queen" "Serbest şah (vezir) · 奔 (FK)" "queen" "phoenix_promoted" >}}
Yatay, dikey veya çapraz istediği kadar gider.

Terfi edemez. · Terfi öncesi ← **Anka kuşu**
{{< /shogi-move >}}

### Aracı · 仲 (GB)

{{< shogi-move "goBetween" "Aracı · 仲 (GB)" "goBetween" "" >}}
Düz ileri veya geri bir kare gider.

Terfi → **Sarhoş fil**
{{< /shogi-move >}}

### Altın general · 金 (G)

{{< shogi-move "gold" "Altın general · 金 (G)" "gold" "pawn_promoted" >}}
Yatay, dikey veya çapraz ileri bir kare gider.

Terfi → **Kale** · Terfi öncesi ← **Piyon**
{{< /shogi-move >}}

### Boynuzlu doğan · 鷹 (HF)

{{< shogi-move "hornedFalcon" "Boynuzlu doğan · 鷹 (HF)" "" "dragonHorse_promoted" >}}
Düz ileri dışında her yöne istediği kadar gider. İleri bir kare gider, iki kare sıçrar veya önündeki taşı alıp bir adım daha gider ya da geri döner. Öndeki boş kareye gidip dönmek Pass sayılır.

Terfi edemez. · Terfi öncesi ← **Ejder at**
{{< /shogi-move >}}

### Şah · 玉 (K)

{{< shogi-move "king" "Şah · 玉 (K)" "king" "" >}}
Hükümdardır. Her yöne bir kare gider.

Terfi edemez.
{{< /shogi-move >}}

### Kirin · 麒 (Kr)

{{< shogi-move "kirin" "Kirin · 麒 (Kr)" "kirin" "" >}}
Çapraz bir kare gider veya yatay ya da dikey tam iki kare sıçrar. Aradaki taşı aşabilir.

Terfi → **Aslan**
{{< /shogi-move >}}

### Mızrak · 香 (L)

{{< shogi-move "lance" "Mızrak · 香 (L)" "lance" "" >}}
Düz ileri istediği kadar gider.

Terfi → **Beyaz at**
{{< /shogi-move >}}

### Aslan · 獅 (Ln)

{{< shogi-move "lion" "Aslan · 獅 (Ln)" "lion" "kirin_promoted" >}}
Şahın iki adımda ulaşabileceği her yere gider. Taşların üzerinden sıçrayabilir veya yön değiştirerek iki adım atabilir. İlkinde taş alıp ikincisinde tekrar alabilir ya da başlangıca dönebilir.

Terfi edemez. · Terfi öncesi ← **Kirin**
{{< /shogi-move >}}

### Piyon · 歩 (P)

{{< shogi-move "pawn" "Piyon · 歩 (P)" "pawn" "" >}}
Bir kare düz ileri gider ve aynı şekilde taş alır.

Terfi → **Altın general**
{{< /shogi-move >}}

### Anka kuşu · 鳳 (Ph)

{{< shogi-move "phoenix" "Anka kuşu · 鳳 (Ph)" "phoenix" "" >}}
Yatay veya dikey bir kare gider ya da çapraz tam iki kare sıçrar. Aradaki taşı aşabilir.

Terfi → **Serbest şah (vezir)**
{{< /shogi-move >}}

### Ters araba · 反 (RC)

{{< shogi-move "reverseChariot" "Ters araba · 反 (RC)" "reverseChariot" "" >}}
Dikey olarak ileri veya geri istediği kadar gider.

Terfi → **Balina**
{{< /shogi-move >}}

### Kale · 飛 (R)

{{< shogi-move "rook" "Kale · 飛 (R)" "rook" "gold_promoted" >}}
Yatay veya dikey istediği kadar gider.

Terfi → **Ejder kral** · Terfi öncesi ← **Altın general**
{{< /shogi-move >}}

### Yatay yürüyen · 横 (SM)

{{< shogi-move "sideMover" "Yatay yürüyen · 横 (SM)" "sideMover" "copper_promoted" >}}
Yatay istediği kadar, dikey bir kare gider.

Terfi → **Serbest yaban domuzu** · Terfi öncesi ← **Bakır general**
{{< /shogi-move >}}

### Gümüş general · 銀 (S)

{{< shogi-move "silver" "Gümüş general · 銀 (S)" "silver" "" >}}
Düz ileri veya çapraz bir kare gider.

Terfi → **Dikey yürüyen**
{{< /shogi-move >}}

### Süzülen kartal · 鷲 (SE)

{{< shogi-move "soaringEagle" "Süzülen kartal · 鷲 (SE)" "" "dragonKing_promoted" >}}
Yatay, dikey veya çapraz geri istediği kadar gider. İleri çaprazlarda bir kare gidebilir, iki kare sıçrayabilir veya bitişik taşı alıp aynı yönde bir adım daha gidebilir ya da dönebilir. Boş kareye çıkıp dönmek Pass sayılır.

Terfi edemez. · Terfi öncesi ← **Ejder kral**
{{< /shogi-move >}}

### Dikey yürüyen · 竪 (VM)

{{< shogi-move "verticalMover" "Dikey yürüyen · 竪 (VM)" "verticalMover" "silver_promoted" >}}
Dikey istediği kadar, yatay bir kare gider.

Terfi → **Uçan öküz** · Terfi öncesi ← **Gümüş general**
{{< /shogi-move >}}

### Balina · 鯨 (W)

{{< shogi-move "whale" "Balina · 鯨 (W)" "" "reverseChariot_promoted" >}}
Dikey veya çapraz geri istediği kadar gider.

Terfi edemez. · Terfi öncesi ← **Ters araba**
{{< /shogi-move >}}

### Beyaz at · 駒 (WH)

{{< shogi-move "whiteHorse" "Beyaz at · 駒 (WH)" "" "lance_promoted" >}}
Dikey veya çapraz ileri istediği kadar gider.

Terfi edemez. · Terfi öncesi ← **Mızrak**
{{< /shogi-move >}}
