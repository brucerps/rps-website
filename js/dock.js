/* Fixed buttons at the bottom of the screen: Share (every screen) and Call now (phones).
   Share uses the phone's own share sheet when there is one; otherwise it opens a small menu
   (WhatsApp, LinkedIn, Facebook, X, copy link). The page address is read at the moment of the click,
   so it stays right after moving between pages without a reload. */
(() => {
  const btn = document.querySelector('.qa-share');
  if (!btn || btn.dataset.ready) return;
  btn.dataset.ready = '1';
  const enc = encodeURIComponent;
  let menu = null;
  const close = () => { if (menu) { menu.remove(); menu = null; btn.setAttribute('aria-expanded', 'false'); } };
  const track = (method) => { if (window.gtag) gtag('event', 'share', { method, content_type: 'page', item_id: location.pathname }); };
  btn.setAttribute('aria-haspopup', 'true');
  btn.setAttribute('aria-expanded', 'false');
  btn.addEventListener('click', async (e) => {
    e.stopPropagation();
    const url = location.href.split('#')[0], title = document.title;
    if (navigator.share && matchMedia('(pointer: coarse)').matches) {
      try { await navigator.share({ title, url }); track('native'); } catch (err) {}
      return;
    }
    if (menu) return close();
    menu = document.createElement('div');
    menu.className = 'qa-share-menu';
    menu.setAttribute('role', 'menu');
    const links = [
      ['WhatsApp', 'https://wa.me/?text=' + enc(title + ' ' + url)],
      ['LinkedIn', 'https://www.linkedin.com/sharing/share-offsite/?url=' + enc(url)],
      ['Facebook', 'https://www.facebook.com/sharer/sharer.php?u=' + enc(url)],
      ['X', 'https://twitter.com/intent/tweet?url=' + enc(url) + '&text=' + enc(title)]
    ];
    links.forEach(([name, href]) => {
      const a = document.createElement('a');
      a.href = href; a.target = '_blank'; a.rel = 'noopener'; a.textContent = name; a.setAttribute('role', 'menuitem');
      a.addEventListener('click', () => { track(name.toLowerCase()); close(); });
      menu.appendChild(a);
    });
    const copy = document.createElement('button');
    copy.type = 'button'; copy.textContent = 'Copy link'; copy.setAttribute('role', 'menuitem');
    copy.addEventListener('click', (ev) => {
      ev.stopPropagation();
      const done = () => { copy.textContent = 'Link copied'; track('copy'); setTimeout(close, 1200); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(done, () => { prompt('Copy this link', url); close(); });
      else { prompt('Copy this link', url); close(); }
    });
    menu.appendChild(copy);
    btn.parentElement.appendChild(menu);
    btn.setAttribute('aria-expanded', 'true');
    menu.querySelector('a').focus();
  });
  document.addEventListener('click', (e) => { if (menu && !menu.contains(e.target)) close(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && menu) { close(); btn.focus(); } });
  const call = document.querySelector('.qa-call');
  if (call) call.addEventListener('click', () => { if (window.gtag) gtag('event', 'click_to_call', { location: 'floating_button' }); });
})();
