# Diagnostyka białych ekranów

Do sprawdzenia startu wystarczy dojść do menu. Pełna gra zapisuje rekord po ukończeniu trasy. Na fizycznej konsoli potwierdzono ekran START OK w trybie DS dla wcześniejszego ZPTEST. Test pełnej v17 na sprzęcie pozostaje do wykonania.

* ZPDSI.nds to pełna gra z nagłówkiem DS + DSi. Dolny ekran pokazuje ostatni rozpoczęty etap inicjalizacji. W osobnej kopii katalogu Beach wykonaj `patch -p1 < diagnostics/startup.patch`, potem `make clean && make`. Zachowaj katalog Pinguini obok Beach.
* ZPTEST.nds to niezależny test konsoli tekstowej i przycisku A. W osobnym projekcie BlocksDS ARM9 użyj probe.c jako jedynego źródła, arm7_minimal.elf jako ARM7 oraz opcji ndstool `-uc 0`. Komunikaty START OK i A OK są na dolnym ekranie. Górny pozostaje pusty.

Jeśli oba pliki zostają na białych ekranach, zanotuj wersję menu, miejsce uruchomienia (SD konsoli lub flashcart) i wynik próby z innym homebrew.
