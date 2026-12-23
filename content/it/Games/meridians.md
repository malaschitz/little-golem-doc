---
title: Meridians
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: Meridians 114, percorsi, sopravvivenza dei gruppi e scelta dei colori.
weight: 210
---

Meridians di Kanare Kato è un gioco di eliminazione. Il primo formato di Little Golem usa un tavoliere di 114 punti e l’apertura con regola dello scambio. Le pietre si posano sulle intersezioni e non si muovono. Le pietre adiacenti dello stesso colore formano un gruppo. Anche una pietra isolata è un gruppo.

Un percorso unisce gruppi distinti dello stesso colore lungo una linea retta di una o più intersezioni vuote. Un gruppo è vivo se almeno una delle sue pietre è collegata in questo modo a un altro gruppo.

Il primo giocatore posa una pietra chiara e una scura. L’altro sceglie se tenere i colori, lasciando il Chiaro al primo, o scambiarli e prendere il Chiaro. Il Chiaro continua. La seconda pietra di ciascun colore deve vedere la prima oltre almeno un punto vuoto senza esserle adiacente.

A partire dal Bianco, all’inizio di ogni turno rimuovi tutti i gruppi avversari privi di collegamenti. Se l’avversario non ha più pietre, vinci subito. Altrimenti posa una pietra su un punto vuoto visibile lungo una linea della griglia da una tua pietra, senza pietre avversarie interposte. Ora puoi posare anche su punti adiacenti. Devi passare se non puoi posare una pietra. Negli altri casi non puoi passare. Territorio e catture non danno punti.

Seleziona i punti sul tavoliere e usa **Invia mossa**. In apertura seleziona prima il punto chiaro e poi quello scuro. La scelta dei colori è sul tavoliere. Prima dell’invio puoi annullare la mossa.

Gli avversari virtuali usano la strategia collaudata Biased MCTS con controlli aggiuntivi. L’equilibrio dell’apertura e la forza rispetto ai giocatori umani sono ancora in valutazione. I livelli non equivalgono a rating umani.

[Regole dell’editore](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/Meridians_EN.pdf?v=1693585479).

Kanare ha autorizzato l’implementazione su Little Golem.

![Tavoliere di Meridians 114 con gruppi chiari e scuri sulle intersezioni](/games/meridians-board.png)

*Meridians usa 114 intersezioni. Le pietre restano ferme, ma i collegamenti tra i gruppi possono formarsi o interrompersi.*

## Apertura passo per passo

1. Il primo giocatore seleziona il punto del Bianco e poi quello del Nero. Invia le due pose con un’unica mossa iniziale.

2. L’altro sceglie **Mantieni i colori (Nero)** o **Scambia i colori (Bianco)** e invia la scelta. Mantenere i colori lascia il Bianco al primo. Lo scambio dà il Bianco a chi sceglie, senza muovere le pietre.

3. **Tocca al Bianco** posare la seconda pietra, poi al Nero. Ciascuna seconda pietra deve essere separata dalla prima da almeno un punto vuoto lungo una linea libera. Non possono essere adiacenti.

## Sopravvivenza

Un gruppo richiede un percorso verso un **altro gruppo del proprio colore**. Due pietre dello stesso colore separate da un punto vuoto si sostengono. Due pietre adiacenti da sole formano un gruppo e non si sostengono. Una pietra interposta blocca un percorso. Vedere un’altra parte dello stesso gruppo non basta.

Nel gioco ordinario una posa legale può essere adiacente a una propria pietra. Basta una linea retta libera verso una pietra dello stesso colore già presente. La legalità della posa e la sopravvivenza sono condizioni diverse.

Quando l’avversario taglia l’ultimo percorso hai un turno per ripristinarlo o unire il gruppo a uno vivo. Se resta morto viene rimosso all’inizio del turno avversario. Little Golem risolve questa fase alla fine del tuo turno di salvataggio, così l’altro vede già le rimozioni.

L’apertura speciale stabilisce entrambi i colori prima delle normali rimozioni.

## Inviare e correggere una mossa

La selezione di un punto o di un colore non invia la mossa. Controllala e premi **Invia mossa**. La scelta dei colori indica esplicitamente se mantenerli o scambiarli. Annulla prima dell’invio per scegliere di nuovo. Il tavoliere gestisce pose legali e rimozioni. **Pass** è disponibile solo se non puoi posare una pietra. Puoi anche abbandonare.

## Formati e avversari virtuali

Il tavoliere standard ha **114 punti** e usa la regola dello scambio. Sotto **Sottovariante** scegli **Piccolo · 5/6** o **Grande · 7/8** per cambiare misura con le stesse regole. I bot da GolemBot One a GolemBot Five sono registrati per partite di prova. I loro livelli non sono calibrati sui rating umani.

Al momento non è disponibile l’analisi automatica delle partite terminate.
