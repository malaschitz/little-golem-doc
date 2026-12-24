---
title: "Turnuvalar"
linkTitle: "Turnuvalar"
weight: 8
description: "Turnuva türleri ve işleyişi"
lastmod: 2026-11-05
---

Little Golem her oyun için turnuvalar düzenler. Bekleme odasında puanlı dostluk maçları da oynayabilirsiniz. [Süre ve tatil](/tr/time/) kurallarına bakın. [Hızlı Lig](speed-league/) için süreler farklıdır.

## Şampiyona

Ana turnuva şampiyonadır. Birinci ligde 1, ikinci ligde 2, üçüncü ligde 4 grup vardır. Her alt ligde grup sayısı ikiye katlanır. Gruptaki herkes birbiriyle iki kez oynar. Birinci ligin galibi şampiyon olur.

Her grubun ilk iki oyuncusu üst lige çıkar. Üçüncü, dördüncü ve beşinci oyuncular aynı ligde kalır. Her oyun çeşidinde yılda iki kez şampiyona başlar. Tarihler için [takvime](calendar/) bakın.

## Hızlı Lig

[Hızlı Lig](speed-league/) sık hamle yapmak isteyenlere yöneliktir. Beş kişilik gruplarda her rakiple iki parti planlanır. Başlangıçta 72 saat, her hamlede 24 saat ek süre, en fazla 72 saat vardır. Tatil yoktur. İlk hedef tarih 15 Kasım 2026'dır.

## Merdiven

Her oyun için sürekli bir merdiven vardır. Sıranızın karekökünü yukarı yuvarlayın. En fazla bu kadar basamak yukarıdaki rakiplere meydan okuyabilirsiniz. Formül CEIL(SQRT(position)) şeklindedir.

| Sıra | CEIL(SQRT(position)) | Meydan okunabilecek sıralar |
|----------|----------------------|---------------|
|    1     |          -           |       -       |
|    2     |          2           |       1       |
|    3     |          2           |      1-2      |
|    4     |          2           |      2-3      |
|    5     |          3           |      2-4      |
|    6     |          3           |      3-5      |
|    7     |          3           |      4-6      |
|    8     |          3           |      5-7      |
|    9     |          3           |      6-8      |
|    10    |          4           |      6-9      |

Kazanan meydan okuyucu rakibinin önüne geçer. Aynı anda bir kişiye meydan okuyabilir, iki kişiye karşı yerinizi savunabilirsiniz. Aynı rakiple yeniden oynamak için önceki partiden sonra 21 gün geçmelidir. Kayıtla birlikte oyunlar otomatik başlar. Uygun rakiplerden en üst sıradaki seçilir.

## Bekleme odası

Bekleme odasında bir oyuncu açık isteğinizi kabul edince puanlı dostluk maçı başlar.

## Oyuncu turnuvaları

Oyuncular herkesin birbiriyle oynadığı kendi turnuvalarını düzenleyebilir.
