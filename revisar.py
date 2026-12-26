"""Mide el video terminado: cortes en su cuadro, sonido en su tiempo, voz por encima, cuadros vacios. Lo llama hacer.py."""
import sys,json,subprocess,wave,numpy as np
toma,vid,D=sys.argv[1:4]; s=open(toma,encoding='utf-8').read(); T=json.loads(s[s.index('{'):s.rindex('}')+1]); FPS=24; I=T['inicio']; F=[]
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',vid,'-vf','crop=iw:ih*.62:0:0,scale=90:100','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,100,90).astype(float)
N=round((T['fin']-I)*FPS)
if len(v)!=N: F.append(f'faltan cuadros: {len(v)} de {N}')
dif=np.abs(np.diff(v,axis=0)).mean((1,2)); med=np.median(dif); vac=[i for i in range(len(v)) if v[i].std()<4 and abs(i/FPS+I-T['eventos'].get(T.get('destello','disparo'),{'t':-9})['t'])>.12]
if vac: F.append(f'cuadros casi vacios: {vac[:10]}')
cor={}
for n,t in list(T['planos'].items())[1:]:
    k=int(np.ceil((t-I)*FPS-1e-6)); z=dif[max(0,k-3):k+3]; j=int(z.argmax())+max(0,k-3)+1; cor[n]=j-k; aqui=dif[k-1]
    # puede haber un latigazo de camara antes del corte: lo que importa es que en su cuadro exacto haya un salto claro
    if abs(j-k)>1 and aqui<4*med: F.append(f'corte {n}: no hay salto en su cuadro (el mas fuerte cae a {j-k})')
def wav(f):
    with wave.open(f) as w: return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
R=48000; z=json.load(open(D+'/mezcla_niveles.json')); G=z.pop('golpes'); des={}
for n,x in T['eventos'].items():
    if n not in G: F.append(f'sonido {n}: no entro en la mezcla'); continue
    d=(G[n]['t']-x['t'])*1000; des[n]=round(d)
    if abs(d)>42 and not x.get('sostenido'): F.append(f'sonido {n}: su golpe cae a {d:.0f} ms de la accion')
    if G[n]['db']<-46: F.append(f'sonido {n}: casi no se oye ({G[n]["db"]} dB)')
m=wav(D+'/mezcla.wav'); fin=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',vid,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float); n=min(len(m),len(fin),R*10); c=np.fft.irfft(np.fft.rfft(fin[:n],2*n)*np.conj(np.fft.rfft(m[:n],2*n))); k=int(c.argmax()); k=k-2*n if k>n else k; des_v=k/R*1000
if abs(des_v)>42: F.append(f'el audio del video va corrido {des_v:.0f} ms')
if z['voz_sobre_efectos_db']['minimo']<6: F.append(f"la voz queda solo {z['voz_sobre_efectos_db']['minimo']} dB por encima en algun punto")
q=[i for i in range(len(dif)-36) if dif[i:i+36].max()<.35]
if q: F.append(f'imagen casi quieta 1.5 s desde {q[0]/FPS+I:.1f} s')
print(json.dumps({'cortes_en_cuadros':cor,'sonido_vs_accion_ms':des,'audio_del_video_ms':round(des_v),**z,'fallas':F},ensure_ascii=False))
