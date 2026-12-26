# a_icono.sh imagen_1024.png version color_borde : recorta la imagen y crea icono_<version>.png y autonomo_<version>.ico. En tamaños pequeños acerca la cara.
cd "$(dirname "$0")"; T="$(cygpath -m "$(mktemp -d)")"; PY=$(ls /c/Program\ Files/Blender\ Foundation/*/*/python/bin/python.exe | tail -1)
P="pad=1024:1084:0:60,format=yuv444p,fillborders=top=60:mode=mirror"
uno(){ ffmpeg -v error -y -i "$1" -vf "$P,crop=$2,scale=512:512:flags=lanczos" "$T/$3.png"; echo "<body style='margin:0;background:transparent'><svg width='512' height='512' style='display:block'><clipPath id='r'><rect x='12' y='12' width='488' height='488' rx='108'/></clipPath><image href='$3.png' width='512' height='512' clip-path='url(#r)'/><rect x='12' y='12' width='488' height='488' rx='108' fill='none' stroke='$4' stroke-width='$5'/></svg></body>" > "$T/$3.html"
"/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --hide-scrollbars --default-background-color=00000000 --user-data-dir="$T/p$3" --window-size=512,512 --screenshot="$T/o$3.png" "file:///$T/$3.html" 2>/dev/null; }
uno "$1" 1000:1000:0:22 g "$3" 9 & uno "$1" 610:610:185:38 c "$3" 16 & wait
for n in 16 24 32 48 64 128 256; do f=g; [ $n -le 48 ] && f=c; ffmpeg -v error -y -i "$T/o$f.png" -vf "scale=$n:$n:flags=lanczos,format=rgba" "$T/i$n.png"; done
"$PY" - "$T" "$2" <<'P'
import sys,struct
T,V=sys.argv[1:];N=[16,24,32,48,64,128,256];B=[open(f'{T}/i{n}.png','rb').read() for n in N];o=6+16*len(N);h=struct.pack('<HHH',0,1,len(N))
for n,d in zip(N,B): h+=struct.pack('<BBBBHHII',n%256,n%256,0,0,1,32,len(d),o);o+=len(d)
open(f'autonomo_{V}.ico','wb').write(h+b''.join(B))
P
cp "$T/og.png" icono_$2.png; cp icono_$2.png icono.png; cp autonomo_$2.ico ../autonomo.ico
[ -n "$4" ] && ffmpeg -v error -y -f lavfi -i color=0x202020:700x530 -i icono_$2.png -i "$T/i48.png" -i "$T/i32.png" -i "$T/i24.png" -filter_complex "[0][1]overlay=8:8[b];[b][2]overlay=570:20[c];[c][3]overlay=578:120[d];[d][4]overlay=582:200" -frames:v 1 "$4"
