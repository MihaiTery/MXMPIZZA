(() => {
  const dialog = document.createElement('dialog');
  dialog.className = 'demo-notice';
  dialog.setAttribute('aria-labelledby', 'demo-notice-title');
  dialog.innerHTML = '<div class="demo-notice__top"></div><div class="demo-notice__inner"><p class="demo-notice__label">MXM PIZZA · PREVIZUALIZARE PUBLICĂ</p><h2 id="demo-notice-title">SITE <em>DEMONSTRATIV</em><br>ÎN CONSTRUCȚIE.</h2><p>Acest website prezintă un meniu demonstrativ. Informațiile comerciale sunt în curs de confirmare.</p><ul><li>Prețurile și disponibilitatea produselor nu sunt publicate.</li><li>Coșul, conturile, comenzile online, apelul și WhatsApp nu sunt active.</li><li>Nu poți plasa o comandă prin acest site.</li></ul><button type="button" data-dismiss-demo>Am înțeles · Explorează site-ul</button></div>';
  document.body.append(dialog);
  dialog.querySelector('[data-dismiss-demo]').addEventListener('click', () => {
    try { sessionStorage.setItem('mxm-demo-notice-seen', '1'); } catch {}
    dialog.close();
  });
  let seen = false;
  try { seen = sessionStorage.getItem('mxm-demo-notice-seen') === '1'; } catch {}
  if (!seen && typeof dialog.showModal === 'function') dialog.showModal();
})();
