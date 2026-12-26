# Lista de mejoras

Ordenada por impacto entre esfuerzo. Fecha: 25 de diciembre de 2026. Las 10 cuestan **0 dólares**.

Los tiempos son hipótesis hasta medirlos. Base de comparación: 48 cuadros en 480, un solo proceso, 4.9 s sin luz nueva. Esa cifra subió hasta 16.3 s con la computadora ocupada, así que hay que comparar siempre dos medidas seguidas.

## 1. Luz de contorno y un color por lugar
- **Qué verás:** personas recortadas por un filo cálido, sombra en el suelo y cuartos con un color propio en vez de gris.
- **Técnica:** sombra dura en cada pieza, filo en la silueta, sombra acostada y una paleta por lugar.
- **Archivos:** `estilos.js`, `piezas.js` y las luces de cada `historia.js`.
- **Tiempo:** medido en la prueba, de 4.9 a 7.6 s (55 % más). Meta: menos de 30 % más.
- **Licencia:** código propio.
- **Prueba:** mismo plano antes y después en 480. Funciona si el usuario prefiere el nuevo, la tinta queda entera, no hay luces sueltas dentro de la ropa y el carbón sigue negro.
- **Estado:** probada a medias. Ver `PROPUESTAS.md`.

## 2. Quitar los brazos transparentes y animar a doses
- **Qué verás:** gestos rápidos nítidos, con más aspecto de dibujo animado.
- **Técnica:** un solo dibujo por cuadro. Las personas cambian cada 2 cuadros; la cámara, cada cuadro.
- **Archivos:** `pinta.js` y `dibujante.mjs` (número de dibujos por cuadro), `planos.js` (tiempo de las personas).
- **Tiempo:** medido con la luz nueva, de 7.6 a 4.9 s al pasar de 4 dibujos a 1. Compensa el costo de la mejora 1.
- **Licencia:** código propio.
- **Prueba:** los cuadros 124 a 133 de `pregunta`. Ningún brazo se ve transparente y la cámara no da saltos.

## 3. Anticipación, golpe y estirado
- **Qué verás:** el brazo se prepara, sale disparado y se asienta. Hoy aparece casi de golpe.
- **Técnica:** 2 o 3 cuadros en sentido contrario, 1 cuadro con la forma estirada (smear) y un pequeño rebote.
- **Archivos:** `planos.js` (función que mueve a los actores) y `motor.js` (brazos).
- **Tiempo:** casi igual, menos de 5 % más.
- **Licencia:** código propio. No usar el del complemento SMEAR, que es GPL v3.
- **Prueba:** la doctora señalando, antes y después, a velocidad normal. La mano debe llegar en la misma palabra.

## 4. Caras con emociones más grandes
- **Qué verás:** susto, enojo, duda y alivio que se entienden sin sonido.
- **Técnica:** 8 expresiones con cejas, párpados, boca y arrugas que cambian juntas.
- **Archivos:** `motor.js` (cara), `planos.js` y `proponer.py` (para que las elija).
- **Tiempo:** menos de 5 % más.
- **Licencia:** código propio.
- **Prueba:** hoja con 8 caras sin texto. El usuario debe acertar al menos 6.

## 5. Encuadres con primer término
- **Qué verás:** más profundidad: un hombro, una lámpara o una mano borrosa delante, y ángulos bajos o desde arriba.
- **Técnica:** 5 encuadres nuevos con algo cerca de la cámara.
- **Archivos:** `planos.js` y `proponer.py`.
- **Tiempo:** 10 a 20 % más por el desenfoque.
- **Licencia:** código propio.
- **Prueba:** tablero de una toma con 3 encuadres nuevos. Nada tapa la cara ni los subtítulos.

## 6. Siluetas menos cuadradas
- **Qué verás:** cabezas, hombros y manos con curvas y formas propias de cada persona.
- **Técnica:** contornos curvos, línea más gruesa del lado de la sombra y rasgos exagerados.
- **Archivos:** `motor.js` y los personajes de cada `historia.js`.
- **Tiempo:** 5 a 15 % más.
- **Licencia:** código propio.
- **Prueba:** cada personaje en negro sólido. Deben distinguirse solo por la silueta.
- **Cuidado:** cambia personajes ya aprobados. Pedir el sí antes.

## 7. Paquete de impacto
- **Qué verás:** el golpe importante se siente: destello, líneas, pausa breve y sacudida.
- **Técnica:** 1 o 2 cuadros de alto contraste, 2 de pausa y sacudida de menos de medio segundo, junto al sonido.
- **Archivos:** `piezas.js`, `pinta.js`.
- **Tiempo:** sin cambio notable.
- **Licencia:** código propio.
- **Prueba:** `prensa_aplasta`, con y sin efecto. Un solo destello, nunca parpadeo repetido.

## 8. Cámara: igualar tomas y cortes en J y L
- **Qué verás:** clips de cámara con el mismo tono y voces que unen un plano con otro.
- **Técnica:** igualar exposición y blancos entre tomas vecinas; adelantar o alargar el sonido de 0.2 a 0.5 s.
- **Archivos:** `camara/`, que está en construcción. Revisar primero si ya lo hace.
- **Tiempo:** menos de 10 % más.
- **Licencia:** ffmpeg, ya instalado.
- **Prueba:** 4 clips del usuario. Medir la diferencia de luz entre vecinos antes y después, y escuchar que no se corte ninguna palabra.

## 9. Revisor de aspecto
- **Qué verás:** menos borradores grises o planos.
- **Técnica:** avisar si el color es muy bajo, la cara no destaca del fondo, hay partes transparentes o dos planos seguidos son iguales.
- **Archivo:** `revisar.py`.
- **Tiempo:** 2 a 5 s por video.
- **Licencia:** numpy y ffmpeg, ya instalados.
- **Prueba:** debe avisar en el `diamante` gris y no en la prueba de luz. Solo avisa; no decide si es bonito.

## 10. Objetos 3D de Blender dentro del dibujo
- **Qué verás:** máquinas, vehículos o diamantes con volumen real y aspecto de dibujo.
- **Técnica:** EEVEE con sombra dura y contorno, guardado con fondo transparente.
- **Archivos:** una carpeta nueva para Blender y `piezas.js`.
- **Tiempo:** 0.5 a 3 s por cuadro en 480, sin medir. Es la menos segura.
- **Licencia:** Blender es GPL; los videos hechos con él son del usuario. Modelos ajenos, solo con licencia que permita uso comercial.
- **Prueba:** la prensa girando, 1 segundo en 480. Funciona si tarda menos de 60 s y su línea combina con los personajes.
