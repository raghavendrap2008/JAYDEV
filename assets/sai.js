// Home banner slider and the "Ask your question" form (it opens WhatsApp; nothing is sent to this website).
const slider = document.querySelector('[data-slider]');
if (slider) {
  const slides = [...slider.querySelectorAll('.sai-slide')];
  const dots = [...slider.querySelectorAll('.sai-dots button')];
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let at = 0, timer;
  const show = n => {
    at = (n + slides.length) % slides.length;
    slides.forEach((s, i) => { s.classList.toggle('is-on', i === at); s.toggleAttribute('aria-hidden', i !== at); s.querySelectorAll('a').forEach(a => a.tabIndex = i === at ? 0 : -1); });
    dots.forEach((d, i) => d.toggleAttribute('aria-current', i === at));
  };
  const play = () => { if (!still) { clearInterval(timer); timer = setInterval(() => show(at + 1), 6000); } };
  const stop = () => clearInterval(timer);
  slider.querySelectorAll('[data-dir]').forEach(b => b.addEventListener('click', () => { show(at + Number(b.dataset.dir)); play(); }));
  dots.forEach((d, i) => d.addEventListener('click', () => { show(i); play(); }));
  slider.addEventListener('mouseenter', stop); slider.addEventListener('mouseleave', play);
  slider.addEventListener('focusin', stop); slider.addEventListener('focusout', play);
  let x0 = null;
  slider.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
  slider.addEventListener('touchend', e => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) { show(at + (dx < 0 ? 1 : -1)); play(); } x0 = null; });
  show(0); play();
}

document.querySelectorAll('[data-wa-form]').forEach(form => form.addEventListener('submit', e => {
  e.preventDefault();
  const f = new FormData(form), v = k => (f.get(k) || '').toString().trim();
  const text = [`Hello Master Sai, my name is ${v('name')}.`, v('place') && `I live in ${v('place')}.`, v('phone') && `My number is ${v('phone')}.`, '', v('msg')]
    .filter(x => x !== '' && x !== false && x !== undefined).join('\n');
  window.open(form.dataset.waForm + encodeURIComponent(text), '_blank', 'noopener');
}));

// Sections slide and fade in as they come into view, once each, the cards in a row one after another.
const REVEAL = '.sai-head, .sai-about__text, .sai-about__art, .sai-poster, .sai-ask__text, .sai-form, .sai-strip__box, .sai-strip .sai-btn, .sai-why, .sai-svc, .sai-banner, .sai-wacard, .sai-pills__g, .sai-specs > div, .sai-wall .pr-item, .sai-issue, .sai-faq details, .sai-world h2, .sai-flag';
if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const items = [...document.querySelectorAll(REVEAL)];
  items.forEach(el => {
    const sibs = [...el.parentElement.children].filter(c => c.matches(REVEAL));
    el.style.setProperty('--d', `${Math.min(sibs.indexOf(el), 9) * 90}ms`);
    if (el.matches('.sai-about__art, .sai-form, .sai-banner')) el.dataset.from = 'right';
    if (el.matches('.sai-about__text, .sai-ask__text, .sai-wacard')) el.dataset.from = 'left';
    if (el.matches('.sai-svc, .sai-issue, .sai-flag, .sai-wall .pr-item')) el.dataset.from = 'zoom';
  });
  const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { const t = x.target; t.classList.add('is-shown'); io.unobserve(t); setTimeout(() => t.classList.add('sai-done'), 900 + parseInt(t.style.getPropertyValue('--d') || 0)); } }), { rootMargin: '0px 0px -8% 0px' });
  document.documentElement.classList.add('sai-anim');
  items.forEach(el => io.observe(el));
}
