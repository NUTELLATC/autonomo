"""Los dos cerebros de Autonomo: Claude y Codex. Los dos usan tus planes, con la sesion que ya tienes abierta; nunca una clave de pago.
piensa(pedido, esquema, orden) -> (respuesta, quien). Prueba en ese orden; si uno falla o llego a su limite, contesta el otro.
Ninguno puede tocar archivos: solo devuelven datos y el programa los comprueba."""
import json,os,shutil,subprocess,tempfile,time
NOMBRE={'claude':'Claude','codex':'Codex'}; ORDEN={'ambos':['claude','codex'],'claude':['claude'],'codex':['codex']}
DESCANSO=15*60; CAIDO={}   # quien fallo y cuando: no se le insiste en 15 minutos
class SinCerebro(Exception): pass
def _entorno(): return {k:v for k,v in os.environ.items() if k not in ('OPENAI_API_KEY','CODEX_API_KEY','ANTHROPIC_API_KEY','ANTHROPIC_AUTH_TOKEN')}
def _corre(c,pedido,limite):
    if not shutil.which(c[0]): raise RuntimeError('no esta instalado')
    return subprocess.run([shutil.which(c[0]),*c[1:]],input=pedido,capture_output=True,encoding='utf-8',errors='replace',cwd=tempfile.mkdtemp(prefix='cerebro_'),timeout=limite,env=_entorno())
def _claude(pedido,esq,limite,modelo):
    r=_corre(['claude','-p','--model',modelo,'--tools','','--safe-mode','--no-session-persistence','--output-format','json','--json-schema',json.dumps(esq)],pedido,limite)
    try: j=json.loads(r.stdout); return j.get('structured_output') or json.loads(j['result'])
    except Exception: raise RuntimeError((r.stdout+r.stderr).strip()[-300:] or 'no contesto')
def _estricto(e):
    """Codex exige que todo dato sea obligatorio: los opcionales pasan a poder ser null, y luego se quitan"""
    if e.get('type')=='object':
        q=set(e.get('required',[])); return {**e,'properties':{k:_estricto(v) if k in q else {'anyOf':[_estricto(v),{'type':'null'}]} for k,v in e['properties'].items()},'required':list(e['properties']),'additionalProperties':False}
    return {**e,'items':_estricto(e['items'])} if e.get('type')=='array' else e
def _sin_null(v): return {k:_sin_null(x) for k,x in v.items() if x is not None} if isinstance(v,dict) else [_sin_null(x) for x in v] if isinstance(v,list) else v
def _codex(pedido,esq,limite,modelo):
    d=tempfile.mkdtemp(prefix='codex_'); f,o=d+'/esquema.json',d+'/respuesta.json'; open(f,'w',encoding='utf-8').write(json.dumps(_estricto(esq)))
    r=_corre(['codex','exec','--ephemeral','--ignore-user-config','--ignore-rules','--skip-git-repo-check','--sandbox','read-only','--web-search','disabled','--no-subagents','--color','never','--output-schema',f,'-o',o,'-'],'Contesta solo con los datos pedidos. No uses comandos ni archivos.\n\n'+pedido,limite)
    try: return _sin_null(json.loads(open(o,encoding='utf-8').read()))
    except Exception: raise RuntimeError((r.stdout+r.stderr).strip()[-300:] or 'no contesto')
MANDA={'claude':_claude,'codex':_codex}
def piensa(pedido,esquema,orden=('claude','codex'),limite=300,modelo='sonnet',dice=print):
    F=[]
    for n in orden:
        if time.time()-CAIDO.get(n,-1e9)<DESCANSO: F.append(f'{NOMBRE[n]}: descansando'); continue
        t=time.time()
        try: d=MANDA[n](pedido,esquema,limite,modelo); CAIDO.pop(n,None); dice(f'  Penso {NOMBRE[n]} ({time.time()-t:.0f} s)'); return d,n
        except Exception as e:
            CAIDO[n]=time.time(); m='tardo demasiado' if isinstance(e,subprocess.TimeoutExpired) else str(e); F.append(f'{NOMBRE[n]}: {m}'); dice(f'  {NOMBRE[n]} no pudo contestar'+('; sigue el otro.' if n!=orden[-1] else '.'))
    raise SinCerebro(' | '.join(F))
if __name__=='__main__':   # prueba corta de los dos: python -X utf8 cerebro.py
    from concurrent.futures import ThreadPoolExecutor
    E={'type':'object','properties':{'suma':{'type':'integer'},'nota':{'type':'string'}},'required':['suma'],'additionalProperties':False}
    def p(n):
        t=time.time()
        try: d,_=piensa('Cuanto es 17+25? Pon el total en suma.',E,[n],120,dice=lambda *x:0); return f"{NOMBRE[n]}: {'funciona' if d.get('suma')==42 else 'contesto raro '+str(d)} ({time.time()-t:.0f} s)"
        except SinCerebro as e: return str(e)
    print('\n'.join(ThreadPoolExecutor(2).map(p,MANDA)))
