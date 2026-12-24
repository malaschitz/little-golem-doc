---
title: Reversi
date: 2026-07-08
weight: 280
description: Rakip taşları araya alıp çevirmeye dayanan bir oyun.
---

## Kurallar

6×6 · 8×8 · 10×10 · 12×12

Yukarıdaki boyutta kare tahtanın merkezinde aynı renkler çapraz olacak şekilde iki siyah ve iki beyaz disk vardır. Siyah başlar. Amaç, oyun sonunda tahtada kendi renginizdeki disklerin sayısının rakibinkinden fazla olmasıdır.

Corner sürümünde dört köşe karesi yoktur. Diamond’da her köşe ve kenarlarındaki iki komşusu eksiktir. Eksik kareye oynayamaz ve üzerinden çeviremezsiniz. Yalnız tahtadaki diskleri sayın.

Normal tahta 8 × 8’dir. Büyük 14 × 14, 16 × 16, 18 × 18 ve 20 × 20 tahtalarda merkez dizilişi aynıdır.

Boş kareye bir disk koyun. Sekiz yönden en az birinde hemen yanında bir veya daha fazla rakip diski, ardından boşluksuz kendi diskiniz olmalı. Böyle sıkışan her sırayı ilk kendi diskinize kadar çevirin. Çevrilenler bu tur yeni çevirmeler başlatmaz.

Sırayla oynayın. Hamle varsa oynamalısınız, yoksa Pass seçin ve rakip yeniden oynasın. İki taraf da oynayamıyorsa boş kareler kalsa bile diskleri sayın. Eşitlik beraberliktir.

### Antireversi

Ayrı bir seçenek olan 8 × 8 Antireversi varyantında hamleler ve zorunlu çevirmeler aynıdır. Daha az diski olan kazanır, eşitlik beraberliktir.

### HexReversi

![HexReversi açılışında geçerli hamleler açık yeşil renkte](/games/hexreversi.png)

Altıgenin her kenarında altı hücre vardır. Merkez deliktir. Siyah başlar. Oyunu kendi renginizde daha fazla diskle bitirin.

Her oyuncu dört diskle başlar. Altı disk değişen renklerle deliği çevreler. İki disk daha şekildeki gibi bir adım dışarıda karşı karşıya durur. Çevirmeyi yalnız yeni konan disk başlatır.

Yeni disk ile kendi diskiniz arasına en az bir rakip diski sıkıştırın. Altı yönde sıkışan tüm sıraları çevirin. Boşluk veya merkez deliği sırayı keser.

Yalnız hamle yoksa pas geçin. Kimse oynayamayınca diskleri sayın. Eşitlik beraberliktir.

## Bağlantılar

[Othello · BoardGameGeek](https://boardgamegeek.com/boardgame/2389/othello) · [Vikipedi](https://en.wikipedia.org/wiki/Reversi)
