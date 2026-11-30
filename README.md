# yagibrics – ręczne anteny yagi na 70 cm i 2 m z gamma match

Dwie wersje anteny na tym samym bomie i z tymi samymi drukowanymi uchwytami:

| Wersja | Pasmo | Elementy | Zysk (symulacja) | F/B |
|---|---|---|---|---|
| **70 cm** | 430–440 MHz | 6 | 12,3–12,6 dBi | ≈ 20 dB |
| **2 m** | 144–146 MHz | 3 | 8,4–8,7 dBi | ≈ 18 dB |

Wspólne dla obu: bom z profilu aluminiowego C 9,93 × 10 mm × 1000 mm, elementy z rurki aluminiowej Ø7,98 mm,
uchwyty elementów zatrzaskiwane na bom (druk 3D), rękojeść na tylny koniec bomu, gamma match z gniazdem BNC
przelotowym (z nakrętką). Tylne 60 mm bomu siedzi w rękojeści – antenę trzyma się za tylny koniec.
Elementy są izolowane, oś ~9 mm nad górną ścianką bomu – bez korekcji na bom.

Symulacje: własny solver MoM (`src/mom.py`), wolna przestrzeń, bez strat i bez ręki operatora.

## Wersja 70 cm – 6 elementów

| Element | Długość [mm] | Pozycja od tylnego końca bomu [mm] | Odstęp [mm] |
|---|---|---|---|
| R  | 336 | 75  | – |
| DE | 316 | 211 | 136 |
| D1 | 297 | 346 | 135 |
| D2 | 288 | 560 | 214 |
| D3 | 288 | 793 | 233 |
| D4 | 278 | 985 | 192 |

Materiał: 1803 mm rurki na elementy – z 2 × 1000 mm zostaje ~197 mm na pręt gamma.
Impedancja DE w środku ≈ 27+6j Ω przy 435 MHz.

**Gamma match 70 cm:**
- rozstaw osi pręt–DE: **22 mm**, pręt Ø8 mm ok. **160 mm**
- zwora ok. **118 mm** od punktu zasilania (śruby M3 w obudowie)
- kondensator szeregowy ok. **19 pF** – trymer 5–30 pF
- model (Healey): SWR ≤ 1,25 w 430–438 MHz, ~1,4 przy 440 MHz

## Wersja 2 m – 3 elementy

| Element | Długość [mm] | Pozycja od tylnego końca bomu [mm] | Odstęp [mm] |
|---|---|---|---|
| R  | 998 | 75  | – |
| DE | 962 | 531 | 456 |
| D1 | 903 | 893 | 362 |

Materiał: 3 rurki po 1000 mm (reflektor = cała rurka skrócona o 2 mm) + osobny odcinek ~250 mm na pręt gamma.
Długości elementów policzone z ograniczeniem do 1000 mm, żeby każdy mieścił się w jednej rurce bez łączenia.
Impedancja DE w środku ≈ 27−2j Ω przy 145 MHz.

**Gamma match 2 m:**
- rozstaw osi pręt–DE: **40 mm**, pręt Ø8 mm ok. **230 mm**
- zwora ok. **170 mm** od punktu zasilania (śruby M3 w obudowie)
- kondensator szeregowy ok. **77 pF** – kondensator stały 56 pF (C0G/NP0 lub mikowy, ≥ 100 V) równolegle z trymerem 5–30 pF
- model (Healey): SWR ≤ 1,3 w 144–146 MHz

Na 2 m dłoń operatora jest bliżej reflektora (w długościach fali) niż na 70 cm – stroić z anteną trzymaną tak jak w użyciu.

## Strojenie gamma (obie wersje)

Przesuwaj zworę aż R ≈ 50 Ω (dalej od środka → R rośnie), kondensatorem kasuj reaktancję, powtórz 2–3 razy.
Wartości z tabel to punkt startowy – model gamma jest uproszczony.

## Części do druku (`stl/`)

| Plik | 70 cm | 2 m | Opis |
|---|---|---|---|
| `uchwyt_elementu.stl` | 6 | 3 | zatrzask na profil C 10×10, kołyska z zatrzaskiem na rurkę Ø8, tunele na opaskę zaciskową, opcjonalny otwór M3 poprzeczny przez bom |
| `rekojesc.stl` | 1 | 1 | rękojeść na tylny koniec bomu: gniazdo 60 mm z zaciskiem 2 × M3×16 (bez wiercenia bomu), kanał Ø6,5 mm na kabel w osi, głowica z otworem na smycz; druk pionowo, głowicą do stołu |
| `gamma_pokrywka.stl` | 1 | 1 | pokrywka wnęki obudowy gamma (wcisk) |
| `gamma_obudowa_70cm.stl` | 1 | – | obudowa gamma, rozstaw 22 mm: kanały U na DE i pręt (blokowane śrubami M3 przez rurki, nakrętki w dnie), wnęka z otworem D pod BNC 3/8"-32 (Ø9,7 / ścięcie 8,9 mm) |
| `gamma_zwora_70cm.stl` | 1 | – | podpora zwory, rozstaw 22 mm; blaszka Al/Cu ~12×44 mm dociskana śrubą M3 |
| `gamma_obudowa_2m.stl` | – | 1 | jak wyżej, rozstaw 40 mm |
| `gamma_zwora_2m.stl` | – | 1 | podpora zwory, rozstaw 40 mm; blaszka ~12×62 mm |

Kabel (RG-58 lub cieńszy) prowadź od obudowy gamma wewnątrz profilu C do tyłu i dalej kanałem przez rękojeść.

Druk: PETG/ASA, warstwa 0,2 mm, 4 obrysy, 30–40 % wypełnienia, bez podpór
(uchwyt – zaczepami do stołu, obudowa i zwora – dnem do stołu, rękojeść – pionowo).

Drobne elementy: śruby M3 × 25–30 z nakrętkami (3 szt. + opcjonalnie po 1 na uchwyt), M3 × 16 z nakrętkami (2 szt. do rękojeści),
końcówki oczkowe M3, opaski zaciskowe 2,5–3,6 mm, gniazdo BNC panelowe z nakrętką,
trymer 5–30 pF (+ kondensator 56 pF dla wersji 2 m).

## Dokumentacja (`docs/`)

- `yagi70_rysunek.pdf`, `yagi2m_rysunek.pdf` – rysunek wymiarowy, wykresy symulacji, przekroje części, montaż i strojenie gamma, rękojeść
- `design_70cm.json`, `design_2m.json` – wymiary w formie danych

## Skrypty (`src/`)

Wymagają Pythona 3 z `numpy`, `scipy`, `scikit-image`, `matplotlib`.

- `parts.py` – parametryczny generator wszystkich części (luz pasowania: `BORE_D`, `SNAP_W`, `FIT_W`, `BNC_FLAT`); `python3 parts.py` zapisuje STL w bieżącym katalogu
- `sdf.py` – prosty CSG (funkcje odległości) + marching cubes → STL
- `mom.py` – solver metody momentów dla równoległych elementów
- `opt.py`, `opt2.py`, `opt3.py` – optymalizacja wersji 70 cm; `opt_2m.py`, `opt_2m_fix.py` – wersji 2 m
- `gamma.py` – model gamma match
- `drawing.py` – generuje oba rysunki PDF (`python3 drawing.py [70cm|2m]`)
- `sections.py`, `render.py` – przekroje / podglądy do kontroli

Zalecenie: najpierw wydrukuj jeden uchwyt i sprawdź pasowanie na bomie i rurce, w razie potrzeby popraw luzy w `parts.py`.
