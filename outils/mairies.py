"""Sept vraies mairies du Loiret, redessinées d'après les photos de l'assistant des secrétaires de mairie.
Chaque façade est dessinée aux cotes de sa photo (900 de large, le sol en bas), puis mise à l'échelle de sa porte.
Auteurs des photos et licences : images/MAIRIES.md. Les couleurs viennent de page.css, le jour comme la nuit."""


def p(c, *pts): return f'<path class="{c}" d="M' + 'L'.join(f'{x} {y}' for x, y in pts) + 'z"/>'
def r(c, x, y, l, h): return f'<path class="{c}" d="M{x} {y}h{l}v{h}h-{l}z"/>'
def trait(c, d): return f'<path class="{c}" d="{d}"/>'
def arc(c, x, y, l, h): return f'<path class="{c}" d="M{x} {y + h}V{y + l / 2:g}a{l / 2:g} {l / 2:g} 0 0 1 {l} 0V{y + h}z"/>'
def mot(t, x, y, k): return f'<text class="mot" x="{x}" y="{y}" text-anchor="middle" style="font-size:{k}px">{t}</text>'
def horloge(x, y, k): return (f'<circle class="cadran" cx="{x}" cy="{y}" r="{k}"/>' + ''.join(f'<path class="aiguille {c}" data-c="{x} {y}" transform="rotate({a} {x} {y})" d="M{x} {y}v-{k * l:.0f}"/>' for c, a, l in (('grande', 180, .66), ('petite', 255, .44))))  # 8 h 30
def rayures(c, x, l, ys, h): return trait(c, ''.join(f'M{x} {y}h{l}v{h}h-{l}z' for y in ys))


def fenetre(x, y, l, h, v=0, rangs=2, arrondi=False):
    """Une vitre et ses croisillons ; v choisit la lumière de la nuit (3 : éteinte)."""
    haut = l / 2 if arrondi else 0; m = x + l / 2
    d = f'M{m:g} {y}v{h}' + ''.join(f'M{x} {y + haut + (h - haut) * i / rangs:g}h{l}' for i in range(0 if arrondi else 1, rangs))
    return (arc if arrondi else r)(f'vitre v{v}', x, y, l, h) + trait('croise', d)


def volets(c, x, y, l, h, e, jeu=4): return r(c, x - e - jeu, y, e, h) + r(c, x + l + jeu, y, e, h)
def drapeau(x, y, l=30, h=22, sens=1): return trait('hampe', f'M{x} {y + h * 1.7:g}V{y}') + ''.join(r(c, x + sens * i * l / 3 - (l / 3 if sens < 0 else 0), y, l / 3, h) for i, c in enumerate(('bleu', 'blanc', 'rouge')))
def europe(x, y, l=30, h=22): return trait('hampe', f'M{x} {y + h * 1.7:g}V{y}') + r('bleu', x - l, y, l, h) + f'<circle class="etoile" cx="{x - l / 2:g}" cy="{y + h / 2:g}" r="{h * .27:g}"/>'
def haie(xs, y, k, n=0): return ''.join(f'<ellipse class="feuille f{(i + n) % 3}" cx="{x}" cy="{y}" rx="{k}" ry="{k * .8:g}"/>' for i, x in enumerate(xs))
def points(c, xs, y, k): return ''.join(f'<circle class="{c}" cx="{x}" cy="{y + (i % 2) * k:g}" r="{k}"/>' for i, x in enumerate(xs))


def chalette():
    s = r('brique', 392, 20, 16, 70) + p('toit t1', (0, 228), (160, 86), (632, 88), (896, 228)) + r('mur m0', 10, 228, 876, 346)
    for x in (10, 862): s += r('brique', x, 262, 25, 312) + rayures('pierre', x, 25, (290, 330, 370, 410, 450, 490, 530), 10)
    s += r('pierre', 0, 222, 896, 14) + r('pierre', 10, 394, 876, 12) + r('pierre', 10, 545, 876, 29)
    for x in (195, 641): s += arc('pierre', x, 128, 67, 92) + fenetre(x + 17, 158, 33, 52, 3)
    # le pavillon central et son horloge
    s += r('pierre', 333, 222, 247, 352) + rayures('brique', 337, 239, (278, 306, 334, 362, 424, 452, 480, 508), 13)
    s += p('pierre', (333, 192), (345, 160), (385, 140), (385, 44), (525, 44), (525, 140), (565, 160), (580, 192)) + r('brique', 393, 62, 14, 78) + r('brique', 503, 62, 14, 78)
    s += trait('pierre', 'M378 46Q455-46 532 46z') + horloge(455, 98, 32) + r('brique', 337, 192, 239, 26) + r('plaque', 352, 189, 206, 32) + mot('HÔTEL DE VILLE', 455, 212, 20)
    for i, x in enumerate((69, 160, 251, 607, 697, 784)):
        s += r('brique', x - 9, 290, 62, 100) + arc('pierre', x - 4, 276, 52, 30) + fenetre(x, 290, 44, 98, (0, 1, 0, 2, 0, 3)[i], 3) + trait('fer', f'M{x - 5} 366h54v24h-54z')
        s += r('brique', x - 9, 432, 62, 12) + (r('volet', x, 444, 44, 90) + trait('croise ombre-t', f'M{x + 22} 444v90') if i < 3 else fenetre(x, 444, 44, 84, (1, 0, 1)[i - 3], 2)) + (drapeau(x + 22, 312, 36, 28, 1 if i > 2 else -1) if i in (1, 4) else '')
    return s + arc('pierre', 415, 272, 80, 60) + fenetre(425, 290, 60, 98, 0, 3) + trait('fer', 'M420 364h70v26h-70z') + drapeau(446, 306, 40, 30, -1) + drapeau(464, 306, 40, 30) + arc('pierre', 404, 414, 102, 160) + arc('porte bois', 418, 428, 75, 146)


def champoulet():
    s = ''.join(r('brique', x, 66, 32, 90) + r('cheminee', x + 9, 34, 14, 32) for x in (71, 753))
    s += p('toit t2', (2, 271), (45, 165), (200, 87), (655, 87), (850, 172), (896, 271)) + r('mur m2', 33, 271, 827, 319) + r('pierre', 24, 268, 848, 12)
    for x in (33, 825): s += r('brique', x, 282, 35, 308)
    s += p('mur m2', (312, 340), (312, 130), (445, 22), (577, 130), (577, 340)) + r('brique', 312, 128, 33, 200) + r('brique', 544, 128, 33, 200) + trait('rive', 'M284 138 446 12 608 138') + r('pierre', 33, 327, 827, 11)
    s += volets('volet', 415, 142, 58, 122, 32) + arc('brique', 404, 118, 80, 60) + fenetre(415, 140, 58, 124, 0, 2, True) + r('pierre', 398, 288, 92, 32) + mot('MAIRIE', 444, 312, 23)
    s += arc('brique', 384, 346, 122, 220) + r('volet', 404, 368, 80, 200) + fenetre(410, 372, 68, 32, 1, 1) + trait('croise ombre-t', 'M444 408v158')
    for x, v in ((172, 1), (636, 0)): s += r('brique', x - 18, 346, 116, 24) + r('pierre', x + 28, 338, 24, 32) + volets('volet', x, 364, 80, 156, 42) + fenetre(x, 368, 80, 148, v, 3) + r('fleur', x + 6, 500, 68, 16) + points('or', range(x + 12, x + 76, 12), 492, 7)
    return s + r('or', 33, 482, 33, 40) + haie(range(100, 372, 52), 566, 34) + haie(range(530, 830, 52), 566, 34, 1) + points('fleur', (84, 110, 372, 520, 800, 822), 556, 9)


def rozieres():
    s = r('brique', 264, 18, 36, 90) + r('brique', 668, 22, 21, 90) + r('cheminee', 671, 2, 14, 22)
    for a, b, c, d in ((2, 38, 234, 234), (696, 696, 880, 898)): s += p('toit t1', (a, 262), (b, 162), (c, 162), (d, 262)) + r('mur m2', min(a, d, 696) if a > 600 else 2, 258, 202 if a > 600 else 232, 185)
    s += p('toit t1', (246, 110), (403, 41), (562, 41), (684, 110)) + r('mur m2', 234, 110, 462, 333) + r('pierre', 226, 106, 478, 10) + r('brique', 234, 116, 462, 12) + r('brique', 234, 128, 27, 315) + r('brique', 668, 128, 28, 315)
    s += r('pierre', 261, 256, 407, 11) + r('pierre', 2, 405, 894, 9)
    for i, x in enumerate((320, 438, 560)): s += r('pierre', x - 14, 150, 77, 106) + (fenetre(x, 164, 49, 88, 0, 3) if i == 0 else r('volet', x, 164, 49, 88) + trait('croise ombre-t', f'M{x + 24.5} 164v88')) + trait('fer', f'M{x - 8} 220h65v30h-65z')
    for i, x in enumerate((101, 320, 559, 778)): s += r('pierre', x - 12, 290, 74, 116) + volets('volet', x, 302, 50, 100, 29) + fenetre(x, 304, 50, 96, (1, 0, 2, 3)[i], 3)
    s += r('pierre', 418, 270, 92, 173) + r('plaque', 410, 268, 108, 28) + mot('MAIRIE', 464, 290, 22) + r('vitre v1', 440, 304, 48, 20) + r('porte', 440, 324, 48, 119)
    return s + drapeau(478, 228, 30, 22) + europe(450, 228, 30, 22) + haie((190, 216, 250, 306, 350, 392), 432, 22) + haie((534, 580, 622, 668, 706), 432, 22, 1) + points('fleur', (178, 200, 226, 262), 420, 6)


def chatenoy():
    s = r('brique', 184, 4, 32, 110) + r('brique', 652, 4, 33, 110) + rayures('cheminee', 180, 40, (2,), 9) + rayures('cheminee', 648, 41, (2,), 9)
    s += p('toit t1', (82, 170), (150, 140), (218, 66), (650, 66), (722, 140), (802, 170)) + p('mur m1', (0, 236), (84, 170), (800, 170), (900, 244), (900, 376), (0, 376)) + trait('rive-t', 'M0 236 84 170M800 170 900 244') + r('brique', 84, 167, 716, 10)
    for i, x in enumerate((192, 408, 624)): s += p('bois', (x - 6, 96), (x + 26, 64), (x + 58, 96)) + r('bois', x, 94, 52, 68) + fenetre(x + 10, 100, 32, 54, (0, 3, 1)[i], 1)
    for i, x in enumerate((196, 302, 526, 633)): s += r('plaque lin', x - 11, 226, 64, 14) + volets('volet-bois', x, 240, 42, 94, 25, 2) + fenetre(x, 243, 42, 88, (1, 0, 0, 2)[i], 3)
    s += r('brique', 391, 242, 88, 134) + r('plaque lin', 396, 226, 78, 15) + r('volet-bois', 405, 262, 58, 114) + r('vitre v1', 405, 244, 58, 18) + r('plaque', 404, 190, 62, 27) + mot('MAIRIE', 435, 209, 16)
    s += r('volet-bois', 42, 284, 40, 92) + r('vitre v0', 50, 292, 24, 30) + p('toit t1', (0, 274), (14, 252), (100, 256), (92, 276)) + r('volet-bois', 796, 288, 44, 88) + fenetre(804, 294, 28, 32, 0, 1)
    for x in (100, 749): s += r('brique', x - 8, 194, 38, 60) + r('bois', x, 203, 22, 44)
    return s + '<g class="lavande">' + ''.join(f'<ellipse cx="{x}" cy="{368 - (i % 3) * 5}" rx="19" ry="{17 + (i % 2) * 5}"/>' for i, x in enumerate([*range(136, 392, 24), *range(490, 786, 24)])) + '</g>' + haie((16, 868), 366, 26)


def feins():
    s = p('mur m0', (8, 350), (430, 20), (875, 350), (875, 796), (8, 796)) + r('brique', 8, 350, 45, 446) + r('brique', 829, 350, 46, 446) + trait('tuile', 'M2 342 432 14 890 342')
    s += arc('brique', 374, 66, 116, 166) + arc('volet', 400, 92, 64, 130) + r('plaque', 344, 292, 172, 58) + mot('MAIRIE', 430, 336, 42)
    for x, v in ((107, 0), (614, 1)): s += r('brique', x - 36, 368, 204, 304) + fenetre(x, 402, 134, 226, v, 3)
    s += r('brique', 333, 368, 190, 400) + r('porte bois', 367, 490, 126, 270) + fenetre(371, 404, 118, 88, 0, 2)
    return s + europe(120, 330, 66, 50) + drapeau(676, 330, 72, 50) + haie((80, 150, 220, 280), 716, 50) + haie((590, 660, 730, 800), 716, 50, 1) + points('fleur', (60, 104, 150, 196, 250, 580, 630, 690, 750, 810, 846), 700, 15) + r('brique', 8, 756, 292, 40) + r('brique', 562, 756, 304, 40)


def gien():
    s = r('brique', 377, 8, 21, 60) + r('brique', 516, 8, 21, 60) + p('toit t1', (140, 98), (290, 68), (610, 68), (775, 98)) + r('mur m3', 18, 100, 864, 460) + r('pierre', 4, 94, 892, 16) + r('pierre', 18, 128, 864, 7) + r('pierre', 18, 346, 864, 12) + r('pierre', 18, 522, 864, 9)
    s += r('mur m1', 330, 100, 246, 460) + p('pierre', (312, 98), (450, 2), (590, 98)) + p('mur m3', (346, 90), (450, 20), (556, 90)) + horloge(451, 64, 23) + r('plaque', 340, 104, 224, 28) + mot('HÔTEL DE VILLE', 452, 126, 21)
    for i, x in enumerate((108, 237, 617, 745)): s += r('pierre', x - 16, 142, 82, 14) + r('pierre', x - 8, 156, 66, 150) + fenetre(x, 186, 50, 118, (0, 1, 3, 0)[i], 3) + r('pierre', x - 8, 376, 66, 134) + fenetre(x, 390, 50, 116, (1, 0, 2, 1)[i], 3)
    for i, x in enumerate((368, 430, 492)): s += arc('pierre', x - 8, 166, 60, 118) + fenetre(x, 176, 44, 106, (0, 0, 1)[i], 2, True) + r('porte claire', x, 390, 44, 170) + r('vitre v1', x + 7, 398, 30, 92)
    s += r('pierre', 340, 282, 220, 54) + trait('balustre', ''.join(f'M{x} 294v32' for x in (*range(356, 420, 13), *range(486, 552, 13)))) + p('or', (438, 288), (466, 288), (466, 312), (452, 328), (438, 312))
    for x in (316, 584): s += trait('reverbere', f'M{x} 560V436') + f'<circle class="lampe" cx="{x}" cy="428" r="11"/>'
    for x, k in ((62, 1), (838, -1)): s += f'<g class="palme" transform="translate({x} 560) scale({k} 1)"><path d="M0 0C-4-60-10-110-8-150M-8-150C-20-190-34-220-44-236M-8-150C0-196 20-226 44-244M-8-150C30-176 70-186 104-176M-8-150C40-150 90-134 124-96M-8-150C20-120 54-90 74-46M-8-150C-24-130-40-110-46-70"/></g>'
    return s


def marigny():
    s = p('toit t1', (52, 100), (325, 10), (605, 10), (845, 100)) + r('mur m1', 22, 104, 862, 335) + r('brique', 22, 108, 862, 20) + r('pierre', 2, 96, 894, 14)
    s += p('mur m1', (300, 130), (300, 98), (443, 22), (592, 98), (592, 130)) + trait('rive', 'M274 104 443 12 618 104')
    for x, l in ((22, 23), (300, 40), (553, 40), (859, 25)): s += r('brique', x, 128, l, 270)
    for i, x in enumerate((124, 668)): s += r('brique', x - 32, 155, 172, 212) + r('pierre', x + 36, 150, 36, 38) + rayures('pierre', x - 32, 172, (196, 262, 328), 26) + r('bordeaux', x, 187, 108, 178) + trait(f'vitre v{i}', f'M{x + 9} 196h90v26h-90zM{x + 9} 232h20v92h-20zM{x + 39} 232h30v92h-30zM{x + 79} 232h20v92h-20zM{x + 9} 334h90v22h-90z') + r('pierre', x - 26, 366, 160, 14)
    s += r('brique', 357, 150, 178, 250) + r('pierre', 430, 146, 34, 34) + rayures('pierre', 357, 178, (196, 270, 344), 30) + r('vitre v1', 389, 180, 116, 259) + p('rouge', (430, 192), (447, 192), (447, 242), (430, 226)) + p('feuille f0', (447, 192), (466, 192), (466, 226), (447, 242)) + r('bordeaux', 400, 252, 94, 187) + trait('vitre v1', 'M415 268h64v84h-64zM415 366h64v60h-64z')
    s += r('soubassement', 22, 397, 367, 42) + r('soubassement', 505, 397, 379, 42) + trait('joint', 'M22 418H389M505 418H884' + ''.join(f'M{x} 397v21M{x + 32} 418v21' for x in (*range(60, 380, 66), *range(545, 880, 66))))
    return s + drapeau(434, 50, 42, 30) + haie((60, 120, 180, 235), 430, 24)


# nom, dessin, hauteur de la photo, largeur en hauteurs de porte (mesurée sur la photo)
RUE = [(feins, 796, 2.32), (champoulet, 590, 4.1), (rozieres, 443, 6.37), (chalette, 574, 6.55), (chatenoy, 376, 6.29), (gien, 560, 4.95), (marigny, 439, 4.99)]


def rue(sol, x, porte, jeu):
    """Les façades posées sur le sol, et le milieu de chaque intervalle pour y planter un arbre."""
    s, trous = '', []
    for dessin, h, large in RUE:
        e = large * porte / 900
        s += f'<g class="facade" transform="translate({x:.1f} {sol - h * e:.1f}) scale({e:.4f})">{dessin()}</g>'
        x += large * porte + jeu; trous.append(round(x - jeu / 2))
    return s, trous[:-1]
