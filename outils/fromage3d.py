#!/usr/bin/env python3
"""Ajoute le fromage suisse en 3D à la page James Reason, dans les 6 langues.
Appelé à la fin de outils/pages.py (après traduire.py) ; peut aussi se lancer seul : python3 outils/fromage3d.py
Le bloc est encadré par <!-- fromage-3d --> … <!-- /fromage-3d --> : relancer le script le remplace.
Le code 3D est dans outils/fromage3d/fromage.js ; js/fromage-3d.min.js se reconstruit avec
  cd outils/fromage3d && npm install three esbuild && node build.mjs   (puis copier dist/fromage-3d.min.js dans js/)"""
import json, pathlib

R = pathlib.Path(__file__).resolve().parent.parent
V = "20261215f3d"

L = {
 "": dict(
  h3="En 3D : à vous de jouer",
  p="Faites tourner le fromage avec la souris ou le doigt. Ouvrez ou fermez la faille de chaque tranche, en touchant la tranche ou son bouton, puis lancez le danger : il s’arrête sur la première barrière qui tient.",
  slices=[["Le règlement", "du club"], ["La formation", "du tireur"], ["L’encadrant", "au pas de tir"], ["Le matériel", "et le stand"]],
  start="Danger", end="Accident", open="Faille ouverte", closed="Barrière fermée", launch="Lancer le danger",
  alignAll="Aligner toutes les failles", closeAll="Tout refermer", random="Au hasard",
  stopped="Arrêté par « {t} » : cette barrière a tenu. Pas d’accident.",
  through="Toutes les failles sont alignées : le danger traverse les quatre tranches. C’est l’accident.",
  alignedMsg="Toutes les failles sont alignées. Lancez le danger pour voir.", closedMsg="Toutes les barrières sont fermées.",
  hint="Une seule barrière fermée suffit à arrêter le danger.",
  webgl="La 3D n’est pas disponible sur cet appareil : le schéma ci-dessus montre le même principe.",
  aria="Fromage suisse en 3D : quatre tranches et une flèche rouge, le danger", group="Les quatre barrières", load="Chargement de la 3D…"),
 "en/": dict(
  h3="In 3D: your turn",
  p="Turn the cheese with your mouse or finger. Open or close the hole in each slice, by tapping the slice or its button, then launch the danger: it stops at the first barrier that holds.",
  slices=[["The rules", "of the club"], ["The training", "of the shooter"], ["The instructor", "on the firing line"], ["The equipment", "and the range"]],
  start="Danger", end="Accident", open="Hole open", closed="Barrier closed", launch="Launch the danger",
  alignAll="Line up all the holes", closeAll="Close everything", random="Random",
  stopped="Stopped by “{t}”: this barrier held. No accident.",
  through="All the holes are lined up: the danger goes through all four slices. That is the accident.",
  alignedMsg="All the holes are lined up. Launch the danger to see.", closedMsg="All the barriers are closed.",
  hint="A single closed barrier is enough to stop the danger.",
  webgl="3D is not available on this device: the diagram above shows the same idea.",
  aria="Swiss cheese in 3D: four slices and a red arrow, the danger", group="The four barriers", load="Loading the 3D…"),
 "de/": dict(
  h3="In 3D: Sie sind dran",
  p="Drehen Sie den Käse mit der Maus oder dem Finger. Öffnen oder schließen Sie das Loch jeder Scheibe, indem Sie die Scheibe oder ihre Schaltfläche antippen, und schicken Sie dann die Gefahr los: Sie bleibt an der ersten Barriere hängen, die hält.",
  slices=[["Die Regeln", "des Vereins"], ["Die Ausbildung", "des Schützen"], ["Die Aufsicht", "an der Schießlinie"], ["Das Material", "und der Stand"]],
  start="Gefahr", end="Unfall", open="Loch offen", closed="Barriere zu", launch="Gefahr loslassen",
  alignAll="Alle Löcher ausrichten", closeAll="Alles schließen", random="Zufällig",
  stopped="Gestoppt von „{t}“: Diese Barriere hat gehalten. Kein Unfall.",
  through="Alle Löcher liegen in einer Linie: Die Gefahr geht durch alle vier Scheiben. Das ist der Unfall.",
  alignedMsg="Alle Löcher liegen in einer Linie. Lassen Sie die Gefahr los, um es zu sehen.", closedMsg="Alle Barrieren sind geschlossen.",
  hint="Eine einzige geschlossene Barriere reicht, um die Gefahr aufzuhalten.",
  webgl="3D ist auf diesem Gerät nicht verfügbar: Das Schema oben zeigt dasselbe Prinzip.",
  aria="Schweizer Käse in 3D: vier Scheiben und ein roter Pfeil, die Gefahr", group="Die vier Barrieren", load="3D wird geladen…"),
 "es/": dict(
  h3="En 3D: te toca a ti",
  p="Gira el queso con el ratón o con el dedo. Abre o cierra el agujero de cada loncha, tocando la loncha o su botón, y lanza el peligro: se detiene en la primera barrera que aguanta.",
  slices=[["El reglamento", "del club"], ["La formación", "del tirador"], ["El monitor", "en la línea de tiro"], ["El material", "y la galería"]],
  start="Peligro", end="Accidente", open="Agujero abierto", closed="Barrera cerrada", launch="Lanzar el peligro",
  alignAll="Alinear todos los agujeros", closeAll="Cerrarlo todo", random="Al azar",
  stopped="Detenido por «{t}»: esta barrera ha aguantado. No hay accidente.",
  through="Todos los agujeros están alineados: el peligro atraviesa las cuatro lonchas. Es el accidente.",
  alignedMsg="Todos los agujeros están alineados. Lanza el peligro para verlo.", closedMsg="Todas las barreras están cerradas.",
  hint="Basta una sola barrera cerrada para detener el peligro.",
  webgl="El 3D no está disponible en este dispositivo: el esquema de arriba muestra el mismo principio.",
  aria="Queso suizo en 3D: cuatro lonchas y una flecha roja, el peligro", group="Las cuatro barreras", load="Cargando el 3D…"),
 "it/": dict(
  h3="In 3D: tocca a te",
  p="Fai girare il formaggio con il mouse o con il dito. Apri o chiudi il buco di ogni fetta, toccando la fetta o il suo pulsante, poi lancia il pericolo: si ferma alla prima barriera che tiene.",
  slices=[["Il regolamento", "del club"], ["La formazione", "del tiratore"], ["L’istruttore", "sulla linea di tiro"], ["L’attrezzatura", "e il poligono"]],
  start="Pericolo", end="Incidente", open="Buco aperto", closed="Barriera chiusa", launch="Lancia il pericolo",
  alignAll="Allinea tutti i buchi", closeAll="Chiudi tutto", random="A caso",
  stopped="Fermato da «{t}»: questa barriera ha tenuto. Nessun incidente.",
  through="Tutti i buchi sono allineati: il pericolo attraversa le quattro fette. È l’incidente.",
  alignedMsg="Tutti i buchi sono allineati. Lancia il pericolo per vedere.", closedMsg="Tutte le barriere sono chiuse.",
  hint="Basta una sola barriera chiusa per fermare il pericolo.",
  webgl="Il 3D non è disponibile su questo dispositivo: lo schema qui sopra mostra lo stesso principio.",
  aria="Formaggio svizzero in 3D: quattro fette e una freccia rossa, il pericolo", group="Le quattro barriere", load="Caricamento del 3D…"),
 "pt/": dict(
  h3="Em 3D: é a sua vez",
  p="Rode o queijo com o rato ou com o dedo. Abra ou feche o buraco de cada fatia, tocando na fatia ou no seu botão, e depois lance o perigo: ele para na primeira barreira que aguenta.",
  slices=[["O regulamento", "do clube"], ["A formação", "do atirador"], ["O monitor", "na linha de tiro"], ["O material", "e a carreira"]],
  start="Perigo", end="Acidente", open="Buraco aberto", closed="Barreira fechada", launch="Lançar o perigo",
  alignAll="Alinhar todos os buracos", closeAll="Fechar tudo", random="Ao acaso",
  stopped="Travado por «{t}»: esta barreira aguentou. Sem acidente.",
  through="Todos os buracos estão alinhados: o perigo atravessa as quatro fatias. É o acidente.",
  alignedMsg="Todos os buracos estão alinhados. Lance o perigo para ver.", closedMsg="Todas as barreiras estão fechadas.",
  hint="Basta uma única barreira fechada para travar o perigo.",
  webgl="O 3D não está disponível neste dispositivo: o esquema acima mostra o mesmo princípio.",
  aria="Queijo suíço em 3D: quatro fatias e uma seta vermelha, o perigo", group="As quatro barreiras", load="A carregar o 3D…"),
}

CSS = """<style>
.f3d{margin:1.4rem 0 .4rem;background:#fff;border:1px solid #e3e6ea;border-radius:16px;padding:.9rem;box-shadow:0 1px 3px rgba(20,30,50,.06)}
.f3d-stage{position:relative;height:380px;border-radius:12px;overflow:hidden;background:radial-gradient(ellipse at 50% 35%,#fffaf0 0%,#f4efe4 70%,#ece5d6 100%);touch-action:none;cursor:grab}
.f3d-stage:active{cursor:grabbing}
.f3d-stage canvas{display:block;width:100%;height:100%}
.f3d-labels{position:absolute;inset:0;pointer-events:none}
.f3d-lab{font:600 12px/1.2 system-ui,sans-serif;color:#2b2f36;text-align:center;background:rgba(255,255,255,.85);border-radius:8px;padding:3px 7px;box-shadow:0 1px 3px rgba(0,0,0,.12);white-space:nowrap}
.f3d-lab small{display:block;font-weight:400;color:#5a6676;font-size:11px}
.f3d-start,.f3d-end{color:#b3261e;font-size:13px}
.f3d-lab i,.f3d-chips i{font-style:normal;display:inline-flex;align-items:center;justify-content:center;width:1.35em;height:1.35em;border-radius:50%;background:var(--acc,#7E6200);color:#fff;font-size:.78em;margin-right:.35em;vertical-align:.08em}
.f3d-slice i{display:none}
.f3d-load,.f3d-nogl{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;margin:0;padding:1rem;text-align:center;color:#5a6676}
.f3d-chips,.f3d-btns{display:flex;flex-wrap:wrap;gap:.45rem;margin-top:.7rem}
.f3d-chips button{flex:1 1 140px;text-align:left;border:2px solid #d9c9a0;background:#fffdf6;border-radius:12px;padding:.45rem .7rem;cursor:pointer;font:inherit;color:#2b2f36}
.f3d-chips button b{display:block;font-size:.92rem}
.f3d-chips button small{display:block;font-size:.8rem;color:#2e7d32}
.f3d-chips button.ouverte{border-color:#c4302b;background:#fff3f1}
.f3d-chips button.ouverte small{color:#b3261e}
.f3d-btns button{border:1px solid #cfd5dd;background:#fff;border-radius:99px;padding:.45rem .95rem;cursor:pointer;font:inherit;color:#2b2f36}
.f3d-btns button.f3d-prim{background:var(--acc,#7E6200);border-color:var(--acc,#7E6200);color:#fff;font-weight:600}
.f3d-chips button:focus-visible,.f3d-btns button:focus-visible{outline:3px solid var(--acc,#7E6200);outline-offset:2px}
.f3d-status{min-height:1.4em;margin:.6rem 0 0;font-weight:600;color:#2b2f36}
@media (max-width:560px){.f3d-stage{height:290px}.f3d-lab{font-size:11px;padding:2px 5px}.f3d-lab small,.f3d-slice b{display:none}.f3d-slice i{display:inline-flex;margin:0;width:1.7em;height:1.7em;font-size:12px}.f3d-slice{background:none;box-shadow:none;padding:0}.f3d-start,.f3d-end{font-size:11px}}
@media print{.f3d{display:none}}
</style>"""


def bloc(l):
    d = L[l]
    p = "../" if l else ""
    l10n = {k: d[k] for k in ("start", "end", "open", "closed", "launch", "alignAll", "closeAll", "random",
                               "stopped", "through", "alignedMsg", "closedMsg", "hint", "webgl")}
    l10n["slices"] = [{"t": t, "s": s} for t, s in d["slices"]]
    j = json.dumps(l10n, ensure_ascii=False).replace("&", "&amp;").replace("'", "&#39;")
    loader = ("<script>(function(){var el=document.querySelector('[data-fromage-3d]');if(!el)return;var done=0;"
              "function go(){if(done)return;done=1;var s=document.createElement('script');"
              f"s.src='{p}js/fromage-3d.min.js?v={V}';s.async=true;document.body.appendChild(s);}}"
              "if('IntersectionObserver' in window){new IntersectionObserver(function(e,o){if(e[0].isIntersecting){o.disconnect();go();}},{rootMargin:'400px'}).observe(el);}else go();})();</script>")
    return (f'<!-- fromage-3d -->{CSS}<h3 style="margin-top:1.6rem">{d["h3"]}</h3><p>{d["p"]}</p>'
            f'<div class="f3d" data-fromage-3d data-l10n=\'{j}\'>'
            f'<div class="f3d-stage" role="img" aria-label="{d["aria"]}"><p class="f3d-load">{d["load"]}</p></div>'
            f'<div class="f3d-chips" role="group" aria-label="{d["group"]}"></div><div class="f3d-btns"></div>'
            f'<p class="f3d-status" aria-live="polite"></p></div>{loader}<!-- /fromage-3d -->')


for l in L:
    f = R / (l + "james-reason.html")
    s = f.read_text(encoding="utf-8")
    if "<!-- fromage-3d -->" in s:
        a = s.index("<!-- fromage-3d -->"); b = s.index("<!-- /fromage-3d -->") + len("<!-- /fromage-3d -->")
        s = s[:a] + s[b:]
    i = s.index('<section id="fromage-image"'); j = s.index("</section>", i)
    k = s.rfind('<div class="enc-ret" role="note">', i, j)
    assert k > 0, l
    end = s.index("</div>", s.index("</p>", s.index("</p>", k) + 4)) + 6
    s = s[:end] + bloc(l) + s[end:]
    f.write_text(s, encoding="utf-8")
    print("fromage 3D :", l or "fr")
