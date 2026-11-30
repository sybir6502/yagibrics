# yagibrics – Yagi 6 el. na 70 cm (435 MHz) z gamma match

Antena yagi z materiałów: 2 × rurka aluminiowa Ø7,98 mm × 1000 mm (elementy) oraz profil aluminiowy C 9,93 × 10 mm × 1000 mm (bom).
Elementy mocowane w zatrzaskiwanych na bom uchwytach drukowanych 3D, zasilanie przez gamma match z gniazdem BNC przelotowym (z nakrętką).

## Wymiary anteny

| Element | Długość [mm] | Pozycja od tylnego końca bomu [mm] | Odstęp [mm] |
|---|---|---|---|
| R  | 337 | 20  | – |
| DE | 317 | 158 | 138 |
| D1 | 297 | 294 | 136 |
| D2 | 287 | 508 | 214 |
| D3 | 287 | 751 | 243 |
| D4 | 278 | 947 | 196 |

Suma długości elementów: 1803 mm (z 2000 mm zostaje ~197 mm na pręt gamma, ok. 130 mm).
Elementy są izolowane, oś ~9 mm nad górną ścianką bomu – bez korekcji na bom.

Symulacja (własny solver MoM, wolna przestrzeń, bez strat): zysk 12,3–12,7 dBi, F/B ≈ 20 dB w 430–440 MHz,
impedancja DE w środku ≈ 29+7j Ω przy 435 MHz.

## Gamma match

- pręt z tej samej rurki Ø8 mm, rozstaw osi pręt–DE: **22 mm**
- zwora ok. **97 mm** od punktu zasilania (śruby M3 w obudowie) – położenie do strojenia
- kondensator szeregowy ok. **15 pF** – trymer 3–20 pF w obudowie
- model linii (Healey): SWR ≤ 1,2 w 430–438 MHz, ~1,5 przy 440 MHz – wartości startowe, stroić analizatorem

Strojenie: przesuwaj zworę aż R ≈ 50 Ω (dalej od środka → R rośnie), trymerem kasuj reaktancję, powtórz 2–3 razy.

## Części do druku (`stl/`)

| Plik | Ilość | Opis |
|---|---|---|
| `uchwyt_elementu_x6.stl` | 6 | zatrzask na profil C 10×10, kołyska z zatrzaskiem na rurkę Ø8, tunele na opaskę zaciskową, opcjonalny otwór M3 poprzeczny przez bom |
| `gamma_obudowa.stl` | 1 | kanały U na DE i pręt gamma (blokowane śrubami M3 przez rurki, nakrętki w dnie), wnęka z otworem D pod BNC 3/8"-32 (Ø9,7 / ścięcie 8,9 mm) |
| `gamma_pokrywka.stl` | 1 | pokrywka wnęki (wcisk) |
| `gamma_zwora.stl` | 1 | podpora zwory, trzyma rozstaw 22 mm; blaszka Al/Cu ~12×44 mm dociskana śrubą M3 do obu rurek |

Druk: PETG/ASA, warstwa 0,2 mm, 4 obrysy, 30–40 % wypełnienia, bez podpór
(uchwyt – zaczepami do stołu, obudowa i zwora – dnem do stołu).

Drobne elementy: śruby M3 × 25–30 z nakrętkami (3 szt. + opcjonalnie 6 do uchwytów), końcówki oczkowe M3, opaski zaciskowe 2,5–3,6 mm, trymer 3–20 pF, gniazdo BNC panelowe z nakrętką.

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
