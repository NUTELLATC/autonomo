"""Pruebas con clips inventados (nada de clientes). Crea todo en pruebas/ y dice que paso y que no."""
import hashlib, shutil, wave
from comun import *
import color, analisis, ritmo, editar, montar, revisa

P = os.path.join(AQUI, 'pruebas'); C = os.path.join(P, 'clips'); S = os.path.join(P, 'salidas'); W, H, FPS, SEG = 1280, 720, 24, 6; ok = []
def comprueba(n, b, d=''): ok.append(bool(b)); print(('BIEN  ' if b else 'MAL   ') + n + (f'  ({d})' if d else ''), flush=True)

def escena(sem, w=1700, h=960):
    """Paisaje inventado en luz lineal: cielo, suelo con textura, casas y esferas."""
    r = np.random.default_rng(sem); im = np.zeros((h, w, 3), np.float32); y, x = np.mgrid[0:h, 0:w].astype(np.float32); hz = int(h * r.uniform(.4, .6))
    im[:] = np.array(r.uniform(.25, .5, 3) * [.8, 1, 1.5], np.float32) * (1.2 - y / h)[..., None]
    n = sum(np.kron(r.random((h // k + 1, w // k + 1)), np.ones((k, k)))[:h, :w] / (1 + i) for i, k in enumerate((3, 8, 24, 80))); n /= n.max()
    im[hz:] = (r.uniform(.05, .22, 3)[None, None] * (.3 + 1.4 * n[hz:, :, None]))
    for _ in range(14):
        a, b, u, v = int(r.integers(0, w - 150)), int(hz - r.integers(40, 260)), int(r.integers(60, 200)), int(r.integers(120, 420)); c = r.uniform(.04, .6, 3); im[b:b + v, a:a + u] = c * (.6 + .4 * n[b:b + v, a:a + u, None])
        im[b + 12:b + v:34, a + 8:a + u - 8] *= .3; im[b:b + v, a + 10:a + u:26] *= .4
    for _ in range(5):
        a, b, q = r.integers(100, w - 100), r.integers(hz, h - 60), r.integers(30, 90); m = (x - a) ** 2 + (y - b) ** 2 < q * q; im[m] = (r.uniform(.1, .8, 3) * np.clip(1 - np.hypot(x - a + q / 3, y - b + q / 3) / (1.6 * q), .05, 1)[..., None])[m]
    return im

def clip(nombre, sem, mov=(20, 0), borra=0, luz=1., temblor=0., slog=False, etiqueta=True, corte=None, rango='pc', seg=SEG):
    out = os.path.join(C, nombre + '.mp4')
    if os.path.exists(out): return out
    e = [escena(sem)] + ([escena(corte)] if corte else []); r = np.random.default_rng(sem); n = int(seg * FPS); t = np.arange(n) / FPS
    if slog: M = np.linalg.inv(color.matriz('s-gamut3-cine')); e = [color.lineal_a_slog3(q @ M.T * luz).astype(np.float32) for q in e]
    else: e = [np.clip(color.hombro(color.oetf709(q * luz)), 0, 1).astype(np.float32) for q in e]
    px = 200 + mov[0] * t + temblor * (np.sin(t * 37) + .7 * np.sin(t * 23 + 1)); py = 110 + mov[1] * t + temblor * .7 * np.sin(t * 31 + 2)
    au = os.path.join(C, nombre + '.wav'); escribe_wav(au, .02 * r.standard_normal(int(seg * 48000)))
    tag = ['-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709'] if etiqueta and not slog else []
    vf = (f'gblur=sigma={borra},' if borra else '') + f'noise=alls=2:allf=t,scale=out_color_matrix=bt709:out_range={rango},format=' + ('yuv420p10le' if slog else 'yuv420p')
    p = tubo(FF + ['-f', 'rawvideo', '-pix_fmt', 'rgb48le', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', au, '-vf', vf, '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '14', '-threads', HILOS, '-color_range', rango, *tag, '-c:a', 'pcm_s16le' if 0 else 'aac', '-n', out], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write((montar.muestra(e[1 if corte and i >= n // 2 else 0][int(py[i]):int(py[i]) + H + 2, int(px[i]):int(px[i]) + W + 2], px[i] % 1 - .5, py[i] % 1 - .5, (W + 2) / W, W, H) * 65535 + .5).clip(0, 65535).astype('<u2').tobytes())
    p.stdin.close(); p.wait(); os.remove(au)
    if slog: open(os.path.join(C, nombre + 'M01.XML'), 'w').write('<Item name="CaptureGammaEquation" value="s-log3-cine"/>\n<Item name="CaptureColorPrimaries" value="s-gamut3-cine"/>\n')
    return out

def escribe_wav(f, x, hz=48000):
    with wave.open(f, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(hz); w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())

def musica(nombre, bpm, ini, seg=24):
    f = os.path.join(P, nombre + '.wav'); hz = 48000; x = np.zeros(int(seg * hz)); T = np.arange(ini, seg - .3, 60 / bpm); q = np.arange(int(.25 * hz)) / hz; r = np.random.default_rng(1)
    for i, t in enumerate(T):
        a = int(t * hz); x[a:a + len(q)] += (.7 if i % 4 == 0 else .45) * np.sin(2 * np.pi * (55 * q + 6 * (1 - np.exp(-q * 30)))) * np.exp(-q * 14)
        b = int((t + 30 / bpm) * hz); z = q[:3000]; x[b:b + 3000] += .12 * r.standard_normal(len(x[b:b + 3000])) * np.exp(-z * 90)[:len(x[b:b + 3000])]
    k = np.arange(len(x)) / hz; x += .04 * sum(np.sin(2 * np.pi * h * k) for h in (220, 277.2, 329.6)); escribe_wav(f, x); return f, T

def huella(d): return {f: hashlib.sha1(open(os.path.join(d, f), 'rb').read()).hexdigest() + str(os.stat(os.path.join(d, f)).st_mtime) for f in sorted(os.listdir(d))}

if __name__ == '__main__':
    os.makedirs(C, exist_ok=True); shutil.rmtree(S, ignore_errors=True)
    print('--- Color'); g = float(color.slog3_a_lineal(420 / 1023)); comprueba('codigo 420/1023 = 18 % de luz', abs(g - .18) < 1e-9, f'{g:.6f}')
    comprueba('codigo 95/1023 = negro, 598/1023 = blanco 90 %', abs(color.slog3_a_lineal(95 / 1023)) < 1e-9 and abs(color.slog3_a_lineal(598 / 1023) - .9) < .01, f'{float(color.slog3_a_lineal(598 / 1023)):.4f}')
    v = np.linspace(0, 1, 1024); comprueba('ida y vuelta de la curva', np.abs(color.lineal_a_slog3(color.slog3_a_lineal(v)) - v).max() < 1e-6)
    M = color.matriz('s-gamut3-cine'); R = np.array([[1.6269474, -.5401385, -.0868090], [-.1785155, 1.4179409, -.2394254], [-.0444361, -.1959199, 1.2403560]]); comprueba('matriz S-Gamut3.Cine a 709 contra valores conocidos', np.abs(M - R).max() < 5e-4, f'diferencia maxima {np.abs(M - R).max():.1e}')
    neu = dict(contraste=0, saturacion=0, calidez=0); fila = np.array([.0, .02, .18, .5, .9, 4.]); esp = np.round(color.aplica(color.lineal_a_slog3(fila)[:, None] * np.ones(3), 's-log3', 's-gamut3-cine') * 255)[:, 0]
    for rango in ('pc', 'tv'):                                          # por el mismo camino que un clip de verdad
        im = np.repeat(np.repeat(color.lineal_a_slog3(fila), 80)[None], 270, 0)[..., None] * np.ones(3); f = os.path.join(P, f'grises_{rango}.mp4'); cube = 'grises.cube'; color.escribe_cube(os.path.join(P, cube), perfil='s-log3', gamut='s-gamut3-cine', ev=0, estilo=neu)
        corre(FF + ['-f', 'rawvideo', '-pix_fmt', 'rgb48le', '-s', '480x270', '-r', '24', '-i', '-', '-vf', f'scale=out_color_matrix=bt709:out_range={rango},format=yuv420p10le', '-c:v', 'libx264', '-qp', '1', '-color_range', rango, '-colorspace', 'bt709', '-y', f], (im * 65535 + .5).astype('<u2').tobytes())
        y = np.frombuffer(corre(FF + ['-i', f, '-vf', 'format=gray10le', '-f', 'rawvideo', '-']), '<u2').reshape(270, 480); r = subprocess.run(FF + ['-i', f, '-vf', f'format=gbrp12le,lut3d=file={cube}:interp=tetrahedral,format=rgb24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, cwd=P).stdout
        z = np.frombuffer(r, np.uint8).reshape(270, 480, 3)[135, 40::80].astype(int); comprueba(f'grises S-Log3 por ffmpeg, rango {rango}', np.abs(z - esp[:, None]).max() <= 2, f'gris medio sale {z[2].tolist()} y se espera {int(esp[2])}; todos {z[:, 1].tolist()} / {esp.astype(int).tolist()}')
    print('--- Golpes')
    for n, b, i in (('m120', 120, .35), ('m97', 97, .8), ('m140', 140, .1)):
        f, T = musica(n, b, i); G = ritmo.golpes(f); d = np.array([np.abs(G['tiempos'] - t).min() for t in T[1:-1]]) * 1000; sob = np.array([np.abs(T - t).min() for t in G['tiempos'] if T[0] - .1 < t < T[-1] + .1]) * 1000; comprueba(f'musica de {b} golpes por minuto', d.max() < 25 and sob.max() < 25, f"mide {G['bpm']:.1f}; error medio {d.mean():.0f} ms, maximo {d.max():.0f}; golpes de mas: {(sob > 25).sum()}")
    print('--- Clips')
    clip('01_nitido', 1); clip('02_borroso', 2, borra=7); clip('03_oscuro', 3, luz=.012); clip('04_temblor', 4, temblor=22); clip('05_slog3', 5, slog=True); clip('06_nitido_b', 6, mov=(45, 4)); clip('07_sin_perfil', 7, etiqueta=False, rango='tv'); clip('08_dos_escenas', 8, corte=9); antes = huella(C)
    F = {f[:2]: analisis.analiza(os.path.join(C, f), forzar=True) for f in sorted(os.listdir(C)) if f.endswith('.mp4')}
    for f in F.values(): print(f"      {f['clip']}: {f['perfil']}, nitidez {f['nitidez']}, temblor {f['temblor']}, luz {f['luz_media']}, movimiento {f['movimiento']}, escenas {f['cambios_de_escena']}")
    comprueba('borroso mide menos nitido', F['02']['nitidez'] < .6 * F['01']['nitidez']); comprueba('temblor se detecta', F['04']['temblor'] > 4 * F['01']['temblor']); comprueba('perfiles', [F[k]['perfil'] for k in ('01', '05', '07')] == ['normal', 's-log3', 'desconocido'])
    comprueba('velocidad de camara', abs(F['01']['movimiento'] - 20 / W * 100) < .12, f"{F['01']['movimiento']} y es {20 / W * 100:.2f} % por segundo"); comprueba('cambio de escena en 3.0 s', len(F['08']['cambios_de_escena']) == 1 and abs(F['08']['cambios_de_escena'][0] - 3) < .06); comprueba('sin cambios de escena falsos', all(not F[k]['cambios_de_escena'] for k in F if k != '08'))
    A = os.path.join(P, 'acostado'); os.makedirs(A, exist_ok=True); ac = os.path.join(A, 'girado.mp4')
    if not os.path.exists(ac): corre(FF + ['-i', os.path.join(C, '01_nitido.mp4'), '-vf', 'transpose=1,scale=1280:720,setsar=1', '-c:v', 'libx264', '-preset', 'ultrafast', '-threads', HILOS, '-color_trc', 'bt709', '-c:a', 'copy', ac])
    q = analisis.analiza(ac, girar='auto'); comprueba('clip grabado de lado: lo nota y lo endereza', q['girado'] == 'izquierda' and q['alto'] > q['ancho']); comprueba('no marca como acostado ningun clip derecho', not any(f['parece_acostado'] for f in F.values()))
    comprueba('segunda vez usa la ficha guardada', analisis.analiza(F['01']['ruta']).get('de_cache'))
    print('--- Edicion completa'); mu, T = musica('m120', 120, .35)
    for est, fm, m in (('energetico', 'horizontal', mu), ('cine tranquilo', 'vertical', mu), ('documental', 'horizontal', None)):
        J, o = editar.edita(C, fm, 10, m, est, salidas=S, di=lambda *_: 0); u = [c['clip'][:2] for c in J['cortes']]; print(f"      {est} {fm}: planos {u}, dura {J['duracion']}, cortes en {[c['en_video'][0] for c in J['cortes']][1:]}")
        comprueba(f'{est}: aprobado', J['aprobado'], '; '.join(J['fallas']) or 'sin fallas'); comprueba(f'{est}: no usa borroso, oscuro ni temblor', not {'02', '03', '04'} & set(u), str([(n['clip'][:2], n['motivo']) for n in J['no_usados']]))
        comprueba(f'{est}: no repite el mismo trozo', all(a['clip'] != b['clip'] or a['del_clip'][1] <= b['del_clip'][0] or b['del_clip'][1] <= a['del_clip'][0] for i, a in enumerate(J['cortes']) for b in J['cortes'][:i]))
        if m:
            b = np.frombuffer(corre(FF + ['-i', o, '-vf', 'scale=96:96,format=gray', '-f', 'rawvideo', '-']), np.uint8).reshape(-1, 96, 96).astype(float); d = np.abs(np.diff(b, axis=0)).mean((1, 2)); real = [i + 1 for i in range(len(d)) if d[i] > 8 and d[i] == d[max(0, i - 3):i + 4].max()]
            x = editar.json.load(open(os.path.join(AQUI, 'estilos.json'), encoding='utf-8'))[est]; real = [k for k in real if x['entrada_segundos'] * FPS + 1 < k < len(b) - x['salida_segundos'] * FPS - 1]   # aclarar y oscurecer no son cortes
            e = [np.abs(T - k / J['fps']).min() * 1000 for k in real]; comprueba(f'{est}: los cortes vistos en la imagen son los del plan y caen en los golpes', real == [round(c['en_video'][0] * J['fps']) for c in J['cortes']][1:] and max(e) < 45, f'{len(real)} cortes vistos, error medio {np.mean(e):.0f} ms, maximo {max(e):.0f}')
    J2, o2 = editar.edita(C, 'horizontal', 10, None, 'documental', salidas=S, di=lambda *_: 0); comprueba('segunda vuelta guarda v2', o2.endswith('_v2.mp4'))
    # estabilizado: el mismo clip movido, medido antes y despues
    J, o = editar.edita(C, 'horizontal', 4, None, 'cine tranquilo', solo=['04_temblor'], salidas=S, di=lambda *_: 0); q = analisis.analiza(o); comprueba('el estabilizado baja el temblor', q['temblor'] < .5 * F['04']['temblor'], f"de {F['04']['temblor']} a {q['temblor']}; " + '; '.join(J['avisos'])[:110])
    comprueba('los originales no cambiaron', huella(C) == antes)
    print(f'\n{sum(ok)} de {len(ok)} pruebas bien'); sys.exit(0 if all(ok) else 1)
