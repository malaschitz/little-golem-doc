---
title: Chu Shogi
weight: 20
aliases:
- ../chu-shogi/
description: Il leone, le promozioni e le regole agonistiche sulla scacchiera 12 × 12.
---

Ciascuno inizia con 46 pezzi su 12 × 12. Seleziona un pezzo per vederne le destinazioni. I pezzi catturati escono definitivamente dal gioco. Vinci se catturi l’ultimo pezzo reale avversario o gli dai scacco matto. Promuovendo l’elefante ubriaco ottieni un principe ereditario che può continuare dopo la caduta del re.

![Posizione iniziale con pezzi internazionali illustrati. Il leone parte accanto al re libero.](/games/chu-international.png)

## Riconoscere i pezzi

Apri la tavolozza **Aspetto del gioco** sotto la scacchiera. Sugli schermi stretti apri **Azioni della partita (⋯)** e scegli un aspetto. **Kanji** usa i caratteri tradizionali. **Immagini internazionali** usa pittogrammi per ogni pezzo e la sua promozione. Le abbreviazioni accanto ai nomi servono per la notazione delle mosse. **Diagramma del movimento** mostra le mosse dal punto di vista di chi controlla il pezzo. Un cerchio indica un passo, una linea qualsiasi distanza senza ostacoli e una stella un salto. Per il leone il diagramma mostra tutte le case raggiungibili. Le due catture e il ritorno sono spiegati sotto.

## Muovere il leone

Il leone può saltare fino a due case in ogni direzione o fare due passi di re in un turno. Può catturare al primo passo e tornare alla casa iniziale. Seleziona la destinazione, poi scegli la cattura se esistono più percorsi. Per tornare seleziona di nuovo la casa del leone. Se passi per una casa vuota e torni alla casa di partenza, il turno passa all’avversario. Conferma la mossa completa con **Invia mossa**.

Un leone in **f6** può catturare un avversario in **g7**, poi uno in **h7** nello stesso turno. Può anche catturare in **g7** e tornare in **f6**. Un salto diretto da **f6** a **h7** lascia fermo il pezzo in **g7**.

Un leone può catturare un leone adiacente anche se difeso. Puoi catturare un leone a due case di distanza solo se dopo la mossa risulta indifeso o se al primo passo catturi anche un pezzo diverso da un pedone o da un intermediario. Una linea scoperta lasciando la casa iniziale conta come difesa.

Se un pezzo diverso dal leone cattura un leone, al turno immediatamente successivo l’altra parte non può usare un pezzo diverso dal leone per catturare in risposta un leone difeso. Un leone indifeso può comunque essere catturato. Se risponde un leone valgono le normali regole del leone. Un kirin promosso è un leone per queste regole.

## Promozione e ripetizione

Le quattro traverse più vicine all’avversario formano la zona di promozione. Puoi promuovere un pezzo quando entra nella zona. Se rinunci, potrai promuoverlo catturando dall’interno della zona oppure uscendo e rientrando. I pedoni e, nel gioco per corrispondenza, le lance hanno un’altra possibilità sull’ultima traversa.

Prima che la stessa posizione si presenti per la quarta volta, chi ha iniziato il ciclo deve cambiare mossa. Se però uno dei giocatori dà scacco perpetuo o attacca senza subire contrattacchi, spetta a lui cambiare mossa. Lo scacco perpetuo ha la precedenza. Se entrambi passano ripetutamente senza spostarsi, deve cambiare mossa chi è passato per primo.

Consulta gli esempi illustrati della federazione sulle catture del leone e i finali. [Regole agonistiche della federazione giapponese di Chu Shogi](https://www.chushogi-renmei.com/kouza/rule2007.htm)

Pezzi internazionali illustrati di CouchTomato87, rasterizzati per Little Golem. [Illustrazioni di Lishogi](https://github.com/WandererXII/lishogi/tree/268c10c7f11d64ad306090c397bb38319c8d8cd3/ui/%40build/pieces/assets/chushogi/intl) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

WinBoard offre anche una serie grafica mnemonica per Chu Shogi. [Guida illustrata dell’autore di HaChu](https://hgm.nubati.net/HaChu.html)

## Guida ai pezzi

In ogni diagramma si avanza **verso l’alto**. La tessera scura indica la casa di partenza. Un **punto** indica una casa raggiungibile, una **freccia** qualsiasi distanza su una linea libera e un **rombo** un salto oltre i pezzi intermedi. Lo scorrimento si ferma alla prima casa occupata, dove puoi catturare un pezzo avversario.

Le immagini accanto a ciascun diagramma corrispondono all’aspetto **Immagini internazionali**. Se un pezzo originario e uno promosso condividono il movimento si mostrano entrambi. Il pezzo promosso conserva il nuovo movimento per il resto della partita. Solo un pezzo originario non promosso può essere promosso. Una torre originaria può diventare re drago. Un generale d’oro già diventato torre si ferma a quella promozione.

### Alfiere · 角 (B)

{{< shogi-move "bishop" "Alfiere · 角 (B)" "bishop" "leopard_promoted" >}}
Scorre a qualsiasi distanza lungo una diagonale.

Diventa **cavallo drago**. L’alfiere si ottiene anche promuovendo il leopardo feroce.
{{< /shogi-move >}}

### Tigre cieca · 虎 (BT)

{{< shogi-move "blindTiger" "Tigre cieca · 虎 (BT)" "blindTiger" "" >}}
Fa un passo in qualsiasi direzione tranne che in linea retta in avanti.

Diventa **cervo volante**.
{{< /shogi-move >}}

### Generale di rame · 銅 (C)

{{< shogi-move "copper" "Generale di rame · 銅 (C)" "copper" "" >}}
Fa un passo in avanti, in linea retta o in diagonale, oppure un passo indietro in linea retta.

Diventa **corridore laterale**.
{{< /shogi-move >}}

### Principe ereditario · 太 (CP)

{{< shogi-move "crownPrince" "Principe ereditario · 太 (CP)" "" "drunkElephant_promoted" >}}
Fa un passo in qualsiasi direzione. È un secondo pezzo reale. Se cade il principe o il re, il reale superstite può continuare.

Nessuna ulteriore promozione. Si ottiene promuovendo l’elefante ubriaco.
{{< /shogi-move >}}

### Cavallo drago · 馬 (DH)

{{< shogi-move "dragonHorse" "Cavallo drago · 馬 (DH)" "dragonHorse" "bishop_promoted" >}}
Scorre lungo qualsiasi diagonale. Può anche fare un passo in orizzontale o verticale.

Diventa **falco cornuto**. Il cavallo drago si ottiene anche promuovendo l’alfiere.
{{< /shogi-move >}}

### Re drago · 龍 (DK)

{{< shogi-move "dragonKing" "Re drago · 龍 (DK)" "dragonKing" "rook_promoted" >}}
Scorre lungo una traversa o colonna. Può anche fare un passo in diagonale.

Diventa **aquila in volo**. Il re drago si ottiene anche promuovendo la torre.
{{< /shogi-move >}}

### Elefante ubriaco · 象 (DE)

{{< shogi-move "drunkElephant" "Elefante ubriaco · 象 (DE)" "drunkElephant" "goBetween_promoted" >}}
Fa un passo in qualsiasi direzione tranne che in linea retta all’indietro.

Diventa **principe ereditario**. L’elefante ubriaco si ottiene anche promuovendo l’intermediario.
{{< /shogi-move >}}

### Leopardo feroce · 豹 (FL)

{{< shogi-move "leopard" "Leopardo feroce · 豹 (FL)" "leopard" "" >}}
Fa un passo in verticale o lungo una qualsiasi diagonale.

Diventa **alfiere**.
{{< /shogi-move >}}

### Bue volante · 牛 (FO)

{{< shogi-move "flyingOx" "Bue volante · 牛 (FO)" "" "verticalMover_promoted" >}}
Scorre in verticale o lungo una qualsiasi diagonale.

Nessuna ulteriore promozione. Si ottiene promuovendo il corridore verticale.
{{< /shogi-move >}}

### Cervo volante · 鹿 (FS)

{{< shogi-move "flyingStag" "Cervo volante · 鹿 (FS)" "" "blindTiger_promoted" >}}
Scorre nei due sensi lungo la colonna. Può anche fare un passo di lato o su qualsiasi diagonale.

Nessuna ulteriore promozione. Si ottiene promuovendo la tigre cieca.
{{< /shogi-move >}}

### Cinghiale libero · 猪 (FB)

{{< shogi-move "freeBoar" "Cinghiale libero · 猪 (FB)" "" "sideMover_promoted" >}}
Scorre di lato o lungo qualsiasi diagonale.

Nessuna ulteriore promozione. Si ottiene promuovendo il corridore laterale.
{{< /shogi-move >}}

### Re libero (donna) · 奔 (FK)

{{< shogi-move "queen" "Re libero (donna) · 奔 (FK)" "queen" "phoenix_promoted" >}}
Scorre a qualsiasi distanza lungo una traversa, colonna o diagonale.

Nessuna ulteriore promozione. Si ottiene promuovendo la fenice.
{{< /shogi-move >}}

### Intermediario · 仲 (GB)

{{< shogi-move "goBetween" "Intermediario · 仲 (GB)" "goBetween" "" >}}
Fa un passo direttamente avanti o indietro.

Diventa **elefante ubriaco**.
{{< /shogi-move >}}

### Generale d’oro · 金 (G)

{{< shogi-move "gold" "Generale d’oro · 金 (G)" "gold" "pawn_promoted" >}}
Fa un passo in qualsiasi direzione tranne che in diagonale all’indietro.

Diventa **torre**. Il generale d’oro si ottiene anche promuovendo il pedone.
{{< /shogi-move >}}

### Falco cornuto · 鷹 (HF)

{{< shogi-move "hornedFalcon" "Falco cornuto · 鷹 (HF)" "" "dragonHorse_promoted" >}}
Scorre sulle quattro diagonali, di lato o in linea retta all’indietro. In avanti può fare un passo, saltare due case oppure catturare il pezzo adiacente e proseguire di una casa o tornare alla partenza. Può anche fare un passo su una casa vuota in avanti e tornare, passando il turno.

Nessuna ulteriore promozione. Si ottiene promuovendo il cavallo drago.
{{< /shogi-move >}}

### Re · 玉 (K)

{{< shogi-move "king" "Re · 玉 (K)" "king" "" >}}
Fa un passo in qualsiasi direzione. È un pezzo reale.

Non viene promosso.
{{< /shogi-move >}}

### Kirin · 麒 (Kr)

{{< shogi-move "kirin" "Kirin · 麒 (Kr)" "kirin" "" >}}
Fa un passo diagonale o salta esattamente due case lungo una traversa o colonna. Il salto supera la casa intermedia.

Diventa **leone**.
{{< /shogi-move >}}

### Lancia · 香 (L)

{{< shogi-move "lance" "Lancia · 香 (L)" "lance" "" >}}
Scorre a qualsiasi distanza direttamente in avanti.

Diventa **cavallo bianco**.
{{< /shogi-move >}}

### Leone · 獅 (Ln)

{{< shogi-move "lion" "Leone · 獅 (Ln)" "lion" "kirin_promoted" >}}
Raggiunge qualsiasi casa entro due passi di re. Può saltare direttamente una casa occupata o fare due passi consecutivi cambiando direzione. Al primo passo può catturare, al secondo può catturare ancora o tornare alla casa iniziale.

Nessuna ulteriore promozione. Si ottiene promuovendo il kirin.
{{< /shogi-move >}}

### Pedone · 歩 (P)

{{< shogi-move "pawn" "Pedone · 歩 (P)" "pawn" "" >}}
Fa un passo diritto in avanti. Cattura nello stesso modo.

Diventa **generale d’oro**.
{{< /shogi-move >}}

### Fenice · 鳳 (Ph)

{{< shogi-move "phoenix" "Fenice · 鳳 (Ph)" "phoenix" "" >}}
Fa un passo lungo una traversa o colonna oppure salta esattamente due case in diagonale superando la casa intermedia.

Diventa **re libero (donna)**.
{{< /shogi-move >}}

### Carro inverso · 反 (RC)

{{< shogi-move "reverseChariot" "Carro inverso · 反 (RC)" "reverseChariot" "" >}}
Scorre a qualsiasi distanza direttamente in avanti o indietro lungo la colonna.

Diventa **balena**.
{{< /shogi-move >}}

### Torre · 飛 (R)

{{< shogi-move "rook" "Torre · 飛 (R)" "rook" "gold_promoted" >}}
Scorre a qualsiasi distanza lungo una traversa o colonna.

Diventa **re drago**. La torre si ottiene anche promuovendo il generale d’oro.
{{< /shogi-move >}}

### Corridore laterale · 横 (SM)

{{< shogi-move "sideMover" "Corridore laterale · 横 (SM)" "sideMover" "copper_promoted" >}}
Scorre a qualsiasi distanza di lato. Può anche fare un passo direttamente in avanti o indietro.

Diventa **cinghiale libero**. Il corridore laterale si ottiene anche promuovendo il generale di rame.
{{< /shogi-move >}}

### Generale d’argento · 銀 (S)

{{< shogi-move "silver" "Generale d’argento · 銀 (S)" "silver" "" >}}
Fa un passo diritto in avanti o su qualsiasi diagonale.

Diventa **corridore verticale**.
{{< /shogi-move >}}

### Aquila in volo · 鷲 (SE)

{{< shogi-move "soaringEagle" "Aquila in volo · 鷲 (SE)" "" "dragonKing_promoted" >}}
Scorre in sei direzioni lungo traverse, colonne e le due diagonali indietro. Sulle diagonali in avanti può fare un passo, saltare due case oppure catturare sulla casa adiacente e proseguire sulla stessa diagonale o tornare alla partenza. Può anche fare un passo su una casa vuota in quella direzione e tornare, passando il turno.

Nessuna ulteriore promozione. Si ottiene promuovendo il re drago.
{{< /shogi-move >}}

### Corridore verticale · 竪 (VM)

{{< shogi-move "verticalMover" "Corridore verticale · 竪 (VM)" "verticalMover" "silver_promoted" >}}
Scorre a qualsiasi distanza direttamente avanti o indietro. Può anche fare un passo di lato.

Diventa **bue volante**. Il corridore verticale si ottiene anche promuovendo il generale d’argento.
{{< /shogi-move >}}

### Balena · 鯨 (W)

{{< shogi-move "whale" "Balena · 鯨 (W)" "" "reverseChariot_promoted" >}}
Scorre nei due sensi lungo la colonna e sulle due diagonali indietro.

Nessuna ulteriore promozione. Si ottiene promuovendo il carro inverso.
{{< /shogi-move >}}

### Cavallo bianco · 駒 (WH)

{{< shogi-move "whiteHorse" "Cavallo bianco · 駒 (WH)" "" "lance_promoted" >}}
Scorre nei due sensi lungo la colonna e sulle due diagonali in avanti.

Nessuna ulteriore promozione. Si ottiene promuovendo la lancia.
{{< /shogi-move >}}
