const shots = [
  ['BH13', 'Diplomatic Immunity', 'Flying alongside another helicopter over the desert in Diplomatic Immunity'],
  ['TS10', 'Gachsaran Oil Field', 'A convoy crossing the oil field at sunset'],
  ['TS11', 'Rebel Mountain Stronghold', 'Door gun view of a Black Hawk crossing a mountain ridge at sunset'],
  ['BH16', 'Lost Convoy', 'A mounted machine gun facing a street in Mogadishu'],
  ['TS07', 'Kharq Island Oil Terminal', 'Soldiers moving past an aircraft in the hangar'],
  ['BH14', 'Shore Patrol', 'View from a patrol boat off the coast at dusk']
];
const controls = document.querySelector('.controls');
let current = 0;
function step(delta) {
  current = (current + delta + shots.length) % shots.length;
  const [code, name, alt] = shots[current];
  const image = document.querySelector('#shot');
  image.alt = alt;
  image.srcset = 'compact/' + code + '.webp 960w, ' + code + '.webp 1920w';
  image.src = code + '.webp';
  document.querySelector('#photo').href = image.src;
  document.querySelector('#mission').textContent = name;
  document.querySelector('#code').textContent = code;
}
const toggle = document.querySelector('#toggle');
const gallery = document.querySelector('figure');
const motion = matchMedia('(prefers-reduced-motion: reduce)');
let playing = !motion.matches;
let timer;
function schedule() {
  clearInterval(timer);
  const label = playing ? 'Pause slideshow' : 'Play slideshow';
  toggle.setAttribute('aria-label', label);
  toggle.title = label;
  toggle.firstElementChild.src = playing ? 'icons/pause.svg' : 'icons/play.svg';
  gallery.querySelector('[aria-live]').setAttribute('aria-live', playing ? 'off' : 'polite');
  if (playing && !document.hidden) timer = setInterval(() => step(1), 8000);
}
function manual(delta) {
  playing = false;
  schedule();
  step(delta);
}
controls.firstElementChild.onclick = () => manual(-1);
controls.lastElementChild.onclick = () => manual(1);
toggle.onclick = () => {
  playing = !playing;
  schedule();
};
gallery.onkeydown = event => {
  if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
    event.preventDefault();
    manual(event.key === 'ArrowLeft' ? -1 : 1);
  }
};
document.addEventListener('visibilitychange', schedule);
motion.addEventListener('change', () => {
  if (motion.matches) {
    playing = false;
    schedule();
  }
});
controls.hidden = false;
schedule();
