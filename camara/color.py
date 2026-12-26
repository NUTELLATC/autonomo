"""Color: formula publicada de Sony (S-Log3 / S-Gamut3.Cine) a Rec.709, y tablas .cube para ffmpeg."""
import numpy as np

PRIMARIOS = {  # x,y de rojo, verde y azul. Blanco D65 en todos.
    's-gamut3-cine': [(.766, .275), (.225, .800), (.089, -.087)],
    's-gamut3':      [(.730, .280), (.140, .855), (.100, -.050)],
    'rec709':        [(.640, .330), (.300, .600), (.150, .060)]}
LUMA = np.array([.2126, .7152, .0722])

def a_xyz(nombre):
    P = np.array([[x / y, 1, (1 - x - y) / y] for x, y in PRIMARIOS[nombre]]).T
    x, y = .3127, .3290; W = np.array([x / y, 1, (1 - x - y) / y])
    return P * np.linalg.solve(P, W)

def matriz(de, a='rec709'): return np.linalg.inv(a_xyz(a)) @ a_xyz(de)

def slog3_a_lineal(v):
    """v = codigo/1023. El codigo 420 da 0.18 (gris medio)."""
    c = np.asarray(v, float) * 1023
    return np.where(c >= 171.2102946929, 10 ** ((c - 420) / 261.5) * .19 - .01, (c - 95) * .01125 / (171.2102946929 - 95))

def lineal_a_slog3(l):
    l = np.asarray(l, float)
    return np.where(l >= .01125, 420 + np.log10((np.maximum(l, .01125) + .01) / .19) * 261.5, l * (171.2102946929 - 95) / .01125 + 95) / 1023

def oetf709(l):
    l = np.asarray(l, float)
    return np.where(l < .018, 4.5 * l, 1.099 * np.maximum(l, .018) ** .45 - .099)

def oetf709_inv(v):
    v = np.asarray(v, float)
    return np.where(v < .081, v / 4.5, ((np.maximum(v, .081) + .099) / 1.099) ** (1 / .45))

def hombro(v, k=.72):
    """Las luces fuertes se doblan suavemente en vez de cortarse en blanco."""
    return np.where(v > k, k + (1 - k) * (1 - np.exp(-(np.maximum(v, k) - k) / (1 - k))), v)

def aplica(rgb, perfil, gamut=None, ev=0., estilo=None):
    """rgb 0..1 tal como lo grabo la camara -> rgb 0..1 para pantalla."""
    if perfil == 'desconocido' or perfil == 'log_sin_soporte': return np.asarray(rgb, float)      # no se adivina
    e = estilo or {}
    if perfil == 's-log3':
        l = slog3_a_lineal(rgb)
        if gamut in PRIMARIOS: l = l @ matriz(gamut).T
        v = hombro(oetf709(np.maximum(l * 2. ** ev, 0)))
    else:
        v = oetf709(oetf709_inv(rgb) * 2. ** ev)
        if ev > 0: v = hombro(v, .85)
    v = np.clip(v, 0, 1)
    c = e.get('contraste', 0.); v = v + c * (v * v * (3 - 2 * v) - v)
    s = 1 + e.get('saturacion', 0.) ; y = (v @ LUMA)[..., None]; v = y + (v - y) * s
    t = e.get('calidez', 0.); v = v * np.array([1 + t, 1, 1 - t])
    return np.clip(v, 0, 1)

def escribe_cube(ruta, n=49, **kw):
    g = np.linspace(0, 1, n); b, gg, r = np.meshgrid(g, g, g, indexing='ij')
    v = aplica(np.stack([r, gg, b], -1).reshape(-1, 3), **kw)
    with open(ruta, 'w') as f:
        f.write(f'LUT_3D_SIZE {n}\n'); np.savetxt(f, v, '%.6f')
    return ruta
