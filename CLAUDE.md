# Autónomo

Convierte un guion y una voz grabada en un video animado vertical, en esta computadora y sin gastar créditos de Higgsfield ni ElevenLabs. Meta: que haga videos solo; yo solo digo "Está bien" o "No está bien". Nació de una copia de `../programa_v4`, que queda intacto. Háblame en español sencillo.

`METODO.md` explica el uso y qué falta. Léelo antes de cambiar algo.

## Dónde está cada cosa

| Archivo | Qué hace |
|---|---|
| `Autonomo.cmd` | **Doble clic: enciende todo.** Abre la pantalla y deja trabajando `autonomo.py` |
| `autonomo.py` | El jefe: hace borradores en 480, lee mis respuestas, pasa a 1080 lo aprobado y corrige lo rechazado con mi nota |
| `cerebro.py` | Conecta con Claude y con Codex, con la sesión y el plan de cada uno. Si uno falla o llega a su límite, contesta el otro. Ejecutarlo solo prueba los dos |
| `pantalla/` | La página para aprobar o rechazar. Guarda en `decisiones.json` |
| `dibujante.mjs` | Dibuja con la tarjeta gráfica: 3 navegadores que se reparten tandas de 8 cuadros |
| `memoria/` | Cuadros, mezclas y escuchas ya hechos. Se puede borrar: se vuelve a crear. Tope 3 GB |
| `estado.json` | Qué respuestas ya atendió y qué no pudo corregir |
| `investigador/` | Agente que estudia estilos y deja propuestas. Corre solo cada 6 horas. Experimenta en `../taller_investigador/`, con sus propias reglas |
| `camara/` | Edita solo material grabado con cámara |
| `proponer.py` | Lee el guion, propone los planos y deja `tablero.png` para aprobar. Usa Claude o Codex con mis planes |
| `hacer.py` | Hace la toma completa: dibuja, mezcla, pone subtítulos, monta y revisa |
| `motor.js` | Cámara 3D, personas y dibujo básico |
| `piezas.js` | Objetos, luces y tiempos comunes |
| `planos.js` | Planos, lugares y acciones que una toma pide por su nombre |
| `estilos.js` | Estilos de color, línea y papel |
| `luz.js` | Estilo `contraluz`: un color por lugar, filo de luz y sombra en el suelo. Solo se enciende con `"estilo": "contraluz"` en la toma; los colores van en `CONTRALUZ`, en `historia.js` |
| `pinta.js`, `dibuja.html` | Pintan cada cuadro en Edge o Chrome sin ventana |
| `mezcla.py`, `voz.py`, `revisar.py` | Sonido, palabras de la voz y revisión automática |
| `historias/<nombre>/` | Lo propio de cada historia: guion, personajes, tomas y videos |

Lo que sirve para todas las historias va en la raíz. Lo de una sola historia va en su carpeta.

## Comandos (PowerShell, desde esta carpeta)

`python` a secas no funciona en esta computadora. Usa el de Blender:

```powershell
$py = (Get-Item "C:\Program Files\Blender Foundation\Blender *\*\python\bin\python.exe" | Select-Object -Last 1).FullName
& $py -X utf8 hacer.py --historia diamante --toma pregunta --ancho 480 --solo-lista
& $py -X utf8 hacer.py --historia diamante --toma pregunta --ancho 480
```

- El primero solo comprueba que la toma esté completa. Tarda unos 4 segundos. Úsalo después de cada cambio.
- El segundo hace el borrador completo en 480 y guarda un número de versión nuevo.
- `--sin-memoria` lo dibuja y escucha todo desde cero. Úsalo para medir velocidad.
- `autonomo.py --una-vuelta` atiende lo pendiente y termina. `--cerebro ambos|claude|codex` elige quién piensa; lo normal es `ambos`.

## Cómo comprobar un cambio

1. `--solo-lista` en una toma de `diamante` y en una de `smalls`: un cambio en la raíz afecta a las dos.
2. Borrador en 480 de la toma que cambió. Lee el `.json` que sale junto al video: `aprobado` debe ser `true` y `fallas` debe estar vacío.
3. Mira cuadros del video. La revisión automática no juzga si gusta.

Si quieres que el dibujo no cambie, compara los dos videos con el filtro `ssim` de ffmpeg y mira los cuadros más distintos. `huella_cuadros` ya no sirve para eso: la tarjeta gráfica cambia algún píxel entre corridas. `huella_sonido` sí debe ser igual.

Si un plano empieza a leer un dato nuevo que no está en su propio dibujo, agrégalo a `claves()` en `hacer.py`. Si no, la memoria usaría cuadros viejos.

## Reglas

- 480 primero. 1080 solo cuando yo apruebe el borrador.
- No sobrescribas videos ni borres `anteriores/`.
- Haz un cambio a la vez y compruébalo antes del siguiente.
- Busca sonidos en `../sonidos/indice.json` antes de generar uno.
- El código y los estilos son propios. No copies código ni estilos de otras aplicaciones.

## Lo que falta

- Empezar un video nuevo desde el guion sin ayuda: `proponer.py` hace una toma a la vez y `autonomo.py` todavía no lo llama.
- Corregir lo que pide código nuevo (otro dibujo, personaje o lugar): queda en `estado.json`, en `no_pude`.
- Los personajes, lugares y piezas de un mundo nuevo todavía los escribe Claude a mano.
