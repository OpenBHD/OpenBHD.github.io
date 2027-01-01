// The image links still work in browsers without dialog support.
(() => {
  const viewer = document.querySelector('dialog.viewer');
  if (!viewer?.showModal) return;
  const links = [...document.querySelectorAll('.workshop a[href$=".webp"], .screenshots figure a, [data-preview]')];
  const [image, full] = viewer.querySelectorAll('a');
  const [previous, next, close] = viewer.querySelectorAll('button');
  const caption = viewer.querySelector('span');
  let current = 0;

  function show(index) {
    current = (index + links.length) % links.length;
    const link = links[current];
    const photo = link.querySelector('img');
    image.href = full.href = link.href;
    image.firstElementChild.src = link.href;
    image.firstElementChild.alt = photo.alt;
    caption.textContent = (current + 1) + ' of ' + links.length + '   ' + photo.alt;
  }
  links.forEach((link, i) => {
    link.setAttribute('aria-haspopup', 'dialog');
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      show(i);
      viewer.showModal();
    });
  });
  previous.onclick = () => show(current - 1);
  next.onclick = () => show(current + 1);
  close.onclick = () => viewer.close();
  viewer.addEventListener('keydown', event => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    show(current + (event.key === 'ArrowLeft' ? -1 : 1));
  });
  viewer.addEventListener('click', event => {
    if (event.target === viewer) viewer.close();
  });
})();
