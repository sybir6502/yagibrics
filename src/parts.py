"""Generator części 3D (STL) do anteny yagi 70 cm.
Układ: x - wzdłuż bomu, y - wzdłuż elementu, z - do góry. Wymiary w mm."""
import sys, json
import numpy as np
from sdf import box, cyl, extrude, hexagon, to_stl

# ---------- parametry wspólne ----------
TUBE_D = 7.98      # średnica rurki elementów
BORE_D = 8.10      # otwór na rurkę (luz na druk FDM)
SNAP_W = 7.20      # szerokość szczeliny zatrzasku (< TUBE_D)
R_OUT = 5.90       # promień zewnętrzny kołyski
TOP_CUT = 3.20     # płaskie ścięcie nad osią rurki (rurka wystaje ~0,8 mm)
BOOM_W = 9.93      # szerokość profilu C
BOOM_H = 10.00     # wysokość profilu C
FIT_W = 0.15       # luz na szerokości bomu (mniejszy = ciaśniej)
WALL = 2.4         # ścianka siodła
LIP = 0.7          # wysokość zaczepu pod spodem bomu
M3 = 3.3           # otwór na M3
NUT_AF = 5.7       # nakrętka M3 pod klucz (+luz)
NUT_H = 2.6
BNC_D = 9.7        # otwór pod gniazdo BNC (gwint 3/8")
BNC_FLAT = 8.9     # wymiar ze ścięciem (ustaw = BNC_D jeśli gniazdo nie ma fazki)


def cradle(x0, z0, y0, y1, shoulder_w, shoulder_z_bottom):
    """kołyska z zatrzaskiem dla rurki leżącej wzdłuż y; oś rurki w (x0, z0)"""
    body = cyl('y', (x0, z0), R_OUT, y0, y1) | \
        box(x0 - shoulder_w, x0 + shoulder_w, y0, y1, shoulder_z_bottom, z0 - 2.0)
    body = body - box(x0 - 20, x0 + 20, y0 - 1, y1 + 1, z0 + TOP_CUT, z0 + 20)
    return body


def cradle_cut(x0, z0, y0, y1, snap_w=SNAP_W):
    """otwór na rurkę + szczelina zatrzasku z fazą wejściową"""
    bore = cyl('y', (x0, z0), BORE_D / 2, y0 - 1, y1 + 1)
    w = snap_w
    slot = box(x0 - w / 2, x0 + w / 2, y0 - 1, y1 + 1, z0, z0 + 10)
    ch = 0.8
    cham = extrude('y', [(x0 - w / 2 - ch, z0 + TOP_CUT + 0.01), (x0 - w / 2, z0 + TOP_CUT - ch),
                         (x0 + w / 2, z0 + TOP_CUT - ch), (x0 + w / 2 + ch, z0 + TOP_CUT + 0.01),
                         (x0 + w / 2 + ch, z0 + 10), (x0 - w / 2 - ch, z0 + 10)], y0 - 1, y1 + 1)
    return bore | slot | cham


# ---------- 1. uchwyt elementu na bom ----------
def element_clip():
    ZC = 9.0            # oś elementu nad górną ścianką bomu
    LX = 8.0            # pół-długość uchwytu wzdłuż bomu
    LY = 13.0           # pół-długość kołyski wzdłuż elementu
    yi = (BOOM_W + FIT_W) / 2
    yo = yi + WALL
    hc = BOOM_H + 0.15
    zl = -hc - 1.6
    zw = -(LY - yo)
    outer = extrude('x', [(-yo, zl), (yo, zl), (yo, zw), (LY, 0), (LY, ZC - 2), (-LY, ZC - 2),
                          (-LY, 0), (-yo, zw)], -LX, LX)
    # kanał na bom; zaczepy z fazą wejściową od spodu i płaską półką od góry
    inner = extrude('x', [(-yi, zl - 1), (yi, zl - 1), (yi, zl), (yi - LIP, zl + 1.2),
                          (yi - LIP, -hc), (yi, -hc), (yi, 0), (-yi, 0), (-yi, -hc),
                          (-yi + LIP, -hc), (-yi + LIP, zl + 1.2), (-yi, zl)], -LX - 1, LX + 1)
    s = cradle(0, ZC, -LY, LY, LX, 0) | outer
    s = s - inner - cradle_cut(0, ZC, -LY, LY)
    # tunele na opaski zaciskowe (2,5-3,6 mm) po obu stronach bomu
    for yc in (-9.6, 9.6):
        s = s - box(-LX - 1, LX + 1, yc - 1.9, yc + 1.9, 1.3, 3.3)
    # otwór poprzeczny M3 przez siodło i bom (opcjonalny kołek ustalający)
    s = s - cyl('y', (0, -BOOM_H / 2), M3 / 2, -20, 20)
    return s


# ---------- 2. obudowa gamma match ----------
def gamma_box(S=22.0):
    """Element zasilany w (x=0,z=0), pręt gamma w (x=+S, z=0), wnęka z BNC po drugiej
    stronie elementu (x<0). y=0 = początek obudowy, 15 mm od osi bomu."""
    L = 36.0
    ZT = TOP_CUT                 # góra kanałów
    ZB = -16.0                   # spód obudowy
    FLOOR = 2.4
    RIM = 7.5                    # wysokość rantu wnęki (pod pokrywkę)
    cav_x0, cav_x1 = -27.5, -5.7
    cav_y0, cav_y1 = 2.4, L - 2.4
    xl = cav_x0 - 2.4
    xr = S + R_OUT
    s = box(xl, xr, 0, L, ZB, ZT)
    s = s - box(xl - 1, xr + 1, -1, L + 1, ZT, 20)
    # rant wnęki
    s = s | box(xl, cav_x1 + 1.6, 0, L, ZT, RIM)
    s = s - box(cav_x0, cav_x1, cav_y0, cav_y1, ZB + FLOOR, RIM + 1)
    # kanały U na element i pręt (wkładane z góry, blokowane śrubami M3)
    s = s - cradle_cut(0, 0, -1, L + 1, BORE_D) - cradle_cut(S, 0, -1, L + 1, BORE_D)
    # odciążenie między kanałami
    s = s - box(R_OUT, S - R_OUT, -1, L + 1, -2.0, RIM + 1)
    # wycięcie w rancie na przewody: masa -> element, środek (przez trymer) -> pręt
    yb = 10.0
    s = s - box(cav_x1 - 0.1, cav_x1 + 2.0, yb - 5.0, yb + 5.0, ZT - 0.6, RIM + 1)
    # śruby M3 pionowo przez rurki + gniazda nakrętek od spodu
    for xb in (0.0, S):
        s = s - cyl('z', (xb, yb), M3 / 2, ZB - 1, 10)
        hx = [(xb + px, yb + py) for px, py in hexagon(NUT_AF)]
        s = s - extrude('z', hx, ZB - 1, ZB + NUT_H)
    # otwór D pod gniazdo BNC (3/8"-32 UNEF, fazka 8,9 mm) w dnie wnęki
    bx, by = (cav_x0 + cav_x1) / 2 - 1.0, (cav_y0 + cav_y1) / 2 + 3.0
    dh = cyl('z', (bx, by), BNC_D / 2, ZB - 1, ZB + FLOOR + 1) & \
        box(bx - 6, bx + 6, by - BNC_D / 2, by - BNC_D / 2 + BNC_FLAT, ZB - 1, ZB + FLOOR + 1)
    s = s - dh
    # otwór odwadniający
    s = s - cyl('z', (cav_x0 + 2.2, cav_y0 + 2.2), 1.0, ZB - 1, ZB + FLOOR + 1)
    info = dict(L=L, S=S, yb=yb, bnc=(bx, by), cav=(cav_x0, cav_x1, cav_y0, cav_y1),
                xl=xl, RIM=RIM, ZT=ZT, ZB=ZB)
    return s, info


def gamma_lid(info):
    cav_x0, cav_x1, cav_y0, cav_y1 = info['cav']
    c = 0.2
    plate = box(info['xl'], cav_x1 + 1.6, 0, info['L'], 0, 1.6)
    plug = box(cav_x0 + c, cav_x1 - c, cav_y0 + c, cav_y1 - c, -2.0, 0.01) - \
        box(cav_x0 + c + 1.2, cav_x1 - c - 1.2, cav_y0 + c + 1.2, cav_y1 - c - 1.2, -3, 0.02)
    return plate | plug


# ---------- 3. zwora (podpora) gamma ----------
def shorting_bar(S=22.0):
    LY = 6.0
    ZB = -8.0
    s = box(-S - R_OUT, R_OUT, -LY, LY, ZB, -2.0) | cyl('y', (0, 0), R_OUT, -LY, LY) | \
        cyl('y', (-S, 0), R_OUT, -LY, LY) | box(-S + 5, -5, -LY, LY, ZB, 2.0)
    s = s - box(-S - 10, 10, -LY - 1, LY + 1, TOP_CUT, 20)
    s = s - cradle_cut(0, 0, -LY, LY, BORE_D) - cradle_cut(-S, 0, -LY, LY, BORE_D)
    xm = -S / 2
    s = s - cyl('z', (xm, 0), M3 / 2, ZB - 1, 5)
    s = s - extrude('z', [(xm + px, py) for px, py in hexagon(NUT_AF)], ZB - 1, ZB + NUT_H)
    return s


if __name__ == '__main__':
    S = float(sys.argv[1]) if len(sys.argv) > 1 else 22.0
    res = 0.12
    to_stl(element_clip(), 'uchwyt_elementu.stl', res)
    gb, info = gamma_box(S)
    to_stl(gb, 'gamma_obudowa.stl', res)
    to_stl(gamma_lid(info), 'gamma_pokrywka.stl', res)
    to_stl(shorting_bar(S), 'gamma_zwora.stl', res)
    json.dump(info, open('gamma_info.json', 'w'), indent=1)
    print(info)
