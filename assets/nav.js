// Tapping the word "Services" opens its list (on a phone, the same as the arrow); it never jumps away.
document.querySelectorAll('.nav__item').forEach(item => {
  const link = item.querySelector(':scope > .nav__link');
  if (!link || !item.querySelector('.nav__menu')) return;
  link.addEventListener('click', e => {
    e.preventDefault(); e.stopPropagation();
    const btn = item.querySelector('.nav__expand');
    if (btn && getComputedStyle(btn).display !== 'none') btn.click(); else link.focus();
  });
});
