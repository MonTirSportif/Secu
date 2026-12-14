"""Images du site Sécurité : picto, favicon, icônes d'application, images de partage.
Usage : python3 outils/images.py <dossier du site>
Nécessite cairocffi, fonttools, brotli et Pillow."""
import math, os, subprocess, sys
from fontTools.ttLib import TTFont

OUT = sys.argv[1]
TMP = os.environ.get('TMP', '/tmp')
fd = os.path.expanduser('~/.fonts'); os.makedirs(fd, exist_ok=True)
for n in ['barlow-condensed-latin-700-normal', 'inter-latin-500-normal']:
    f = TTFont(OUT + '/fonts/' + n + '.woff2'); f.flavor = None; f.save(fd + '/' + n + '.ttf')
subprocess.run(['fc-cache', '-f'], check=False)
import cairocffi as cairo
from PIL import Image


def rgb(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


NAVY = rgb('#1B3D8F')
ACC = rgb('#F2B705')      # couleur d'identité du site Sécurité (jaune sécurité)
ACCF = rgb('#7E6200')     # variante foncée (textes et liens)
ENCRE = rgb('#1B2430')


def rrect(cr, x, y, w, h, r):
    cr.new_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); cr.close_path()


def bouclier(cr, cx, cy, s):
    """Bouclier jaune cerclé d'encre, avec une coche : la sécurité. Centré en (cx, cy), hauteur ~ s."""
    u = s / 100.0
    cr.new_path()
    cr.move_to(cx, cy - 48 * u)
    cr.curve_to(cx + 18 * u, cy - 36 * u, cx + 32 * u, cy - 34 * u, cx + 40 * u, cy - 34 * u)
    cr.curve_to(cx + 40 * u, cy + 4 * u, cx + 30 * u, cy + 34 * u, cx, cy + 50 * u)
    cr.curve_to(cx - 30 * u, cy + 34 * u, cx - 40 * u, cy + 4 * u, cx - 40 * u, cy - 34 * u)
    cr.curve_to(cx - 32 * u, cy - 34 * u, cx - 18 * u, cy - 36 * u, cx, cy - 48 * u)
    cr.close_path()
    cr.set_source_rgb(*ACC); cr.fill_preserve()
    cr.set_source_rgb(*ENCRE); cr.set_line_width(5.5 * u); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_width(9 * u)
    cr.move_to(cx - 17 * u, cy + 1 * u); cr.line_to(cx - 4 * u, cy + 15 * u); cr.line_to(cx + 19 * u, cy - 14 * u)
    cr.set_source_rgb(*ENCRE); cr.stroke()


def picto(size):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size); cr = cairo.Context(s)
    c = size / 2; r = size * 0.43
    cr.set_line_width(size * 0.035); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_source_rgb(*NAVY)
    cr.arc(c, c, r, math.radians(-60), math.radians(235)); cr.stroke()
    bouclier(cr, c, c * 1.02, size * 0.62)
    return s


os.makedirs(OUT + '/img/app', exist_ok=True); os.makedirs(OUT + '/img/partage', exist_ok=True)
picto(256).write_to_png(OUT + '/img/picto-secu.png')
Image.open(OUT + '/img/picto-secu.png').save(OUT + '/img/picto-secu.webp', quality=90)
picto(96).write_to_png(OUT + '/img/favicon-secu.png')


def app(size, maskable=False):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, size, size); cr = cairo.Context(s)
    cr.set_source_rgb(*ACCF); cr.paint()
    k = 0.8 if maskable else 1.0
    c = size / 2; cy = size * (0.43 if not maskable else 0.45); r = size * 0.27 * k
    cr.set_source_rgb(1, 1, 1); cr.arc(c, cy, r, 0, 2 * math.pi); cr.fill()
    bouclier(cr, c, cy * 1.01, r * 1.35)
    cr.select_font_face('Barlow Condensed', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    cr.set_font_size(size * 0.11 * k); t = 'SÉCURITÉ'
    e = cr.text_extents(t); cr.set_source_rgb(1, 1, 1)
    cr.move_to(c - e[4] / 2, cy + r + size * 0.15 * k); cr.show_text(t)
    return s


app(192).write_to_png(OUT + '/img/app/icone-192.png')
app(512).write_to_png(OUT + '/img/app/icone-512.png')
app(512, maskable=True).write_to_png(OUT + '/img/app/icone-maskable-512.png')
app(180).write_to_png(OUT + '/img/app/apple-touch-icon.png')


def partage(path, kicker, title_lines):
    W, H = 1200, 630
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(s)
    cr.set_source_rgb(*rgb('#E9ECF0')); cr.paint()
    cr.set_source_rgb(*ACC); cr.rectangle(0, 0, 28, H); cr.fill()
    rrect(cr, 80, 70, 1050, 490, 36); cr.set_source_rgb(1, 1, 1); cr.fill()
    logo = cairo.ImageSurface.create_from_png(TMP + '/logo.png')
    sc = 180 / logo.get_width(); cr.save(); cr.translate(130, 105); cr.scale(sc, sc); cr.set_source_surface(logo, 0, 0); cr.paint(); cr.restore()
    cr.set_source_surface(picto(200), 880, 95); cr.paint()
    cr.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(27); cr.set_source_rgb(*ACCF); cr.move_to(130, 300); cr.show_text(kicker)
    cr.select_font_face('Barlow Condensed', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    cr.set_font_size(78); cr.set_source_rgb(*ENCRE)
    for i, l in enumerate(title_lines): cr.move_to(130, 390 + i * 82); cr.show_text(l)
    cr.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(27); cr.set_source_rgb(*rgb('#5A6676'))
    t = 'secu.montirsportif.com'; e = cr.text_extents(t); cr.move_to(1075 - e[4], 530); cr.show_text(t)
    s.write_to_png(TMP + '/partage.png')
    Image.open(TMP + '/partage.png').convert('RGB').save(path, quality=88)


Image.open(OUT + '/img/logo.png').convert('RGBA').save(TMP + '/logo.png')
PARTAGE = {
    'index': ['Le tir sportif', 'en toute sécurité'],
    'regles': ['Les règles', 'de sécurité'],
    'pas-de-tir': ['Au stand et', 'au pas de tir'],
    'incidents': ['Incidents', 'et accidents'],
    'transport': ['Transporter', 'et ranger ses armes'],
    'encadrer': ['Encadrer', 'en sécurité'],
    'reason': ['James Reason', 'et la sécurité'],
}
for k, lignes in PARTAGE.items():
    partage(OUT + '/img/partage/' + k + '.jpg', 'SÉCURITÉ · MONTIRSPORTIF', lignes)
