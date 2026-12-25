/* MonTirSportif – site Sécurité : fonctionnement hors connexion (application installable).
   À chaque modification importante du site, augmenter VERSION pour que les téléphones récupèrent la nouvelle version. */
var VERSION = 'mts-secu-2026-12-24-mlaic6-sans-activite';
var PRECACHE = [
  "./",
  "index.html",
  "regles.html",
  "pas-de-tir.html",
  "incidents.html",
  "transport.html",
  "encadrer.html",
  "james-reason.html",
  "james-reason-stand.html",
  "james-reason-exercices.html",
  "james-reason-erreurs.html",
  "accessibilite.html",
  "enfants.html",
  "affiches.html",
  "check-lists.html",
  "fiche-presque-accident.html",
  "plan-du-site.html",
  "a-propos.html",
  "offline.html",
  "css/site.css?v=20261216qcm",
  "img/logo.webp",
  "img/icones.svg",
  "img/picto-secu.webp",
  "img/favicon-secu.png",
  "img/favicon-secu.svg",
  "js/nav.js?v=20261224mlaic6",
  "js/search.js?v=20261216qcm",
  "js/share.js?v=20261216qcm",
  "js/listen.js?v=20261216qcm",
  "js/search-index.js",
  "manifest.webmanifest",
  "en/",
  "en/index.html",
  "en/plan-du-site.html",
  "en/regles.html",
  "en/pas-de-tir.html",
  "en/incidents.html",
  "en/transport.html",
  "en/encadrer.html",
  "en/james-reason.html",
  "en/james-reason-stand.html",
  "en/james-reason-exercices.html",
  "en/james-reason-erreurs.html",
  "en/enfants.html",
  "en/affiches.html",
  "en/check-lists.html",
  "en/fiche-presque-accident.html",
  "en/a-propos.html",
  "en/accessibilite.html",
  "en/offline.html",
  "js/i18n-en.js?v=20261216qcm",
  "js/search-index-en.js",
  "de/",
  "de/index.html",
  "de/plan-du-site.html",
  "de/regles.html",
  "de/pas-de-tir.html",
  "de/incidents.html",
  "de/transport.html",
  "de/encadrer.html",
  "de/james-reason.html",
  "de/james-reason-stand.html",
  "de/james-reason-exercices.html",
  "de/james-reason-erreurs.html",
  "de/enfants.html",
  "de/affiches.html",
  "de/check-lists.html",
  "de/fiche-presque-accident.html",
  "de/a-propos.html",
  "de/accessibilite.html",
  "de/offline.html",
  "js/i18n-de.js?v=20261216qcm",
  "js/search-index-de.js",
  "es/",
  "es/index.html",
  "es/plan-du-site.html",
  "es/regles.html",
  "es/pas-de-tir.html",
  "es/incidents.html",
  "es/transport.html",
  "es/encadrer.html",
  "es/james-reason.html",
  "es/james-reason-stand.html",
  "es/james-reason-exercices.html",
  "es/james-reason-erreurs.html",
  "es/enfants.html",
  "es/affiches.html",
  "es/check-lists.html",
  "es/fiche-presque-accident.html",
  "es/a-propos.html",
  "es/accessibilite.html",
  "es/offline.html",
  "js/i18n-es.js?v=20261216qcm",
  "js/search-index-es.js",
  "it/",
  "it/index.html",
  "it/plan-du-site.html",
  "it/regles.html",
  "it/pas-de-tir.html",
  "it/incidents.html",
  "it/transport.html",
  "it/encadrer.html",
  "it/james-reason.html",
  "it/james-reason-stand.html",
  "it/james-reason-exercices.html",
  "it/james-reason-erreurs.html",
  "it/enfants.html",
  "it/affiches.html",
  "it/check-lists.html",
  "it/fiche-presque-accident.html",
  "it/a-propos.html",
  "it/accessibilite.html",
  "it/offline.html",
  "js/i18n-it.js?v=20261216qcm",
  "js/search-index-it.js",
  "pt/",
  "pt/index.html",
  "pt/plan-du-site.html",
  "pt/regles.html",
  "pt/pas-de-tir.html",
  "pt/incidents.html",
  "pt/transport.html",
  "pt/encadrer.html",
  "pt/james-reason.html",
  "pt/james-reason-stand.html",
  "pt/james-reason-exercices.html",
  "pt/james-reason-erreurs.html",
  "pt/enfants.html",
  "pt/affiches.html",
  "pt/check-lists.html",
  "pt/fiche-presque-accident.html",
  "pt/a-propos.html",
  "pt/accessibilite.html",
  "pt/offline.html",
  "js/i18n-pt.js?v=20261216qcm",
  "js/search-index-pt.js"
];

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(VERSION).then(function (c) {
    return Promise.all(PRECACHE.map(function (u) {
      return c.add(new Request(u, { cache: 'reload' })).catch(function () {});
    }));
  }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k.indexOf('mts-secu-') === 0 && k !== VERSION; })
      .map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

function fromCache(req) {
  return caches.match(req).then(function (r) { return r || caches.match(req, { ignoreSearch: true }); });
}

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET') return;
  var url = new URL(req.url);
  if (url.origin !== location.origin) return; /* Google, YouTube… : jamais interceptés */

  /* Pages : réseau d'abord (pour avoir la dernière version), sinon la copie enregistrée */
  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then(function (res) {
      if (res.ok) { var copy = res.clone(); caches.open(VERSION).then(function (c) { c.put(req, copy); }); }
      return res;
    }).catch(function () {
      return fromCache(req).then(function (r) { return r || caches.match('offline.html'); });
    }));
    return;
  }

  /* Fichiers (CSS, JS, images, polices) : la copie enregistrée tout de suite, mise à jour en arrière-plan */
  if (/\.(pdf|mp4)$/i.test(url.pathname)) return; /* gros documents : pas enregistrés */
  /* Une adresse exacte déjà enregistrée sert tout de suite. Une nouvelle adresse (ex. site.css?v=nouvelle)
     passe par le réseau : changer le ?v= d'un fichier le met donc à jour immédiatement. */
  e.respondWith(caches.match(req).then(function (cached) {
    var net = fetch(req).then(function (res) {
      if (res.ok) { var copy = res.clone(); caches.open(VERSION).then(function (c) { c.put(req, copy); }); }
      return res;
    });
    if (cached) { net.catch(function () {}); return cached; }
    return net.catch(function () { return caches.match(req, { ignoreSearch: true }); });
  }));
});
