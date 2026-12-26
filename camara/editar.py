"""Recibe una carpeta con clips de camara y entrega un borrador editado. Uso: LEEME.md"""
import argparse, time, re, glob
from comun import *
import analisis, ritmo, elegir, montar, revisa

EXT = ('.mp4', '.mov', '.mxf', '.mts', '.m2ts', '.m4v', '.avi', '.mkv')

def edita(carpeta, formato=None, duracion=None, musica=None, estilo='cine tranquilo', solo=None, girar=None, salidas=None, di=print):
    t0 = time.time(); E = json.load(open(os.path.join(AQUI, 'estilos.json'), encoding='utf-8')); E.pop('_ayuda', None)
    if estilo not in E: raise SystemExit(f'No existe el estilo "{estilo}". Hay: ' + ', '.join(E))
    if musica and not os.path.isfile(musica): raise SystemExit(f'No encuentro la musica: {musica}')
    est = E[estilo]; av = []; rutas = sorted(os.path.join(carpeta, f) for f in os.listdir(carpeta) if f.lower().endswith(EXT))
    if solo: rutas = [r for r in rutas if os.path.splitext(os.path.basename(r))[0].lower() in [s.lower() for s in solo]]
    if not rutas: raise SystemExit('No hay videos en esa carpeta.')
    clips = []
    for i, r in enumerate(rutas):
        di(f'[{i + 1}/{len(rutas)}] Mirando {os.path.basename(r)}...')
        try: F = analisis.analiza(r, girar=girar)
        except Exception as x: F = None; av.append(f'{os.path.basename(r)}: no se pudo leer ({str(x)[:120]})')
        if not F: av.append(f'{os.path.basename(r)}: sin imagen utilizable, no se usa'); continue
        clips.append(F)
        if F['perfil'] == 'desconocido': av.append(f"{F['clip']}: no se sabe que perfil de color uso la camara. No le cambio el color.")
        if F['perfil'] == 'log_sin_soporte': av.append(f"{F['clip']}: {F['evidencia']}. No le cambio el color.")
        if F['perfil'] == 's-log3' and not F['gamut']: av.append(f"{F['clip']}: es S-Log3, pero no dice que gama de color. Convierto solo la luz.")
        if F['parece_acostado'] and not F['girado'] and not girar: av.append(f"{F['clip']}: parece grabado con la camara girada y el archivo no lo dice. Si sale acostado, usa --girar {F['parece_acostado']} (todos) o --girar auto.")
        if F['girado'] and girar == 'auto': av.append(f"{F['clip']}: lo gire a la {F['girado']} por la direccion de la luz. Compruebalo.")
    if not clips: raise SystemExit('No se pudo usar ningun clip. ' + ' '.join(av))
    if not formato: formato = 'vertical' if sum(F['alto'] > F['ancho'] for F in clips) * 2 > len(clips) else 'horizontal'
    W, H = (480, 854) if formato == 'vertical' else (854, 480)
    cnt = {}
    for F in clips: cnt[round(F['fps'], 3)] = cnt.get(round(F['fps'], 3), 0) + F['dura']
    fps = max(cnt, key=cnt.get); fps = fps / 2 if fps > 40 else fps
    fps = next((x for x in (24000 / 1001, 24, 25, 30000 / 1001, 30) if abs(x - fps) < .012), 24)
    mat = sum(F['dura'] for F in clips); dura = duracion or min(30., max(6., mat * .4)); g = None; m_ini = 0.; mus = None
    if musica:
        G = ritmo.golpes(musica); mus = dict(archivo=os.path.basename(musica), bpm=round(G['bpm'], 1), confianza=round(G['confianza'], 2), golpes=len(G['tiempos']))
        if G['dura'] < dura: av.append(f"La musica dura {G['dura']:.1f} s: el video se acorta a eso."); dura = G['dura']
        T, Fz = G['tiempos'], G['fuerza']; ok = np.where(Fz > .3)[0]; m_ini = max(0., float(T[ok[0]]) - .05) if len(ok) and T[ok[0]] > 1.2 and G['dura'] - T[ok[0]] > dura else 0.
        g = (T - m_ini, Fz)
        if G['confianza'] < .12: av.append('La musica no tiene golpes claros: los cortes pueden no sentirse a ritmo.')
    # reparto; si falta material se acorta en vez de repetir
    while True:
        c = ritmo.cortes(dura, est, g); q = [0] + [round(x * fps) for x in c] + [round(dura * fps)]; slots = [(b - a) / fps for a, b in zip(q, q[1:])]
        usa, a2 = elegir.elige(clips, slots, est)
        if len(usa) >= len(slots) or not usa: break
        if len(usa) == 1: nd = min(usa[0]['L'], dura)
        else: nd = q[len(usa)] / fps
        if nd >= dura - 1e-6: nd = dura * .8
        dura = nd
        if dura < .5: break
    if not usa: raise SystemExit('Los clips son demasiado cortos para este estilo. ' + ' '.join(av))
    av += a2; pedido = duracion or 0
    if pedido and dura < pedido - .1: av.append(f'Pediste {pedido:g} s, pero solo hay material bueno y sin repetir para {dura:.1f} s.')
    pl = elegir.ordena(usa, slots, est)[:len(slots)]; t = 0
    for i, (v, a, b) in enumerate(zip(pl, q, q[1:])):
        if v['d'] < (b - a) / fps - 1.5 / fps: av.append(f"plano {i + 1}: a {v['F']['clip']} le falta metraje; el ultimo cuadro se sostiene")
        v.update(c0=a, c1=b, t=a / fps, d=(b - a) / fps)
    sal = salidas or os.path.join(AQUI, 'salidas'); os.makedirs(sal, exist_ok=True)
    lim_ = lambda s: re.sub(r'[^\w-]+', '_', s).strip('_'); base = f"{lim_(os.path.basename(os.path.abspath(carpeta)))}_{lim_(estilo)}_480_v"
    n = 1 + max([int(m.group(1)) for f in os.listdir(sal) if (m := re.match(re.escape(base) + r'(\d+)\.', f))], default=0); out = os.path.join(sal, f'{base}{n}.mp4')
    di(f'Montando {len(pl)} planos, {q[-1] / fps:.1f} s...'); montar.monta(pl, est, W, H, fps, out, musica, m_ini)
    di('Revisando...'); R = revisa.revisa(out, pl, est, q[-1] / fps, fps, W, H, g[0] if g else None)
    usados = {v['F']['clip'] for v in pl}
    J = dict(video=os.path.basename(out), carpeta=os.path.abspath(carpeta), estilo=estilo, formato=formato, fps=round(fps, 3), duracion=round(q[-1] / fps, 2), musica=mus, aprobado=R['aprobado'], fallas=R['fallas'], avisos=av + R['avisos'], medidas=R['medidas'],
             cortes=[dict(plano=i + 1, en_video=[round(v['c0'] / fps, 2), round(v['c1'] / fps, 2)], clip=v['F']['clip'], del_clip=[round(v['ini'], 2), round(v['ini'] + v['d'], 2)], por_que=elegir.porque(v), notas={k: round(x, 2) for k, x in v['notas'].items()},
                          luz_pasos=v['ev'], centro_encuadre=v['cx'], estabilizado=v['estabilizado'], acercamiento=v['acercamiento'], transicion=v['transicion'], nitidez_final=v['nitidez_final']) for i, v in enumerate(pl)],
             no_usados=[dict(clip=F['clip'], motivo=', '.join(F.get('_malo', [])) or 'habia momentos mejores') for F in clips if F['clip'] not in usados],
             clips=[{k: F[k] for k in ('clip', 'ancho', 'alto', 'fps', 'dura', 'perfil', 'gamut', 'evidencia', 'camara', 'rango', 'girado', 'nitidez', 'temblor', 'movimiento', 'quemado', 'cambios_de_escena', 'sonido_db', 'posible_voz')} for F in clips], tardo_segundos=round(time.time() - t0))
    json.dump(J, open(out[:-4] + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=float)
    di(('Listo: ' if R['aprobado'] else 'Terminado CON FALLAS: ') + out)
    for x in R['fallas']: di('  FALLA: ' + x)
    for x in J['avisos']: di('  Aviso: ' + x)
    return J, out

if __name__ == '__main__':
    p = argparse.ArgumentParser(description='Edita solo una carpeta de clips de camara.')
    p.add_argument('carpeta'); p.add_argument('--formato', choices=['vertical', 'horizontal']); p.add_argument('--duracion', type=float); p.add_argument('--musica')
    p.add_argument('--estilo', default='cine tranquilo'); p.add_argument('--clips', help='solo estos, separados por coma: C0001,C0004'); p.add_argument('--girar', choices=['izquierda', 'derecha', 'auto'])
    a = p.parse_args(); 
    if not os.path.isdir(a.carpeta): raise SystemExit('No encuentro esa carpeta.')
    if a.duracion is not None and a.duracion < 1: raise SystemExit('La duracion debe ser de 1 segundo o mas.')
    J, _ = edita(a.carpeta, a.formato, a.duracion, a.musica, a.estilo, a.clips.split(',') if a.clips else None, a.girar); sys.exit(0 if J['aprobado'] else 2)
