# Zoom Paradise / Pinguini 01

Oba GLB zawierają teksturę, siedem obiektów z lokalnymi osiami obrotu oraz pętlę Run (0,4 s). W Blenderze użyj importu glTF 2.0. Kierunek biegu +Z, góra +Y, punkt bazowy między butami na ziemi. Wysokość w spoczynku około 1,85 jednostki. Animacja porusza sztywnymi częściami w miejscu. Ruch po trasie i obrót całej postaci należą do silnika.

| Wariant | Trójkąty | Wierzchołki z UV | Dane geometrii i części | Klatki |
|---|---:|---:|---:|---:|
| 300 | 300 | 255 | 4420 B | 504 B |
| 500 | 500 | 375 | 6820 B | 504 B |

## Integracja próbna z libnds

Użyj pinguini.h, ping_light.h i ping_data.h w jednej jednostce kompilacji ARM9. Test.c zostaw poza źródłami gry. Dane C są niezależne od GLB. Obie siatki korzystają z jednej tekstury GL_RGB16 256 × 256 (32 KiB + 32 B palety RGB555). Współrzędne pozycji mają 12 bitów ułamkowych, UV zapisano w jednostkach atlasu 128 z czterema bitami ułamkowymi. Renderer mnoży je przez dwa dla tekstury 256 × 256. Tekstura zawiera również kolory dla piór, dzioba i płetw.

Po inicjalizacji 3D i przypisaniu banków VRAM do tekstur i palet ustaw macierz tekstury na jednostkową, włącz GL_TEXTURE_2D i wywołaj raz pinguiniLoad(). Zachowaj zwrócony identyfikator. Przed rysowaniem ustaw macierz modelu i widoku, kamerę, nieprzezroczyste wielokąty bez świateł oraz tryb modulacji. Pierwszą próbę wykonaj z POLY_CULL_NONE.

```c
// tex = pinguiniLoad() podczas wczytywania
glMatrixMode(GL_MODELVIEW);
glPolyFmt(POLY_ALPHA(31) | POLY_CULL_NONE);
pinguiniDraw(tex, 1, (int)(ticks60 / 2 % 12));
```

Drugi argument 1 oznacza 500 trójkątów, 0 oznacza 300. Trzeci argument to numer klatki lub -1 dla pozy spoczynkowej. Przy zmianie poziomu szczegółów zachowaj numer klatki. Funkcja zmienia aktywną teksturę i kolor. Po zakończeniu użytkowania zwolnij teksturę przez glDeleteTextures(1, &tex).

## Zakres weryfikacji

Zaimportowano obie siatki do Blendera 4.3.2. Test danych na komputerze uruchom poleceniem `cc test.c -o check && ./check`. Sprawdza indeksy, liczbę trójkątów i zakresy UV. Adapter skompilowano z BlocksDS 2.1.0 i GCC ARM 14.2.1. W melonDS DS 1.4.0 działają oba modele, bieg i obrót. Cieniowanie jest zapisane w ping_light.h, po jednym bajcie na trójkąt. Starszy DeSmuME 0.9.12 w testach miał problemy ze startem lub zatrzymywał obraz. Nie testowano na sprzęcie ani w scenie wyścigu.

Dokumentacja API [libnds videoGL.h](https://blocksds.skylyrac.net/libnds/videoGL_8h.html).
