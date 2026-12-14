// Form handling. FORM_ENDPOINT is set in assets/config.js after the Google Apps Script is deployed.
{
  const endpoint = (window.SITE_CONFIG && window.SITE_CONFIG.FORM_ENDPOINT) || '';
  const forms = document.querySelectorAll('form.lead');

  forms.forEach(f => {
    const status = f.querySelector('.status');
    const btn = f.querySelector('button[type=submit]');
    const radios = f.querySelectorAll('input[name=who]');
    const sync = () => f.classList.toggle('pro', f.querySelector('input[name=who]:checked')?.value === 'contractor');
    radios.forEach(r => r.addEventListener('change', sync));
    if (new URLSearchParams(location.search).get('type') === 'contractor') {
      const pro = f.querySelector('input[name=who][value=contractor]');
      if (pro) pro.checked = true;
    }
    sync();

    f.addEventListener('submit', async e => {
      e.preventDefault();
      const data = Object.fromEntries(new FormData(f).entries());
      const hidden = f.classList.contains('pro') ? '.home-only' : '.pro-only';
      f.querySelectorAll(hidden + ' [name]').forEach(el => delete data[el.name]);
      const say = (msg, cls) => { status.textContent = msg; status.className = 'status ' + cls; };
      if (!data.name?.trim() || !data.phone?.trim()) return say('Please add your name and phone number.', 'err');
      if (data.website) return; // spam trap
      if (!endpoint) return say('This form is not connected yet, so nothing was sent. Please call or email us instead.', 'err');

      data.page = location.pathname;
      data.submitted = new Date().toString();
      btn.disabled = true;
      say('Sending…', '');
      try {
        const res = await fetch(endpoint, { method: 'POST', body: JSON.stringify(data) });
        const out = await res.json().catch(() => ({}));
        if (!res.ok || out.ok === false) throw new Error(out.error || 'Request failed');
        f.reset(); sync();
        say(data.who === 'contractor'
          ? `Thanks, ${data.name}. We'll call ${data.phone} about joining the network.`
          : `Thanks, ${data.name}. We'll call ${data.phone} to schedule your inspection.`, 'ok');
      } catch (err) {
        say('Something went wrong and your request was not sent. Please try again, or call us.', 'err');
      } finally {
        btn.disabled = false;
      }
    });
  });
}
