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

  /* wide tables that scroll sideways on phones: a swipe hint above the table, a shade on the side that is cut off,
     and one short peek the first time the table comes into view, so visitors can tell part of it is off screen */
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hand = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">' +
    '<path d="M9.5 14V5.2a1.5 1.5 0 0 1 3 0V11"/><path d="M12.5 10.2a1.5 1.5 0 0 1 3 0V11.6"/>' +
    '<path d="M15.5 11a1.5 1.5 0 0 1 3 0v4.2a6.3 6.3 0 0 1-6.3 6.3h-.9a5.6 5.6 0 0 1-4.5-2.3l-3-4.1a1.55 1.55 0 0 1 2.3-2.1L9.5 15.3"/>' +
    '<path d="M7.6 3.6H3.2M3.2 3.6l1.7-1.7M3.2 3.6l1.7 1.7" stroke-width="1.5"/></svg>';
  document.querySelectorAll('.table-wrap, .log-wrap').forEach(function (box) {
    var frame = document.createElement('div');
    frame.className = 'xs-frame';
    box.parentNode.insertBefore(frame, box);
    frame.appendChild(box);
    var hint = document.createElement('div');
    hint.className = 'xs-hint';
    hint.setAttribute('aria-hidden', 'true');
    hint.innerHTML = hand + '<span>Swipe left to see more</span>';
    frame.parentNode.insertBefore(hint, frame);
    var peeking = false, touched = false;
    function state() {
      var over = box.scrollWidth > box.clientWidth + 2;
      frame.classList.toggle('xs-on', over);
      hint.classList.toggle('xs-on', over);
      frame.classList.toggle('xs-start', box.scrollLeft > 2);
      frame.classList.toggle('xs-end', box.scrollLeft + box.clientWidth >= box.scrollWidth - 2);
    }
    box.addEventListener('scroll', function () {
      state();
      if (!peeking && box.scrollLeft > 16) hint.classList.add('xs-done');
    }, { passive: true });
    ['pointerdown', 'touchstart', 'wheel'].forEach(function (name) {
      box.addEventListener(name, function () { touched = true; }, { passive: true });
    });
    window.addEventListener('resize', state);
    state();
    if (still || !('IntersectionObserver' in window)) return;
    var seen = new IntersectionObserver(function (entries) {
      if (!entries[0].isIntersecting) return;
      seen.disconnect();
      setTimeout(function () {
        if (touched || !frame.classList.contains('xs-on') || box.scrollLeft > 0) return;
        peeking = true;
        box.scrollTo({ left: 72, behavior: 'smooth' });
        setTimeout(function () {
          if (!touched) box.scrollTo({ left: 0, behavior: 'smooth' });
          setTimeout(function () { peeking = false; }, 700);
        }, 900);
      }, 600);
    }, { threshold: 0.2 });
    seen.observe(box);
  });
})();
