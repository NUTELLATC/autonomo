"""Golpes de la musica (solo numpy) y reparto de los cortes."""
import numpy as np
from comun import sonido, suave

def golpes(ruta, hz=22050):
    """Devuelve dict: tiempos de cada golpe, fuerza 0..1, bpm y confianza."""
    x = sonido(ruta, hz)[:, 0]; H = 220; N = 1024; dt = H / hz
    if len(x) < hz * 2: return dict(tiempos=np.zeros(0), fuerza=np.zeros(0), bpm=0, confianza=0, dura=len(x) / hz)
    p = np.pad(x, N // 2); n = (len(p) - N) // H + 1; w = np.hanning(N); S = np.empty((n, 40), np.float32)
    f = np.fft.rfftfreq(N, 1 / hz); bordes = np.geomspace(40, 10000, 41); banda = np.clip(np.digitize(f, bordes) - 1, -1, 40)
    M = np.zeros((len(f), 40)); M[np.arange(len(f))[(banda >= 0) & (banda < 40)], banda[(banda >= 0) & (banda < 40)]] = 1
    for a in range(0, n, 2000):
        i = np.arange(a, min(n, a + 2000))[:, None] * H + np.arange(N); S[a:a + len(i)] = np.log1p(200 * (np.abs(np.fft.rfft(p[i] * w)) / N) @ M)
    D = np.maximum(np.diff(S, axis=0, prepend=S[:1]), 0); env = 0
    for q, peso in ((D.mean(1), 1.), (D[:, :12].mean(1), 1.6)):        # el bombo (graves) manda sobre los platillos
        q = np.maximum(q - suave(q, .4 / dt), 0); env = env + peso * q / (q.std() + 1e-9)
    env /= env.std() + 1e-9
    # tempo: que separacion entre golpes se repite mas
    e = env - env.mean(); m = len(e); ac = np.fft.irfft(np.abs(np.fft.rfft(e, 2 * m)) ** 2)[:m] / (e @ e + 1e-9)
    lag = np.arange(int(60 / 190 / dt), int(60 / 55 / dt)); lag = lag[lag * 2 < m]
    acs = suave(ac, 1); pun = (acs[lag] + .5 * acs[np.minimum(lag * 2, m - 1)]) * np.exp(-.5 * (np.log2(60 / (lag * dt) / 115) / .9) ** 2)
    L = int(lag[pun.argmax()]); conf = float(acs[L] / max(acs[0], 1e-9))
    z = acs[L - 1:L + 2]; per = L + (z[0] - z[2]) / (2 * (z[0] - 2 * z[1] + z[2]) - 1e-12) if L + 1 < m else L
    # programacion dinamica (Ellis 2007): golpes fuertes y separados de forma pareja
    s = suave(env, 1.5); C = s.copy(); B = -np.ones(m, int); d = np.arange(-int(2 * per), -int(per / 2)); cost = -100 * np.log(-d / per) ** 2
    for i in range(-d[0], m):
        q = C[i + d] + cost; j = q.argmax(); C[i] += q[j]; B[i] = i + d[j]
    i = m - int(per) + int(C[-int(per):].argmax()); t = []
    while i >= 0: t.append(i); i = B[i]
    t = np.array(t[::-1])
    # afinar a milisegundos con la subida de energia
    en = np.convolve(x ** 2, np.ones(110) / 110, 'same')[::22]; sub = np.maximum(np.diff(np.log(en + 1e-7), prepend=np.log(en[0] + 1e-7)), 0); sub = np.convolve(sub, np.ones(5), 'same') * np.sqrt(en / (en.max() + 1e-12))
    fino = []
    for k in t:
        c = int(k * dt * hz / 22); a = max(0, c - 50); q = sub[a:c + 50]; fino.append((a + q.argmax()) * 22 / hz if len(q) and q.max() > .05 else k * dt)
    fz = np.array([env[max(0, k - 3):k + 4].max() for k in t]); fz = fz / (np.percentile(fz, 95) + 1e-9)
    return dict(tiempos=np.array(fino), fuerza=np.clip(fz, 0, 1), bpm=60 / (per * dt), confianza=conf, dura=len(x) / hz)

def cortes(dura, est, gol=None):
    """Tiempos de corte entre 0 y dura. Con golpes, cada corte cae en uno."""
    a, ideal, b = est['plano_segundos']; pat = est.get('patron', [1]); t = 0.; out = []; k = 0
    while True:
        d = min(max(ideal * pat[k % len(pat)], a), b); k += 1
        if gol is not None and len(gol[0]):
            T, F = gol; m = (T >= t + a - .02) & (T <= t + b + .02)
            if m.any(): c = T[m]; n = c[(F[m] * .6 - np.abs(np.log2((c - t) / d))).argmax()]
            else: m = T > t + a; n = T[m][0] if m.any() else dura
        else: n = t + d
        if n > dura - a * .8: break
        out.append(float(n)); t = n
    return out
