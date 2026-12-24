---
title: Standart şogi
weight: 50
description: 9×9 tahtada rakip tarafındaki son üç sıra terfi bölgesidir.
---

9 × 9 tahtada herkeste bir şah, ikişer altın, gümüş, at ve mızrak, bir kale, bir fil ve dokuz piyon var. Terfi bölgesi son üç sıradır.

Sente başlar. Sırayla bir taşı oynayın veya elden koyun. İleri yön rakibin tarafıdır. Rakip taşın yerine gidince onu ilk haliyle elinize alırsınız. Sonra sizin için oynayabilir. Kendi taşınızın bulunduğu kareye gidemezsiniz. Hat boyunca ilerleyen taşlar başka taşların üzerinden atlayamaz.

Şahı koruyun. Şah tehdidine kaçarak, saldıranı alarak veya araya girerek yanıt verin. Mat eden kazanır.

Varsayılan kurallarda eldeki taşlar ve hamle sırası da aynıysa konumun dördüncü kez oluşması beraberliktir.

Turnuva kurallarına göre aynı konum dördüncü kez oluştuğunda, tekrarlanan dizide her hamlesinde şah çeken oyuncu kaybeder. Diğer durumlarda oyun berabere biter.

## Taş alma, eldeki taşı koyma ve şah

Hamle bölgede başlar veya biterse uygun taşı terfi ettirebilirsiniz. Son sırada piyon terfi etmelidir. Taş alınana kadar terfi etmiş durumda kalır. Elden taş koymak bir hamle sayılır. Taşı boş bir kareye terfi etmemiş hâliyle koyun.

Son sıraya, terfi etmemiş kendi piyonunuz olan sütuna veya doğrudan mat edecek şekilde piyon koymayın. Tahtadaki piyon mat edebilir.

Mızrak düz ileri gider. At iki sıra ileri ve bir sütun yana sıçrar. İkisi de terfiyle altın gibi gider. Mızrak son sırada, at son iki sırada terfi etmelidir. Bu sıralara elden konamazlar.

## Taşların hareketi

Her şemada ileri yön yukarıdır. Koyu kare başlangıcı, nokta gidilebilecek kareyi, ok engelsiz bir hat boyunca sınırsız hareketi, baklava işareti ise aradaki taşların üzerinden sıçrayarak ulaşılabilecek kareyi gösterir. Hat boyunca ilerlerken ilk taşı aşamazsınız. Bu taş rakibinize aitse onu alabilirsiniz.

### Şah · 王 (K)

{{< shogi-move "king" "Şah · 王 (K)" >}}
Hükümdardır. Her yöne bir kare gider.

Terfi edemez.
{{< /shogi-move >}}

### Kale · 飛 (R)

{{< shogi-move "rook" "Kale · 飛 (R)" >}}
Yatay veya dikey istediği kadar gider.

Terfi → **Ejder kral**
{{< /shogi-move >}}

### Fil · 角 (B)

{{< shogi-move "bishop" "Fil · 角 (B)" >}}
Çaprazda istediği kadar ilerler.

Terfi → **Ejder at**
{{< /shogi-move >}}

### Altın general · 金 (G)

{{< shogi-move "gold" "Altın general · 金 (G)" >}}
Yatay, dikey veya çapraz ileri bir kare gider.

Terfi edemez.
{{< /shogi-move >}}

### Gümüş general · 銀 (S)

{{< shogi-move "silver" "Gümüş general · 銀 (S)" >}}
Düz ileri veya çapraz bir kare gider.

Terfi → **Terfi etmiş gümüş**
{{< /shogi-move >}}

### At · 桂 (N)

{{< shogi-move "knight" "At · 桂 (N)" >}}
İki kare ileri, bir kare yana sıçrar. Aradaki taşları aşabilir.

Terfi → **Terfi etmiş at** · Son iki sırada terfi zorunludur.
{{< /shogi-move >}}

### Mızrak · 香 (L)

{{< shogi-move "lance" "Mızrak · 香 (L)" >}}
Düz ileri istediği kadar gider.

Terfi → **Terfi etmiş mızrak** · Son sırada terfi zorunludur.
{{< /shogi-move >}}

### Piyon · 歩 (P)

{{< shogi-move "pawn" "Piyon · 歩 (P)" >}}
Bir kare düz ileri gider ve aynı şekilde taş alır.

Terfi → **Tokin** · Son sırada terfi zorunludur.
{{< /shogi-move >}}

### Ejder kral · 龍 (+R)

{{< shogi-move "dragonKing" "Ejder kral · 龍 (+R)" >}}
Yatay veya dikey istediği kadar, çaprazda bir kare gider.

Alınınca rakibin elinde → **Kale**
{{< /shogi-move >}}

### Ejder at · 馬 (+B)

{{< shogi-move "dragonHorse" "Ejder at · 馬 (+B)" >}}
Çaprazda istediği kadar, yatay veya dikey bir kare gider.

Alınınca rakibin elinde → **Fil**
{{< /shogi-move >}}

### Terfi etmiş gümüş · 全 (+S)

{{< shogi-move "gold" "Terfi etmiş gümüş · 全 (+S)" >}}
Yatay, dikey veya çapraz ileri bir kare gider.

Alınınca rakibin elinde → **Gümüş general**
{{< /shogi-move >}}

### Terfi etmiş at · 圭 (+N)

{{< shogi-move "gold" "Terfi etmiş at · 圭 (+N)" >}}
Yatay, dikey veya çapraz ileri bir kare gider.

Alınınca rakibin elinde → **At**
{{< /shogi-move >}}

### Terfi etmiş mızrak · 杏 (+L)

{{< shogi-move "gold" "Terfi etmiş mızrak · 杏 (+L)" >}}
Yatay, dikey veya çapraz ileri bir kare gider.

Alınınca rakibin elinde → **Mızrak**
{{< /shogi-move >}}

### Tokin · と (+P)

{{< shogi-move "gold" "Tokin · と (+P)" >}}
Yatay, dikey veya çapraz ileri bir kare gider.

Alınınca rakibin elinde → **Piyon**
{{< /shogi-move >}}

## Bağlantılar

[Tarihçe ve örnekler · Vikipedi](https://en.wikipedia.org/wiki/Shogi)
