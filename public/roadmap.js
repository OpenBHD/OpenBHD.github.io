const filters = document.querySelector('#filters');
const campaign = document.querySelector('#campaign');
const search = document.querySelector('#search');
const rows = Array.from(document.querySelectorAll('.missions details'));
function filter() {
  let count = 0;
  for (const row of rows) {
    const name = row.querySelector('strong').textContent;
    row.hidden = !row.id.startsWith(campaign.value) ||
      !(row.id + ' ' + name).toLowerCase().includes(search.value.toLowerCase().trim());
    if (!row.hidden) count++;
  }
  filters.querySelector('output').value = count === 1 ? '1 map' : count + ' maps';
}
filters.hidden = false;
filters.addEventListener('input', filter);
filter();
function openMission() {
  const row = rows.find(item => '#' + item.id === location.hash);
  if (row) {
    campaign.value = search.value = '';
    filter();
    row.open = true;
    row.scrollIntoView();
  }
}
window.addEventListener('hashchange', openMission);
openMission();
