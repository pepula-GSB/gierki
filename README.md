# Gierki

Zbiór gier przeglądarkowych. Każda gra ma swój folder.

| Gra | Folder | Opis |
|---|---|---|
| Drogi Towarzyszu | [`drogi-towarzyszu/`](drogi-towarzyszu/) | Strategia infrastrukturalna na prawdziwej mapie Europy Środkowej od 1970 roku: budujesz drogi, koleje, obwodnice i autostrady, a gospodarka (huty, kopalnie, fabryki, rynki krajów) rusza tam, dokąd dojedzie transport. |
| Pokémon Ancient Origins | [`Pokemon Ancient Origins/`](Pokemon%20Ancient%20Origins/) | Fanowski ROM hack na GBA w prehistorycznym regionie: warstwa z własnymi gatunkami, mapami i narzędziami, bez ROM-u i plików bazy. |

## Drogi Towarzyszu na komputer (Windows)

W folderze [`launcher/`](launcher/) jest launcher gry w Electronie. Pobierzesz go z zakładki **Releases** → wydanie **launcher**:

- `DrogiTowarzyszu-Setup.exe` – instalator (skrót na pulpicie i w menu Start),
- `DrogiTowarzyszu-portable.exe` – wersja bez instalacji.

Launcher przy każdym starcie sprawdza w tym repozytorium najnowszą wersję `drogi-towarzyszu/index.html`, pobiera ją i uruchamia grę. Pokazuje też listę ostatnich zmian. Bez internetu uruchamia ostatnią pobraną wersję. Zapis gry zostaje na komputerze także po aktualizacjach.

Instalator buduje się automatycznie przez GitHub Actions (`.github/workflows/launcher.yml`) po każdej zmianie w folderze `launcher/`.
