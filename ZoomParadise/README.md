# Zoom Paradise

**[World 1 · Paradise Beach i Corsair Run](Beach/README.md)** — [grywalny ROM Nintendo DS](Beach/ParadiseBeach.nds)

[Lista zmian](CHANGELOG.md)

## Pinguini · podgląd modeli

[Demo Nintendo DS](Viewer/Pinguini.nds) · [Model 300](Pinguini/Pinguini300.glb) · [Model 500](Pinguini/Pinguini500.glb) · [Dane i kod](Pinguini/README.md)

Wczytaj Pinguini.nds w melonDS DS. Ten test wyświetla postać bez trasy. Po lewej widać 300 trójkątów, po prawej 500. Oba warianty mają identyczny kąt kamery i wspólny zegar animacji.

![Widok z emulatora](Viewer/melonDS.png)

| Przycisk | Funkcja |
|---|---|
| A | Bieg lub spoczynek |
| B | Para, 300, 500 |
| R | Przód lub tył |
| L | Automatyczny obrót |
| Krzyżak | Obrót i pochylenie |

Do ponownego zbudowania dema uruchom `make` w katalogu Viewer ze skonfigurowanym BlocksDS 2.1.0. Plik w repozytorium zbudowano bezpośrednio przez GCC ARM i ndstool, z dopełnieniem ROM-u do 256 KiB. SHA-256 testowanego ROM-u to `1316689e4ad384dc7a58a08932c6d17b947c50c45c4b797e20e479b7b0602dae`.

## Obowiązkowe funkcje gry

### Muzyka

- [ ] **FINAL RUSH** — na każdej trasie po pokonaniu 80% dystansu muzyka płynnie przechodzi w bardziej energetyczną wersję utworu. Gra ona aż do mety.
- [ ] **Sound Test** — po odblokowaniu tej opcji w menu gracz może wybrać i odsłuchać każdy utwór z gry. Podczas odtwarzania na ekranie obraca się płyta CD w stylistyce Y2K.

