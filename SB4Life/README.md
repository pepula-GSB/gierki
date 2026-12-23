# SB4Life

Gra fabularna w stylu GTA, osadzona w Bielsku-Białej. SB to skrót od Starego Bielska. Silnik: Unreal Engine 5.9, projekt na Blueprintach.

## Co jest w folderze

| Folder | Zawartość |
|---|---|
| `Import_mapa/` | Paczka do wgrania do Unreala. Wersja z SB4Life_Import_mapa_v58.zip: mapa, budynki, drogi, płoty, bramy, drzewa, auta Bastillo i Pepulot, HUD, wspinanie, podnoszenie i rzucanie przedmiotów. Instrukcja jest w `CZYTAJ.txt`. |
| `Import_postacie/` | Postacie: gracze (`Gracz_*.glb`, z animacjami wspinania i rzutu) i NPC (`SB4Life_*.glb`, z animacjami stania, siedzenia na rampie i wstawania). Są tu też skrypty `sb4life_gracz.py` i `sb4life_postacie.py`. |
| `podglad_3d/` | Podgląd mapy 3D w przeglądarce. Otwórz `index.html`. |
| `logo_marek/` | Logo przeinaczonych marek: auta, sklepy, stacja i piwa. |
| `wideo/` | Wideo podglądowe nagrane poza Unrealem. |
| `zrodla/` | Generatory, z których powstały pliki powyżej. |

Podfoldery `zrodla/`:

- `mapa/`: budynki, teren, drogi, grafy Blueprintów (`graf.py`) i ewidencja budynków.
- `auta/`: generator aut (`model.py`).
- `postacie/`: generatory postaci.
- `wspinanie/`, `rzut/`, `wstawanie/`: animacje.
- `symulator/`: test grafów Blueprintów poza Unrealem.
- `logo/`: generator logo marek.
- `filmy/`: skrypty do wideo podglądowych.

## Wgrywanie do Unreala

1. Skopiuj zawartość `Import_mapa/` do `E:\Users\Tymoteusz\Documents\Unreal Projects\SB4Life\Import_mapa`.
2. Skopiuj zawartość `Import_postacie/` w to samo miejsce.
3. W Unrealu uruchom skrypty w kolejności podanej w `Import_mapa/CZYTAJ.txt`.
4. Wklej grafy `*_graf.txt` w Event Graph odpowiednich Blueprintów, potem Compile i Save.

## Uwaga

Fabułę gry pisze autor. Pliki w tym folderze to mapa, modele i mechanika.
