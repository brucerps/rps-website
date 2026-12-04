/* Rock Papers Scissors: cookie consent
   Google Tag Manager starts with every cookie switched off (Consent Mode v2, set in each page's <head>).
   A pop-up asks once: the choice is remembered on this device for 6 months (localStorage), then asked again, and can be
   changed any time from "Cookie settings" in the footer. When analytics is allowed, page speed (Core Web Vitals) goes to Google Analytics. */
(function () {
  var KEY = 'rps_consent';
  var KEEP = 182 * 24 * 3600 * 1000;   // about 6 months
  function read() {
    try { var c = JSON.parse(localStorage.getItem(KEY)); if (c && c.at && Date.now() - c.at < KEEP) return c; } catch (e) {}
    return null;
  }
  function gt() { window.dataLayer = window.dataLayer || []; window.dataLayer.push(arguments); }
  function apply(c) {
    var a = c.analytics ? 'granted' : 'denied', m = c.marketing ? 'granted' : 'denied';
    gt('consent', 'update', { analytics_storage: a, ad_storage: m, ad_user_data: m, ad_personalization: m });
    if (c.analytics) vitals();
  }
  function save(analytics, marketing) {
    var c = { analytics: !!analytics, marketing: !!marketing, at: Date.now(), v: 1 };
    try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) {}
    apply(c); close();
    window.dataLayer.push({ event: 'consent_saved', analytics: c.analytics, marketing: c.marketing });
  }

  // Core Web Vitals (LCP, INP, CLS, FCP, TTFB) → GA4 event "web_vitals", only after analytics consent
  var vitalsOn = false;
  function vitals() {
    if (vitalsOn) return; vitalsOn = true;
    var s = document.createElement('script');
    s.src = 'https://unpkg.com/web-vitals@4/dist/web-vitals.iife.js'; s.async = true;
    s.onload = function () {
      var wv = window.webVitals; if (!wv) return;
      var send = function (m) { window.dataLayer.push({ event: 'web_vitals', metric_name: m.name, metric_value: Math.round(m.name === 'CLS' ? m.value * 1000 : m.value), metric_rating: m.rating, metric_id: m.id, page_path: location.pathname }); };
      ['onLCP', 'onINP', 'onCLS', 'onFCP', 'onTTFB'].forEach(function (f) { if (wv[f]) wv[f](send); });
    };
    document.head.appendChild(s);
  }

  var box, veil, before;
  function close() {
    if (box) { box.remove(); box = null; }
    if (veil) { veil.remove(); veil = null; }
    document.documentElement.classList.remove('ck-open');
    if (before && before.focus) { try { before.focus(); } catch (e) {} } before = null;
  }
  function open(full) {
    if (box) { box.remove(); box = null; }
    var c = read() || { analytics: false, marketing: false };
    if (!veil) {
      before = document.activeElement;
      veil = document.createElement('div'); veil.className = 'cookie-veil'; veil.setAttribute('aria-hidden', 'true');
      document.body.appendChild(veil); document.documentElement.classList.add('ck-open');
    }
    box = document.createElement('div');
    box.className = 'cookie' + (full ? ' cookie-full' : '');
    box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-labelledby', 'ckH');
    box.innerHTML =
      '<p class="cookie-k">Before you explore</p><h2 id="ckH">We use cookies</h2>' +
      '<p>They show us which pages help people and keep the site fast. Nothing optional is stored until you choose, and we remember your choice on this device for 6 months. <a href="privacy.html#cookies">Read our cookie policy</a></p>' +
      (full ?
        '<div class="cookie-opts">' +
        '<label><input type="checkbox" checked disabled> <span><b>Necessary</b> Always on. Keeps the site working and remembers this choice.</span></label>' +
        '<label><input type="checkbox" id="ckA"' + (c.analytics ? ' checked' : '') + '> <span><b>Analytics</b> Google Analytics: which pages are visited and how fast they load. No names, no ads.</span></label>' +
        '<label><input type="checkbox" id="ckM"' + (c.marketing ? ' checked' : '') + '> <span><b>Marketing</b> Lets Google and Meta measure our ads and show you relevant ones.</span></label>' +
        '</div>' : '') +
      '<div class="cookie-b">' +
      (full ? '<button type="button" class="btn btn-primary btn-sm" data-ck="save"><span>Save choices</span></button>'
            : '<button type="button" class="btn btn-primary btn-sm" data-ck="all"><span>Accept all</span></button>') +
      '<button type="button" class="btn btn-ghost btn-sm" data-ck="none"><span>Only necessary</span></button>' +
      (full ? '' : '<button type="button" class="btn btn-ghost btn-sm" data-ck="more"><span>Settings</span></button>') +
      '</div>';
    box.addEventListener('click', function (e) {
      var b = e.target.closest('[data-ck]'); if (!b) return;
      var k = b.getAttribute('data-ck');
      if (k === 'all') save(true, true);
      else if (k === 'none') save(false, false);
      else if (k === 'more') open(true);
      else if (k === 'save') save(document.getElementById('ckA').checked, document.getElementById('ckM').checked);
    });
    // keep keyboard focus inside the pop-up until a choice is made
    box.addEventListener('keydown', function (e) {
      if (e.key !== 'Tab') return;
      var f = box.querySelectorAll('button, a, input:not([disabled])'); if (!f.length) return;
      var a = f[0], z = f[f.length - 1];
      if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
      else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
    });
    document.body.appendChild(box);
    var first = box.querySelector('button'); if (first) first.focus({ preventScroll: true });
  }
  window.RPSCookies = { open: function () { open(true); } };

  function init() {
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('[data-cookie-settings]');
      if (a) { e.preventDefault(); open(true); }
    });
    var c = read();
    if (c) apply(c);
    else setTimeout(function () { open(false); }, 1500);   // a moment after the page appears, so it doesn't cover the first frame
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
