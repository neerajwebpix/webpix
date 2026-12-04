/* webpix.in site script: menu, services dropdown, and the WhatsApp/email brief composers. No tracking, no dependencies. */
(function () {
  var doc = document.documentElement;
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('site-nav');
  function setMenu(open) {
    if (!btn) return;
    doc.classList.toggle('menu-open', open);
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  }
  if (btn && nav) {
    btn.addEventListener('click', function () { setMenu(!doc.classList.contains('menu-open')); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
  }
  var dds = document.querySelectorAll('details.dd');
  document.addEventListener('click', function (e) {
    dds.forEach(function (d) { if (d.open && !d.contains(e.target)) d.open = false; });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    dds.forEach(function (d) {
      if (d.open) { d.open = false; var s = d.querySelector('summary'); if (s) s.focus(); }
    });
    if (doc.classList.contains('menu-open')) { setMenu(false); btn.focus(); }
  });
  window.matchMedia('(min-width:1080px)').addEventListener('change', function (m) { if (m.matches) setMenu(false); });

  /* brief forms: build the WhatsApp text and the mailto link from whatever has been filled in */
  function val(form, name) {
    var el = form.querySelector('[data-k="' + name + '"]');
    return el && el.value ? el.value.trim() : '';
  }
  document.querySelectorAll('form[data-brief]').forEach(function (form) {
    var hidden = form.querySelector('input[name="text"]');
    var mail = form.querySelector('[data-mail]');
    var intro = form.getAttribute('data-brief');
    function compose() {
      var lines = [intro];
      form.querySelectorAll('[data-k]').forEach(function (el) {
        var v = el.value ? el.value.trim() : '';
        if (v) lines.push(el.getAttribute('data-label') + ': ' + v);
      });
      var needs = [];
      form.querySelectorAll('input[type=checkbox][data-need]:checked').forEach(function (c) { needs.push(c.getAttribute('data-need')); });
      if (needs.length) lines.push('Needs: ' + needs.join(', '));
      return lines.join('\n');
    }
    function update() {
      var msg = compose();
      if (hidden) hidden.value = msg;
      if (mail) mail.href = 'mailto:sales@webpix.in?subject=' + encodeURIComponent(form.getAttribute('data-subject') || 'Event internet enquiry') +
        '&body=' + encodeURIComponent(msg);
    }
    form.addEventListener('input', update);
    form.addEventListener('change', update);
    form.addEventListener('submit', update);
    /* the email button is a link, so the browser does not check required fields for it: check them here, as WhatsApp does */
    if (mail) mail.addEventListener('click', function (e) {
      update();
      if (!form.checkValidity()) { e.preventDefault(); form.reportValidity(); }
    });
    update();
  });
})();
