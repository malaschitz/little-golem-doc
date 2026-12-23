---
title: Quantum Control
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: Quantum Control standard, disposizione, catture e punteggio nelle sette zone.
weight: 260
---

Quantum Control di Néstor Romeral Andrés e Kanare Kato ha 49 caselle giocabili in sette zone da sette e 12 vuoti non occupabili. Il Nero apre con una pietra. A partire dal Bianco, i giocatori posano a turno due pietre, in zone diverse quando possibile. Quando tutte e 49 le caselle sono occupate, il Bianco inizia le catture.

Quando tutte e 49 le caselle sono occupate, inizia il Bianco. Passa o salta con una pietra. Prima di muoverla conta le pietre adiacenti del tuo colore anche oltre i confini. Salta di altrettanti passi in una delle sei direzioni, in linea retta. Devi atterrare su una pietra avversaria ed eliminarla. Supera pietre o vuoti contando ogni vuoto come un passo. Senza pietre alleate adiacenti non puoi saltare.

Puoi passare anche se puoi catturare. La partita termina quando entrambi passano di seguito o quando nessuno può saltare. Ciascuna zona va al colore con più pietre superstiti. Zone vuote o in parità non valgono. Vince chi ha più zone. A parità vince chi ha effettuato l’ultima cattura.

Il primo formato di Little Golem usa la disposizione standard senza Blitz né scambio. Seleziona le pose oppure origine e destinazione della cattura e usa **Invia mossa**. Puoi annullare le mosse in preparazione. **Pass** è disponibile solo durante le catture.

Gli avversari virtuali usano un motore alfa-beta migliorato e collaudato indipendentemente. Il profilo più alto cerca fino a profondità 12 con un limite di 200.000 nodi e un limite cooperativo di 2 secondi. I livelli inferiori non sono calibrati sui rating umani. L’analisi delle partite concluse è separata dai bot che scelgono le mosse e non è disponibile in questa implementazione.

[Regole dell’editore](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/QuantumControl_QuantumLeap_EN.pdf?v=1782373284).

Richard ha confermato l’accordo con Néstor per l’implementazione.

![Tavoliere di Quantum Control con sette zone, vuoti scuri e pietre dei due colori](/games/qcontrol-board.png)

*Le sette zone decidono il risultato. I vuoti scuri contano per la lunghezza dei salti ma non possono contenere pietre.*

## Disposizione passo per passo

1. Il Nero posa **una** pietra su una casella giocabile qualsiasi.

2. Il Bianco ne posa **due**, poi il Nero due e così via a turni alterni.

3. Le pietre vanno in zone diverse se almeno due zone hanno ancora spazio. Solo quando resta spazio in una sola zona possono andare entrambe lì.

4. Occupate le 49 caselle, il Nero ha 25 pietre e il Bianco 24. **Il Bianco inizia le catture**, anche se il Nero ha iniziato la posa.

Durante la posa standard non puoi passare né scambiare i colori. I dodici vuoti scuri tra le zone non si possono mai occupare.

## Esempio di cattura

Una pietra con due vicine del proprio colore salta esattamente due passi in una delle sei direzioni rettilinee su un’avversaria. Non può saltare un solo passo né arrivare su una casella libera. Rimuovi l’avversaria e sostituiscila con la pietra mossa.

Le pietre intermedie non bloccano il salto. I vuoti contano per la distanza ma non possono essere destinazioni. Conta le pietre vicine **prima** di muovere, anche oltre i confini. Senza vicine dello stesso colore non puoi muovere. Si cattura una sola pietra per turno, senza sequenze di catture multiple.

## Passaggi, fine e punteggio

Nella fase di cattura puoi passare anche se hai una presa disponibile e devi passare se non ne hai. Dopo una cattura il conteggio dei Pass consecutivi riparte da zero. La partita termina quando entrambi passano di seguito o quando nessuno può catturare.

Una zona con tre bianche e due nere appartiene al Bianco. Una zona con una sola pietra per colore o senza pietre non appartiene a nessuno. Quattro zone battono tre indipendentemente dal numero totale di pietre. A parità di zone vince chi ha fatto l’**ultima cattura**. Passare non cambia l’autore dell’ultima cattura.

## Inviare e correggere una mossa

Per la posa scegli una casella vuota giocabile e poi la seconda se richiesta. Per una cattura seleziona la tua pietra e poi la destinazione. Controlla la mossa e premi **Invia mossa**. Selezionare le caselle non invia il turno. Annulla prima dell’invio per scegliere di nuovo. **Pass** si invia come una mossa normale nella fase di cattura. Puoi abbandonare.

## Formati e avversari virtuali

Scegli **Disposizione casuale** per far eseguire al server una sequenza legale di pose e iniziare dalla posizione risultante. Altrimenti i giocatori dispongono i pezzi. Questa è la versione standard senza Blitz né scambio. Quantum Leap è un gioco distinto con altre regole. I bot da GolemBot One a GolemBot Five sono registrati per partite di prova. I livelli non sono calibrati sui rating umani. L’analisi delle partite terminate non è al momento disponibile.
