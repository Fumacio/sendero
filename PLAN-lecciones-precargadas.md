# Plan: lecciones precargadas, sin depender de Claude

Pedido: Sendero va a salir al público. Las lecciones tienen que venir ya hechas dentro de la app y estar listas para usar, sin esperar a que Claude las arme.

Este archivo es una nota de trabajo. No se publica con la app.

## Cómo funciona hoy

- Al crear un curso, Claude arma el plan: niveles, unidades y lecciones.
- Cada lección nueva la escribe Claude en el momento en que la abrís, con la cuenta de quien usa la app. Por eso hay pantalla de espera y se gasta uso de esa cuenta.
- Las lecciones ya hechas quedan guardadas y no se vuelven a pedir.
- Sin una cuenta de Claude conectada no se pueden hacer lecciones.

## Cómo va a funcionar

1. **Catálogo fijo de cursos dentro de la app**
   - `cursos/catalogo.json`: la lista de cursos (título, foto, ícono, niveles y cantidad de lecciones).
   - `cursos/<id>.json`: el plan completo del curso y todas sus lecciones con tarjetas y ejercicios. Usa el mismo formato que la app ya guarda hoy para cada lección.
2. **Nuevo curso**: se elige del catálogo en lugar de escribir un tema.
   - A decidir: si se deja "tema libre con Claude" como extra, visible solo cuando Claude está disponible.
3. **Abrir una lección**: se lee del archivo del curso y abre al instante, sin pantalla de espera. El archivo se baja una vez y queda guardado.
4. **"Armarla de nuevo con otros ejercicios"**: mezclar el orden de los ejercicios y de las opciones, o incluir una segunda tanda de ejercicios en el archivo.
5. **Lo que necesita a Claude queda como extra**
   - "Preguntale a Claude" aparece solo si Claude está disponible.
   - La voz de las tarjetas usa la del navegador cuando no está la de Claude.
6. **Progreso**
   - Se guarda en la cuenta si hay una; si no, en el navegador, como ya funciona hoy.
   - Sin cuenta, el nombre lo elige la persona con "Cambiar el nombre".
7. **Lo que no cambia**: Hito, piedras, cuñas, armario, repaso, temas, sonidos y la fecha de examen.

## Cómo se hace el contenido

- Se genera una sola vez con Claude, con las mismas instrucciones y controles de calidad que usa la app hoy.
- Se revisa antes de publicar: Claude puede equivocarse, y un producto público necesita contenido revisado.
- Se publica junto con la app. Desde ahí, ningún alumno gasta tokens ni espera.
- Generar el catálogo cuesta tokens esa única vez. Conviene empezar por un curso chico, revisarlo y después sumar los demás.
- Peso: unos pocos KB por lección y unos cientos de KB por curso. No pesa nada para la app.

## Decisiones pendientes

- Qué cursos salen en el lanzamiento (sugerencia: de 3 a 5) y hasta qué nivel llega cada uno.
- Si queda "tema libre con Claude" como extra o se quita.
- Si queda "Preguntale a Claude".
- Idioma: por ahora, solo español.

## Orden de trabajo

1. Definir el formato del catálogo y hacer que la app lo lea, con un curso de prueba chico.
2. Armar la pantalla para elegir un curso del catálogo.
3. Generar el primer curso completo, revisarlo y corregirlo.
4. Mostrar las funciones que necesitan a Claude solo cuando está disponible, y poner la voz del navegador.
5. Probar la app sin cuenta de Claude, en teléfono y computadora, y publicar.
6. Repetir el paso 3 con los demás cursos.

## Notas técnicas

- Artifact: slug `bd64f2e3-4324-42db-8bf7-734c130c00b1`, última versión `1796944476-c2a0`. Si esta carpeta se pierde, los archivos publicados son la fuente.
- `core.js`:
  - plan: `planPrompt`, `cleanPlan`;
  - lecciones: `lessonPrompt`, `streamSteps`, `rawSteps`, `cleanStep`, `lessonOk`;
  - preguntas: `askPrompt`;
  - estructura de niveles: `LEVELS`, `perLevel`.
- Lección guardada: clave `l_<cid>_<sid>` con `{ kind: 'lesson', cid, sid, steps, at }`. Los archivos del catálogo pueden usar los mismos `steps`.
- `app.js`:
  - `boot()` pide `db`, `user`, `sample` y `tts` a `window.claude`;
  - `S.sample` y `S.tts` indican si hay Claude y voz.
- `views1.js`: la bienvenida avisa "Esta vista no puede pedirle lecciones a Claude" cuando no hay `sample`. Con el catálogo, ese aviso deja de hacer falta.
