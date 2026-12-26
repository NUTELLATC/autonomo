"""Elige los mejores momentos con reglas que se pueden explicar."""
from comun import *
import color

def notas(F, est):
    """Notas de 0 a 1 por instante. Cada una se puede leer en el .json final."""
    a = F['_']; e = a['expo']; pan = lambda l: color.oetf709(np.maximum(l, 0))
    n = lim((a['nitidez'] - .30) / .35)
    s = np.exp(-(a['temblor'] / 1.1) ** 1.5)
    med, p90 = pan(e[:, 1]), pan(e[:, 2])
    x = lim((p90 - .15) / .25) * lim((med - .04) / .14) * lim(1 - (e[:, 4] - .02) * 3) * lim(1.6 - np.maximum(med - .6, 0) * 4)
    m = np.exp(-.5 * (np.log2((a['velocidad'] + 1.5) / (est['movimiento_ideal'] + 1.5)) / 1.6) ** 2)
    m = .7 * m + .3 * lim(a['accion'] / 6)
    v = np.interp(a['t'], np.arange(len(a['voz'])) + .5, a['voz']) if len(a['voz']) else np.zeros_like(n)
    p = est['pesos']; tot = p['nitidez'] * n + p['estabilidad'] * s + p['exposicion'] * lim(x) + p['movimiento'] * m + est.get('prefiere_voz', 0) * v
    return dict(nitidez=n, estabilidad=s, exposicion=lim(x), movimiento=m, voz=v, total=tot)

def ventanas(F, est, L, borde=.4):
    """Todos los trozos posibles de L segundos, con su nota. Se evita el principio y el final (se toca el boton)."""
    N = F['_n']; t = F['_']['t']; ini, fin = (borde, F['dura'] - borde) if F['dura'] > L + 2 * borde else (0, F['dura']); out = []
    for a in np.arange(ini, fin - L + 1e-6, .25):
        if any(a - .05 < c < a + L + .05 for c in F['_']['escenas']): continue
        i = np.where((t >= a - 1e-6) & (t <= a + L))[0]
        if not len(i): continue
        q = {k: float(v[i].mean()) for k, v in N.items()}; q['total'] = .65 * q['total'] + .35 * float(np.percentile(N['total'][i], 10))
        mal = [r for r, c in (('borroso', q['nitidez'] < .45), ('mucho temblor', q['estabilidad'] < .20), ('muy oscuro o quemado', q['exposicion'] < .12)) if c]
        out.append(dict(F=F, a=float(a), L=L, notas=q, mal=mal, firma=F['_']['firma'][i].mean(0)))
    return out

def parecido(x, y):
    """1 = casi la misma imagen. Compara forma y color en una miniatura de 16x9."""
    a, b = x['firma'], y['firma']; la, lb = a[0] - a[0].mean(), b[0] - b[0].mean()
    c = float((la * lb).sum() / (np.sqrt((la ** 2).sum() * (lb ** 2).sum()) + 1e-6)); d = float(np.abs(a[1:].mean((1, 2)) - b[1:].mean((1, 2))).mean())
    return max(c, 0) * np.exp(-d / 12)

def elige(clips, slots, est):
    """Devuelve la lista de planos (uno por hueco) y los avisos."""
    avisos = []; L = max(slots); todas = []
    for F in clips:
        F['_n'] = notas(F, est); v = ventanas(F, est, min(L, max(min(slots), F['dura'] - .1)) if F['dura'] < L + .1 else L); todas += v
        if v and all(x['mal'] for x in v): F['_malo'] = sorted({m for x in v for m in x['mal']})
        elif not v: F['_malo'] = ['demasiado corto o con cortes por todas partes']
    buenas = [v for v in todas if not v['mal']]; usa = []
    def busca(pool):
        mejor = None
        for v in pool:
            if any(u['F'] is v['F'] and v['a'] < u['a'] + u['L'] + .3 and u['a'] < v['a'] + v['L'] + .3 for u in usa): continue
            veces = sum(u['F'] is v['F'] for u in usa); sim = max((parecido(u, v) for u in usa), default=0)
            p = v['notas']['total'] - .16 * veces - .22 * max(sim - .5, 0) / .5
            if mejor is None or p > mejor[0]: mejor = (p, v, veces, sim)
        return mejor
    while len(usa) < len(slots):
        m = busca(buenas)
        if not m: break
        m[1].update(nota_final=round(m[0], 3), veces=m[2], parecido=round(m[3], 2)); usa.append(m[1])
    if not usa:
        avisos.append('Ningun clip paso las reglas minimas. Uso lo menos malo: revisa el material.')
        while len(usa) < len(slots):
            m = busca(todas)
            if not m: break
            m[1].update(nota_final=round(m[0], 3), veces=m[2], parecido=round(m[3], 2)); usa.append(m[1])
    return usa, avisos

def ordena(usa, slots, est):
    """Pone los planos en orden y ajusta cada uno a su hueco sin juntar dos del mismo clip si se puede."""
    if est['orden'] == 'cronologico':
        o = sorted(usa, key=lambda v: (v['F']['creado'], v['F']['clip'], v['a']))
        pri = o
    else: pri = sorted(usa, key=lambda v: v['F']['_']['velocidad'][(v['F']['_']['t'] >= v['a']) & (v['F']['_']['t'] <= v['a'] + v['L'])].mean() + v['F']['_']['accion'].mean())
    out = []; cola = list(pri)
    while cola:
        k = next((i for i, v in enumerate(cola) if (not out or v['F'] is not out[-1]['F']) and v['L'] >= slots[len(out)] - 1e-3), None)
        if k is None: k = next((i for i, v in enumerate(cola) if v['L'] >= slots[len(out)] - 1e-3), 0)
        # si un clip tiene mas de la mitad de lo que queda, hay que gastarlo ya o acabara repetido
        n = {}
        for v in cola: n[v['F']['clip']] = n.get(v['F']['clip'], 0) + 1
        c = max(n, key=n.get)
        if n[c] > len(cola) / 2 and (not out or out[-1]['F']['clip'] != c): k = next(i for i, v in enumerate(cola) if v['F']['clip'] == c)
        out.append(cola.pop(k))
    if est['orden'] != 'cronologico' and len(out) > 2:                 # abre fuerte: el mejor plano va primero
        b = max(range(len(out)), key=lambda i: out[i]['notas']['total'])
        if (b + 1 >= len(out) or b == 0 or out[b - 1]['F'] is not out[b + 1]['F']) and out[b]['F'] is not out[0]['F'] and out[b]['L'] >= slots[0] - 1e-3: out.insert(0, out.pop(b))
    for v, d in zip(out, slots):                                       # el mejor trozo, dentro del momento elegido
        F = v['F']; t = F['_']['t']; T = F['_n']['total']; d = min(d, v['L']); op = np.arange(v['a'], v['a'] + v['L'] - d + 1e-6, .1); db = F['_']['db']
        def nota(a):
            s = T[(t >= a - .09) & (t <= a + d)].mean() if ((t >= a - .09) & (t <= a + d)).any() else 0
            if est.get('prefiere_voz') and len(db): i = [min(len(db) - 1, int(q * 50)) for q in (a, a + d)]; s -= .004 * sum(max(db[k] - np.percentile(db, 20), 0) for k in i)   # no cortar a media palabra
            return s
        v['ini'] = float(max(op, key=nota)); v['d'] = d
    return out

def porque(v):
    n = v['notas']; nom = dict(nitidez='nitido', estabilidad='camara estable', exposicion='buena luz', movimiento='movimiento adecuado para el estilo', voz='posible voz o musica')
    b = sorted((k for k in nom if n[k] > .6), key=lambda k: -n[k]); fl = [nom[k] for k in ('nitidez', 'estabilidad', 'exposicion') if n[k] < .4]
    s = (', '.join(nom[k] for k in b) or 'era lo menos malo que quedaba').capitalize()
    if v['veces'] == 0: s += '; primera vez que se usa este clip'
    else: s += f"; el clip ya salia {v['veces']} vez/veces, pero este momento es distinto o mejor que lo demas"
    if v['parecido'] > .8: s += '; ojo: se parece a otro plano'
    if v['mal']: s += '; no pasa las reglas minimas: ' + ', '.join(v['mal'])
    elif fl: s += '; punto flojo: ' + ', '.join('no tan ' + f if f == 'nitido' else 'falta ' + f for f in fl)
    return s
