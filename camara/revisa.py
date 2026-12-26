"""Revision automatica del borrador terminado. No juzga si gusta: busca errores."""
from comun import *
from analisis import nitidez, metadatos

def revisa(vid, planos, est, total, fps, W, H, golpes=None):
    f, av, med = [], [], {}; M = metadatos(vid); med['duracion'] = round(M['dura'], 3)
    if abs(M['dura'] - total) > 2 / fps: f.append(f"dura {M['dura']:.2f} s y debia durar {total:.2f} s")
    if (M['ancho'], M['alto']) != (W, H): f.append('el tamano no es el pedido')
    b = np.frombuffer(corre(FF + ['-i', vid, '-map', '0:v:0', '-vf', 'format=gray', '-f', 'rawvideo', '-']), np.uint8).reshape(-1, H, W); n = len(b); NT = planos[-1]['c1']
    if n != NT: f.append(f'salieron {n} cuadros y debian ser {NT}')
    peq = b[:, ::6, ::6].astype(float); m = peq.mean((1, 2)); e, s = int(est['entrada_segundos'] * fps) + 1, int(est['salida_segundos'] * fps) + 1
    neg = [i for i in range(e, n - s) if m[i] < 20 and peq[i].std() < 5]; med['cuadros_negros'] = len(neg)
    if neg: f.append(f'cuadros negros o vacios desde {neg[0] / fps:.2f} s')
    dif = np.abs(np.diff(peq, axis=0)).mean((1, 2)); q = 0
    for i, d in enumerate(dif):
        q = q + 1 if d < .02 else 0
        if q == int(fps): av.append(f'imagen congelada 1 s cerca de {i / fps:.1f} s'); 
    cor = []
    for v in planos[1:]:
        k = v['c0']; z = dif[max(0, k - 4):k + 3]; cor.append(int(z.argmax()) + max(0, k - 4) + 1 - k)
    med['corte_vs_plan_cuadros'] = [c for c, v in zip(cor, planos) if v['transicion'] == 'corte']
    if any(abs(c) > 0 for c in med['corte_vs_plan_cuadros']): av.append('algun corte no se nota en su cuadro exacto (planos parecidos o con movimiento)')
    if golpes is not None and len(golpes):
        d = [float(np.abs(golpes - v['c0'] / fps).min() * 1000) for v in planos[1:]]; med['corte_vs_golpe_ms'] = [round(x) for x in d]
        if d and max(d) > 45: f.append(f'un corte cae a {max(d):.0f} ms del golpe')
    for i, v in enumerate(planos):
        c = np.linspace(v['c0'] + (v['c1'] - v['c0']) * .2, v['c1'] - 1 - (v['c1'] - v['c0']) * .2, 3).astype(int); x = float(np.median([nitidez(b[k].astype(np.float32))[0] for k in c if k < n])); v['nitidez_final'] = round(x, 2)
        if x < .45: f.append(f"plano {i + 1} ({v['F']['clip']}) se ve borroso")
    a = sonido(vid, 48000, 2)
    if len(a):
        p = float(np.abs(a).max()); med['pico_db'] = round(20 * np.log10(p + 1e-9), 1); r = np.sqrt((a.mean(1)[:len(a) // 4800 * 4800].reshape(-1, 4800) ** 2).mean(1)); med['volumen_medio_db'] = round(20 * np.log10(np.sqrt((r ** 2).mean()) + 1e-9), 1)
        if p > .98: f.append('el sonido satura')
        sal = [i for i in range(3, len(r)) if r[i] > 8 * (np.median(r[max(0, i - 20):i]) + 1e-3) and r[i] > .12]
        if sal and golpes is None: av.append(f'subida brusca de sonido cerca de {sal[0] / 10:.1f} s')
        if med['volumen_medio_db'] < -45: av.append('casi no hay sonido')
    else: f.append('el video no tiene sonido')
    return dict(aprobado=not f, fallas=f, avisos=av, medidas=med)
