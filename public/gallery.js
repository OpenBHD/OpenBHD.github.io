const shots = [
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
  image.src = code + '.webp';
  document.querySelector('#photo').href = image.src;
  document.querySelector('#mission').textContent = name;
  document.querySelector('#code').textContent = code;
}
controls.firstElementChild.onclick = () => step(-1);
controls.lastElementChild.onclick = () => step(1);
controls.hidden = false;
