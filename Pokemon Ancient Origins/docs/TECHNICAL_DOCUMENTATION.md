# Dokumentacja techniczna

## Baza

`rh-hideout/pokeemerald-expansion`, tag `expansion/1.18.0`. Czysta baza została skompilowana przez `make firered` przed dodaniem czegokolwiek. `apply.py` odmawia pracy na innym commicie, a każda zmiana w pliku bazy wymaga dokładnie jednego dopasowania, więc niezgodność przerywa pracę z komunikatem.

## Nowy gatunek

1. `data/species/<nazwa>.json` (wzór: `mossib.json`).
2. `assets/species/<nazwa>/`: `front.png` i `back.png` 64x64, `icon.png` 32x64 (2 klatki), `overworld.png` 192x32 (dół, góra, lewo po 2 klatki), `footprint.png` 16x16, `normal.pal`, `shiny.pal`, `cry.wav` (13379 Hz, 8 bit, mono). Do 16 kolorów, indeks 0 przezroczysty.
3. Wpis w wolnym numerze `data/pokedex/regional.json`.
4. Spotkanie w `data/encounters.json`.
5. `tools/build.sh`.

Paleta ikony jest dobierana automatycznie z sześciu palet bazy.

## Gatunki oficjalne

Statystyki, typy, zdolności, ruchy i ewolucje nie są kopiowane do projektu. Walidator czyta je z kodu bazy po przejściu przez preprocesor.

## Pradawne Formy

Numery 141-150 są zarezerwowane. Forma musi dostać własną stałą i własny plik w `data/species/`; wpisy oryginalnych gatunków zostają nietknięte. Projekty i grafiki dostarcza autor projektu.

## Znane ograniczenia

- Własne gatunki są na końcu sortowania Pokédexu po nazwie, wadze i wzroście.
- Sprite'y bitewne własnych gatunków mają jedną klatkę.
- W Rust Basin walka ma tło równinne z bazy.
- Mapa regionu, intro i sprite'y ludzi pochodzą z bazy.
- Ewolucja Mossib w Bryolith jest w danych, ale nie została rozegrana w teście.
- Sprawdzono tylko w mGBA, nie na konsoli.
