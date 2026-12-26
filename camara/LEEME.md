# camara: borrador editado desde clips en bruto

Le das una carpeta con clips y entrega un borrador en 480. Todo se hace en esta computadora, sin internet y sin créditos. Tus originales solo se leen.

## Cómo se usa

**Fácil:** arrastra la carpeta encima de `Editar carpeta.bat`.

**Con opciones (PowerShell, desde esta carpeta):**

```powershell
$py = (Get-Item "C:\Program Files\Blender Foundation\Blender *\*\python\bin\python.exe" | Select-Object -Last 1).FullName
& $py -X utf8 editar.py "C:\ruta\de\los\clips" --formato vertical --duracion 30 --musica "C:\ruta\cancion.mp3" --estilo energetico
```

| Opción | Qué hace | Si no la pones |
|---|---|---|
| `--formato` | `vertical` u `horizontal` | Como estén la mayoría de los clips |
| `--duracion` | Segundos | 40 % del material, entre 6 y 30 s |
| `--musica` | Corta en los golpes de la canción | Ritmo del estilo y sonido de los clips |
| `--estilo` | `"cine tranquilo"`, `energetico` o `documental` | `cine tranquilo` |
| `--clips` | Solo algunos: `C0001,C0004` | Todos los de la carpeta |
| `--girar` | `izquierda`, `derecha` o `auto`, para clips grabados con la cámara de lado | No gira; te avisa si lo sospecha |

## Qué entrega

En `salidas/`, siempre con un número nuevo:

- `<carpeta>_<estilo>_480_v1.mp4`: el borrador.
- `<carpeta>_<estilo>_480_v1.json`: cada corte, de qué clip salió y por qué. También dice qué clips no usó, los avisos y si pasó la revisión (`aprobado`).

## Color

- **S-Log3:** lo convierte a color normal (Rec.709) con la fórmula de Sony. Lo reconoce por los datos de la cámara, en el `.XML` o dentro del video.
- **Video normal:** corrección ligera.
- **Perfil desconocido u otro log (Canon, HLG):** no toca el color y te avisa.

## Cambiar un estilo

Abre `estilos.json`: duración de planos, contraste, color y fundidos. Puedes copiar un estilo y ponerle otro nombre.

## Límites

- Mide nitidez, luz y movimiento. No entiende caras, gestos ni la historia.
- "Posible voz" es una estimación: también se activa con música de fondo y no sabe qué se dice.
- La primera vez tarda, porque mira cada clip completo. Luego usa lo guardado en `cache/`.

Prueba general: `& $py -X utf8 pruebas.py` (usa clips inventados).
