# Bitácora

Lo más nuevo va arriba. Formato de cada turno:

```
## AAAA-MM-DD HH:MM, título corto
- Qué hice:
- Qué medí:
- Qué vi:
- Qué no pude comprobar:
- Siguiente paso:
```

## 2026-12-26 13:32, cuarto y muelle con relieve
- **Qué hice:** estudié la nota `mal` de `dinero` ("que no se vea tan plano"). En el taller creé `relieve.js` y lo cargué en `dibuja.html`; solo se enciende con `&relieve=1`. Cambia `cuarto`, `muelle` y `mesa`. Copia, imágenes y órdenes en `pruebas/2026-12-26-fondos-con-relieve/`. No hice borrador completo ni toqué el programa principal.
- **Qué medí:** 48 cuadros en 480 (plano `familia`), un proceso, tarjeta gráfica apagada. Primera comparación: antes 15.9 s, después 19.4 s (22 % más). Segunda: antes 12.9, después 14.3 (11 % más). La versión final, sin temblor, dio 17.8 s, pero sin un "antes" al lado. Temblor en un trozo de pared, de un cuadro al siguiente: antes hasta 1.1, primera versión hasta 3.0, final 0. Sin `&relieve=1` la imagen sale idéntica, byte por byte. `--solo-lista` pasó en `dinero` y `pregunta`.
- **Qué vi:** el cuarto y las casas ya parecen lugares, y las caras se siguen leyendo. Mal en la primera versión: tablas tan distintas que parecían parches, mesa plana y fondo tembloroso; corregidos. Sigue mal: pies sin sombra en el suelo; y `puerto`, `bateria` y `cabina_sin_humo` planos.
- **Qué no pude comprobar:** si "sedimentos" quería decir fondos, el muelle en movimiento, las otras tomas con relieve, 1080 y el gusto del usuario.
- **Tiempo:** hubo otra espera, de unos 11 minutos, justo después de las primeras órdenes de lectura. Esas órdenes no escribían nada, así que la sospecha del permiso para escribir (P3) pierde fuerza. La sesión también se cortó por el límite de uso del plan y siguió al renovarse: puede ser la causa de esta, sin comprobar.
- **Siguiente paso:** si gusta, los tres lugares que faltan y sombra bajo los pies. Si no hay respuesta, la caldera dentro del motor (P2) o la mejora 2 de `LISTA.md`.

## 2026-12-26 00:26, turno perdido por una espera de 28 minutos
- **Qué hice:** leí las instrucciones, el cuaderno y las respuestas del usuario. No hice ninguna prueba ni cambié nada en el taller.
- **Qué medí:** la primera hora salió a las 00:26. La orden siguiente (crear `TURNO_EN_CURSO.txt` y leer) corrió a las 00:54. Quedaban 2 minutos de los 30.
- **Qué vi:** es el segundo turno con una espera así; el anterior perdió unos 26 minutos. Esta vez las órdenes que solo leían respondieron pronto y esperó una que también escribía un archivo.
- **Qué no pude comprobar:** la causa. Puede ser un permiso esperando un clic, o la computadora dormida u ocupada. Es una sospecha, no un dato.
- **Siguiente paso:** la toma `dinero` de `smalls`: está en `mal` porque los sedimentos se ven planos, solo tiene v1 y no aparece estudiada en este cuaderno. Probar en el taller más detalle en los sedimentos (capas, granos, luz y sombra), con el mismo plano antes y después en 480.

## 2026-12-25 19:01, boceto de caldera con fuego
- **Qué hice:** el usuario marcó `mal` la toma `calderas` de `smalls` porque no se ve caldera ni fuego, y sigue en `no_pude`. La primera marcada `mal`, `respuesta`, ya tiene una v2, así que la salté. Dibujé una caldera suelta a código en `pruebas/2026-12-25-caldera-con-fuego/`: apagada, encendiendo y encendida. Archivos: `caldera.html`, `caldera_480.png` y `antes.png` (el video de hoy, un cuadro por segundo). No cambié nada en el taller.
- **Qué medí:** Edge tardó 3 s en abrir y sacar los tres dibujos juntos en 480, una sola vez. No es comparable con los tiempos de otras pruebas.
- **Qué vi:** en el video actual, mientras la voz dice "encienden las calderas", solo hay tres hombres parados. En el boceto el fuego se entiende sin leer nada. Mal: la caldera parece una lavadora, falta la textura y la línea de `gouache`, no hay nadie echando carbón y la luz lava el metal en vez de marcarle un filo. El primer intento salió negro porque el código corría antes de existir `<body>`; corregido.
- **Qué no pude comprobar:** el movimiento del fuego (son imágenes quietas), cómo queda dentro del motor y junto a los personajes, ni las reglas de `smalls`, que no leí. No miré la v2 de `respuesta`.
- **Tiempo:** la primera respuesta de la computadora llegó unos 26 minutos después de pedirla, así que la prueba se hizo en los últimos 4 minutos del límite de 30. Había dos Blender abiertos que no eran míos.
- **Siguiente paso:** en el taller, pasar la caldera al motor como `OBJETOS.caldera` de `smalls`, con forma de caldera de barco (cilindro acostado, puerta de hierro, tubos) y un fogonero con pala. Sacar 2 s en 480 junto al plano actual.

## 2026-12-25 16:20, primera ronda y prueba de luz
- **Qué hice:** investigación inicial, lista de 10 mejoras y prueba de la número 1 en `pruebas/2026-12-25-luz-de-contorno/`.
- **Qué medí:** 48 cuadros en 480, un proceso, tarjeta gráfica apagada.
  - Con la computadora ocupada: antes 11.5 y 16.3 s; con luz 20.4 y 18.5 s.
  - Con la computadora más libre: antes 4.9 s; con luz 7.6 s; con luz y un solo dibujo por cuadro 4.9 s.
  - Color medio: `diamante` 5.1, prueba 31.3.
- **Qué vi:** el cuarto dejó de ser gris y las personas destacan. La primera versión del filo se comía la tinta; lo pasé por dentro del contorno. Encontré brazos transparentes en los gestos rápidos, un defecto que ya estaba.
- **Qué no pude comprobar:** otras tomas, la historia `smalls`, 1080 y el gusto del usuario.
- **Siguiente paso:** mejora 2, personas a doses y un solo dibujo por cuadro.
