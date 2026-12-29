# Diagnostyka białych ekranów

Testy nie wymagają zmiany plików menu ani zapisu na karcie. Sprawdzone w melonDS DS w trybie DS. Test na konsoli pozostaje do wykonania.

* ZPDSI.nds to pełna gra z nagłówkiem DS + DSi. Dolny ekran pokazuje ostatni rozpoczęty etap inicjalizacji. W osobnej kopii katalogu Beach wykonaj `patch -p1 < diagnostics/startup.patch`, potem `make clean && make`. Zachowaj katalog Pinguini obok Beach.
* ZPTEST.nds to niezależny test konsoli tekstowej i przycisku A. W osobnym projekcie BlocksDS ARM9 użyj probe.c jako jedynego źródła, arm7_minimal.elf jako ARM7 oraz opcji ndstool `-uc 0`. Komunikaty START OK i A OK są na dolnym ekranie. Górny pozostaje pusty.

Jeśli oba pliki zostają na białych ekranach, zanotuj wersję menu, miejsce uruchomienia (SD konsoli lub flashcart) i wynik próby z innym homebrew.
