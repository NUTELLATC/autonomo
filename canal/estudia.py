"""Estudia como les va a los videos del canal y saca reglas para los proximos.
  python -X utf8 canal/estudia.py              lee YouTube, compara y escribe las reglas
  python -X utf8 canal/estudia.py --callado    lo mismo sin hablar (lo usa autonomo.py cada 12 horas)
  python -X utf8 canal/estudia.py --sin-leer   rehace las reglas con los ultimos numeros guardados, sin YouTube

Escribe en canal/privado/ (nunca se sube):
  numeros_AAAA-MM-DD.json  todo lo que leyo ese dia (asi se ve si mejora con el tiempo)
  reglas.json              las reglas. Cada una tiene "usar": pon false para apagarla y el estudio la respeta
  INFORME.md               lo que encontro, en palabras sencillas

Las reglas no tocan los videos: se le dan al director (proponer.py), que decide como usarlas en cada plano.
Lo que depende del guion (cuanto dura el video) solo sale en el informe, porque la voz ya viene grabada.
Nunca publica, no gasta y solo lee el canal."""
import glob, json, os, statistics, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import youtube

P = youtube.PRIVADO
REGLAS = os.path.join(P, 'reglas.json')
INFORME = os.path.join(P, 'INFORME.md')
POCOS = 3        # con menos videos con datos no se saca ninguna regla
CORTO = 60       # hasta 60 s cuenta como Short
habla = (lambda *x: None) if '--callado' in sys.argv else (lambda *x: print(time.strftime('%H:%M'), *x, flush=True))


def guarda(f, v):
    os.makedirs(P, exist_ok=True)
    open(f + '.tmp', 'w', encoding='utf-8').write(v); os.replace(f + '.tmp', f)


def en(curva, parte):
    """Cuanta gente sigue mirando en esa parte del video (0..1), interpolando la curva"""
    if not curva: return None
    for (a, x, _), (b, y, _) in zip(curva, curva[1:]):
        if a <= parte <= b: return x + (y - x) * (parte - a) / ((b - a) or 1)
    return curva[0][1] if parte < curva[0][0] else curva[-1][1]


def lee():
    c = youtube.canal(); habla(f"Leyendo el canal {c['nombre']}...")
    V = [v for v in youtube.videos(c) if 0 < v['segundos'] <= CORTO]
    S = youtube.por_video([v['id'] for v in V])
    for v in V:
        s = S.get(v['id'], {})
        v['studio'] = s
        try: v['curva'] = youtube.retencion(v['id']) if s.get('views') else []
        except RuntimeError as e: v['curva'] = []; v['sin_curva'] = str(e)[:200]
    N = {'fecha': time.strftime('%Y-%m-%d %H:%M'), 'canal': c['nombre'], 'videos': V}
    guarda(os.path.join(P, 'numeros_' + time.strftime('%Y-%m-%d') + '.json'), json.dumps(N, ensure_ascii=False, indent=1))
    return N


def mide(v):
    """De los numeros crudos, lo que importa para dirigir: arranque, mitad y final"""
    s, d, c = v['studio'], v['segundos'], v['curva']
    m = {'id': v['id'], 'titulo': v['titulo'], 'segundos': d, 'vistas': int(s.get('views') or v['vistas']),
         'visto_promedio': s.get('averageViewPercentage'), 'segundos_vistos': s.get('averageViewDuration')}
    if s.get('engagedViews') is not None and s.get('views'):
        m['se_quedan'] = round(100 * s['engagedViews'] / s['views'])          # lo que Studio llama "se quedaron a ver"
    if c:
        ini = max(1.0, c[0][1])                                              # 1.0 = todos los que lo vieron
        m['tras_2s'] = round(100 * en(c, min(2 / d, 1)) / ini)                # de cada 100 que empiezan, cuantos siguen a los 2 s
        m['mitad'] = round(100 * en(c, .5) / ini)
        m['final'] = round(100 * en(c, .97) / ini)
        m['repiten'] = c[-1][1] > 1 or any(x > 1.05 for _, x, _ in c[3:])     # en Shorts, mas de 1 = lo vuelven a ver
        # la caida mas grande despues del arranque: el segundo donde mas gente se va
        pasos = [(round(b * d, 1), (x - y) / ini) for (a, x, _), (b, y, _) in zip(c, c[1:]) if a * d >= 3]
        if pasos:
            seg, cae = max(pasos, key=lambda p: p[1])
            if cae > .04: m['caida_en'] = seg; m['caida'] = round(100 * cae)
    return m


def compara(M):
    """Mejores contra peores, y de ahi las reglas"""
    con = [m for m in M if m.get('visto_promedio') is not None]
    R, nota = [], []
    if len(con) < POCOS:
        return R, [f'Solo hay {len(con)} videos con numeros de Studio. Hacen falta al menos {POCOS} para sacar reglas.']
    con.sort(key=lambda m: m['visto_promedio'], reverse=True)
    mitad = max(1, len(con) // 2); top, bajo = con[:mitad], con[-mitad:]
    prom = lambda L, k: round(statistics.mean([m[k] for m in L if m.get(k) is not None])) if any(m.get(k) is not None for m in L) else None
    mejor = con[0]

    # 1. el arranque
    quedan = prom(con, 'se_quedan'); a2 = prom(con, 'tras_2s')
    if (quedan is not None and quedan < 70) or (a2 is not None and a2 < 75):
        dato = '; '.join(x for x in [f'solo {quedan} de cada 100 no deslizan enseguida' if quedan is not None else '', f'a los 2 segundos siguen {a2} de cada 100' if a2 is not None else ''] if x)
        R.append({'id': 'arranque', 'cuando': 'inicio',
                  'texto': 'El primer plano tiene que enganchar en los primeros 2 segundos: encuadre "cara" del personaje que trae el misterio, con "acento" en la palabra 0 para que la camara entre cerca enseguida. Nada de plano general, presentacion, titulo ni logo antes.',
                  'por_que': f'En tu canal {dato}. Ahi es donde mas gente se pierde.'})

    # 2. la mitad: donde se va la gente
    caidas = [m for m in con if m.get('caida_en') is not None]
    if caidas:
        peor = max(caidas, key=lambda m: m['caida'])
        R.append({'id': 'sin_baches', 'cuando': 'todo',
                  'texto': 'Que no pasen mas de 3 segundos sin algo nuevo: cambio de plano, un gesto fuerte o un salto de camara en la palabra clave. Donde la voz da un dato nuevo, el plano lo muestra.',
                  'por_que': f'En "{peor["titulo"]}" se fueron {peor["caida"]} de cada 100 cerca del segundo {round(peor["caida_en"])}.'})

    # 3. el final
    fin_top, fin_bajo = prom(top, 'final'), prom(bajo, 'final')
    if fin_top is not None and (fin_top < 60 or (fin_bajo is not None and fin_top - fin_bajo > 8)):
        R.append({'id': 'final', 'cuando': 'final',
                  'texto': 'El ultimo plano deja una pregunta abierta que lleve al siguiente episodio, y corta seco, sin despedida, para que el video vuelva a empezar solo.',
                  'por_que': f'Al final de tus videos siguen {prom(con, "final")} de cada 100 de los que empezaron.'})

    # 4. la duracion (solo para el guion: la voz ya viene grabada)
    d_top, d_bajo = prom(top, 'segundos'), prom(bajo, 'segundos')
    if len(con) >= 4 and d_top is not None and d_bajo is not None and abs(d_top - d_bajo) >= 5:
        meta = int(min(max(d_top, 20), 60))
        R.append({'id': 'duracion', 'cuando': 'guion',
                  'texto': f'Escribe guiones de unos {meta - 5} a {meta + 5} segundos.',
                  'por_que': f'Los que mas se ven completos duran unos {d_top} segundos; los que menos, unos {d_bajo}.'})
    else:
        nota.append('Todavia no se ve una diferencia clara de duracion entre los mejores y los peores; queda 30 a 45 segundos como punto de partida.')

    # 5. el mejor como ejemplo
    R.append({'id': 'ejemplo', 'cuando': 'inicio',
              'texto': f'El video que mejor retuvo fue "{mejor["titulo"]}" ({mejor["visto_promedio"]} % visto de promedio). Abre como abrio ese.',
              'por_que': 'Es el que mas gente vio hasta el final.'})
    if len(con) < 8: nota.append(f'Son pocos videos ({len(con)}): las reglas son pistas, no certezas. Se afinan solas con cada video nuevo.')
    return R, nota


def junta(R):
    """Mantiene apagadas las reglas que el dueño apago"""
    viejas = {r['id']: r for r in json.load(open(REGLAS, encoding='utf-8'))['reglas']} if os.path.exists(REGLAS) else {}
    hoy = time.strftime('%Y-%m-%d')
    for r in R:
        v = viejas.get(r['id'], {})
        r['usar'] = v.get('usar', True); r['desde'] = v.get('desde', hoy); r['revisada'] = hoy
    return R


def informe(N, M, R, nota):
    L = [f"# Como le va al canal {N['canal']}", '', f"Revisado: {N['fecha']}. Videos cortos con numeros: {len(M)}.", '',
         '| Video | Dura | Vistas | Visto promedio | Se quedan | A los 2 s | Al final |', '|---|---|---|---|---|---|---|']
    pc = lambda x: '' if x is None else f'{x} %'
    for m in sorted(M, key=lambda m: -(m.get('visto_promedio') or 0)):
        L.append(f"| {m['titulo'][:40]} | {m['segundos']} s | {m['vistas']} | {pc(m.get('visto_promedio'))} | {pc(m.get('se_quedan'))} | {pc(m.get('tras_2s'))} | {pc(m.get('final'))} |")
    L += ['', '"Se quedan": de cada 100 que lo vieron aparecer, cuantos no deslizaron enseguida (si YouTube lo da). "A los 2 s" y "Al final": de cada 100 que empezaron, cuantos siguen ahi.', '', '## Reglas para los proximos videos', '']
    for r in R:
        L.append(f"- {'(apagada) ' if not r['usar'] else ''}**{r['id']}** ({r['cuando']}): {r['texto']} *Por que:* {r['por_que']}")
    if not R: L.append('- Ninguna todavia.')
    if nota: L += ['', '## Ojo', ''] + ['- ' + n for n in nota]
    L += ['', 'Para apagar una regla: en reglas.json pon "usar": false. El estudio la deja apagada.']
    guarda(INFORME, '\n'.join(L) + '\n')


def para_director():
    """Lo que proponer.py le da al director: solo las reglas encendidas que tocan dirigir planos"""
    if not os.path.exists(REGLAS): return []
    try: R = json.load(open(REGLAS, encoding='utf-8'))['reglas']
    except Exception: return []
    pre = {'inicio': 'Solo si esta toma abre el video: ', 'final': 'Solo si esta toma cierra el video: ', 'todo': ''}
    return [pre[r['cuando']] + r['texto'] for r in R if r.get('usar') and r['cuando'] in pre]


def main():
    try:
        if '--sin-leer' in sys.argv:
            f = sorted(glob.glob(os.path.join(P, 'numeros_*.json')))
            if not f: sys.exit('No hay numeros guardados todavia.')
            N = json.load(open(f[-1], encoding='utf-8'))
        else:
            N = lee()
    except youtube.SinPermiso as e:
        habla(str(e)); sys.exit(2)
    M = [mide(v) for v in N['videos']]
    R, nota = compara(M)
    R = junta(R)
    guarda(REGLAS, json.dumps({'revisado': N['fecha'], 'canal': N['canal'], 'reglas': R}, ensure_ascii=False, indent=1))
    informe(N, M, R, nota)
    habla(f'Listo: {len(M)} videos estudiados, {len(R)} reglas. Detalle en canal/privado/INFORME.md')


if __name__ == '__main__':
    main()
