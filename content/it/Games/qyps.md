---
title: QYPS
date: 2021-07-26
weight: 270
description: Gioco inventato da Richard Malaschitz nel 2016.
lastmod: 2026-10-30
---

## Regole

Si gioca su un tavoliere triangolare con tessere a due facce, bianca e nera. Ciascuna mostra due colori diversi.

Forma un gruppo connesso che tocchi tutti e tre i lati del triangolo. Un angolo conta per entrambi i lati adiacenti. La faccia della tessera indica il proprietario. I due simboli colorati determinano con quali altre tessere può essere giocata. Ogni coppia di colori diversi compare una volta.

![QYPS nell’app Little Golem](/games/qyps-app.png)

![Tessere di QYPS](/games/qyps01.png)

Il numero di colori supera di uno la lunghezza del lato. Ci sono tante tessere quante celle.

Con lato 5 si usano sei colori, 15 tessere e un leggio da tre per giocatore.

Con lato 8 si usano nove colori, 36 tessere e un leggio da cinque per giocatore.

Dopo la distribuzione iniziale scegli tra `swap` e `noswap`.

Il Nero decide se tenere il proprio leggio iniziale o scambiarlo per intero con quello del Bianco. Inizia il Bianco, poi ci si alterna. Posa una o più tessere dal leggio su celle libere. Puoi includere tessere già presenti. Le celle scelte devono formare un unico percorso senza ripetizioni tra celle con un lato comune. Un colore deve comparire su tutte le tessere. Non basta abbinare ogni coppia adiacente con un colore diverso.

![Percorso con un colore comune](/games/qyps02.png)

Puoi anche usare le tessere già presenti sul tavoliere. Su un percorso curvo puoi scegliere una tessera avversaria usata e girarla sul tuo lato. Su un percorso rettilineo si girano tutte quelle avversarie usate. Dopo ogni turno rifornisci entrambi i leggii dal sacchetto.

![Capovolgimento delle tessere avversarie](/games/qyps03.png)

A tavoliere pieno vince chi ha un gruppo connesso che tocca i tre lati del triangolo. Little Golem indica con `+` una mossa che crea tale collegamento.

![Collegamento dei tre lati](/games/qyps04.png)
