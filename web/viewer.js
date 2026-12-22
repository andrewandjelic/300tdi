// The 300Tdi viewer: loads one GLB per engine section (every part a named node "p0001"),
// and parts.json (sections, catalogue lines, parts), and lets a visitor turn the engine,
// click or find any part, read its card, hide, isolate, x-ray and explode.
// Built by engine_300tdi/tools/web_export.py in the FeatureScriptEditor project.

import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';

const $ = (id) => document.getElementById(id);
const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const ACCENT = new THREE.Color(0x2f8a58);

/* ---------------- scene ---------------- */

const stage = $('stage');
const canvas = $('view');
let renderer;
try {
  renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
} catch (e) {
  $('loading-text').textContent = 'This browser cannot show 3D (WebGL is off or not supported). The parts index below still works.';
  throw e;
}
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.toneMapping = THREE.NeutralToneMapping;

const scene = new THREE.Scene();
scene.background = new THREE.Color(0xeef0ed);
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
scene.environmentIntensity = 0.32;
renderer.toneMappingExposure = 0.9;
const sun = new THREE.DirectionalLight(0xffffff, 2.4);
scene.add(sun);
scene.add(sun.target);

const camera = new THREE.PerspectiveCamera(30, 1, 1, 20000);
const controls = new OrbitControls(camera, canvas);
controls.enableDamping = true;
controls.dampingFactor = 0.12;
controls.screenSpacePanning = true;
controls.minDistance = 40;
controls.maxDistance = 6000;

// The engine is modelled Z up, X forward, Y to the left (the manifold side), in mm.
const root = new THREE.Group();
root.rotation.x = -Math.PI / 2;
scene.add(root);

let needRender = true;
let touched = false;      // the visitor has moved the view: loading no longer reframes it
const requestRender = () => { needRender = true; };
controls.addEventListener('change', requestRender);
controls.addEventListener('start', () => { touched = true; });

function resize() {
  const w = stage.clientWidth, h = stage.clientHeight;
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
  requestRender();
}
new ResizeObserver(resize).observe(stage);

function frame() {
  requestAnimationFrame(frame);
  const moved = controls.update();
  if (tween) stepTween();
  if (!needRender && !moved) return;
  needRender = false;
  // Depth range follows the camera: a fixed 1 mm to 20 m range makes touching parts flicker.
  const d = camera.position.distanceTo(controls.target);
  camera.near = Math.max(0.5, d / 60);
  camera.far = d + 4000;
  camera.updateProjectionMatrix();
  sun.position.copy(camera.position).add(new THREE.Vector3(0, d * 0.8, 0));
  sun.target.position.copy(controls.target);
  renderer.render(scene, camera);
}

/* ---------------- data ---------------- */

const data = await fetch('parts.json').then((r) => r.json());
const parts = {};          // pid -> { pid, info, node, meshes, section, centre, base }
const sections = {};       // section id -> { info, group, visible, centre }
const lineParts = {};      // line id -> [pid]
for (const [pid, info] of Object.entries(data.parts)) {
  if (info.line) (lineParts[info.line] ||= []).push(pid);
}
const byName = {};
for (const [pid, info] of Object.entries(data.parts)) byName[info.name] = pid;

const lineOf = (pid) => data.lines[data.parts[pid].line];
const sectionName = (id) => data.sections.find((s) => s.id === id)?.name ?? '';
const titleCase = (s) => s.charAt(0).toUpperCase() + s.slice(1);
const firstNumber = (line) => (line?.number || '').split(' / ')[0];

/* ---------------- loading ---------------- */

const loader = new GLTFLoader();
loader.setMeshoptDecoder(MeshoptDecoder);
let loaded = 0;
const total = data.sections.length;
const engineBox = new THREE.Box3();
let framed = false;

function setProgress() {
  $('bar').style.width = `${Math.round((loaded / total) * 100)}%`;
  $('loading-text').textContent = loaded < total ? `Loading the engine… ${loaded} of ${total} sections` : '';
  if (loaded === total) $('loading').classList.add('done');
}
setProgress();

const materialFor = new Map();   // original material -> { hi, soft, ghost }
function variants(m) {
  let v = materialFor.get(m);
  if (!v) {
    const hi = m.clone(); hi.emissive = ACCENT.clone(); hi.emissiveIntensity = 0.55;
    const soft = m.clone(); soft.emissive = ACCENT.clone(); soft.emissiveIntensity = 0.22;
    const see = (o) => { const c = m.clone(); c.transparent = true; c.opacity = o; c.depthWrite = false; return c; };
    v = { hi, soft, ghost: see(0.08), faint: see(0.045), half: see(0.35) };
    materialFor.set(m, v);
  }
  return v;
}

const pickables = [];

/* ---------------- camera ---------------- */

let tween = null;
function frameBox(box, dir = null) {
  const centre = box.getCenter(new THREE.Vector3());
  const radius = box.getSize(new THREE.Vector3()).length() / 2;
  const dist = radius / Math.sin(THREE.MathUtils.degToRad(camera.fov / 2)) * 0.9;
  const d = (dir ? dir.clone() : camera.position.clone().sub(controls.target)).normalize();
  const to = centre.clone().add(d.multiplyScalar(dist));
  if (!framed && !tween) {
    camera.position.copy(to); controls.target.copy(centre); controls.update(); requestRender();
    return;
  }
  tween = { t0: performance.now(), p0: camera.position.clone(), q0: controls.target.clone(), p1: to, q1: centre };
}
function stepTween() {
  const k = Math.min(1, (performance.now() - tween.t0) / 450);
  const e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
  camera.position.lerpVectors(tween.p0, tween.p1, e);
  controls.target.lerpVectors(tween.q0, tween.q1, e);
  requestRender();
  if (k >= 1) tween = null;
}
function resetView() {
  frameBox(engineBox.isEmpty() ? new THREE.Box3(new THREE.Vector3(-400, -300, -300), new THREE.Vector3(400, 300, 300)) : engineBox.clone(),
    new THREE.Vector3(1.0, 0.55, -0.9));
}
$('reset').addEventListener('click', resetView);

/* ---------------- what is shown ---------------- */

let selected = null;
let xray = false;
const hidden = new Set();
let isolated = null;      // Set of pids, or null
let outlines = true;      // the drawing-style edge lines
let lastHidden = null;    // the part just hidden, for the card's Undo
let cover = false;        // the plastic engine top cover (on my engine, not on every 300Tdi): shown only when asked for
const isCover = (pid) => data.parts[pid].name.startsWith('engine top cover');
let focus = null;         // the chosen system: { id, name, about, set }, or null for the whole engine

// The selected part is drawn a second time on top of everything, faint, so it can be found
// even when it sits inside the engine (an injector's spring, a bearing shell).
const ghostOnTop = new THREE.MeshBasicMaterial({ color: ACCENT, transparent: true, opacity: 0.4, depthTest: false, depthWrite: false });
const overlay = new THREE.Group();
root.add(overlay);
function showOverlay() {
  overlay.clear();
  if (!selected) return;
  for (const m of parts[selected].meshes) {
    const o = new THREE.Mesh(m.geometry, ghostOnTop);
    o.renderOrder = 10;
    m.updateWorldMatrix(true, false);
    o.matrixAutoUpdate = false;
    o.matrix.copy(root.matrixWorld).invert().multiply(m.matrixWorld);
    o.raycast = () => {};
    overlay.add(o);
  }
}

function refresh() {
  const sibs = selected ? new Set(lineParts[parts[selected].info.line] || []) : new Set();
  for (const p of Object.values(parts)) {
    const visible = sections[p.section].visible && !hidden.has(p.pid) && (!isolated || isolated.has(p.pid)) && (cover || !isCover(p.pid));
    p.node.visible = visible;
    for (const m of p.meshes) {
      const v = variants(m.userData.material);
      const inFocus = !focus || focus.set.has(p.pid);
      if (p.pid === selected) m.material = v.hi;
      else if (sibs.has(p.pid) && inFocus) m.material = v.soft;
      else if (!inFocus) m.material = xray ? v.faint : v.ghost;
      else if (xray) m.material = focus ? v.half : v.ghost;
      else m.material = m.userData.material;
      m.renderOrder = m.material.transparent ? 1 : 0;
      if (m.userData.edges) m.userData.edges.visible = outlines && !m.material.transparent;
    }
  }
  showOverlay();
  $('xray').setAttribute('aria-pressed', String(xray));
  for (const b of document.querySelectorAll('#systems button')) b.setAttribute('aria-pressed', String((focus?.id ?? '') === b.dataset.sys));
  if (!selected) renderCard();
  const extra = hidden.size + (isolated ? 1 : 0);
  $('unhide').hidden = extra === 0;
  $('unhide').textContent = isolated ? 'Show everything' : `Show ${hidden.size} hidden`;
  renderHidden();
  requestRender();
}

$('xray').addEventListener('click', () => { xray = !xray; refresh(); });
$('cover').addEventListener('click', () => {
  cover = !cover;
  $('cover').setAttribute('aria-pressed', String(cover));
  if (!cover && selected && isCover(selected)) select(null);
  else refresh();
});
$('outlines').addEventListener('click', () => {
  outlines = !outlines;
  $('outlines').setAttribute('aria-pressed', String(outlines));
  refresh();
});
$('unhide').addEventListener('click', () => { hidden.clear(); isolated = null; lastHidden = null; refresh(); });

// The panel lists what is hidden, each with its own Show button, so nothing hidden is ever lost.
function renderHidden() {
  const box = $('hidden-box');
  const list = $('hidden-list');
  box.hidden = hidden.size === 0 && !isolated;
  let html = '';
  if (isolated) html += `<li><span>Showing only ${isolated.size} part${isolated.size > 1 ? 's' : ''}</span><button type="button" data-show="isolated">Show everything</button></li>`;
  for (const pid of hidden) html += `<li><span>${esc(titleCase(data.parts[pid].name))}</span><button type="button" data-show="${pid}">Show</button></li>`;
  list.innerHTML = html;
  $('show-all').hidden = hidden.size < 2;
}
$('hidden-list').addEventListener('click', (e) => {
  const pid = e.target.dataset?.show;
  if (!pid) return;
  if (pid === 'isolated') isolated = null;
  else hidden.delete(pid);
  if (pid === lastHidden) lastHidden = null;
  refresh();
});
$('show-all').addEventListener('click', () => { hidden.clear(); lastHidden = null; refresh(); });

// Each part's move at full explosion comes from parts.json ("ex", mm, the engine's own axes), worked out
// by engine_300tdi/tools/explode_layout.py so that no part ends up inside another; the animation uses it too.
$('explode').addEventListener('input', (e) => {
  const k = e.target.value / 100;
  for (const p of Object.values(parts)) {
    const ex = p.info.ex || [0, 0, 0];
    p.node.position.set(p.base.x + ex[0] * k, p.base.y + ex[1] * k, p.base.z + ex[2] * k);
  }
  root.updateMatrixWorld(true);
  showOverlay();
  requestRender();
});

/* ---------------- systems: light one, ghost the rest ---------------- */

function buildSystemList() {
  const ul = $('systems');
  ul.innerHTML = '<li><button type="button" data-sys="" aria-pressed="true">Whole engine</button></li>'
    + data.systems.map((s) => `<li><button type="button" data-sys="${esc(s.id)}" aria-pressed="false">${esc(s.name)}</button></li>`).join('');
  ul.addEventListener('click', (e) => {
    const b = e.target.closest('button[data-sys]');
    if (b) chooseSystem(b.dataset.sys);
  });
}

function chooseSystem(id, { updateHash = true } = {}) {
  const s = data.systems.find((x) => x.id === id);
  focus = s ? { id: s.id, name: s.name, about: s.about, set: new Set(s.parts.filter((pid) => parts[pid])) } : null;
  if (focus) for (const pid of focus.set) reveal(pid);
  if (selected && focus && !focus.set.has(selected)) selected = null;
  refresh();
  renderCard();
  if (focus) zoomTo([...focus.set], 0.12); else resetView();
  if (updateHash) history.replaceState(null, '', focus ? `#system=${focus.id}` : location.pathname);
}

/* ---------------- edge lines, like a drawing: added after loading, a section at a time ---------------- */

const edgeMaterial = new THREE.LineBasicMaterial({ color: 0x1d201e, transparent: true, opacity: 0.55 });
function addEdges() {
  const queue = Object.values(parts).flatMap((p) => p.meshes);
  const step = () => {
    const t0 = performance.now();
    while (queue.length && performance.now() - t0 < 12) {
      const m = queue.shift();
      const lines = new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry, 35), edgeMaterial);
      lines.raycast = () => {};
      lines.visible = outlines && !m.material.transparent;
      m.add(lines);
      m.userData.edges = lines;
    }
    requestRender();
    if (queue.length) setTimeout(step, 0);
  };
  step();
}

function buildSectionList() {
  const ul = $('sections');
  ul.innerHTML = '';
  for (const s of data.sections) {
    const li = document.createElement('li');
    li.innerHTML = `<label><input type="checkbox" checked data-s="${s.id}"> ${esc(titleCase(s.name))}</label><span class="n">${s.parts}</span>`;
    ul.append(li);
  }
  ul.addEventListener('change', (e) => {
    const id = Number(e.target.dataset.s);
    if (sections[id]) { sections[id].visible = e.target.checked; refresh(); }
  });
}

/* ---------------- picking ---------------- */

const ray = new THREE.Raycaster();
const pointer = new THREE.Vector2();
const tip = $('tip');
let down = null;
let hoverQueued = null;

function pick(x, y) {
  const r = canvas.getBoundingClientRect();
  pointer.set(((x - r.left) / r.width) * 2 - 1, -((y - r.top) / r.height) * 2 + 1);
  ray.setFromCamera(pointer, camera);
  const live = pickables.filter((m) => m.parent && isShown(m) && (!focus || focus.set.has(m.userData.pid) || m.userData.pid === selected));
  const hit = ray.intersectObjects(live, false)[0];
  return hit ? hit.object.userData.pid : null;
}
function isShown(m) {
  for (let o = m; o; o = o.parent) if (!o.visible) return false;
  return true;
}

function tipText(pid) {
  const line = lineOf(pid);
  const name = line ? line.name : titleCase(data.parts[pid].name);
  const num = firstNumber(line);
  return `<b>${esc(name)}</b>${num ? `<span>${esc(num)}</span>` : ''}`;
}

canvas.addEventListener('pointermove', (e) => {
  if (down || e.pointerType === 'touch') { tip.hidden = true; return; }
  hoverQueued = [e.clientX, e.clientY];
  requestAnimationFrame(() => {
    if (!hoverQueued) return;
    const [x, y] = hoverQueued; hoverQueued = null;
    const pid = pick(x, y);
    canvas.classList.toggle('over', !!pid);
    if (!pid) { tip.hidden = true; return; }
    const r = stage.getBoundingClientRect();
    tip.innerHTML = tipText(pid);
    tip.hidden = false;
    const left = Math.min(x - r.left + 14, r.width - tip.offsetWidth - 8);
    tip.style.left = `${left}px`;
    tip.style.top = `${y - r.top + 16}px`;
  });
});
canvas.addEventListener('pointerleave', () => { tip.hidden = true; });
canvas.addEventListener('pointerdown', (e) => { down = [e.clientX, e.clientY]; tip.hidden = true; });
canvas.addEventListener('pointerup', (e) => {
  if (!down) return;
  const moved = Math.hypot(e.clientX - down[0], e.clientY - down[1]);
  down = null;
  if (moved > 5 || e.button !== 0) return;
  const pid = pick(e.clientX, e.clientY);
  select(pid);
});

/* ---------------- the card ---------------- */

const STATUS = {
  'modelled': 'Drawn from the catalogue diagram, the workshop manual and photos.',
  'modelled, to check': 'Drawn, but part of its shape or position is an estimate.',
};

function select(pid, { zoom = false, updateHash = true } = {}) {
  selected = pid && parts[pid] ? pid : null;
  if (selected && isCover(selected) && !cover) { cover = true; $('cover').setAttribute('aria-pressed', 'true'); }   // found by search or a link: show it
  refresh();
  renderCard();
  if (selected && zoom) zoomTo([selected]);
  if (updateHash) {
    const url = selected ? `#${hashFor(selected)}` : focus ? `#system=${focus.id}` : location.pathname;
    history.replaceState(null, '', url);
  }
}

function hashFor(pid) {
  return `part=${encodeURIComponent(data.parts[pid].name).replace(/%20/g, '+')}`;
}

function renderCard() {
  const card = $('card');
  if (!selected) {
    const undo = lastHidden && hidden.has(lastHidden)
      ? `<p class="card-undo">Hidden: <strong>${esc(titleCase(data.parts[lastHidden].name))}</strong> <button type="button" data-act="undo">Undo</button></p>` : '';
    card.innerHTML = undo + (focus
      ? `<p class="card-section">System</p><h2>${esc(focus.name)}</h2><p class="card-about">${esc(focus.about)}</p>`
        + `<p class="card-model">${focus.set.size} parts lit, the rest of the engine ghosted. Click a lit part for its details.</p>`
      : '<p class="card-empty">Click a part of the engine, or find one by name or part number in the search bar.</p>');
    return;
  }
  const info = data.parts[selected];
  const line = lineOf(selected);
  const count = line ? (lineParts[info.line] || []).length : 1;
  let html = `<p class="card-section">${esc(titleCase(sectionName(info.section)))}</p>`;
  html += `<h2>${esc(line ? line.name : titleCase(info.name))}</h2>`;
  if (line && line.note) html += `<p class="card-note">${esc(line.note)}</p>`;
  if (line && line.number) {
    html += `<p class="card-number"><span>Part number</span><strong>${esc(line.number)}</strong>${line.older ? `<small>replaces ${esc(line.older)}</small>` : ''}</p>`;
  } else {
    html += '<p class="card-number"><small>No part number of its own in the catalogue</small></p>';
  }
  if (line && line.about) html += `<p class="card-about">${esc(line.about)}</p>`;
  const pieceDiffers = line && info.name.replace(/\s+\d+$/, '').toLowerCase() !== line.name.toLowerCase();
  if (info.about || (pieceDiffers && count > 0)) {
    html += `<p class="card-piece">This piece: <strong>${esc(info.name)}</strong>${info.about ? `. ${esc(info.about)}` : ''}</p>`;
  }
  html += '<dl>';
  if (line) html += `<dt>On the engine</dt><dd>${esc(line.qty)}${count > 1 ? ` (${count} drawn)` : ''}</dd>`;
  if (line && line.applies) html += `<dt>Fits</dt><dd>${esc(line.applies)}</dd>`;
  const sec = data.sections.find((s) => s.id === info.section);
  if (sec && sec.source && data.repo) {
    html += `<dt>Drawn by</dt><dd><a href="${esc(data.repo)}/blob/main/${sec.source.split('/').map(encodeURIComponent).join('/')}" target="_blank" rel="noopener">${esc(sec.source.split('/').pop())}</a>, ${esc(sec.version)}, on GitHub</dd>`;
  }
  if (line) html += `<dt>Catalogue</dt><dd><a href="${esc(data.catalogue)}" target="_blank" rel="noopener">${esc(line.diagram.replace(/-/g, ' '))}</a>, ref. ${esc(line.ref)}</dd>`;
  html += '</dl>';
  const status = line ? (STATUS[line.status] || '') : 'Not a catalogue part on its own.';
  if (status || (line && line.remark)) {
    html += `<p class="card-model">${esc(status)}${line && line.remark ? ` Notes: ${esc(line.remark.replace(/\.+$/, ''))}.` : ''}</p>`;
  }
  html += '<div class="card-actions">'
    + '<button type="button" data-act="zoom">Zoom to it</button>'
    + `<button type="button" data-act="isolate">Show only ${count > 1 ? `these ${count}` : 'this'}</button>`
    + '<button type="button" data-act="hide">Hide it</button>'
    + '<button type="button" data-act="copy">Copy link</button>'
    + '</div>';
  card.innerHTML = html;
}

$('card').addEventListener('click', async (e) => {
  const act = e.target.dataset?.act;
  if (act === 'undo') { hidden.delete(lastHidden); lastHidden = null; refresh(); renderCard(); return; }
  if (!act || !selected) return;
  const group = lineParts[data.parts[selected].line] || [selected];
  if (act === 'zoom') zoomTo([selected]);
  if (act === 'isolate') { isolated = new Set(group); hidden.clear(); refresh(); zoomTo(group); }
  if (act === 'hide') { hidden.add(selected); lastHidden = selected; select(null); }
  if (act === 'copy') {
    const url = `${location.origin}${location.pathname}#${hashFor(selected)}`;
    try { await navigator.clipboard.writeText(url); e.target.textContent = 'Link copied'; } catch { prompt('Link to this part:', url); }
  }
});

function zoomTo(pids, margin = 0.35) {
  const box = new THREE.Box3();
  for (const pid of pids) box.union(new THREE.Box3().setFromObject(parts[pid].node));
  if (box.isEmpty()) return;
  const size = box.getSize(new THREE.Vector3()).length();
  box.expandByScalar(Math.max(25, size * margin));
  frameBox(box);
}

/* ---------------- search ---------------- */

const find = $('find');
const found = $('found');
let results = [];
let active = 0;

function search(q) {
  q = q.trim().toLowerCase();
  if (q.length < 2) return [];
  const out = [];
  for (const [lid, line] of Object.entries(data.lines)) {
    const hay = `${line.name} ${line.note} ${line.number} ${line.older}`.toLowerCase();
    if (hay.includes(q) && lineParts[lid]) out.push({ pid: lineParts[lid][0], title: line.name, sub: `${line.number || 'no part number'} · ${titleCase(sectionName(data.parts[lineParts[lid][0]].section))}` });
  }
  for (const [pid, info] of Object.entries(data.parts)) {
    if (info.name.toLowerCase().includes(q) && !out.some((r) => r.pid === pid)) {
      const line = lineOf(pid);
      out.push({ pid, title: titleCase(info.name), sub: line ? `part of: ${line.name}` : titleCase(sectionName(info.section)) });
    }
  }
  return out.slice(0, 30);
}

function showResults() {
  found.innerHTML = results.map((r, i) => `<li><button type="button" data-i="${i}" class="${i === active ? 'on' : ''}">${esc(r.title)}<small>${esc(r.sub)}</small></button></li>`).join('')
    || '<li><button type="button" disabled>Nothing found</button></li>';
  found.hidden = !find.value.trim();
}
find.addEventListener('input', () => { results = search(find.value); active = 0; showResults(); filterIndex(find.value); });
find.addEventListener('keydown', (e) => {
  if (e.key === 'ArrowDown') { active = Math.min(active + 1, results.length - 1); showResults(); e.preventDefault(); }
  if (e.key === 'ArrowUp') { active = Math.max(active - 1, 0); showResults(); e.preventDefault(); }
  if (e.key === 'Enter' && results[active]) choose(results[active]);
  if (e.key === 'Escape') { found.hidden = true; }
});
found.addEventListener('click', (e) => {
  const b = e.target.closest('button[data-i]');
  if (b) choose(results[Number(b.dataset.i)]);
});
document.addEventListener('click', (e) => { if (!e.target.closest('.search')) found.hidden = true; });

function choose(r) {
  found.hidden = true;
  find.value = '';
  filterIndex('');
  reveal(r.pid);
  select(r.pid, { zoom: true });
  $('viewer').scrollIntoView({ behavior: 'smooth', block: 'start' });
}

/* ---------------- the parts index: folders, filtered by the search bar ---------------- */

const indexSections = [...document.querySelectorAll('.index-section')];
const findCount = $('find-count');
let openBefore = null;        // the folder that was open before a filter, to put back after

function filterIndex(q) {
  q = q.trim().toLowerCase();
  const on = q.length >= 2;
  if (on && openBefore === null) openBefore = indexSections.find((d) => d.open) || false;
  let total = 0;
  for (const d of indexSections) {
    let n = 0;
    for (const tr of d.querySelectorAll('tbody tr')) {
      const hit = !on || tr.textContent.toLowerCase().includes(q);
      tr.hidden = !hit;
      if (hit) n++;
    }
    const count = d.querySelector('summary .n');
    count.textContent = on ? `${n} of ${count.dataset.total} parts` : `${count.dataset.total} parts`;
    if (on) {
      d.removeAttribute('name');           // let every folder with a match open at once
      d.open = n > 0;
      d.hidden = n === 0;
    } else {
      d.hidden = false;
      d.open = false;
    }
    total += n;
  }
  if (!on) {
    for (const d of indexSections) d.setAttribute('name', 'index');
    if (openBefore) openBefore.open = true;
    openBefore = null;
  }
  $('index-none').hidden = !on || total > 0;
  findCount.hidden = !on;
  findCount.textContent = total ? `${total} in the parts index ↓` : 'none in the parts index';
}
// a part link clicked twice in a row still finds the part (the hash does not change the second time)
document.querySelector('.parts-index').addEventListener('click', (e) => {
  const a = e.target.closest('a[href^="#"]');
  if (a && a.hash === location.hash) { e.preventDefault(); applyHash(); }
});
function reveal(pid) {
  const p = parts[pid];
  if (!p) return;
  hidden.delete(pid);
  if (isolated && !isolated.has(pid)) isolated = null;
  if (!sections[p.section].visible) {
    sections[p.section].visible = true;
    const box = document.querySelector(`#sections input[data-s="${p.section}"]`);
    if (box) box.checked = true;
  }
}

/* ---------------- links: #part=name, #ERR3339, #line=L012 ---------------- */

function applyHash() {
  const h = decodeURIComponent(location.hash.slice(1).replace(/\+/g, ' '));
  if (!h) return;
  let pid = null;
  if (h.startsWith('system=')) { chooseSystem(h.slice(7), { updateHash: false }); $('viewer').scrollIntoView({ behavior: 'smooth', block: 'start' }); return; }
  if (h.startsWith('part=')) pid = byName[h.slice(5)];
  else if (h.startsWith('line=')) pid = (lineParts[h.slice(5)] || [])[0];
  else {
    const lid = Object.keys(data.lines).find((k) => data.lines[k].number.split(' / ').includes(h) || data.lines[k].older.split(' / ').includes(h));
    if (lid) pid = (lineParts[lid] || [])[0];
  }
  if (!pid || !parts[pid]) return;
  reveal(pid);
  select(pid, { zoom: true, updateHash: false });
  $('viewer').scrollIntoView({ behavior: 'smooth', block: 'start' });
}
window.addEventListener('hashchange', applyHash);

/* ---------------- start: load every section, then frame, list and follow the link ---------------- */

frame();
await Promise.all(data.sections.map((s) => new Promise((resolve) => {
  loader.load(s.file, (gltf) => {
    const group = gltf.scene;
    root.add(group);
    sections[s.id] = { info: s, group, visible: true };
    group.traverse((o) => {
      if (data.parts[o.name] && !parts[o.name]) {
        const meshes = [];
        o.traverse((m) => { if (m.isMesh) meshes.push(m); });
        for (const m of meshes) { m.userData.pid = o.name; m.userData.material = m.material; pickables.push(m); }
        parts[o.name] = { pid: o.name, info: data.parts[o.name], node: o, meshes, section: s.id, base: o.position.clone() };
        o.visible = cover || !isCover(o.name);   // the plastic cover stays off until its button is pressed
      }
    });
    root.updateMatrixWorld(true);
    const box = new THREE.Box3().setFromObject(group);
    engineBox.union(box);
    if (!framed && s.id === 1) { frameBox(box.clone().expandByScalar(120), new THREE.Vector3(1.0, 0.55, -0.9)); framed = true; }
    loaded += 1; setProgress(); requestRender();
    resolve();
  }, undefined, (err) => { console.error(s.file, err); loaded += 1; setProgress(); resolve(); });
})));

if (!framed) framed = true;
if (!tween && !touched) resetView();
root.updateMatrixWorld(true);
buildSectionList();
buildSystemList();
applyHash();
addEdges();
