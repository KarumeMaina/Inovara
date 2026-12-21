(function () {
  var $ = function (s) { return document.querySelector(s); };
  var btn = $('#menu-btn'), menu = $('#menu');
  if (btn && menu) {
    btn.addEventListener('click', function () {
      var hidden = menu.classList.toggle('hidden');
      btn.setAttribute('aria-expanded', String(!hidden));
    });
    menu.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { menu.classList.add('hidden'); btn.setAttribute('aria-expanded', 'false'); });
    });
  }
  var dlg = $('#waitlist');
  if (dlg) {
    document.querySelectorAll('[data-waitlist]').forEach(function (b) {
      b.addEventListener('click', function () {
        dlg.querySelector('[name=product]').value = b.dataset.waitlist;
        $('#waitlist-title').textContent = 'Join the ' + b.dataset.waitlist + ' pilot waitlist';
        dlg.showModal();
      });
    });
    dlg.querySelector('[data-close]').addEventListener('click', function () { dlg.close(); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  }
  document.querySelectorAll('form[data-endpoint]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var st = f.querySelector('[role=status]'), b = f.querySelector('button[type=submit]');
      if (!f.checkValidity()) { f.reportValidity(); return; }
      var d = Object.fromEntries(new FormData(f)); d.consent = !!d.consent; d.type = f.dataset.type;
      b.disabled = true; st.className = 'min-h-[1.25rem] text-sm font-medium text-slate-600'; st.textContent = 'Sending...';
      fetch(f.dataset.endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d) })
        .then(function (r) { if (!r.ok) throw new Error('bad'); f.reset(); st.className = 'min-h-[1.25rem] text-sm font-medium text-emerald-700'; st.textContent = 'Thank you. We received your message and will reply within one business day.'; })
        .catch(function () { st.className = 'min-h-[1.25rem] text-sm font-medium text-red-700'; st.textContent = 'Sorry, that did not send. Please email hello@inovara.co.ke or WhatsApp +254 743 676 499.'; })
        .finally(function () { b.disabled = false; });
    });
  });
})();
