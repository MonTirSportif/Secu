# -*- coding: utf-8 -*-
"""Fabrique les pages du site Sécurité (secu.montirsportif.com).
Usage : python3 outils/pages.py   (depuis la racine du dépôt)
Chaque page est décrite plus bas (PAGES) : titre, description, sections.
Le script écrit les pages HTML, sitemap.xml, js/search-index.js et la liste PRECACHE de sw.js."""
import json, re, html, os

DOM = 'https://secu.montirsportif.com/'
SITE = 'Sécurité'
ACC = '#7E6200'          # couleur des liens et accents (variante foncée du jaune sécurité)
MAJ = ('2026-12-15', '15 décembre 2026')
V = '20261215plan'       # version des fichiers CSS et JS (à changer à chaque modification)

MENU = [('index.html', 'Accueil'), ('regles.html', 'Les règles'), ('pas-de-tir.html', 'Au stand'),
        ('incidents.html', 'Incidents'), ('a-propos.html', 'À propos')]

ATT_ICO = ('<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/>'
           '<line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>')
EXT = '<span aria-hidden="true"> ↗</span><span class="sr"> (autre site MonTirSportif)</span>'


def attention(txt):
    return f'<div class="enc-att" role="note"><p class="enc-t">{ATT_ICO}Attention</p>{txt}</div>'


def retenir(txt):
    return f'<div class="enc-ret" role="note"><p class="enc-t">À retenir</p>{txt}</div>'


def savoir(txt):
    return f'<div class="enc-bas" role="note"><p class="enc-t">Bon à savoir</p>{txt}</div>'


def ul(*items):
    return '<ul class="check">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def ext(url, txt):
    return f'<a href="{url}">{txt}{EXT}</a>'


def carte(ico, titre, txt):
    return f'<div class="card"><h3><svg class="h3i" aria-hidden="true"><use href="img/icones.svg#i-{ico}"/></svg>{titre}</h3>{txt}</div>'


def acces(href, ico, titre, txt):
    return (f'<a class="card acces" href="{href}"><h3><svg class="h3i" aria-hidden="true"><use href="img/icones.svg#i-{ico}"/></svg>{titre}</h3>'
            f'<p>{txt}</p></a>')


# ---------------------------------------------------------------- contenus
REGLES_OR = ('<ol class="or">'
             '<li><b>Une arme est toujours considérée comme chargée.</b><span>Même si vous venez de la vider, même si on vous dit qu’elle est vide.</span></li>'
             '<li><b>Elle n’est jamais dirigée vers quelqu’un.</b><span>Le canon reste tourné vers les cibles ou vers le sol, chargée ou non.</span></li>'
             '<li><b>Le doigt reste hors de la détente.</b><span>Il ne s’y pose qu’au moment de tirer, l’arme dirigée vers la cible.</span></li>'
             '<li><b>On vérifie avant de manipuler.</b><span>Chambre vide, à l’œil et au toucher, drapeau de sécurité en place.</span></li>'
             '</ol>')

PAGES = []

# ---- Accueil
PAGES.append(dict(
    f='index.html', h1='Le tir sportif en toute sécurité', kicker='Sécurité · Tir sportif', partage='index',
    titre='Le tir sportif en toute sécurité – Sécurité – MonTirSportif',
    desc='Les règles de sécurité du tir sportif : règles d’or, conduite au stand, incidents de tir, accidents, transport et rangement des armes, encadrement.',
    lead='Le tir sportif est l’un des sports les plus sûrs, parce que chacun applique les mêmes règles, à chaque séance. Ce site les rassemble pour toutes les disciplines : pistolet, carabine, arbalète, TAR, école de tir.',
    accueil=True,
    sections=[
        ('regles-or', 'L’essentiel', 'Les quatre règles d’or',
         '<p>Elles valent pour toutes les armes, au stand comme à la maison. Si vous ne retenez qu’une chose, retenez celles-ci.</p>' + REGLES_OR +
         '<p><a class="dop-btn" href="regles.html">Toutes les règles de sécurité</a></p>'),
        ('commencer', 'Par où commencer', 'Choisissez votre besoin',
         '<div class="grid3 acces-g">' +
         acces('regles.html', 'shieldcheck', 'Les règles', 'Les règles d’or, ce qu’on fait toujours, ce qu’on ne fait jamais, les protections.') +
         acces('pas-de-tir.html', 'stand', 'Au stand', 'De l’arrivée au départ : le poste, le drapeau, les commandements, les cibles.') +
         acces('incidents.html', 'medkit', 'Incidents et accidents', 'L’arme ne tire pas : le bon réflexe. Un accident : protéger, alerter, secourir.') +
         acces('transport.html', 'bag', 'Transport et rangement', 'Du domicile au stand, puis à la maison : mallette, munitions, coffre.') +
         acces('encadrer.html', 'coach', 'Encadrer', 'Pour l’encadrant : accueillir un débutant, diriger le pas de tir, réagir.') +
         acces('https://qcm.montirsportif.com/qcm-fftir.html', 'check', 'Vous tester', 'Le QCM de sécurité de la FFTir, sur le site QCM, avec votre score.') +
         '</div>'),
        ('aller-plus-loin', 'Par discipline', 'Pour aller plus loin',
         '<p>Chaque site MonTirSportif détaille la sécurité propre à sa discipline.</p>' +
         ul('<a href="james-reason.html">James Reason et la sécurité : comprendre pourquoi les accidents arrivent</a>',
            ext('https://pistol.montirsportif.com/infos-pratiques.html', 'Le pistolet : sécurité et vocabulaire'),
            ext('https://rifle.montirsportif.com/securite.html', 'La carabine : sécurité'),
            ext('https://iau.montirsportif.com/securite.html', 'L’arbalète : sécurité'),
            ext('https://tar.montirsportif.com/securite-pas-de-tir.html', 'Le TAR : sécurité et gestion du pas de tir'),
            ext('https://edt.montirsportif.com/parents-demarrer.html', 'L’école de tir : bien démarrer'),
            ext('https://handi.montirsportif.com/accueillir-et-encadrer.html', 'Le handi-tir : accueillir et encadrer'),
            ext('https://club.montirsportif.com/stand-et-encadrement.html', 'Le club : le stand et l’encadrement'),
            ext('https://guide.montirsportif.com/', 'Le guide : toutes les pages sur la sécurité')) +
         attention('<p>Ce site rappelle les bonnes pratiques. Au stand, ce sont le règlement intérieur de votre club et les consignes de l’encadrant qui s’appliquent. En cas de doute, demandez avant d’agir.</p>')),
    ]))

# ---- Les règles
PAGES.append(dict(
    f='regles.html', h1='Les règles de sécurité', kicker='Pour tous les tireurs', partage='regles', parent='index.html', menu='regles.html',
    titre='Les règles de sécurité – Sécurité – MonTirSportif',
    desc='Les règles de sécurité du tir sportif : les quatre règles d’or, ce qu’on fait toujours, ce qu’on ne fait jamais, les protections et les mots à connaître.',
    lead='Ces règles sont les mêmes dans tous les clubs et pour toutes les armes. Elles deviennent vite des réflexes : appliquez-les à chaque séance, même seul, même avec une arme à air.',
    sections=[
        ('regles-or', 'L’essentiel', 'Les quatre règles d’or', REGLES_OR +
         retenir('<p>Une arme ne blesse personne si elle n’est jamais dirigée vers quelqu’un. C’est la règle qui protège quand toutes les autres ont été oubliées.</p>')),
        ('toujours', 'Les bons gestes', 'Ce qu’on fait toujours',
         ul('Vérifier le bon état de son arme avant la séance.',
            'Garder l’arme dirigée vers les cibles dès qu’elle est sortie de sa mallette.',
            'Demander l’accord de son propriétaire avant de toucher une arme qui n’est pas la sienne.',
            'Laisser le drapeau de sécurité en place tant qu’on ne tire pas.',
            'Mettre l’arme en sécurité à chaque arrêt des tirs.',
            'Obéir tout de suite aux commandements de l’encadrant, en particulier à « Stop ».',
            'Signaler tout comportement dangereux, même celui d’un tireur expérimenté.')),
        ('jamais', 'Les interdits', 'Ce qu’on ne fait jamais',
         ul('Viser ou faire un exercice à blanc en dehors du pas de tir, sauf zone prévue pour cela.',
            'Laisser une arme sans surveillance.',
            'Se déplacer avec une arme à la main, vide ou approvisionnée.',
            'Aller aux cibles tant que le pas de tir est actif.',
            'Regarder dans le canon pour vérifier qu’il est vide.',
            'Tirer après avoir bu de l’alcool ou pris un médicament qui diminue la vigilance.',
            'Manger, boire ou fumer sur le pas de tir.')),
        ('protections', 'Se protéger', 'Les protections',
         ul('<b>Les yeux :</b> des lunettes de tir protègent des éclats, des étuis éjectés et des retours de plomb. Elles sont obligatoires dans de nombreuses disciplines.',
            '<b>Les oreilles :</b> casque ou bouchons dès qu’on tire avec de la poudre, pour le tireur comme pour les spectateurs. Le bruit abîme l’oreille sans prévenir, et sans retour possible.',
            '<b>Le plomb :</b> les projectiles et les fumées contiennent du plomb. Lavez-vous les mains après le tir, avant de manger, de boire ou de fumer.',
            '<b>La tenue :</b> des chaussures fermées, et un vêtement fermé au col quand des étuis chauds peuvent être éjectés.') +
         savoir('<p>Les enfants et les femmes enceintes sont plus sensibles au plomb. Au stand, privilégiez l’aération et le nettoyage humide plutôt que le balai.</p>')),
        ('vocabulaire', 'Les mots', 'Quelques mots à connaître',
         '<dl class="voc">'
         '<dt>Approvisionnée</dt><dd>Des munitions sont dans le chargeur ou le magasin, mais pas dans la chambre.</dd>'
         '<dt>Chargée</dt><dd>Une cartouche ou un plomb est dans la chambre : l’arme peut tirer.</dd>'
         '<dt>Mise en sécurité</dt><dd>Arme déchargée, chargeur retiré, culasse ou mécanisme ouvert, drapeau de sécurité en place.</dd>'
         '<dt>Drapeau de sécurité</dt><dd>Témoin orange fluo glissé dans la chambre ou le canon : il montre de loin que l’arme est vide.</dd>'
         '<dt>Incident de tir</dt><dd>Le coup ne part pas, ou l’arme fonctionne mal.</dd>'
         '<dt>Long feu</dt><dd>Cartouche percutée qui part avec du retard. C’est pour cela qu’on attend, arme vers les cibles.</dd>'
         '<dt>Pas de tir actif</dt><dd>Les tirs sont autorisés : personne ne va devant la ligne de tir.</dd>'
         '</dl>' +
         '<p>Pour vérifier vos connaissances : ' + ext('https://qcm.montirsportif.com/qcm-fftir.html', 'le QCM de sécurité de la FFTir') + '.</p>'),
    ]))

# ---- Au stand
PAGES.append(dict(
    f='pas-de-tir.html', h1='Au stand et au pas de tir', kicker='De l’arrivée au départ', partage='pas-de-tir', parent='index.html', menu='pas-de-tir.html',
    titre='Au stand et au pas de tir – Sécurité – MonTirSportif',
    desc='La sécurité au stand de tir : arrivée, sortir l’arme au poste, drapeau de sécurité, charger et décharger, les commandements, aller aux cibles en sécurité.',
    lead='Au stand, la sécurité suit un ordre simple : l’arme reste dans sa mallette jusqu’au poste, ne sort que vers les cibles, et y retourne mise en sécurité. Voici chaque étape.',
    sections=[
        ('arrivee', 'Avant de tirer', 'L’arrivée au stand',
         ul('Présentez-vous à l’encadrant ou au responsable du pas de tir, avec votre licence.',
            'Prenez connaissance du règlement intérieur affiché au stand.',
            'Gardez votre arme dans sa mallette ou sa housse fermée jusqu’au poste de tir.',
            'Installez votre poste : protections, matériel, munitions à portée de main.')),
        ('au-poste', 'Le poste de tir', 'Sortir et poser son arme',
         ul('Posez la mallette sur la table, ou au sol pour le tir couché, ouverture tournée de façon que le canon soit dirigé vers les cibles.',
            'Sortez l’arme seulement quand l’encadrant l’autorise, canon vers les cibles. Si la mallette est mal orientée, faites-la pivoter plutôt que de tourner l’arme.',
            'Vérifiez qu’elle est vide et que le drapeau de sécurité est en place.',
            'Entre deux séries, posez l’arme sur la table, canon vers les cibles, jamais vers le voisin.')),
        ('drapeau', 'La preuve que l’arme est vide', 'Le drapeau de sécurité',
         '<figure class="schema">' + open(os.path.join(os.path.dirname(__file__), 'drapeau.svg'), encoding='utf-8').read() +
         '<figcaption>Le drapeau orange dépasse de la fenêtre d’éjection : tout le monde voit, de loin, que la chambre est vide.</figcaption></figure>' +
         '<p>Ce témoin orange fluo est glissé dans la chambre, ou dans le canon pour un revolver ou une arme à air. Il reste en place dès que l’arme est sortie, sauf pendant le tir. Il permet à l’encadrant de vérifier tout le pas de tir d’un seul regard.</p>'),
        ('charger-decharger', 'Les manipulations', 'Charger, décharger, mettre en sécurité',
         '<div class="grid3">' +
         carte('target', 'Charger', '<p>Uniquement au poste, au commandement « Chargez », l’arme dirigée vers les cibles.</p>') +
         carte('ban', 'Décharger', '<p>Retirer le chargeur, ouvrir la culasse ou le barillet, vérifier la chambre à l’œil et au toucher.</p>') +
         carte('shieldcheck', 'Mettre en sécurité', '<p>Arme déchargée, ouverte, drapeau en place, posée canon vers les cibles.</p>') +
         '</div>' +
         '<p>On met l’arme en sécurité à chaque arrêt des tirs, au commandement, en fin de séance, et avant tout réglage, nettoyage, transport ou rangement.</p>'),
        ('commandements', 'À l’écoute', 'Les commandements',
         '<p>L’encadrant dirige le pas de tir à la voix. Chaque commandement appelle un geste précis.</p>'
         '<table class="tab"><caption>Les commandements et ce que fait le tireur</caption><thead><tr><th scope="col">Commandement</th><th scope="col">Ce que vous faites</th></tr></thead><tbody>'
         '<tr><th scope="row">« Le pas de tir est actif »</th><td>Plus personne ne va devant la ligne de tir.</td></tr>'
         '<tr><th scope="row">« Sortez vos armes »</th><td>Vous sortez l’arme de la mallette, canon vers les cibles, drapeau en place.</td></tr>'
         '<tr><th scope="row">« Chargez »</th><td>Vous retirez le drapeau et chargez l’arme, canon vers les cibles.</td></tr>'
         '<tr><th scope="row">« Tirez » ou « Commencez »</th><td>Vous pouvez tirer.</td></tr>'
         '<tr><th scope="row">« Stop »</th><td>Vous cessez le tir immédiatement, doigt hors de la détente, canon vers les cibles. Puis vous attendez.</td></tr>'
         '<tr><th scope="row">« Déchargez »</th><td>Vous déchargez, ouvrez l’arme et remettez le drapeau.</td></tr>'
         '<tr><th scope="row">« Le pas de tir est inactif »</th><td>Toutes les armes sont en sécurité : on peut aller aux cibles.</td></tr>'
         '</tbody></table>' +
         retenir('<p>Tout le monde peut crier « Stop » s’il voit un danger : une personne devant la ligne, une arme mal dirigée. Chacun cesse alors le tir aussitôt.</p>')),
        ('cibles', 'Entre deux séries', 'Aller aux cibles',
         ul('Attendez le commandement « Le pas de tir est inactif ».',
            'Vérifiez que toutes les armes de la ligne sont posées, ouvertes, drapeau en place.',
            'Ne touchez à aucune arme tant que quelqu’un est devant la ligne de tir.',
            'Sur un stand à rameneurs de cibles, le pas de tir reste actif : on ne passe jamais devant la ligne.')),
        ('depart', 'En fin de séance', 'Ranger et partir',
         ul('Mettez votre arme en sécurité, puis faites-la vérifier si votre club le demande.',
            'Rangez-la dans sa mallette, drapeau en place, munitions à part.',
            'Ramassez vos étuis seulement quand l’encadrant l’autorise.',
            'Lavez-vous les mains avant de manger ou de boire.') +
         attention('<p>Une arme n’est jamais laissée sur un poste sans surveillance, même quelques instants. Si vous devez vous éloigner, rangez-la ou confiez-la à l’encadrant.</p>')),
    ]))

# ---- Incidents et accidents
PAGES.append(dict(
    f='incidents.html', h1='Incidents et accidents', kicker='Le bon réflexe', partage='incidents', parent='index.html', menu='incidents.html',
    titre='Incidents de tir et accidents – Sécurité – MonTirSportif',
    desc='Que faire quand l’arme ne tire pas, en cas de long feu ou d’accident au stand : le réflexe du tireur, le rôle de l’encadrant, protéger, alerter, secourir.',
    lead='La plupart des incidents sont sans gravité : un coup qui ne part pas, une munition défectueuse. Ils deviennent dangereux quand on se précipite. Le réflexe est toujours le même : arrêter, garder l’arme vers les cibles, appeler.',
    sections=[
        ('incident', 'L’arme ne tire pas', 'Le réflexe du tireur',
         '<ol class="etapes">'
         '<li><b>Arrêtez votre geste</b> et sortez le doigt de la détente.</li>'
         '<li><b>Gardez le canon vers les cibles</b>, sans tourner l’arme pour regarder.</li>'
         '<li><b>Levez la main libre</b> pour appeler l’encadrant.</li>'
         '<li><b>Attendez</b> dans votre position, sans démonter ni forcer.</li>'
         '</ol>' +
         attention('<p>Ne regardez jamais dans le canon, ne soufflez pas dedans, n’y glissez rien. Une cartouche peut encore partir quelques secondes après la percussion : c’est le long feu.</p>')),
        ('encadrant', 'Pour l’encadrant', 'Le rôle de l’encadrant',
         ul('Il rassure le tireur et agit sans geste brusque.',
            'Il ne passe jamais la main devant la bouche du canon.',
            'Il retire le chargeur, ouvre l’arme, vérifie que la chambre est vide et met le drapeau.',
            'Il cherche la cause : la munition, ou une pièce de l’arme.',
            'Si la réparation est impossible sur place, l’arme repart en mallette. Elle ne tire plus avant d’avoir été vérifiée.')),
        ('air', 'Air comprimé', 'Les armes à air et à CO2',
         ul('Un plomb coincé se traite comme une cartouche : arme vers les cibles, on appelle l’encadrant.',
            'Ne démontez jamais un cylindre ou un réservoir sous pression.',
            'Les cylindres portent une date limite d’utilisation : au-delà, on ne les remplit plus et on ne les utilise plus.',
            'Une fuite d’air ou un sifflement : arrêtez le tir et signalez-le.')),
        ('accident', 'Protéger, alerter, secourir', 'En cas d’accident',
         '<div class="steps grid3">' +
         carte('ban', 'Protéger', '<p>Arrêt immédiat des tirs. Les armes sont mises en sécurité et laissées sur place. On fait évacuer le pas de tir et on demande s’il y a un médecin ou un secouriste.</p>') +
         carte('alert', 'Alerter', '<p>Quelqu’un reste près du blessé, un autre appelle les secours et fait baliser leur accès au stand.</p>') +
         carte('medkit', 'Secourir', '<p>On prend la trousse de secours. On ne déplace pas la victime sauf danger. On n’essaie pas de retirer le projectile. On comprime une plaie qui saigne.</p>') +
         '</div>' +
         '<h3>Ce que vous dites aux secours</h3>' +
         ul('Le numéro d’où vous appelez.', 'Ce qui s’est passé.', 'Le lieu précis, et comment entrer dans le stand.',
            'Le nombre de blessés et leur état.', 'Les gestes déjà faits.') +
         retenir('<p>Laissez les secours raccrocher en premier : ils peuvent avoir encore des questions ou des consignes à vous donner.</p>')),
        ('numeros', 'À afficher au stand', 'Les numéros d’urgence',
         '<ul class="num">'
         '<li><b>15</b><span>SAMU, urgence médicale</span></li>'
         '<li><b>17</b><span>Police ou gendarmerie</span></li>'
         '<li><b>18</b><span>Pompiers</span></li>'
         '<li><b>112</b><span>Numéro d’urgence européen, depuis un portable</span></li>'
         '<li><b>114</b><span>Par SMS ou application, pour les personnes sourdes, malentendantes ou qui ne peuvent pas parler</span></li>'
         '</ul>'),
        ('apres', 'Après l’accident', 'Après l’accident',
         ul('Les personnes et les armes concernées restent sur place jusqu’à l’arrivée des secours ou des forces de l’ordre.',
            'Le président du club est prévenu sans attendre.',
            'Le club déclare l’accident à son assurance et à sa ligue.',
            'L’équipe reprend ensuite ce qui s’est passé, pour éviter que cela recommence : voir <a href="james-reason-erreurs.html#au-club">la méthode de James Reason</a>.') +
         savoir('<p>Un exercice d’alerte de temps en temps au club permet de savoir qui appelle, où est la trousse et par où arrivent les secours.</p>')),
    ]))

# ---- Transport et rangement
PAGES.append(dict(
    f='transport.html', h1='Transporter et ranger ses armes', kicker='Du domicile au stand', partage='transport', parent='index.html',
    titre='Transporter et ranger ses armes – Sécurité – MonTirSportif',
    desc='Transporter son arme jusqu’au stand et la ranger chez soi en sécurité : mallette, munitions à part, licence, coffre-fort, entretien et nettoyage.',
    lead='La sécurité ne s’arrête pas à la porte du stand. Sur la route et à la maison, l’arme doit rester vide, enfermée et hors de portée de ceux qui n’ont pas à la toucher.',
    sections=[
        ('transport', 'Sur la route', 'Transporter son arme',
         ul('L’arme voyage vide, dans une mallette ou une housse fermée, de préférence à clé.',
            'Les munitions voyagent à part, dans leur boîte.',
            'Gardez sur vous votre licence de l’année et, selon l’arme, son autorisation de détention.',
            'Allez directement au stand : ne laissez jamais l’arme dans une voiture sans surveillance.',
            'La mallette reste discrète : pas d’autocollant qui signale son contenu.')),
        ('maison', 'À la maison', 'Ranger chez soi',
         ul('Rangez l’arme dans un coffre-fort ou une armoire forte, fermé à clé.',
            'Rangez les munitions séparément, sous clé elles aussi.',
            'Gardez les clés et les codes hors de portée des enfants et des visiteurs.',
            'Ne laissez jamais une arme, même à air, à la vue de tous ou à portée d’un enfant.')),
        ('entretien', 'L’entretien', 'Nettoyer et régler en sécurité',
         ul('Commencez toujours par mettre l’arme en sécurité, et retirez toutes les munitions de la pièce.',
            'Travaillez dans un endroit aéré, loin de toute nourriture.',
            'Portez des gants pour les produits et les résidus de plomb.',
            'Après un démontage, faites vérifier l’arme si vous avez un doute sur le remontage.')),
        ('air-co2', 'Air comprimé', 'Les cylindres d’air et de CO2',
         ul('Transportez les cylindres protégés des chocs et de la chaleur.',
            'Ne les laissez pas au soleil, ni dans une voiture en été.',
            'Respectez la date limite gravée sur le cylindre.',
            'Remplissez-les avec un matériel adapté, sans dépasser la pression indiquée.')) ,
        ('reglementation', 'Les textes', 'La réglementation',
         '<p>Le transport, la détention et le rangement des armes sont encadrés par la loi. Les règles dépendent de la catégorie de l’arme et changent régulièrement.</p>' +
         attention('<p>Seuls les textes officiels font foi. Avant d’acheter, de transporter ou de prêter une arme, renseignez-vous auprès de votre club ou de votre ligue.</p>')),
    ]))

# ---- Encadrer
PAGES.append(dict(
    f='encadrer.html', h1='Encadrer en sécurité', kicker='Pour l’encadrant', partage='encadrer', parent='index.html',
    titre='Encadrer en sécurité – Sécurité – MonTirSportif',
    desc='Le rôle de l’encadrant pour la sécurité au stand : accueillir un débutant, diriger le pas de tir, surveiller, réagir à un incident, fermer la séance.',
    lead='L’encadrant est le garant de la sécurité sur le pas de tir. Il prévient plus qu’il ne corrige : un pas de tir bien préparé et bien dirigé est un pas de tir calme.',
    sections=[
        ('role', 'Le principe', 'Le rôle de l’encadrant',
         ul('Il veille à la sécurité de tous, tireurs et visiteurs.',
            'Il intervient dès qu’un comportement est dangereux, calmement et fermement.',
            'Il peut interdire le tir à une personne, et il en informe alors le président du club.',
            'Il reste disponible : il ne tire pas pendant qu’il dirige le pas de tir.')),
        ('debutant', 'La première fois', 'Accueillir un débutant',
         '<ol class="etapes">'
         '<li>Présentez le stand : la ligne de tir, les postes, la sortie, la trousse de secours.</li>'
         '<li>Expliquez les quatre règles d’or, avec l’arme en main, vide et drapeau en place.</li>'
         '<li>Montrez la mise en sécurité et faites-la refaire.</li>'
         '<li>Expliquez les commandements, en particulier « Stop ».</li>'
         '<li>Restez à côté du débutant pendant ses premiers tirs, une arme et une munition à la fois.</li>'
         '</ol>' +
         savoir('<p>Pour les enfants de l’école de tir et les tireurs en situation de handicap, voir ' +
                ext('https://edt.montirsportif.com/parents-demarrer.html', 'l’école de tir') + ' et ' +
                ext('https://handi.montirsportif.com/accueillir-et-encadrer.html', 'accueillir et encadrer en handi-tir') + '.</p>')),
        ('diriger', 'Pendant la séance', 'Diriger le pas de tir',
         ul('Annoncez chaque phase par un commandement clair, à voix forte.',
            'Vérifiez d’un regard les drapeaux et la direction des canons avant chaque « Le pas de tir est inactif ».',
            'Placez les débutants là où vous les voyez bien.',
            'Limitez le nombre de tireurs à ce que vous pouvez surveiller.') +
         '<p>Les commandements et ce qu’ils demandent au tireur : <a href="pas-de-tir.html#commandements">les commandements</a>.</p>'),
        ('reagir', 'Quand ça ne va pas', 'Réagir',
         ul('<b>Un geste dangereux :</b> « Stop », puis vous expliquez calmement, à l’écart.',
            '<b>Un incident de tir :</b> voir <a href="incidents.html#encadrant">le rôle de l’encadrant</a>.',
            '<b>Un accident :</b> <a href="incidents.html#accident">protéger, alerter, secourir</a>.')),
        ('fermer', 'En fin de séance', 'Fermer la séance',
         ul('Faites mettre toutes les armes en sécurité et vérifiez-les.',
            'N’autorisez le ramassage des étuis et l’accès aux cibles qu’une fois toutes les armes rangées ou posées en sécurité.',
            'Vérifiez qu’aucune munition ni arme n’est oubliée au poste.',
            'Notez tout incident dans le registre du club. Pour en tirer des leçons, voir <a href="james-reason.html">James Reason et la sécurité</a>.') +
         attention('<p>L’affichage obligatoire du stand, le règlement intérieur et la trousse de secours doivent être en place avant la séance. Voir ' +
                   ext('https://club.montirsportif.com/juridique.html', 'l’affichage obligatoire dans les stands') + '.</p>')),
    ]))

# ---- Schémas du fromage suisse (page James Reason)
def fromage(uid, titre, desc, labels, aligne=True, arret=None, legende_fin='Accident', danger='Danger'):
    """Tranches de fromage numérotées (la légende est écrite en HTML sous le schéma, lisible sur téléphone).
    aligne : un trou commun sur la ligne du danger. arret : indice de la tranche qui arrête le danger."""
    n = len(labels); dx = 92; x0 = 112; top = 46; h = 200; w = 52; yl = top + 0.62 * h + 11
    W = x0 + (n - 1) * dx + w + 175; H = top + h + 80
    autres = [[(0.22, 13), (0.88, 11)], [(0.16, 12), (0.40, 11)], [(0.32, 11), (0.86, 13)], [(0.18, 13), (0.90, 10)], [(0.30, 12), (0.84, 12)]]
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="{uid}-t {uid}-d" class="fs" stroke-linejoin="round">',
         f'<title id="{uid}-t">{titre}</title><desc id="{uid}-d">{desc}</desc>',
         f'<defs><marker id="{uid}-m" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" class="fs-af"/></marker></defs>']
    for i in range(n):
        x = x0 + i * dx; c = x + w / 2
        cls = 'fs-s fs-ok' if arret == i else 'fs-s'
        o.append(f'<g><path d="M{x} {top+20} L{x+w} {top} L{x+w} {top+h} L{x} {top+h+20} Z" class="{cls}"/>')
        for fy, r in autres[i % 5]:
            o.append(f'<ellipse cx="{c:.0f}" cy="{top+fy*h+10:.0f}" rx="{r*0.6:.0f}" ry="{r}" class="fs-h"/>')
        if aligne and (arret is None or i < arret):
            o.append(f'<ellipse cx="{c:.0f}" cy="{yl:.0f}" rx="11" ry="18" class="fs-h"/>')
        o.append(f'<circle cx="{c:.0f}" cy="{top+h+52}" r="22" class="fs-n"/><text x="{c:.0f}" y="{top+h+62}" text-anchor="middle" class="fs-nt">{i+1}</text></g>')
    o.append(f'<text x="4" y="{yl-16:.0f}" class="fs-l">{danger}</text>')
    if arret is None:
        fin = x0 + (n - 1) * dx + w + 40
        o.append(f'<path d="M4 {yl:.0f} H{fin}" class="fs-a" marker-end="url(#{uid}-m)"/>')
        o.append(f'<text x="{fin+6}" y="{yl+9:.0f}" class="fs-l fs-acc">{legende_fin}</text>')
    else:
        x = x0 + arret * dx
        o.append(f'<path d="M4 {yl:.0f} H{x+4}" class="fs-a" marker-end="url(#{uid}-m)"/>')
        o.append(f'<text x="{x+w+12}" y="{yl+9:.0f}" class="fs-l fs-ok-t">Arrêté</text>')
    o.append('</svg>')
    leg = ''.join(f'<li><span><b>{a}</b> {b}</span></li>' for a, b in labels)
    return o and '\n'.join(o) + f'<ol class="fs-leg">{leg}</ol>'


def tranche(ico, titre, arrete, trous):
    return (f'<div class="card tr-c"><h3><svg class="h3i" aria-hidden="true"><use href="img/icones.svg#i-{ico}"/></svg>{titre}</h3>'
            f'<p class="tr-ok"><b>Ce qu’elle arrête :</b> {arrete}</p><p class="tr-ko"><b>Ses trous possibles :</b> {trous}</p></div>')


def etape(etat, titre, txt):
    lab = {'trou': 'Trou', 'ok': 'Tient bon', 'danger': 'Danger'}[etat]
    return f'<li class="sc-{etat}"><span class="sc-b">{lab}</span><div><b>{titre}</b><p>{txt}</p></div></li>'


def exo(question, reponse):
    return f'<details class="card exo"><summary>{question}</summary><div>{reponse}</div></details>'


TRANCHES4 = [('Le règlement', 'du club'), ('La formation', 'du tireur'), ('L’encadrant', 'au pas de tir'), ('Le matériel', 'et les installations du stand')]

FROMAGE = [
    ('fromage-image', 'Le modèle en une image', 'Le modèle du fromage suisse',
     '<p>Imaginez plusieurs tranches d’emmental posées l’une derrière l’autre. Chaque tranche est une <b>barrière de sécurité</b>. Le danger, c’est la flèche : il essaie de passer à travers.</p>'
     '<figure class="schema fs-fig">' + fromage('fs1', 'Le modèle du fromage suisse appliqué au stand de tir',
        'Quatre tranches : le règlement du club, la formation du tireur, l’encadrant, le matériel et le stand. Une flèche, le danger, traverse les quatre tranches là où leurs trous sont alignés et atteint l’accident.', TRANCHES4) +
     '<figcaption>Chaque tranche a des trous. L’accident n’arrive que lorsque les trous de toutes les tranches s’alignent au même moment.</figcaption></figure>' +
     '<div class="grid3 fs-3">' +
     carte('shield', 'Une tranche = une barrière', '<p>Une règle, une personne, un geste ou un équipement qui arrête le danger.</p>') +
     carte('search', 'Un trou = une faiblesse', '<p>Un oubli, une fatigue, une consigne mal comprise, un matériel absent.</p>') +
     carte('alert', 'L’accident = un alignement', '<p>Toutes les faiblesses se trouvent au même endroit, au même moment.</p>') +
     '</div>' +
     retenir('<p>Aucune barrière n’est parfaite. C’est parce qu’il y en a plusieurs, les unes derrière les autres, que le tir sportif reste un sport très sûr.</p>')),

    ('tranches', 'Au stand', 'Les tranches du tir sportif',
     '<p>Au stand, la sécurité repose sur six grandes tranches. Pour chacune, voici ce qu’elle arrête et les trous qui peuvent s’y former.</p>'
     '<div class="grid3 tr-g">' +
     tranche('clipboard', 'Le règlement du club', 'les situations confuses : qui tire, quand, où, avec qui.', 'un règlement jamais lu, un affichage abîmé, une règle que plus personne n’applique.') +
     tranche('book', 'La formation du tireur', 'les gestes dangereux, grâce aux règles d’or devenues des réflexes.', 'un nouveau licencié pas encore formé, un tireur qui revient après une longue pause.') +
     tranche('coach', 'L’encadrant', 'les erreurs des tireurs, grâce à la surveillance et aux commandements.', 'un encadrant distrait par un appel, seul pour trop de tireurs, ou qui tire lui-même.') +
     tranche('flag', 'Le matériel de sécurité', 'les doutes sur l’état de l’arme : drapeau, mallette, protections.', 'un drapeau oublié dans la mallette, des lunettes laissées à la maison.') +
     tranche('building', 'Les installations', 'les projectiles perdus : butte, pare-balles, ligne de tir.', 'une butte usée, un pare-balles abîmé, une ligne de tir mal marquée.') +
     tranche('eye', 'Le tireur lui-même', 'ses propres erreurs, quand il reste attentif et se vérifie.', 'la fatigue, la précipitation, le stress de la compétition, l’alcool.') +
     '</div>'),

    ('scenario', 'Un exemple pas à pas', 'Histoire d’un presque-accident',
     '<p>Un samedi matin, le stand est plein. Suivons ce qui se passe, tranche par tranche.</p>'
     '<ol class="scen">' +
     etape('trou', 'Le règlement', 'Le règlement prévoit un encadrant pour huit tireurs. Ce jour-là, ils sont quinze : la séance a été maintenue quand même.') +
     etape('trou', 'L’encadrant', 'Occupé à aider un tireur dont l’arme s’est enrayée, il ne regarde plus le reste de la ligne.') +
     etape('trou', 'La formation', 'Un nouveau licencié, arrivé la semaine dernière, n’a pas encore bien compris le commandement « Chargez ».') +
     etape('trou', 'Le matériel', 'Il a sorti son arme sans drapeau de sécurité. Il charge avant le commandement, puis se retourne pour poser une question.') +
     etape('ok', 'Le tireur voisin', 'Il voit le canon tourner et crie « Stop ! ». Le débutant se fige. Le coup ne part pas.') +
     '</ol>'
     '<figure class="schema fs-fig">' + fromage('fs2', 'Le presque-accident du samedi matin',
        'Cinq tranches : règlement, encadrant, formation, matériel, tireur voisin. Les quatre premières ont un trou aligné ; la cinquième, le tireur voisin, arrête le danger.',
        [('Le règlement :', '15 tireurs pour un encadrant'), ('L’encadrant :', 'occupé ailleurs'), ('La formation :', 'débutant pas encore à l’aise'), ('Le matériel :', 'pas de drapeau'), ('Le voisin :', 'il crie « Stop » et arrête le danger')], arret=4) +
     '<figcaption>Quatre trous alignés. La dernière tranche, le voisin attentif, a tenu bon.</figcaption></figure>' +
     '<p>Personne n’est blessé. Mais il s’en est fallu d’une seule tranche. Si l’on se contente de reprocher son geste au débutant, les trois autres trous restent ouverts pour la prochaine fois.</p>' +
     retenir('<p>Chaque trou, pris seul, paraissait sans gravité. C’est leur alignement qui a créé le danger. Après un presque-accident, on cherche tous les trous, pas seulement le dernier.</p>')),

    ('trous-bougent', 'Le piège', 'Les trous bougent',
     '<p>Les trous ne sont pas fixes. Ils s’ouvrent et se ferment selon le moment. Certains moments en ouvrent beaucoup à la fois.</p>'
     '<table class="tab resp"><caption>Les moments où les trous s’ouvrent</caption><thead><tr><th scope="col">Moment</th><th scope="col">Ce qui s’affaiblit</th><th scope="col">La parade</th></tr></thead><tbody>'
     '<tr><th scope="row">Fin de séance</th><td data-l="Ce qui s’affaiblit">Fatigue, envie de ranger vite.</td><td data-l="La parade">Mise en sécurité complète, sans raccourci, même pour la dernière série.</td></tr>'
     '<tr><th scope="row">Stand bondé</th><td data-l="Ce qui s’affaiblit">L’encadrant ne voit plus tout.</td><td data-l="La parade">Limiter le nombre de tireurs, ou ajouter un second encadrant.</td></tr>'
     '<tr><th scope="row">Arrivée d’un débutant</th><td data-l="Ce qui s’affaiblit">La formation est encore fragile.</td><td data-l="La parade">Un encadrant à côté de lui, une arme et une munition à la fois.</td></tr>'
     '<tr><th scope="row">Compétition</th><td data-l="Ce qui s’affaiblit">Stress, chronomètre, concentration sur le score.</td><td data-l="La parade">Commandements clairs, vérification des armes par les arbitres.</td></tr>'
     '<tr><th scope="row">Incident de tir</th><td data-l="Ce qui s’affaiblit">Tout le monde regarde l’arme enrayée.</td><td data-l="La parade">Arrêt de la ligne si besoin, un seul encadrant intervient.</td></tr>'
     '<tr><th scope="row">Habitude</th><td data-l="Ce qui s’affaiblit">« On a toujours fait comme ça, il n’est jamais rien arrivé. »</td><td data-l="La parade">Revoir les règles de temps en temps, accueillir les remarques.</td></tr>'
     '</tbody></table>'),

    ('deux-leviers', 'Que faire ?', 'Boucher les trous, ajouter des tranches',
     '<p>Pour éviter l’alignement, on a deux leviers. Les meilleurs clubs utilisent les deux.</p>'
     '<div class="grid2">' +
     carte('check', 'Boucher les trous', '<ul class="check"><li>Former chaque nouveau licencié avant son premier tir.</li><li>Rappeler les commandements au début de chaque séance.</li><li>Remplacer un drapeau perdu, réparer une butte usée.</li><li>Garder l’encadrant disponible : il ne tire pas.</li></ul>') +
     carte('shieldcheck', 'Ajouter des tranches', '<ul class="check"><li>Un contrôle croisé : le voisin vérifie le drapeau avant d’aller aux cibles.</li><li>Un panneau « Pas de tir actif » bien visible.</li><li>Une liste de vérification pour ouvrir et fermer le stand.</li><li>Un second encadrant les jours d’affluence.</li></ul>') +
     '</div>' +
     attention('<p>Une tranche de plus ne remplace jamais les autres. Le drapeau de sécurité n’autorise pas à se passer de vérifier la chambre, et la présence de l’encadrant ne dispense personne des quatre règles d’or.</p>')),

    ('a-vous', 'Pour s’entraîner', 'À vous : trouvez les trous',
     '<p>Lisez chaque situation et cherchez quelles tranches ont un trou. Ouvrez la réponse ensuite.</p>' +
     exo('Situation 1 : en fin de journée, un tireur range son arme dans la mallette sans la vérifier : « Elle est vide, j’ai tiré toutes mes cartouches. »',
         '<ul class="check"><li><b>Le tireur :</b> fatigue et excès de confiance.</li><li><b>La formation :</b> la règle « on vérifie avant de manipuler » n’est pas devenue un réflexe.</li><li><b>Le matériel :</b> pas de drapeau en place pour prouver que la chambre est vide.</li><li><b>Ce qui aurait arrêté le danger :</b> la mise en sécurité complète au commandement « Déchargez », contrôlée par l’encadrant.</li></ul>') +
     exo('Situation 2 : pendant que l’encadrant répond au téléphone, deux tireurs vont aux cibles. Un troisième, casque sur les oreilles, n’a rien entendu et continue de manipuler son arme.',
         '<ul class="check"><li><b>L’encadrant :</b> distrait, il ne dirige plus le pas de tir.</li><li><b>Le règlement :</b> personne d’autre n’est désigné pour le remplacer.</li><li><b>Les tireurs :</b> ils sont allés aux cibles sans commandement « Le pas de tir est inactif ».</li><li><b>Ce qui aurait arrêté le danger :</b> arrêter la ligne avant de répondre, ou confier la direction du pas de tir à quelqu’un d’autre.</li></ul>') +
     exo('Situation 3 : à l’école de tir, un jeune pose sa carabine à air sur la table, canon vers ses camarades, pour refaire son lacet.',
         '<ul class="check"><li><b>La formation :</b> la règle « jamais dirigée vers quelqu’un » n’est pas encore acquise.</li><li><b>L’encadrant :</b> trop de jeunes à surveiller en même temps ?</li><li><b>L’organisation :</b> pas de support pour poser l’arme dans le bon sens au poste.</li><li><b>Ce qui aurait arrêté le danger :</b> un rappel des règles d’or à chaque séance, et un encadrant proche des plus jeunes.</li></ul>')),
]

# ---- James Reason
PAGES.append(dict(
    f='james-reason.html', h1='James Reason et la sécurité', court='James Reason', kicker='Comprendre les accidents', partage='reason', parent='index.html',
    titre='James Reason et la sécurité au stand – Sécurité – MonTirSportif',
    desc='Le modèle du fromage suisse de James Reason appliqué au stand de tir : erreurs humaines, défenses du club, conditions latentes et culture juste.',
    lead='James Reason, psychologue britannique, a passé sa carrière à comprendre pourquoi des personnes compétentes font des erreurs, et pourquoi certaines erreurs deviennent des accidents. Son image la plus connue, le fromage suisse, sert dans l’aviation et les hôpitaux. Voici comment elle s’applique au tir sportif, avec des exemples du stand.', maj=('2026-12-15', '15 décembre 2026'),
    sections=FROMAGE[:1] + [
        ('suite', 'Pour aller plus loin', 'Trois pages pour approfondir',
         '<div class="grid3 acces-g">' +
         acces('james-reason-stand.html', 'stand', 'Le fromage suisse au stand', 'Les tranches du tir sportif, l’histoire d’un presque-accident, les trous qui bougent et que faire.') +
         acces('james-reason-exercices.html', 'puzzle', 'À vous : trouvez les trous', 'Trois situations du stand à analyser, avec la réponse à ouvrir ensuite.') +
         acces('james-reason-erreurs.html', 'brain', 'Les erreurs et la culture juste', 'Les quatre types d’erreurs, les conditions cachées, la culture juste et ce que le club peut faire.') +
         '</div>'),
    ],
))

PAGES.append(dict(
    f='james-reason-stand.html', maj=('2026-12-15', '15 décembre 2026'), h1='Le fromage suisse au stand', court='Au stand', kicker='James Reason · Au stand', partage='reason', parent='james-reason.html',
    titre='Le fromage suisse au stand de tir – James Reason – Sécurité – MonTirSportif',
    desc='Le modèle du fromage suisse appliqué au tir sportif : les tranches de sécurité du stand, un presque-accident pas à pas, les trous qui bougent et comment les boucher.',
    lead='Au stand, chaque barrière de sécurité est une tranche du fromage : le tireur, l’encadrant, le règlement, le matériel, l’organisation. Voici comment un presque-accident traverse ces tranches, et comment les renforcer.',
    sections=FROMAGE[1:5],
))

PAGES.append(dict(
    f='james-reason-exercices.html', maj=('2026-12-15', '15 décembre 2026'), h1='À vous : trouvez les trous', court='Exercices', kicker='James Reason · Pour s’entraîner', partage='reason', parent='james-reason.html',
    titre='Trouvez les trous : exercices sur le fromage suisse – James Reason – Sécurité – MonTirSportif',
    desc='Trois situations du stand de tir à analyser avec le modèle du fromage suisse de James Reason : quelles tranches avaient un trou, et ce qui aurait arrêté le danger.',
    lead='Trois situations vécues au stand. Pour chacune, cherchez les tranches qui avaient un trou, puis ouvrez la réponse.',
    sections=FROMAGE[5:6],
))

PAGES.append(dict(
    f='james-reason-erreurs.html', maj=('2026-12-15', '15 décembre 2026'), h1='Les erreurs et la culture juste', court='Les erreurs', kicker='James Reason · L’erreur humaine', partage='reason', parent='james-reason.html',
    titre='Les erreurs humaines et la culture juste – James Reason – Sécurité – MonTirSportif',
    desc='Pourquoi tout le monde se trompe selon James Reason : les quatre types d’erreurs, les conditions latentes, la culture juste et comment l’appliquer au club de tir.',
    lead='Pour James Reason, l’erreur humaine est normale. Ce qui compte, c’est de comprendre comment on se trompe, ce qui prépare l’erreur, et comment le club peut en tirer des leçons.',
    sections=[
        ('idee', 'L’idée de départ', 'Tout le monde se trompe',
         '<p>Pour James Reason, l’erreur humaine est normale. Même les tireurs les plus expérimentés oublient, se trompent ou prennent un raccourci. Chercher un coupable ne suffit donc pas : il faut organiser le stand pour qu’une erreur ne devienne pas un accident.</p>' +
         retenir('<p>La question utile n’est pas « qui s’est trompé ? », mais « pourquoi l’erreur a-t-elle pu passer, et qu’est-ce qui l’aurait arrêtée ? ».</p>')),
        ('erreurs', 'Quatre façons de se tromper', 'Les types d’erreurs',
         '<div class="err-types">' +
         carte('eye', 'Le raté', '<p>On sait quoi faire, mais le geste dérape par inattention. <i>Exemple : on pose l’arme en pensant à autre chose, canon tourné vers le voisin.</i></p>') +
         carte('brain', 'L’oubli', '<p>Une étape sort de la mémoire. <i>Exemple : on oublie de remettre le drapeau après avoir déchargé.</i></p>') +
         carte('puzzle', 'La faute', '<p>L’action est bien faite, mais la décision était mauvaise. <i>Exemple : on croit l’arme vide parce que le chargeur est retiré, sans vérifier la chambre.</i></p>') +
         carte('ban', 'La violation', '<p>On s’écarte d’une règle volontairement, souvent pour gagner du temps. <i>Exemple : aller aux cibles « juste une seconde » sans attendre le commandement.</i></p>') +
         '</div>' +
         '<p>Chaque type appelle une réponse différente : des gestes routiniers et des vérifications pour les ratés et les oublis, de la formation pour les fautes, des règles comprises et un encadrement ferme pour les violations.</p>'),
        ('latentes', 'Avant l’accident', 'Erreurs visibles et conditions cachées',
         '<p>James Reason distingue deux sortes de trous.</p>' +
         ul('<b>Les défaillances actives</b> : l’erreur du moment, commise au poste de tir. On la voit tout de suite.',
            '<b>Les conditions latentes</b> : des faiblesses installées depuis longtemps, souvent loin du pas de tir. Un encadrant seul pour trop de tireurs, une consigne affichée illisible, un stand où l’on ne s’entend pas, une séance qui doit finir à l’heure.') +
         '<p>Les conditions latentes préparent le terrain : elles rendent l’erreur plus probable, ou empêchent de l’arrêter. Ce sont elles qu’on peut corriger à froid, avant qu’il se passe quelque chose.</p>'),
        ('culture-juste', 'L’état d’esprit', 'La culture juste',
         '<p>Pour boucher les trous, il faut d’abord les connaître. Cela suppose que chacun ose signaler ses erreurs et les presque-accidents, sans peur d’être humilié.</p>' +
         ul('Une erreur honnête se discute pour comprendre, sans sanction.',
            'Une prise de risque délibérée ou répétée, elle, n’est pas acceptée.',
            'Celui qui signale un problème est remercié, pas montré du doigt.') +
         savoir('<p>Un presque-accident, c’est un accident qui n’a pas eu lieu par chance : un coup parti au mauvais moment dans la butte, une arme posée chargée. C’est la meilleure occasion d’apprendre, gratuitement.</p>')),
        ('au-club', 'En pratique', 'Appliquer ces idées au club',
         '<ol class="etapes">'
         '<li>Tenez un registre des incidents et des presque-accidents, simple et accessible à tous.</li>'
         '<li>Après chaque événement, demandez quelles tranches ont laissé passer l’erreur, plutôt que qui est fautif.</li>'
         '<li>Corrigez d’abord les conditions latentes : nombre de tireurs par encadrant, affichage, organisation des séances.</li>'
         '<li>Ajoutez des vérifications croisées sur les gestes clés : drapeau en place, chambre vide, armes posées avant d’aller aux cibles.</li>'
         '<li>Revenez sur le registre en réunion de bureau, une à deux fois par an.</li>'
         '</ol>' +
         '<p>Voir aussi : <a href="encadrer.html">encadrer en sécurité</a> et <a href="incidents.html#apres">après l’accident</a>.</p>'),
    ],
))

# ---- Accessibilité
PAGES.append(dict(
    f='accessibilite.html', h1='Accessibilité', kicker='Pour tous', partage='index', parent='a-propos.html',
    titre='Accessibilité – Sécurité – MonTirSportif',
    desc='L’accessibilité du site Sécurité de MonTirSportif : niveau de conformité visé, aménagements en place, limites connues et moyen de nous signaler un problème.',
    lead='Nous voulons que chacun puisse lire ce site, quelle que soit sa façon de naviguer : au clavier, avec un lecteur d’écran, avec un fort zoom ou en mode sombre.',
    sections=[
        ('conformite', 'Le niveau', 'État de conformité',
         '<p>Le site Sécurité vise la conformité au RGAA, le référentiel français d’accessibilité, aligné sur les WCAG 2.1 niveau AA. Il n’a pas encore fait l’objet d’un audit complet : il est donc <b>partiellement conforme</b>.</p>'),
        ('amenagements', 'Ce qui est en place', 'Les aménagements',
         ul('Une police très lisible, Luciole, conçue pour les personnes malvoyantes.',
            'Des contrastes de texte d’au moins 4,5 pour 1, en mode clair et en mode sombre.',
            'Une navigation entière au clavier, avec un repère visible sur l’élément actif.',
            'Un lien « Aller au contenu » en début de page, et un sommaire sur les pages longues.',
            'Des zones à toucher d’au moins 44 pixels sur téléphone.',
            'Moins d’animations si votre appareil le demande.',
            'Un bouton pour écouter la page, et une version imprimable.')),
        ('limites', 'Ce qui reste à faire', 'Les limites connues',
         ul('Les liens vers d’autres sites peuvent mener à des pages moins accessibles.',
            'Quelques schémas sont décrits en une phrase seulement.')),
        ('signaler', 'Nous écrire', 'Signaler un problème',
         '<p>Un contenu ou une fonction vous est inaccessible ? Écrivez-nous à <a href="mailto:contact@MonTirSportif.fr">contact@MonTirSportif.fr</a> en indiquant la page et la difficulté. Nous vous répondrons et vous donnerons l’information sous une autre forme.</p>'
         '<p>Si vous n’obtenez pas de réponse, vous pouvez saisir le Défenseur des droits.</p>'),
    ]))


# ---- Ajouts du 15 décembre 2026 (dessins, « Que faites-vous ? », affiches, listes, fiche, enfants) : outils/ajouts.py
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ajouts
ajouts.completer(PAGES, dict(attention=attention, retenir=retenir, savoir=savoir, ul=ul, ext=ext, carte=carte, acces=acces, exo=exo))


# ---- Plan du site : toutes les pages, par rubrique (charte : « Sommaires de site »)
RUBRIQUES = [
    ('rub-regles', 'Les règles', ['regles.html', 'enfants.html', 'affiches.html']),
    ('rub-stand', 'Au stand', ['pas-de-tir.html', 'check-lists.html']),
    ('rub-incidents', 'Incidents et accidents', ['incidents.html', 'fiche-presque-accident.html']),
    ('rub-transport', 'Transport et rangement', ['transport.html']),
    ('rub-encadrer', 'Encadrer', ['encadrer.html']),
    ('rub-reason', 'James Reason', ['james-reason.html', 'james-reason-stand.html', 'james-reason-exercices.html', 'james-reason-erreurs.html']),
    ('rub-site', 'Le site', ['index.html', 'a-propos.html', 'accessibilite.html']),
]


def _sections_de(f):
    q = next((x for x in PAGES if x['f'] == f), None)
    if q:
        return q['h1'], [(i, t) for i, k, t, b in q['sections']]
    src = open(f, encoding='utf-8').read()   # page écrite à la main (À propos)
    h1 = re.sub(r'<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', src, re.S).group(1)).strip()
    return h1, [(i, re.sub(r'<[^>]+>', '', t).strip()) for i, t in re.findall(r'<section[^>]*id="([^"]+)"[^>]*>.*?<h2[^>]*>(.*?)</h2>', src, re.S)]


def _plan_carte(f):
    h1, secs = _sections_de(f)
    li = ''.join(f'<li><a href="{f}#{i}">{t}</a></li>' for i, t in secs)
    return f'<div class="card plan-c"><h3><a href="{f}">{h1}</a></h3>' + (f'<ul>{li}</ul>' if li else '') + '</div>'


_PLAN_CSS = ('<style>.plan-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:1rem}'
             '.plan-c h3{margin:0 0 .5rem;font-size:1.05rem}.plan-c h3 a{text-decoration:none}.plan-c ul{margin:0;padding-left:1.1rem}'
             '.plan-c li{margin:.2rem 0;font-size:.93rem}</style>')
PAGES.append(dict(
    f='plan-du-site.html', h1='Plan du site', court='Plan du site', kicker='Toutes les pages', partage='index', parent='index.html',
    titre='Plan du site – Sécurité – MonTirSportif',
    desc='Toutes les pages du site Sécurité, rangées par rubrique, avec leurs parties : règles, stand, incidents, transport, encadrement, James Reason.',
    lead='Toutes les pages du site, rangées par rubrique dans l’ordre du menu. Chaque page est suivie de ses parties : un clic vous y mène directement.',
    sections=[(i, ('1 page' if len(fs) == 1 else f'{len(fs)} pages'), t,
               (_PLAN_CSS if n == 0 else '') + '<div class="plan-g">' + ''.join(_plan_carte(f) for f in fs) + '</div>')
              for n, (i, t, fs) in enumerate(RUBRIQUES)],
))
_vus = {f for _, _, fs in RUBRIQUES for f in fs}
_oublis = [x['f'] for x in PAGES if x['f'] not in _vus | {'plan-du-site.html'}]
assert not _oublis, f'Pages absentes du plan du site : {_oublis} (les ajouter à RUBRIQUES)'


# ---------------------------------------------------------------- gabarit
def head(p):
    url = DOM + ('' if p['f'] == 'index.html' else p['f'])
    img = DOM + 'img/partage/' + p['partage'] + '.jpg'
    if p.get('accueil'):
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "Organization", "@id": "https://www.montirsportif.com/#organisation", "name": "MonTirSportif",
             "url": "https://www.montirsportif.com/", "logo": "https://pistol.montirsportif.com/img/logo.png"},
            {"@type": "WebSite", "@id": DOM + "#site", "name": "MonTirSportif – Sécurité", "url": DOM, "inLanguage": "fr-FR",
             "publisher": {"@id": "https://www.montirsportif.com/#organisation"}}]}
    else:
        chain = []; k = p['f']
        while k:
            q = BYF[k]; chain.insert(0, (q.get('court', q['h1']), DOM + ('' if k == 'index.html' else k))); k = q.get('parent')
        chain[0] = ('MonTirSportif – Sécurité', DOM)
        ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(chain)]}
    e = html.escape
    return f'''<!DOCTYPE html>
<html lang="fr" data-mts-site="secu">
<head>
<meta charset="utf-8">
{GTM}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p['titre'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/svg+xml" href="img/favicon-secu.svg">
<link rel="icon" type="image/png" sizes="32x32" href="img/favicon-secu.png">
<link rel="manifest" href="manifest.webmanifest">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="apple-mobile-web-app-title" content="Sécurité">
<meta name="theme-color" content="#e9ecf0" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121519" media="(prefers-color-scheme: dark)">
<link rel="apple-touch-icon" href="img/app/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="MonTirSportif">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{e(p['titre'])}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(p['h1'])} – MonTirSportif Sécurité">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{img}">
<link rel="preload" href="https://pistol.montirsportif.com/fonts/luciole-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/site.css?v={V}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="stylesheet" href="https://pistol.montirsportif.com/css/mts-commun.css">
</head>
<body>
<a class="skip-link" href="#{p['id']}">Aller au contenu</a>
<header><div class="bar"><a class="logo" href="index.html" aria-label="MonTirSportif Sécurité — accueil"><img src="img/logo.webp" alt="MonTirSportif" width="700" height="449"></a>
<nav id="nav">{menu(p)}</nav><button type="button" class="srch-btn" id="srch-btn" aria-label="Rechercher dans le site" title="Rechercher (touche /)"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><line x1="15.5" y1="15.5" x2="21" y2="21" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg><span>Rechercher</span></button></div></header>
'''


def menu(p):
    cur = p.get('menu', p['f'] if p['f'] == 'index.html' else None)
    out = ''
    for h, t in MENU:
        on = ' class="on" aria-current="page"' if h == cur else ''
        out += f'<a href="{h}"{on} style="--navc:{ACC}">{t}</a>'
    return out


FOOT = f'''<footer> <img class="footlogo" src="img/logo.webp" alt="MonTirSportif" width="700" height="449"> <p><b>MonTirSportif</b> — La passion du tir et du partage. Nous écrire : <a href="mailto:contact@MonTirSportif.fr">contact@MonTirSportif.fr</a></p>
<p class="foot-links"><a href="index.html">Accueil</a> · <a href="plan-du-site.html">Plan du site</a> · <a href="a-propos.html">À propos</a> · <a href="accessibilite.html">Accessibilité</a> · <a href="https://pistol.montirsportif.com/bensport.html">bensport</a></p>
<div id="mts-footer-commun"><p class="foot-links"><a href="https://pistol.montirsportif.com/mentions-legales.html">Mentions légales</a> · <a href="https://pistol.montirsportif.com/confidentialite.html">Confidentialité et cookies</a></p></div>
<script src="https://pistol.montirsportif.com/js/footer-commun.js" defer></script>
</footer>

<script src="js/share.js?v={V}"></script>
<script src="js/nav.js?v={V}" defer></script>
<script src="js/search.js?v={V}" data-base=""></script>
<script src="js/listen.js?v={V}"></script>
</body>
</html>
'''

SOMM_MIN = 4


def sommaire(p):
    if len(p['sections']) < SOMM_MIN: return ''
    li = ''.join(f'<li><a href="#{i}">{t}</a><span> — {k}</span></li>' for i, k, t, _ in p['sections'])
    return f'<nav class="somm" aria-label="Sommaire"><p class="somm-t">Sommaire</p><ul>{li}</ul></nav>'


def page(p):
    m = p.get('maj', MAJ)
    maj = f'<p class="maj"><time datetime="{m[0]}">Mis à jour le {m[1]}</time></p>'
    out = head(p) + f'<main class="view on" id="{p["id"]}" style="--acc:{ACC}">\n'
    if p.get('accueil'):
        out += (f'<div class="hero"><div><img src="img/picto-secu.webp" alt="" width="110" height="110" class="hero-picto"><div class="kicker">{p["kicker"]}</div>\n'
                f'<h1>{p["h1"]}</h1>\n{maj}\n<p class="lead">{p["lead"]}</p></div>\n'
                '<figure class="herologo"><div class="herologo-in"><img src="img/logo.webp" alt="Logo MonTirSportif" width="700" height="449"></div></figure></div>\n')
    else:
        out += ('<div class="theme-head"><img class="th-illus" src="img/picto-secu.webp" alt="" width="256" height="256">'
                f'<a class="back" href="{p.get("parent", "index.html")}">← Retour</a>'
                '<button type="button" class="print-btn" onclick="window.print()" title="Imprimer cette page ou l’enregistrer en PDF"><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9V2h12v7"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/></svg>Imprimer</button>'
                f'<div class="kicker">{p["kicker"]}</div><h1>{p["h1"]}</h1>\n{maj}\n<p class="lead">{p["lead"]}</p>\n{sommaire(p)}</div>\n')
    for n, (i, k, t, body) in enumerate(p['sections']):
        cls = ' class="first"' if n == 0 else ''
        haut = '<p class="haut-page"><a href="#top">↑ Haut de page</a></p>' if len(p['sections']) > 6 and n < len(p['sections']) - 1 else ''
        out += f'<section id="{i}"{cls}><div class="kicker">{k}</div><h2>{t}</h2>\n{body}{haut}</section>\n'
    if p['f'] not in ('index.html', 'accessibilite.html'):
        out += ('<aside class="qcm-band"><svg class="h3i" aria-hidden="true"><use href="img/icones.svg#i-check"/></svg>'
                '<p><b>Testez-vous.</b> ' + ext('https://qcm.montirsportif.com/qcm-fftir.html', 'Le QCM de sécurité de la FFTir') + ', avec votre score.</p></aside>\n')
    out += ('<p class="haut-page"><a href="#top">↑ Haut de page</a></p>\n'
            f'<p class="print-src">MonTirSportif – {DOM}{"" if p["f"] == "index.html" else p["f"]}</p></main>\n')
    return out + FOOT


GTM = open(os.path.join(os.path.dirname(__file__), 'gtm.html'), encoding='utf-8').read().strip()
BYF = {p['f']: p for p in PAGES}
BYF['a-propos.html'] = dict(f='a-propos.html', h1='À propos', court='À propos', parent='index.html')
for p in PAGES:
    p['id'] = 'accueil' if p['f'] == 'index.html' else p['f'][:-5]

for p in PAGES:
    s = page(p)
    open(p['f'], 'w', encoding='utf-8').write(s)
    print('écrit', p['f'], len(s))


# ---------------------------------------------------------------- index de recherche
def txt(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()


idx = []
for p in PAGES + [dict(f='a-propos.html', h1='À propos du site Sécurité', desc='Qui fait le site Sécurité, la famille MonTirSportif, le contact et l’activité des sites.', sections=[])]:
    idx.append({'u': p['f'], 't': p['h1'], 'p': 'Page', 'x': p['desc']})
    for i, k, t, body in p['sections']:
        idx.append({'u': p['f'] + '#' + i, 't': t, 'p': p['h1'], 'x': txt(body)[:220]})
open('js/search-index.js', 'w', encoding='utf-8').write('window.MTS_IDX=' + json.dumps(idx, ensure_ascii=False) + ';\n')

# ---------------------------------------------------------------- sitemap
urls = ['index.html'] + [p['f'] for p in PAGES if p['f'] != 'index.html'] + ['a-propos.html']
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sm += f'  <url><loc>{DOM}{"" if u == "index.html" else u}</loc><lastmod>{MAJ[0]}</lastmod></url>\n'
open('sitemap.xml', 'w', encoding='utf-8').write(sm + '</urlset>\n')

# ---------------------------------------------------------------- sw.js : PRECACHE et VERSION
pre = ['./'] + urls + ['offline.html', f'css/site.css?v={V}', 'img/logo.webp', 'img/icones.svg', 'img/picto-secu.webp',
                       'img/favicon-secu.png', 'img/favicon-secu.svg', f'js/nav.js?v={V}', f'js/search.js?v={V}',
                       f'js/share.js?v={V}', f'js/listen.js?v={V}', 'js/search-index.js', 'manifest.webmanifest']
sw = open('sw.js', encoding='utf-8').read()
sw = re.sub(r"var VERSION = '[^']*';", f"var VERSION = 'mts-secu-{V}';", sw)
sw = re.sub(r'var PRECACHE = \[[\s\S]*?\];', 'var PRECACHE = [\n' + ',\n'.join(f'  "{u}"' for u in pre) + '\n];', sw)
open('sw.js', 'w', encoding='utf-8').write(sw)
print('index', len(idx), 'entrées ; sitemap', len(urls), 'pages')

# ---------------------------------------------------------------- versions traduites (en, de, es, it, pt)
import subprocess, sys
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'traduire.py')], check=True)

# ---------------------------------------------------------------- fromage suisse en 3D (page James Reason, 6 langues)
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fromage3d.py')], check=True)
