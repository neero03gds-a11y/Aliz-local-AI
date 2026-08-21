const sections = [
  { id: 'most', icon: '◷', label: 'Most', hint: 'aktuális helyzet', pages: ['Áttekintés', 'Jóváhagyások', 'Aktivitás', 'Értesítések'] },
  { id: 'munkater', icon: '▱', label: 'Munkatér', hint: 'projektek és feladatok', pages: ['Projektek', 'Feladatok', 'Fájlok', 'Alkalmazások'] },
  { id: 'rendszer', icon: '⌘', label: 'Rendszer', hint: 'gépek és eszközök', pages: ['Platform', 'Eszközök', 'Monitorok', 'Naptár'] },
  { id: 'tudas', icon: '✦', label: 'Tudás és emlékezet', hint: 'önkép és tapasztalat', pages: ['Tudásgráf', 'Memória', 'Tapasztalat', 'Kapcsolatok', 'Képességek'] },
  { id: 'integraciok', icon: '⟠', label: 'Integrációk', hint: 'szolgáltatások', pages: ['AI-szolgáltatók', 'Helyi modellek', 'Alkalmazások', 'Eszközök'] },
  { id: 'automatizalas', icon: '↻', label: 'Automatizálás', hint: 'folyamatok', pages: ['Munkafolyamatok', 'Időzítések', 'Események'] },
  { id: 'frissitesek', icon: '⇡', label: 'Frissítések', hint: 'új képességek', pages: ['Rendszerverzió', 'Új képességek', 'Ellenőrzött csomagok'] },
  { id: 'naplok', icon: '▤', label: 'Naplók és bizonyítékok', hint: 'ellenőrizhető előzmények', pages: ['Aktivitási napló', 'Műveletek', 'Bizonyítékok'] },
];

const nav = document.querySelector('#main-navigation');
const cassetteLayer = document.querySelector('#cassette-layer');
const workspace = document.querySelector('#workspace');
const stage = document.querySelector('.stage');
const chatDock = document.querySelector('.chat-dock');
const shell = document.querySelector('.shell');
const emptyState = document.querySelector('#empty-state');
const template = document.querySelector('#window-template');
let selected = sections[0];
let activeWindow = null;
let zIndex = 4;
const cassetteOrders = new Map(sections.map((section) => [section.id, [...section.pages]]));

function uprightLetters(label) {
  return [...label.toUpperCase()].map((letter) => `<span>${letter === ' ' ? '·' : letter}</span>`).join('');
}

function renderNav() {
  nav.replaceChildren();
  sections.forEach((section) => {
    const button = document.createElement('button');
    button.className = `nav-item${section.id === selected.id ? ' is-active' : ''}`;
    button.type = 'button';
    button.innerHTML = `<span class="nav-glyph">${section.icon}</span><span class="nav-label">${section.label}<small>${section.hint}</small></span>`;
    button.addEventListener('click', () => { selected = section; renderNav(); renderCassettes(); });
    nav.append(button);
  });
}

function renderCassettes() {
  cassetteLayer.replaceChildren();
  const pages = cassetteOrders.get(selected.id);
  pages.forEach((page, index) => {
    const card = document.createElement('button');
    card.type = 'button';
    card.className = `cassette${index === 0 ? ' is-highlighted' : ''}`;
    card.style.setProperty('--index', index);
    // The cards are never a scroll list. Their exposed edges form a cyclic
    // carousel behind the Inspector; each edge comes out a little further.
    card.style.setProperty('--offset', `${index * -19}px`);
    card.style.zIndex = String(10 - index);
    card.style.opacity = String(Math.min(.96, .62 + index * .07));
    card.innerHTML = `<span class="cassette-name" aria-label="${page}">${uprightLetters(page)}</span><span class="cassette-details"><b>${selected.label}</b><p>${page} megnyitása a középső munkatérben</p></span>`;
    card.addEventListener('click', () => openWindow(page, `${selected.id}:${page}`));
    cassetteLayer.append(card);
  });
}

function rotateCassettes(direction) {
  const pages = cassetteOrders.get(selected.id);
  if (pages.length < 2) return;
  if (direction > 0) pages.push(pages.shift());
  else pages.unshift(pages.pop());
  renderCassettes();
}

function contentFor(page) {
  const overview = page === 'Tudásgráf' || page === 'Memória' || page === 'Tapasztalat';
  return `<h2>${page}</h2><p>${overview ? 'Ellenőrzött, olvasható rendszerinformációk és kapcsolatok.' : 'A ${page.toLowerCase()} terület áttekintése. Ez jelenleg a Layered Reality vizuális prototípusának helyi mintatartalma.'}</p><div class="window-layout"><div class="graph" aria-label="Vizuális adatkapcsolatok"></div><div class="data-list"><div><span>Állapot</span><b>Ellenőrzött</b></div><div><span>Forrás</span><b>ALL-is-One Core</b></div><div><span>Utolsó frissítés</span><b>most</b></div><div><span>Megnyitott terület</span><b>${selected.label}</b></div></div></div>`;
}

function openWindow(page, pageId = `${selected.id}:${page}`) {
  const existing = [...workspace.querySelectorAll('.work-window')].find((item) => item.dataset.pageId === pageId);
  if (existing) { focusWindow(existing); return; }
  emptyState.hidden = true;
  workspace.classList.add('has-open');
  const node = template.content.firstElementChild.cloneNode(true);
  node.dataset.pageId = pageId;
  node.querySelector('.window-title').textContent = page;
  node.querySelector('.window-content').innerHTML = contentFor(page);
  const count = workspace.querySelectorAll('.work-window').length;
  node.style.left = `${Math.max(34, 90 + count * 42)}px`;
  node.style.top = `${Math.max(20, 52 + count * 30)}px`;
  node.style.zIndex = String(++zIndex);
  node.querySelector('[data-action="close"]').addEventListener('click', (event) => {
    event.stopPropagation();
    node.remove();
    if (!workspace.querySelector('.work-window')) {
      emptyState.hidden = false;
      workspace.classList.remove('has-open');
    }
  });
  node.querySelector('[data-action="focus"]').addEventListener('click', (event) => { event.stopPropagation(); focusWindow(node); node.style.left = '5%'; node.style.top = '5%'; node.style.width = '90%'; node.style.height = '84%'; });
  node.querySelector('[data-action="tile-left"]').addEventListener('click', (event) => { event.stopPropagation(); tile(node, 'left'); });
  node.querySelector('[data-action="tile-right"]').addEventListener('click', (event) => { event.stopPropagation(); tile(node, 'right'); });
  node.addEventListener('pointerdown', () => focusWindow(node));
  makeDraggable(node);
  workspace.append(node);
  focusWindow(node);
}

function focusWindow(node) {
  workspace.querySelectorAll('.work-window').forEach((item) => item.classList.toggle('is-active', item === node));
  node.style.zIndex = String(++zIndex);
  activeWindow = node;
}

function tile(node, side) {
  focusWindow(node);
  node.style.top = '4%'; node.style.height = '88%'; node.style.width = '47%';
  node.style.left = side === 'left' ? '2%' : '51%';
}

function makeDraggable(node) {
  const handle = node.querySelector('.window-bar');
  let startX; let startY; let left; let top;
  handle.addEventListener('pointerdown', (event) => {
    if (event.target.closest('button')) return;
    focusWindow(node); startX = event.clientX; startY = event.clientY; left = node.offsetLeft; top = node.offsetTop;
    handle.setPointerCapture(event.pointerId);
  });
  handle.addEventListener('pointermove', (event) => {
    if (!handle.hasPointerCapture(event.pointerId)) return;
    const maxLeft = workspace.clientWidth - node.offsetWidth; const maxTop = workspace.clientHeight - node.offsetHeight;
    node.style.left = `${Math.max(0, Math.min(maxLeft, left + event.clientX - startX))}px`;
    node.style.top = `${Math.max(0, Math.min(maxTop, top + event.clientY - startY))}px`;
  });
  handle.addEventListener('pointerup', (event) => { if (handle.hasPointerCapture(event.pointerId)) handle.releasePointerCapture(event.pointerId); });
}

document.querySelectorAll('.mode').forEach((button) => button.addEventListener('click', () => {
  document.querySelectorAll('.mode').forEach((mode) => mode.classList.toggle('is-active', mode === button));
  chatDock.dataset.communicationMode = button.getAttribute('aria-label');
}));
const chatCollapse = document.querySelector('.chat-collapse');
chatCollapse.addEventListener('click', () => {
  const collapsed = chatDock.classList.toggle('is-collapsed');
  chatCollapse.setAttribute('aria-label', collapsed ? 'Kommunikációs sáv visszanyitása' : 'Kommunikációs sáv összecsukása');
  chatCollapse.title = collapsed ? 'Visszanyitás' : 'Összecsukás';
  updateChatSafeZone();
});
// Mouse wheel and arrow keys rotate the available right-side pages endlessly.
cassetteLayer.addEventListener('wheel', (event) => { event.preventDefault(); rotateCassettes(event.deltaY > 0 ? 1 : -1); }, { passive: false });
cassetteLayer.addEventListener('keydown', (event) => { if (event.key === 'ArrowDown' || event.key === 'ArrowRight') rotateCassettes(1); if (event.key === 'ArrowUp' || event.key === 'ArrowLeft') rotateCassettes(-1); });
const input = document.querySelector('textarea');
function normalizeChatInput() {
  input.style.height = 'auto';
  input.style.height = `${Math.max(32, Math.min(input.scrollHeight, 148))}px`;
  updateChatSafeZone();
}
function updateChatSafeZone() {
  const safeHeight = `${chatDock.offsetHeight + 14}px`;
  stage.style.setProperty('--chat-safe-height', safeHeight);
  shell.style.setProperty('--chat-safe-height', safeHeight);
}
input.addEventListener('input', normalizeChatInput);
new ResizeObserver(updateChatSafeZone).observe(chatDock);
window.addEventListener('resize', normalizeChatInput);
updateChatSafeZone();
setInterval(() => { document.querySelector('#clock').textContent = new Intl.DateTimeFormat('hu-HU', { hour: '2-digit', minute: '2-digit' }).format(new Date()); }, 1000);
renderNav(); renderCassettes();
