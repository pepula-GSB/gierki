# Zoom Paradise · World 1

[Pobierz ParadiseBeach.nds](ParadiseBeach.nds) i uruchom w emulatorze albo z menu karty obsługującej homebrew. W repozytorium jest też osobne demo modeli. Do wyścigu wystarczy pojedynczy plik ParadiseBeach.nds.

![Rywale w melonDS DS](screens.png)

## Wybór trasy

Na ekranie tytułowym zmień trasę strzałkami ← / → albo L / R. Naciśnij A, wybierz zawodnika i zatwierdź przyciskiem A. Oba etapy są dostępne od razu. Pliki zoom_beach_a.dat i zoom_beach_b.dat nadal przechowują rekordy Paradise Beach. Corsair Run używa zoom_corsair_a.dat i zoom_corsair_b.dat.

### 02 · Corsair Run

Biegnij po pokładzie pod czarnymi żaglami. Gdy pojawi się CANNON, zejdź z oznaczonego toru. Możesz też skoczyć przyciskiem B po wystrzale. Trafienie ogłusza na 0,6 s. Działa celują w gracza. Rywale omijają skrzynie i korzystają z szyn, ale ostrzał ich nie ogłusza.

Na 1090 m rozpoczyna się spirala wokół masztu. Na 1400 m wybicie jest automatyczne. Naciśnij ↓ w locie, żeby po lądowaniu ślizgać się przez Shark Bay. Za zatoką przebiegnij przez Treasure Key i wróć na pokład. Na Corsair Run po sygnale GO wchodzi piracki motyw w aranżacji trance i eurodance (170 BPM, 48 taktów). Obie trasy mają takie same progi medalowe.

## Uruchamianie na DSi

W v29 pobierz [paczkę na kartę SD](ZoomParadise_DSi.zip). Rozpakuj zawartość w głównym katalogu karty, scalając foldery bez usuwania ich dotychczasowej zawartości. Otwórz w TWiLight Menu++ `roms/nds/ZoomParadise.nds`. Zachowaj nazwę pliku, bo od niej zależy odczyt profilu `_nds/TWiLightMenu/gamesettings/ZoomParadise.nds.ini`. Profil dotyczy tylko tej nazwy. Wybiera tryb DS, ARM9 67 MHz i VRAM DS. Kolejne wydania paczki mogą używać tego samego profilu.

Osobny plik ParadiseBeach.nds obsługuje nagłówek DS + DSi. W prawym górnym rogu dolnego ekranu przy tytule trasy widać aktywny tryb DS lub DSI. Na konsoli sprawdzono v15 i v18 w TWiLight Menu++. W v15 muzyka i efekty działały do mety. W v18 bez profilu .ini muzyka milkła chwilę po starcie, a z profilem grała do końca, ale bez efektów. Kopiuj więc oba foldery z paczki. Test v26 na konsoli, pomiary płynności i natywny tryb DSi pozostają do wykonania.

## Wybór zawodnika w v22

Naciśnij A lub Start na ekranie tytułowym. Wybierz postać strzałkami lewo/prawo, przyciskami L/R albo dotknij portretu. Pomarańczowe pole 1P oznacza gracza. X przełącza bieg i postój, Y pokazuje animację na wodzie. Naciśnij A lub Start albo dotknij START RACE, aby rozpocząć odliczanie. B wraca do tytułu.

Na starcie jest czterech zawodników z piątki. Komputer steruje trzema postaciami oznaczonymi AI. Portret bez oznaczenia pokazuje, kto pomija ten wyścig.

Kango jest na ostatnim polu. Z Pinguiniego przejdziesz do niego jednym naciśnięciem w lewo. Kango biega susami, a na wodzie po naciśnięciu ↓ odbija się obiema stopami. Do przeskakiwania przeszkód nadal służy B. Gra wczytuje rekordy z v21 i zapisuje osobny wynik dla Kango.

Zawodnicy mają te same parametry ruchu i własne animacje. W Dolphin Lagoon naciśnij ↓ raz, żeby włączyć ruch na wodzie. Naciśnij ↓ ponownie, żeby wrócić do biegu. Po mecie możesz ponownie wybrać zawodnika. Gra pamięta ostatni wybór do wyłączenia ROM-u.

## Animacje na wodzie w Dolphin Lagoon (v13)

Cooleon biegnie po powierzchni wody, a po każdym kroku spod jego butów pryskają krople. Squirry balansuje na własnym ogonie wygiętym pod stopami. W powietrzu znika rozprysk wody, a na szynach cała trójka wraca do pozycji ślizgu.

Na ekranie startowym wciśnij X, a następnie Y, żeby zobaczyć animację wodną. L i R zmieniają postać bez wychodzenia z podglądu animacji. W lewo i w prawo obracasz model. Ponowne Y przywraca zwykłą pozę.

Na odcinku 1400–1850 m Chimps surfuje na desce. Na rampach skacze z deską, a po lądowaniu na szynie chowa ją do końca ślizgu. Deska zmienia wygląd i animację rywala. Tempo wyścigu pozostaje takie samo.

Na ekranie startowym naciśnij X, potem dwukrotnie R, aby wybrać Chimpsa. Y pokazuje lub chowa deskę. Strzałkami w lewo i w prawo obrócisz model.

## Skok z Palm Pier

Na 1400 m pomost kończy się 3 m nad wodą. Wystarczy dobiec do krawędzi. Boost wydłuża lot, a R pozwala zrobić trik. Naciśnij ↓ w locie, żeby od razu przejść do ślizgu na wodzie.

## Zderzenia na booście

Trzymaj A, naciśnij X i dogoń rywala na jego torze. Po trafieniu zobaczysz BOOST HIT! i zachowasz prędkość. Gdy rywal ze smugami dogoni ciebie, zobaczysz WIPEOUT! Po krótkim fikołku trzymaj A, żeby znów się rozpędzić. Przez 1,4 s od trafienia masz ochronę przed kolejnym.

Możesz uskoczyć w bok, przeskoczyć nad przeciwnikiem albo włączyć własny boost. Kiedy obaj macie turkusowo-białe smugi, żaden z was nie upadnie. Samo przyspieszenie z pola lub driftu nie wystarczy do ataku. Na szynie boost jest wstrzymany.

## Bieg, boost i drift

Trzymaj A, żeby biec. Naciśnij X raz podczas biegu, a potem trzymaj tylko A. Boost zużywa energię do zera. Pełny pasek wystarcza na około 4,2 s bez doładowania. Puszczenie A wyłącza przyspieszenie, ale energia dalej się zużywa. Po wyczerpaniu paska zbierz energię i ponownie naciśnij X. Samo trzymanie X nie uruchamia kolejnego boostu. Lądowanie na szynie wstrzymuje zużycie energii (ON HOLD), również podczas przeskoku między szynami. Nadal możesz doładować pasek. Po zeskoku lub końcu szyny boost wznawia się automatycznie. Trzymaj A, żeby przyspieszać. Hamowanie i zderzenia blokują przyspieszenie. Niebieskie pola działają automatycznie.

Na lądzie trzymaj ↓. Na wodzie po włączeniu ślizgu możesz puścić ↓ i skręcać samymi strzałkami ← i →. Nie musisz trzymać A. Po skoku lub szynie wrócisz do ślizgu przy lądowaniu. Tryb SURF ON wyłącza się na końcu laguny. Na zakręcie od około 60 km/h trzymaj L i kierunek zgodny z łukiem. Na przykład na 310 m przytrzymaj L i prawo. Po wejściu w drift możesz puszczać samą strzałkę, żeby łuk wypchnął cię na zewnątrz. Punkty nadal rosną. Przeciwny kierunek przerywa drift. Gdy pojawi się RELEASE L, puść L lub dojedź do końca łuku. Na zakręt przysługuje jeden wystrzał. Na pętli drift jest wyłączony.

Próg skrętu wynosi 16 jednostek na metr, a próg prędkości wejścia 36. Każdy krok dodaje prędkość wejścia × min(ostrość, 60) / 40 punktów i wypycha zawodnika o 13 jednostek na zewnątrz. Pasek i iskry zmieniają kolor przy 1500 i 5000 pkt. Od 1500 do 9000 pkt rośnie premia od 58 do 86 jednostek prędkości na 12–72 kroki oraz do 10% energii. Hamowanie, skok, szyna lub zderzenie kasują punkty. Po zderzeniu pasek gaśnie na czerwono.

## Wyścig w v8

Rywale celują w pola przyspieszenia i rampy. Po wybiciu kierują się na wybraną szynę, a po lądowaniu jadą po niej do końca. Na każdej parze jedna postać wybiera różową szynę. Na prostych rywale wydają energię zdobywaną na szynach i polach przyspieszenia. Nie zabierają ananasów graczowi. Próbują przeskakiwać skrzynie, a po zderzeniu zwalniają. Skrzynie pozostają na trasie dla gracza.

## Drift rywali w v18

Na łukach rywale ładują drift od prędkości 36. Obowiązuje ich ten sam przelicznik punktów, prędkości i czasu wystrzału co gracza. Celują w różne poziomy naładowania i mogą puścić drift wcześniej, żeby ustawić się do następnej rampy. Po skoku lub zderzeniu tracą punkty. Podczas ślizgu na wodzie i na pętli nie driftują. Ich tempo nie zależy od przewagi gracza.

## Rywale w v7

Cooleon ma zwinięty ogon i fioletowe gogle. Squirry rozpoznasz po puszystym ogonie i różowej spódniczce, a Chimpsa po długich rękach i żółtych goglach. Każda postać ma animację biegu i uproszczoną siatkę wyświetlaną w oddali.

Na ekranie startowym naciśnij X, aby otworzyć galerię. L i R zmieniają postać, lewo i prawo obracają model, A przełącza między biegiem i staniem. B lub X zamyka galerię.

Gotowe dane są w assets. Po zmianie modeli uruchom `python3 tools/crew.py` (wymaga NumPy), a po zmianie tekstur `node tools/crew_uv.js`. Następnie przebuduj grę.

## Podwójne szyny i prędkościomierz w v6

Pary zaczynają się na 90, 798, 1075, 1495 i 2835 m. Różowa szyna jest wyższa. Każda ma trzy dodatkowe ananasy, które zbierzesz tylko podczas ślizgu po niej. Na pierwszej rampie trzymaj A i biegnij środkiem. Przy komunikacie B + RIGHT naciśnij B z prawym kierunkiem. Sam kierunek nie odczepia postaci. Jeśli druga szyna kończy się za blisko, podpowiedź znika i B wykonuje zwykły skok.

Prędkościomierz pokazuje 0–160 km/h z podziałką co 10 km/h i cyfrowym odczytem pod wskazówką.

## Otoczenie w v4

Na promenadzie i w marinie obracają się diabelskie młyny. Nad plażą wiszą kolorowe żagle. Pomost prowadzi przez dwa mosty z podwieszonymi linami. Nad trasą kursują wagoniki, w lagunie wyskakują delfiny, a przy klifach płyną kaskady. Kolorowe łuki wyznaczają wjazd i wyjazd z pętli. Przy starcie i mecie kibicują zwierzaki.

Siedem tekstur nawierzchni korzysta z osobnych palet po 16 kolorów. Dzięki temu dziewięć nowych ilustracji mieści się w tym samym banku pamięci tekstur.

## Sterowanie

| Klawisz | Działanie |
| --- | --- |
| A | Wybór zawodnika, zatwierdzenie i bieg. Po mecie otwiera ponownie wybór zawodnika. |
| Lewo / prawo | Ruch w poprzek trasy. Kamera prowadzi wzdłuż drogi. |
| Dół | Na lądzie trzymaj. W lagunie naciśnij raz, żeby włączyć ślizg bez A, i ponownie, żeby go wyłączyć. |
| B | Skok nad skrzyniami lub odbicie od szyny |
| B + lewo lub prawo | Przeskok na sąsiednią szynę w kierunku podanym na ekranie |
| X | Naciśnij raz, trzymając A. Boost zużywa cały pasek. |
| Y | Hamowanie |
| L i kierunek | Drift. Puść po dłuższym poślizgu, aby dostać przyspieszenie. |
| R w powietrzu | Trik z premią przy lądowaniu |
| Start | Pauza lub powrót do biegu |
| Select podczas odliczania lub biegu | Pokaż lub ukryj FPS i liczbę wielokątów |
| Select w pauzie | Powrót do ekranu startowego |

## Trasa

Na drodze stoi 75 drewnianych skrzyń. Omiń je lub przeskocz przyciskiem B. Uderzenie rozbija skrzynię, przerywa serię i na około pół sekundy ogranicza prędkość oraz blokuje boost. Po restarcie przeszkody wracają. Pierwsze skrzynie na 48 m zostawiają wolny środek. Po pierwszej szynie uważaj na przeszkody na 192 m.

Na trasie jest 28 niebieskich pól przyspieszenia, 15 pomarańczowych ramp, 9 złotych szyn i 5 różowych szyn. Na starcie trzymaj A i biegnij środkiem. Rampa na 76 m wybije Cię na pierwszą szynę. W locie możesz nacisnąć R. Lądowanie z góry uruchamia ślizg z iskrami i przyspieszeniem do 145 km/h. Szyna prowadzi przez zakręt do końca albo do wybicia przyciskiem B.

Trasa ma pagórki, łagodniejsze przejścia między stokami i dodatkową geometrię wybrzeża. Pierwsze 100 m ma teksturowaną nawierzchnię. Dalej, do około 220 m, silnik używa uproszczonych fragmentów drogi i mgły. W v5 trasa skręca w prawo przed pętlą i po niej, łącznie o około 92°. Górna część pętli biegnie pod innym kątem, dzięki czemu środki wjazdu i wyjazdu dzieli około 25 m. Kamera przechyla się wraz z zakrętem. Wyspy, skrzynie i brzegi mają geometrię 3D. Część dekoracji, w tym roślinność, łodzie i budynki, korzysta z płaskich tekstur.

Panorama 1024 × 256 przewija się w oknie 512 × 256. Oba krańce panoramy mają identyczne kolumny pikseli. Mapka na dolnym ekranie powstaje przy starcie gry z danych toru (source/map.h), więc pokazuje jego prawdziwy kształt i pozycje zawodników. Różowe punkty to skróty, żółte to bramki, a czerwony krąg to pętla.

| Dystans | Sekcja | Wskazówka |
| --- | --- | --- |
| 0–400 m | Resort Avenue | Wybieg z kurortu, pierwszy zakręt przy fontannie |
| 400–950 m | Coconut Beach | Trzymaj się lewej strony i skocz tuż przed różowym polem przy barze na 594 m |
| 950–1400 m | Palm Pier | Na 1060 m celuj w rampę po prawej i wyląduj na szynie |
| 1400–1850 m | Dolphin Lagoon | Naciśnij ↓ raz i skręcaj strzałkami ← i → |
| 1850–2350 m | Sunset Cliffs | Trzymaj lewą stronę i wbiegnij przez wodospad, wlot tunelu na 2112 m |
| 2350–2750 m | Paradise Loop | Rozpędź się na trzech polach, przebiegnij pętlę i wykonaj trik na wybiciu |
| 2750–3200 m | Marina Sprint | Wykorzystaj pozostałą energię na ostatniej prostej |

Trasa zawiera 165 zwykłych, 6 złotych i 3 kryształowe ananasy. Dziesięć kolejnych zwykłych daje dodatkowe 10% energii. Cztery bramki mierzą postęp. Dwa skróty prowadzą automatycznie po szybszym pasie. Kryształy dotyczą bieżącego wyścigu.

## Wyniki i testy v18

Gra zapisuje najlepszy czas i medal osobno dla każdej postaci. Widać je przy wyborze zawodnika. W katalogu głównym karty powstają naprzemiennie pliki zoom_beach_a.dat i zoom_beach_b.dat. BEST IN RAM ONLY oznacza, że rekord jest dostępny tylko do wyłączenia gry. Medal przy wczytaniu wynika z czasu według aktualnych progów. Stary medal w pliku nadal wchodzi do sumy kontrolnej. Przy pierwszym tworzeniu wirtualnej karty w teście v16 w melonDS DS zapis zniknął po restarcie mimo komunikatu NEW BEST SAVED. W drugim pełnym biegu na istniejącej karcie po restarcie wrócił czas 2:44,21 i brąz. Progi wynoszą 2:05 dla platyny, 2:14 dla złota, 2:25 dla srebra i 2:40 dla brązu. Czas równy progowi wystarcza do zdobycia medalu.

Symulacja mierzy całe przejazdy przy 60 krokach na sekundę. Dla każdej z czterech strategii sprawdza cztery warianty drogi. W próbie z boostem, ślizgiem i jednym driftem główna droga zajęła 2:22,65, sam skrót na plaży 2:20,60, sam tunel 2:20,03, oba razem 2:18,00. Przejazd w 2:18,00 oznacza srebro i trzecie miejsce. W osobnej symulacji bez ingerencji gracza rywale ukończyli trasę w 2:06,12, 2:11,88 i 2:20,08. Test wjeżdża na skróty za pomocą symulowanych naciśnięć kierunku i skoku.

W pętli 2470–2580 m warstwa BG3 korzysta z obrotu sprzętowego i przeciwnej połowy panoramy. Dwa rodzaje prostokątów w przestrzeni kamery zakrywają zawinięte niebo lub morze. Paski są podmieniane podczas pełnego zasłonięcia.

W v17 w melonDS DS w trybie DS porównano 27 ustawień kamery. Samo odrzucanie obiektów poza kadrem na 2500 m zmniejszyło liczbę czworokątów przesłanych przez funkcję pt z 472 do 208. Dopiero ograniczenie porównań bufora HUD do zmienianych obszarów podniosło FPS. W próbie z licznikiem i startem testowym przed pętlą odczyty na pętli wynosiły 59–60 FPS. Odczyty zależą od efektów i pozycji zawodników. Na DSi sprawdź te same miejsca, zwłaszcza spadki płynności, dźwięk i reakcję na puszczenie L. Po mecie uruchom grę ponownie i sprawdź rekord. Na molo nie dodano obiektów.

Dane trasy, przeszkód i progów są w source/paradise_beach.h, geometria w source/path.h. Układ dźwiękowy konsoli odtwarza trzy utwory ADPCM z pamięci programu. Łącznie zajmują 2,12 MiB. Motyw menu ma 32 sekundy i 120 BPM. Gra płynnie przechodzi między ekranem tytułowym, galerią i wyborem postaci bez ponownego uruchamiania muzyki. Po zatwierdzeniu zawodnika słychać trzy sygnały 880 Hz, a przy GO sygnał 1760 Hz i początek utworu trasy. Podczas biegu gra nie czyta karty. Poprzednia wersja używała maxmod, który co chwilę zerował kanały z odgłosami ananasów i skrzyń. Pauza wycisza utwór, ale go nie zatrzymuje. FINAL RUSH od 2560 m na Paradise Beach i od 3000 m na Corsair Run tymczasowo podnosi prędkość i tonację podkładu. Sound Test pozostaje do zrobienia.

## Budowanie

W środowisku BlocksDS 2.1.0 uruchom `make clean && make` z katalogu ZoomParadise/Beach. Paczka SD powstaje przez `make twilight` z Pythonem 3. Kod korzysta z nagłówków w ../Pinguini. Plik w repo zbudowano przez GCC ARM 14.2.1 i BlocksDS 2.1.0, dopełniono do 4 MiB. SHA-256 `d5b2b21c676815d99832acd017a02c7e5557eeaa41f759ce6923562f28f8f02b`.

Test symulacji na komputerze uruchom przez `cc -O2 -Isource tests/test.c -lm -o /tmp/beach-test && /tmp/beach-test`.
