# Canal: que Autónomo aprenda de cómo le va a tus videos

Autónomo lee los números de tu canal de YouTube, compara tus videos cortos y saca reglas para los próximos. Se lo da al director (`proponer.py`), que decide cómo usarlas en cada plano.

Solo lee. No puede subir, borrar ni cambiar nada del canal, y no gasta dinero: la API de YouTube es gratis.

## Qué mira

- **El arranque:** cuántos se quedan y cuántos deslizan en los primeros segundos.
- **La mitad:** en qué segundo se va más gente.
- **El final:** cuántos llegan al final y si lo vuelven a ver.
- **La duración:** si los más cortos o los más largos se ven más completos.

## Qué saca

Reglas como estas, cada una con su porqué:

- **arranque:** abrir en los primeros 2 segundos con la cara del personaje que trae el misterio y la cámara entrando cerca enseguida. Nada de intro ni logo.
- **sin_baches:** que no pasen más de 3 segundos sin algo nuevo.
- **final:** terminar con una pregunta que lleve al siguiente episodio y cortar seco.
- **duracion:** cuánto debería durar el guion. Esta solo sale en el informe, porque la voz ya viene grabada.
- **ejemplo:** cuál de tus videos abrió mejor, para copiar su arranque.

Si hay menos de 3 videos con números, no saca ninguna. Con pocos videos son pistas, no certezas; se afinan solas con cada video nuevo.

## Preparar una sola vez (en la computadora de Windows)

1. Entra a [Google Cloud Console](https://console.cloud.google.com/) con la cuenta de tu canal y crea un proyecto (por ejemplo, "Autonomo").
2. En **APIs y servicios > Biblioteca**, activa **YouTube Data API v3** y **YouTube Analytics API**.
3. En **Pantalla de consentimiento de OAuth**, elige **Externo**, pon tu correo como usuario de prueba y guarda. Después pulsa **Publicar app** para que quede **En producción**. Así el permiso no se vence cada 7 días. Google te avisará que la app no está verificada: es normal, porque solo la usas tú.
4. En **Credenciales > Crear credenciales > ID de cliente de OAuth**, elige **App de escritorio**. Descarga el archivo JSON.
5. Guárdalo como `canal/privado/client_secret.json` (crea la carpeta `privado` si no existe).
6. Doble clic en **`Conectar YouTube.cmd`**. Se abre el navegador: entra con la cuenta del canal y acepta. Si sale "Google no verificó esta app", pulsa **Configuración avanzada > Ir a Autonomo**.

Listo. Hace un primer estudio al terminar.

## Después

- **Solo:** mientras `Autonomo.cmd` esté abierto, estudia el canal cada 12 horas, en segundo plano.
- **A mano:** doble clic en **`Estudiar canal.cmd`**. Abre el informe al terminar.
- **El informe:** `canal/privado/INFORME.md`.
- **Apagar una regla:** en `canal/privado/reglas.json`, pon `"usar": false` en esa regla. El próximo estudio la deja apagada.
- Si un día dice que el permiso se venció, vuelve a hacer doble clic en `Conectar YouTube.cmd`.

## Qué queda en tu computadora y nunca se sube

Todo `canal/privado/`: el archivo de Google, el permiso, los números de cada día (`numeros_AAAA-MM-DD.json`, para ver si mejora con el tiempo), las reglas y el informe.

## Para Claude

- `youtube.py`: OAuth de escritorio con PKCE y servidor local, solo biblioteca estándar. Permisos `youtube.readonly` y `yt-analytics.readonly`. `--conectar` y `--prueba`.
- `estudia.py`: lee (`lee`), mide cada video (`mide`), compara mejores contra peores (`compara`), respeta `usar` (`junta`) y escribe. `--sin-leer` rehace las reglas con los últimos números guardados. Sale con código 2 si falta el permiso.
- `engagedViews` se pide primero; si la API no lo acepta, se pide sin él y "Se quedan" queda vacío. La retención usa `audienceWatchRatio` por `elapsedVideoTimeRatio`.
- `para_director()` da las reglas encendidas con `cuando` en `inicio`, `final` o `todo`. `proponer.py` las agrega a sus REGLAS. `guion` solo va al informe.
- `autonomo.py` lanza `estudia.py --callado` cada 12 horas si existe `canal/privado/token.json`, sin esperar a que termine.
- No se probó contra YouTube desde la nube: falta probarlo en la computadora de Windows.
