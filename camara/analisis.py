"""Mira cada clip en pequeno y mide todo lo que hace falta para elegir. Solo lee los originales."""
import os, re, json, hashlib
from fractions import Fraction
from comun import *
import color

VERSION = 6            # sube si cambia la forma de medir: invalida las fichas viejas
AW, MIN_HZ = 960, 6    # ancho de analisis y muestras por segundo de nitidez/exposicion

def leer_perfil(ruta, flujo):
    """Perfil de color con su prueba. Sin prueba, 'desconocido': no se adivina."""
    xml, donde = '', ''
    lado = [os.path.splitext(ruta)[0] + s for s in ('M01.XML', '.XML', 'M01.xml', '.xml')]
    for p in lado:
        if os.path.exists(p): xml = open(p, encoding='utf-8', errors='replace').read(); donde = 'archivo ' + os.path.basename(p); break
    if 'CaptureGammaEquation' not in xml:                      # Sony tambien guarda ese texto dentro del MP4
        n = os.path.getsize(ruta)
        with open(ruta, 'rb') as f:
            a = f.read(2 << 20); f.seek(max(0, n - (4 << 20))); b = f.read()
        for t in (b, a):
            if b'CaptureGammaEquation' in t: xml = t.decode('latin1'); donde = 'datos de camara dentro del video'; break
    def dato(k):
        m = re.search(k + r'"\s+value="([^"]*)"', xml); return m.group(1).lower() if m else None
    g, p = dato('CaptureGammaEquation'), dato('CaptureColorPrimaries')
    m = re.search(r'modelName="([^"]*)"', xml); cam = m.group(1) if m else None
    tr = (flujo.get('color_transfer') or '').lower()
    r = dict(camara=cam, gamma=g, gamut=None)
    if g and re.search(r's-?log-?3', g):
        gm = (p or '').replace('.', '-')
        r.update(perfil='s-log3', gamut=gm if gm in color.PRIMARIOS else None, evidencia=f'{donde}: gamma {g}, colores {p}')
    elif g and re.search(r'log|hlg|pq|2084', g):
        r.update(perfil='log_sin_soporte', evidencia=f'{donde}: gamma {g}. Todavia no se convertir esa curva')
    elif g: r.update(perfil='normal', evidencia=f'{donde}: gamma {g} (no es log)')
    elif tr in ('arib-std-b67', 'smpte2084'): r.update(perfil='log_sin_soporte', evidencia=f'etiqueta del video: {tr} (HDR)')
    elif tr in ('bt709', 'smpte170m', 'bt470bg', 'iec61966-2-1'): r.update(perfil='normal', evidencia=f'etiqueta del video: {tr}. Sin datos de camara que lo confirmen')
    else: r.update(perfil='desconocido', evidencia='ni el video ni un XML al lado dicen que curva de color uso la camara')
    return r

def metadatos(ruta):
    j = json.loads(corre(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', ruta], texto=True))
    v = next((s for s in j['streams'] if s['codec_type'] == 'video' and not s.get('disposition', {}).get('attached_pic')), None)
    if not v: return None
    giro = next((int(d['rotation']) for d in v.get('side_data_list', []) if 'rotation' in d), 0)
    w, h = v['width'], v['height']; w, h = (h, w) if abs(giro) % 180 == 90 else (w, h)
    fps = Fraction(v['avg_frame_rate']) if v.get('avg_frame_rate', '0/0') not in ('0/0', '0/1') else Fraction(v['r_frame_rate'])
    au = any(s['codec_type'] == 'audio' for s in j['streams'])
    return dict(ancho=w, alto=h, giro=giro, fps=float(fps), fps_exacto=str(fps), dura=float(v.get('duration') or j['format']['duration']), codec=v['codec_name'],
                pixel=v['pix_fmt'], rango=v.get('color_range'), audio=au, creado=(j['format'].get('tags', {}).get('creation_time') or ''), **leer_perfil(ruta, v))

def nitidez(Y):
    """0 borroso .. 1 nitido. Compara cada zona consigo misma emborronada; cuentan las zonas con mas detalle,
    asi un fondo desenfocado a proposito no castiga el plano."""
    h, w = Y.shape; th, tw = h // 8, w // 12; res = []
    for A in (Y, Y.T):
        c = np.cumsum(np.pad(A, ((0, 0), (5, 4)), mode='edge'), 1, dtype=np.float64); B = (c[:, 9:] - c[:, :-9]) / 9
        D = np.abs(np.diff(A, axis=1)); E = np.abs(np.diff(B, axis=1)); V = np.maximum(D - E[:, :D.shape[1]], 0)
        if A is not Y: D, V = D.T, V.T
        def tiles(Z):
            Z = Z[:th * 8, :tw * 12]; Z = np.pad(Z, ((0, th * 8 - Z.shape[0]), (0, tw * 12 - Z.shape[1]))); return Z.reshape(8, th, 12, tw).mean((1, 3))
        res.append((tiles(D), tiles(V)))
    D = res[0][0] + res[1][0]; V = res[0][1] + res[1][1]; piso = np.percentile(D, 10)
    o = np.argsort(D.ravel())[-14:]; n = float(V.ravel()[o].sum() / (D.ravel()[o].sum() + 1e-6))
    detalle = float(D.ravel()[o].mean()); 
    if detalle < 1.6 * piso or detalle < .6: n *= .5         # sin formas claras: seria medir el ruido
    return n, D

def desplaza(Fa, b, win, paso):
    Fb = np.fft.rfft2((b - b.mean()) * win); R = Fb * np.conj(Fa); R /= np.abs(R) + 1e-3; c = np.fft.irfft2(R * paso, b.shape)
    y, x = np.unravel_index(c.argmax(), c.shape); H, W = c.shape
    def sub(m, o, p): m, o, p = np.log(np.maximum([m, o, p], 1e-9)); d = m - 2 * o + p; return float((m - p) / (2 * d)) if abs(d) > 1e-12 else 0.
    dy = y + sub(c[y - 1, x], c[y, x], c[(y + 1) % H, x]); dx = x + sub(c[y, x - 1], c[y, x], c[y, (x + 1) % W])
    return Fb, (dx - W if dx > W / 2 else dx), (dy - H if dy > H / 2 else dy)

def ventana_voz(x, hz=16000):
    """Voz por segundo (0..1). Aproximado: tono de garganta que cambia y ritmo de silabas. No es reconocimiento."""
    n, p = 640, 320
    if len(x) < hz: return np.zeros(0), np.zeros(0)
    k = (len(x) - n) // p + 1; i = np.arange(k)[:, None] * p + np.arange(n); f = x[i] * np.hanning(n)
    rms = np.sqrt((x[i] ** 2).mean(1)) + 1e-7; db = 20 * np.log10(rms); piso = np.percentile(db, 10)
    S = np.abs(np.fft.rfft(f, 2 * n)) ** 2; ac = np.fft.irfft(S)[:, :n]; ac = ac / (ac[:, :1] + 1e-12) / (1 - np.arange(n) / n * .9)
    r = ac[:, hz // 350:hz // 75]; tono = hz / (r.argmax(1) + hz // 350); q = r.max(1); fr = np.fft.rfftfreq(2 * n, 1 / hz)
    voc = S[:, (fr > 250) & (fr < 3500)].sum(1) / (S[:, fr > 60].sum(1) + 1e-12)
    ok = (q > .5) & (db > max(-50, piso + 6)) & (voc > .25)
    seg = hz // p; out = []
    for a in range(0, k, seg):
        o = ok[a:a + seg]; d = db[a:a + seg]; t = tono[a:a + seg][o]; frac = o.mean()
        var = np.std(np.log2(t)) if len(t) > 4 else 0; mod = np.std(d)
        out.append(frac * min(var / .06, 1) * min(mod / 5, 1) * 2)
    return db, lim(np.array(out))

GIROS = {'izquierda': 'transpose=2,', 'derecha': 'transpose=1,', None: ''}

def parece_acostado(ruta, M):
    """Pista, no certeza: en casi todo plano la luz (cielo, techo, ventanas) viene de arriba. Si viene de un lado, quiza
    se grabo con la camara girada y sin avisarlo en el archivo. Devuelve hacia donde habria que girar, o None."""
    if M['giro'] or M['ancho'] <= M['alto']: return None
    v = []
    for q in (.2, .5, .8):
        b = corre(FF + ['-ss', f"{M['dura'] * q:.3f}", '-i', ruta, '-map', '0:v:0', '-frames:v', '1', '-vf', 'scale=48:48:flags=area:out_range=full,format=gray', '-f', 'rawvideo', '-'])
        if len(b) == 2304:
            m = np.frombuffer(b, np.uint8).reshape(48, 48).astype(float); c = m.std() + 3
            v.append([(m[:16].mean() - m[-16:].mean()) / c, (m[:, -16:].mean() - m[:, :16].mean()) / c])
    if not v: return None
    arriba, der = np.mean(v, 0)
    return None if abs(der) < .9 or abs(der) < 1.8 * abs(arriba) else 'izquierda' if der > 0 else 'derecha'

def analiza(ruta, forzar=False, girar=None):
    """girar: None, 'izquierda', 'derecha' o 'auto'."""
    st = os.stat(ruta); cl = hashlib.sha1(os.path.abspath(ruta).lower().encode()).hexdigest()[:12]
    base = os.path.join(AQUI, 'cache', f'{cl}_{st.st_size}_{int(st.st_mtime)}_v{VERSION}{"_" + girar if girar else ""}')
    if not forzar and os.path.exists(base + '.json') and os.path.exists(base + '.npz'):
        F = json.load(open(base + '.json', encoding='utf-8')); F['_'] = dict(np.load(base + '.npz')); F['de_cache'] = True; return F
    M = metadatos(ruta)
    if not M: return None
    pista = parece_acostado(ruta, M); g = pista if girar == 'auto' else girar
    if g: M['ancho'], M['alto'] = M['alto'], M['ancho']
    M.update(girado=g, parece_acostado=pista)
    F = dict(clip=os.path.basename(ruta), ruta=os.path.abspath(ruta), **M); fps = M['fps']
    esc = AW / max(M['ancho'], M['alto']); w, h = int(M['ancho'] * esc) // 8 * 8, int(M['alto'] * esc) // 8 * 8
    p = tubo(FF + ['-i', ruta, '-map', '0:v:0', '-an', '-sn', '-dn', '-vf', f'{GIROS[g]}scale={w}:{h}:flags=area:out_range=full,format=yuv420p', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    n8 = w * h * 3 // 2; paso = max(1, round(fps / MIN_HZ)); r = 4; mw, mh = w // r, h // r
    win = np.outer(np.hanning(mh), np.hanning(mw)); fy, fx = np.fft.fftfreq(mh)[:, None], np.fft.rfftfreq(mw)[None]; pb = np.exp(-(fx ** 2 + fy ** 2) / (2 * .12 ** 2))
    dx, dy, res, dif = [], [], [], []; tm, ni, ex, col, fir = [], [], [], [], []; Fa = ant = None; i = 0; acum = 0
    slog = M['perfil'] == 's-log3'
    while True:
        b = p.stdout.read(n8)
        if len(b) < n8: break
        a = np.frombuffer(b, np.uint8); Y = a[:w * h].reshape(h, w)
        m = Y.reshape(mh, r, mw, r).astype(np.uint16).sum((1, 3), dtype=np.uint32).astype(np.float32) / (r * r)
        if Fa is None: Fa = np.fft.rfft2((m - m.mean()) * win); dx.append(0); dy.append(0); res.append(0); dif.append(0); R = np.zeros_like(m)
        else:
            Fa, x, y = desplaza(Fa, m, win, pb); d0 = float(np.abs(m - ant).mean())
            R = np.abs(m - np.roll(ant, (round(y), round(x)), (0, 1))); d1 = float(R[8:-8, 8:-8].mean())
            if abs(x) > mw * .2 or abs(y) > mh * .2 or (d1 > d0 * 1.02 and max(abs(x), abs(y)) >= .5): x = y = 0.; d1 = d0; R = np.abs(m - ant)
            dx.append(x / mw); dy.append(y / mw); res.append(d1); dif.append(d0)
        ant = m; acum = acum + R
        if i % paso == 0:
            Yf = Y.astype(np.float32); s, D = nitidez(Yf); U = a[w * h:w * h * 5 // 4].reshape(h // 2, w // 2)[::2, ::2].astype(float) - 128; V = a[w * h * 5 // 4:].reshape(h // 2, w // 2)[::2, ::2].astype(float) - 128
            yn = m / 255.; lin = color.slog3_a_lineal(yn) if slog else color.oetf709_inv(yn)
            q = np.percentile(lin, [10, 50, 90, 98]); ex.append([*q, float((yn > (.90 if slog else .985)).mean()), float((yn < (.105 if slog else .03)).mean())])
            # donde esta lo interesante, de izquierda a derecha: detalle, lo que se mueve y tonos de piel
            sat = np.hypot(U, V); piel = (np.abs(np.arctan2(V, U) - np.radians(123)) < .30) & (sat > (4 if slog else 9)) & (sat < 60)
            f = lambda z: np.array([q.mean() for q in np.array_split(z, 48)])
            col.append(np.stack([np.interp(np.linspace(0, 11, 48), range(12), D.mean(0)), f((acum / paso).mean(0)), f(piel.mean(0))])); acum = 0
            rej = lambda z: np.array([[c.mean() for c in np.array_split(l, 16, 1)] for l in np.array_split(z, 9, 0)])
            fir.append(np.stack([rej(m), 2 * rej(U), 2 * rej(V)])); tm.append(i / fps); ni.append(s)
        i += 1
    p.stdout.close(); p.wait()
    if i < 5: return None
    dx, dy, res, dif = map(np.array, (dx, dy, res, dif)); F['cuadros'] = i; F['dura'] = i / fps
    px, py = np.cumsum(dx), np.cumsum(dy); lx, ly = suave(px, .35 * fps), suave(py, .35 * fps)
    tem = np.sqrt(suave((px - lx) ** 2 + (py - ly) ** 2, .25 * fps)) * 100
    vel = np.hypot(np.gradient(lx), np.gradient(ly)) * fps * 100
    # cambio de escena: salto grande que no explica el movimiento
    md = np.median(res[1:]) + .5; esc = [int(k) for k in np.where((res > 6 * md) & (res > 12))[0]]; esc = [k for j, k in enumerate(esc) if not j or k - esc[j - 1] > fps * .3]
    k = np.minimum((np.array(tm) * fps).astype(int), i - 1); ex = np.array(ex)
    x = sonido(ruta)[:, 0] if M['audio'] else np.zeros(0); db, voz = ventana_voz(x)
    F['_'] = dict(t=np.array(tm), nitidez=np.array(ni), expo=ex, temblor=tem[k], velocidad=vel[k], accion=suave(res, .2 * fps)[k], columnas=np.array(col), firma=np.array(fir), px=px, py=py, escenas=np.array(esc, float) / fps, db=db, voz=voz)
    F.update(nitidez=round(float(np.median(ni)), 3), temblor=round(float(np.median(tem)), 3), movimiento=round(float(np.median(vel)), 2), luz_media=round(float(np.median(ex[:, 1])), 4),
             quemado=round(float(np.median(ex[:, 4])), 3), cambios_de_escena=[round(e, 2) for e in F['_']['escenas'].tolist()], sonido_db=round(float(np.median(db)), 1) if len(db) else None,
             posible_voz=bool(len(voz) and (voz > .4).mean() > .25))
    np.savez_compressed(base + '.npz', **F['_']); json.dump({a: b for a, b in F.items() if a != '_'}, open(base + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return F
