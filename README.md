# yagibrics – Yagi 6 el. na 70 cm (435 MHz) z gamma match

Antena yagi z materiałów: 2 × rurka aluminiowa Ø7,98 mm × 1000 mm (elementy) oraz profil aluminiowy C 9,93 × 10 mm × 1000 mm (bom).
Elementy mocowane w zatrzaskiwanych na bom uchwytach drukowanych 3D, zasilanie przez gamma match z gniazdem BNC przelotowym (z nakrętką).

## Wymiary anteny

| Element | Długość [mm] | Pozycja od tylnego końca bomu [mm] | Odstęp [mm] |
|---|---|---|---|
| R  | 336 | 75  | – |
| DE | 316 | 211 | 136 |
| D1 | 297 | 346 | 135 |
| D2 | 288 | 560 | 214 |
| D3 | 288 | 793 | 233 |
| D4 | 278 | 985 | 192 |

Tylne 60 mm bomu siedzi w rękojeści – antenę trzyma się za tylny koniec.
Suma długości elementów: 1803 mm (z 2000 mm zostaje ~197 mm na pręt gamma, ok. 160 mm).
Elementy są izolowane, oś ~9 mm nad górną ścianką bomu – bez korekcji na bom.

Symulacja (własny solver MoM, wolna przestrzeń, bez strat, bez ręki operatora): zysk 12,3–12,6 dBi, F/B ≈ 20 dB w 430–440 MHz,
impedancja DE w środku ≈ 27+6j Ω przy 435 MHz.

## Gamma match

- pręt z tej samej rurki Ø8 mm, rozstaw osi pręt–DE: **22 mm**
- pręt ok. **160 mm**, zwora ok. **118 mm** od punktu zasilania (śruby M3 w obudowie) – położenie do strojenia
- kondensator szeregowy ok. **19 pF** – trymer 5–30 pF w obudowie
- model linii (Healey): SWR ≤ 1,25 w 430–438 MHz, ~1,4 przy 440 MHz – wartości startowe, stroić analizatorem

Strojenie: przesuwaj zworę aż R ≈ 50 Ω (dalej od środka → R rośnie), trymerem kasuj reaktancję, powtórz 2–3 razy.

## Części do druku (`stl/`)

| Plik | Ilość | Opis |
|---|---|---|
| `uchwyt_elementu_x6.stl` | 6 | zatrzask na profil C 10×10, kołyska z zatrzaskiem na rurkę Ø8, tunele na opaskę zaciskową, opcjonalny otwór M3 poprzeczny przez bom |
| `gamma_obudowa.stl` | 1 | kanały U na DE i pręt gamma (blokowane śrubami M3 przez rurki, nakrętki w dnie), wnęka z otworem D pod BNC 3/8"-32 (Ø9,7 / ścięcie 8,9 mm) |
| `gamma_pokrywka.stl` | 1 | pokrywka wnęki (wcisk) |
| `rekojesc.stl` | 1 | rękojeść na tylny koniec bomu: gniazdo 60 mm z zaciskiem 2 × M3×16 (bez wiercenia bomu), kanał Ø6,5 mm na kabel w osi, głowica z otworem na smycz; druk pionowo, głowicą do stołu |
| `gamma_zwora.stl` | 1 | podpora zwory, trzyma rozstaw 22 mm; blaszka Al/Cu ~12×44 mm dociskana śrubą M3 do obu rurek |

Kabel (RG-58 lub cieńszy) prowadź od obudowy gamma wewnątrz profilu C do tyłu i dalej kanałem przez rękojeść.

Druk: PETG/ASA, warstwa 0,2 mm, 4 obrysy, 30–40 % wypełnienia, bez podpór
(uchwyt – zaczepami do stołu, obudowa i zwora – dnem do stołu).

Drobne elementy: śruby M3 × 25–30 z nakrętkami (3 szt. + opcjonalnie 6 do uchwytów), M3 × 16 z nakrętkami (2 szt. do rękojeści), końcówki oczkowe M3, opaski zaciskowe 2,5–3,6 mm, trymer 5–30 pF, gniazdo BNC panelowe z nakrętką.

## Dokumentacja (`docs/`)

- `yagi70_rysunek.pdf` – rysunek wymiarowy, wykresy symulacji, przekroje części, schemat montażu i strojenia gamma
- `design.json` – wymiary w formie danych

## Skrypty (`src/`)

Wymagają Pythona 3 z `numpy`, `scipy`, `scikit-image`, `matplotlib`.

- `parts.py` – parametryczny generator części (luz pasowania: `BORE_D`, `SNAP_W`, `FIT_W`, `BNC_FLAT`); `python3 parts.py [rozstaw_gamma_mm]` zapisuje STL w bieżącym katalogu
- `sdf.py` – prosty CSG (funkcje odległości) + marching cubes → STL
- `mom.py` – solver metody momentów dla równoległych elementów
- `opt.py`, `opt2.py` – optymalizacja wymiarów anteny
- `gamma.py` – model gamma match
- `drawing.py` – generuje `docs/yagi70_rysunek.pdf`
- `sections.py`, `render.py` – przekroje / podglądy do kontroli

Zalecenie: najpierw wydrukuj jeden uchwyt i sprawdź pasowanie na bomie i rurce, w razie potrzeby popraw luzy w `parts.py`.
