// Mobile menu. Without JavaScript the links simply stay visible.
const btn = document.querySelector('.menu-btn');
const nav = document.getElementById('nav');
document.documentElement.classList.add('js');

const setOpen = (open) => {
  btn.setAttribute('aria-expanded', String(open));
  nav.classList.toggle('open', open);
};
btn.addEventListener('click', () => setOpen(btn.getAttribute('aria-expanded') !== 'true'));
nav.addEventListener('click', (e) => { if (e.target.closest('a')) setOpen(false); });
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && nav.classList.contains('open')) { setOpen(false); btn.focus(); }
});
