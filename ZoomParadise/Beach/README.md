# Paradise Beach · World 1 / T1

[Pobierz ParadiseBeach.nds](ParadiseBeach.nds) i uruchom w emulatorze albo z menu karty obsługującej homebrew. W repozytorium jest też osobne demo modeli. Do wyścigu wystarczy pojedynczy plik ParadiseBeach.nds.

![Oba ekrany z melonDS DS](screens.png)

## Sterowanie

| Klawisz | Działanie |
| --- | --- |
| A | Start, przytrzymaj podczas biegu. Po mecie uruchamia kolejny wyścig. |
| Lewo / prawo | Ruch w poprzek trasy. Kamera prowadzi wzdłuż drogi. |
| Dół | Hamowanie |
| B | Skok lub odbicie od szyny |
| X | Ślizg, szczególnie przydatny w lagunie i na zjeździe |
| Y | Boost z energii ananasów |
| L i kierunek | Drift. Puść po dłuższym poślizgu, aby dostać przyspieszenie. |
| R w powietrzu | Trik z premią przy lądowaniu |
| Start | Pauza lub powrót do biegu |
| Select w pauzie | Powrót do ekranu startowego |

## Trasa

Na trasie jest 28 niebieskich pól przyspieszenia, 15 pomarańczowych ramp i 9 złotych szyn. Na starcie trzymaj A i biegnij środkiem. Rampa na 76 m wybije Cię na pierwszą szynę. W locie możesz nacisnąć R. Lądowanie z góry uruchamia ślizg z iskrami i przyspieszeniem do 145 km/h. Szyna prowadzi przez zakręt do końca albo do wybicia przyciskiem B.

Panorama 1024 × 256 przewija się w oknie 512 × 256. Oba krańce panoramy mają identyczne kolumny pikseli. Dolny ekran pokazuje schemat przebiegu wyścigu i portrety zawodników.

| Dystans | Sekcja | Wskazówka |
| --- | --- | --- |
| 0–400 m | Resort Avenue | Wybieg z kurortu, pierwszy zakręt przy fontannie |
| 400–950 m | Coconut Beach | Trzymaj się lewej strony i skocz tuż przed różowym polem przy barze na 594 m |
| 950–1400 m | Palm Pier | Na 1060 m celuj w rampę po prawej i wyląduj na szynie |
| 1400–1850 m | Dolphin Lagoon | Przytrzymaj X w płytkiej wodzie |
| 1850–2350 m | Sunset Cliffs | Przy wodospadzie trzymaj lewą stronę, wlot tunelu na 2112 m |
| 2350–2750 m | Paradise Loop | Rozpędź się na trzech polach, przebiegnij pętlę i wykonaj trik na wybiciu |
| 2750–3200 m | Marina Sprint | Wykorzystaj pozostałą energię na ostatniej prostej |

Trasa zawiera 150 zwykłych, 6 złotych i 3 kryształowe ananasy. Dziesięć kolejnych zwykłych daje dodatkowe 10% energii. Cztery bramki mierzą postęp. Dwa skróty prowadzą automatycznie po szybszym pasie. Kryształy i medale dotyczą bieżącego wyścigu.

## Stan prototypu

Grywalny jest Pinguini. Trzej rywale korzystają z prostych brył i zaprogramowanego tempa. Dekoracje są uproszczone. Nie ma jeszcze zapisu wyników, wyboru tras ani Sound Test. FINAL RUSH od 2560 m tymczasowo podnosi prędkość odtwarzania i tonację podkładu. Muzyka jest osadzona w ROM-ie w formacie ADPCM.

W melonDS DS 1.4.0 test z symulowanym sterowaniem zakończył się na trzecim miejscu w 2:30,63 z wynikiem 38 ananasów i 1 kryształem. Czas na zegarze gry zakłada 60 kroków na sekundę. Fizyczna konsola nie została przetestowana.

## Budowanie

W środowisku BlocksDS 2.1.0 uruchom `make clean && make` z katalogu ZoomParadise/Beach. Kod korzysta z nagłówków w ../Pinguini. Plik w repo zbudowano bezpośrednio przez GCC ARM 14.2.1 i ndstool, dopełniono do 2 MiB. SHA-256 `a219264dc788e7dcdcbdd689aae45913a20c691aff9b0c5d0cb57495e0e6f781`.

Test symulacji na komputerze uruchom przez `cc -O2 -Isource tests/test.c -lm -o /tmp/beach-test && /tmp/beach-test`.
