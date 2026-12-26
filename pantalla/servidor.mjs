// Pantalla de evaluación de Autónomo. Node 22, sin dependencias. Solo escucha en esta computadora.
//   node servidor.mjs              arranca y se queda en esta ventana
//   node servidor.mjs --arrancar   lo deja encendido en segundo plano, si no lo estaba
// Opciones: --puerto N (o AUTONOMO_PUERTO), --raiz CARPETA (o AUTONOMO_RAIZ), que debe contener historias/
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFile, spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { pipeline } from 'node:stream';
import { parseArgs } from 'node:util';

const ESTE = fileURLToPath(import.meta.url);
const AQUI = path.dirname(ESTE);
const { values: op } = parseArgs({ options: { puerto: { type: 'string' }, raiz: { type: 'string' }, arrancar: { type: 'boolean' } } });
const PUERTO = Number(op.puerto ?? process.env.AUTONOMO_PUERTO ?? 4173);
if (!Number.isInteger(PUERTO) || PUERTO < 1024 || PUERTO > 65535) salir('El puerto debe ser un número entre 1024 y 65535.');
const RAIZ = path.resolve(op.raiz ?? process.env.AUTONOMO_RAIZ ?? path.join(AQUI, '..'));
const HISTORIAS = path.join(RAIZ, 'historias');
const DECISIONES = path.join(RAIZ, 'pantalla', 'decisiones.json');
const ESTADO = path.join(RAIZ, 'estado.json'); // lo escribe autonomo.py; aquí solo se lee
const CANDADO = Number(process.env.AUTONOMO_CANDADO ?? 4174); // puerto que autonomo.py ocupa mientras trabaja
const HOSTS = new Set([`127.0.0.1:${PUERTO}`, `localhost:${PUERTO}`]);
const ORIGENES = new Set([...HOSTS].map(h => `http://${h}`));
const SIN_REVISION_MS = 2 * 60_000; // un mp4 sin .json puede estar a medio hacer: se espera este tiempo

function salir(mensaje) { console.error(mensaje); process.exit(1); }
class Fallo extends Error { constructor(estado, mensaje) { super(mensaje); this.estado = estado; } }

// ---------- videos ----------
const NOMBRE = /^(.+?)(?:_(\d{2,4}))?_v(\d+)\.mp4$/;
const nombreSeguro = n => typeof n === 'string' && n.length < 200 && !/[\\/:*?"<>|\x00-\x1f]/.test(n) && !/^\.|\.\.|[. ]$/.test(n);

function rutaVideo(historia, video) {
  if (!nombreSeguro(historia) || !nombreSeguro(video) || !NOMBRE.test(video)) return null;
  const carpeta = path.join(HISTORIAS, historia, 'salidas');
  try {
    // La ruta real debe ser la esperada: así un enlace no puede apuntar a otra parte del disco.
    const real = fs.realpathSync.native(path.join(carpeta, video));
    const esperada = path.join(fs.realpathSync.native(HISTORIAS), historia, 'salidas', video);
    if (real !== esperada || !fs.statSync(real).isFile()) return null;
    return real;
  } catch { return null; }
}

const leerJson = ruta => { try { return JSON.parse(fs.readFileSync(ruta, 'utf8')); } catch { return null; } };

function describir(historia, video, informe) {
  const [, base, ancho, version] = NOMBRE.exec(video);
  const estilo = typeof informe?.estilo === 'string' ? informe.estilo : base.slice(base.lastIndexOf('_') + 1);
  const toma = estilo && base.endsWith('_' + estilo) ? base.slice(0, -estilo.length - 1) : base;
  return { video, historia, toma, estilo, ancho: ancho ? Number(ancho) : 1080, version: Number(version) };
}

const SENCILLO = [
  [/vac[ií]os/i, 'Hay momentos en que la imagen queda casi vacía.'],
  [/casi quieta/i, 'La imagen se queda casi quieta por un momento.'],
  [/no entr[oó] en la mezcla/i, 'Falta un sonido.'],
  [/casi no se oye/i, 'Hay un sonido que casi no se oye.'],
  [/^la voz queda/i, 'En algún momento los sonidos tapan un poco la voz.'],
  [/^sonido|audio|desfas/i, 'Un sonido no va justo con la imagen.'],
  [/corte/i, 'Un cambio de imagen no cae en su momento.'],
  [/subt[ií]tulo tapa/i, 'Los subtítulos podrían tapar una cara.'],
  [/cortada|se sale/i, 'Una cara podría quedar cortada por el borde.'],
  [/queda tapada/i, 'Una cara podría quedar tapada por otra.'],
  [/muy lejos|ninguna cara/i, 'Los personajes podrían verse muy lejos o no verse.'],
];
function enSencillo(lista, porDefecto) {
  if (!Array.isArray(lista)) return [];
  return [...new Set(lista.map(t => SENCILLO.find(([r]) => r.test(String(t)))?.[1] ?? porDefecto))];
}
function revision(informe) {
  if (typeof informe?.aprobado !== 'boolean') return { estado: 'sin', detalles: [] };
  const detalles = enSencillo(informe.fallas, 'Hay un detalle técnico por corregir.');
  if (!informe.aprobado && !detalles.length) detalles.push('Algunas palabras de la voz no se entienden bien.');
  detalles.push(...enSencillo(informe.avisos_de_encuadre, 'Algo podría verse mal colocado en la imagen.'));
  return { estado: !informe.aprobado ? 'mal' : detalles.length ? 'avisos' : 'bien', detalles };
}

function ultimasVersiones() {
  const grupos = new Map();
  let historias = [];
  try { historias = fs.readdirSync(HISTORIAS); } catch { throw new Fallo(500, 'No encuentro la carpeta de historias.'); }
  for (const historia of historias) {
    let archivos = [];
    try { archivos = fs.readdirSync(path.join(HISTORIAS, historia, 'salidas')); } catch { continue; }
    for (const video of archivos) {
      const ruta = rutaVideo(historia, video);
      if (!ruta) continue;
      const informe = leerJson(ruta.slice(0, -4) + '.json');
      let hecho;
      try { hecho = fs.statSync(ruta).mtimeMs; } catch { continue; }
      if (!informe && Date.now() - hecho < SIN_REVISION_MS) continue;
      const v = { ...describir(historia, video, informe), revision: revision(informe), hecho };
      const clave = JSON.stringify([historia, v.toma, v.estilo, v.ancho]);
      if (!(grupos.get(clave)?.version >= v.version)) grupos.set(clave, v);
    }
  }
  return [...grupos.values()].sort((a, b) => a.hecho - b.hecho || a.video.localeCompare(b.video));
}

// ---------- decisiones ----------
function leerDecisiones() {
  let texto;
  try { texto = fs.readFileSync(DECISIONES, 'utf8'); }
  catch (e) { if (e.code === 'ENOENT') return []; throw new Fallo(500, 'No pude leer tus decisiones guardadas.'); }
  try { const lista = JSON.parse(texto); if (Array.isArray(lista)) return lista; } catch {}
  // Nunca se escribe encima de un archivo dañado: se perdería lo anterior.
  throw new Fallo(500, 'El archivo decisiones.json está dañado. No guardé nada para no perder lo anterior.');
}
function guardarDecisiones(lista) {
  const temporal = `${DECISIONES}.${process.pid}.tmp`;
  try {
    fs.mkdirSync(path.dirname(DECISIONES), { recursive: true });
    const f = fs.openSync(temporal, 'w');
    try { fs.writeFileSync(f, JSON.stringify(lista, null, 1) + '\n'); fs.fsyncSync(f); } finally { fs.closeSync(f); }
    for (let intento = 0; ; intento++) {
      try { fs.renameSync(temporal, DECISIONES); return; }
      catch (e) { // en Windows falla si otro programa lo está leyendo justo ahora
        if (intento >= 10 || !['EPERM', 'EACCES', 'EBUSY'].includes(e.code)) throw e;
        Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, 40);
      }
    }
  } catch (e) {
    console.error(e);
    fs.rmSync(temporal, { force: true });
    throw new Fallo(500, 'No pude guardar tu respuesta. Prueba otra vez.');
  }
}
const mismo = (a, b) => a.historia === b.historia && a.video === b.video;

function estado() {
  const decisiones = leerDecisiones();
  return { pendientes: ultimasVersiones().filter(v => !decisiones.some(d => mismo(d, v))), ultima: decisiones.at(-1) ?? null };
}
function decidir({ historia, video, decision, nota = '' }) {
  if (decision !== 'bien' && decision !== 'mal') throw new Fallo(400, 'La decisión debe ser "bien" o "mal".');
  if (typeof nota !== 'string' || nota.length > 2000) throw new Fallo(400, 'La nota es demasiado larga.');
  const ruta = rutaVideo(historia, video);
  if (!ruta) throw new Fallo(404, 'Ese video ya no está.');
  const lista = leerDecisiones();
  if (lista.some(d => mismo(d, { historia, video }))) throw new Fallo(409, 'Ese video ya tenía respuesta.');
  const v = describir(historia, video, leerJson(ruta.slice(0, -4) + '.json'));
  lista.push({ video, historia, toma: v.toma, ancho: v.ancho, version: v.version, decision, nota: decision === 'mal' ? nota.trim() : '', fecha: new Date().toISOString() });
  guardarDecisiones(lista);
}
function deshacer({ historia, video }) {
  const lista = leerDecisiones();
  // Se dice cuál se deshace: con dos ventanas abiertas no se borra otra por error.
  if (!lista.length || !mismo(lista.at(-1), { historia, video })) throw new Fallo(409, 'Esa ya no es tu última respuesta.');
  lista.pop();
  guardarDecisiones(lista);
}

// ---------- Autónomo ----------
const texto = (t, max) => typeof t === 'string' ? t.slice(0, max) : '';
let ultimoEstado = {}; // si estado.json está a medio escribir, vale el anterior
function leerAutonomo() {
  try {
    const j = JSON.parse(fs.readFileSync(ESTADO, 'utf8'));
    if (j && typeof j === 'object') ultimoEstado = j;
  } catch (e) { if (e.code === 'ENOENT') ultimoEstado = {}; }
  const { no_pude, fallidas } = ultimoEstado;
  return {
    no_pude: (Array.isArray(no_pude) ? no_pude : []).filter(n => n && typeof n === 'object').slice(-10).map(n => ({
      historia: texto(n.historia, 200), toma: texto(n.toma, 200), nota: texto(n.nota, 2000), motivo: texto(n.motivo, 2000), fecha: texto(n.fecha, 40),
    })),
    fallidas: Object.keys(fallidas && typeof fallidas === 'object' ? fallidas : {}).map(k => k.split('/'))
      .filter(p => p.length === 4 && sigueFallando(...p)).slice(-10)
      .map(([historia, toma, ancho]) => ({ historia, toma, ancho: Number(ancho) })),
  };
}
// autonomo.py no borra los fallos viejos: solo cuenta si la toma no ha cambiado y aún no tiene video.
function sigueFallando(historia, toma, ancho, huella) {
  if (!nombreSeguro(historia) || !nombreSeguro(toma)) return false;
  try {
    const t = fs.readFileSync(path.join(HISTORIAS, historia, 'tomas', toma, 'toma.js'), 'utf8').replace(/\r\n?/g, '\n');
    if (crypto.createHash('md5').update(t).digest('hex') !== huella) return false;
  } catch { return false; }
  const carpeta = path.join(HISTORIAS, historia, 'salidas');
  let archivos = [];
  try { archivos = fs.readdirSync(carpeta); } catch {}
  return !archivos.some(f => f.startsWith(toma + '_') && Number(NOMBRE.exec(f)?.[2] ?? 1080) === Number(ancho)
    && leerJson(path.join(carpeta, f.slice(0, -4) + '.json'))?.huella_toma === huella);
}
// autonomo.py reserva el puerto pero no escucha: conectarse siempre falla. netstat -q sí muestra la reserva,
// y no la toca; ocuparlo aquí para probar podría impedir que Autónomo arranque.
let consulta = null, consultado = 0;
function trabajando() {
  if (!consulta || Date.now() - consultado > 5000) {
    consultado = Date.now();
    const netstat = path.join(process.env.SystemRoot ?? 'C:\\Windows', 'System32', 'netstat.exe');
    consulta = new Promise(listo => execFile(netstat, ['-anoq', '-p', 'TCP'], { windowsHide: true, timeout: 5000, maxBuffer: 8e6 },
      (e, salida) => listo(e ? null : new RegExp(`^\\s*TCP\\s+127\\.0\\.0\\.1:${CANDADO}\\s`, 'm').test(salida))));
  }
  return consulta;
}

// ---------- servidor ----------
const PAGINA = {
  '/': ['pagina.html', 'text/html; charset=utf-8'],
  '/pagina.css': ['pagina.css', 'text/css; charset=utf-8'],
  '/pagina.js': ['pagina.js', 'text/javascript; charset=utf-8'],
};
function responder(res, codigo, cuerpo, tipo = 'application/json; charset=utf-8') {
  const datos = Buffer.isBuffer(cuerpo) ? cuerpo : Buffer.from(JSON.stringify(cuerpo));
  res.writeHead(codigo, { 'Content-Type': tipo, 'Content-Length': datos.length, 'Cache-Control': 'no-store' });
  res.end(datos);
}
async function leerCuerpo(req) {
  if (!/^application\/json\b/i.test(req.headers['content-type'] ?? '')) throw new Fallo(415, 'Falta el tipo JSON.');
  const partes = []; let total = 0;
  for await (const p of req) { total += p.length; if (total > 16_384) throw new Fallo(413, 'Mensaje demasiado grande.'); partes.push(p); }
  let datos;
  try { datos = JSON.parse(Buffer.concat(partes).toString('utf8')); } catch {}
  if (!datos || typeof datos !== 'object' || Array.isArray(datos)) throw new Fallo(400, 'Mensaje mal formado.');
  return datos;
}
function servirVideo(req, res, ruta) {
  const total = fs.statSync(ruta).size;
  const cab = { 'Content-Type': 'video/mp4', 'Accept-Ranges': 'bytes', 'Cache-Control': 'no-cache' };
  let ini = 0, fin = total - 1, codigo = 200;
  const m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.range ?? '');
  if (m && (m[1] || m[2])) {
    if (m[1]) { ini = Number(m[1]); if (m[2]) fin = Math.min(Number(m[2]), total - 1); }
    else ini = Math.max(0, total - Number(m[2]));
    if (ini > fin || ini >= total) { res.writeHead(416, { 'Content-Range': `bytes */${total}` }); return res.end(); }
    codigo = 206; cab['Content-Range'] = `bytes ${ini}-${fin}/${total}`;
  }
  cab['Content-Length'] = fin - ini + 1;
  res.writeHead(codigo, cab);
  if (req.method === 'HEAD' || !total) return res.end();
  pipeline(fs.createReadStream(ruta, { start: ini, end: fin }), res, () => {}); // cortar a la mitad es normal al adelantar
}

async function atender(req, res) {
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('Referrer-Policy', 'no-referrer');
  res.setHeader('Cross-Origin-Resource-Policy', 'same-origin');
  res.setHeader('Content-Security-Policy', "default-src 'none'; script-src 'self'; style-src 'self'; media-src 'self'; connect-src 'self'; img-src data:; base-uri 'none'; form-action 'none'; frame-ancestors 'none'");
  if (!HOSTS.has((req.headers.host ?? '').toLowerCase())) throw new Fallo(403, 'Dirección no permitida.');
  const camino = req.url.split('?')[0];

  if (req.method === 'POST') {
    if (!ORIGENES.has(req.headers.origin)) throw new Fallo(403, 'Origen no permitido.');
    const accion = { '/api/decidir': decidir, '/api/deshacer': deshacer }[camino];
    if (!accion) throw new Fallo(404, 'No existe.');
    accion(await leerCuerpo(req));
    return responder(res, 200, estado());
  }
  if (req.method !== 'GET' && req.method !== 'HEAD') throw new Fallo(405, 'No permitido.');
  if (Object.hasOwn(PAGINA, camino)) return responder(res, 200, fs.readFileSync(path.join(AQUI, PAGINA[camino][0])), PAGINA[camino][1]);
  if (camino === '/api/estado') return responder(res, 200, estado());
  if (camino === '/api/autonomo') return responder(res, 200, { trabajando: await trabajando(), ...leerAutonomo() });
  if (camino === '/api/salud') return responder(res, 200, { programa: 'autonomo-pantalla', raiz: RAIZ });
  const partes = camino.split('/'); // '', 'video', historia, archivo
  if (partes[1] === 'video' && partes.length === 4) {
    let ruta = null;
    try { ruta = rutaVideo(decodeURIComponent(partes[2]), decodeURIComponent(partes[3])); } catch {}
    if (ruta) return servirVideo(req, res, ruta);
  }
  throw new Fallo(404, 'No existe.');
}

async function salud() {
  try {
    const r = await fetch(`http://127.0.0.1:${PUERTO}/api/salud`, { signal: AbortSignal.timeout(2000) });
    const j = await r.json().catch(() => ({}));
    return j.programa === 'autonomo-pantalla' && j.raiz === RAIZ ? 'nuestro' : 'otro';
  } catch (e) { return e.cause?.code === 'ECONNREFUSED' ? 'libre' : 'otro'; }
}
const OCUPADO = `Otro programa está usando el puerto ${PUERTO}. Ciérralo, o elige otro número en AUTONOMO_PUERTO.`;

if (op.arrancar) {
  let s = await salud();
  if (s === 'otro') salir(OCUPADO);
  if (s === 'libre') {
    spawn(process.execPath, [ESTE, '--puerto', String(PUERTO), '--raiz', RAIZ], { detached: true, stdio: 'ignore', windowsHide: true, cwd: AQUI }).unref();
    for (let i = 0; i < 50 && s !== 'nuestro'; i++) { await new Promise(r => setTimeout(r, 200)); s = await salud(); }
    if (s !== 'nuestro') salir('La pantalla no pudo arrancar.');
  }
  process.exit(0);
}

http.createServer((req, res) => {
  atender(req, res).catch(e => {
    if (!(e instanceof Fallo)) console.error(e);
    if (res.headersSent) return res.destroy();
    if (req.method === 'POST') res.setHeader('Connection', 'close');
    responder(res, e.estado ?? 500, { error: e instanceof Fallo ? e.message : 'Algo falló en la pantalla.' });
  });
}).on('error', e => salir(e.code === 'EADDRINUSE' ? OCUPADO : String(e)))
  .listen(PUERTO, '127.0.0.1', () => console.log(`Pantalla lista en http://127.0.0.1:${PUERTO}`));
