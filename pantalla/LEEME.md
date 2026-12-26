# Pantalla para decir si un video está bien

1. Haz doble clic en `abrir.cmd`. Se abre una página en tu navegador.
2. Mira el video.
3. Pulsa **Está bien** o **No está bien**. Si no te gustó, puedes decir por qué o solo guardar.

Pasa sola al siguiente video. Si te equivocas, pulsa **Deshacer**. Cuando no queda ninguno, dice "No hay nada pendiente".

Con el teclado: `B` está bien, `N` no está bien, `Z` deshacer, barra espaciadora para pausar.

Abajo dice si Autónomo está trabajando o apagado. Si aparece **No pude corregir esto solo**, ábrelo: dice qué video es, tu nota y por qué no pudo. Eso pídeselo a Claude.

## Qué debes saber

- Tu respuesta solo se guarda. No publica, no borra y no gasta nada.
- Solo sale la última versión de cada video. Un video recién hecho aparece cuando termina su revisión automática.
- Funciona solo en esta computadora. No se puede abrir desde el celular.
- Queda encendida sin ventana hasta que apagues la computadora. Casi no consume.

## Para Claude

- Respuestas: `decisiones.json`, una lista de `{video, historia, toma, ancho, version, decision, nota, fecha}`. `decision` es `bien` o `mal`; `fecha` está en UTC. El archivo aparece con la primera respuesta. Un video se identifica con `historia` y `video` juntos.
- Dos estilos de la misma toma salen como videos distintos, porque `hacer.py` numera cada estilo aparte.
- Un mp4 sin `.json` se muestra a los 2 minutos, como "No tiene revisión automática".
- `/api/autonomo` lee `../estado.json` sin tocarlo: los últimos 10 `no_pude` (sin `tecnico`) y las `fallidas` (sin el texto del error). Una fallida deja de salir si la toma cambió o ya tiene video.
- Trabajando o apagado: se mira con `netstat -anoq` si el puerto 4174 está reservado. `autonomo.py` lo reserva sin escuchar, así que conectarse siempre falla. Para pruebas: `AUTONOMO_CANDADO`.
- Otro puerto: variable `AUTONOMO_PUERTO` (normal: 4173). Otra carpeta, para pruebas: `AUTONOMO_RAIZ`; sus respuestas se guardan en `<raíz>/pantalla/decisiones.json`.
- Si cambias `servidor.mjs`, cierra su proceso `node` y vuelve a abrir. Para la página basta con recargar.
