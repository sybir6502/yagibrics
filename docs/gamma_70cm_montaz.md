# Gamma match 70 cm – montaż, połączenia i dobór kondensatora

## Widok z góry

![Gamma match 70 cm – widok z góry](img/gamma_70cm_widok_z_gory.svg)

Obudowa gamma (`stl/gamma_obudowa_70cm.stl`) siedzi na elemencie zasilanym tuż obok jego uchwytu na bomie
(zaczyna się 15 mm od osi bomu). Pręt gamma Ø8 mm leży równolegle do DE w rozstawie 22 mm, a zwora
(`stl/gamma_zwora_70cm.stl` + metalowa blaszka) zwiera oba na końcu odcinka gamma.

## Schemat elektryczny

![Schemat elektryczny gamma match 70 cm](img/gamma_70cm_schemat.svg)

DE jest ciągłą rurką. Jego środek to punkt zerowego napięcia, więc ekran kabla łączy się z rurką bezpośrednio.
Pręt ze zworą transformuje impedancję DE (≈ 27 Ω) do 50 Ω, a jego indukcyjność kasuje kondensator w szeregu.

## Kolejność montażu

1. Przykręć gniazdo BNC od spodu w otworze w dnie wnęki. Pod jego nakrętkę we wnęce załóż końcówkę oczkową (masa).
2. Włóż DE i pręt gamma od góry w kanały obudowy. Przewierć obie rurki na wylot Ø3,2 mm w miejscu otworów
   w obudowie. Wsuń nakrętki M3 w gniazda w dnie obudowy.
3. Masa: przewód od końcówki pod nakrętką BNC przeprowadź przez wycięcie w rancie wnęki, zakończ końcówką
   oczkową i dociśnij ją łbem śruby M3 do wierzchu DE.
4. Sygnał: środkowy pin BNC przylutuj do kondensatora/trymera. Od drugiej nóżki poprowadź izolowany przewód
   przez to samo wycięcie, ponad DE, do końcówki oczkowej pod śrubą pręta gamma.
5. Nasuń podporę zwory na obie rurki, połóż blaszkę 12 × 44 mm (otwór Ø3,3 pośrodku) i dociśnij ją śrubą M3
   do wierzchów obu rurek.
6. Zamknij wnękę pokrywką (`stl/gamma_pokrywka.stl`) dopiero po dostrojeniu.

Przewody we wnęce jak najkrótsze – na 435 MHz każdy centymetr to zauważalna indukcyjność.

## Strojenie

Start: zwora ok. 118 mm od śrub M3, trymer w połowie. Przesuwaj zworę, aż część rzeczywista impedancji będzie
≈ 50 Ω (zwora dalej od środka → R rośnie), potem kondensatorem wyzeruj reaktancję. Powtórz 2–3 razy.

## Jak krytyczny jest kondensator

Model gamma (Healey) z impedancją DE z symulacji MoM. Zwora nieruchomo na 118 mm, zmienia się tylko pojemność:

| Pojemność | SWR przy 435 MHz |
|---|---|
| 10 pF | 1,42 |
| 15 pF | 1,11 |
| 18 pF | 1,02 |
| 19 pF (optimum) | 1,00 |
| 22 pF | 1,05 |
| 27 pF | 1,12 |
| 33 pF | 1,17 |

Stały kondensator i dostrojenie samą zworą:

| Pojemność | Zwora od śrub | SWR 430 / 435 / 440 MHz |
|---|---|---|
| 15 pF | ~99 mm | 1,29 / 1,08 / 1,46 |
| 18 pF | ~113 mm | 1,25 / 1,02 / 1,42 |
| 22 pF | ~130 mm | 1,24 / 1,03 / 1,41 |
| 27 pF | ~149 mm | 1,24 / 1,07 / 1,40 |

Wnioski:
- Na 70 cm kondensator jest **mało krytyczny** – w zakresie 15–33 pF SWR nie przekracza 1,2 nawet bez ruszania zwory.
- Trymer można zastąpić **kondensatorem stałym 18 lub 22 pF C0G/NP0** (ceramika, ≥ 100 V) i stroić samą zworą:
  taniej, stabilniej, bez rozstrajania od drgań i wilgoci.
- Trymer przydaje się przy pierwszym strojeniu (rzeczywista antena z przewodami różni się od modelu): można dostroić
  trymerem, zmierzyć jego pojemność i wlutować najbliższą wartość stałą.

### Wariant bez kondensatora – skrócony DE

Krótszy DE ma pojemnościową reaktancję, która kasuje indukcyjność pręta gamma:

| DE | Z DE przy 435 MHz | Zwora od śrub | SWR 430 / 435 / 440 MHz |
|---|---|---|---|
| 316 mm (podstawowy) | 27+6j Ω | – | bez kondensatora nie da się dopasować (min. 1,32) |
| **310 mm** | 25−4j Ω | ~110 mm | 1,28 / **1,03** / 1,40 |
| 305 mm | 23−13j Ω | ~56 mm | 1,53 / 1,20 / 1,20 |
| 300 mm | 22−21j Ω | – | ≥ 1,4 |

Środek BNC łączy się wtedy bezpośrednio ze śrubą pręta gamma. Zysk anteny się nie zmienia (12,5 dBi).
Wada: strojenie odbywa się długością DE, a rurki nie da się wydłużyć – trzeba uciąć DE dłuższy (np. 316 mm)
i skracać symetrycznie po ~1 mm z mierzeniem. Model gamma jest przybliżony, więc 310 mm to wartość orientacyjna.

### Inne pasma

- **2 m:** potrzebne ~77 pF to i tak kondensator stały 56 pF + trymer 5–30 pF; po dostrojeniu można przejść
  na sam kondensator stały o zmierzonej wartości.
- **23 cm:** trymer jest najbardziej krytyczny – ~5 pF to wartość porównywalna z pojemnościami pasożytniczymi
  przewodów we wnęce, więc wartości z modelu są najmniej pewne. Tu trymer warto zostawić.
