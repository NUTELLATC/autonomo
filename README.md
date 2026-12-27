# Autónomo

Autónomo convierte un guion y una voz grabada en un video animado vertical. Dibuja los videos con código, en la propia computadora y sin generadores de video de pago.

La meta es que haga los videos solo y que una persona únicamente diga "Está bien" o "No está bien".

> Proyecto personal en desarrollo. Todavía necesita ayuda para empezar un video nuevo.

## Cómo funciona

1. **Propone.** `proponer.py` lee un trozo del guion y decide qué se ve en cada plano. Deja un tablero para aprobarlo.
2. **Hace un borrador.** `hacer.py` dibuja, mezcla el sonido, pone subtítulos, monta el video en 480 y lo revisa.
3. **Pregunta.** Una página local muestra el video con dos botones: "Está bien" y "No está bien".
4. **Termina o corrige.** Si está bien, lo hace en 1080. Si no, usa la nota para corregir la toma y prepara otro borrador.

Para proponer y corregir usa Claude o Codex. Si uno no contesta, prueba con el otro. Autónomo no publica los videos y guarda todas las versiones.

## Qué hay aquí

| Archivo o carpeta | Qué hace |
|---|---|
| `Autonomo.cmd` | Enciende todo |
| `autonomo.py` | Organiza los borradores, las respuestas y las correcciones |
| `cerebro.py` | Conecta con Claude y Codex |
| `proponer.py` | Propone los planos a partir del guion |
| `hacer.py` | Hace una toma completa |
| `motor.js`, `piezas.js`, `planos.js` | Personajes, objetos, cámara y planos |
| `estilos.js`, `luz.js` | Estilos de dibujo y luz |
| `mezcla.py`, `voz.py`, `revisar.py` | Sonido, palabras de la voz y revisión automática |
| `pantalla/` | Página para aprobar o rechazar |
| `historias/` | Guiones, personajes y tomas de cada historia |
| `camara/` | Edita material grabado con cámara |
| `investigador/` | Pruebas y propuestas de mejora |
| `canal/` | Estudia cómo les va a los videos en YouTube y saca reglas para los próximos |

## Qué necesita

- Windows
- Blender, porque se usa su Python
- Node.js 22
- Microsoft Edge o Google Chrome
- FFmpeg
- Claude Code o Codex, con la sesión iniciada

**Esta copia no hace videos completos por sí sola.** No incluye las voces, los apuntes, la biblioteca de sonidos ni los videos terminados. Tampoco incluye algunos documentos internos que se mencionan en otros archivos.

## Plan: que aprenda los gustos

**Estado: propuesta. Todavía no está aprobada ni programada.**

Hoy una nota solo corrige la toma donde se escribió. El plan es que también sirva para los próximos videos.

1. **Guardar los gustos** en `gustos/gustos.json`: la regla, la frase original, el video, la fecha y si vale para todo o para una sola historia.
2. **Preguntar qué gustó** al pulsar "Está bien": cámara, dibujo, ritmo, sonido o luz. Si no hay respuesta, no se inventa una regla.
3. **Confirmar cada regla** antes de guardarla, con tres opciones: "Para todos", "Solo esta historia" o "No guardar". También se podrán apagar.
4. **Usar las reglas** al proponer y al corregir. Si chocan, manda la nota del momento, después la historia y después lo general.
5. **Anotar en el mismo archivo** los gustos que se digan en el chat con Claude.
6. **Más adelante, crear recetas:** tomas aprobadas que sirvan de ejemplo, con sus pasos.

Primeras reglas propuestas:

- Lo que la voz nombra se ve en ese momento, desde un ángulo que lo muestre.
- La cámara se acerca y se aleja; no se queda quieta.

## Límites actuales

- `autonomo.py` todavía no empieza un video nuevo desde el guion. `proponer.py` se usa aparte, una toma a la vez.
- Los personajes, lugares y objetos nuevos hay que programarlos.
- La revisión automática busca fallas técnicas. No decide si un video gusta.

## Licencia

- **Código:** [licencia MIT](LICENSE).
- **Guiones, historias, personajes (incluido Dominican 17), dibujos e iconos:** todos los derechos reservados para NUTELLATC. No están bajo la licencia MIT.

El detalle de qué archivos entran en cada grupo está en [DERECHOS.md](DERECHOS.md).
