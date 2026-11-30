const MATERIAL_PATHS = [
  '../materiais/estruturados/exemplo-nivel-inicial.json',
  '../materiais/estruturados/exemplo-nivel-avancado.json',
];

const state = {
  materials: [],
  selected: null,
  cardIndex: 0,
  revealed: false,
  progress: JSON.parse(localStorage.getItem('eli-mastery-progress') || '{}'),
};

const $ = (selector) => document.querySelector(selector);
const levelLabels = {
  inicial: 'Inicial',
  basico: 'Básico',
  intermediario: 'Intermediário',
  avancado: 'Avançado',
  desafio: 'Desafio',
};

async function loadMaterials() {
  const responses = await Promise.all(MATERIAL_PATHS.map((path) => fetch(path)));
  if (responses.some((response) => !response.ok)) throw new Error('Não foi possível carregar o catálogo.');
  state.materials = await Promise.all(responses.map((response) => response.json()));
  renderMaterials();
  updateSummary();
}

function renderMaterials() {
  const filter = $('#level-filter').value;
  const visible = state.materials.filter((material) => filter === 'todos' || material.level === filter);
  $('#material-count').textContent = `${visible.length} material(is)`;
  const container = $('#materials');
  if (!visible.length) {
    container.innerHTML = '<p class="empty">Nenhum material encontrado neste nível.</p>';
    return;
  }
  container.innerHTML = visible.map((material) => `
    <article class="material-card">
      <div class="material-meta"><span class="badge">${levelLabels[material.level] || material.level}</span><span class="badge">${material.review.status}</span></div>
      <h3>${escapeHtml(material.title)}</h3>
      <p>${escapeHtml(material.objective)}</p>
      <button class="button primary" type="button" data-material="${escapeHtml(material.id)}">Estudar material</button>
    </article>
  `).join('');
  container.querySelectorAll('[data-material]').forEach((button) => {
    button.addEventListener('click', () => openStudy(button.dataset.material));
  });
}

function openStudy(id) {
  state.selected = state.materials.find((material) => material.id === id);
  state.cardIndex = 0;
  state.revealed = false;
  if (!state.selected) return;
  $('#study-panel').hidden = false;
  $('#study-panel').scrollIntoView({ behavior: 'smooth', block: 'start' });
  renderStudy();
}

function renderStudy() {
  const material = state.selected;
  $('#study-level').textContent = `${levelLabels[material.level] || material.level} · ${material.area || 'material aberto'}`;
  $('#study-title').textContent = material.title;
  $('#study-objective').textContent = material.objective;
  $('#study-activity').innerHTML = material.activity.map((item) => `<li>${escapeHtml(item)}</li>`).join('');
  $('#study-verification').innerHTML = material.verification.map((item) => `<li>${escapeHtml(item)}</li>`).join('');
  renderCard();
}

function renderCard() {
  const cards = state.selected.flashcards || [];
  const card = cards[state.cardIndex];
  $('#card-position').textContent = cards.length ? `${state.cardIndex + 1} / ${cards.length}` : 'Sem cartões';
  $('#card-front').textContent = card ? card.front : 'Este material ainda não possui cartões.';
  $('#card-back').textContent = card ? card.back : '';
  $('#card-back').hidden = !state.revealed || !card;
  $('.card-label').textContent = state.revealed ? 'Resposta' : 'Pergunta';
  $('#flashcard').disabled = !card;
  if (card && state.revealed) {
    state.progress[`${state.selected.id}:${state.cardIndex}`] = true;
    localStorage.setItem('eli-mastery-progress', JSON.stringify(state.progress));
    updateSummary();
  }
}

function updateSummary() {
  const completed = Object.values(state.progress).filter(Boolean).length;
  $('#progress-summary').textContent = completed ? `${completed} cartão(ões) revisado(s) neste navegador.` : 'Nenhum cartão revisado ainda.';
}

function escapeHtml(value) {
  return String(value).replace(/[&<>'"]/g, (character) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', "'": '&#39;', '"': '&quot;' }[character]));
}

$('#level-filter').addEventListener('change', renderMaterials);
$('#close-study').addEventListener('click', () => { $('#study-panel').hidden = true; });
$('#flashcard').addEventListener('click', () => { state.revealed = !state.revealed; renderCard(); });
$('#previous-card').addEventListener('click', () => { const total = state.selected?.flashcards?.length || 0; if (total) { state.cardIndex = (state.cardIndex - 1 + total) % total; state.revealed = false; renderCard(); } });
$('#next-card').addEventListener('click', () => { const total = state.selected?.flashcards?.length || 0; if (total) { state.cardIndex = (state.cardIndex + 1) % total; state.revealed = false; renderCard(); } });
$('#theme-toggle').addEventListener('click', () => {
  const dark = document.documentElement.dataset.theme === 'dark';
  document.documentElement.dataset.theme = dark ? 'light' : 'dark';
  $('#theme-toggle').textContent = dark ? 'Modo escuro' : 'Modo claro';
  $('#theme-toggle').setAttribute('aria-pressed', String(!dark));
});

loadMaterials().catch((error) => {
  $('#materials').innerHTML = `<p class="empty">${escapeHtml(error.message)} Execute a interface por um servidor local.</p>`;
  $('#material-count').textContent = 'Erro';
});
