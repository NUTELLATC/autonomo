# Autónomo

Convierte un guion y una voz grabada en un video animado vertical, dibujado con código, en la computadora del dueño y sin gastar créditos de Higgsfield ni ElevenLabs. La meta es que haga los videos solo y que el dueño solo diga "Está bien" o "No está bien". Nació de una copia de `../programa_v4`, que queda intacto.

Este archivo es el método completo. Antes había un `METODO.md` aparte; ya no hace falta: todo lo necesario está aquí.

## Cómo hablar con el dueño

- En español sencillo, sin nombres de código si no los pide.
- Al hablar de Claude Code, di cuál: "el Claude Code de Windows" o "el de Ubuntu".
- Él juzga si un video gusta. La revisión automática solo busca fallas técnicas.

## Dónde estás: la computadora o una copia

**En la computadora de Windows** está todo: este programa y, al lado (`../`), las voces, los apuntes de cada historia, la biblioteca de sonidos y los videos. Ahí se pueden hacer videos.

**En una copia de este repositorio** (por ejemplo, en la nube) faltan esas carpetas de al lado, `memoria/` y los videos `.mp4`. Ahí no se puede correr `hacer.py`, `proponer.py` ni `autonomo.py`: buscan Blender, Edge o Chrome en rutas de Windows y leen `../sonidos/`. Sí se puede:

- Leer y cambiar código, historias y tomas.
- Comprobar que no haya errores de escritura: `node --check archivo.js` y `python3 -m py_compile archivo.py`.
- Leer los `.json` de `historias/*/salidas/`: dicen cómo salió cada borrador.

Si trabajas en una copia, dilo al terminar: el cambio queda sin probar hasta que corra en la computadora de Windows.

Lo que vive fuera del repositorio:

| Ruta | Qué es |
|---|---|
| `../sonidos/indice.json` y sus archivos | Biblioteca de sonidos. Cada uno tiene `nombre`, `familia`, `archivo` y `estado`; los que empiezan con `descartado` no se usan |
| `../diamante/`, `../smalls/` | Voz grabada (`.mp3`), guion de `smalls` y apuntes aprobados (`GUION_`, `TOMAS_`, `BIBLIA_`) |
| `../taller_investigador/` | Donde el investigador hace sus pruebas |
| `memoria/` | Cuadros, mezclas y escuchas ya hechos. Se vuelve a crear sola |

## Cómo funciona

1. **Propone.** `proponer.py` lee un trozo del guion. Claude o Codex (con los planes del dueño, nunca con una clave de pago) decide qué se ve en cada plano. El programa pone tiempos, sonidos, cámaras y fondos con reglas fijas, comprueba la toma y deja `tablero.png` para aprobar.
2. **Hace un borrador.** `hacer.py` dibuja, mezcla, pone subtítulos, monta el video en 480 y lo revisa.
3. **Pregunta.** La página de `pantalla/` muestra el video con "Está bien" y "No está bien", y una nota opcional.
4. **Termina o corrige.** `autonomo.py` lee las respuestas cada 5 segundos. Si está bien, lo hace en 1080. Si no, Claude o Codex cambia solo los datos de la toma según la nota, el programa comprueba el resultado y sale otro borrador. Si no puede, lo anota en `estado.json`, en `no_pude`.

Nunca publica, no gasta créditos y guarda todas las versiones.

## Dónde está cada cosa

| Archivo | Qué hace |
|---|---|
| `Autonomo.cmd` | **Doble clic: enciende todo.** Abre la pantalla y deja trabajando `autonomo.py` |
| `autonomo.py` | El jefe: hace borradores en 480, lee las respuestas, pasa a 1080 lo aprobado y corrige lo rechazado con la nota |
| `cerebro.py` | Conecta con Claude y con Codex, con la sesión y el plan de cada uno. Si uno falla o llega a su límite, contesta el otro y al que falló no se le insiste en 15 minutos. Ninguno toca archivos: solo devuelven datos. Ejecutarlo solo prueba los dos |
| `pantalla/` | La página para aprobar o rechazar. Guarda en `decisiones.json`. Detalles en `pantalla/LEEME.md` |
| `dibujante.mjs` | Dibuja con la tarjeta gráfica: 3 navegadores que se reparten tandas de 8 cuadros |
| `memoria/` | Cuadros, mezclas y escuchas ya hechos. Se puede borrar. Tope 3 GB: se borra lo que lleva más tiempo sin usarse |
| `estado.json` | Qué respuestas ya atendió (`atendidas`), qué falló al hacer (`fallidas`) y qué no pudo corregir (`no_pude`) |
| `investigador/` | Agente que estudia estilos y deja propuestas. Corre solo cada 6 horas. Experimenta en `../taller_investigador/` |
| `canal/` | Lee los números del canal de YouTube (solo lectura), compara los videos y saca reglas de arranque, ritmo y final que `proponer.py` le da al director. `autonomo.py` lo lanza cada 12 horas. Lo privado (permiso de Google, números, reglas, informe) va en `canal/privado/`, que no se sube. Detalles en `canal/LEEME.md` |
| `camara/` | Edita solo material grabado con cámara. Uso en `camara/LEEME.md` |
| `proponer.py` | Lee el guion, propone los planos y deja `tablero.png` para aprobar |
| `hacer.py` | Hace la toma completa: dibuja, mezcla, pone subtítulos, monta y revisa |
| `motor.js` | Cámara 3D, personas (`ELENCO`, `GESTO`) y dibujo básico |
| `piezas.js` | Objetos, luces y tiempos comunes |
| `planos.js` | Planos que una toma pide por su nombre (`PIEZAS`), lugares, mundos y objetos |
| `estilos.js` | Estilos de color, línea y papel (lo normal es `gouache`) |
| `luz.js` | Estilo `contraluz`: un color por lugar, filo de luz y sombra en el suelo. Solo se enciende con `"estilo": "contraluz"` en la toma; los colores van en `CONTRALUZ`, en `historia.js` |
| `pinta.js`, `dibuja.html` | Pintan cada cuadro en Edge o Chrome sin ventana. `dibuja.html#historia=X&toma=Y` carga la toma; `&catalogo=1`, `&tablero=1` y `&revisa=1` dan el catálogo, el tablero y la revisión de la lista |
| `mezcla.py` | Mezcla la voz con los efectos. Pone el golpe de cada sonido en el tiempo de su evento |
| `voz.py` | Arregla las palabras que oyó Whisper con el texto del guion |
| `revisar.py` | Revisión automática del video terminado: cuadros, cortes, sonido y voz |
| `palabras_<voz>.json` | Cada palabra de la voz con su segundo. Se crea sola la primera vez |
| `historias/<nombre>/` | Lo propio de cada historia: guion, personajes, tomas y videos |

Lo que sirve para todas las historias va en la raíz. Lo de una sola historia va en su carpeta.

## Cómo está escrita una historia

`historias/<nombre>/historia.json`:

- `narracion`: la voz grabada (`.mp3`). `guion`: el texto. `apuntes`: los documentos aprobados (ropa, luz, continuidad); mandan sobre las ideas de Claude.
- `estilo`: el estilo de dibujo de la historia.
- `reglas`: frases que se le dan a Claude al proponer y al corregir.
- `ambientes`: el sonido de fondo. Se usa la primera regla cuyo `si` coincide con el plano (`pieza`, `lugar`, `luz`, `mundo`); `{}` vale para todo.
- `llevan_bebe` (opcional): quién puede salir con un bebé en brazos.

`historias/<nombre>/historia.js`: personajes (`ELENCO` y `GESTO`), luces (`LUCES`), lugares (`LUGARES`), mundos (`MUNDOS`), colores de `CONTRALUZ` y piezas propias. `usa([...])` dice qué planos comunes se ofrecen. Todo va dentro de un bloque `{ }` para no chocar con los nombres del motor.

## Cómo está escrita una toma

`historias/<h>/tomas/<toma>/toma.js` empieza con `const TOMA=` y sigue con un JSON:

- `nombre`, `estilo`, `narracion`, `guion`, `inicio` y `fin` (en segundos de la voz).
- `planos`: el segundo donde empieza cada plano. El primero empieza en `inicio`. Cada plano dura al menos 0.6 s; `proponer.py` pide entre 1 y 3.9 s.
- `eventos`: momentos con sonido: `{t, son, db}` y, si hace falta, `tono`, `sostenido`, `hasta`. `son` debe existir en `../sonidos/indice.json`.
- `dibujo`: qué se ve en cada plano: `pieza` y sus datos. Los tiempos pueden ser un número, un evento, `"evento-0.1"`, `"inicio"` o `"fin"`. Todo plano acepta `acerca`: `[[tiempo, cuanto, dura], ...]`, con `cuanto` entre .6 y 2.5 (1 es la cámara de siempre).
- `propuesta`: la frase, lo que se ve, por qué y qué falta. Solo sirve para el tablero.
- `ambientes`: sonidos de fondo con `de` y `a`.
- `aprobada: true`: `proponer.py` no la vuelve a escribir.

Las versiones viejas van en `anteriores/toma_vN.js`. No las borres.

## Qué sale

En `historias/<h>/salidas/`: `<toma>_<estilo>_480_vN.mp4` (borrador) o `<toma>_<estilo>_vN.mp4` (1080), cada uno con su `.json`. Cada estilo se numera aparte. En el `.json`:

- `aprobado`: `true` si la voz se entiende con los efectos (97 % o más) y `fallas` está vacío.
- `huella_toma`: qué versión de `toma.js` lo hizo. `autonomo.py` la usa para saber si un video sigue valiendo.
- `huella_cuadros` y `huella_sonido`, `avisos_de_encuadre`, `subtitulos`, `palabras_distintas` y los tiempos de cada paso.

## Comandos (PowerShell, desde esta carpeta, en Windows)

`python` a secas no funciona en esa computadora. Usa el de Blender:

```powershell
$py = (Get-Item "C:\Program Files\Blender Foundation\Blender *\*\python\bin\python.exe" | Select-Object -Last 1).FullName
& $py -X utf8 hacer.py --historia diamante --toma pregunta --ancho 480 --solo-lista
& $py -X utf8 hacer.py --historia diamante --toma pregunta --ancho 480
& $py -X utf8 proponer.py --historia smalls --toma calderas --desde "A las tres" --hasta "igual que él"
```

- El primero solo comprueba que la toma esté completa. Tarda unos 4 segundos. Úsalo después de cada cambio.
- El segundo hace el borrador completo en 480 y guarda un número de versión nuevo.
- El tercero propone una toma nueva. `--desde` y `--hasta` son frases que salen una sola vez en la voz. El nombre de la toma va en minúsculas, sin espacios ni acentos. `--propuesta archivo.json` usa una propuesta escrita a mano en vez de preguntar a Claude o Codex.
- `--sin-memoria` lo dibuja y escucha todo desde cero. Úsalo para medir velocidad.
- `autonomo.py --una-vuelta` atiende lo pendiente y termina. `--historia nombre` atiende solo esa. `--sin-corregir` no corrige. `--cerebro ambos|claude|codex` elige quién piensa; lo normal es `ambos`.
- `cerebro.py` solo prueba que Claude y Codex contesten.

## Cómo comprobar un cambio

1. `--solo-lista` en una toma de `diamante` y en una de `smalls`: un cambio en la raíz afecta a las dos.
2. Borrador en 480 de la toma que cambió. Lee el `.json` que sale junto al video: `aprobado` debe ser `true` y `fallas` debe estar vacío.
3. Mira cuadros del video. La revisión automática no juzga si gusta.

Si quieres que el dibujo no cambie, compara los dos videos con el filtro `ssim` de ffmpeg y mira los cuadros más distintos. `huella_cuadros` ya no sirve para eso: la tarjeta gráfica cambia algún píxel entre corridas. `huella_sonido` sí debe ser igual.

Si un plano empieza a leer un dato nuevo que no está en su propio dibujo, agrégalo a `claves()` en `hacer.py`. Si no, la memoria usaría cuadros viejos.

## Cómo agregar algo nuevo

- **Un plano común:** en `PIEZAS`, en `planos.js`, con `que` (una frase para Claude), `pide` (datos obligatorios), `puede` (opcionales), `acciones` si tiene momentos con sonido y `f(t,o)`. Si sale una sola vez por historia, `una_vez`. `proponer.py` lo ofrece solo: lee el catálogo del propio programa.
- **Un lugar, mundo, personaje o luz de una historia:** en su `historia.js`. Lo de todas las historias va en la raíz.
- **Un sonido:** búscalo primero en `../sonidos/indice.json`. Genera uno solo si no existe.
- Después, `--solo-lista` en las dos historias.

## Reglas

- 480 primero. 1080 solo cuando el dueño apruebe el borrador.
- No sobrescribas videos ni borres `anteriores/`.
- Haz un cambio a la vez y compruébalo antes del siguiente.
- Busca sonidos en `../sonidos/indice.json` antes de generar uno.
- El código y los estilos son propios. No copies código ni estilos de otras aplicaciones ni bibliotecas con otra licencia (por ejemplo, GPL).
- Un cambio que altere personajes o tomas ya aprobados necesita el sí del dueño antes.
- Este repositorio es público. No subas nombres reales, usuarios de Windows, correos ni otros datos personales; tampoco voces, apuntes ni videos.
- La licencia MIT es solo para el código. Historias, personajes (incluido Dominican 17), dibujos, iconos y todo `historias/` e `icono/` están reservados. Ver `DERECHOS.md`.

## El investigador

Corre solo, como una tarea programada en Windows, cada 6 horas. Prueba ideas en `../taller_investigador/` y nunca toca el programa principal. Deja:

- `investigador/BITACORA.md`: qué hizo cada turno, qué midió, qué vio y qué no pudo comprobar. Lo nuevo arriba.
- `investigador/HALLAZGOS.md`: lo que encontró, marcado `[Medido]`, `[Confirmado]`, `[Una fuente]`, `[Resumen]` u `[Opinión]`.
- `investigador/LISTA.md`: mejoras ordenadas por impacto entre esfuerzo.
- `investigador/PROPUESTAS.md`: cada una con `Estado:`. El investigador siempre escribe `sin revisar`; `aprobada`, `pide cambios`, `rechazada` o `hecha` los pone el dueño, o Claude cuando él se lo dice.
- `investigador/pruebas/`: copias, imágenes y órdenes de cada prueba.

Sus instrucciones de turno están en la computadora de Windows, no en este repositorio.

## Lo que falta

- Empezar un video nuevo desde el guion sin ayuda: `proponer.py` hace una toma a la vez y `autonomo.py` todavía no lo llama.
- Corregir lo que pide código nuevo (otro dibujo, personaje o lugar): queda en `estado.json`, en `no_pude`.
- Los personajes, lugares y piezas de un mundo nuevo todavía los escribe Claude a mano.
- Que aprenda los gustos del dueño para los próximos videos: es un plan, todavía sin aprobar. Está en `README.md`.
- `canal/` está escrito pero sin probar contra YouTube: falta conectarlo una vez en la computadora de Windows (`canal/Conectar YouTube.cmd`).
