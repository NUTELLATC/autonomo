# uso: foto.sh <pagina> <parametros> <ancho,alto> <salida.png>
B="$(cygpath -m "$(cd "$(dirname "$0")" && pwd)")"
P=$(mktemp -d)
"/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --disable-gpu --hide-scrollbars --user-data-dir="$(cygpath -m $P)" --window-size=$3 --virtual-time-budget=20000 --screenshot="$(cygpath -m "$4")" "file:///$B/base/$1#historia=diamante&toma=pregunta&$2" 2>&1 | tail -1
