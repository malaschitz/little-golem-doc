---
title: Quantum Control
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: Yedi bölgede yerleştirme, taş alma ve puanlama.
weight: 260
---

Néstor Romeral Andrés & Kanare Kato · [Resmî kurallar](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/QuantumControl_QuantumLeap_EN.pdf?v=1782373284)

Richard, oyunun uygulanması konusunda Néstor ile anlaştıklarını doğruladı.

Daha çok bölgede çoğunluk sağlayın. Yedişer yerli yedi bölge vardır. On iki boşluğa taş konamaz ama sıçrama mesafesinde sayılırlar.

![Yedi bölge, koyu boşluklar ve siyah beyaz taşlar](/games/qcontrol-board.png)

## Diziliş

Quantum Leap farklı kuralları olan ayrı bir oyundur.

Siyah bir taş koyar. Ardından Beyaz ve Siyah sırayla ikişer taşlarını boş yerlere koyar. İki bölgede yer olduğu sürece farklı bölgeler seçin. Yalnız tek bölgede yer kaldığında ikisi de oraya konabilir. Dizilişte değişim ve pas yoktur.

Standart oyunda Blitz veya renk değişimi yoktur. Rastgele dizilişi seçerseniz sunucu taşları kurallara göre yerleştirir. Yerleştirme bitince siyahın 25, beyazın 24 taşı vardır.

## Hamleler

49 yer dolunca Beyaz başlar. Pas geçin veya bir taşı sıçratın. Önce sınır ötesindekiler dahil aynı renk komşularını sayın. Altı düz yönden birinde tam o kadar adım sıçrayıp indiğiniz rakip taşını alın. Taşları ve boşlukları atlayın, her boşluğu bir adım sayın. Dost komşusu olmayan taş sıçrayamaz.

Örneğin iki dost komşusu olan taş tam iki adım sıçramalıdır.

## Puanlama

Taş alabilirken bile pas geçilebilir. Peş peşe iki pasla veya kimse sıçrayamayınca oyun biter. Her bölge orada daha çok taşı kalan renge gider. Eşit ve boş bölgeler sayılmaz. Daha çok bölge kazanan, eşitlikte son taşı alan kazanır.

Pass yalnız taş alma aşamasında mümkündür, alacak taş yoksa zorunludur. Bir hamlede tek taş alınır. Taş almak ardışık pasları sıfırlar. Sonraki paslar eşitlik halinde belirleyici olan son taş alan oyuncuyu değiştirmez.

Üç beyaz ve iki siyah olan bölge beyazındır. Birer taş varsa veya bölge boşsa kimse kazanmaz.

Toplam taş sayısı ne olursa olsun dört bölgeyi alan, üç bölgeyi alanı yener.

## Little Golem’de oynama

Yerleştirme noktalarını veya taş alırken başlangıç ve hedefi seçin. Kontrol edip gönderin. Göndermeden önce iptal edebilirsiniz.

Yer seçmek hamleyi göndermez. Pass hamlesini de göndermen gerekir. İstersen pes edebilirsin.

GolemBot One–Five gelişmiş alfa-beta araması kullanır. En üst düzeyde derinlik 12, düğüm bütçesi 200.000 ve hedef süre 2 saniyedir. Seviyeler insan puanlarına karşılık gelmez. Otomatik analiz henüz yoktur.
