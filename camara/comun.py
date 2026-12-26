"""Lo que comparten todas las partes: ffmpeg con 2 hilos y prioridad baja, y rutas."""
import os
for _v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '2'
import subprocess, json, sys, ctypes
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
HILOS = '2'
BAJA = 0x4000 if os.name == 'nt' else 0          # prioridad por debajo de lo normal
if os.name == 'nt':
    k = ctypes.windll.kernel32; k.GetCurrentProcess.restype = ctypes.c_void_p
    k.SetPriorityClass(ctypes.c_void_p(k.GetCurrentProcess()), BAJA)

FF = ['ffmpeg', '-hide_banner', '-nostdin', '-v', 'error', '-filter_threads', HILOS, '-threads', HILOS]

def corre(args, entrada=None, texto=False):
    r = subprocess.run(args, input=entrada, stdout=subprocess.PIPE, stderr=subprocess.PIPE, creationflags=BAJA)
    if r.returncode: raise RuntimeError('ffmpeg/ffprobe fallo: ' + r.stderr.decode('utf-8', 'replace')[-600:])
    return r.stdout.decode('utf-8', 'replace') if texto else r.stdout

def tubo(args, **kw):
    return subprocess.Popen(args, creationflags=BAJA, **kw)

def sonido(ruta, hz=16000, canales=1, desde=None, dura=None):
    """Audio como numeros de -1 a 1, forma (muestras, canales). Vacio si no hay audio."""
    a = FF + (['-ss', f'{desde:.5f}'] if desde else []) + (['-t', f'{dura:.5f}'] if dura else [])
    a += ['-i', ruta, '-map', '0:a:0?', '-vn', '-ac', str(canales), '-ar', str(hz), '-f', 'f32le', '-']
    try: x = np.frombuffer(corre(a), np.float32)
    except RuntimeError: x = np.zeros(0, np.float32)
    return x[:len(x) // canales * canales].reshape(-1, canales)

def suave(x, sigma):
    """Promedio con campana de Gauss a lo largo del tiempo, sin torcer las puntas."""
    if sigma < .3 or len(x) < 3: return np.array(x, float)
    r = int(3 * sigma) + 1; g = np.exp(-.5 * (np.arange(-r, r + 1) / sigma) ** 2)
    return np.convolve(np.pad(x, r, mode='edge'), g / g.sum(), 'valid')

def lim(x, a=0., b=1.): return np.minimum(np.maximum(x, a), b)
