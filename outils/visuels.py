# -*- coding: utf-8 -*-
"""Dessins au trait du site Sécurité (SVG en ligne). Les textes des dessins sont en français :
outils/traduire.py les traduit comme le reste de la page (balises text et title)."""

F = 'font-family="Luciole, system-ui, sans-serif"'


def _svg(vb, titre, corps, cls='sv'):
    return (f'<svg viewBox="{vb}" role="img" class="{cls}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            f'<title>{titre}</title>{corps}</svg>')


# un pistolet de profil, canon vers la droite (réutilisé)
def pistolet(x, y, s=1.0, drapeau=False, balle=False):
    g = (f'<g transform="translate({x} {y}) scale({s})">'
         '<path class="sv-k sv-f" d="M0 0h120l6 6v14H0z" stroke-width="4"/>'
         '<path class="sv-k" d="M28 20c-3 22-6 38-14 58h34c4-20 6-38 10-58" stroke-width="4"/>'
         '<path class="sv-k" d="M60 20c2 10 5 16 13 18 6 1 11-4 12-18" stroke-width="4"/>')
    if balle:
        g += '<rect x="78" y="5" width="22" height="10" rx="5" class="sv-y sv-k" stroke-width="2.5"/>'
    if drapeau:
        g += '<path class="sv-o sv-k" d="M86 6c4-18 12-26 28-26h40l-8 12 8 12h-42c-8 0-14 2-18 8z" stroke-width="3"/>'
    return g + '</g>'


# ------------------------------------------------------------------ les quatre règles d'or en images
def or_images():
    t = [
        ('Toujours chargée', 'Une arme, même vide, se manipule comme une arme chargée.',
         pistolet(14, 28, 0.9, balle=True) +
         '<circle cx="150" cy="30" r="18" class="sv-y sv-k" stroke-width="3"/><path class="sv-k" d="M150 20v12m0 7v1" stroke-width="4"/>'),
        ('Jamais vers quelqu’un', 'Le canon reste vers les cibles ou vers le sol.',
         pistolet(6, 48, 0.75) +
         '<path class="sv-g" d="M104 54h40m-10-9 10 9-10 9" stroke-width="4"/><circle cx="162" cy="54" r="12" class="sv-k" stroke-width="3"/><circle cx="162" cy="54" r="4" class="sv-kf"/>'
         '<path class="sv-r" d="M100 34 132 4" stroke-width="3" stroke-dasharray="5 5"/>'
         '<circle cx="146" cy="14" r="7" class="sv-k" stroke-width="3"/><path class="sv-k" d="M146 21v12" stroke-width="3"/>'
         '<path class="sv-r" d="M124 2l20 20m0-20-20 20" stroke-width="4"/>'),
        ('Le doigt hors de la détente', 'Il reste tendu le long de l’arme jusqu’au moment de tirer.',
         pistolet(14, 26, 0.9) +
         '<path class="sv-y sv-k" d="M44 18h66c6 0 6 9 0 9H44z" stroke-width="3"/>'
         '<path class="sv-g" d="M140 40l10 10 18-22" stroke-width="5"/>'),
        ('On vérifie avant', 'Chambre vide, à l’œil et au toucher, drapeau en place.',
         pistolet(10, 46, 0.85, drapeau=True) +
         '<path class="sv-k" d="M126 86c10-12 22-12 32 0-10 12-22 12-32 0z" stroke-width="3"/><circle cx="142" cy="86" r="5" class="sv-kf"/>'),
    ]
    out = '<ul class="or-img">'
    for i, (titre, txt, dessin) in enumerate(t):
        out += (f'<li><svg viewBox="0 0 190 110" aria-hidden="true" class="sv" fill="none" stroke-linecap="round" stroke-linejoin="round">'
                f'{dessin}</svg><b><span class="or-n">{i + 1}</span>{titre}</b><span>{txt}</span></li>')
    return out + '</ul>'


# ------------------------------------------------------------------ le pas de tir vu de dessus
def plan_stand():
    c = ''
    X = [70, 170, 270, 370]
    c += '<rect x="10" y="34" width="460" height="34" rx="6" class="sv-b sv-k" stroke-width="3"/>'
    for x in X:
        c += f'<circle cx="{x}" cy="51" r="11" class="sv-w sv-k" stroke-width="3"/><circle cx="{x}" cy="51" r="4" class="sv-kf"/>'
    c += f'<text x="240" y="24" text-anchor="middle" class="sv-t" {F} font-size="20" font-weight="700">Les cibles</text>'
    c += '<rect x="10" y="74" width="460" height="150" class="sv-dz"/>'
    for x in X:
        c += f'<path class="sv-g" d="M{x} 214V84m-8 12 8-12 8 12" stroke-width="3" stroke-dasharray="6 6"/>'
    c += '<rect x="40" y="128" width="400" height="44" rx="8" class="sv-w" opacity=".92"/>'
    c += f'<text x="240" y="148" text-anchor="middle" class="sv-rt" {F} font-size="17" font-weight="700">Personne ne passe ici</text>'
    c += f'<text x="240" y="166" text-anchor="middle" class="sv-rt" {F} font-size="15">tant que le pas de tir est actif</text>'
    c += '<path class="sv-y-s" d="M10 230h460" stroke-width="8"/>'
    c += f'<text x="470" y="254" text-anchor="end" class="sv-t" {F} font-size="17" font-weight="700">Ligne de tir</text>'
    for x in X:
        c += f'<rect x="{x - 34}" y="262" width="68" height="22" rx="4" class="sv-b sv-k" stroke-width="2.5"/>'
        c += f'<circle cx="{x}" cy="306" r="11" class="sv-k sv-w" stroke-width="3"/>'
    c += f'<text x="10" y="254" class="sv-t" {F} font-size="17" font-weight="700">Les postes</text>'
    c += '<path class="sv-k" d="M10 330h460" stroke-width="2" stroke-dasharray="8 6"/>'
    c += '<rect x="10" y="338" width="460" height="92" rx="6" class="sv-b"/>'
    c += f'<text x="26" y="366" class="sv-t" {F} font-size="18" font-weight="700">Zone de préparation</text>'
    c += f'<text x="26" y="390" class="sv-m" {F} font-size="15">Les armes restent dans leur mallette.</text>'
    c += '<rect x="26" y="400" width="24" height="24" rx="4" class="sv-w sv-k" stroke-width="2"/><path class="sv-r" d="M38 405v14m-7-7h14" stroke-width="4"/>'
    c += f'<text x="58" y="418" class="sv-t" {F} font-size="15">Trousse de secours</text>'
    return _svg('0 0 480 440', 'Le pas de tir vu de dessus : les cibles au fond, la zone interdite devant la ligne de tir, les postes, puis la zone de préparation avec la trousse de secours.', c)


# ------------------------------------------------------------------ le cycle des commandements
def commandements():
    etapes = [
        ('Le pas de tir est actif', 'Personne devant la ligne', 'g', 'drapeau'),
        ('Sortez vos armes', 'Vers les cibles, drapeau en place', 'g', 'drapeau'),
        ('Chargez', 'Drapeau retiré, arme chargée', 'g', 'charge'),
        ('Tirez', 'Vous pouvez tirer', 'g', 'tir'),
        ('Stop', 'Doigt dehors, on attend', 'r', 'stop'),
        ('Déchargez', 'Arme ouverte, drapeau remis', 'g', 'drapeau'),
        ('Le pas de tir est inactif', 'On peut aller aux cibles', 'n', 'cibles'),
    ]
    c = ''
    for i, (cmd, geste, coul, ico) in enumerate(etapes):
        y = 6 + i * 70
        cls = {'g': 'sv-g', 'r': 'sv-r', 'n': 'sv-m'}[coul]
        c += f'<rect x="4" y="{y}" width="412" height="60" rx="10" class="sv-w sv-k" stroke-width="2"/>'
        c += f'<circle cx="30" cy="{y + 30}" r="16" class="{cls}f"/><text x="30" y="{y + 36}" text-anchor="middle" class="sv-wt" {F} font-size="17" font-weight="700">{i + 1}</text>'
        c += f'<text x="56" y="{y + 26}" class="sv-t" {F} font-size="18" font-weight="700">« {cmd} »</text>'
        c += f'<text x="56" y="{y + 48}" class="sv-m" {F} font-size="15">{geste}</text>'
        px = 340
        if ico == 'drapeau':
            c += pistolet(px, y + 24, 0.42, drapeau=True)
        elif ico == 'charge':
            c += pistolet(px, y + 18, 0.42, balle=True)
        elif ico == 'tir':
            c += pistolet(px - 14, y + 18, 0.42, balle=True) + f'<path class="sv-g" d="M{px + 42} {y + 22}h24m-7-6 7 6-7 6" stroke-width="3"/>'
        elif ico == 'stop':
            c += f'<path class="sv-rf" d="M{px + 20} {y + 8}h20l14 14v18l-14 14h-20l-14-14v-18z"/><text x="{px + 30}" y="{y + 35}" text-anchor="middle" class="sv-wt" {F} font-size="11" font-weight="700">STOP</text>'
        else:
            c += f'<circle cx="{px + 30}" cy="{y + 30}" r="16" class="sv-w sv-k" stroke-width="3"/><circle cx="{px + 30}" cy="{y + 30}" r="6" class="sv-kf"/>'
        if i < len(etapes) - 1:
            c += f'<path class="sv-m" d="M30 {y + 60}v10" stroke-width="3"/>'
    return _svg('0 0 420 496', 'Les sept commandements du pas de tir, dans l’ordre, avec l’état de l’arme à chaque étape.', c, 'sv sv-cmd')


# ------------------------------------------------------------------ le drapeau selon l'arme
def drapeaux():
    pist = pistolet(20, 40, 0.95, drapeau=True)
    rev = ('<g transform="translate(30 40)"><path class="sv-k sv-f" d="M0 4h110v14H0z" stroke-width="4"/>'
           '<path class="sv-k" d="M20 18c-3 22-6 38-14 58h34c4-20 6-38 10-58" stroke-width="4"/>'
           '<circle cx="70" cy="34" r="16" class="sv-k sv-b" stroke-width="4"/><circle cx="70" cy="34" r="4" class="sv-kf"/>'
           '<path class="sv-o sv-k" d="M74 30l30-36h34l-8 10 8 10h-30l-26 22z" stroke-width="3"/></g>')
    air = ('<g transform="translate(6 50)"><path class="sv-k sv-f" d="M0 10h140v10H0z" stroke-width="4"/>'
           '<path class="sv-k" d="M0 20c0 20 6 34 26 50h40l-6-40 10-10" stroke-width="4"/>'
           '<path class="sv-o sv-k" d="M136 10c6-14 14-22 26-22h14l-5 8 5 8h-14c-8 0-14 4-20 10z" stroke-width="3"/></g>')
    t = [('Pistolet', 'Dans la fenêtre d’éjection, culasse ouverte.', pist),
         ('Revolver', 'Barillet ouvert, drapeau dans une chambre.', rev),
         ('Arme à air', 'Dans le canon, ou à la place du plomb.', air)]
    out = '<ul class="or-img dr3">'
    for titre, txt, d in t:
        out += (f'<li><svg viewBox="0 0 200 130" aria-hidden="true" class="sv" fill="none" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
                f'<b>{titre}</b><span>{txt}</span></li>')
    return out + '</ul>'


# ------------------------------------------------------------------ le réflexe en cas d'incident
def reflexe():
    t = [('Doigt dehors', pistolet(12, 30, 0.78) + '<path class="sv-y sv-k" d="M36 22h56c6 0 6 8 0 8H36z" stroke-width="3"/>'),
         ('Canon vers les cibles', '<circle cx="80" cy="44" r="20" class="sv-k" stroke-width="4"/><circle cx="80" cy="44" r="7" class="sv-kf"/><path class="sv-g" d="M14 44h40m-10-9 10 9-10 9" stroke-width="5"/>'),
         ('Main levée', '<path class="sv-k" d="M46 80V34c0-6 9-6 9 0v22m0-26c0-6 9-6 9 0v26m0-22c0-6 9-6 9 0v22m0-16c0-6 9-6 9 0v20c0 14-10 24-24 24h-4c-10 0-14-6-18-14l-8-16c-3-6 4-10 8-6l8 10" stroke-width="4"/>'),
         ('On attend', '<path class="sv-k" d="M56 16h48M56 78h48M62 16c0 20 36 22 36 31S62 58 62 78M98 16c0 20-36 22-36 31s36 11 36 31" stroke-width="4"/><path class="sv-y sv-k" d="M70 72c4-8 16-8 20 0z" stroke-width="2"/>')]
    out = '<ol class="reflexe">'
    for i, (titre, d) in enumerate(t):
        out += (f'<li><svg viewBox="0 0 160 96" aria-hidden="true" class="sv" fill="none" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
                f'<b>{titre}</b></li>')
    return out + '</ol>'


# ------------------------------------------------------------------ transport : arme et munitions séparées
def transport():
    c = ('<rect x="20" y="40" width="300" height="110" rx="14" class="sv-b sv-k" stroke-width="4"/><path class="sv-k" d="M140 40V26h60v14" stroke-width="4"/>'
         '<rect x="158" y="84" width="24" height="22" rx="4" class="sv-y sv-k" stroke-width="3"/><path class="sv-k" d="M162 84v-6a8 8 0 0 1 16 0v6" stroke-width="3"/>' +
         pistolet(48, 70, 0.7, drapeau=True) +
         '<rect x="400" y="70" width="140" height="80" rx="8" class="sv-b sv-k" stroke-width="4"/>'
         '<rect x="420" y="86" width="16" height="44" rx="8" class="sv-y sv-k" stroke-width="2.5"/><rect x="446" y="86" width="16" height="44" rx="8" class="sv-y sv-k" stroke-width="2.5"/><rect x="472" y="86" width="16" height="44" rx="8" class="sv-y sv-k" stroke-width="2.5"/>'
         '<rect x="498" y="98" width="24" height="22" rx="4" class="sv-y sv-k" stroke-width="3"/><path class="sv-k" d="M502 98v-6a8 8 0 0 1 16 0v6" stroke-width="3"/>'
         '<path class="sv-r" d="M345 70v80" stroke-width="4" stroke-dasharray="8 8"/>'
         f'<text x="170" y="180" text-anchor="middle" class="sv-t" {F} font-size="16" font-weight="700">L’arme vide, sous clé</text>'
         f'<text x="470" y="180" text-anchor="middle" class="sv-t" {F} font-size="16" font-weight="700">Les munitions à part</text>')
    return _svg('0 0 560 196', 'Une mallette fermée à clé avec l’arme vide et son drapeau, et à part une boîte de munitions fermée elle aussi.', c)
