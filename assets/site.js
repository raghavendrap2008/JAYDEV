// Menu, services panel, popular-services rail and the hero entrance. Nothing else moves.
(() => {
  const nav = document.querySelector('.nav');
  const toggle = document.querySelector('.nav__toggle');
  const svc = document.querySelector('.nav__svc');
  const svcBtn = svc && svc.querySelector('button');

  toggle && toggle.addEventListener('click', () => {
    const open = !nav.classList.contains('is-menu');
    nav.classList.toggle('is-menu', open);
    toggle.setAttribute('aria-expanded', open);
    document.body.classList.toggle('no-scroll', open);
  });

  const setSvc = open => { svc.classList.toggle('is-open', open); svcBtn.setAttribute('aria-expanded', open); };
  if (svc) {
    svcBtn.addEventListener('click', () => setSvc(!svc.classList.contains('is-open')));
    let t;
    svc.addEventListener('mouseenter', () => { if (matchMedia('(hover: hover)').matches) { clearTimeout(t); setSvc(true); } });
    svc.addEventListener('mouseleave', () => { if (matchMedia('(hover: hover)').matches) t = setTimeout(() => setSvc(false), 180); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') { setSvc(false); svcBtn.focus(); } });
    document.addEventListener('click', e => { if (!svc.contains(e.target)) setSvc(false); });
  }

  document.querySelectorAll('[data-rail]').forEach(box => {
    const rail = box.querySelector('.rail');
    box.querySelectorAll('[data-dir]').forEach(b => b.addEventListener('click', () => {
      rail.scrollBy({ left: rail.clientWidth * 0.8 * Number(b.dataset.dir), behavior: 'smooth' });
    }));
  });

  requestAnimationFrame(() => requestAnimationFrame(() => document.documentElement.classList.add('is-in')));
  const y = document.querySelector('[data-year]'); if (y) y.textContent = new Date().getFullYear();
})();
