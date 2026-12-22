---
title: "Meridians"
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: "Meridians 114 – spojení mezi skupinami, jejich přežití a výběr barev."
weight: 210
---

Autorem hry Meridians je Kanare Kato. Cílem je vyřadit ze hry všechny soupeřovy kameny. První varianta na Little Golemu se hraje na desce se 114 body a při zahájení platí pravidlo výměny barev. Kameny se pokládají na průsečíky a už se nepřesouvají. Sousední kameny stejné barvy tvoří skupinu. Skupinou je i jediný kámen. Dvě různé skupiny téže barvy může spojovat cesta, která vede v přímé linii přes jeden nebo více volných průsečíků. Skupina žije, pokud taková cesta vede od kteréhokoli z jejích kamenů.

První hráč položí jeden světlý a jeden tmavý kámen. Druhý hráč se rozhodne, zda ponechá barvy původně přidělené (světlé kameny zůstanou prvnímu hráči), nebo si barvy vymění a vezme si světlé kameny. Pokračuje hráč se světlými kameny. Druhý kámen každé barvy musí mít přímý výhled na první kámen téže barvy přes alespoň jeden volný bod. Nesmí s ním sousedit.

V každém běžném tahu nejprve odstraňte všechny mrtvé skupiny soupeře. Poté položte vlastní kámen na volný průsečík, na který je po čáře desky vidět od některého z vašich kamenů a v cestě nestojí soupeřův kámen. Ohrožená skupina má před odstraněním ještě jeden vlastní tah na obnovení cesty nebo připojení k živé skupině. Tah musíte vynechat, pokud nemáte kam položit kámen. Dobrovolně tah vynechat nelze. Po zahájení prohrává hráč, kterému nezbyl žádný kámen. Území ani zajaté kameny se nebodují.

Vyberte body na desce a použijte obvyklé tlačítko **Odeslat tah**. Při zahájení vyberte nejprve bod pro světlý kámen a poté pro tmavý. Také barvu zvolíte přímo na desce. Připravený tah můžete před odesláním zrušit.

Počítačoví soupeři používají otestovanou strategii Biased MCTS s dodatečnými kontrolami. Vyváženost zahájení i síla robotů ve srovnání s lidmi se stále vyhodnocují. Úrovně robotů neodpovídají ratingům lidských hráčů.

[Pravidla od vydavatele](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/Meridians_EN.pdf?v=1693585479).
Souhlas se zařazením hry na Little Golem udělil Kanare.

![Deska Meridians 114 se skupinami světlých a tmavých kamenů na průsečících](/games/meridians-board.png)

*V této variantě Meridians má deska 114 průsečíků. Kameny zůstávají na svých místech, zatímco cesty mezi skupinami vznikají a zanikají.*

## Zahájení krok za krokem

1. První hráč vybere bod pro bílý kámen a pak bod pro černý kámen. Oba kameny odešle společně jako jeden zahajovací tah.
2. Druhý hráč vybere **Ponechat barvy (černý)** nebo **Vyměnit barvy (bílý)** a volbu odešle. Při ponechání barev hraje za bílého dál první hráč. Při výměně získá bílé kameny druhý hráč. Kameny na desce zůstanou na místě.
3. **Na tahu je bílý**, který položí svůj druhý kámen. Poté položí svůj druhý kámen černý. Druhý kámen každé barvy musí ležet na stejné čáře jako první a musí je oddělovat alespoň jeden volný bod. V cestě nesmí stát žádný kámen a oba kameny nesmějí sousedit.

## Kdy skupina přežije

Skupina potřebuje cestu k **jiné skupině stejné barvy**. Dva samostatné kameny stejné barvy s volným bodem mezi nimi se navzájem podporují. Dva sousední kameny tvoří jedinou skupinu, takže se samy o sobě nepodporují. Kámen stojící v cestě ji přeruší. Výhled na jinou část vlastní skupiny nestačí.

Při běžné hře můžete položit kámen i vedle vlastního kamene. Stačí, aby měl po přímé čáře volný výhled na některý vlastní kámen. Podmínky pro položení kamene se tedy liší od podmínek pro přežití skupiny.

Když soupeř přeruší poslední cestu vaší skupiny, máte jeden tah na její záchranu. Obnovte cestu nebo skupinu připojte k živé skupině. Zůstane-li mrtvá, odstraní se na začátku příštího soupeřova tahu. Little Golem odstranění provede už na konci vašeho tahu na záchranu, takže soupeř uvidí desku bez mrtvých kamenů. Při zvláštním zahájení se nejprve rozmístí kameny obou barev a teprve poté se začnou odstraňovat mrtvé skupiny.

## Odeslání a oprava tahu

Výběrem bodu nebo barvy tah pouze připravíte. Zkontrolujte ho a stiskněte **Odeslat tah**. Při výběru barev je výslovně uvedeno, zda barvy ponecháváte, nebo měníte. Chcete-li volbu změnit, zrušte připravený tah před odesláním. Aplikace kontroluje povolená umístění a odstraňuje mrtvé skupiny. Tah můžete vynechat pouze tehdy, když nemáte kam položit kámen. Partii můžete také vzdát.

## Formáty a počítačoví soupeři

Standardní deska má **114 bodů** a platí pravidlo výměny barev. V nabídce **Podvarianta** můžete zvolit také velikost **Malá · 5/6** nebo **Velká · 7/8**. Pravidla zůstávají stejná. Pro zkušební partie jsou zaregistrováni roboti GolemBot One až GolemBot Five. Jejich úrovně nejsou kalibrovány podle ratingu lidských hráčů. Automatická analýza dohraných partií zatím není k dispozici.
