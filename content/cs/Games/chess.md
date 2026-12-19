---
title: "Šachy"
date: 2021-07-12
weight: 50
description: "Klasická desková hra šachů"
lastmod: 2026-10-30
---

Šachy je klasická desková hra a jeden z nejpopulárnějších na světě, zejména v Evropě a Americe.

![šachy](/games/chess01.jpeg)
[Raffaello Sorbi](https://en.wikipedia.org/wiki/Raffaello_Sorbi) - La partita a scacchi/Chess game

![Šachy v aplikaci Little Golem](/games/chess-app.png)

## Pravidla

Standardní šachy se hrají na desce 8x8. Bílé pohyby první. Každá strana začíná s králem, královnou, dva věže, dva biskupy, dva rytíři a osm pěšců. Cílem je zkontrolovat krále soupeře.

Obvyklý pohyb kusu se používá:

- Král: jeden náměstí v jakémkoli směru; hradba je povolena, když normální
  jsou splněny podmínky pro kastling.
- Queen: jakákoli vzdálenost vodorovně, vertikálně nebo diagonálně.
- Věž: jakákoli vzdálenost vodorovná nebo svislá.
- Bishop: jakákoliv vzdálenost diagonálně.
- Rytíř: skok ve tvaru L: dva čtverce v jednom směru a jeden čtverec
  kolmo.
- Pěšec: jeden čtverec vpřed, volitelně dva z jeho počáteční náměstí, zachycuje
  jeden čtverec diagonálně vpřed, může zachytit en passant, a podporuje na
  poslední hodnost.

Hráč, který nemá žádný legální pohyb, zatímco v šachu je checkmated a prohrává. Hráč, který nemá žádný právní tah, zatímco ne v šachu je patová a hra je kreslena.

Vnější podrobné odkazy:
- [wikipedia.org šachy](https://en.wikipedia.org/wiki/Chess#Rules)
- [wikipedia.org šachová pravidla](https://en.wikipedia.org/wiki/Rules_of_chess)
- [FIDE](https://www.fide.com/) - Mezinárodní šachová federace
- [šachy.com](https://www.chess.com/learn-how-to-play-chess) - animace a videa


## Varianta - Šachy960

**Šachy960** je také známý jako **Fischer náhodné šachy** nebo **Šachy9LX**.
Šachy960 používají stejnou desku, kusy, a gól jako standardní šachy. Startovní pozice zadní-rank kusů je randomizován. Biskupové musí začít na protibarevných čtvercích, a král musí začít někde mezi dvěma věžemi. Pěšci začínají na obvyklé druhé a sedmé řady.

Castling stále existuje, ale konečné zámecké pozice jsou stejné jako ve standardním šachu: po kingside hradu král je na G-soubor a věž na F-soubor; po královnin zámek je král na c-soubor a věž na d-soubor. Obvyklé požadavky stále platí: ani král ani hradební věž se nepohnul, král není v šachu, a král neprojde nebo nepřistane na útočném náměstí.

![wikipedia](https://upload.wikimedia.org/wikipedia/commons/thumb/8/84/Chess960_example_init_position.png/1024px-Chess960_example_init_position.png)

Více na [wikipedia](https://en.wikipedia.org/wiki/Fischer_random_chess)

## Varianta - Crazyhouse

Crazyhouse je populární šachová varianta podobná bughouse, ale stačí dva hráči hrát. Základní předpoklad blázince je, že kousky, které zachytit od soupeře může být upuštěn na prázdných čtvercích na vaší straně.

Zachycené kousky změnit barvu a jít do rezervace zachycovače. Na otočce hráč může buď udělat normální šachy pohyb, nebo hodit jeden rezervní kus na prázdném náměstí.

Little Golem sleduje obvyklé Crazyhouse omezení:

- Pěšáky nesmíme pustit na první nebo osmou pozici.
- Vyhozené kusy dávají šek normálně.
- Propagovaný pěšák, který je zachycen zpět do rezervy jako pěšec, ne jako
  Kousek byl povýšen na.
- Šachmat a kreslit podmínky jinak následovat šachy.

Více na [wikipedia](https://en.wikipedia.org/wiki/Crazyhouse)

## Varianta - Grand Chess

Grand Chess je velkoplošná šachová varianta vynalezená holandským herním designérem Christian Freeling v roce 1984. GM Larry Kaufman napsal, že Grand Chess "opravdu je vynikající hra a zaslouží si větší následování".

![wikipedia](https://upload.wikimedia.org/wikipedia/commons/a/a6/Grand_Chess_set.jpg)

Grand Chess se hraje na desce 10x10. Každá strana má normální šachové kousky plus dva extra pěšáky a dva složené kusy:

- Pohybuje se jako věž nebo rytíř.
- Kardinál: pohybuje se jako biskup nebo rytíř.

Neexistuje žádný hrad. Pěšáci mohou pohybovat jeden nebo dva čtverce z jejich počáteční hodnosti a může zachytit en passant. Propagace je omezena: pěšec může podporovat pouze na kus stejné barvy, která již byla zachycena. Pěšec se může rozhodnout prosadit v osmé nebo deváté hodnosti, a musí podporovat na desáté hodnosti, pokud je k dispozici zachycený kus.

O Grand Chess se nejlépe čte přímo na stránkách autora: [www.mindsports.nl](https://www.mindsports.nl/index.php/arena/grand-chess/23-about-grand-chess)

[wikipedia](https://en.wikipedia.org/wiki/Grand_Chess)

## Varianta - Seirawan Chess

Seirawan Chess byl vynalezen GM Yasser Seirawan a Bruce Harper. V Seirawan šachy (S-ches) pravidla jsou stejné jako v ortodoxní šachy, s výjimkou toho, že dva kusy, slon a jestřáb, jsou umístěny v rezervaci. Slon (kancléř) kombinuje síly Rook a rytíř. To je srovnatelné v síle s královnou. Jestřáb (Cardinal) kombinuje síly biskupa a rytíře. Je to o něco slabší než královna. Tyto kousky jsou známé z Capablanca Mercides Chess.

Kdykoliv ne-pěšák kus opustí svůj původní back-rank čtverec poprvé, hráč může okamžitě umístit jeden rezervní kus na náměstí právě opuštěný. To je jediná zatáčka obsahující jak normální pohyb a hlídaný kus umístění. Pokud hráč spadne k bráně rezervní kus z tohoto náměstí, že náměstí nemůže být použit pro pozdější gating.

Při zámku může být na náměstí opuštěn buď králem, nebo věží. Pěšci mohou také podporovat na slona nebo Jestřába.

[YouTube](https://www.youtube.com/watch?v=Nht2TqabPr0)





