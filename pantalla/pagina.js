const $ = id => document.getElementById(id);
const video = $('video');
let actual = null, ultima = null, ocupado = false, turno = 0;

const bonito = t => { const s = String(t).replaceAll('_', ' '); return s.charAt(0).toUpperCase() + s.slice(1); };
const clave = v => v && JSON.stringify([v.historia, v.video]);
const REVISION = {
  bien: 'Pasó la revisión automática',
  avisos: 'Pasó la revisión automática, pero fíjate en esto:',
  mal: 'No pasó la revisión automática',
  sin: 'No tiene revisión automática',
};

async function pedir(ruta, cuerpo) {
  let r;
  try {
    r = await fetch(ruta, cuerpo && { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(cuerpo) });
  } catch { throw new Error('La pantalla se apagó. Abre otra vez abrir.cmd.'); }
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw Object.assign(new Error(j.error ?? 'Algo falló. Prueba otra vez.'), { estado: r.status });
  return j;
}

function abrirQueja(si) {
  $('queja').hidden = !si;
  $('botones').hidden = si;
  $('revision').hidden = si;
  if (si) { video.pause(); $('rapidos').firstElementChild.focus(); $('queja').scrollIntoView({ block: 'nearest' }); }
}
function limpiarQueja() {
  $('nota').value = '';
  for (const b of $('rapidos').children) b.setAttribute('aria-pressed', 'false');
  abrirQueja(false);
}
function reproducir() {
  // El navegador puede impedir que suene antes del primer clic: entonces se muestra "Ver video".
  $('reproducir').hidden = true;
  video.play().catch(e => { if (e.name === 'NotAllowedError') $('reproducir').hidden = false; });
}

function mostrar(v, enfocar, arrancar) {
  actual = v;
  limpiarQueja();
  $('roto').hidden = true;
  $('ver').hidden = !v;
  $('nada').hidden = !!v;
  if (!v) {
    video.pause(); video.removeAttribute('src'); video.load();
    if (enfocar) $('nada-titulo').focus();
    return;
  }
  $('titulo').textContent = `${bonito(v.historia)}: ${v.toma.replaceAll('_', ' ')}`;
  $('datos').textContent = `Versión ${v.version}, ${v.ancho >= 1080 ? 'alta calidad' : 'borrador'}`;
  $('revision').dataset.estado = v.revision.estado;
  $('revision-texto').textContent = REVISION[v.revision.estado];
  $('revision-lista').replaceChildren(...v.revision.detalles.map(t => Object.assign(document.createElement('li'), { textContent: t })));
  video.src = `/video/${encodeURIComponent(v.historia)}/${encodeURIComponent(v.video)}`;
  if (enfocar) $('titulo').focus({ preventScroll: true });
  if (arrancar) reproducir(); else $('reproducir').hidden = false;
}

function pintar(estado, { preferido, enfocar = false, conservar = false, arrancar = true } = {}) {
  const { pendientes } = estado;
  ultima = estado.ultima;
  // Al actualizar solo, no se quita el video que se está viendo, aunque ya haya otra versión.
  if (!(conservar && actual && clave(ultima) !== clave(actual))) {
    mostrar(pendientes.find(p => clave(p) === preferido) ?? pendientes[0] ?? null, enfocar, arrancar);
  }
  const n = pendientes.length;
  $('quedan').textContent = n > 1 ? `Quedan ${n} videos` : 'Último video';
  $('ultima').textContent = ultima ? `Dijiste “${ultima.decision === 'bien' ? 'Está bien' : 'No está bien'}” a ${bonito(ultima.historia)}: ${String(ultima.toma).replaceAll('_', ' ')}, versión ${ultima.version}.` : '';
  $('deshacer').hidden = !ultima;
}

async function hacer(tarea) {
  if (ocupado) return;
  ocupado = true;
  turno++;
  const botones = [...document.querySelectorAll('.grande, #deshacer')];
  for (const b of botones) b.disabled = true;
  $('error').textContent = '';
  try { await tarea(); }
  catch (e) {
    // 404 o 409: otra ventana se adelantó o el video ya no está. Se muestra lo que hay ahora.
    if (e.estado === 404 || e.estado === 409) { try { pintar(await pedir('/api/estado'), { enfocar: true }); } catch {} }
    $('error').textContent = e.message;
  }
  finally { for (const b of botones) b.disabled = false; ocupado = false; }
}
const decidir = (decision, nota = '') => actual && hacer(async () => {
  pintar(await pedir('/api/decidir', { historia: actual.historia, video: actual.video, decision, nota }), { enfocar: true });
});
const deshacer = () => ultima && hacer(async () => {
  const u = ultima;
  pintar(await pedir('/api/deshacer', { historia: u.historia, video: u.video }), { preferido: clave(u), enfocar: true });
});

$('bien').onclick = () => decidir('bien');
$('mal').onclick = () => abrirQueja(true);
$('volver').onclick = () => { abrirQueja(false); $('mal').focus(); };
$('deshacer').onclick = deshacer;
$('reproducir').onclick = () => { reproducir(); video.focus(); };
$('rapidos').onclick = e => {
  const b = e.target.closest('button');
  if (b) b.setAttribute('aria-pressed', String(b.getAttribute('aria-pressed') !== 'true'));
};
$('queja').onsubmit = e => {
  e.preventDefault();
  const partes = [...$('rapidos').querySelectorAll('[aria-pressed=true]')].map(b => b.textContent);
  const texto = $('nota').value.trim();
  if (texto) partes.push(texto);
  decidir('mal', partes.join('. '));
};
video.onplay = () => { $('reproducir').hidden = true; };
video.onerror = () => { if (actual) { $('roto').hidden = false; $('reproducir').hidden = true; } };

document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && $('nopude').open) { $('nopude').open = false; return $('nopude').firstElementChild.focus(); }
  if (e.key === 'Escape' && !$('queja').hidden) return $('volver').click();
  if (e.target === $('nota')) { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) $('queja').requestSubmit(); return; }
  if (e.repeat || e.ctrlKey || e.metaKey || e.altKey) return;
  const k = e.key.toLowerCase(), libre = $('queja').hidden && !$('nopude').open;
  if (k === 'b' && libre) decidir('bien');
  else if (k === 'n' && libre && actual) { e.preventDefault(); abrirQueja(true); }
  else if (k === 'z' && libre) deshacer();
  else if (k === ' ' && actual && !e.target.closest('button, video, summary')) { e.preventDefault(); video.paused ? reproducir() : video.pause(); }
});

const parrafo = (texto, clase = '') => Object.assign(document.createElement('p'), { textContent: texto, className: clase });
function cuando(fecha) {
  const m = /^(\d{4})-(\d\d)-(\d\d) (\d\d):(\d\d)$/.exec(fecha);
  return m ? new Date(m[1], m[2] - 1, m[3], m[4], m[5]).toLocaleString('es', { day: 'numeric', month: 'long', hour: 'numeric', minute: '2-digit' }) : '';
}
let vistoAutonomo = '';
async function mirarAutonomo() {
  let a;
  try { a = await pedir('/api/autonomo'); } catch { $('autonomo').hidden = true; return; }
  const visto = JSON.stringify(a);
  if (visto === vistoAutonomo && !$('autonomo').hidden) return; // sin cambios: no se mueve lo que se está leyendo
  vistoAutonomo = visto;
  $('autonomo').hidden = a.trabajando === null;
  $('autonomo').dataset.trabajando = a.trabajando ? 'si' : 'no';
  $('autonomo').textContent = a.trabajando ? 'Autónomo está trabajando' : 'Autónomo está apagado';
  const casos = [
    ...a.no_pude.toReversed(),
    ...a.fallidas.map(f => ({ ...f, motivo: `No pude terminar de hacer este video en ${f.ancho >= 1080 ? 'alta calidad' : 'borrador'}.` })),
  ];
  $('nopude').hidden = !casos.length;
  $('nopude-cuantos').textContent = `(${casos.length})`;
  $('nopude-lista').replaceChildren(...casos.map(c => {
    const li = document.createElement('li'), titulo = document.createElement('strong');
    titulo.textContent = `${bonito(c.historia)}: ${c.toma.replaceAll('_', ' ')}`;
    li.append(titulo);
    if (cuando(c.fecha)) li.append(parrafo(cuando(c.fecha)));
    if (c.nota) li.append(parrafo(`Tu nota: ${c.nota}`));
    if (c.motivo) li.append(parrafo(c.motivo, 'motivo'));
    return li;
  }));
}

async function refrescar(primera = false) {
  mirarAutonomo();
  if (ocupado) return;
  const mio = turno;
  let e;
  try { e = await pedir('/api/estado'); } catch (x) { $('error').textContent = x.message; return; }
  if (mio !== turno) return; // se decidió algo mientras llegaba: esta respuesta ya es vieja
  $('error').textContent = '';
  pintar(e, { conservar: true, arrancar: primera }); // un video que llega después no suena de golpe
}
setInterval(() => refrescar(), 15_000);
document.addEventListener('visibilitychange', () => { if (!document.hidden) refrescar(); });
refrescar(true);
