# Pokémon Ancient Origins

Fanowski, niekomercyjny ROM hack w prehistorycznym regionie. To repozytorium zawiera **tylko warstwę projektu**: oryginalne gatunki, grafiki, mapy, skrypty i narzędzia. Nie ma tu ROM-u ani grafik i kodu bazy.

## Co działa (wersja 0.1.0)

- Nowa gra zaczyna się w Fern Hollow, starterem jest Mossib.
- Dwie połączone mapy z własnym tilesetem: Fern Hollow i Rust Basin.
- Trzy własne gatunki: Mossib, Bryolith, Tarbble (grafiki, odgłosy, ruchy, wpisy).
- Dzikie Scream Tail (Fern Hollow) i Sandy Shocks (Rust Basin).
- Leczenie, sklep, łapanie, zapis.
- Pokédex regionalny na 150 numerów z walidatorem: [docs/POKEDEX.md](docs/POKEDEX.md).

## Budowanie

Potrzebne: Linux lub WSL, `git`, `make`, `gcc`, `g++`, `libpng-dev`, `gcc-arm-none-eabi`, `libnewlib-arm-none-eabi`, Python 3 z `pillow` i `numpy`.

Bazę przygotowujesz samodzielnie: `pokeemerald-expansion` (rh-hideout) dokładnie w wersji `expansion/1.18.0`, commit `d3a888226782d146d30bc1749064e7447d63657b`.

```bash
tools/build.sh /sciezka/do/pokeemerald-expansion
```

Wynik: `pokefirered.gba` w folderze bazy. Skrypt można uruchamiać po każdej zmianie. Cofnięcie: `python3 tools/apply.py /sciezka --revert`.

## Test w emulatorze

```bash
sudo apt install libmgba-dev
gcc -O2 -o /tmp/gba tools/playtest/gba.c -lmgba
python3 tools/playtest/playtest.py /tmp/gba /sciezka/do/pokeemerald-expansion
```

## Struktura

| Folder | Zawartość |
|---|---|
| `data/species/` | jeden plik JSON na własny gatunek |
| `data/pokedex/regional.json` | 150 numerów regionalnych |
| `data/encounters.json` | dzikie spotkania |
| `maps/` | mapy w ASCII, wydarzenia i skrypty |
| `assets/` | własne sprite'y, odgłosy, tileset |
| `assets/overrides/<gatunek>/` | opcjonalnie: grafiki dostarczone przez autora projektu |
| `tools/` | nakładanie warstwy, walidator, generatory, test gry |
| `docs/` | dokumentacja |
