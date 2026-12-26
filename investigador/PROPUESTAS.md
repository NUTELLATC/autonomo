# Propuestas

Lo más nuevo va arriba. Cada una lleva una línea `Estado:` con uno de estos valores: `sin revisar`, `aprobada`, `pide cambios`, `rechazada` o `hecha`. El investigador siempre escribe `sin revisar`; los demás valores los pone el usuario, o Claude cuando el usuario se lo dice.

## P4. Cuarto y muelle con relieve para la toma `dinero`
Estado: sin revisar
Fecha: 2026-12-26

- **Pregunta para ti:** ¿te gusta más la fila de abajo?
- **Míralo aquí:** `pruebas/2026-12-26-fondos-con-relieve/comparacion_480.png` (arriba, hoy; abajo, nuevo) y `comparacion_480.mp4` (2 segundos; a la izquierda, hoy).
- **Qué cambia:** paredes, suelos y mesa con tablas de distinto tono, veta y sombra; ventanas con marco, techo con tejas, repisa con tarros y una sartén. La luz del cuarto se apaga hacia las orillas. Personajes, poses y cámaras quedan iguales.
- **Respaldo:** tu nota sobre `dinero` ("que no se vea tan plano"). Dijiste "sedimentos"; entendí fondos y superficies, y puedo estar equivocado. [Medido] dibujar tardó 22 % y 11 % más en dos comparaciones. El diseño es idea mía.
- **Choca con una regla:** no encontré ninguna en `historia.json` de `smalls`. Pero `noche`, que ya aprobaste, usa los mismos dos lugares y también cambiaría si se vuelve a hacer.
- **Falta arreglar:** los pies no tienen sombra en el suelo, y el puerto desde lejos, la batería de cañones y la cabina siguen planos.
- **Costo:** 0 dólares.
- **Si dices que sí:** se pasa `relieve.js` al programa, se hacen los tres lugares que faltan y sale un borrador completo de `dinero` en 480.

## P3. Que las esperas no se coman el turno del investigador
Estado: sin revisar
Fecha: 2026-12-26

- **Pregunta para ti:** ¿quieres que Claude revise contigo por qué el investigador se queda esperando casi media hora?
- **Qué pasa:** los dos últimos turnos perdieron unos 26 y 28 minutos de los 30. En este no alcanzó para ninguna prueba.
- **Qué probar primero:** mirar si la tarea `autonomo-investigador` queda pidiendo permiso para escribir en sus dos carpetas. Si es eso, darle permiso solo para ellas.
- **Si no es eso:** contar los 30 minutos desde que se crea `TURNO_EN_CURSO.txt`, y no desde la primera hora.
- **Respaldo:** [Medido] las esperas de los dos turnos, en `BITACORA.md`. La causa es una sospecha sin comprobar.
- **Choca con una regla:** contar el tiempo de otra forma cambia `INSTRUCCIONES.md`, y eso lo decides tú.
- **Costo:** 0 dólares.

## P2. Una caldera con fuego para la toma `calderas`
Estado: sin revisar
Fecha: 2026-12-25

- **Pregunta para ti:** ¿quieres que el plano de "encienden las calderas" muestre una caldera que se enciende, en vez de los tres hombres parados?
- **Míralo aquí:** `pruebas/2026-12-25-caldera-con-fuego/caldera_480.png` (apagada, encendiendo, encendida) y `antes.png` (el video de hoy).
- **Qué cambia:** el fuego prende justo cuando la voz dice "encienden" y su luz naranja llena el cuarto.
- **Respaldo:** tu nota sobre `calderas` y una prueba de dibujo hecha aquí. [Medido] solo que el dibujo sale a código. La idea del plano es mía, a partir de tu nota.
- **Es un boceto, no el resultado final:** la forma parece una lavadora, no tiene la textura de tus videos y no lo he visto en movimiento.
- **Choca con una regla:** no lo sé todavía; me falta leer las reglas de `smalls`.
- **Costo:** 0 dólares. Cuánto tarda dentro del video está sin medir.
- **Si dices que sí:** se dibuja con forma de caldera de barco y un hombre echando carbón, y se hace un borrador de la toma en 480.

## P1. Luz de contorno y un color por lugar
Estado: hecha (25 de diciembre de 2026). El usuario pidió aplicarla con los defectos corregidos. Está en `luz.js`, estilo `contraluz`; borrador `pregunta_luz` en 480. Falta que diga si le gusta para las demás tomas
Fecha: 2026-12-25

- **Pregunta para ti:** ¿te gusta más el lado derecho?
- **Míralo aquí:** `pruebas/2026-12-25-luz-de-contorno/comparacion_720.png` y `comparacion_480.mp4`. A la izquierda, como está hoy; a la derecha, con la luz nueva.
- **Qué cambia:** luz cálida en el borde, sombra en el suelo, ventana, rayo de luz y cuarto azul. Personajes, poses y cámaras quedan iguales.
- **Choca con una regla:** el laboratorio de `diamante` usa luz blanca. El azul es solo para la prueba; se puede usar el mismo efecto con otro color.
- **Falta arreglar:** el borde tiene escalones en las piernas, aparece una mancha de luz suelta en la bata y el carbón se ve café.
- **Costo:** 0 dólares. Dibujar tardó 55 % más en la prueba; la mejora 2 puede compensarlo.
- **Si dices que sí:** se corrigen esos tres defectos y se hace un borrador de una toma completa en 480.
