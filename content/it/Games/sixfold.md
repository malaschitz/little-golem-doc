---
title: Sixfold
date: 2026-03-20
weight: 300
description: Un gioco astratto per due su 36 celle attive con sei colori, sei forme e tavoliere sorteggiato.
---

## Sixfold

Sixfold è un gioco di connessione e raggruppamento per due su 36 celle. Le 36 pietre sono tutte diverse, una per ciascuna combinazione di sei forme e sei colori.

![Posizione di Sixfold](/games/sixfold01.png)

Chi gioca con le forme (`Shapes`) inizia. L’altro gioca con i colori (`Colors`).

## Svolgimento del turno

All’inizio il tavoliere è vuoto e sono in offerta sei pietre casuali.

Prima puoi far scorrere in linea retta una pietra qualsiasi già presente. Spostala il più lontano possibile fermandoti subito prima di un’altra pietra, di un vuoto o del bordo. Poi, anche se non hai mosso, posa una pietra offerta su una cella attiva libera. Riporta l’offerta a sei finché dura la riserva. Il turno passa all’altro giocatore.

## Disposizioni casuali

La disposizione viene sorteggiata durante la preparazione e non costituisce una variante distinta. Tutti gli schemi contengono 36 celle attive.

- `Square` — quadrato 6×6.
- `Hex` — esagono con centro rimosso e sei direzioni di adiacenza.
- `Cross` — croce 7×7 senza le tre celle di ogni angolo e la cella centrale.
- `Triangle` — triangolo isoscele di lato 8 composto da esagoni, simile ai tavolieri di WYPS.

## Movimento

Se decidi di muovere prima della posa, fai scorrere una pietra in linea retta fino a incontrare il bordo, una cella inattiva o un’altra pietra. Sul quadrato e sulla croce usi quattro direzioni ortogonali. Sull’esagono e sul triangolo usi sei direzioni esagonali.

## Punteggio

Dopo l’ultima posa individua i gruppi connessi di ogni forma ignorando il colore. Ripeti separatamente per i colori ignorando la forma. Ogni gruppo di n vale n × (n − 1) ÷ 2. Quindi uno vale 0, due 1, tre 3 e quattro 6. Somma i gruppi per giocatore. Vince il totale maggiore. A parità è patta.
