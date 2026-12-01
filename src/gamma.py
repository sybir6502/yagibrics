import numpy as np
C0 = 299792458.0


def gamma_in(ZA, f, l, s, d1, d2):
    """Model linii transmisyjnej gamma match (połowa T-match).
    ZA - impedancja elementu zasilanego w środku, l - długość pręta gamma od punktu zasilania
    do zwory, s - rozstaw osi, d1 - średnica elementu, d2 - średnica pręta."""
    a = np.log(2 * s / d1) / np.log(2 * s / d2)
    Z0 = 60 * np.arccosh((4 * s * s - d1 * d1 - d2 * d2) / (2 * d1 * d2))
    b = 2 * np.pi * f / C0
    Zt = 1j * Z0 * np.tan(b * l)
    # Healey (1969): Zin = Zt(1+a)^2 ZA / (2 Zt + (1+a)^2 ZA)
    Zg = Zt * (1 + a)**2 * ZA / (2 * Zt + (1 + a)**2 * ZA)
    return Zg, Z0


def design(ZA, f, s, d1, d2, R0=50.0, lmax=None):
    """lmax: maks. długość gamma (domyślnie 0.2 λ – pierwsza gałąź, przed ćwierćfalą)"""
    lmax = lmax or 0.2 * C0 / f
    ls = np.linspace(0.002, lmax, 6000)
    zs = np.array([gamma_in(ZA, f, l, s, d1, d2)[0] for l in ls])
    i = np.argmin(abs(zs.real - R0))
    l = ls[i]; Zg = zs[i]
    C = 1 / (2 * np.pi * f * Zg.imag) if Zg.imag > 0 else np.inf
    return l, Zg, C
