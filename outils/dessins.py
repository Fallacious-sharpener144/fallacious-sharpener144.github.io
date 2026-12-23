"""Les dessins de la page : le village, le matin puis la nuit, et un objet par moment de la journée.
Tout est dessiné ici, sans image extérieure. Les couleurs viennent des variables CSS --mur, --toit, --vitre…"""
import random


def tuiles(haut, bas, l0, l1, pas=13):
    """Des rangs de tuiles en demi-cercles sur un toit en trapèze : demi-largeur l0 en haut, l1 en bas."""
    s, y, j = '', haut + 6, 0
    while y < bas - 7:
        demi = l0 + (l1 - l0) * (y - haut) / (bas - haut) - 4; n = int((2 * demi - (pas / 2 if j % 2 else 0)) / pas); x = -n * pas / 2
        s += '<path d="' + ''.join(f'M{x + i * pas:.1f} {y:.1f}a{pas / 2:.1f} {pas / 2:.1f} 0 0 0 {pas} 0' for i in range(n)) + '" class="rang"/>'; y += 8; j += 1
    return s


def maison(x, sol, l, h, toit, n, r, porte=True):
    t = h * .55
    s = f'<path class="mur m{n % 3}" d="M{x} {sol - h}h{l}v{h}h-{l}z"/><path class="ombre" d="M{x + l * .82:.1f} {sol - h}h{l * .18:.1f}v{h}h-{l * .18:.1f}z"/>'
    s += f'<path class="cheminee" d="M{x + l * .68:.1f} {sol - h - t * .95:.1f}h{l * .1:.1f}v{t * .6:.1f}h-{l * .1:.1f}z"/>'
    s += f'<path class="toit t{toit}" d="M{x - 8} {sol - h + 4}L{x + l * .16:.1f} {sol - h - t:.1f}H{x + l * .84:.1f}L{x + l + 8} {sol - h + 4}z"/>'
    k = max(2, round(l / 42)); pas = l / k
    for i in range(k):
        cx = x + pas * (i + .5)
        if porte and i == n % k:
            s += f'<path class="porte" d="M{cx - 9:.1f} {sol}v-34h18v34z"/>'
        else:
            s += f'<path class="vitre v{r.randint(0, 3)}" d="M{cx - 8:.1f} {sol - h * .72:.1f}h16v22h-16z"/><path class="croise" d="M{cx:.1f} {sol - h * .72:.1f}v22M{cx - 8:.1f} {sol - h * .72 + 10:.1f}h16"/>'
    return s


def arbre(x, sol, t, n):
    return f'<path class="tronc" d="M{x - 3} {sol}v-{t * .5:.0f}h6v{t * .5:.0f}z"/><ellipse class="feuille f{n % 2}" cx="{x}" cy="{sol - t * .78:.0f}" rx="{t * .33:.0f}" ry="{t * .42:.0f}"/><ellipse class="feuille f2" cx="{x - t * .08:.0f}" cy="{sol - t * .9:.0f}" rx="{t * .18:.0f}" ry="{t * .22:.0f}"/>'


def mairie(x, sol, e=1):
    v = lambda a, b, c=0: f'<path class="vitre v{c}" d="M{a} {b}h16v30h-16z"/><path class="croise" d="M{a + 8} {b}v30M{a} {b + 13}h16"/>'
    return (f'<g transform="translate({x} {sol}) scale({e})"><path class="mur m0" d="M-105-96H105V0H-105z"/><path class="ombre" d="M88-96h17V0H88z"/>'
            '<path class="toit t1" d="M-114-92-92-134H92l22 42z"/><path class="mur m1" d="M-34-134H34V0h-68z"/><path class="toit t1" d="M-42-130 0-164l42 34z"/>'
            '<circle class="cadran" cy="-114" r="12"/><path class="aiguille" d="M0-114v-8M0-114h6"/><path class="hampe" d="M0-164v-46"/><path class="bleu" d="M0-210h11v22H0z"/><path class="blanc" d="M11-210h11v22H11z"/><path class="rouge" d="M22-210h11v22H22z"/>'
            '<path class="plaque" d="M-27-92h54v13h-54z"/><text class="mot" x="0" y="-82" text-anchor="middle">MAIRIE</text><path class="porte" d="M-13 0v-46a13 13 0 0 1 26 0V0z"/>'
            + v(-90, -74, 0) + v(-62, -74, 1) + v(46, -74, 0) + v(72, -74, 2) + '</g>')


def ecole(x, sol, e=1):
    v = lambda a, c: f'<path class="vitre v{c}" d="M{a} -50h14v26H{a}z"/><path class="croise" d="M{a + 7} -50v26M{a} -38h14"/>'
    return (f'<g transform="translate({x} {sol}) scale({e})"><path class="mur m2" d="M-120-62H120V0H-120z"/><path class="ombre" d="M102-62h18V0h-18z"/><path class="toit t0" d="M-132-58-108-104H108l24 46z"/><g class="fin">' + tuiles(-104, -58, 108, 132)
            + '</g><path class="mur m1" d="M-34 0v-86L0-116l34 30V0z"/><path class="toit t0" d="M-42-82 0-120l42 38-7 6L0-107l-35 31z"/><circle class="cadran" cy="-84" r="9"/><path class="aiguille" d="M0-84v-6M0-84h4"/><path class="plaque" d="M-23-68h46v12h-46z"/><text class="mot" x="0" y="-59" text-anchor="middle">ÉCOLE</text><path class="porte" d="M-11 0v-34a11 11 0 0 1 22 0V0z"/>'
            + ''.join(v(a, c) for a, c in ((-104, 0), (-82, 1), (-60, 0), (46, 2), (68, 0), (90, 1))) + '</g>')


def village(classe):
    """1600 × 420 : collines, église au loin, maisons, mairie, école, arbres."""
    r, sol = random.Random(12), 372
    s = '<path class="colline c1" d="M0 250C200 190 380 240 560 214S980 150 1180 200s300 40 420 8V420H0z"/><path class="colline c2" d="M0 300c180-50 340-10 520-30s360-60 560-24 340 20 520-6V420H0z"/>'
    s += '<g class="loin"><path class="mur m2" d="M1212 226h30v74h-30z"/><path class="toit t2" d="M1206 228l21-74 21 74z"/><path class="mur m2" d="M1242 258h70v42h-70z"/><path class="toit t2" d="M1238 260l10-26h58l10 26z"/></g>'
    x, n = -20, 0
    for l, h, e in ((96, 66, 1), (74, 84, 1), (118, 60, 1)):
        s += maison(x, sol, l, h, n % 3, n, r); x += l + 6; n += 1
    s += ecole(470, sol, 1.12); x = 632
    for l, h in ((92, 72), (70, 92)):
        s += maison(x, sol, l, h, (n + 1) % 3, n, r); x += l + 6; n += 1
    s += mairie(948, sol, 1.18); x = 1098
    for l, h in ((86, 78), (116, 58), (78, 88), (104, 66), (96, 80)):
        s += maison(x, sol, l, h, n % 3, n, r); x += l + 5; n += 1
    for a, t in ((292, 96), (326, 70), (612, 78), (806, 104), (1088, 84), (1392, 92)):
        s += arbre(a, sol + 2, t, int(a))
    s += '<path class="sol" d="M0 370H1600V420H0z"/><path class="trottoir" d="M0 370H1600v8H0z"/>'
    return f'<svg class="village {classe}" viewBox="0 0 1600 420" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">{s}</svg>'


OBJETS = {
 'ecole': lambda: '<circle class="soleil" cx="236" cy="62" r="40"/><g class="rayons"><path d="M236 4v-14M236 120v14M178 62h-14M294 62h14M195 21l-10-10M277 21l10-10M195 103l-10 10M277 103l10 10"/></g>' + ecole(150, 214, 1.12),
 'mairie': lambda: mairie(150, 214, 1.02) + '<g class="bulle"><path d="M206 8h84a12 12 0 0 1 12 12v40a12 12 0 0 1-12 12h-56l-22 20v-20h-6a12 12 0 0 1-12-12V20a12 12 0 0 1 12-12z"/><path class="coche" d="M228 41l14 14 28-32"/></g>',
 'cafe': lambda: '<path class="ombre-objet" d="M30 206h250l-12 12H42z"/><path class="dossier d3" d="M36 178h236v28H36z"/><path class="dossier d2" d="M48 152h220v26H48z"/><path class="dossier d1" d="M40 126h228v26H40z"/><path class="tranche" d="M60 139h70M66 165h84M56 192h60"/><path class="anse" d="M196 74h16a18 18 0 0 1 0 36h-16"/><path class="tasse" d="M108 58h90v40a28 28 0 0 1-28 28h-34a28 28 0 0 1-28-28z"/><path class="cafe" d="M114 58h78v8h-78z"/><path class="vapeur" d="M132 44c-12-14 12-20 0-36M154 44c-12-14 12-20 0-36M176 44c-12-14 12-20 0-36"/>',
 'parapluie': lambda: '<g class="nuage"><path d="M66 74a30 30 0 0 1 8-59 42 42 0 0 1 78-8 34 34 0 0 1 58 14 27 27 0 0 1 4 53z"/></g><path class="goutte" d="M84 88l-8 22M118 88l-8 22M152 88l-8 22M186 88l-8 22"/><path class="hampe2" d="M150 118v88a14 14 0 0 1-28 0"/><path class="toile a" d="M42 176a108 84 0 0 1 216 0c-12-12-28-12-36 0-12-14-26-14-36 0-12-14-60-14-72 0-10-14-24-14-36 0-8-12-24-12-36 0z"/><path class="toile b" d="M114 176c0-40 14-70 36-84 22 14 36 44 36 84-12-14-60-14-72 0z"/><path class="pointe" d="M150 92v-14"/>',
 'gens': lambda: ('<ellipse class="ombre-objet" cx="156" cy="218" rx="146" ry="8"/>'
    # une aînée et sa canne
    '<path class="peau" d="M37 96a17 17 0 1 0 34 0 17 17 0 0 0-34 0z"/><path class="gris" d="M35 96a19 19 0 0 1 37-7c-10 4-22 2-28-2-1 6-4 9-9 9zM30 82a9 9 0 1 1 14-8z"/><path class="h1" d="M54 114c20 0 27 12 28 30l6 70H22l6-70c1-18 8-30 26-30z"/><path class="canne" d="M92 214v-58a8 8 0 0 1 16 0"/><path class="bras1" d="M74 134l20 24"/>'
    # un parent et un enfant
    '<path class="peau2" d="M140 58a19 19 0 1 0 38 0 19 19 0 0 0-38 0z"/><path class="brun" d="M138 58c-2-26 40-30 42-2-8-2-14-6-18-12-6 8-14 12-24 14z"/><path class="h2" d="M159 80c22 0 30 12 30 32v44h-10v58h-17v-52h-6v52h-17v-58h-10v-44c0-20 8-32 30-32z"/><path class="bras2" d="M184 106l16 44"/>'
    '<path class="peau2" d="M200 134a14 14 0 1 0 28 0 14 14 0 0 0-28 0z"/><path class="brun" d="M198 134c0-20 30-20 32 0-10 0-16-3-20-7-3 4-7 7-12 7z"/><path class="h3" d="M214 150c14 0 19 8 19 20v18h-6v26h-10v-22h-6v22h-10v-26h-6v-18c0-12 5-20 19-20z"/>'
    # une personne en fauteuil roulant
    '<path class="peau" d="M250 114a16 16 0 1 0 32 0 16 16 0 0 0-32 0z"/><path class="roux" d="M248 116c-4-24 34-26 36-4-10 0-18-2-22-7-3 6-8 9-14 11z"/><path class="h4" d="M264 132c14 0 18 8 18 20v18h20l8 34h-14l-5-20h-41v-32c0-12 2-20 14-20z"/><circle class="roue" cx="262" cy="190" r="24"/><circle class="moyeu" cx="262" cy="190" r="5"/><circle class="roue r2" cx="298" cy="207" r="7"/><path class="dossier-f" d="M240 142v46h40"/>'),
 'valise': lambda: '<path class="etoiles" d="M40 40l4 10 10 4-10 4-4 10-4-10-10-4 10-4zM250 14l5 12 12 5-12 5-5 12-5-12-12-5 12-5zM280 96l3 8 8 3-8 3-3 8-3-8-8-3 8-3z"/><path class="poignee" d="M112 84V60a14 14 0 0 1 14-14h48a14 14 0 0 1 14 14v24"/><rect class="valise" x="50" y="82" width="200" height="132" rx="18"/><path class="sangle" d="M88 82h18v132H88zM194 82h18v132h-18z"/><path class="boucle" d="M86 138h22v18H86zM192 138h22v18h-22z"/><path class="etiquette" d="M130 112h42v34h-42z"/><path class="coeur" d="M151 138l-9-9a5.500 5.500 0 0 1 9-7 5.500 5.500 0 0 1 9 7z"/>',
}


def objet(nom):
    return f'<svg class="objet o-{nom}" viewBox="0 -16 312 240" aria-hidden="true" focusable="false">{OBJETS[nom]()}</svg>'
