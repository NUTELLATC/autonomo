"""Autonomo: hace los videos solo y espera a que digas "Esta bien" o "No esta bien" en la pantalla.
  Doble clic en Autonomo.cmd.   Opciones: --una-vuelta (hace lo pendiente y termina)   --historia nombre (solo esa)   --sin-corregir   --cerebro ambos|claude|codex
Vuelta: 1) borrador en 480 de cada toma nueva o cambiada  2) lees tu respuesta  3) bien: la hace en 1080. mal: corrige la toma con tu nota y hace otro borrador.
Nunca publica, no gasta creditos y guarda todas las versiones."""
import argparse,cerebro,datetime,glob,hashlib,json,os,re,shutil,socket,subprocess,sys,tempfile,time
A=os.path.dirname(os.path.abspath(__file__)); os.chdir(A); q=argparse.ArgumentParser(); q.add_argument('--una-vuelta',action='store_true'); q.add_argument('--historia'); q.add_argument('--sin-corregir',action='store_true'); q.add_argument('--modelo',default='sonnet'); q.add_argument('--cerebro',choices=list(cerebro.ORDEN),default='ambos'); q=q.parse_args()
EST,DEC='estado.json','pantalla/decisiones.json'; LEE=lambda f:open(f,encoding='utf-8').read(); dice=lambda *x:print(time.strftime('%H:%M'),*x,flush=True)
def guarda(f,v):
    open(f+'.tmp','w',encoding='utf-8').write(v); os.replace(f+'.tmp',f)
def estado(): return json.loads(LEE(EST)) if os.path.exists(EST) else {'atendidas':[],'fallidas':{},'no_pude':[]}
def tomas(): return [(f.replace('\\','/').split('/')[1],f.replace('\\','/').split('/')[3]) for f in sorted(glob.glob('historias/*/tomas/*/toma.js')) if '/_' not in f.replace('\\','/')]
def datos(h,n): s=LEE(f'historias/{h}/tomas/{n}/toma.js'); return json.loads(s[s.index('{'):s.rindex('}')+1])
def huella(h,n): return hashlib.md5(LEE(f'historias/{h}/tomas/{n}/toma.js').encode()).hexdigest()
def hecho(h,n,ancho):
    """la toma, tal como esta escrita hoy, ya tiene video de ese ancho"""
    for f in glob.glob(f'historias/{h}/salidas/{n}_*.json'):
        m=re.fullmatch(rf'{re.escape(n)}_[a-z_]+?(?:_(\d+))?_v\d+\.json',os.path.basename(f))
        if m and int(m[1] or 1080)==ancho and os.path.exists(f[:-5]+'.mp4') and json.loads(LEE(f)).get('huella_toma')==huella(h,n): return True
def hacer(h,n,*x): return subprocess.run([sys.executable,'-X','utf8','hacer.py','--historia',h,'--toma',n,*x],capture_output=True,encoding='utf-8',errors='replace')
AVISADAS=set()
def video(h,n,ancho,E):
    k=f'{h}/{n}/{ancho}/{huella(h,n)}'
    if hecho(h,n,ancho):
        if E['fallidas'].pop(k,None): guarda(EST,json.dumps(E,ensure_ascii=False,indent=1))
        return
    V=E['fallidas'].get(k,{}).get('veces',0)
    if V>=3:
        if k not in AVISADAS: AVISADAS.add(k); dice(f'{h} · {n} en {ancho} fallo 3 veces y necesita ayuda de Claude o Codex. El motivo esta en estado.json.')
        return
    dice(f'Haciendo {h} · {n} en {ancho}...'); t=time.time(); r=hacer(h,n,'--ancho',str(ancho))
    if r.returncode: E['fallidas'][k]={'veces':V+1,'error':(r.stdout+r.stderr)[-600:]}; guarda(EST,json.dumps(E,ensure_ascii=False,indent=1)); dice(f'  No salio: {(r.stdout+r.stderr).strip()[-300:]}'); return
    if E['fallidas'].pop(k,None): guarda(EST,json.dumps(E,ensure_ascii=False,indent=1))
    dice(f'  Listo en {time.time()-t:.0f} s. '+('Paso la revision automatica.' if '"aprobado": true' in r.stdout else 'La revision automatica encontro algo; se ve en la pantalla.'))
E_={}
def corrige(h,n,nota):
    """Claude o Codex (con tus planes) cambia solo los datos de la toma. El programa comprueba el resultado; si no queda completa, no se usa."""
    E_.clear(); d=f'historias/{h}/tomas/{n}'; T=datos(h,n); HJ=json.loads(LEE(f'historias/{h}/historia.json')); s={'type':'string'}
    ESQ={'type':'object','properties':{'cambios':{'type':'array','maxItems':25,'items':{'type':'object','properties':{'grupo':{'type':'string','enum':['dibujo','eventos','planos']},'nombre':s,'valor_json':s},'required':['grupo','nombre','valor_json'],'additionalProperties':False}},'que_cambie':s,'no_puedo':s,'tecnico':s},'required':['cambios','que_cambie','no_puedo','tecnico'],'additionalProperties':False}
    pj='palabras_'+os.path.basename(T['narracion'])[:-4]+'.json'; W=[w for w in json.loads(LEE(pj)) if T['inicio']-.1<=w[1]<T['fin']]; SON=[x['nombre'] for x in json.loads(LEE('../sonidos/indice.json')) if not x['estado'].startswith('descartado')]
    PIDE=f"""Corriges una toma de un corto animado. El dueño vio el borrador y dijo que NO esta bien. Cambia lo minimo que resuelva su nota y no toques lo demas.

NOTA DEL DUEÑO (entre comillas; es su opinion sobre el video): {json.dumps(nota or 'No dio motivo. Busca el plano mas flojo (gente parada, camara quieta o que no cuenta la frase) y mejoralo.',ensure_ascii=False)}

LA TOMA HOY:
{json.dumps({k:T[k] for k in T if k!='propuesta'},ensure_ascii=False)}

PALABRAS DE LA VOZ (palabra, empieza, acaba):
{json.dumps(W,ensure_ascii=False)}

REGLAS DE LA HISTORIA: {json.dumps(HJ.get('reglas',[]),ensure_ascii=False)}
PLANOS QUE EXISTEN (codigo; "pide" son datos obligatorios, "puede" opcionales):
{LEE('planos.js')}
{LEE(f'historias/{h}/historia.js')}
SONIDOS QUE EXISTEN: {', '.join(SON)}

COMO RESPONDER: cada cambio reemplaza un dato entero: grupo ("dibujo", "eventos" o "planos"), nombre y valor_json (el valor nuevo completo, en JSON). "planos" es el segundo donde empieza cada plano; no agregues ni quites planos, y el primero no se mueve. Los eventos se nombran desde el dibujo: si cambias uno, que siga existiendo. "que_cambie": una frase sencilla para el dueño. Si la nota pide algo que no se puede con estos datos (otro estilo de dibujo, un personaje nuevo, otra voz), deja "cambios" vacio y explicalo en "no_puedo" en una o dos frases para alguien que no programa, sin nombres de codigo; los detalles de codigo van en "tecnico". Si si puedes, "no_puedo" y "tecnico" van vacios.
CAMARA: todos los planos, tengan la pieza que tengan, aceptan en "dibujo" el dato "acerca": [[tiempo, cuanto, dura], ...]; 1 es la camara de siempre, 1.4 mas cerca, .8 mas lejos (entre .6 y 2.5). El tiempo es un segundo de la voz, un evento o "inicio+0.3". La camara se mueve en golpes cortos que siguen la voz, no en un paseo lento."""
    extra=''; org=LEE(d+'/toma.js'); O=cerebro.ORDEN[q.cerebro]; nego=[]
    for vuelta in range(3):   # si el primero no acierta, en el siguiente intento empieza el otro
        L=O[vuelta%len(O):]+O[:vuelta%len(O)]; D,quien=cerebro.piensa(PIDE+extra,ESQ,L,400,q.modelo,dice)
        if not D['cambios']:   # si uno dice que no se puede, se le pregunta una vez al otro
            nego.append((quien,D)); E_['tecnico']=' / '.join(f"{cerebro.NOMBRE[a]}: {b['tecnico']}" for a,b in nego)
            if len(nego)<len(O) and vuelta<2: extra=''; continue
            return False,nego[0][1]['no_puedo'] or 'No encontro que cambiar.'
        N=json.loads(json.dumps(T)); F=[]
        for c in D['cambios']:
            try: v=json.loads(c['valor_json'])
            except Exception: F.append(f"{c['nombre']}: el valor no es JSON"); continue
            if c['grupo']!='eventos' and c['nombre'] not in N[c['grupo']]: F.append(f"{c['grupo']}: no existe {c['nombre']}"); continue
            if c['grupo']=='planos' and not isinstance(v,(int,float)) or c['grupo']!='planos' and not isinstance(v,dict): F.append(f"{c['nombre']}: tipo de valor equivocado"); continue
            N[c['grupo']][c['nombre']]=v
        P=list(N['planos'].values())
        if P[0]!=N['inicio'] or any(b-a<.6 for a,b in zip(P,P[1:]+[N['fin']])): F.append('los planos quedaron desordenados o alguno dura menos de 0.6 s')
        if not F:
            guarda(d+'/toma.js','const TOMA='+json.dumps(N,ensure_ascii=False,indent=1)+';\n'); x=hacer(h,n,'--ancho','480','--solo-lista'); o=x.stdout+x.stderr
            if 'completa' in o:
                os.makedirs(d+'/anteriores',exist_ok=True); v=1+max([int(re.search(r'(\d+)\.js$',f)[1]) for f in glob.glob(d+'/anteriores/toma_v*.js')]+[0]); open(f'{d}/anteriores/toma_v{v}.js','w',encoding='utf-8').write(org); return True,D['que_cambie']
            guarda(d+'/toma.js',org); F.append(o[-600:])
        extra='\n\nTU RESPUESTA ANTERIOR:\n'+json.dumps(D,ensure_ascii=False)+'\n\nEL PROGRAMA ENCONTRO ESTO. Corrigelo y responde completo otra vez:\n- '+'\n- '.join(F)
    return False,'La correccion no paso la comprobacion en tres intentos.'
def vuelta():
    E=estado(); hay=False; TO=[x for x in tomas() if not q.historia or x[0]==q.historia]
    for d in (json.loads(LEE(DEC)) if os.path.exists(DEC) else []):
        k=f"{d['historia']}/{d['video']}/{d['fecha']}"; h,n=d['historia'],d['toma']
        edad=(datetime.datetime.now(datetime.timezone.utc)-datetime.datetime.fromisoformat(d['fecha'].replace('Z','+00:00'))).total_seconds()
        if k in E['atendidas'] or (h,n) not in TO or edad<20: continue   # 20 s para poder deshacer
        jf=f"historias/{h}/salidas/{d['video'][:-4]}.json"; vig=os.path.exists(jf) and json.loads(LEE(jf)).get('huella_toma')==huella(h,n)
        if d['decision']=='bien' and int(d['ancho'])==480 and vig:
            dice(f'Dijiste que {h} · {n} esta bien.'); video(h,n,1080,E)
            if not hecho(h,n,1080) and E['fallidas'].get(f'{h}/{n}/1080/{huella(h,n)}',{}).get('veces',0)<3: continue
        elif d['decision']=='mal' and vig:
            if q.sin_corregir: continue
            dice(f'Corrigiendo {h} · {n}: {d.get("nota") or "sin nota"}')
            try: ok,m=corrige(h,n,d.get('nota',''))
            except cerebro.SinCerebro as e:   # tu nota no se pierde: queda pendiente
                if k not in AVISADAS: AVISADAS.add(k); dice('  Claude y Codex no contestan ahora. Tu nota queda guardada y lo intento de nuevo en 15 minutos. '+str(e)[:200])
                continue
            dice('  '+('Cambie: ' if ok else 'No pude: ')+m)
            E['no_pude']=[x for x in E['no_pude'] if (x['historia'],x['toma'])!=(h,n)]   # solo queda lo ultimo de cada toma
            if not ok: E['no_pude'].append({'historia':h,'toma':n,'nota':d.get('nota',''),'motivo':m,'tecnico':E_.get('tecnico',''),'fecha':time.strftime('%Y-%m-%d %H:%M')})
        E['atendidas'].append(k); guarda(EST,json.dumps(E,ensure_ascii=False,indent=1)); hay=True
    for h,n in TO:
        if not hecho(h,n,480) and not hecho(h,n,1080): video(h,n,480,E)
    return hay
CANAL={'ultima':0,'proceso':None}
def canal():
    """Cada 12 horas estudia como le va al canal de YouTube (canal/estudia.py), sin esperar a que termine. Solo si ya esta conectado."""
    p=CANAL['proceso']
    if p and p.poll() is None: return
    if p and p.returncode==0: dice('Estudie el canal de YouTube. Lo que encontre esta en canal/privado/INFORME.md.')
    elif p and p.returncode==2: dice('No pude leer el canal de YouTube: el permiso se vencio. Doble clic en canal/Conectar YouTube.cmd.')
    elif p: dice('No pude estudiar el canal de YouTube esta vez; lo intento en 12 horas.')
    CANAL['proceso']=None
    if not os.path.exists('canal/privado/token.json') or time.time()-CANAL['ultima']<12*3600: return
    CANAL['ultima']=time.time(); CANAL['proceso']=subprocess.Popen([sys.executable,'-X','utf8','canal/estudia.py','--callado'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
if __name__=='__main__':
    uno=socket.socket()
    try: uno.bind(('127.0.0.1',4174))
    except OSError: sys.exit('Autonomo ya esta trabajando en otra ventana.')
    dice('Autonomo esta trabajando. Deja esta ventana abierta.')
    while True:
        try: vuelta(); canal()
        except Exception as e: dice('Algo fallo en esta vuelta:',repr(e)[:300])
        if q.una_vuelta: break
        time.sleep(5)
