/* MonTirSportif – le modèle du fromage suisse (James Reason) en 3D.
   Quatre tranches = quatre barrières de sécurité. Chaque tranche a une faille
   que l'on ouvre (alignée sur la trajectoire) ou que l'on ferme. Le danger part
   de la gauche : il s'arrête sur la première barrière fermée, ou traverse tout. */
import {
  Scene, PerspectiveCamera, WebGLRenderer, Color, HemisphereLight, DirectionalLight,
  Shape, Path, ExtrudeGeometry, MeshStandardMaterial, Mesh, Group, SphereGeometry,
  CylinderGeometry, ConeGeometry, MeshBasicMaterial, Vector2, Vector3, Raycaster,
  SRGBColorSpace, PlaneGeometry, CircleGeometry, RingGeometry, DoubleSide
} from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { CSS2DRenderer, CSS2DObject } from 'three/examples/jsm/renderers/CSS2DRenderer.js';

const W = 2.0;      // largeur d'une tranche (axe z)
const H = 2.0;      // hauteur (axe y)
const T = 0.16;     // épaisseur (axe x)
const GAP = 1.85;   // espace entre tranches
const R_FAILLE = 0.27;
const DECALAGE = 0.78; // déplacement vertical d'une tranche dont la faille est fermée

function rng(seed) { return function () { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; }; }

function trancheGeometry(seed) {
  const r = 0.16, w = W / 2, h = H / 2;
  const s = new Shape();
  s.moveTo(-w + r, -h); s.lineTo(w - r, -h); s.quadraticCurveTo(w, -h, w, -h + r);
  s.lineTo(w, h - r); s.quadraticCurveTo(w, h, w - r, h); s.lineTo(-w + r, h);
  s.quadraticCurveTo(-w, h, -w, h - r); s.lineTo(-w, -h + r); s.quadraticCurveTo(-w, -h, -w + r, -h);
  // la faille, au centre de la tranche
  const f = new Path(); f.absarc(0, 0, R_FAILLE, 0, Math.PI * 2, true); s.holes.push(f);
  // des petits trous décoratifs, loin du centre
  const rand = rng(seed); const trous = [];
  let essais = 0;
  while (trous.length < 6 && essais < 400) {
    essais++;
    const rr = 0.07 + rand() * 0.13;
    const x = (rand() * 2 - 1) * (w - rr - 0.14), y = (rand() * 2 - 1) * (h - rr - 0.14);
    if (Math.hypot(x, y) < R_FAILLE + rr + 0.18) continue;
    if (Math.abs(y - DECALAGE) < 0.42 && Math.abs(x) < 0.5) continue; // pas de trou sur la trajectoire quand la faille est fermée
    if (trous.some(t => Math.hypot(t[0] - x, t[1] - y) < t[2] + rr + 0.1)) continue;
    trous.push([x, y, rr]);
    const p = new Path(); p.absarc(x, y, rr, 0, Math.PI * 2, true); s.holes.push(p);
  }
  const g = new ExtrudeGeometry(s, { depth: T, bevelEnabled: true, bevelThickness: 0.025, bevelSize: 0.025, bevelSegments: 2, curveSegments: 28 });
  g.translate(0, 0, -T / 2);
  g.rotateY(Math.PI / 2); // l'épaisseur passe sur l'axe x (axe du danger)
  return g;
}

function etiquette(html, cls) {
  const d = document.createElement('div');
  d.className = 'f3d-lab ' + (cls || '');
  d.innerHTML = html;
  return new CSS2DObject(d);
}

export function mount(root) {
  if (root.dataset.f3dOk) return; root.dataset.f3dOk = '1';
  const L = JSON.parse(root.getAttribute('data-l10n') || '{}');
  const reduit = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  const stage = root.querySelector('.f3d-stage');
  const status = root.querySelector('.f3d-status');
  const chips = root.querySelector('.f3d-chips');
  const btns = root.querySelector('.f3d-btns');

  const ld = stage.querySelector('.f3d-load'); if (ld) ld.remove();
  let renderer;
  try {
    renderer = new WebGLRenderer({ antialias: true, alpha: true });
  } catch (e) {
    stage.innerHTML = '<p class="f3d-nogl">' + (L.webgl || '3D indisponible sur cet appareil.') + '</p>';
    return;
  }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.outputColorSpace = SRGBColorSpace;
  stage.appendChild(renderer.domElement);
  const labels = new CSS2DRenderer();
  labels.domElement.className = 'f3d-labels';
  stage.appendChild(labels.domElement);

  const scene = new Scene();
  const camera = new PerspectiveCamera(38, 1, 0.1, 100);
  camera.position.set(-4.4, 2.3, 6.6);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true; controls.enablePan = false;
  controls.minDistance = 4.5; controls.maxDistance = 13;
  controls.minPolarAngle = 0.35; controls.maxPolarAngle = 1.75;
  controls.target.set(0.2, -0.15, 0);

  scene.add(new HemisphereLight(0xffffff, 0x8a7a55, 1.6));
  const sun = new DirectionalLight(0xffffff, 2.2); sun.position.set(-3, 5, 4); scene.add(sun);
  const back = new DirectionalLight(0xfff2cc, 0.8); back.position.set(4, 2, -4); scene.add(back);

  // sol discret
  const sol = new Mesh(new CircleGeometry(5.2, 64), new MeshBasicMaterial({ color: 0x1d2a3a, transparent: true, opacity: 0.06 }));
  sol.rotation.x = -Math.PI / 2; sol.position.set(0.4, -H / 2 - DECALAGE - 0.08, 0); scene.add(sol);

  const noms = L.slices || [{ t: 'Drapeau', s: 'arme en sécurité' }, { t: 'Canon', s: 'vers les cibles' }, { t: 'Index', s: 'hors de la détente' }, { t: 'Responsable', s: 'de tir vigilant' }];
  const n = noms.length;
  const x0 = -((n - 1) * GAP) / 2;
  const fromage = new MeshStandardMaterial({ color: 0xf5c542, roughness: 0.62, metalness: 0.0 });

  const tranches = noms.map((nm, i) => {
    const mat = fromage.clone();
    const m = new Mesh(trancheGeometry(1234 + i * 977), mat);
    const g = new Group(); g.add(m);
    g.position.set(x0 + i * GAP, 0, 0);
    scene.add(g);
    const anneau = new Mesh(new RingGeometry(R_FAILLE + 0.005, R_FAILLE + 0.075, 48), new MeshBasicMaterial({ color: 0xd93a2f, side: DoubleSide }));
    anneau.rotation.y = Math.PI / 2; anneau.position.x = -T / 2 - 0.035; g.add(anneau);
    const anneau2 = anneau.clone(); anneau2.position.x = T / 2 + 0.035; g.add(anneau2);
    const lab = etiquette('<i>' + (i + 1) + '</i><b>' + nm.t + '</b><small>' + nm.s + '</small>', 'f3d-slice');
    lab.position.set(0, H / 2 + 0.42, 0); g.add(lab);
    return { g, m, mat, anneaux: [anneau, anneau2], ouverte: i < 2, y: 0, cible: 0, flash: 0, nom: nm.t };
  });

  // départ et arrivée
  const xStart = x0 - 1.9, xEnd = x0 + (n - 1) * GAP + 1.9;
  const depart = etiquette('⚠️ ' + (L.start || 'Un coup non voulu'), 'f3d-start'); depart.position.set(xStart + 0.5, 0.55, 0); scene.add(depart);
  const arrivee = etiquette('🚑 ' + (L.end || 'Un blessé'), 'f3d-end'); arrivee.position.set(xEnd, 0.55, 0); scene.add(arrivee);
  const cibleEnd = new Mesh(new RingGeometry(0.16, 0.3, 40), new MeshBasicMaterial({ color: 0xc4302b, side: DoubleSide, transparent: true, opacity: 0.85 }));
  cibleEnd.rotation.y = Math.PI / 2; cibleEnd.position.set(xEnd, 0, 0); scene.add(cibleEnd);

  // trajectoire en pointillé
  const traj = new Group(); scene.add(traj);
  for (let x = xStart + 0.3; x < xEnd - 0.2; x += 0.18) {
    const d = new Mesh(new SphereGeometry(0.03, 8, 8), new MeshBasicMaterial({ color: 0xc4302b, transparent: true, opacity: 0.55 }));
    d.position.set(x, 0, 0); traj.add(d);
  }

  // le danger : une flèche rouge
  const danger = new Group();
  const corps = new Mesh(new CylinderGeometry(0.07, 0.07, 0.7, 16), new MeshBasicMaterial({ color: 0xd93a2f }));
  corps.rotation.z = Math.PI / 2; corps.position.x = -0.35; danger.add(corps);
  const pointe = new Mesh(new ConeGeometry(0.16, 0.34, 20), new MeshBasicMaterial({ color: 0xd93a2f }));
  pointe.rotation.z = -Math.PI / 2; pointe.position.x = 0.15; danger.add(pointe);
  const halo = new Mesh(new SphereGeometry(0.24, 16, 16), new MeshBasicMaterial({ color: 0xff6a4d, transparent: true, opacity: 0.28 }));
  halo.position.x = 0.05; danger.add(halo);
  danger.position.set(xStart, 0, 0); danger.visible = false; scene.add(danger);

  function cibleY(t) { return t.ouverte ? 0 : -DECALAGE; } // tranche fermée : on la descend, la trajectoire passe dans le fromage plein
  tranches.forEach(t => { t.y = t.cible = cibleY(t); t.g.position.y = t.y; t.anneaux.forEach(r => r.visible = t.ouverte); });

  // ----- interface -----
  function majChips() {
    chips.querySelectorAll('button').forEach((b, i) => {
      const t = tranches[i];
      b.setAttribute('aria-pressed', t.ouverte ? 'true' : 'false');
      b.classList.toggle('ouverte', t.ouverte);
      b.querySelector('small').textContent = t.ouverte ? (L.open || 'Faille ouverte') : (L.closed || 'Barrière fermée');
    });
  }
  noms.forEach((nm, i) => {
    const b = document.createElement('button'); b.type = 'button';
    b.innerHTML = '<b><i>' + (i + 1) + '</i>' + nm.t + '</b><small></small>';
    b.addEventListener('click', () => basculer(i));
    chips.appendChild(b);
  });
  function bouton(txt, cls, fn) {
    const b = document.createElement('button'); b.type = 'button'; b.className = cls || ''; b.textContent = txt;
    b.addEventListener('click', fn); btns.appendChild(b); return b;
  }
  bouton('▶ ' + (L.launch || 'Lancer le danger'), 'f3d-prim', lancer);
  bouton(L.alignAll || 'Aligner toutes les failles', '', () => { tranches.forEach(t => t.ouverte = true); appliquer(); dire(L.alignedMsg || ''); });
  bouton(L.closeAll || 'Tout refermer', '', () => { tranches.forEach(t => t.ouverte = false); appliquer(); dire(L.closedMsg || ''); });
  bouton(L.random || 'Au hasard', '', () => { tranches.forEach(t => t.ouverte = Math.random() < 0.6); appliquer(); dire(''); });

  function dire(txt) { status.textContent = txt; }
  function appliquer() {
    tranches.forEach(t => { t.cible = cibleY(t); t.anneaux.forEach(r => r.visible = t.ouverte); });
    danger.visible = false; enVol = false; majChips(); reveiller();
  }
  function basculer(i) { tranches[i].ouverte = !tranches[i].ouverte; appliquer(); dire(''); }

  // clic sur une tranche dans la scène
  const ray = new Raycaster(); const ptr = new Vector2(); let downAt = null;
  renderer.domElement.addEventListener('pointerdown', e => { downAt = [e.clientX, e.clientY]; });
  renderer.domElement.addEventListener('pointerup', e => {
    if (!downAt || Math.hypot(e.clientX - downAt[0], e.clientY - downAt[1]) > 6) return;
    const r = renderer.domElement.getBoundingClientRect();
    ptr.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ptr, camera);
    const hit = ray.intersectObjects(tranches.map(t => t.m))[0];
    if (hit) basculer(tranches.findIndex(t => t.m === hit.object));
  });

  // ----- le lancer -----
  let enVol = false, arret = null, vitesse = reduit ? 99 : 3.2;
  function lancer() {
    tranches.forEach(t => { t.y = t.cible; t.g.position.y = t.y; });
    const bloque = tranches.findIndex(t => !t.ouverte);
    arret = bloque >= 0 ? { i: bloque, x: tranches[bloque].g.position.x - T / 2 - 0.2 } : null;
    danger.position.x = xStart; danger.visible = true; enVol = true; dire(''); reveiller();
  }
  function finVol() {
    enVol = false;
    if (arret) {
      const t = tranches[arret.i]; t.flash = 1;
      dire((L.stopped || 'Arrêté par la barrière « {t} ».').replace('{t}', t.nom));
    } else {
      cibleEnd.scale.setScalar(1.8);
      dire(L.through || 'Toutes les failles sont alignées : le danger traverse.');
    }
  }

  // ----- boucle d'animation (seulement quand c'est utile) -----
  let actif = false, visible = true, dernier = 0, calme = 0;
  function reveiller() { calme = 0; if (!actif && visible) { actif = true; dernier = performance.now(); requestAnimationFrame(boucle); } }
  controls.addEventListener('change', reveiller);
  function boucle(now) {
    const dt = Math.min(0.05, (now - dernier) / 1000); dernier = now;
    let bouge = controls.update();
    tranches.forEach(t => {
      const d = t.cible - t.y;
      if (Math.abs(d) > 0.001) { t.y += reduit ? d : d * Math.min(1, dt * 9); t.g.position.y = t.y; bouge = true; }
      if (t.flash > 0) { t.flash = Math.max(0, t.flash - dt * 1.6); t.mat.emissive.setRGB(0.9 * t.flash, 0.25 * t.flash, 0); bouge = true; }
    });
    if (cibleEnd.scale.x > 1.001) { cibleEnd.scale.setScalar(1 + (cibleEnd.scale.x - 1) * (1 - dt * 3)); bouge = true; }
    if (enVol) {
      danger.position.x += vitesse * dt * (reduit ? 10 : 1);
      const fin = arret ? arret.x : xEnd - 0.15;
      if (danger.position.x >= fin) { danger.position.x = fin; finVol(); }
      bouge = true;
    }
    renderer.render(scene, camera); labels.render(scene, camera);
    calme = bouge ? 0 : calme + 1;
    if (calme < 30 && visible) requestAnimationFrame(boucle); else actif = false;
  }

  function taille() {
    const w = stage.clientWidth, h = stage.clientHeight;
    renderer.setSize(w, h, false); labels.setSize(w, h);
    camera.aspect = w / h;
    const etroit = w < 520;
    if (etroit !== taille.etroit) {
      taille.etroit = etroit;
      if (etroit) camera.position.set(-2.9, 1.5, 9.4); else camera.position.set(-4.4, 2.3, 6.6);
      camera.fov = etroit ? 50 : 38;
      controls.target.set(0.4, -0.15, 0);
      camera.position.setLength(etroit ? 11.2 : 8.6);
    }
    camera.updateProjectionMatrix(); reveiller();
  }
  new ResizeObserver(taille).observe(stage);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(es => { visible = es[0].isIntersecting; if (visible) reveiller(); }).observe(stage);
  }
  majChips(); taille();
  dire(L.hint || '');
}

window.MTSFromage3D = { mount };
document.querySelectorAll('[data-fromage-3d]').forEach(mount);
