"""Lee un trozo del guion y propone la toma completa, para aprobarla antes de hacer el video.
  python -X utf8 proponer.py --historia smalls --toma calderas --desde "A las tres" --hasta "igual que él"
Un lector (Claude o Codex, con tus planes) decide QUE se ve en cada plano. Este programa decide tiempos, sonidos, camaras y fondos con reglas fijas.
Con --propuesta archivo.json se salta el lector y usa una propuesta ya escrita o corregida a mano."""
import argparse,cerebro,glob,html,json,math,os,re,subprocess,sys,tempfile,unicodedata,voz
A=os.path.dirname(os.path.abspath(__file__)); os.chdir(A); q=argparse.ArgumentParser()
for a in ['--historia','--toma','--desde','--hasta']: q.add_argument(a,required=True)
q.add_argument('--propuesta');q.add_argument('--estilo');q.add_argument('--modelo',default='sonnet');q.add_argument('--cerebro',choices=list(cerebro.ORDEN),default='ambos');q=q.parse_args(); HI='historias/'+q.historia
if not os.path.exists(HI+'/historia.json'): sys.exit('No existe la historia '+q.historia+'. Hay: '+', '.join(sorted(os.listdir('historias'))))
HJ=json.load(open(HI+'/historia.json',encoding='utf-8')); q.narracion,q.guion,q.apuntes,q.estilo=HJ['narracion'],HJ['guion'],HJ['apuntes'],q.estilo or HJ['estilo']
if not re.fullmatch(r'[a-z]\w*',q.toma): sys.exit('El nombre de la toma va en minusculas, sin espacios ni acentos.')
NAV=[p for p in [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',r'C:\Program Files\Google\Chrome\Application\chrome.exe'] if os.path.exists(p)][0]
URL='file:///'+A.replace('\\','/')+'/dibuja.html#historia='+q.historia+'&toma='
def nav(x,*op): return subprocess.run([NAV,'--headless=new','--disable-gpu','--user-data-dir='+tempfile.mkdtemp(prefix='prop_'),*op,URL+x],capture_output=True,timeout=120).stdout.decode('utf-8','ignore')
norm=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalnum())
# 1. palabras con su segundo, corregidas con el guion
pj='palabras_'+os.path.basename(q.narracion)[:-4]+'.json'
if not os.path.exists(pj): sys.exit(f'Falta {pj}. Se crea solo la primera vez que hacer.py usa esa narracion.')
W,_=voz.corrige(json.load(open(pj,encoding='utf-8')),open(q.guion,encoding='utf-8').read())
def busca(f,fin):
    p=[norm(x) for x in f.split() if norm(x)]; L=[norm(w[0]) for w in W]; r=[i for i in range(len(L)) if L[i:i+len(p)]==p]
    if len(r)!=1: sys.exit(f'"{f}" aparece {len(r)} veces en la narracion; escribe una frase que salga una sola vez.')
    return r[0]+(len(p)-1 if fin else 0)
i0,i1=busca(q.desde,0),busca(q.hasta,1)
if i1<=i0: sys.exit('El final esta antes que el principio.')
INI=round(W[i0][1]-.06,2); FIN=round(W[i1+1][1]-.06,2) if i1+1<len(W) else round(W[i1][2]+1.2,2); PAL=W[i0:i1+1]
# 2. lo que sabe hacer el programa sale del propio programa, no de una lista aparte
BASE=next((os.path.basename(os.path.dirname(f)) for f in sorted(glob.glob(HI+'/tomas/*/toma.js'))),None)
if not BASE: BASE='_vacia'; os.makedirs(HI+'/tomas/_vacia',exist_ok=True); open(HI+'/tomas/_vacia/toma.js','w',encoding='utf-8').write('const TOMA={"nombre":"_vacia","estilo":"gouache","inicio":9999,"fin":9999,"planos":{},"eventos":{},"dibujo":{},"ambientes":[]};')
o=html.unescape(nav(BASE+'&w=60&catalogo=1','--dump-dom')); CAT=json.loads(o[o.index('CAT|')+4:o.index('|FIN')])
GESTOS={'sereno':{'brow':.2,'eye':.8},'firme':{'brow':.5,'eye':.8},'triste':{'brow':-.8,'lift':.4,'eye':.7,'par':.25,'mouth':2,'pitch':-.12},'preocupado':{'brow':-.5,'lift':.3,'eye':.95},'asustado':{'brow':-.8,'lift':.9,'eye':1.15,'mouth':7},'cabizbajo':{'brow':-.7,'lift':.3,'eye':.6,'par':.35,'mouth':2,'pitch':-.38,'py':.7},'alegre':{'brow':-.2,'lift':.6,'eye':.7,'mouth':8},'decidido':{'brow':.3,'eye':.85,'pitch':.05}}
SITIOS=['izquierda','centro','derecha','atras_izquierda','atras_centro','atras_derecha']; MIRA=['camara','izquierda','derecha','espaldas']; HACE=['quieto','llega_caminando','se_va_caminando','brazos_cruzados','cruza_brazos','habla','niega','asiente','postura_de_atleta','se_inclina','se_sobresalta','senala_izquierda','senala_derecha','suspira','se_seca_la_frente','mueve_el_cuello']
s={'type':'string'}; n={'type':'integer'}; en=lambda L:{'type':'string','enum':list(L)}; ob=lambda p,r:{'type':'object','properties':p,'required':r,'additionalProperties':False}; li=lambda x,**k:{'type':'array','items':x,**k}
PJ=en(CAT['personajes']); ESQ=ob({'planos':li(ob({'nombre':s,'palabra':n,'pieza':en(CAT['piezas']),'ve':s,'por_que':s,'falta':s,'luz':en(CAT['luces']),'lugar':en(CAT['lugares']),**({'mundo':en(CAT['mundos'])} if CAT['mundos'] else {}),'quien':PJ,'copia':PJ,'llega':PJ,'disfraz':PJ,'grupo':li(PJ,maxItems=5),**({'objeto':en(CAT['montones'])} if any('objeto' in p['puede'] for p in CAT['piezas'].values()) else {}),
 'personas':li(ob({'quien':PJ,'sitio':en(SITIOS),'mira':en(MIRA),'gesto':en(GESTOS),'hace':en(HACE),'habla_desde':n,'habla_hasta':n,'cruza_en':n,'mueve_en':n,**({'lleva':en(['nada','bebe'])} if HJ.get('llevan_bebe') else {})},['quien','sitio','mira','gesto','hace']),maxItems=5),'encuadre':en(['general','medio','cara']),'enfoca':PJ,'acento':n,'acciones':li(ob({'accion':s,'palabra':n},['accion','palabra']))},['nombre','palabra','pieza','ve','por_que','falta','luz']),minItems=2,maxItems=14)},['planos'])
LEE=lambda f:open(f,encoding='utf-8').read()
YA=set()
def del_canal():
    """Reglas que salen de los numeros del canal de YouTube (canal/estudia.py). Si no hay, ninguna."""
    try:
        sys.path.insert(0,os.path.join(A,'canal')); import estudia; return ["Lo que dicen los numeros del canal: "+x for x in estudia.para_director()]
    except Exception: return []
def previas():
    R=[]
    for f in sorted(glob.glob(HI+'/tomas/*/toma.js')):
        T=LEE(f); T=json.loads(T[T.index('{'):T.rindex('}')+1])
        if T['nombre']!=q.toma and T['fin']<=INI+.5: YA.update(v['pieza'] for v in T['dibujo'].values()); R.append((T['inicio'],T['nombre']+': '+', '.join(f"{k}={v['pieza']}" for k,v in T['dibujo'].items())))
    return '\n'.join(x for _,x in sorted(R)) or 'ninguna'
PIDE=f"""Eres director de un corto animado vertical. Decide que se ve en cada plano de este trozo de la narracion. Responde solo con los datos pedidos, en español sencillo.

GUION COMPLETO (para entender la historia):
{LEE(q.guion)}

TROZO QUE TOCA, con el numero de cada palabra y su segundo:
{' '.join(f'[{i}]{w[0]}({w[1]:.2f})' for i,w in enumerate(PAL))}
Dura de {INI} a {FIN} segundos.

APUNTES APROBADOS (mandan sobre tus ideas; ropa, luz y continuidad):
{chr(10).join(LEE(f) for f in q.apuntes)}

TOMAS YA HECHAS (no repitas la misma pieza seguida ni la misma idea sin motivo):
{previas()}

LO QUE SABE HACER EL PROGRAMA:
{json.dumps(CAT,ensure_ascii=False)}

REGLAS
- El primer plano empieza en la palabra 0. Cada plano empieza en la palabra donde empieza su idea ("palabra") y dura entre 1.2 y 3.2 segundos.
- Lo que se ve tiene que contar lo que la voz dice en ese momento, con una accion clara por plano.
- Cada pieza necesita sus datos de "pide" (quien, lugar, mundo, copia, llega, disfraz). "quienes" y "rien" se dan en "grupo". Los pasos, caidas y golpes los calcula el programa: en "acciones" pon solo la accion que debe caer en una palabra exacta, con el nombre que tiene en "acciones" de la pieza.
- "escena" es el plano libre: da "lugar", "personas", "encuadre" y "enfoca"; "acento" es la palabra en la que la camara salta mas cerca. Maximo 3 personas adelante. "cruza_brazos" los cruza en la palabra "cruza_en"; "niega" y "asiente" mueven la cabeza; "postura_de_atleta" se agacha con brazos listos; los demas gestos ("se_inclina", "se_sobresalta", "senala_...", "suspira", "se_seca_la_frente", "mueve_el_cuello") caen en la palabra "mueve_en". "lleva": "bebe" le pone el bebe en brazos (mira a la camara). En "cara" pon una sola persona.
- Que nadie se quede parado: casi toda persona hace algo que cuente la frase; "quieto" solo para quien mira desde atras. No repitas el mismo gesto en dos planos seguidos. Las piezas con "una_vez" salen una sola vez en toda la historia.
- Usa solo personajes, lugares, luces y piezas de la lista. Si la historia pide algo que no existe, elige lo mas cercano que NO cuente algo falso y explica en "falta" que habria que crear. Si no falta nada, "falta" va vacio.
{chr(10).join("- "+x for x in HJ["reglas"]+del_canal())}
- "ve": una frase corta que describe el plano para que lo apruebe una persona. "nombre": una palabra en minusculas sin acentos.
"""
def lector(nota=''):
    try: return cerebro.piensa(PIDE+nota,ESQ,cerebro.ORDEN[q.cerebro],280,q.modelo)[0]
    except cerebro.SinCerebro as e: sys.exit('El lector no contesto: '+str(e)[-500:])
# 3. de la propuesta a la lista completa, con reglas fijas
SON=[d for d in json.load(open('../sonidos/indice.json',encoding='utf-8')) if not d['estado'].startswith('descartado')]
def monta(D):
    F=[]; P=D['planos']; L=len(PAL); ev={}; cuenta={}
    def suena(fam):
        o=[d['nombre'] for d in SON if d['familia']==fam or re.sub(r'_\d+$','',d['nombre'])==fam]
        if not o: F.append(f'no hay ningun sonido {fam} en la libreria'); return None
        cuenta[fam]=cuenta.get(fam,-1)+1; return o[cuenta[fam]%len(o)]
    if P[0]['palabra']!=0: F.append('el primer plano tiene que empezar en la palabra 0')
    for x,y in zip(P,P[1:]):
        if y['palabra']<=x['palabra']: F.append(f"{y['nombre']}: su palabra tiene que ir despues de la del plano anterior")
    for x in P:
        x['nombre']=re.sub(r'\W','',''.join(c for c in unicodedata.normalize('NFD',x['nombre'].lower().replace(' ','_')) if ord(c)<128)) or 'plano'
        if not 0<=x['palabra']<L: F.append(f"{x['nombre']}: la palabra {x['palabra']} no existe")
        if x['nombre'][0].isdigit(): x['nombre']='p'+x['nombre']
    if len({x['nombre'] for x in P})<len(P): F.append('hay dos planos con el mismo nombre')
    if F: return None,F
    t0=[INI]+[round(max(PAL[x['palabra']-1][2],PAL[x['palabra']][1]-.08),2) for x in P[1:]]+[FIN]; planos={x['nombre']:t0[i] for i,x in enumerate(P)}; dib={}; prop={}; amb=[]
    pt=lambda i:PAL[i][1] if 0<=i<L else None
    for i,x in enumerate(P):
        nom,a,b=x['nombre'],t0[i],t0[i+1]; du=b-a; pz=x['pieza']; C=CAT['piezas'][pz]; d={'pieza':pz,'luz':x['luz']}
        if C.get('una_vez') and (pz in YA or pz in [y['pieza'] for y in P[:i]]): F.append(f'{nom}: "{pz}" ya salio en esta historia; usa otra pieza')
        if du<1.0: F.append(f'{nom} dura {du:.1f} s, muy poco')
        if du>3.9: F.append(f'{nom} dura {du:.1f} s, demasiado: partelo en dos planos')
        def evento(rol,t,son,**k):
            if not son: return None
            e=f'{nom}_{rol}'; ev[e]={'t':round(min(max(t,a+.04),b-.10),2),'son':son,**{c:v for c,v in k.items() if v is not None}}; return e
        for k in ['lugar','mundo','quien','copia','llega','disfraz','objeto']:
            if k in C['pide']+C['puede']:
                if x.get(k): d[k]=x[k]
                elif k in C['pide']: F.append(f'{nom} ({pz}): falta "{k}"')
        AC={y['accion']:y['palabra'] for y in x.get('acciones',[])}
        for k in AC:
            if k not in C['acciones']: F.append(f'{nom} ({pz}): no tiene la accion "{k}"; hay {list(C["acciones"])}')
        for rol,r in C['acciones'].items():
            w=pt(AC[rol]) if rol in AC else None; m=r.get('n',1); t=w if w is not None and a<=w<b else a+(r['seg'] if 'seg' in r else r['f']*du); ca=r.get('cada',0)
            if m>1: ca=min(ca,(b-.15-a-.1)/m); t=max(a+.06,min(t,b-.12-ca*(m-1)))
            if 'son' not in r: d[rol]=round(t,2); continue
            E=[evento(rol+(str(j+1) if m>1 else ''),t+ca*j,suena(r['son']),db=r.get('db'),tono=r.get('tono'),sostenido=r.get('sostenido')) for j in range(m)]; d[rol]=E if m>1 else E[0]
            if r.get('hasta_frase'):
                z=next((w[2] for w in PAL if w[2]>ev[E[0]]['t']+.3 and w[0][-1] in '.?!»'),None)
                if z: ev[E[0]]['hasta']=round(z,2)
        g=x.get('grupo') or []
        if pz=='grupo_marcha': d['quienes']=[[k,z] for k,z in zip(g,[[.02,-1.45],[-.52,-2.05],[.54,-2.05],[-.84,-1.10],[.88,-1.10]])]; d['quienes'] or F.append(f'{nom}: falta "grupo"')
        if pz=='se_comparan': d['rien']=[[k,z] for k,z in zip(g,[[.02,-2.2],[1.20,-1.75],[-1.35,-2.35]])]; d['rien'] or F.append(f'{nom}: falta "grupo", los que se rien')
        if pz=='rostro_y_llega' and x.get('quien') in HJ.get('llevan_bebe',[]): d['bebe']=True
        if pz=='queda_uno':
            y=dib.get(P[i-1]['nombre'],{}) if i else {}; d['caen']=y['caen'] if y.get('pieza')=='caen_montones' else [a-5]*8
        if pz=='vuelo' and d.get('mundo')=='puerto': d['camara']=[[0,[-30,30,-46],[4,0,10],1.15,.2],['inicio',[-8.5,8.2,-22],[1.5,.5,1],1.02,0,.85],[round(a+du*.6,2),[-5.2,6,-15.5],[1.2,.8,2],1.02,0,1.3]]
        if pz=='escena': escena(x,d,a,b,i,F,evento,suena,pt)
        dib[nom]=d; prop[nom]={'frase':' '.join(w[0] for w in PAL[x['palabra']:P[i+1]['palabra'] if i+1<len(P) else L]),'ve':x['ve'],'por_que':x['por_que'],'falta':x['falta'].strip()}
        if i and not any(abs(e['t']-a)<.2 for e in ev.values()): evento('corte',a,suena('fsh_corto'),db=-3)
        S=next(r['pon'] for r in HJ['ambientes'] if all(str((d if c!='luz' else x).get(c)) in v for c,v in r['si'].items()))
        for so,db in S:
            z=next((m for m in amb if m['son']==so and abs(m['a']-a)<.01),None)
            if z: z['a']=b
            else: amb.append({'son':so,'db':db,'de':a,'a':b})
    des=next((d[r] for d in dib.values() for r,z in CAT['piezas'][d['pieza']]['acciones'].items() if z.get('destello')),None)
    T={'nombre':q.toma,'estilo':q.estilo,'narracion':q.narracion,'guion':q.guion,'inicio':INI,'fin':FIN,**({'destello':des} if des else {}),'planos':planos,'eventos':dict(sorted(ev.items(),key=lambda e:e[1]['t'])),'dibujo':dib,'propuesta':prop,'ambientes':amb}
    return T,F
def mueve(p,o,a,b,w,j):
    """Gestos del cuerpo, iguales para cualquier historia. w = segundo de la palabra; si no cabe, cae al 40 % del plano."""
    h,du=p['hace'],b-a; w=w if w is not None and a+.25<w<b-.45 else a+max(.3,du*.4); C=[]; m=lambda t,v,d: C.append([round(t,2),v,d]) if t<b-.12 else None; s=1 if j%2 else -1
    if h=='postura_de_atleta':
        m(a+.22,{'sent':.58,'L':[-.40,.95,.34],'R':[.40,.95,.34],'Lg':0,'Rg':0,'hom':.5},.26)
        for i in range(8): m(a+.75+.42*i,{'sent':.44 if i%2==0 else .60,'yaw':.10*(-1)**i},.30)
    elif h=='se_inclina': m(w-.12,{'ade':.12,'drop':34,'pitch':-.10,'eye':.55,'brow':.9},.26); m(w+.65,{'ade':.05,'drop':8,'yaw':.16*s,'eye':.85},.34)
    elif h=='se_sobresalta': m(w-.06,{'drop':-34,'hom':1.4,'ade':-.06,'eye':1.25,'brow':-.8,'lift':.9,'mouth':7,'L':[-.30,1.16,.28],'R':[.30,1.16,.28],'Lg':1,'Rg':1},.15); m(w+.34,{'drop':18,'hom':.6,'yaw':.14*s},.28)
    elif h in('senala_izquierda','senala_derecha'):
        g=o.get('_g',0); X=.95 if h=='senala_derecha' else -.95; lx,lz=X*math.cos(g)-.3*math.sin(g),X*math.sin(g)+.3*math.cos(g); L='R' if lx>0 else 'L'; r=lambda k:[round((.22 if lx>0 else -.22)+lx*k,3),1.27,round(lz*k+.04,3)]
        m(w-.16,{L:r(.50),L+'g':4,'yaw':round((.35 if lx>0 else -.35),2),'brow':.7},.22); m(w+.45,{L:r(.42)},.16); m(w+.65,{L:r(.52),'yaw':round((-.12 if lx>0 else .12),2)},.18)
    elif h=='suspira': m(a+.18,{'hom':1.1,'drop':-16,'pitch':.04},.34); m(max(a+.6,w),{'hom':-1.0,'drop':52,'pitch':-.36,'eye':.42,'par':.35,'brow':-.8,'mouth':7},.36); m(max(a+.6,w)+.6,{'yaw':.18*s,'mouth':2},.4)
    elif h=='se_seca_la_frente': m(w-.25,{'R':[.17,1.66,.20],'Rg':1,'Ra':-.5,'sweat':1,'eye':.5,'pitch':.06},.24); m(w+.12,{'R':[-.09,1.66,.22]},.30); m(w+.55,{'R':[.38,.80,.12],'Ra':0,'Rg':0,'eye':.8,'sweat':.6},.26)
    elif h=='mueve_el_cuello': m(a+.2,{'tilt':-.30,'hom':.6,'eye':.4},.26); m(a+.62,{'tilt':.30},.26); m(max(a+1.05,w),{'tilt':0,'hom':.2,'brow':1,'eye':.72,'ade':.06,'drop':10},.20)
    elif h=='habla':
        for i in range(6): m(a+.15+.42*i,{('R' if i%2 else 'L'):[.30 if i%2 else -.30,1.12,.34],('L' if i%2 else 'R'):[-.36 if i%2 else .36,.84,.20],'Lg':1,'Rg':1,'ade':.04*(i%2)},.24)
    elif h=='quieto': m(w-.1,{'yaw':.20*s,'ade':.05,'drop':14,'tilt':-.05*s},.32); m(w+.8,{'yaw':-.06*s,'drop':0,'ade':.02},.4)
    if C: o['claves']=C
def escena(x,d,a,b,i,F,evento,suena,pt):
    nom=x['nombre']; PE=x.get('personas') or []; du=b-a; r2=lambda v:round(v,3); d['lugar']=x.get('lugar') or CAT['lugares'][0]; esc=lambda k:CAT['personajes'][k]['esc']
    if not PE: F.append(f'{nom} (escena): faltan "personas"'); return
    si=[p['sitio'] for p in PE]
    if len(set(si))<len(si): F.append(f'{nom}: dos personas en el mismo sitio')
    if len({p['quien'] for p in PE})<len(PE): F.append(f'{nom}: una persona sale dos veces')
    andan=[p for p in PE if 'caminando' in p['hace']]; van=any(p['hace']=='se_va_caminando' for p in PE); pasos=[]
    if andan:
        m=max(3,min(6,int((du-.3)/.36))); ca=min(.36,(du-.35)/m); pasos=[evento(f'paso{j+1}',a+.2+ca*j,suena('paso_bota_madera'),db=-j if van else -m+1+j) for j in range(m)]
    del_=[p for p in PE if not p['sitio'].startswith('atras')]; X={'izquierda':-.46,'centro':0,'derecha':.46}
    if len(del_)==3 or van: X={'izquierda':-.85,'centro':0,'derecha':.85}
    if len(del_)==1: X={k:0 for k in X}
    pos={}
    for p in PE:
        s=p['sitio']; atr=s.startswith('atras'); pos[p['quien']]=[{'atras_izquierda':-.95,'atras_centro':0,'atras_derecha':.95}[s] if atr else X[s],0,(-2.1 if atr else -1)-(2.2 if van else 0)-(.35 if s=='centro' and len(del_)==3 else 0)]
    C=[]
    for j,p in enumerate(PE):
        g={'camara':0,'izquierda':-.9,'derecha':.9,'espaldas':3.1416}[p['mira']]; o={'quien':p['quien'],'en':[r2(v) for v in pos[p['quien']]],'vida':j+1,'pose':{**GESTOS[p['gesto']],'px':{'izquierda':-.4,'derecha':.4}.get(p['mira'],0)}}
        o['_g']=g
        if p['hace']=='se_va_caminando': g=3.1416
        if p['hace']=='llega_caminando': g=0
        if 'caminando' in p['hace']: o['pasos']=pasos
        if p['hace']=='brazos_cruzados': o['cruzado']=True
        mueve(p,o,a,b,pt(p.get('mueve_en',-1)),j)
        if p['hace']=='habla':
            u,v=pt(p.get('habla_desde',-1)),p.get('habla_hasta',-1)
            if u is None or pt(v) is None: F.append(f'{nom}: {p["quien"]} habla, pero falta desde y hasta que palabra')
            else: o['habla']=[u,PAL[v][2]]
        if p['hace']=='cruza_brazos':
            u=pt(p.get('cruza_en',-1)); u=u if u and a+.2<u<b-.3 else a+du*.4; e=evento(f'cruza{j or ""}',u,suena('fsh_abrigo'),db=2); o['claves']=[[e+'-0.12',{'L':[.155,1.0,.265],'R':[-.165,1.03,.235]},.24]]
        if p['hace'] in('niega','asiente'):
            k='yaw' if p['hace']=='niega' else 'pitch'; o['claves']=[[round(a+.35+.24*j_,2),{k:(.42 if k=='yaw' else .3)*(1 if j_%2 else -1)*(j_<5)},.24] for j_ in range(6) if .35+.24*j_<du-.1]
        if p.get('lleva')=='bebe': o['bebe']=True; g=0
        o.pop('_g',None)
        if g: o['giro']=g
        C.append(o)
    C.sort(key=lambda o:o['en'][2]); d['cosas']=C
    if d['lugar']=='cuarto' and x['luz']=='vela' and not andan: C+=[{'objeto':'mesa','medidas':[.78,-.35,.1,3]},{'objeto':'vela','medidas':[r2(.62 if len(del_)==1 else 0),.78,-.12]}]
    # camara: distancia que hace falta para que quepan todos; la cabeza queda en el tercio de arriba, lejos del subtitulo
    AD=del_ or PE; xs=[pos[p['quien']][0] for p in AD]; cx=sum(xs)/len(xs); an=(max(xs)-min(xs))/2+.42; z=max(pos[p['quien']][2] for p in AD); alto=max(1.5*esc(p['quien']) for p in AD); todo=an/.5*1.05; base={'general':2.3,'medio':1.55,'cara':1.0}[x.get('encuadre','medio')]; D1=max(base,todo if len(AD)>1 else 0); sen=[(-1 if 'izq' in p['hace'] else 1) for p in PE if p['hace'].startswith('senala')] if len(AD)==1 else []
    if sen: cx+=.30*sen[0]; D1=max(D1,1.75) # el que senala deja ver lo que senala
    lado=.25*(-1 if i%2 else 1)
    cam=lambda cx,di,l,g,t,du_:[t,[r2(cx+l),r2(alto+.03),r2(z+di)],[r2(cx),r2(alto-.17*di),r2(z)],1.05,g,du_]
    foco=x.get('enfoca') if x.get('enfoca') in pos else (PE[0]['quien'] if len(PE)==1 else None)
    if van: d['camara']=[[0,[.5,.5,z+4.7],[0,.9,z+1.7],1.0,.05],['inicio+0.1',[r2(lado),1.4,z+4.8],[0,1.05,z+1],1.0,0,.6],[r2(a+du*.55),[0,2.0,z+4.6],[0,.75,z],1.05,0,.45]]; return
    if any(p['hace']=='llega_caminando' for p in PE): D1=max(D1,1.9)
    K=[cam(cx,D1*1.35,lado*2,.03,0,0)[:5],cam(cx,D1,lado,0,'inicio',.4)]; t=pt(x.get('acento',-1)); t=t if t and a+.6<t<b-.4 else a+du*.55
    if du>1.5:
        if foco and foco in [p['quien'] for p in AD] and len(AD)>1 and x.get('encuadre')=='cara':
            fx=pos[foco][0]; K.append(cam(fx,1.0,0,0,r2(t-.1),.35))
        else: K.append(cam(cx,max(D1*.78,todo if len(AD)>1 else 1.5 if sen else .95),-lado*.4,0,r2(t-.1),.4))
        evento('acerca',t-.1,suena('fsh_corto'),db=-4)
    d['camara']=K
def guarda(T):
    os.makedirs(HI+'/tomas/'+q.toma,exist_ok=True); j=lambda v:json.dumps(v,ensure_ascii=False); gr=lambda k:f' "{k}":{{\n'+',\n'.join(f'  {j(a)}:{j(b)}' for a,b in T[k].items())+'}'
    cab=' '+j({k:v for k,v in T.items() if k not in('planos','eventos','dibujo','propuesta','ambientes')})[1:-1]
    open(f'{HI}/tomas/{q.toma}/toma.js','w',encoding='utf-8').write('const TOMA={\n'+',\n'.join([cab,f' "planos":{j(T["planos"])}',gr('eventos'),gr('dibujo'),gr('propuesta'),f' "ambientes":{j(T["ambientes"])}'])+'\n};\n')
def prueba():
    r=subprocess.run([sys.executable,'-X','utf8','hacer.py','--historia',q.historia,'--toma',q.toma,'--solo-lista'],capture_output=True,encoding='utf-8'); s=r.stdout+r.stderr
    return ([] if 'completa' in s else [l[2:] for l in s.splitlines() if l.startswith('- ')] or [s[-300:]]),[l[18:] for l in s.splitlines() if l.startswith('AVISO')]
if __name__=='__main__':
    f=f'{HI}/tomas/{q.toma}/toma.js'
    if os.path.exists(f) and '"aprobada": true' in LEE(f): sys.exit(f'{q.toma} ya esta aprobada; usa otro nombre.')
    D=json.load(open(q.propuesta,encoding='utf-8')) if q.propuesta else lector(); mejor=None
    for vuelta in range(3):
        J=json.loads(json.dumps(D)); T,F=monta(J); av=[]
        if not F: guarda(T); F,av=prueba()
        print(f'vuelta {vuelta+1}: {len(F)} fallas, {len(av)} avisos de encuadre'); [print('  -',m) for m in F+av]
        if not F and (mejor is None or len(av)<len(mejor[1])): mejor=(T,av,D)
        if not F and not av or q.propuesta or vuelta==2: break
        D=lector('\n\nTU PROPUESTA ANTERIOR:\n'+json.dumps(D,ensure_ascii=False)+'\n\nEL PROGRAMA ENCONTRO ESTO. Corrigelo y devuelve la propuesta completa; no cambies lo que ya esta bien:\n- '+'\n- '.join(F+av))
    if not mejor: sys.exit('No quedo una propuesta valida. Revisa las fallas de arriba.')
    T,av,D=mejor; guarda(T); b=f'{HI}/tomas/{q.toma}/'; json.dump(D,open(b+'propuesta.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    nav(f'{q.toma}&w=230&tablero=1','--hide-scrollbars',f'--window-size=1560,{60+580*math.ceil(len(T["planos"])/3)}',f'--screenshot={A}/{b}tablero.png')
    for i,(k,p) in enumerate(T['propuesta'].items()): print(f"{i+1}. {T['planos'][k]:.2f} {T['dibujo'][k]['pieza']}: {p['frase']} -> {p['ve']}"+(f"  FALTA: {p['falta']}" if p['falta'] else ''))
    print('Tablero para aprobar:',b+'tablero.png')
