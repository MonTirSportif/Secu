# MonTirSportif – Sécurité

Site **secu.montirsportif.com** : les règles de sécurité du tir sportif, communes à toutes les disciplines
(au stand, en cas d’incident ou d’accident, sur la route et à la maison, pour l’encadrant).

Site statique publié par GitHub Pages, en six langues : français (racine) et `en/`, `de/`, `es/`, `it/`, `pt/`. Il suit les chartes communes
(guide.montirsportif.com/chartes.html) et part du même socle que le site Pistolet (via le site QCM).

## Couleur du site

| Identité | Texte et liens | Mode sombre |
|---|---|---|
| `#F2B705` jaune sécurité | `#7E6200` | `#F2B705` |

Ces couleurs sont déclarées dans `pistol/css/mts-commun.css` (`data-mts-site="secu"`), comme pour les autres sites.

## Modifier ou ajouter une page

Les pages de contenu sont fabriquées par un script : on ne les modifie pas à la main.

1. Modifier le texte dans `outils/pages.py` (liste `PAGES`). Pour une nouvelle page, ajouter une entrée
   et, si besoin, son image de partage dans `outils/images.py` (dictionnaire `PARTAGE`).
2. Changer `MAJ` (date de mise à jour) et `V` (version des fichiers CSS et JS) en haut de `outils/pages.py`.
3. Lancer, depuis la racine du dépôt :
   ```
   python3 outils/pages.py
   ```
   Le script réécrit les pages, `sitemap.xml`, `js/search-index.js` et la liste `PRECACHE` de `sw.js`.
4. Nouvelle page : l’ajouter au fil d’Ariane (`js/nav.js`, liste `T`) et, si elle doit y figurer, au menu
   (`MENU` dans `outils/pages.py`, 5 entrées au plus).

`a-propos.html`, `404.html` et `offline.html` sont écrites à la main.

La page **Plan du site** (`plan-du-site.html`, le sommaire du site exigé par la charte) est fabriquée par `outils/pages.py`
à partir de la liste `RUBRIQUES` : une nouvelle page doit y être ajoutée, sinon le script s’arrête et la signale.

Le **fromage suisse en 3D** de la page James Reason est ajouté dans les 6 langues par `outils/fromage3d.py`,
lancé à la fin de `outils/pages.py` (textes traduits dans ce fichier). Code source : `outils/fromage3d/fromage.js` ;
`js/fromage-3d.min.js` se reconstruit avec `cd outils/fromage3d && npm install three esbuild && node build.mjs`
(Three.js, licence MIT : `js/LICENSE-three.txt`).

## Images

`python3 outils/images.py .` redessine le picto, le favicon, les icônes de l’application et les images de partage
(nécessite `cairocffi`, `fonttools`, `brotli` et `Pillow`). Le dessin du drapeau de sécurité est dans `outils/drapeau.svg`.

## Règles de rédaction propres au site

- Chaque page qui parle de manipulation d’arme comporte un encadré **Attention**.
- Encadrés autorisés : À retenir, Attention, Bon à savoir.
- Aucune source citée ; pour la réglementation, renvoyer aux textes officiels, au club ou à la ligue.

## Les langues

Les pages françaises sont la source. `outils/traduire.py` (lancé automatiquement à la fin de `outils/pages.py`)
fabrique les dossiers `en/`, `de/`, `es/`, `it/` et `pt/` à partir des pages françaises : chaque texte (paragraphe,
titre, attribut `alt`, `title`…) est cherché dans `outils/i18n/<langue>.json`. Il écrit aussi
`js/search-index-<langue>.js`, le `sitemap.xml` avec les liens `hreflang` et complète `PRECACHE` dans `sw.js`.

Après une modification du texte français :

1. `python3 outils/pages.py` : le script indique, pour chaque langue, le nombre de textes non traduits
   (ils restent en français). `python3 outils/traduire.py --detail` les affiche.
2. `python3 outils/traduire.py --extraire` met à jour `outils/i18n/segments.json` (la liste des textes à traduire) ;
   ajouter les traductions manquantes dans les cinq fichiers `outils/i18n/<langue>.json`, puis relancer `python3 outils/pages.py`.

Les textes ajoutés par les scripts (menus, recherche, partage, écoute) passent par `__t('…')` et sont traduits
dans `js/i18n-<langue>.js`, chargé seulement par les pages traduites.
