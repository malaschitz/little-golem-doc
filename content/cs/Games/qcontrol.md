---
title: "Kvantové ovládání"
date: 2026-10-26
lastmod: 2026-10-30
draft: false
description: "Standard Quantum Control: umístění, zachycení a sedmi-oblast bodování."
weight: 260
---

Quantum Control od Néstor Romeral Andrés a Kanare Kato má 49 hratelných prostor v sedmi 7-prostorových oblastech a 12 nezaměnitelných mezer. Začíná černý s jedním umístěním;
Počínaje White, hráči pak náhradní dvou-kamenné umístění. Pár musí obsadit dvě různé oblasti, když prázdné stránky v různých oblastech zůstávají. Po všech 49 místech jsou vyplněny, White začne zachytit hru.

Zachytit skoky podél jednoho ze šesti směrů mřížky tím, že přesně pohybující se kámen je počet sousedních přátelských kamenů, počítáno před pohybem, včetně přes hranice oblasti. Zero sousedy znamená žádný pohyb. Cíl musí obsahovat nepřátelský kámen, který je odstraněn; meziks a mezery lze přeskočit. Každá mezera se počítá jako jedna jednotka vzdálenosti.

Během zachycení hry může některý hráč projít, i když je k dispozici záznam.
Hra končí, když oba hráči projdou po sobě nebo ani jeden má legální dopad. Každá oblast je nárokována barvou s více dochovaných kamenů; svázané / prázdné oblasti jsou nereagovány.
Hráč, který tvrdí, že nejvíce oblastí vyhrává. Svázané plochy součty jsou rozbity posledním zachycením.
První formát Little Golem používá standardní umístění, bez Blitz nebo swap.

Vyberte umístění(s), nebo zdroj zachycení a cíl, pak použijte standard Odeslat pohyb akce. Počínaje tahy lze zrušit. Pass je k dispozici pouze při zachycení hry.

Odpůrci počítačů používají nezávisle testovaný vylepšený alfa-beta motor.
Jeho nejvyšší profil využívá hloubku vyhledávání 12, 200 000-nodový rozpočet a kooperativní 2-sekundový vyhledávací limit. Nižší úrovně nejsou kalibrovány lidské hodnocení. Dokončená herní analýza je oddělena od pohybu-výběr botů a není poskytována touto implementací.

[Pravidla vydavatele](https://cdn.shopify.com/s/files/1/0578/3502/8664/files/QuantumControl_QuantumLeap_EN.pdf?v=1782373284).
Realizační smlouvu s Nestorem potvrdil Richard.

![Kvantová ovládací deska zobrazující sedm oblastí, tmavé mezery a obě barvy kamenů](/games/qcontrol-board.png)

*Sedm oblastí rozhoduje o výsledku. Temné mezery se při měření skok, ale nemůže držet kameny.*

## Umístění krok za krokem

1. Černá místa **jeden** kámen na hratelném prostoru.
2. Bílá místa **dva**, pak Černá místa dvě, pokračující ve střídavých zatáčkách.
3. Pár musí používat různé oblasti, pokud alespoň dvě oblasti mají stále prázdné
   prostor. Pouze pokud všechny zbývající prázdné prostory jsou v jedné oblasti mohou jít oba tam.
4. Jakmile je všech 49 míst obsazeno, Černá má 25 kamenů a bílá 24. **Bílý
   spustí fázi zachycení**, i když Black začal umístění.

Při standardním umístění není žádná propustka ani výměna barev. Dvanáct tmavých prostor mezi sedmi oblastmi jsou mezery: kameny je nemohou nikdy obsadit.

## Zachytit příklad

Kámen se dvěma přátelskými sousedy musí skákat přesně dvě místa v jednom ze šesti přímo na nepřátelský kámen. Nemůže přeskočit jeden prostor nebo přistát na prázdném prostoru. Odstraňte nepřítele a dát pohybující se kámen na jeho místo.
Mezikameny neblokují skok. Zátarasy se počítají do vzdálenosti, ale nemohou být přistávací plochy. Počítejte sousedy **předtím** se pohybuje, včetně přes hranice oblasti. S nulovými přátelskými sousedy kámen nemůže pohybovat. Každá zatáčka zachytí jen jeden kámen; neexistuje mnohonásobná sekvence chytit.

## Předání, ukončení a bodování

Během zachycení hry můžete projít i v případě, že chycení existuje; bez zachycení musíte projít. Zachycení resetuje počet po sobě jdoucích pasů. Hra končí po dvou po sobě jdoucích průchodech, nebo jakmile žádná barva nemá legální zachycení.

Oblast se třemi bílými kameny a dvěma černými kameny patří White. Oblast s jedním z nich, nebo žádné kameny, patří k ani jedné. Ovládání čtyři oblasti beaty ovládání tři bez ohledu na celkový počet kamenů. Pokud řízená oblast celkem váže, hráč, který udělal **poslední dopadení** výhry; předání nemění poslední zachycení.

## Posílám a opravuji pohyb

Během umístění vyberte prázdné hratelné místo, pak druhé umístění v případě potřeby. Během zachycení vyberte kámen a pak cíl.
Přezkoumejte probíhající krok a stiskněte **Poslat pohyb**; výběr mezer nepodává obrat. Zrušit před odesláním vybrat znovu. Pass je k dispozici pouze v zachytit hru a používá standardní pohyb podání workflow. Můžete rezignovat.

## Formáty a počítačové protivníky

Vybrat **Náhodné nastavení** Nechat server hrát legální sekvenci umístění a začít na výsledné pozici. Jinak hráči umístit své kousky.

To je standardní Quantum Control, bez Blitz nebo swap. Quantum Leap je samostatná hra s různými pravidly. GolemBot 1 až 5 jsou registrovány pro testovací hry. Jejich úrovně nejsou kalibrovány lidské hodnocení. Dokončená-herní analýza není v současné době poskytována.
