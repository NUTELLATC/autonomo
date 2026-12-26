"""Mezcla la voz con los efectos de toma.js. Pone el GOLPE de cada sonido (no su inicio) en el tiempo del evento.
Uso interno: python mezcla.py toma.js salida.wav   (necesita numpy; hacer.py ya usa el Python de Blender)"""
import sys,os,json,subprocess,wave,numpy as np
from concurrent.futures import ThreadPoolExecutor
R=48000; toma,sal=sys.argv[1:3]; A=os.path.dirname(os.path.abspath(__file__)); s=open(toma,encoding='utf-8').read(); T=json.loads(s[s.index('{'):s.rindex('}')+1])
LIB=os.path.normpath(os.path.join(A,'..','sonidos')); I={d['nombre']:d for d in json.load(open(LIB+'/indice.json',encoding='utf-8'))}
def lee(f,*x): return np.frombuffer(subprocess.run(['ffmpeg','-v','error',*x,'-i',f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(np.float64)
def media(x,n):   # promedio de n vecinos con suma acumulada: igual que np.convolve(x,np.ones(n)/n,'same'), sin recorrer n veces
    if n>len(x): return np.convolve(x,np.ones(n)/n,'same')
    c=np.r_[0.,np.cumsum(x)]; i=np.arange(len(x))+(n-1)//2+1; return (c[np.minimum(i,len(x))]-c[np.maximum(i-n,0)])/n
def env(x,ms): n=max(1,int(R*ms/1000)); return np.sqrt(np.maximum(media(x**2,n),0)+1e-12)
dB=lambda a:20*np.log10(max(a,1e-9)); L=lambda d:10**(d/20)
N=round((T['fin']-T['inicio'])*R); voz=lee(os.path.join(A,T['narracion']),'-ss',str(T['inicio']),'-t',str(T['fin']-T['inicio'])); voz=np.pad(voz,(0,max(0,N-len(voz))))[:N]
ev=env(voz,30); habla=ev>ev.max()*.06; nv=np.sqrt((voz[habla]**2).mean()); voz*=L(-20)/nv; ev*=L(-20)/nv; nv=L(-20)
# agacha: cuanto bajan los efectos cuando hay voz (0 a 1, con subida y bajada suaves)
hb=habla.copy(); bo=np.flatnonzero(np.diff(np.r_[0,hb.astype(int),0])); [hb.__setitem__(slice(bo[j],bo[j+1]),True) for j in range(1,len(bo)-1,2) if bo[j+1]-bo[j]<.22*R]   # no suelta en huecos de menos de 0.22 s
act=media(hb.astype(float),int(.09*R)); act=np.clip(act*1.6,0,1)
BAJA,PISO=float(T.get('agacha_db',11)),float(T.get('efecto_db',-3))
with ThreadPoolExecutor(4) as _e: LEIDO=dict(zip(_f:=sorted({I[e['son']]['archivo'] for e in [*T['eventos'].values(),*T.get('ambientes',[])] if e['son'] in I}),_e.map(lambda f:lee(os.path.join(LIB,f)),_f)))
bus=np.zeros(N); sint={}
for n,e in T['eventos'].items():
    if e['son'] not in I: sys.exit(f"El sonido «{e['son']}» no esta en la libreria (evento {n}).")
    d=I[e['son']]; x=LEIDO[d['archivo']].copy(); k=e.get('tono',1)
    if k!=1: x=np.interp(np.arange(0,len(x),k),np.arange(len(x)),x)
    X=np.fft.rfft(x); fr=np.fft.rfftfreq(len(x),1/R); P=abs(X)**2
    if (P*fr).sum()/P.sum()<450: x=np.fft.irfft(X*(1+(L(7)-1)*np.clip((fr-250)/400,0,1)),len(x))   # muy grave: se le da brillo para que se oiga en un celular
    g=d['golpe']/k; x=x/env(x,20).max()*nv*L(PISO+e.get('db',0)); f=int(.006*R); fa=f if g>.02 else 24; x[:fa]*=np.linspace(0,1,fa); x[-f:]*=np.linspace(1,0,f)
    if 'hasta' in e: q=max(1,round((e['hasta']-e['t']+g)*R)); w=round(.08*R); x=x[:q].copy(); w=min(w,len(x)); x[-w:]*=np.linspace(1,0,w)   # se corta ahi
    i=round((e['t']-T['inicio']-g)*R); a,b=max(i,0),min(i+len(x),N)
    if b>a:
        y=x[a-i:b-i]*10**(-BAJA*act[a:b]/20); bus[a:b]+=y; z=env(y,5); soplo=d['familia'].startswith(('fsh','canon'))
        p=int(z.argmax()) if soplo else int(np.argmax(z>z.max()*.5)); sint[n]={'t':T['inicio']+(a+p)/R,'db':round(dB(z.max()),1)}   # donde y cuanto suena de verdad, ya agachado
cama=np.zeros(N)
for m in T.get('ambientes',[]):
    x=LEIDO[I[m['son']]['archivo']]; x=np.tile(x,N//len(x)+1)[:N]; tt=np.arange(N)/R+T['inicio']; cama+=x/np.sqrt((x**2).mean())*nv*L(m['db'])*np.clip((tt-m.get('de',-9))/.15+.5,0,1)*np.clip((m.get('a',1e9)-tt)/.15+.5,0,1)
cama*=10**(-4*act/20); q=int(.25*R); cama[:q]*=np.linspace(0,1,q); cama[-q:]*=np.linspace(1,0,q)
mez=(voz+bus+cama)*L(4); q=abs(mez); m=np.where(q>.6,np.sign(mez)*(.6+.24*np.tanh((q-.6)/.24)),mez)
def esc(f,x):
    with wave.open(f,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
b=sal[:-4]; esc(sal,m); esc(b+'_voz.wav',voz); esc(b+'_efectos.wav',bus)
ef=env(bus+cama,30); r=[dB(np.sqrt((voz[j:j+R//4]**2).mean()))-dB(np.sqrt(((bus+cama)[j:j+R//4]**2).mean())) for j in range(0,N-R//4,R//8) if habla[j:j+R//4].mean()>.7]
json.dump({'golpes':sint,'voz_sobre_efectos_db':{'minimo':round(min(r),1),'mediana':round(float(np.median(r)),1)},'pico_db':round(dB(abs(m).max()),1)},open(b+'_niveles.json','w'))
