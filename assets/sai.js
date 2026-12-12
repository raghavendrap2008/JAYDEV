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
