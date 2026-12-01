# yagibrics – ręczne anteny yagi na 2 m, 70 cm i 23 cm z gamma match

Trzy wersje anteny na tym samym bomie i z tymi samymi drukowanymi uchwytami:

| Wersja | Pasmo | Elementy | Zysk (symulacja) | F/B |
|---|---|---|---|---|
| **70 cm** | 430–440 MHz | 6 | 12,3–12,6 dBi | ≈ 20 dB |
| **2 m** | 144–146 MHz | 3 | 8,4–8,7 dBi | ≈ 18 dB |
| **23 cm** | 1270–1300 MHz | 15 | 15,9–16,1 dBi | 18–22 dB |

Wspólne dla wszystkich: bom z profilu aluminiowego C 9,93 × 10 mm × 1000 mm, elementy z rurki aluminiowej Ø7,98 mm,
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

Szczegółowy montaż, schemat połączeń z gniazdem BNC i analiza doboru kondensatora (również wariant bez kondensatora): [docs/gamma_70cm_montaz.md](docs/gamma_70cm_montaz.md).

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

**Opcja: regulowany reflektor (stroiki ze śrub)**

Symulacja reflektora o różnej długości (pozostałe wymiary bez zmian):

| Reflektor | Zysk 145 MHz | F/B 144 / 145 / 146 MHz | Z DE przy 145 MHz |
|---|---|---|---|
| 985 mm | 8,54 dBi | 15,7 / 16,9 / 16,8 dB | 26−2j Ω |
| 998 mm (wymiar podstawowy) | 8,55 dBi | 18,5 / 18,8 / 17,6 dB | 27−2j Ω |
| 1010 mm | 8,52 dBi | 20,4 / 19,2 / 17,2 dB | 28−1j Ω |
| 1020 mm | 8,48 dBi | 20,7 / 18,7 / 16,4 dB | 29−1j Ω |

Wnioski:
- 998 mm to praktycznie optimum dla tych rozstawów – wydłużanie reflektora ponad 1 m **nie zwiększa zysku** (zmiany ±0,05 dB).
- Długość reflektora przesuwa w paśmie **maksimum F/B**: dłuższy → najlepsze tłumienie tyłu niżej (SSB/CW 144,0–144,4 MHz), krótszy → wyżej.
- Impedancja zmienia się tylko o 1–2 Ω, więc dostrojony gamma match pozostaje dobry.
- Wersja liczona bez limitu 1000 mm (R 1009 mm i inne rozstawy) dawała tylko ~0,1 dB więcej, ale gorszą impedancję (~20 Ω).

Sens stroików: kompensacja wpływu dłoni operatora, korekta niedokładnego cięcia, ustawienie F/B pod wybrany fragment pasma.

Wykonanie:
- reflektor uciąć na **970 mm**, w oba końce wkręcić po śrubie **M4** → regulacja ok. 980–1030 mm (start: 998 mm, po ~14 mm śruby z każdej strony)
- gwint w rurce: nitonakrętka M4 (otwór montażowy 6 mm – pasuje do wnętrza rurki Ø8 przy ściance ~1 mm; zmierzyć) lub wklejona tulejka z nakrętką
- śrubę zabezpieczyć nakrętką kontrującą
- stroić na maksimum tłumienia tyłu (słaby sygnał odbierany tyłem anteny), z anteną trzymaną jak w użyciu
- alternatywa: rozcięty koniec rurki + wsuwany pręt Ø6 + opaska zaciskowa

Na 70 cm stroiki nie są potrzebne – reflektor 336 mm ma zapas materiału.

Na 2 m dłoń operatora jest bliżej reflektora (w długościach fali) niż na 70 cm – stroić z anteną trzymaną tak jak w użyciu.

## Wersja 23 cm – 15 elementów

| Element | Długość [mm] | Pozycja od tylnego końca bomu [mm] | Odstęp [mm] |
|---|---|---|---|
| R   | 112  | 75    | – |
| DE  | 103  | 105   | 30 |
| D1  | 94,5 | 128,5 | 23,5 |
| D2  | 91   | 166   | 37,5 |
| D3  | 89   | 211   | 45 |
| D4  | 87,5 | 263,5 | 52,5 |
| D5  | 86,5 | 322   | 58,5 |
| D6  | 85,5 | 384,5 | 62,5 |
| D7  | 84,5 | 450,5 | 66 |
| D8  | 84   | 519,5 | 69 |
| D9  | 83,5 | 592   | 72,5 |
| D10 | 83   | 667   | 75 |
| D11 | 82,5 | 745,5 | 78,5 |
| D12 | 82   | 826,5 | 81 |
| D13 | 81,5 | 908   | 81,5 |

Materiał: 1330 mm rurki – mieści się w 2 × 1000 mm razem z prętem gamma.
Na 23 cm wymiary trzeba trzymać z dokładnością **±0,5 mm** (długości i pozycje).
Impedancja DE w środku ≈ 28−8j Ω przy 1296 MHz. Listki boczne ok. −13,5 dB.

Rurka Ø8 mm jest na 1,3 GHz elektrycznie gruba (λ/29) – wymiary są policzone dla tej średnicy, nie wolno ich
przenosić na cieńsze elementy. Wpływ metalowego bomu (elementy izolowane ~9 mm nad nim) nie był modelowany –
przy tej częstotliwości może przesunąć antenę o kilka MHz, warto sprawdzić pomiarem.

**Uchwyt DE z gamma match 23 cm:** elementy stoją gęsto, a punkt zasilania musi być blisko środka elementu,
dlatego obudowa gamma jest jednocześnie uchwytem elementu zasilanego (`gamma_uchwyt_DE_23cm.stl`).
Zatrzaskuje się na bom jak zwykły uchwyt; pręt gamma po stronie reflektora. Wnęka z BNC jest obok bomu,
otwarta od czoła i zamykana pokrywką `gamma_pokrywka_23cm.stl`. DE i pręt są przykręcone śrubami M3 z góry,
nakrętki i końcówki oczkowe są wewnątrz wnęki.

**Gamma match 23 cm:**
- rozstaw osi pręt–DE: **12 mm**, pręt Ø8 mm ok. **37 mm** (od 8,5 mm od osi bomu)
- zwora ok. **22 mm** od śrub M3 (≈ 34 mm od osi bomu)
- zwora metalowa, nie drukowana: płytka Al/mosiądz ok. 24 × 12 × 5 mm z dwoma otworami Ø8,0 mm w rozstawie 12 mm
  i dwiema śrubami M3 bez łba dociskającymi rurki; nasuwana od końców DE i pręta
- kondensator szeregowy ok. **5 pF** – trymer 0,5–6 pF (np. tłoczkowy lub foliowy), połączenia jak najkrótsze
- model (Healey): SWR 1,0 przy 1296 MHz, ≤ 1,5 w 1270–1300 MHz – gamma na 23 cm jest wąskopasmowe
- BNC działa na 23 cm; przy większej mocy lepsze gniazdo N

## Strojenie gamma (wszystkie wersje)

Przesuwaj zworę aż R ≈ 50 Ω (dalej od środka → R rośnie), kondensatorem kasuj reaktancję, powtórz 2–3 razy.
Wartości z tabel to punkt startowy – model gamma jest uproszczony.

## Części do druku (`stl/`)

| Plik | 70 cm | 2 m | 23 cm | Opis |
|---|---|---|---|---|
| `uchwyt_elementu.stl` | 6 | 3 | 14 | zatrzask na profil C 10×10, kołyska z zatrzaskiem na rurkę Ø8, tunele na opaskę zaciskową, opcjonalny otwór M3 poprzeczny przez bom |
| `rekojesc.stl` | 1 | 1 | 1 | rękojeść na tylny koniec bomu: gniazdo 60 mm z zaciskiem 2 × M3×16 (bez wiercenia bomu), kanał Ø6,5 mm na kabel w osi, głowica z otworem na smycz; druk pionowo, głowicą do stołu |
| `gamma_pokrywka.stl` | 1 | 1 | – | pokrywka wnęki obudowy gamma (wcisk) |
| `gamma_obudowa_70cm.stl` | 1 | – | – | obudowa gamma, rozstaw 22 mm: kanały U na DE i pręt (blokowane śrubami M3 przez rurki, nakrętki w dnie), wnęka z otworem D pod BNC 3/8"-32 (Ø9,7 / ścięcie 8,9 mm) |
| `gamma_zwora_70cm.stl` | 1 | – | – | podpora zwory, rozstaw 22 mm; blaszka Al/Cu ~12×44 mm dociskana śrubą M3 |
| `gamma_obudowa_2m.stl` | – | 1 | – | jak wyżej, rozstaw 40 mm |
| `gamma_zwora_2m.stl` | – | 1 | – | podpora zwory, rozstaw 40 mm; blaszka ~12×62 mm |
| `gamma_uchwyt_DE_23cm.stl` | – | – | 1 | uchwyt elementu zasilanego połączony z obudową gamma (rozstaw 12 mm), wnęka z BNC obok bomu |
| `gamma_pokrywka_23cm.stl` | – | – | 1 | pokrywka czoła wnęki (wcisk) |

Kabel (RG-58 lub cieńszy) prowadź od obudowy gamma wewnątrz profilu C do tyłu i dalej kanałem przez rękojeść.

Druk: PETG/ASA, warstwa 0,2 mm, 4 obrysy, 30–40 % wypełnienia, bez podpór
(uchwyt – zaczepami do stołu, obudowa i zwora – dnem do stołu, rękojeść – pionowo).

Drobne elementy: śruby M3 × 25–30 z nakrętkami (3 szt. + opcjonalnie po 1 na uchwyt), M3 × 16 z nakrętkami (2 szt. do rękojeści),
końcówki oczkowe M3, opaski zaciskowe 2,5–3,6 mm, gniazdo BNC panelowe z nakrętką,
trymer 5–30 pF (+ kondensator 56 pF dla wersji 2 m) lub 0,5–6 pF dla 23 cm.

## Dokumentacja (`docs/`)

- `yagi70_rysunek.pdf`, `yagi2m_rysunek.pdf`, `yagi23_rysunek.pdf` – rysunek wymiarowy, wykresy symulacji, przekroje części, montaż i strojenie gamma, rękojeść
- `gamma_70cm_montaz.md` (+ `img/`) – rysunek montażowy i schemat gamma 70 cm, dobór kondensatora
- `design_70cm.json`, `design_2m.json`, `design_23cm.json` – wymiary w formie danych

## Skrypty (`src/`)

Wymagają Pythona 3 z `numpy`, `scipy`, `scikit-image`, `matplotlib`.

- `parts.py` – parametryczny generator wszystkich części (luz pasowania: `BORE_D`, `SNAP_W`, `FIT_W`, `BNC_FLAT`); `python3 parts.py` zapisuje STL w bieżącym katalogu
- `sdf.py` – prosty CSG (funkcje odległości) + marching cubes → STL
- `mom.py` – solver metody momentów dla równoległych elementów
- `opt.py`, `opt2.py`, `opt3.py` – optymalizacja wersji 70 cm; `opt_2m.py`, `opt_2m_fix.py` – wersji 2 m; `opt_23cm.py` – wersji 23 cm
- `gamma.py` – model gamma match
- `drawing.py` – generuje rysunki PDF (`python3 drawing.py [70cm|2m|23cm]`)
- `sections.py`, `render.py` – przekroje / podglądy do kontroli

Zalecenie: najpierw wydrukuj jeden uchwyt i sprawdź pasowanie na bomie i rurce, w razie potrzeby popraw luzy w `parts.py`.
