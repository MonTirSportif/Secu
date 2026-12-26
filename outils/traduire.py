# -*- coding: utf-8 -*-
"""Versions traduites du site Sécurité (en, de, es, it, pt).
Usage : python3 outils/traduire.py          (appelé aussi à la fin de outils/pages.py)
        python3 outils/traduire.py --extraire   (liste les textes à traduire dans outils/i18n/segments.json)
Les pages françaises restent la source. Chaque texte français (paragraphe, titre, attribut alt/title…)
est cherché dans outils/i18n/<langue>.json ; un texte absent reste en français et il est signalé.
Le script écrit <langue>/*.html, js/search-index-<langue>.js, sitemap.xml (toutes les langues),
ajoute les liens hreflang aux pages françaises et complète la liste PRECACHE de sw.js."""
import json, re, os, sys, html
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DOM = 'https://secu.montirsportif.com/'
LANGS = ['en', 'de', 'es', 'it', 'pt']
LOCALE = {'fr': 'fr_FR', 'en': 'en_GB', 'de': 'de_DE', 'es': 'es_ES', 'it': 'it_IT', 'pt': 'pt_PT'}
INLANG = {'fr': 'fr-FR', 'en': 'en-GB', 'de': 'de-DE', 'es': 'es-ES', 'it': 'it-IT', 'pt': 'pt-PT'}
MULTI = ('pistol', 'prep', 'rifle', 'sq', 'iau', 'guide')   # sites qui ont les 6 langues
PAGES = ['index.html', 'plan-du-site.html', 'regles.html', 'pas-de-tir.html', 'incidents.html', 'transport.html', 'encadrer.html',
         'james-reason.html', 'james-reason-stand.html', 'james-reason-exercices.html', 'james-reason-erreurs.html', 'enfants.html', 'affiches.html', 'check-lists.html', 'fiche-presque-accident.html', 'a-propos.html', 'accessibilite.html', '404.html', 'offline.html']
INLINE = set('a b strong i em small sup sub abbr code br time kbd mark u s q cite span wbr'.split())
SVGTXT = set('text tspan title desc textpath'.split())
ATTRS = ('alt', 'title', 'aria-label', 'placeholder')
META = ('description', 'og:title', 'og:description', 'og:image:alt', 'apple-mobile-web-app-title', 'twitter:title', 'twitter:description')
LETTRE = re.compile(r'[A-Za-zÀ-ÿ]')


class Seg(HTMLParser):
    """Repère les textes à traduire : (début, fin, texte source)."""
    def __init__(self, src):
        super().__init__(convert_charrefs=False)
        self.src = src; self.lines = [0]
        for m in re.finditer('\n', src): self.lines.append(m.end())
        self.out = []; self.cur = None; self.svg = 0; self.svgt = 0; self.skip = None

    def pos(self):
        l, c = self.getpos(); return self.lines[l - 1] + c

    def flush(self, end):
        if self.cur is not None:
            a = self.cur; t = self.src[a:end]
            s = len(t) - len(t.lstrip()); e = len(t.rstrip())
            t2 = t[s:e]
            if LETTRE.search(re.sub(r'<[^>]*>|&[a-z#0-9]+;', '', t2)): self.out.append((a + s, a + e, t2))
        self.cur = None

    def attrs(self, tag, attrs):
        p = self.pos(); raw = self.get_starttag_text() or ''
        d = dict(attrs)
        names = list(ATTRS)
        if tag == 'meta' and (d.get('name') in META or d.get('property') in META): names.append('content')
        for n in names:
            v = d.get(n)
            if not v or not LETTRE.search(v): continue
            m = re.search(r'\s' + n + r'\s*=\s*("([^"]*)"|\'([^\']*)\')', raw)
            if not m: continue
            g = 2 if m.group(2) is not None else 3
            self.out.append((p + m.start(g), p + m.end(g), m.group(g)))

    def handle_starttag(self, tag, attrs):
        if self.skip: return
        self.attrs(tag, attrs)
        if tag in ('script', 'style'):
            self.flush(self.pos()); self.skip = tag; return
        if tag == 'svg':
            self.flush(self.pos()); self.svg += 1; return
        if self.svg:
            if tag in SVGTXT: self.svgt += 1
            return
        if tag in INLINE:
            if self.cur is None: self.cur = self.pos()
        else:
            self.flush(self.pos())

    def handle_startendtag(self, tag, attrs):
        if self.skip: return
        self.attrs(tag, attrs)
        if self.svg: return
        if tag not in INLINE: self.flush(self.pos())
        elif self.cur is None and tag == 'br': pass

    def handle_endtag(self, tag):
        p = self.pos()
        if self.skip:
            if tag == self.skip: self.skip = None
            return
        if tag == 'svg':
            self.svg = max(0, self.svg - 1); return
        if self.svg:
            if tag in SVGTXT: self.svgt = max(0, self.svgt - 1)
            return
        if tag not in INLINE: self.flush(p)

    def handle_data(self, d):
        if self.skip: return
        p = self.pos()
        if self.svg:
            if self.svgt and LETTRE.search(d):
                s = len(d) - len(d.lstrip()); e = len(d.rstrip())
                self.out.append((p + s, p + e, d[s:e]))
            return
        if self.cur is None:
            if d.strip(): self.cur = p + (len(d) - len(d.lstrip()))

    handle_entityref = handle_charref = lambda self, n: (setattr(self, 'cur', self.pos()) if self.cur is None and not self.skip and not self.svg else None)

    def close(self):
        super().close(); self.flush(len(self.src))


def segments(src):
    p = Seg(src); p.feed(src); p.close()
    out = sorted(set(p.out)); res = []; last = -1
    for a, b, t in out:
        if a < last: continue
        res.append((a, b, t)); last = b
    return res


def ld_names(src):
    """Noms dans les données structurées (fil d'Ariane, nom du site)."""
    return re.findall(r'"name": "([^"]+)"', ''.join(re.findall(r'<script type="application/ld\+json">(.*?)</script>', src, re.S)))


def auto(t, lg, D):
    """Textes traduits sans entrée propre : menu, lien d'évitement, adresse imprimée."""
    if 'style="--navc' in t:
        return re.sub(r'>([^<]+)</a>', lambda m: '>' + D.get(m.group(1), m.group(1)) + '</a>', t)
    m = re.match(r'(<a class="skip-link" href="#[^"]*">)([^<]+)(</a>)$', t)
    if m: return m.group(1) + D.get(m.group(2), m.group(2)) + m.group(3)
    if t.startswith('MonTirSportif – ' + DOM): return t.replace(DOM, DOM + lg + '/')
    if t in ('MonTirSportif', 'VIDE') and t not in D: return t if t == 'MonTirSportif' else None
    return None


def extraire():
    seen = ['Aller au contenu', 'Accueil', 'Les règles', 'Au stand', 'Incidents', 'À propos']; s = set(seen)
    for f in PAGES:
        src = open(f, encoding='utf-8').read()
        for a, b, t in segments(src):
            if auto(t, 'en', {}) is not None: continue
            if t not in s: s.add(t); seen.append(t)
        for n in ld_names(src):
            if n not in s: s.add(n); seen.append(n)
    json.dump(seen, open('outils/i18n/segments.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(len(seen), 'textes,', sum(len(x) for x in seen), 'caractères')


def url_page(f, lg):
    return DOM + ('' if lg == 'fr' else lg + '/') + ('' if f == 'index.html' else f)


def alternates(f):
    l = [f'<link rel="alternate" hreflang="{g}" href="{url_page(f, g)}">' for g in ['fr'] + LANGS]
    l.append(f'<link rel="alternate" hreflang="x-default" href="{url_page(f, "fr")}">')
    return ''.join(l)


def ajoute_hreflang(src, f):
    src = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', src)
    if f in ('404.html', 'offline.html'): return src
    if '<link rel="canonical"' in src:
        return re.sub(r'(<link rel="canonical" href="[^"]*">)', lambda m: m.group(1) + '\n' + alternates(f), src, count=1)
    return src.replace('</head>', alternates(f) + '\n</head>', 1)


AUTRES = None


def autre_site(m, lg):
    """Lien vers un autre site MonTirSportif : version dans la langue si elle existe."""
    site, path = m.group(1), m.group(2)
    if site not in MULTI or path.startswith(('fonts/', 'css/', 'js/', 'img/', 'en/', 'de/', 'es/', 'it/', 'pt/')):
        return m.group(0)
    loc = os.path.join(ROOT, '..', site, lg, path.split('#')[0] or 'index.html')
    if site in ('iau', 'guide') or os.path.exists(loc):
        return f'https://{site}.montirsportif.com/{lg}/{path}'
    return m.group(0)


def hors_index(s):
    """Traductions hors de Google (décision du 26 décembre 2026) : elles restent en ligne, mais portent « noindex » et n'entrent pas dans sitemap.xml."""
    if re.search(r'<meta[^>]*name="robots"', s): return s
    return re.sub(r'(<meta charset="?[^>]*>)', r'\1<meta name="robots" content="noindex, follow">', s, count=1, flags=re.I)


def traduire_page(f, lg, D, manque):
    src = open(f, encoding='utf-8').read()
    segs = segments(src)
    out = []; last = 0
    for a, b, t in segs:
        tr = D.get(t)
        if tr is None: tr = auto(t, lg, D)
        if tr is None:
            manque.add(t); tr = t
        out.append(src[last:a]); out.append(tr); last = b
    out.append(src[last:]); s = ''.join(out)
    # données structurées
    def ld(m):
        j = m.group(1)
        j = re.sub(r'"name": "([^"]+)"', lambda n: '"name": ' + json.dumps(D.get(n.group(1), n.group(1)), ensure_ascii=False), j)
        j = j.replace('"inLanguage": "fr-FR"', f'"inLanguage": "{INLANG[lg]}"')
        j = re.sub(r'"(item|url)": "https://secu\.montirsportif\.com/([^"]*)"', lambda n: f'"{n.group(1)}": "{DOM}{lg}/{n.group(2)}"' if n.group(1) == 'item' else n.group(0), j)
        return '<script type="application/ld+json">' + j + '</script>'
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)
    s = s.replace('<html lang="fr"', f'<html lang="{lg}"', 1)
    s = s.replace('content="fr_FR"', f'content="{LOCALE[lg]}"')
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url_page(f, lg)}">', s)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url_page(f, lg)}">', s)
    s = ajoute_hreflang(s, f)

    # chemins : pages du site dans le même dossier, le reste à la racine
    def rel(m):
        attr, q, v = m.group(1), m.group(2), m.group(3)
        if re.match(r'^(https?:|mailto:|tel:|#|data:|javascript:|\.\./|/)', v) or v == '':
            return m.group(0)
        p = v.split('#')[0].split('?')[0]
        if p.endswith('.html') and os.path.basename(p) in PAGES and '/' not in p:
            return m.group(0)
        return f'{attr}={q}../{v}{q}'
    s = re.sub(r'\b(href|src|srcset|data-src|content)=(["\'])([^"\']*)\2', lambda m: rel(m) if m.group(1) != 'content' else m.group(0), s)
    s = s.replace('<use href="img/', '<use href="../img/')
    s = re.sub(r'https://(pistol|prep|rifle|sq|iau|guide)\.montirsportif\.com/([^"\'\s<>)]*)', lambda m: autre_site(m, lg), s)
    # scripts : dictionnaire de l'interface, puis index de recherche de la langue
    first = re.search(r'<script src="\.\./js/(share|nav|search|listen)\.js', s)
    if first: s = s[:first.start()] + f'<script src="../js/i18n-{lg}.js?v={VJ}"></script>\n' + s[first.start():]
    s = re.sub(r'<script src="\.\./js/search\.js(\?[^"]*)?" data-base="[^"]*">',
               lambda m: f'<script src="../js/search.js{m.group(1) or ""}" data-base="../" data-index="js/search-index-{lg}.js">', s)
    s = hors_index(s)
    os.makedirs(lg, exist_ok=True)
    open(os.path.join(lg, f), 'w', encoding='utf-8').write(s)
    return s


def txt(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()


def index_recherche(lg, pages):
    idx = []
    for f, s in pages.items():
        if f in ('404.html', 'offline.html'): continue
        h1 = txt((re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S) or [None, ''])[1])
        desc = html.unescape((re.search(r'<meta name="description" content="([^"]*)"', s) or [None, ''])[1])
        idx.append({'u': f'{lg}/{f}', 't': h1, 'p': 'Page', 'x': desc})
        for m in re.finditer(r'<section id="([^"]+)"[^>]*>(.*?)</section>', s, re.S):
            body = m.group(2); h2 = re.search(r'<h2[^>]*>(.*?)</h2>', body, re.S)
            if not h2: continue
            rest = body[h2.end():]
            idx.append({'u': f'{lg}/{f}#{m.group(1)}', 't': txt(h2.group(1)), 'p': h1, 'x': txt(rest)[:220]})
    open(f'js/search-index-{lg}.js', 'w', encoding='utf-8').write('window.MTS_IDX=' + json.dumps(idx, ensure_ascii=False) + ';\n')


def sitemap():
    maj = re.search(r'<lastmod>([^<]+)</lastmod>', open('sitemap.xml', encoding='utf-8').read())
    maj = maj.group(1) if maj else ''
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    for f in PAGES:
        if f in ('404.html', 'offline.html'): continue
        sm += f'  <url><loc>{url_page(f, "fr")}</loc><lastmod>{maj}</lastmod></url>\n'   # traductions : hors_index()
    open('sitemap.xml', 'w', encoding='utf-8').write(sm + '</urlset>\n')


def precache():
    sw = open('sw.js', encoding='utf-8').read()
    m = re.search(r'var PRECACHE = \[([\s\S]*?)\];', sw)
    items = [x for x in re.findall(r'"([^"]+)"', m.group(1)) if not re.match(r'(en|de|es|it|pt)/|js/(i18n|search-index)-', x)]
    for g in LANGS:
        items += [f'{g}/' ] + [f'{g}/{f}' for f in PAGES if f not in ('404.html',)] + [f'js/i18n-{g}.js?v={VJ}', f'js/search-index-{g}.js']
    sw = sw.replace(m.group(0), 'var PRECACHE = [\n' + ',\n'.join(f'  "{u}"' for u in items) + '\n];')
    open('sw.js', 'w', encoding='utf-8').write(sw)


VJ = (re.search(r"js/nav\.js\?v=([^\"']+)", open('index.html', encoding='utf-8').read()) or [None, '1'])[1]

if __name__ == '__main__':
    if '--extraire' in sys.argv:
        extraire(); sys.exit()
    for f in PAGES:
        s = open(f, encoding='utf-8').read(); s2 = ajoute_hreflang(s, f)
        if s2 != s: open(f, 'w', encoding='utf-8').write(s2)
    for lg in LANGS:
        p = os.path.join('outils', 'i18n', lg + '.json')
        D = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
        manque = set(); pages = {}
        for f in PAGES: pages[f] = traduire_page(f, lg, D, manque)
        index_recherche(lg, pages)
        print(lg, len(pages), 'pages ;', len(manque), 'textes non traduits')
        if manque and '--detail' in sys.argv:
            for t in sorted(manque)[:40]: print('   ', t[:100])
    sitemap(); precache()
