# crear.sh: hace el icono con personaje.webp y lentes dibujados. Uso: bash icono/crear.sh  -> icono/icono.png y autonomo.ico
D="$(cygpath -m "$(cd "$(dirname "$0")" && pwd)")"; T="$(cygpath -m "$(mktemp -d)")"; PY=$(ls /c/Program\ Files/Blender\ Foundation/*/*/python/bin/python.exe | tail -1)
"$PY" -X utf8 - "$D" "$T" <<'P'
import sys,base64
D,T=sys.argv[1:];h=open(D+'/icono.html',encoding='utf-8').read().replace('@@IMG@@','data:image/webp;base64,'+base64.b64encode(open(D+'/personaje.webp','rb').read()).decode());open(T+'/i.html','w',encoding='utf-8').write(h)
P
"/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --hide-scrollbars --default-background-color=00000000 --user-data-dir="$T/p" --window-size=512,512 --virtual-time-budget=8000 --screenshot="$D/icono.png" "file:///$T/i.html" 2>/dev/null
for n in 16 24 32 48 64 128 256; do ffmpeg -v error -y -i "$D/icono.png" -vf "scale=$n:$n:flags=lanczos,format=rgba" "$T/i$n.png"; done
"$PY" - "$D" "$T" <<'P'
import sys,struct
D,T=sys.argv[1:];N=[16,24,32,48,64,128,256];B=[open(f'{T}/i{n}.png','rb').read() for n in N];o=6+16*len(N);h=struct.pack('<HHH',0,1,len(N))
for n,d in zip(N,B): h+=struct.pack('<BBBBHHII',n%256,n%256,0,0,1,32,len(d),o);o+=len(d)
open(D+'/../autonomo.ico','wb').write(h+b''.join(B))
P
ffmpeg -v error -y -f lavfi -i color=0x202020:700x530 -i "$D/icono.png" -i "$T/i64.png" -i "$T/i32.png" -i "$T/i24.png" -filter_complex "[0][1]overlay=8:8[a];[a][2]overlay=570:20[b];[b][3]overlay=586:120[c];[c][4]overlay=590:190" -frames:v 1 "${1:-$T/ver.png}"
