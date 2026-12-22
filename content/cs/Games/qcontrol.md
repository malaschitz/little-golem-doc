---
title: "Quantum Control"
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: "Standardní pravidla hry Quantum Control pro pokládání kamenů, braní a bodování sedmi oblastí."
weight: 260
---

Autory hry Quantum Control jsou Néstor Romeral Andrés a Kanare Kato. Deska má 49 hracích polí v sedmi oblastech po sedmi polích a 12 mezer, které nelze obsadit. Černý začne položením jednoho kamene. Od následujícího tahu bílého se hráči střídají v pokládání dvojic kamenů. Dokud jsou volná pole alespoň ve dvou oblastech, musí hráč položit každý kámen z dvojice do jiné oblasti. Po zaplnění všech 49 polí zahájí bílý fázi braní.

Při braní kámen skočí v jednom ze šesti směrů přesně o tolik polí, s kolika vlastními kameny sousedí **před tahem**. Počítají se i sousedé za hranicí oblasti. Bez vlastního souseda se kámen nemůže pohnout. Na cílovém poli musí stát soupeřův kámen, který se odstraní. Kameny i mezery na cestě lze přeskočit. Každá mezera se počítá jako jedno pole.

Ve fázi braní smí každý hráč vynechat tah, i když může brát. Hra končí, jakmile oba hráči po sobě vynechají tah nebo už ani jeden nemůže brát. Každou oblast získá ten, komu v ní zůstalo více kamenů. Prázdné oblasti ani oblasti se stejným počtem kamenů obou barev nezíská nikdo. Vítězí hráč, který získal více oblastí. Při shodě rozhoduje poslední braní. První verze hry na Little Golemu používá standardní pokládání bez varianty Blitz a bez výměny barev.

Vyberte pole pro položení kamenů nebo výchozí a cílové pole pro braní. Poté zvolte **Odeslat tah**. Dosud neodeslaný tah můžete zrušit. Vynechat tah lze pouze ve fázi braní.

Počítačoví soupeři používají nezávisle otestovaný program s vylepšeným algoritmem alfa-beta. Na nejvyšší úrovni prohledává herní strom do hloubky 12 s limitem 200 000 uzlů. Sám přitom průběžně kontroluje dvousekundový časový limit. Nižší úrovně nejsou kalibrovány podle ratingu lidských hráčů. Analýza dohraných partií je samostatná funkce, kterou programy pro výběr tahů v této verzi neposkytují.

[Pravidla vydavatele](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/QuantumControl_QuantumLeap_EN.pdf?v=1782373284).
Richard potvrdil dohodu s Néstorem o implementaci hry.

![Deska hry Quantum Control se sedmi oblastmi, tmavými mezerami a kameny obou barev](/games/qcontrol-board.png)

*O výsledku rozhoduje sedm oblastí. Tmavé mezery se započítávají do délky skoku, ale kameny na nich stát nemohou.*

## Pokládání kamenů krok za krokem

1. Černý položí **jeden** kámen na libovolné hrací pole.
2. Bílý položí **dva** kameny, pak černý dva a takto se oba hráči střídají.
3. Dokud zbývají volná pole alespoň ve dvou oblastech, musíte každý kámen z dvojice položit do jiné oblasti. Oba kameny smíte položit do téže oblasti, až když jsou v ní všechna zbývající volná pole.
4. Po zaplnění všech 49 polí má černý 25 kamenů a bílý 24. Ačkoli s pokládáním začínal černý, **fázi braní zahajuje bílý**.

Při standardním pokládání nelze vynechat tah ani vyměnit barvy. Dvanáct tmavých polí mezi sedmi oblastmi představuje mezery, na kterých nikdy nesmí stát kámen.

## Příklad braní

Kámen se dvěma sousedy vlastní barvy musí skočit přesně o dvě pole v jednom ze šesti směrů na soupeřův kámen. Nesmí skočit jen o jedno pole ani dopadnout na prázdné pole. Soupeřův kámen odstraňte a na jeho místo položte svůj.

Ostatní kameny na cestě skoku nebrání. Mezery se započítávají do délky skoku, ale nelze na nich přistát. Sousední kameny vlastní barvy spočítejte **před tahem** a zahrňte i ty za hranicí oblasti. Bez souseda vlastní barvy se kámen nemůže pohnout. V jednom tahu můžete vzít jen jeden kámen. V braní už nepokračujete.

## Vynechání tahu, konec hry a bodování

Ve fázi braní smíte vynechat tah, i když můžete brát. Když brát nemůžete, musíte tah vynechat. Po každém braní se vynechané tahy začínají počítat od nuly. Hra končí po dvou vynechaných tazích za sebou nebo ve chvíli, kdy už ani jeden hráč nemůže brát.

Oblast se třemi bílými a dvěma černými kameny patří bílému. Oblast s jedním kamenem od každé barvy ani prázdná oblast nepatří nikomu. Čtyři oblasti porazí tři bez ohledu na celkový počet kamenů. Při shodném počtu oblastí vyhrává hráč, který **bral jako poslední**. Vynechání tahu na tom nic nemění.

## Odeslání a oprava tahu

Při pokládání vyberte volné hrací pole a případně ještě druhé. Při braní vyberte nejprve svůj kámen a pak cílové pole. Připravený tah zkontrolujte a stiskněte **Odeslat tah**. Samotným výběrem polí se tah neodešle. Před odesláním ho můžete zrušit a vybrat pole znovu. Vynechat tah lze jen ve fázi braní a tuto volbu odešlete stejně jako běžný tah. Partii můžete také vzdát.

## Varianty a počítačoví soupeři

Pokud zvolíte **Náhodné rozestavení**, server rozmístí kameny sérií náhodných tahů podle pravidel a vy začnete ve výsledné pozici. Jinak kameny pokládají sami hráči.

Hraje se standardní Quantum Control bez varianty Blitz a bez výměny barev. Quantum Leap je samostatná hra s jinými pravidly. Pro zkušební partie jsou zaregistrováni počítačoví soupeři GolemBot One až GolemBot Five. Jejich úrovně nejsou kalibrovány podle ratingu lidských hráčů. Analýza dohraných partií zatím není k dispozici.
