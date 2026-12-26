# Hallazgos

Primera ronda: 25 de diciembre de 2026. Todas las páginas se consultaron ese día.

Cada punto lleva una marca:
- **[Medido]**: lo medí en esta computadora.
- **[Confirmado]**: dos fuentes independientes, una de ellas un estudio, documentación oficial o quien hizo el trabajo.
- **[Una fuente]**: una sola fuente seria; falta confirmarlo.
- **[Fuente]**: marca vieja. Lo dice la página enlazada y todavía no se verificó con otra.
- **[Resumen]**: la página no se dejó abrir. Solo vi lo que mostró el buscador; falta confirmarlo.
- **[Opinión]**: juicio mío o de quien escribe.

## Lo más importante

1. A nuestros videos no les falta velocidad de corte. Les faltan **color, luz y actuación**.
2. Hay un defecto visible: **los brazos rápidos salen transparentes**. Se puede quitar, y de paso el dibujo tarda menos.
3. La prueba de luz cambió mucho la imagen sin tocar personajes, poses ni cámaras.

## De dónde partimos

Miré cuadros de `diamante` y `smalls`, y las imágenes de tres videos de Zelva que trae la skill.

| | Color (saturación media) | Luz media |
|---|---|---|
| Zelva, perros | 39.5 | 120 |
| Zelva, Pistol Pete | 26.1 | 104 |
| Zelva, mina | 23.2 | 90 |
| Nuestro `smalls`, dinero | 18.6 | 106 |
| Nuestro `diamante`, completo | **5.1** | 112 |
| Prueba de luz (2 s) | 31.3 | 95 |

[Medido] con `signalstats` de ffmpeg. Zelva se midió en imágenes sueltas y lo nuestro en un cuadro por segundo; la prueba, en todos sus cuadros. Sirve para comparar a grandes rasgos. Más color no siempre es mejor.

- [Medido] La toma `pregunta` tiene 11 planos en 22.1 s: 2.0 s por plano. La skill midió entre 1.85 y 2.24 s en Zelva. **El ritmo ya está al nivel.**
- [Opinión] Comparado con Zelva, falta: luz que recorte a la persona, sombras en el suelo, un color dominante por lugar, siluetas menos cuadradas y caras con más emoción.
- [Medido] Cada cuadro mezcla 4 dibujos para imitar movimiento. En un gesto rápido se ven brazos fantasma. Imagen: `pruebas/2026-12-25-luz-de-contorno/brazo_transparente.png`, arriba con 4 dibujos y abajo con 1.

## A. Qué hace que un short animado se vea profesional

**Zelva Studio**
- [Fuente] vidIQ le cuenta 16.5 millones de vistas, 51,700 suscriptores y 23 videos. Sus dos shorts más vistos: 3.8 y 2.6 millones. Los de diciembre que aparecen ahí tienen entre 36 mil y 219 mil, así que el estilo solo no asegura vistas. [vidIQ](https://vidiq.com/youtube-stats/channel/@zelvastudio/)
- Técnicas vistas en sus cuadros: contorno de tinta irregular, fondo frío con cara cálida, filo de luz, sombras gráficas grandes, fondo borroso, cámara suave y primeros planos repetidos.
- Dos páginas describen lo mismo, pero **venden herramientas** y no prueban cómo trabaja Zelva: [Revid](https://www.revid.ai/zelva-style-video-maker) y [HitPaw](https://edimakor.hitpaw.com/video-generation-tips/how-to-make-zelva-studio-videos.html). No encontré una explicación del propio canal.

**Otros**
- [Fuente] Kurzgesagt hace primero la voz, y esa voz marca los tiempos de la animación. Nuestro programa ya trabaja así. [Kurzgesagt](https://kurzgesagt.org/youtube/)
- [Resumen] Kurzgesagt habla de unas 1,200 horas por video. [Kottke](https://kottke.org/20/02/how-to-make-a-kurzgesagt-video-in-just-1200-hours)
- [Fuente] Worthikids mezcla cuerpos 3D con caras dibujadas encima en Blender y fondos pintados por capas. [Animation Obsessive](https://animationobsessive.substack.com/p/how-worthikids-makes-hit-animation)
- Zack D. Films: solo encontré tutoriales de terceros. Pendiente.

**Qué premia YouTube**
- [Fuente] YouTube dice que publicar más no ayuda por sí mismo, que la duración depende de la historia y que no revela qué cuenta como vista. Es de 2023; el límite de duración que menciona pudo cambiar. [TechCrunch](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)
- [Opinión] "Engancha en 3 segundos" lo repiten muchas guías, pero no encontré una regla oficial. Es un buen hábito, no una ley.
- [Fuente] En 160 películas de 1935 a 2010, los planos se acortaron de unos 10 s a menos de 4 s, y en las recientes los planos cortos tienen más movimiento. Es cine, no shorts. [Estudio](https://pmc.ncbi.nlm.nih.gov/articles/PMC3485803)

## B. Aspecto anime o 2D con luz 3D, por código

| Técnica | Qué se sabe | Para nosotros |
|---|---|---|
| Sombra dura | [Resumen] En Guilty Gear Xrd cada punto está en luz o en sombra, sin medios tonos, y los modelos se hicieron para eso. [Charla](https://gdcvault.com/play/1022031/GuiltyGearXrd-s-Art-Style-The), [folleto](https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf) | Se puede en el motor actual. Ya probado |
| Animar "a doses" (cada dibujo dura 2 cuadros) | [Fuente] Spider-Verse va casi todo a doses, con partes a uno y a tres. [Cartoon Brew](https://www.cartoonbrew.com/feature-film/if-its-not-broke-break-it-sony-imageworks-renegade-approach-to-spider-man-into-the-spider-verse-167321.html) | Personas a doses, cámara fluida |
| Sin desenfoque de movimiento | [Fuente] Spider-Verse lo quitó y usó líneas y formas estiradas. [fxguide](https://www.fxguide.com/?p=244678) | Arregla los brazos fantasma |
| Smear (estirar la forma un instante) | [Resumen] Hay un método de 2024 con complemento para Blender, licencia GPL v3. [Artículo](https://hal-iogs.archives-ouvertes.fr/hal-04576817v1), [complemento](https://extensions.blender.org/add-ons/smear/) | Hacer uno propio y simple. No copiar ese código |
| Líneas de cara | [Fuente] En Spider-Verse las más importantes eran las de expresión, y los animadores las controlaban. (Cartoon Brew) | Arrugas que cambian con el gesto |
| Luz sobre dibujos planos | [Resumen] Se "infla" la silueta para fingir volumen. [Estudio](https://v-sense.scss.tcd.ie/wp-content/uploads/2019/12/CVMP2019.pdf) | Segundo paso, si la sombra simple no basta |
| Blender EEVEE | [Resumen] El nodo Shader to RGB más una rampa da sombra de dibujo; solo funciona en EEVEE. [Manual](https://docs.blender.org/manual/en/4.0/render/shader_nodes/converter/shader_to_rgb.html) | Para objetos 3D difíciles, no para todo |
| Grease Pencil / Line Art | [Resumen] Saca líneas de un modelo 3D. Usar varios a la vez lo hace lento. [Manual](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/generate/line_art.html) | Probar con un solo objeto |
| WebGL / WebGPU | [Resumen] three.js trae contorno de dibujo. [Documentación](https://threejs.org/docs/pages/ToonOutlinePassNode.html.md) | Pide descargar una librería y rehacer el motor. Hoy no compensa |
| Parallax | [Opinión] Capas que se mueven a distinta velocidad | La cámara 3D ya lo da. Faltan objetos cercanos |
| Impactos | [Opinión] 1 o 2 cuadros de contraste, pausa breve y sacudida corta | Usar poco: solo en el golpe de la historia |

La tarjeta es una RTX 3050 de 4 GB (3.8 GB libres al medir). No medí Blender en esta ronda.

## C. Edición profesional de material de cámara

Ya existe una carpeta `autonomo/camara/` en construcción. Tiene elección de tomas, golpes de música, color S-Log3 y tres estilos. Aquí solo va lo que puede sumarle.

- **Elegir el corte.** [Fuente] Walter Murch pone primero la emoción (51 %), luego historia (23 %), ritmo (10 %) y hacia dónde mira el ojo (7 %). La misma página opina que en videos rápidos la mirada pesa más. [No Film School](https://nofilmschool.com/2018/08/editing-eye-trace-mind-rule-six-incorrect)
- **Lo que un programa puede medir:** nitidez, temblor, exposición, movimiento, silencios y cambios de plano. [Medido] El ffmpeg instalado ya trae `blurdetect`, `vidstabdetect`, `signalstats`, `silencedetect` y `scdet`.
- **Lo que no puede medir bien:** si una mirada emociona o si un momento es importante. Por eso el programa debe proponer 2 versiones y la persona elegir.
- **S-Log3.** [Resumen] El gris medio se graba al 41 % y el blanco al 61 %. [Sony](https://helpguide.sony.net/di/pp/v1/en/contents/TP1000756714.html) [Fuente] La fórmula está en [Colour](https://colour.readthedocs.io/en/v0.4.2/_modules/colour/models/rgb/transfer_functions/sony.html). [Medido] La curva escrita en `camara/color.py` coincide con ella; no revisé la conversión de colores.
- **Orden de color.** [Opinión, práctica común] Convertir, igualar exposición, igualar blancos entre tomas y al final el estilo.
- **Sonido.** [Fuente] `loudnorm` de ffmpeg ajusta el volumen general y permite medir primero y corregir después. [ffmpeg](https://ffmpeg.org/ffmpeg-filters.html) [Resumen] Se suele usar −14 LUFS para YouTube, pero no encontré un documento oficial. [Production Advice](https://productionadvice.co.uk/youtube-loudness/)
- **Cortes en J y L.** [Opinión, práctica común] El sonido entra antes que la imagen, o sigue después del corte. Hace que el corte se note menos.
- **auto-editor** quita silencios y es de dominio público, aunque sus programas incluidos tienen otras licencias. [GitHub](https://github.com/wyattblue/auto-editor) No hace falta: `silencedetect` ya está aquí.

## Lo que no podremos igualar a un generador de IA

- **Dibujo complejo nuevo con solo pedirlo.** Un generador aprendió de muchísimas imágenes. Nosotros tenemos que construir cada mano, animal, tela o multitud.
- **Actuación suave y natural.** Giros de cabeza, pelo, ropa y manos que agarran piden muchos dibujos o un buen esqueleto 3D.
- **Riqueza de detalle.** La barba o la armadura de Zelva tienen cientos de trazos con intención. Los nuestros salen de reglas y se repiten.
- **Anime de pelea de alto nivel.** Con código se logran impactos, líneas y poses fuertes. No una coreografía dibujada a mano.
- **Variedad rápida.** Cada mundo nuevo cuesta trabajo la primera vez.

Donde podemos ganar: el personaje no cambia entre planos, el mismo cuadro sale siempre igual, la voz y el gesto caen exactos, se corrige una cosa sin rehacer todo y no gasta créditos.

**Meta realista:** un estilo propio, limpio y reconocible, con mucha luz y buena actuación. No una copia de un generador.

## Falta confirmar

- Cómo hace Zelva sus videos.
- Los detalles de Guilty Gear, Blender y Sony marcados [Resumen]: esas páginas no abrieron.
- Cuánto tarda Blender aquí con un personaje sencillo.
