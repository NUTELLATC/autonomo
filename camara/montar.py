"""Dibuja el borrador: color, encuadre, estabilizado, acercamiento, fundidos y sonido."""
import tempfile, wave
from comun import *
from analisis import GIROS
import color

def luz(v, perfil):
    """Pasos de luz para acercar el plano a una exposicion normal. Solo a medias: la noche sigue siendo noche."""
    a = v['F']['_']; i = (a['t'] >= v['ini'] - .2) & (a['t'] <= v['ini'] + v['d']); e = np.median(a['expo'][i], 0)
    p = .5 * (np.log2(.14 / max(e[1], 1e-3)) + np.log2(.62 / max(e[2], 1e-3))) * .55
    return float(np.clip(p, -1.6, 1.1) if perfil == 's-log3' else np.clip(p, -.4, .5) if perfil == 'normal' else 0)

def encuadre(v, razon):
    """Centro horizontal (0..1) del recorte: donde hay detalle nitido, movimiento y tonos de piel."""
    F = v['F']; a = F['_']; w = min(1., razon * F['alto'] / F['ancho'])
    if w > .97: return .5
    i = (a['t'] >= v['ini'] - .2) & (a['t'] <= v['ini'] + v['d']); c = a['columnas'][i].mean(0); n = lambda x: (x - x.min()) / (np.ptp(x) + 1e-6)
    s = n(c[0]) + .8 * n(c[1]) * (np.ptp(c[1]) > .5) + 1.4 * n(c[2]) * (c[2].max() > .04); x = (np.arange(48) + .5) / 48
    k = np.linspace(w / 2, 1 - w / 2, 41); return float(max(k, key=lambda q: (s * np.maximum(1 - ((x - q) / (w / 2)) ** 2, 0)).sum() / (w * 32) - .12 * abs(q - .5)))

def muestra(img, sx, sy, z, W, H):
    """Recorte con posicion y zoom fraccionarios (bilineal)."""
    h, w = img.shape[:2]; vw = min(w / z, h / z * W / H); vh = vw * H / W
    x0 = np.clip((w - vw) / 2 + sx, 0, w - vw); y0 = np.clip((h - vh) / 2 + sy, 0, h - vh)
    xs = np.clip(x0 + (np.arange(W) + .5) * vw / W - .5, 0, w - 1.001); ys = np.clip(y0 + (np.arange(H) + .5) * vh / H - .5, 0, h - 1.001)
    i, j = ys.astype(int), xs.astype(int); fy, fx = (ys - i).astype(np.float32)[:, None, None], (xs - j).astype(np.float32)[None, :, None]
    f = img.astype(np.float32); r = f[i] * (1 - fy) + f[i + 1] * fy; return r[:, j] * (1 - fx) + r[:, j + 1] * fx

class Plano:
    """Lee un trozo de clip y lo entrega cuadro a cuadro, ya con color, estable y encuadrado."""
    def __init__(s, v, est, W, H, fps, n0, n, tmp, idx):
        F = v['F']; s.v, s.W, s.H, s.n = v, W, H, n; sf = F['fps']; perfil = F['perfil']; ini = v['ini'] + n0 / fps
        s.k0 = max(0, round(ini * sf)); v['ev'] = round(luz(v, perfil), 2); v['cx'] = round(encuadre(v, W / H), 3)
        cube = f'lut{idx}.cube'; color.escribe_cube(os.path.join(tmp, cube), perfil=perfil, gamut=F['gamut'], ev=v['ev'], estilo=est)
        m = 1.14; razon = F['ancho'] / F['alto']; hh = max(H * m, W * m / razon); ww = hh * razon; hh, ww = int(hh) // 2 * 2, int(ww) // 2 * 2
        s.w, s.h = min(ww, int(W * m) // 2 * 2), min(hh, int(H * m) // 2 * 2); x = int(np.clip(v['cx'] * ww - s.w / 2, 0, ww - s.w)); y = (hh - s.h) // 2
        vf = f'{GIROS[F["girado"]]}scale={ww}:{hh}:flags=area+accurate_rnd,crop={s.w}:{s.h}:{x}:{y},format=gbrp12le,lut3d=file={cube}:interp=tetrahedral,fps={fps},format=rgb24'
        s.p = tubo(FF + ['-ss', f'{max(0, (s.k0 - .4) / sf):.5f}', '-i', F['ruta'], '-map', '0:v:0', '-an', '-vf', vf, '-frames:v', str(n + 2), '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, cwd=tmp)
        k = np.clip(np.round(s.k0 + np.arange(n) * sf / fps).astype(int), 0, F['cuadros'] - 1); a = F['_']
        cx, cy = (suave(a[q], .6 * sf)[k] - a[q][k] for q in ('px', 'py')); tope = .05
        s.cx, s.cy = np.clip(cx, -tope, tope) * ww, np.clip(cy, -tope, tope) * ww
        s.base = 1 + 2 * max(np.abs(s.cx).max() / s.w, np.abs(s.cy).max() / s.h); quieto = float(np.median(a['velocidad'][(a['t'] >= v['ini']) & (a['t'] <= v['ini'] + v['d'])])) < 6
        s.emp = est.get('empuje', 0) if quieto else 0; s.i = 0; s.ult = None; v['estabilizado'] = bool(s.base > 1.01); v['acercamiento'] = s.emp > 0
    def cuadro(s):
        b = s.p.stdout.read(s.w * s.h * 3)
        if len(b) == s.w * s.h * 3: s.ult = np.frombuffer(b, np.uint8).reshape(s.h, s.w, 3)
        if s.ult is None: raise RuntimeError('No se pudo leer ' + s.v['F']['clip'])
        i = min(s.i, s.n - 1); q = i / max(s.n - 1, 1); s.i += 1
        return muestra(s.ult, -s.cx[i], -s.cy[i], s.base * (1 + s.emp * q), s.W, s.H)
    def cierra(s): s.p.stdout.read(); s.p.stdout.close(); s.p.wait()

def curva(n): return np.sin(np.linspace(0, np.pi / 2, n))

def mezcla(planos, est, total, fps, musica, m_ini, hz=48000):
    """Sonido: ambiente de cada clip con entradas suaves, musica encima, y sin pasar de -1 dB."""
    N = int(round(total * hz)); amb = np.zeros((N, 2)); x = int(.04 * hz); g_m = 10 ** (est['ambiente_con_musica_db'] / 20) if musica else 1.
    for v in planos:
        F = v['F']
        if not F['audio']: continue
        pre = min(.04, v['ini']); s = sonido(F['ruta'], hz, 2, v['ini'] - pre, v['d'] + pre + .04).astype(float)
        if len(s) < 4 * x: continue
        s -= s.mean(0); r = np.sqrt((s ** 2).mean()) + 1e-6; s *= min(10 ** (-23 / 20) / r, 10 ** (9 / 20))       # iguala clips, sin inflar el ruido
        s[:x] *= curva(x)[:, None]; s[-x:] *= curva(x)[::-1, None]; a = int(round((v['t'] - pre) * hz)); c = max(0, -a); s = s[c:]; a = max(a, 0); s = s[:N - a]; amb[a:a + len(s)] += s
    y = amb * g_m
    if musica:
        m = sonido(musica, hz, 2, m_ini or None, total).astype(float)[:N]; m *= 10 ** (-15 / 20) / (np.sqrt((m ** 2).mean()) + 1e-6)
        if est.get('prefiere_voz'):                                                                         # la musica baja cuando hay voz
            d = np.ones(N)
            for v in planos:
                z = v['F']['_']['voz']
                for k in range(int(v['ini']), int(v['ini'] + v['d']) + 1):
                    if k < len(z) and z[k] > .4: a = v['t'] + k - v['ini']; d[max(0, int(a * hz)):max(0, int((a + 1) * hz))] = .3
            d = np.interp(np.arange(N), np.arange(0, N, 480), suave(d[::480], 12)); m *= d[:len(m), None]
        y[:len(m)] += m
    f = int(max(est['salida_segundos'], .05) * hz); y[-f:] *= np.cos(np.linspace(0, np.pi / 2, f))[:, None]; f = int(max(est['entrada_segundos'] * .6, .005) * hz); y[:f] *= np.linspace(0, 1, f)[:, None]
    T = 10 ** (-1.5 / 20); k = T * .7; a = np.abs(y); return np.where(a > k, np.sign(y) * (k + (T - k) * np.tanh((a - k) / (T - k))), y)

def monta(planos, est, W, H, fps, salida, musica=None, m_ini=0.):
    """planos: con ini, d (segundos), t (inicio en el video), c0 y c1 (cuadros)."""
    total = planos[-1]['c1'] / fps
    with tempfile.TemporaryDirectory(prefix='camara_') as tmp:
        y = mezcla(planos, est, total, fps, musica, m_ini); wav = os.path.join(tmp, 'mezcla.wav')
        with wave.open(wav, 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(48000); f.writeframes((lim(y, -1, 1) * 32767).astype('<i2').tobytes())
        medio = int(round(est['fundido_segundos'] * fps / 2)); fun = []
        for i, v in enumerate(planos[:-1]):                                    # fundido solo si a los dos clips les sobra metraje
            q = planos[i + 1]; si = medio and est['fundido_cada'] and (i + 1) % est['fundido_cada'] == 0 and v['ini'] + v['d'] + medio / fps < v['F']['dura'] - .05 and q['ini'] - medio / fps > 0
            fun.append(medio if si else 0); v['transicion'] = 'fundido' if si else 'corte'
        planos[-1]['transicion'] = 'fin'; fun = [0] + fun + [0]
        enc = tubo(FF + ['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', fps_txt(fps), '-i', '-', '-i', wav, '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
                         '-threads', HILOS, '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', '-n', salida], stdin=subprocess.PIPE)
        ne, ns = int(est['entrada_segundos'] * fps), int(est['salida_segundos'] * fps); NT = planos[-1]['c1']; ant = None
        for i, v in enumerate(planos):
            a, b = fun[i], fun[i + 1]; n = v['c1'] - v['c0'] + a + b; p = Plano(v, est, W, H, fps_txt2(fps), -a, n, tmp, i); cola = []
            for j in range(n):
                g = v['c0'] - a + j; im = p.cuadro()
                if a and j < 2 * a: q = (j + 1) / (2 * a + 1); im = ant[j] * (1 - q) + im * q
                if b and j >= n - 2 * b: cola.append(im); continue             # se mezcla con el plano siguiente
                k = 1.
                if ne and g < ne: k = (g + 1) / (ne + 1)
                if ns and g >= NT - ns: k = min(k, (NT - g) / (ns + 1))
                enc.stdin.write(lim(im * k + .5, 0, 255).astype(np.uint8).tobytes())
            p.cierra(); ant = cola
        enc.stdin.close()
        if enc.wait(): raise RuntimeError('ffmpeg no pudo guardar el video')

def fps_txt(f): return '24000/1001' if abs(f - 23.976) < .01 else '30000/1001' if abs(f - 29.97) < .01 else f'{f:g}'
class fps_txt2(float):
    def __format__(s, _): return fps_txt(float(s))
