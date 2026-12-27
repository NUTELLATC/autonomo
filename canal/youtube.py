"""Lee los numeros del canal de YouTube del dueño. Solo lectura: no puede subir, borrar ni cambiar nada del canal.
Usa solo la libreria normal de Python (sirve el Python de Blender). Nada de claves de pago: la API de YouTube es gratis.

Lo privado vive en canal/privado/, que nunca se sube al repositorio:
  client_secret.json  el archivo que se baja de Google Cloud (paso unico, ver canal/LEEME.md)
  token.json          el permiso que queda despues de entrar con Google

  python -X utf8 canal/youtube.py --conectar   abre el navegador para dar el permiso (una sola vez)
  python -X utf8 canal/youtube.py --prueba     dice el nombre del canal y cuantos videos ve
"""
import base64, hashlib, http.server, json, os, secrets, sys, time, urllib.error, urllib.parse, urllib.request, webbrowser

AQUI = os.path.dirname(os.path.abspath(__file__))
PRIVADO = os.path.join(AQUI, 'privado')
SECRETO = os.path.join(PRIVADO, 'client_secret.json')
TOKEN = os.path.join(PRIVADO, 'token.json')
# los dos permisos son de solo lectura
PERMISOS = 'https://www.googleapis.com/auth/youtube.readonly https://www.googleapis.com/auth/yt-analytics.readonly'
DATOS = 'https://www.googleapis.com/youtube/v3/'
ANALITICA = 'https://youtubeanalytics.googleapis.com/v2/reports'


class SinPermiso(Exception):
    """Falta conectar o el permiso se vencio: hay que correr 'Conectar YouTube.cmd'."""


def _cliente():
    if not os.path.exists(SECRETO):
        raise SinPermiso('Falta canal/privado/client_secret.json. Sigue los pasos de canal/LEEME.md.')
    j = json.load(open(SECRETO, encoding='utf-8'))
    j = j.get('installed') or j.get('web') or j
    return j['client_id'], j['client_secret']


def _post(url, datos):
    r = urllib.request.Request(url, data=urllib.parse.urlencode(datos).encode(), method='POST')
    try:
        return json.loads(urllib.request.urlopen(r, timeout=60).read())
    except urllib.error.HTTPError as e:
        return json.loads(e.read() or b'{}') | {'_codigo': e.code}


def _guarda_token(t):
    os.makedirs(PRIVADO, exist_ok=True)
    t['vence'] = time.time() + t.get('expires_in', 3600) - 60
    open(TOKEN + '.tmp', 'w', encoding='utf-8').write(json.dumps(t, indent=1))
    os.replace(TOKEN + '.tmp', TOKEN)


def conectar():
    """Abre el navegador, el dueño entra con su cuenta de Google y acepta. Queda guardado en token.json."""
    cid, cs = _cliente()
    verif = secrets.token_urlsafe(64)
    reto = base64.urlsafe_b64encode(hashlib.sha256(verif.encode()).digest()).rstrip(b'=').decode()
    estado = secrets.token_urlsafe(16)
    llego = {}

    class Recibe(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            if q.get('state', [''])[0] == estado:
                llego.update({k: v[0] for k, v in q.items()})
            self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.end_headers()
            ok = 'code' in llego
            self.wfile.write(('<h2>' + ('Listo. Ya puedes cerrar esta pestaña.' if ok else 'No se dio el permiso.') + '</h2>').encode())

        def log_message(self, *a): pass

    srv = http.server.HTTPServer(('127.0.0.1', 0), Recibe)
    vuelta = f'http://127.0.0.1:{srv.server_port}'
    url = 'https://accounts.google.com/o/oauth2/v2/auth?' + urllib.parse.urlencode({
        'client_id': cid, 'redirect_uri': vuelta, 'response_type': 'code', 'scope': PERMISOS,
        'access_type': 'offline', 'prompt': 'consent', 'code_challenge': reto,
        'code_challenge_method': 'S256', 'state': estado})
    print('Se abre el navegador. Entra con la cuenta de Google de tu canal y acepta.')
    print('Si no se abre, copia esta direccion en el navegador:\n' + url)
    webbrowser.open(url)
    srv.timeout = 300
    fin = time.time() + 300
    while 'code' not in llego and 'error' not in llego and time.time() < fin:
        srv.handle_request()
    if 'code' not in llego:
        raise SinPermiso('No llego el permiso de Google: ' + llego.get('error', 'se acabo el tiempo'))
    t = _post('https://oauth2.googleapis.com/token', {
        'client_id': cid, 'client_secret': cs, 'code': llego['code'], 'code_verifier': verif,
        'grant_type': 'authorization_code', 'redirect_uri': vuelta})
    if 'refresh_token' not in t:
        raise SinPermiso('Google no dio el permiso: ' + json.dumps(t)[:300])
    _guarda_token(t)
    print('Conectado. Autonomo ya puede leer los numeros de tu canal.')


def _acceso():
    if not os.path.exists(TOKEN):
        raise SinPermiso('Todavia no esta conectado: doble clic en canal/Conectar YouTube.cmd.')
    t = json.load(open(TOKEN, encoding='utf-8'))
    if time.time() < t.get('vence', 0):
        return t['access_token']
    cid, cs = _cliente()
    n = _post('https://oauth2.googleapis.com/token', {
        'client_id': cid, 'client_secret': cs, 'refresh_token': t['refresh_token'], 'grant_type': 'refresh_token'})
    if 'access_token' not in n:
        raise SinPermiso('El permiso de Google se vencio. Doble clic otra vez en canal/Conectar YouTube.cmd. (' + n.get('error', '?') + ')')
    _guarda_token(t | n)
    return n['access_token']


def pide(url, **q):
    r = urllib.request.Request(url + '?' + urllib.parse.urlencode(q), headers={'Authorization': 'Bearer ' + _acceso()})
    try:
        return json.loads(urllib.request.urlopen(r, timeout=60).read())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'YouTube contesto {e.code}: ' + e.read().decode('utf-8', 'replace')[:400])


def canal():
    c = pide(DATOS + 'channels', part='snippet,contentDetails,statistics', mine='true')['items'][0]
    return {'id': c['id'], 'nombre': c['snippet']['title'], 'subidas': c['contentDetails']['relatedPlaylists']['uploads']}


def _segundos(iso):
    """PT1M5S -> 65"""
    n, s, tot = '', iso.replace('PT', ''), 0
    for ch in s:
        if ch.isdigit(): n += ch
        else: tot += int(n or 0) * {'H': 3600, 'M': 60, 'S': 1}.get(ch, 0); n = ''
    return tot


def videos(c, maximo=200):
    """Los videos subidos, con titulo, fecha, duracion y vistas publicas."""
    ids, pag = [], None
    while len(ids) < maximo:
        q = {'part': 'contentDetails', 'playlistId': c['subidas'], 'maxResults': 50}
        if pag: q['pageToken'] = pag
        r = pide(DATOS + 'playlistItems', **q)
        ids += [x['contentDetails']['videoId'] for x in r.get('items', [])]
        pag = r.get('nextPageToken')
        if not pag: break
    V = []
    for i in range(0, len(ids), 50):
        r = pide(DATOS + 'videos', part='snippet,contentDetails,statistics', id=','.join(ids[i:i + 50]))
        for x in r.get('items', []):
            V.append({'id': x['id'], 'titulo': x['snippet']['title'], 'publicado': x['snippet']['publishedAt'],
                      'segundos': _segundos(x['contentDetails']['duration']),
                      'vistas': int(x['statistics'].get('viewCount', 0)),
                      'me_gusta': int(x['statistics'].get('likeCount', 0)),
                      'comentarios': int(x['statistics'].get('commentCount', 0))})
    return V


def _tabla(r):
    cols = [h['name'] for h in r.get('columnHeaders', [])]
    return [dict(zip(cols, fila)) for fila in r.get('rows', []) or []]


def por_video(ids, desde='2015-01-01'):
    """Numeros de YouTube Studio de cada video. engagedViews = vistas de quien no deslizo enseguida (si la API lo da)."""
    hoy = time.strftime('%Y-%m-%d')
    base = ['views', 'averageViewDuration', 'averageViewPercentage', 'likes', 'shares', 'subscribersGained']
    S = {}
    for i in range(0, len(ids), 200):
        for metricas in (['engagedViews'] + base, base):   # si la API no conoce engagedViews, se pide sin el
            try:
                r = pide(ANALITICA, ids='channel==MINE', startDate=desde, endDate=hoy, metrics=','.join(metricas),
                         dimensions='video', filters='video==' + ','.join(ids[i:i + 200]), sort='-views', maxResults=200)
                break
            except RuntimeError:
                if metricas == base: raise
        for f in _tabla(r): S[f['video']] = f
    return S


def retencion(vid, desde='2015-01-01'):
    """Curva de retencion: [(parte del video 0..1, cuanta gente sigue mirando)]. 1.0 = todos; en Shorts puede pasar de 1 si lo repiten."""
    r = pide(ANALITICA, ids='channel==MINE', startDate=desde, endDate=time.strftime('%Y-%m-%d'),
             metrics='audienceWatchRatio,relativeRetentionPerformance', dimensions='elapsedVideoTimeRatio',
             filters='video==' + vid)
    return [(float(f['elapsedVideoTimeRatio']), float(f['audienceWatchRatio']), float(f.get('relativeRetentionPerformance') or 0)) for f in _tabla(r)]


if __name__ == '__main__':
    try:
        if '--conectar' in sys.argv: conectar()
        else:
            c = canal(); print(f"Canal: {c['nombre']}. Videos que veo: {len(videos(c))}.")
    except SinPermiso as e:
        sys.exit(str(e))
