---
title: "Meridians"
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: "Meridian 114: cesty, skupinové přežití a volba barev."
weight: 210
---

Meridians od Kanare Kato je vyřazovací hra. Little Golem první formát používá 114-bod deska a koláč otevření. Kameny jsou umístěny na křižovatkách;
Přilehlé přátelské kameny tvoří skupinu a jeden kámen tvoří skupinu.
Cesta spojuje různé přátelské skupiny podél přímky jedné nebo více prázdných křižovatek. Skupina žije, pokud některý z jejích kamenů má takovou cestu.

První účastník umístí jeden Světlý a jeden Temný kámen. Druhý si vybere Nechte si barvy (světlo zůstává u prvního účastníka) nebo Swap barvy (vyberte si světlo). Světlo pokračuje. Každá barva druhý kámen musí vidět jeho první přes alespoň jeden prázdný bod, aniž by byl přilehlý k němu.

Na každé normální zatáčce, odstranit všechny protichůdné mrtvé skupiny, pak umístit jeden přátelský kámen na prázdné křižovatce viditelné podél mřížky linie z existující přátelský kámen bez zásahu nepřítele. Hrozí skupina dostane svou vlastní otočku obnovit cestu nebo připojit se k živé skupině před odstraněním. Dobrovolný průchod není povolen; když neexistuje umístění, hráč musí projít. Po otevření, hráč bez kamenů ztrácí. Území a vězni nejsou skórovány.

Vyberte body na desce, pak použijte standard Odeslat pohyb akci. V otvoru vyberte první bod světla a poté Dark's point. Volba barvy je na desce. Vyčkávání pohybů může být zrušeno před odesláním.

Počítačoví protivníci používají testovanou chráněnou politiku MCTS. Otevření rovnováhy a lidské síly zůstávají pod hodnocením; hladiny nejsou hodnocením člověka.

[Pravidla vydavatele](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/Meridians_EN.pdf?v=1693585479).
Povolení k realizaci malého golemu bylo uděleno Kanare.

![Meridians 114 deska se světlými a tmavými skupinami na křižovatkách](/games/meridians-board.png)

*Meridians používá 114 křižovatek. Kameny zůstávají na palubě, zatímco jejich skupiny získat nebo ztratit cestu k sobě navzájem.*

## Otevírání krok za krokem

1. První účastník vybere Whiteův bod a pak Blackův bod. Odeslat
   Tyto dvě místa dohromady jako jeden úvodní krok.
2. Druhý účastník volí **Ponechat barvy (černá)** nebo **Přepnout barvy
   (White)**, pak pošlete tuto volbu . Drží listy White s první
   Swapping dává White voličovi bez pohybu kamenů.
3. **White jde dál.**, umísťuje svůj druhý kámen; Černý pak umísťuje druhý.
   Každý druhý kámen musí být oddělen od prvního alespoň jedním prázdným kamenem
   Nemohou být přilehlé.

## Pochopení přežití

Skupina potřebuje cestu k **různé přátelské skupiny**. Dva oddělené přátelské kameny s prázdným bodem mezi nimi se navzájem podporují. Jen dva přilehlé kameny tvoří jednu skupinu, takže se navzájem nepodporují. Zasahující kámen blokuje cestu; vidět další část stejné skupiny je nedostatečné.

Během běžné hry může být legální umístění přilehlé k přátelskému kameni.
Potřebuje to jen bezútěšnou přímku ke stávajícímu přátelskému kameni.
Právní umístění a přežití jsou různé podmínky.

Když váš soupeř řeže poslední cestu vaší skupiny, máte jednu otočku, abyste ji zachránili:
Obnovte cestu nebo ji připojte k živé skupině. Pokud je stále mrtvá, je odstraněna na začátku soupeře další zatáčce. Little Golem rozhodne, že hranice na konci vaší záchranné otočky, takže další hráč již vidí odstranění.
Speciální otevření vytváří obě barvy před začátkem běžného odstranění.

## Posílám a opravuji pohyb

Výběr bodu nebo barvy ji nepodává.Přezkoumejte probíhající pohyb, pak stiskněte **Poslat pohyb**. Barevná volba přenáší explicitně názvy Zanechat nebo přepnout.
Zrušit probíhající krok před odesláním vybrat znovu. Představenstvo zvládne legální umístění a odstranění. Pass je k dispozici pouze v případě, že žádné umístění neexistuje.
Můžete také rezignovat.

## Formáty a počítačové protivníky

Standardní deska má **114 body** a používá pravidlo koláče. Vyberte **Malé · 5/6** nebo **Velké · 7/8** pod Subvariant pro jinou velikost desky se stejnými pravidly. GolemBot jedna až pět jsou registrovány pro zkušební hry. Jejich úrovně nejsou kalibrovány lidské hodnocení.
Automatická analýza dokončených her není v současné době poskytována.
