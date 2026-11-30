"""Generuje rysunki PDF dla obu wersji anteny: docs/yagi70_rysunek.pdf i docs/yagi2m_rysunek.pdf."""
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from mom import build, solve
from gamma import gamma_in
from parts import element_clip, gamma_box, shorting_bar, gamma_lid, handle, HANDLE_SOCKET
from sections import section

DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')

BANDS = {
    '70cm': dict(
        title='Yagi 6 el. 70 cm (435 MHz)', pdf='yagi70_rysunek.pdf',
        names=['R', 'DE', 'D1', 'D2', 'D3', 'D4'],
        xb=[75, 211, 346, 560, 793, 985], L=[336, 316, 297, 288, 288, 278],
        S=22.0, LG=118.0, CG=19.2, f0=435.0, fs=np.arange(428, 442.1, 1.0), seg=0.010,
        rod=160, cap='trymer 5–30 pF', cap_txt='trymer (5–30 pF)', strap_len=44,
        material='Elementy: 1803 mm rurki –\nz 2 × 1000 mm zostaje ~197 mm na pręt gamma (~160 mm).'),
    '2m': dict(
        title='Yagi 3 el. 2 m (145 MHz)', pdf='yagi2m_rysunek.pdf',
        names=['R', 'DE', 'D1'],
        xb=[75, 531, 893], L=[998, 962, 903],
        S=40.0, LG=170.0, CG=77.0, f0=145.0, fs=np.arange(143.5, 146.51, 0.25), seg=0.012,
        rod=230, cap='56 pF C0G + trymer 5–30 pF równolegle', cap_txt='kondensator 56 pF (C0G/mika)\n   równolegle z trymerem 5–30 pF',
        strap_len=62,
        material='Elementy: 3 rurki po 1000 mm (R = cała rurka minus 2 mm)\n+ osobny odcinek ~250 mm na pręt gamma.'),
}


def make(band):
    c = BANDS[band]
    names, S, LG, CG = c['names'], c['S'], c['LG'], c['CG']
    xb, L = np.array(c['xb']), np.array(c['L'])
    g = build(xb / 1000, L / 1000, 0.00399, c['seg'])
    G, FB, SWR = [], [], []
    for f in c['fs']:
        Z, gain, _ = solve(g, f * 1e6, 1)
        G.append(10 * np.log10(gain(0)))
        FB.append(10 * np.log10(gain(0) / max(gain(p) for p in np.radians(np.arange(120, 241, 5)))))
        zg, _ = gamma_in(Z, f * 1e6, LG / 1000, S / 1000, .00798, .00798)
        zin = zg - 1j / (2 * np.pi * f * 1e6 * CG * 1e-12)
        r = abs((zin - 50) / (zin + 50)); SWR.append((1 + r) / (1 - r))
    Z0, _, _ = solve(g, c['f0'] * 1e6, 1)
    half = L.max() / 2

    with PdfPages(os.path.join(DOCS, c['pdf'])) as pdf:
        # ---------- strona 1 ----------
        fig = plt.figure(figsize=(11.69, 8.27))
        fig.suptitle(c['title'] + ' – elementy Ø8 mm, bom profil C 10×10 mm, 1000 mm, gamma match',
                     fontsize=13, weight='bold')
        ax = fig.add_axes([0.04, 0.50, 0.92, 0.40])
        ax.plot([0, 1000], [0, 0], color='#888', lw=6, solid_capstyle='butt')
        ax.add_patch(plt.Rectangle((HANDLE_SOCKET - 165, -half * 0.045), 165, half * 0.09, fc='#f5cba7', ec='k', zorder=3))
        ax.text(HANDLE_SOCKET - 82, 0, 'rękojeść', ha='center', va='center', fontsize=8, zorder=4)
        for n, x, l in zip(names, xb, L):
            ax.plot([x, x], [-l / 2, l / 2], color='#c0392b' if n == 'DE' else '#2c3e50', lw=3)
            ax.text(x, l / 2 + half * 0.04, f'{n}\n{l} mm', ha='center', va='bottom', fontsize=9)
            ax.text(x, -l / 2 - half * 0.04, f'{x}', ha='center', va='top', fontsize=9, color='#555')
        ax.plot([xb[1] + S] * 2, [15, 15 + c['rod']], color='#e67e22', lw=2)
        ax.annotate('pręt gamma', (xb[1] + S, c['rod'] * 0.6), (xb[1] + 70, c['rod'] * 0.95), fontsize=8,
                    arrowprops=dict(arrowstyle='->', lw=0.6))
        ax.text(450, -half * 1.32, 'pozycje [mm] od tylnego końca bomu (0–60 mm siedzi w rękojeści)   ·   '
                'elementy izolowane, ~9 mm nad bomem (bez korekcji na bom)', ha='center', fontsize=9)
        ax.set_xlim(-120, 1030); ax.set_ylim(-half * 1.4, half * 1.35); ax.axis('off')
        ax2 = fig.add_axes([0.04, 0.05, 0.40, 0.38]); ax2.axis('off')
        rows = [[n, f'{l}', f'{x}', f'{x - xb[0]}', f'{(x - xb[i - 1]) if i else "–"}']
                for i, (n, l, x) in enumerate(zip(names, L, xb))]
        t = ax2.table(cellText=rows, colLabels=['Element', 'Długość\n[mm]', 'Od końca\nbomu [mm]',
                                                'Od R\n[mm]', 'Odstęp\n[mm]'], loc='upper center', cellLoc='center')
        t.scale(1, 1.7); t.set_fontsize(10)
        ax2.text(0, 0.26, c['material'] + '\n'
                 f'Model MoM ({c["f0"]:.0f} MHz): Z elementu zasilanego ≈ {Z0.real:.0f}{Z0.imag:+.0f}j Ω\n'
                 f'Gamma: rozstaw osi {S:.0f} mm, pręt Ø8 mm ~{c["rod"]} mm,\nzwora ≈ {LG:.0f} mm od punktu zasilania, '
                 f'C ≈ {CG:.0f} pF ({c["cap"]})',
                 fontsize=9, va='top', transform=ax2.transAxes)
        ax3 = fig.add_axes([0.53, 0.08, 0.42, 0.33])
        ax3.plot(c['fs'], G, 'o-', color='#2c3e50', ms=3, label='zysk [dBi]')
        ax3.plot(c['fs'], FB, 's-', color='#7f8c8d', ms=3, label='F/B (tył ±60°) [dB]')
        ax3.set_xlabel('MHz'); ax3.set_ylabel('dB'); ax3.grid(alpha=.3)
        ax4 = ax3.twinx(); ax4.plot(c['fs'], SWR, '^-', color='#c0392b', ms=3, label='SWR (model gamma)')
        ax4.set_ylim(1, 3); ax4.set_ylabel('SWR', color='#c0392b')
        h1, l1 = ax3.get_legend_handles_labels(); h2, l2 = ax4.get_legend_handles_labels()
        ax3.legend(h1 + h2, l1 + l2, fontsize=8, loc='upper left')
        ax3.set_title('Symulacja (wolna przestrzeń, bez strat, bez ręki operatora)', fontsize=10)
        pdf.savefig(fig); plt.close(fig)

        # ---------- strona 2: części ----------
        fig, axs = plt.subplots(2, 3, figsize=(11.69, 8.27))
        fig.suptitle(f'Części do druku 3D ({band}) – przekroje kontrolne [mm]', fontsize=13, weight='bold')
        clip = element_clip()
        section(axs[0, 0], clip, 'x', 5.0, title='Uchwyt elementu – przekrój w poprzek bomu')
        section(axs[0, 1], clip, 'y', 0.0, title='Uchwyt elementu – przekrój wzdłuż bomu')
        gb, info = gamma_box(S)
        section(axs[0, 2], gb, 'z', -1.0, title=f'Obudowa gamma {band} – widok z góry')
        section(axs[1, 0], gb, 'y', 10.0, title='Obudowa gamma – przekrój przez śruby M3')
        section(axs[1, 1], gb, 'z', -15.0, title='Obudowa gamma – dno (BNC, nakrętki M3)')
        section(axs[1, 2], shorting_bar(S), 'y', 0.0, title=f'Zwora gamma {band} – przekrój')
        plt.tight_layout(rect=(0, 0, 1, 0.95)); pdf.savefig(fig); plt.close(fig)

        # ---------- strona 3: montaż gamma ----------
        fig = plt.figure(figsize=(11.69, 8.27))
        fig.suptitle(f'Montaż gamma match {band} (widok z góry, oś bomu na dole rysunku)', fontsize=13, weight='bold')
        ax = fig.add_axes([0.05, 0.08, 0.55, 0.82])
        top = c['rod'] + 40
        ax.add_patch(plt.Rectangle((-5, -40), 10, 30, color='#bbb')); ax.text(0, -45, 'bom', ha='center', va='top')
        ax.add_patch(plt.Rectangle((-8, -13), 16, 26, fc='#f5cba7', ec='k'))
        ax.text(-10, 0, 'uchwyt\nelementu', ha='right', va='center', fontsize=8)
        ax.plot([0, 0], [-30, top], color='#c0392b', lw=8, alpha=.6)
        ax.text(3, top - 10, f'DE ({L[1]} mm)', fontsize=8)
        cx0, cx1, cy0, cy1 = info['cav']
        ax.add_patch(plt.Rectangle((info['xl'], 15), -info['xl'] + S + 5.9, info['L'], fc='#f5cba7', ec='k'))
        ax.add_patch(plt.Rectangle((cx0, 15 + cy0), cx1 - cx0, cy1 - cy0, fc='white', ec='k'))
        bx, by = info['bnc']
        ax.add_patch(plt.Circle((bx, 15 + by), 4.85, fc='#ddd', ec='k'))
        ax.text(bx, 15 + by, 'BNC', ha='center', va='center', fontsize=7)
        ax.plot([S, S], [15, 15 + c['rod']], color='#e67e22', lw=8, alpha=.7)
        ax.text(S + 4, 15 + c['rod'], f'pręt gamma Ø8\n(~{c["rod"]} mm)', fontsize=8)
        ax.add_patch(plt.Rectangle((-5.9, 25 + LG - 6), S + 11.8, 12, fc='#aed6f1', ec='k'))
        ax.text(S + 8, 25 + LG, 'zwora (blaszka + M3)\nprzesuwna', fontsize=8, va='center')
        for xx in (0, S):
            ax.plot(xx, 25, 'k+', ms=10)
        ax.annotate('', (S + 15, 25), (S + 15, 25 + LG), arrowprops=dict(arrowstyle='<->'))
        ax.text(S + 17, 25 + LG / 2, f'≈{LG:.0f} mm\n(strojenie)', fontsize=8, va='center')
        ax.annotate('', (-40, 0), (-40, 15), arrowprops=dict(arrowstyle='<->')); ax.text(-42, 7, '15', ha='right', fontsize=8)
        ax.text(-60, 70, 'śruby M3 przez\nrurki (+ końcówki\noczkowe)', fontsize=8, ha='left')
        ax.set_aspect('equal'); ax.set_xlim(-75, S + 75); ax.set_ylim(-50, top + 10); ax.grid(alpha=.2)
        tx = fig.add_axes([0.62, 0.08, 0.36, 0.82]); tx.axis('off')
        txt = ('Połączenia elektryczne\n'
               '1. Gniazdo BNC przykręcone w dnie wnęki (otwór D 9,7/8,9 mm).\n'
               '   Pod nakrętkę – końcówka oczkowa (masa).\n'
               '2. Masa: krótki przewód z końcówki do śruby M3\n'
               '   przechodzącej przez DE (końcówka oczkowa na rurce).\n'
               f'3. Środek BNC → {c["cap_txt"]}\n'
               '   → przewód przez wycięcie w rancie, ponad DE\n'
               '   → końcówka na śrubie M3 pręta gamma.\n'
               f'4. Zwora: blaszka Al/Cu/mosiądz ok. 12×{c["strap_len"]} mm, 0,5–1 mm,\n'
               '   otwór Ø3,3 na środku; śruba M3 dociska ją do obu rurek.\n\n'
               'Strojenie (analizator / SWR-metr)\n'
               f'• start: zwora ~{LG:.0f} mm od śrub M3, trymer w połowie\n'
               '• przesuwaj zworę na min. części rzeczywistej (R≈50 Ω),\n'
               '  trymerem kasuj reaktancję; powtórz 2–3 razy\n'
               '• zwora dalej od środka → R rośnie\n'
               '• stroić z anteną trzymaną tak jak w użyciu, z dala od metalu\n\n'
               'Wydruk\n'
               '• PETG/ASA (UV), 0,2 mm, 4 obrysy, 30–40 % wypełnienia\n'
               '• uchwyt: zaczepami do stołu; obudowa: dnem do stołu;\n'
               '  bez podpór\n'
               '• luz pasowania w parts.py: BORE_D, SNAP_W, FIT_W\n\n'
               'Moc: do ok. 50 W.')
        tx.text(0, 1, txt, va='top', fontsize=9.5, family='DejaVu Sans')
        pdf.savefig(fig); plt.close(fig)

        # ---------- strona 4: rękojeść ----------
        fig, axs = plt.subplots(1, 4, figsize=(11.69, 8.27), gridspec_kw=dict(width_ratios=[1, 1, 1.3, 1.3]))
        fig.suptitle('Rękojeść na tylny koniec bomu – przekroje [mm]', fontsize=13, weight='bold')
        hd = handle()
        section(axs[0], hd, 'x', 0.0, title='przekrój x=0 (rozcięcie)')
        section(axs[1], hd, 'x', 9.0, title='przekrój przez śruby M3')
        section(axs[2], hd, 'z', 165 - 12, title='zacisk – przekrój poprzeczny')
        section(axs[3], hd, 'z', 5.0, title='głowica – kanał kabla i smycz')
        fig.text(0.05, 0.04, f'Bom wsuwa się na {HANDLE_SOCKET:.0f} mm; zacisk 2 × M3×16 z nakrętkami (bez wiercenia bomu).\n'
                 'Kabel biegnie wewnątrz profilu C i wychodzi osiowym kanałem Ø6,5 mm przez głowicę. '
                 'Druk pionowo, głowicą do stołu, bez podpór.', fontsize=9)
        pdf.savefig(fig); plt.close(fig)
    print(band, 'SWR', np.round(SWR, 2), 'G', np.round(G, 2))


if __name__ == '__main__':
    for b in (sys.argv[1:] or BANDS):
        make(b)
