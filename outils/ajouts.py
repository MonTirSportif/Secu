# -*- coding: utf-8 -*-
"""Ajouts du 15 décembre 2026 au site Sécurité : dessins dans les pages, « Que faites-vous ? »,
affiches à imprimer, listes à cocher, fiche de presque-accident et page pour les enfants.
Appelé par outils/pages.py (completer) avant l'écriture des pages."""
import visuels as V

MAJ2 = ('2026-12-15', '15 décembre 2026')


def figure(svg, legende, cls='schema'):
    return f'<figure class="{cls}">{svg}<figcaption>{legende}</figcaption></figure>'


def completer(PAGES, H):
    attention, retenir, savoir, ul, ext, carte, acces, exo = (H[k] for k in ('attention', 'retenir', 'savoir', 'ul', 'ext', 'carte', 'acces', 'exo'))
    P = {p['f']: p for p in PAGES}

    def sec(f, sid):
        for i, s in enumerate(P[f]['sections']):
            if s[0] == sid: return i
        raise KeyError(f + '#' + sid)

    def ajoute(f, sid, avant='', apres=''):
        i = sec(f, sid); a, k, t, b = P[f]['sections'][i]
        P[f]['sections'][i] = (a, k, t, avant + b + apres)

    def situations(f, *paires):
        P[f]['sections'].append(('que-faites-vous', 'À vous', 'Que faites-vous ?',
                                 '<p>Une situation du stand. Réfléchissez, puis ouvrez la réponse.</p>' +
                                 ''.join(exo(q, r) for q, r in paires)))
        P[f]['maj'] = MAJ2

    # ---------------------------------------------------------------- accueil
    i = sec('index.html', 'commencer'); a, k, t, b = P['index.html']['sections'][i]
    b = b.replace('</div>', acces('enfants.html', 'child', 'Pour les enfants', 'La sécurité expliquée simplement, avec des dessins, pour l’école de tir.') + '</div>', 1) if b.endswith('</div>') else b
    P['index.html']['sections'][i] = (a, k, t, b)
    P['index.html']['sections'].insert(i + 1, ('outils', 'Pour le club', 'Les outils du stand',
        '<div class="grid3 acces-g">' +
        acces('affiches.html', 'doc', 'Les affiches', 'Quatre affiches A4 à imprimer : règles d’or, commandements, urgences, fin de séance.') +
        acces('check-lists.html', 'clipboard', 'Les listes à cocher', 'Avant de partir, au poste, ouvrir et fermer le stand : cochez au fur et à mesure.') +
        acces('fiche-presque-accident.html', 'alert', 'La fiche de presque-accident', 'Noter ce qui a failli arriver, sans chercher de coupable, pour en tirer des leçons.') +
        '</div>'))
    P['index.html']['maj'] = MAJ2

    # ---------------------------------------------------------------- les règles
    ajoute('regles.html', 'regles-or', avant='', apres='')
    i = sec('regles.html', 'regles-or'); a, k, t, b = P['regles.html']['sections'][i]
    j = b.index('</ol>') + 5
    P['regles.html']['sections'][i] = (a, k, t, b[:j] + '<p class="vu">Les mêmes règles, en images :</p>' + V.or_images() + b[j:])
    situations('regles.html',
        ('Un ami vous tend son pistolet en disant : « Tiens, il est vide. »',
         '<p>Vous le prenez canon vers les cibles, doigt hors de la détente, et vous vérifiez vous-même la chambre. Une arme est toujours considérée comme chargée, même quand on vous dit le contraire.</p>'),
        ('Votre voisin de poste se retourne pour vous parler, son arme à la main.',
         '<p>Dites « Stop » ou prévenez aussitôt l’encadrant. Le canon ne doit jamais balayer quelqu’un, même un instant. Expliquez ensuite calmement, à l’écart.</p>'))

    # ---------------------------------------------------------------- au stand
    ajoute('pas-de-tir.html', 'arrivee', avant=figure(V.plan_stand(), 'Trois zones : la préparation, les postes, et devant la ligne de tir, où personne ne va quand le pas de tir est actif.'))
    ajoute('pas-de-tir.html', 'drapeau', apres='<h3>Le drapeau selon l’arme</h3>' + V.drapeaux())
    ajoute('pas-de-tir.html', 'commandements', avant='', apres='')
    i = sec('pas-de-tir.html', 'commandements'); a, k, t, b = P['pas-de-tir.html']['sections'][i]
    j = b.index('<table')
    P['pas-de-tir.html']['sections'][i] = (a, k, t, b[:j] + figure(V.commandements(), 'L’ordre des commandements et l’état de l’arme à chaque étape. Le drapeau orange montre que l’arme est vide.', 'schema sch-cmd') + b[j:])
    situations('pas-de-tir.html',
        ('Votre cible s’est décrochée pendant la série. Vous voyez qu’elle pend.',
         '<p>Vous posez l’arme en sécurité et vous levez la main. Vous attendez le commandement « Le pas de tir est inactif » : on ne passe jamais la ligne pour une cible, même pour quelques secondes.</p>'),
        ('Vous arrivez en retard : la série a commencé et le seul poste libre est au bout de la ligne.',
         '<p>Vous restez dans la zone de préparation, arme dans la mallette, et vous signalez votre arrivée à l’encadrant. Il vous fera installer à l’arrêt des tirs.</p>'))

    # ---------------------------------------------------------------- incidents
    ajoute('incidents.html', 'incident', avant=V.reflexe())
    ajoute('incidents.html', 'numeros', apres='<p>Ces numéros existent aussi en <a href="affiches.html#aff-urgence">affiche à imprimer pour le stand</a>.</p>')
    situations('incidents.html',
        ('Clic : le coup ne part pas. Votre voisin vous dit de regarder dans le canon.',
         '<p>Surtout pas. Vous gardez l’arme vers les cibles, doigt hors de la détente, et vous levez la main. La cartouche peut encore partir quelques secondes plus tard : c’est le long feu.</p>'),
        ('Un tireur se blesse à la main avec la culasse. La plaie saigne beaucoup.',
         '<p>On arrête les tirs et on met les armes en sécurité. Une personne comprime la plaie avec un linge propre, une autre appelle le 15. On ne donne rien à boire.</p>'))

    # ---------------------------------------------------------------- transport
    ajoute('transport.html', 'transport', avant=figure(V.transport(), 'L’arme vide dans une mallette fermée, les munitions à part, fermées elles aussi.'))
    situations('transport.html',
        ('Après la séance, vous voulez passer faire une course avant de rentrer.',
         '<p>Rentrez d’abord déposer l’arme. Une arme ne reste jamais dans une voiture sans surveillance, même quelques minutes, même dans le coffre.</p>'),
        ('Votre neveu de 12 ans veut voir votre pistolet à air qui est dans votre chambre.',
         '<p>L’arme reste dans le coffre. Si vous voulez lui faire découvrir le tir, emmenez-le au club, avec un encadrant, sur un pas de tir.</p>'))

    # ---------------------------------------------------------------- encadrer
    ajoute('encadrer.html', 'fermer', apres='<p>Pour ne rien oublier : <a href="check-lists.html#cl-ouvrir">les listes « Ouvrir le stand » et « Fermer le stand »</a>. Pour noter un presque-accident : <a href="fiche-presque-accident.html">la fiche</a>.</p>')
    situations('encadrer.html',
        ('Un tireur expérimenté manipule son arme derrière la ligne, à la table de préparation.',
         '<p>Vous l’arrêtez, calmement mais tout de suite. L’expérience ne dispense d’aucune règle, et les débutants regardent les anciens : son exemple compte double.</p>'),
        ('En fin de séance, il vous reste un chargeur plein trouvé sur un poste vide.',
         '<p>Vous ne laissez pas partir les tireurs. Vous retrouvez son propriétaire, vous vérifiez son arme, et vous notez l’oubli dans le registre : c’est un trou dans une tranche, à boucher.</p>'))

    # ---------------------------------------------------------------- nouvelles pages
    PAGES.append(dict(
        f='enfants.html', maj=MAJ2, h1='La sécurité expliquée aux enfants', court='Pour les enfants', kicker='Pour les jeunes tireurs', partage='index', parent='index.html',
        titre='La sécurité expliquée aux enfants – Sécurité – MonTirSportif',
        desc='Les règles de sécurité du tir sportif expliquées simplement aux enfants de l’école de tir, avec des dessins : règles d’or, drapeau orange, Stop, ligne de tir.',
        lead='Au club, tu tires avec une vraie arme. Elle est sûre si tout le monde suit les mêmes règles. Les voici, en dessins. Tu peux les lire avec tes parents.',
        sections=[
            ('regles-or', 'Les plus importantes', 'Les quatre règles d’or', V.or_images() +
             retenir('<p>Si tu ne sais plus quoi faire : l’arme vers les cibles, le doigt dehors, et tu lèves la main.</p>')),
            ('drapeau', 'L’arme est vide', 'Le drapeau orange',
             '<p>Le petit drapeau orange dans ton arme dit à tout le monde : « Elle est vide. » Tu ne l’enlèves que quand l’encadrant dit « Chargez ».</p>' + V.drapeaux()),
            ('stop', 'Le mot magique', 'Quand on entend « Stop »',
             '<p>Tu arrêtes tout de suite. Tu sors le doigt de la détente et tu gardes l’arme vers les cibles. Tu attends que l’encadrant parle.</p>' + V.reflexe() +
             savoir('<p>Toi aussi, tu peux crier « Stop » si tu vois quelqu’un devant la ligne ou une arme tournée vers quelqu’un.</p>')),
            ('ligne', 'Ne pas dépasser', 'La ligne de tir',
             figure(V.plan_stand(), 'Devant la ligne, on n’y va que quand l’encadrant dit « Le pas de tir est inactif ».') +
             ul('Tu restes derrière la ligne de tir.', 'Tu vas aux cibles seulement quand l’encadrant le dit.', 'Tu ne touches pas à l’arme des autres.')),
            ('proteger', 'Prendre soin de soi', 'Lunettes, casque et mains propres',
             ul('Tu mets tes lunettes et, si on tire avec de la poudre, ton casque.', 'Après le tir, tu te laves les mains avant de manger ou de boire.',
                'Tu ne cours pas et tu ne joues pas au stand.')),
            ('parents', 'Pour les parents', 'Les parents aussi',
             '<p>Relisez ces règles avec votre enfant avant sa première séance. À la maison, une arme, même à air, reste rangée sous clé et hors de sa portée.</p>' +
             '<p>Pour aller plus loin : ' + ext('https://edt.montirsportif.com/parents-demarrer.html', 'bien démarrer à l’école de tir') + '.</p>'),
        ]))

    def affiche(aid, titre, corps):
        return (f'<div class="affiche" id="{aid}"><p class="aff-band"><img class="aff-logo" src="img/logo.webp" alt="MonTirSportif" width="700" height="449"><span>MonTirSportif · Sécurité</span></p><h3 class="aff-t">{titre}</h3>{corps}'
                f'<p class="aff-pied">secu.montirsportif.com</p></div>'
                f'<p class="no-print"><button type="button" class="dop-btn aff-print" data-aff="{aid}">Imprimer cette affiche</button></p>')

    AFF_JS = ('<script>document.querySelectorAll(".aff-print").forEach(function(b){b.addEventListener("click",function(){'
              'var s=document.getElementById(b.dataset.aff).closest("section");document.body.classList.add("print-one");s.classList.add("aff-on");'
              'window.print();setTimeout(function(){document.body.classList.remove("print-one");s.classList.remove("aff-on")},500)})});</script>')
    PAGES.append(dict(
        f='affiches.html', maj=MAJ2, h1='Les affiches de sécurité à imprimer', court='Les affiches', kicker='Pour le club', partage='regles', parent='index.html',
        titre='Affiches de sécurité à imprimer pour le stand – Sécurité – MonTirSportif',
        desc='Quatre affiches A4 à imprimer pour le stand de tir : les règles d’or, les commandements, les numéros d’urgence et la fin de séance.',
        lead='Quatre affiches au format A4, à imprimer et à afficher au stand. Chaque bouton imprime une seule affiche ; le bouton Imprimer du haut les imprime toutes.',
        sections=[
            ('regles-or', 'Affiche 1', 'Les quatre règles d’or', affiche('aff-or', 'Les quatre règles d’or',
             '<ol class="aff-or"><li>Une arme est toujours considérée comme chargée.</li><li>Elle n’est jamais dirigée vers quelqu’un.</li>'
             '<li>Le doigt reste hors de la détente.</li><li>On vérifie avant de manipuler.</li></ol>')),
            ('commandements', 'Affiche 2', 'Les commandements', affiche('aff-cmd', 'Les commandements du pas de tir', V.commandements() +
             '<p class="aff-fort">Tout le monde peut crier « Stop ».</p>')),
            ('urgence', 'Affiche 3', 'En cas d’accident', affiche('aff-urgence', 'En cas d’accident',
             '<ol class="aff-pas"><li><b>Protéger</b> Arrêt des tirs, armes en sécurité.</li><li><b>Alerter</b> 15 · 18 · 112</li><li><b>Secourir</b> Trousse, comprimer une plaie, ne pas déplacer.</li></ol>'
             '<ul class="num"><li><b>15</b><span>SAMU</span></li><li><b>17</b><span>Police, gendarmerie</span></li><li><b>18</b><span>Pompiers</span></li><li><b>112</b><span>Urgence européenne</span></li><li><b>114</b><span>Par SMS</span></li></ul>'
             '<p class="aff-champ">Adresse du stand : <span></span></p><p class="aff-champ">La trousse de secours est : <span></span></p>')),
            ('fin', 'Affiche 4', 'Avant de quitter le pas de tir', affiche('aff-fin', 'Avant de quitter le pas de tir',
             '<ol class="aff-or"><li>Arme déchargée et ouverte.</li><li>Drapeau de sécurité en place.</li><li>Arme dans sa mallette, munitions à part.</li>'
             '<li>Rien d’oublié au poste.</li><li>Mains lavées.</li></ol>') + AFF_JS),
        ]))

    def cl(lid, titre, items):
        lis = ''.join(f'<li><input type="checkbox" id="{lid}-{n}"><label for="{lid}-{n}">{it}</label></li>' for n, it in enumerate(items))
        return (f'<ul class="cl" id="{lid}">{lis}</ul>'
                f'<p><button type="button" class="dop-btn btn2 cl-raz" data-cl="{lid}">Tout décocher</button></p>')

    CL_JS = ('<script>(function(){var K="mts-secu-cl",s={};try{s=JSON.parse(localStorage.getItem(K)||"{}")||{}}catch(e){}'
             'function w(){try{localStorage.setItem(K,JSON.stringify(s))}catch(e){}}'
             'document.querySelectorAll(".cl input[type=checkbox]").forEach(function(c){c.checked=!!s[c.id];c.addEventListener("change",function(){s[c.id]=c.checked;w()})});'
             'document.querySelectorAll(".cl-raz").forEach(function(b){b.addEventListener("click",function(){document.querySelectorAll("#"+b.dataset.cl+" input").forEach(function(c){c.checked=false;s[c.id]=false});w()})})})();</script>')
    PAGES.append(dict(
        f='check-lists.html', maj=MAJ2, h1='Les listes à cocher', court='Listes à cocher', kicker='Pour ne rien oublier', partage='pas-de-tir', parent='index.html',
        titre='Listes à cocher pour le tireur et l’encadrant – Sécurité – MonTirSportif',
        desc='Quatre listes à cocher sur votre téléphone : avant de partir au stand, au poste avant de tirer, ouvrir le stand et fermer le stand.',
        lead='Cochez au fur et à mesure. Vos cases restent cochées sur ce téléphone, même hors connexion, jusqu’à ce que vous les décochiez.',
        sections=[
            ('cl-partir', 'Le tireur', 'Avant de partir au stand', cl('cl-partir', 'Avant de partir', [
                'Licence de l’année sur moi.', 'Arme vide, drapeau en place, dans sa mallette fermée.', 'Munitions à part, dans leur boîte.',
                'Lunettes et protections auditives.', 'Cylindre d’air ou de CO2 dans sa date limite.'])),
            ('cl-poste', 'Le tireur', 'Au poste, avant de tirer', cl('cl-poste', 'Au poste', [
                'Mallette posée, ouverture vers les cibles.', 'Arme sortie seulement avec l’accord de l’encadrant.', 'Arme vérifiée vide, drapeau en place.',
                'Lunettes et casque en place.', 'Je sais qui dirige le pas de tir.'])),
            ('cl-ouvrir', 'L’encadrant', 'Ouvrir le stand', cl('cl-ouvrir', 'Ouvrir', [
                'Affichage obligatoire et règlement intérieur en place.', 'Trousse de secours complète et accessible.', 'Téléphone chargé, adresse du stand connue.',
                'Buttes, cibles et éclairage vérifiés.', 'Nombre de tireurs adapté à ce que je peux surveiller.'])),
            ('cl-fermer', 'L’encadrant', 'Fermer le stand', cl('cl-fermer', 'Fermer', [
                'Toutes les armes mises en sécurité et vérifiées.', 'Aucune arme ni munition oubliée aux postes.', 'Étuis et plombs ramassés, sol nettoyé à l’humide.',
                'Incidents notés dans le registre du club.', 'Locaux et armoires fermés à clé.']) + CL_JS +
             savoir('<p>Rien n’est envoyé : les cases cochées restent dans votre navigateur. Pour un affichage au mur, voir <a href="affiches.html">les affiches</a>.</p>')),
        ]))

    FI_JS = ('<script>(function(){var K="mts-secu-fiche",f=document.getElementById("fiche-pa"),d={};try{d=JSON.parse(localStorage.getItem(K)||"{}")||{}}catch(e){}'
             'f.querySelectorAll("input,textarea").forEach(function(e){if(e.type==="checkbox")e.checked=!!d[e.id];else if(d[e.id])e.value=d[e.id];'
             'e.addEventListener("input",s);e.addEventListener("change",s)});'
             'function s(){f.querySelectorAll("input,textarea").forEach(function(e){d[e.id]=e.type==="checkbox"?e.checked:e.value});try{localStorage.setItem(K,JSON.stringify(d))}catch(x){}}'
             'document.getElementById("fi-print").addEventListener("click",function(){window.print()});'
             'document.getElementById("fi-raz").addEventListener("click",function(){f.reset();d={};try{localStorage.removeItem(K)}catch(x){}})})();</script>')
    tr = [('fi-t1', 'Le règlement du club'), ('fi-t2', 'La formation du tireur'), ('fi-t3', 'L’encadrant'), ('fi-t4', 'Le matériel et le stand'), ('fi-t5', 'L’organisation de la séance')]
    form = ('<form class="fiche" id="fiche-pa" onsubmit="return false">'
            '<p><label for="fi-date">Date</label><input type="date" id="fi-date"></p>'
            '<p><label for="fi-lieu">Lieu, poste, discipline</label><input type="text" id="fi-lieu"></p>'
            '<p><label for="fi-quoi">Ce qui s’est passé</label><textarea id="fi-quoi" rows="4"></textarea></p>'
            '<fieldset><legend>Les tranches qui avaient un trou</legend>' +
            ''.join(f'<p class="fi-c"><input type="checkbox" id="{i}"><label for="{i}">{t}</label></p>' for i, t in tr) +
            '</fieldset>'
            '<p><label for="fi-arret">Ce qui a arrêté le danger</label><textarea id="fi-arret" rows="3"></textarea></p>'
            '<p><label for="fi-change">Ce que le club change</label><textarea id="fi-change" rows="3"></textarea></p>'
            '<p><label for="fi-qui">Qui s’en occupe, et pour quand</label><input type="text" id="fi-qui"></p>'
            '<p class="no-print fi-btns"><button type="button" class="dop-btn" id="fi-print">Imprimer la fiche</button> '
            '<button type="button" class="dop-btn btn2" id="fi-raz">Effacer la fiche</button></p></form>' + FI_JS)
    PAGES.append(dict(
        f='fiche-presque-accident.html', maj=MAJ2, h1='La fiche de presque-accident', court='Fiche de presque-accident', kicker='James Reason · Au club', partage='reason', parent='james-reason.html',
        titre='Fiche de presque-accident pour le club de tir – Sécurité – MonTirSportif',
        desc='Une fiche à remplir ou à imprimer pour noter un presque-accident au stand, sans chercher de coupable : ce qui s’est passé, les trous, ce que le club change.',
        lead='Un presque-accident est une chance : il montre un trou avant que quelqu’un soit blessé. Cette fiche aide à le décrire et à le boucher, sans chercher de coupable.',
        sections=[
            ('fiche', 'À remplir', 'La fiche',
             savoir('<p>Rien n’est envoyé : la fiche reste sur votre téléphone ou votre ordinateur jusqu’à ce que vous l’effaciez. Imprimez-la pour le registre du club.</p>') + form),
            ('esprit', 'L’esprit de la fiche', 'Sans chercher de coupable',
             ul('Pas de nom : on décrit une situation, pas une personne.', 'On cherche les trous dans les tranches, comme dans le modèle de James Reason.',
                'On remercie celui qui raconte : sans lui, le trou serait resté caché.') +
             '<p>Pour comprendre la méthode : <a href="james-reason-erreurs.html">les erreurs et la culture juste</a>.</p>'),
        ]))
