"""Hace la toma completa con un solo comando:  python -X utf8 hacer.py  [--estilo papel] [--ancho 540] --historia smalls --toma apertura
Lee historias/<historia>/tomas/<toma>/toma.js, dibuja, mezcla, pone subtitulos, monta el video con numero nuevo y lo revisa. Todo en esta computadora, sin creditos."""
import html,subprocess,base64,os,sys,shutil,threading,tempfile,glob,re,json,argparse,time,hashlib,difflib,unicodedata,voz
from concurrent.futures import ThreadPoolExecutor
A=os.path.dirname(os.path.abspath(__file__)); os.chdir(A); q=argparse.ArgumentParser(); q.add_argument('--estilo');q.add_argument('--ancho',type=int,default=1080);q.add_argument('--historia',required=True);q.add_argument('--toma',required=True);q.add_argument('--sin-revisar',action='store_true');q.add_argument('--sin-memoria',action='store_true',help='dibuja y escucha todo otra vez');q.add_argument('--solo-lista',action='store_true',help='solo dice si la lista esta completa');q=q.parse_args(); NOM=q.toma; HI='historias/'+q.historia; q.toma=f'{HI}/tomas/{NOM}/toma.js'; os.makedirs(HI+'/salidas',exist_ok=True)
def halla(L,que):
    for p in L:
        for f in sorted(glob.glob(p),reverse=True): return f
    sys.exit('Falta '+que)
NAV=halla([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',r'C:\Program Files\Google\Chrome\Application\chrome.exe'],'Edge o Chrome'); NPY=halla([r'C:\Program Files\Blender Foundation\Blender *\*\python\bin\python.exe'],'Blender (se usa su Python con numpy)')
s=open(q.toma,encoding='utf-8').read(); T=json.loads(s[s.index('{'):s.rindex('}')+1]); est=q.estilo or T['estilo']; FPS=24; N=round((T['fin']-T['inicio'])*FPS); W=q.ancho; t0=time.time()
# 1. la lista de la toma tiene que estar completa antes de dibujar
fal=[f"evento {n} fuera de la toma" for n,e in T['eventos'].items() if not T['inicio']<=e['t']<=T['fin']]
sin=json.load(open('../sonidos/indice.json',encoding='utf-8')); ok={d['nombre'] for d in sin if not d['estado'].startswith('descartado')}
fal+=[f"sonido {x['son']} no existe o esta descartado" for x in [*T['eventos'].values(),*T['ambientes']] if x['son'] not in ok]
def pagina(x,d): return subprocess.run([NAV,'--headless=new','--disable-gpu',f'--user-data-dir={d}','--dump-dom',f'file:///{A.replace(chr(92),"/")}/dibuja.html#historia={q.historia}&toma={NOM}&'+x],capture_output=True,timeout=560).stdout.decode('utf-8','ignore')
if q.solo_lista:
  o=html.unescape(pagina('w=60&revisa=1',tempfile.mkdtemp(prefix='rev_'))); rv=json.loads(o[o.index('REV|')+4:o.index('|FIN')]) if 'REV|' in o else {'avisos':[],'faltas':['el dibujo no arranca: '+re.sub('<[^>]+>','',o)[-400:]]}
else: rv={'avisos':[],'faltas':[]}
def lista_mal(F):
    if F: sys.exit('La toma no esta lista:\n- '+'\n- '.join(F))
lista_mal(fal+rv['faltas'])
if q.solo_lista: [print('AVISO de encuadre:',a) for a in rv['avisos']]; sys.exit('La lista esta completa.')
# memoria: cada cuadro y cada escucha se guardan con la huella de todo lo que los produce. Si algo cambia, la huella cambia y se hace de nuevo
MEM=A+'/memoria'; [os.makedirs(MEM+'/'+x,exist_ok=True) for x in('cuadros','oido','listas','mezclas')]; md=lambda *x:hashlib.md5('\0'.join(map(str,x)).encode()).hexdigest(); LEE=lambda f:open(f,encoding='utf-8').read()
def lee_ya(f):   # recien creado, Windows puede tenerlo ocupado un instante
    for _ in range(200):
        try: return open(f,'rb').read()
        except PermissionError: time.sleep(.01)
    return open(f,'rb').read()
def pon(f,b):
    x=f'{f}.{os.getpid()}.tmp'; open(x,'wb').write(b); os.replace(x,f)
MOTOR=md(*[LEE(f) for f in ['motor.js','estilos.js','piezas.js','planos.js','luz.js','pinta.js','dibuja.html','dibujante.mjs',HI+'/historia.js']],os.path.getmtime(NAV))
def claves():
    P=list(T['planos'].items()); K=[]; comun={k:v for k,v in T.items() if k not in('planos','eventos','dibujo','propuesta','ambientes','narracion','guion','nombre','estilo','fin','aprobada')}; de=T['eventos'].get(T.get('destello'),{}).get('t')
    B=[]
    for n,(k,a) in enumerate(P):
        d=T['dibujo'][k]; s=json.dumps(d,ensure_ascii=False); us={e:v['t'] for e,v in T['eventos'].items() if e in s}
        B.append((a,md(MOTOR,W,est,a,P[n+1][1] if n+1<len(P) else T['fin'],s,json.dumps(us,sort_keys=True),de,json.dumps(comun,sort_keys=True,ensure_ascii=False))))
    for f in range(N):
        t_=T['inicio']+f/FPS; b=[x for x in B if t_>=x[0]-1e-6]; K.append(md((b or B[:1])[-1][1],f))
    return K
# 2. palabras de la narracion: se escuchan una vez y se guardan; el texto se corrige con el guion
nar=os.path.join(A,T['narracion']); pj='palabras_'+os.path.basename(nar)[:-4]+'.json'; WH=os.path.expanduser('~/.local/bin/whisper-ctranslate2')
def oye(f,sal):
    m=f'{MEM}/oido/{hashlib.md5(open(f,"rb").read()).hexdigest()}.json'
    if os.path.exists(m) and not q.sin_memoria: return json.load(open(m,encoding='utf-8'))
    x=_oye(f,sal); pon(m,json.dumps(x,ensure_ascii=False).encode()); return x
def _oye(f,sal):
    subprocess.run([WH,f,'--model','small','--language','es','--word_timestamps','True','--output_format','json','--device','cpu','--compute_type','int8','--output_dir',sal],env={**os.environ,'HF_HUB_OFFLINE':'1','PYTHONUTF8':'1'},capture_output=True,check=True)
    return [[w['word'].strip(),w['start'],w['end']] for g in json.load(open(os.path.join(sal,os.path.basename(f)[:-4]+'.json'),encoding='utf-8'))['segments'] for w in g['words']]
if not os.path.exists(pj): json.dump(oye(nar,tempfile.mkdtemp()),open(pj,'w',encoding='utf-8'),ensure_ascii=False)
norm=lambda L:[''.join(c for c in unicodedata.normalize('NFD',w.lower()) if c.isalnum()) for w in L]
TOD,AV=voz.corrige(json.load(open(pj,encoding='utf-8')),open(T['guion'],encoding='utf-8').read())
pal=[w for w in TOD if T['inicio']-.05<=w[1]<T['fin']]
SUB=[];g=[]; CHICA=set('un una el la los las lo su sus de del al a y o en con que por se'.split())
for i,w in enumerate(pal):
    g.append(w); sig=pal[i+1] if i+1<len(pal) else None
    if not sig or re.search(r'[.,;:?!]$',w[0]) or sig[1]-w[2]>.25 or len(g)>=4 or len(' '.join(x[0] for x in g+[sig]))>17:
        r=[]
        while sig and len(g)>1 and g[-1][0].lower() in CHICA: r.insert(0,g.pop())
        SUB.append((g[0][1],g[-1][2],' '.join(x[0] for x in g)));g=r

SUB=[(a-T['inicio'],min(b+.12,SUB[i+1][0] if i+1<len(SUB) else 99,T['fin'])-T['inicio'],x) for i,(a,b,x) in enumerate(SUB)]
# 3. todo a la vez: el dibujo en la tarjeta grafica, el sonido y la escucha en el procesador, y el video se arma segun llegan los cuadros
D=tempfile.mkdtemp(prefix='toma_'); CL=claves() if not fal else []; ruta=lambda f:f'{MEM}/cuadros/{CL[f][:2]}/{CL[f]}.jpg'
falta=[f for f in range(N) if q.sin_memoria or not os.path.exists(ruta(f))]; ml=f"{MEM}/listas/{md(MOTOR,json.dumps({k:v for k,v in T.items() if k not in('narracion','guion','propuesta')},sort_keys=True))}.json"; hay=os.path.exists(ml) and not q.sin_memoria
rev={}; err=[]; listo=threading.Event(); cuando={}
FA=set(falta); [os.utime(ruta(f)) for f in range(N) if f not in FA]
def dibuja():
    if not falta and hay: rev.update(json.load(open(ml,encoding='utf-8'))); listo.set(); return
    x=subprocess.Popen(['node',A+'/dibujante.mjs',json.dumps({'historia':q.historia,'toma':NOM,'w':W,'e':est,'D':D,'cuadros':falta,'navegadores':3,'revisa':True})],stdout=subprocess.PIPE,stderr=subprocess.PIPE,encoding='utf-8',errors='replace'); ee=[]; h=threading.Thread(target=lambda:ee.append(x.stderr.read())); h.start()
    for l in x.stdout:
        if l.startswith('REV|'): rev.update(json.loads(l[4:])); listo.set()
    x.wait(); h.join()
    if x.returncode: err.append('El dibujo fallo: '+''.join(ee)[-900:])
    elif rev and not rev['faltas']: pon(ml,json.dumps(rev,ensure_ascii=False).encode())
    listo.set(); cuando['dibujo']=round(time.time()-t0,2)
ME=['mezcla.wav','mezcla_voz.wav','mezcla_efectos.wav','mezcla_niveles.json']
def clave_mezcla():
    us={x['son'] for x in [*T['eventos'].values(),*T['ambientes']]}; fs_=[nar]+['../sonidos/'+d['archivo'] for d in sin if d['nombre'] in us]
    return md(LEE('mezcla.py'),json.dumps({k:v for k,v in T.items() if k not in('dibujo','propuesta','planos','estilo','elenco')},sort_keys=True,ensure_ascii=False),json.dumps([d for d in sin if d['nombre'] in us],sort_keys=True,ensure_ascii=False),*[(f,os.path.getsize(f),os.path.getmtime(f)) for f in fs_])
def sonido():
    m=f'{MEM}/mezclas/{clave_mezcla()}'
    if not q.sin_memoria and all(os.path.exists(f'{m}/{x}') for x in ME): [shutil.copy(f'{m}/{x}',D) for x in ME]; os.utime(m+'/'+ME[0])
    else:
        subprocess.run([NPY,'-I','-X','utf8','mezcla.py',q.toma,D+'/mezcla.wav'],check=True); os.makedirs(m,exist_ok=True); [pon(f'{m}/{x}',open(f'{D}/{x}','rb').read()) for x in ME]
    cuando['mezcla']=round(time.time()-t0,2); son.set()
son=threading.Event(); BG=ThreadPoolExecutor(5); fd=BG.submit(dibuja); fs=BG.submit(sonido); fs.add_done_callback(lambda _:son.set())
def escucha(f):
    son.wait(); fs.result(); return oye(D+f,D)
fo=[] if q.sin_revisar else [BG.submit(escucha,f) for f in('/mezcla_voz.wav','/mezcla.wav')]
listo.wait()
if err or rev.get('faltas'): fd.result(); err and sys.exit(err[0]); lista_mal(rev['faltas'])
rv=rev
for a in rv['avisos']: print('AVISO de encuadre:',a)
h=lambda t:f'0:{int(t//60):02d}:{t%60:05.2f}'
open(D+'/s.ass','w',encoding='utf-8').write('[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: S,Century Gothic,94,&H0030D8FF,&H00100C0C,-1,1,7,0,2,60,60,380\n[Events]\nFormat: Layer,Start,End,Style,Text\n'+''.join(f'Dialogue: 0,{h(a)},{h(b)},S,{x}\n' for a,b,x in SUB))
base=f"{T['nombre']}_{est}"+('' if W==1080 else f'_{W}'); v=1+max([int(re.search(r'_v(\d+)\.mp4',f)[1]) for f in glob.glob(HI+'/salidas/'+base+'_v*.mp4')]+[0]); sal=f'{A}/{HI}/salidas/{base}_v{v}.mp4'
mudo=D+'/mudo.mp4'; ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',str(FPS),'-i','-','-vf','ass=s.ass,format=yuv420p','-c:v','libx264',*(['-crf','17'] if W>=1080 else ['-preset','veryfast','-crf','15']),mudo]   # borrador: misma calidad medida, la mitad de tiempo
    ,cwd=D,stdin=subprocess.PIPE); hu=hashlib.md5()
for f in range(N):
    c=ruta(f) if f not in FA else f'{D}/{f:04d}.jpg'
    while not os.path.exists(c):
        if fd.done() and not os.path.exists(c): fd.result(); ff.kill(); sys.exit(err[0] if err else f'falto dibujar el cuadro {f}')
        time.sleep(.01)
    b=lee_ya(c); hu.update(b)
    try: ff.stdin.write(b)
    except OSError: sys.exit(f'El montaje se corto en el cuadro {f} (ffmpeg termino con {ff.wait()}).')
    if f in FA: os.makedirs(os.path.dirname(ruta(f)),exist_ok=True); pon(ruta(f),b)
ff.stdin.close(); fd.result(); fs.result(); hu=hu.hexdigest()
if ff.wait(): sys.exit('El montaje fallo.')
if err: sys.exit(err[0])
hs=hashlib.md5(open(D+'/mezcla.wav','rb').read()).hexdigest()
subprocess.run(['ffmpeg','-v','error','-i','mudo.mp4','-i','mezcla.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(N/FPS),sal],cwd=D,check=True); cuando['video']=round(time.time()-t0,2)
R={'avisos_de_encuadre':rv['avisos'],'huella_toma':md(LEE(q.toma)),'video':os.path.basename(sal),'estilo':est,'cuadros':N,'cuadros_dibujados':len(falta),'huella_cuadros':hu,'huella_sonido':hs,'subtitulos':[x for *_,x in SUB],'guion_y_voz_no_coinciden':AV}
# 5. revision automatica
if not q.sin_revisar:
    fr=BG.submit(lambda:json.loads(subprocess.run([NPY,'-I','-X','utf8','revisar.py',q.toma,sal,D],capture_output=True,check=True).stdout)); a,b=[voz.cuenta(norm([w[0] for w in voz.junta(x.result())])) for x in fo]
    R['voz_entendida_con_efectos']=round(difflib.SequenceMatcher(None,a,b,autojunk=False).ratio(),3); R['palabras_distintas']=[(a[i:j],b[k:l]) for o,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if o!='equal']
    R.update(fr.result()); R['aprobado']=R['voz_entendida_con_efectos']>=.97 and not R['fallas']
cuando['total']=round(time.time()-t0,2); R['terminado_en_s']=cuando
json.dump(R,open(sal[:-4]+'.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(json.dumps(R,ensure_ascii=False,indent=1)); print(f'{time.time()-t0:.0f} s en total')
BG.shutdown(); shutil.rmtree(D,ignore_errors=True)
# la memoria no pasa de 3 GB: se borra lo que lleva mas tiempo sin usarse
z=sorted((os.path.getmtime(f),os.path.getsize(f),f) for f in glob.glob(MEM+'/**/*',recursive=True) if os.path.isfile(f)); so=sum(x[1] for x in z)-3*2**30
for _,b,f in z:
    if so<=0: break
    os.remove(f); so-=b
