# Paradise Beach · World 1 / T1

[Pobierz ParadiseBeach.nds](ParadiseBeach.nds) i uruchom w emulatorze albo z menu karty obsługującej homebrew. W repozytorium jest też osobne demo modeli. Do wyścigu wystarczy pojedynczy plik ParadiseBeach.nds.

![Oba ekrany z melonDS DS](screens.png)

## Sterowanie

| Klawisz | Działanie |
| --- | --- |
| A | Start, przytrzymaj podczas biegu. Po mecie uruchamia kolejny wyścig. |
| Lewo / prawo | Ruch w poprzek trasy. Kamera prowadzi wzdłuż drogi. |
| Dół | Hamowanie |
| B | Skok |
| X | Ślizg, szczególnie przydatny w lagunie i na zjeździe |
| Y | Boost z energii ananasów |
| L i kierunek | Drift. Puść po dłuższym poślizgu, aby dostać przyspieszenie. |
| R w powietrzu | Trik z premią przy lądowaniu |
| Start | Pauza lub powrót do biegu |
| Select w pauzie | Powrót do ekranu startowego |

## Trasa

| Dystans | Sekcja | Wskazówka |
| --- | --- | --- |
| 0–400 m | Resort Avenue | Wybieg z kurortu, pierwszy zakręt przy fontannie |
| 400–950 m | Coconut Beach | Trzymaj się lewej strony i skocz tuż przed różowym polem przy barze na 594 m |
| 950–1400 m | Palm Pier | Wbiegnij na żółtą szynę po prawej na 1096 m |
| 1400–1850 m | Dolphin Lagoon | Przytrzymaj X w płytkiej wodzie |
| 1850–2350 m | Sunset Cliffs | Przy wodospadzie trzymaj lewą stronę, wlot tunelu na 2112 m |
| 2350–2750 m | Paradise Loop | Rozpędź się na trzech polach, przebiegnij pętlę i wykonaj trik na wybiciu |
| 2750–3200 m | Marina Sprint | Wykorzystaj pozostałą energię na ostatniej prostej |

Trasa zawiera 150 zwykłych, 6 złotych i 3 kryształowe ananasy. Dziesięć kolejnych zwykłych daje dodatkowe 10% energii. Cztery bramki mierzą postęp. Trzy skróty w tej wersji prowadzą zawodnika automatycznie po szybszym pasie. Kryształy i medale dotyczą bieżącego wyścigu.

## Stan prototypu

Grywalny jest Pinguini. Trzej rywale korzystają z prostych brył i zaprogramowanego tempa. Dekoracje są uproszczone. Nie ma jeszcze zapisu wyników, wyboru tras ani Sound Test. FINAL RUSH od 2560 m tymczasowo podnosi prędkość odtwarzania i tonację podkładu. Muzyka jest osadzona w ROM-ie w formacie ADPCM.

W melonDS DS 1.4.0 test z symulowanym sterowaniem zakończył się na pierwszym miejscu w 2:15,96 z wynikiem 50 ananasów i 2 kryształów. Czas na zegarze gry zakłada 60 kroków na sekundę. Fizyczna konsola nie została przetestowana.

## Budowanie

W środowisku BlocksDS 2.1.0 uruchom `make clean && make` z katalogu ZoomParadise/Beach. Kod korzysta z nagłówków w ../Pinguini. Plik w repo zbudowano bezpośrednio przez GCC ARM 14.2.1 i ndstool, dopełniono do 2 MiB. SHA-256 `d6368bf5fb4b702c4fb6e38cbe37191133855773fb874c5c31d6585e6f5a0cad`.

Test symulacji na komputerze uruchom przez `cc -O2 -Isource tests/test.c -lm -o /tmp/beach-test && /tmp/beach-test`.
