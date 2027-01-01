# Changelog · Zoom Paradise

Najnowsza wersja jest na górze. Wersje do v25 dotyczą Paradise Beach (World 1 · T1).

## v30 · 2027-01-01

- Nowy utwór „Broadside Blitz” na Corsair Run (170 BPM, 48 taktów). Gra uruchamia go na GO. Menu i Paradise Beach zachowują swoje utwory.
- Pełny przejazd T2 w melonDS DS z automatycznym sterowaniem Pinguinim. Wersja v30 wymaga jeszcze testu na konsoli.

## v29 · 2027-01-01

- Corsair Run zachowuje melodię z v28. Nowa aranżacja trance i eurodance przyspiesza do 170 BPM. Syntezator dubluje melodię oktawę niżej, a od startu słychać elektroniczną stopę, pulsujący bas i szesnastkowe arpeggia.
- Pętla ma 48 taktów (67,76 s), a ścieżka w ROM-ie zajmuje 747 108 bajtów. W menu i na Paradise Beach muzyka pozostała bez zmian.

## v28 · 2027-01-01

- Corsair Run dostało nową aranżację z gwizdkiem, skrzypcami i krótkimi odpowiedziami smyczków. Stopa gra na każdą ćwierćnutę, a bas akcentuje słabe części taktu.
- Pętla trwa 72 sekundy (48 taktów, 160 BPM). Wersja na DS zajmuje 793 804 bajty. Muzyka menu i Paradise Beach pozostała bez zmian.

## v27 · 2027-01-01

- Corsair Run ma własny piracki podkład w stylu mákina. Pętla ma 48 taktów przy 165 BPM (69,82 s). Muzyka startuje na GO i przyspiesza na ostatnich 200 m. Menu i Paradise Beach zachowują swoje utwory.
- Nowy utwór zajmuje 769 748 bajtów w formacie IMA ADPCM mono 22 050 Hz. W melonDS DS sprawdzono start T2 i porównano nagranie z nowym podkładem. Wersja v27 wymaga jeszcze testu na konsoli.

## v26 · 2027-01-01

- Dodano drugą trasę World 1, Corsair Run. Na ekranie tytułowym wybierz trasę strzałkami lub L/R. A otwiera wybór postaci. Każda trasa ma własną minimapę i rekordy.
- Nowy przebieg 3200 m obejmuje pokład z masztami i żaglami, zakręty, spiralę 450° na wysokość 18 m, skok do Shark Bay, wyspę i powrót na pokład. Trasa ma własne rampy, szyny, skrzynie i pola przyspieszeń.
- 19 dział celuje w tor gracza. Cel zaznaczony na deskach można ominąć lub przeskoczyć. Trafienie zatrzymuje gracza na 36 kroków symulacji i przerywa boost.
- Testy obejmują pełne przejazdy T1 i T2, ostrzał, uniki, spiralę i lądowanie. W melonDS DS sprawdzono wybór, start, trafienie i odcinek spirali. Test sprzętowy v26 pozostaje do wykonania.

## v25 · 2027-01-01

- W Dolphin Lagoon jedno naciśnięcie ↓ włącza ślizg, a kolejne go wyłącza. Można go włączyć już w locie z molo. Po skoku lub zjeździe z szyny ślizg wraca przy lądowaniu.
- Dolny ekran pokazuje TAP DOWN lub SURF ON. Wyjazd z laguny i restart zerują wybór. Na lądzie nadal trzeba trzymać ↓.
- Sprawdzono krótki nacisk w locie w melonDS DS. Testy obejmują skręcanie bez trzymania ↓, skok, ponowne naciśnięcie, opuszczenie laguny i restart.

## v24 · 2027-01-01

- Ostatnie 80 m Palm Pier łagodnie unosi pomost. Na 1400 m jego krawędź jest 3 m nad Dolphin Lagoon. Woda i dalszy profil trasy pozostały na poprzedniej wysokości.
- Gracz i rywale automatycznie wybijają się z końca pomostu. Wcześniejszy skok zachowuje prędkość pionową. Po lądowaniu spod postaci rozpryskuje się woda.
- Kamera pochyla się przed krawędzią i podąża za lotem. W melonDS DS sprawdzono skok z rozbiegu i na booście w kopii startującej przy końcu molo. Testy symulacji obejmują również wcześniejszy skok, rywali i restart.

## v23 · 2027-01-01

- Gracz i rywale mogą przewrócić doganianego zawodnika na aktywnym booście. Trafiony robi fikołka, wypada na bok i zwalnia. Po trafieniu ma 1,4 s ochrony przed kolejnym uderzeniem.
- Turkusowo-białe smugi pokazują aktywny boost obu stron. Trafieniu towarzyszą gwiazdki, dźwięk i komunikat BOOST HIT! lub WIPEOUT!
- Kontakt uwzględnia odległość wzdłuż trasy, odstęp w bok, wysokość i kierunek doganiania. Dwa aktywne boosty, jazda na szynie i osobne drogi wykluczają przewrócenie.
- Dodano testy zderzeń, odporności, powrotu do biegu i restartu.

## v22.1 · 2027-01-01

- Nowy portret Kango na ekranie wyboru i w klasyfikacji wyścigu. Zbliżenie twarzy, cieniowanie i odblaski na goglach pasują do portretów pozostałej czwórki.

## v22 · 2027-01-01

- Kango jest piątą grywalną postacią. Ma własny portret, dwa poziomy szczegółowości modelu, bieg susami i skoki po wodzie. Parametry ruchu pozostają wspólne.
- Na ekranie wyboru widać pięć portretów. W wyścigu startują gracz i trzej zawodnicy oznaczeni AI. Kango może być także rywalem.
- Format zapisu v2 dodaje rekord i medal Kango. Gra nadal czyta oba pliki w formacie v1.
- Tekstura wodospadu ma 64 × 32 piksele. Zwalnia to 1 KiB w banku A na tekstury zawodników.
- W melonDS DS sprawdzono wybór, podgląd ruchu na wodzie i start z Kango jako graczem i rywalem. Testy na komputerze obejmują skład wyścigu i migrację rekordów. Wersja czeka na test sprzętowy.

## v21 · 2026-12-31

- Ekran tytułowy, galeria i wybór zawodnika mają wspólną, 32-sekundową pętlę muzyczną. Przejście między nimi nie przerywa utworu.
- Zmiana zawodnika, podgląd animacji, potwierdzenie i cofnięcie mają różne dźwięki. Słychać też włączenie i wyłączenie pauzy.
- Po zatwierdzeniu zawodnika muzyka menu cichnie. Trzy krótkie sygnały towarzyszą odliczaniu 3–2–1. Dłuższy, wyższy sygnał i muzyka trasy zaczynają się przy GO.
- Oba utwory i efekty korzystają ze sprzętowych kanałów DS. Zachowano mapę i scenerię z v20.
- W melonDS w trybie DS sprawdzono zapętlenie menu, zmianę postaci, odliczanie, start, pauzę, powrót do menu i kolejny start. Test na fizycznym DSi pozostaje do wykonania.

## v20 · 2026-12-29

- Mapka na dolnym ekranie odpowiada prawdziwemu torowi. Gra rysuje ją z danych trasy, więc kolejne trasy dostaną własną bez rysowania.
- Na mapce widać skróty, bramki, pętlę, start i metę. Znaczniki rywali są mniejsze, żeby się nie zlewały.
- Klif na końcu laguny ma front i jest pełną skałą. Wcześniej z przodu było widać tylko cienką ściankę.
- Wejście do skrótu na klifach jest ukryte za wodospadem, przez który się wbiega. Tunel ma skalne ściany i sufit.
- Drugi wodospad spada z klifu do laguny. Oba mają płynącą wodę i pianę, a płaskie niebieskie pasy zniknęły.
- Bok drogi nad morzem jest skałą, a nie szarą płaszczyzną.

## v19 · 2026-12-29

**Naprawiono**
- Ananasy i skrzynie znowu słychać. Od v16 biblioteka maxmod ucinała efekty zaraz po starcie dźwięku.

**Zmieniono**
- Muzykę i efekty odtwarza sprzętowo sama konsola, bez maxmod.
- Muzyka jest wbudowana w program (1,1 MB RAM-u), więc podczas biegu gra nie czyta karty.
- Pauza wycisza utwór, zamiast go zatrzymywać.

**Do sprawdzenia na DSi:** dźwięk do mety, zapis rekordu po wyłączeniu konsoli, FPS.

## v18 · 2026-12-29

- Rywale driftują na łukach według tych samych zasad co gracz i są wyraźnie szybsi.
- Nowe progi medali: platyna 2:05, złoto 2:14, srebro 2:25, brąz 2:40.
- Znany błąd: brak efektów dźwiękowych na DSi. Bez profilu `.ini` milknie też muzyka. Efekty naprawiono w v19.

## v17 · 2026-12-29

- Tło obraca się razem z graczem na pętli.
- W trakcie driftu można puścić strzałkę i kontrować. Wcześniej kasowało to punkty.
- Medal jest liczony z czasu przy wczytaniu, więc zmiana progów nie kasuje rekordów.
- Ukrywanie obiektów poza kadrem i lżejszy HUD. W emulatorze z ok. 36 FPS zrobiło się 48–60.

## v16 · 2026-12-29

- Nowy drift: działa tylko na zakrętach, zależy od prędkości wejścia, a zebrane punkty dają wystrzał. Zderzenie kasuje punkty.
- Skróty są szybsze od głównej drogi o ok. 2–3 s każdy.
- Zapis najlepszego czasu i medalu osobno dla każdej postaci.
- Licznik FPS i wielokątów pod Select.
- Dane trasy w osobnym pliku, muzyka czytana z karty.

## v15 · 2026-12-29

- Paczka na kartę SD z profilem TWiLight Menu++.
- ROM z nagłówkiem DS + DSi.

## v14 · 2026-12-29

- Wybór jednej z czterech grywalnych postaci dotykiem lub przyciskami, z podglądem 3D.

## v12–v13 · 2026-12-29

- Animacje w Dolphin Lagoon: Chimps surfuje na desce, Cooleon biegnie po wodzie, a Squirry płynie na ogonie.

## v9–v11 · 2026-12-29

- Nowe sterowanie: A biegnie, jedno naciśnięcie X odpala boost, dół to ślizg, a Y hamuje.
- Boost wstrzymuje się na szynach i wraca po zeskoku.
- Pasek naładowania driftu.

## v7–v8 · 2026-12-29

- Modele 3D i animacje Cooleona, Squirry i Chimpsa oraz galeria postaci.
- Rywale korzystają z ramp, szyn i pól przyspieszenia oraz omijają skrzynie.

## v5–v6 · 2026-12-29

- Wjazd i wyjazd z pętli nie nachodzą na siebie, a trasa skręca przed nią i za nią.
- Pięć par szyn z przeskokiem między nimi i analogowy prędkościomierz.
- 6.1: szyna nie zasłania już zawodnika, który pod nią biegnie.

## v4 · 2026-12-29

- Diabelskie młyny, kolejka linowa, mosty, delfiny, wodospady i publiczność.

## v3 · 2026-12-29

- 75 skrzyń do rozbicia, większy zasięg widzenia i zabudowane wybrzeże.
- Osobny test startu dla DS i DSi.

## v2 · 2026-12-29

- Panorama bez szwu, rampy i szyny z iskrami.

## v1 · 2026-12-29

- Pierwsza grywalna wersja: trasa 3200 m, boosty z ananasów, trzej rywale i zapętlona muzyka.
- Wcześniej powstały modele Pinguiniego (300 i 500 trójkątów) i demo do ich podglądu.
