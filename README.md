# Sendero

Cursos de lecciones cortas por niveles: Python desde cero, Inglés para viajar y Finanzas personales. Este repositorio tiene la app web, el servidor de cuentas y progreso, y las apps de Android e iOS, que son la misma app web envuelta con Capacitor.

La guía paso a paso para ponerla en línea y subirla a Google Play está en [PUBLICAR.md](PUBLICAR.md). Lo legal (qué datos completar, qué trámites hacer y qué prometen los textos) está en [LEGAL.md](LEGAL.md).

## Qué hay en cada carpeta

| Carpeta o archivo | Qué es |
|---|---|
| `index.html`, `*.js`, `*.css` | La app: `core.js` (datos y reglas), `views1.js` y `views2.js` (pantallas), `app.js` (lo que pasa al tocar), `hito.js` (la mascota), `plat.js` (lo que cambia entre la web, Android e iOS: guardado, voz, avisos, cuenta y sincronización) |
| `cursos/` | Las lecciones de cada curso en JSON, listas para la app. Las escribe `contenido/construir.py` |
| `contenido/` | El texto de los cursos (en Python) y el programa que los revisa y arma. No se publica |
| `fonts/`, `fotos/`, `marca/` | Letras, fotos de los cursos (de dónde sale cada una: `fotos/FUENTES.md`), logo e íconos |
| `legal/` | Política de privacidad, términos y condiciones, licencias y créditos, cómo borrar la cuenta y la página de error 404. El armado les pone los datos de `app.config.json` |
| `server/` | El servidor (Node y Postgres): cuentas con correo y contraseña, recuperar la contraseña con un código por correo, sincronizar el progreso, borrar la cuenta y servir la app |
| `scripts/build.js` | Arma lo que se publica: `dist/web` para el servidor y `mobile/www` para las apps |
| `scripts/iconos.js` | Dibuja los íconos y pantallas de inicio a partir del logo |
| `mobile/` | El proyecto de Capacitor, con `android/` (Android Studio) e `ios/` (Xcode) |
| `tiendas/` | Textos e imágenes para Google Play (y para el App Store, más adelante) |
| `revision-legal/` | Las páginas legales en PDF, para que las revise un abogado |
| `tests/server/` | Pruebas del servidor |
| `.github/workflows/` | Pruebas automáticas y la compilación de las apps en GitHub: el APK de prueba para tu teléfono y los paquetes para las tiendas |
| `app.config.json` | Nombre, dirección del sitio y los datos del responsable (nombre, CUIT o CUIL, domicilio, correo) que van en la app y en las páginas legales |
| `render.yaml` | La configuración del servicio en Render |
| `archivo/` | Código viejo que ya no se usa |

## Cómo funciona

- La app guarda todo en el dispositivo primero (en la web, en el navegador; en las apps, en el almacenamiento de la app) y funciona sin conexión. La cuenta es opcional: sirve para no perder el progreso y usarlo en varios dispositivos.
- Para usar la app hace falta una cuenta: correo y contraseña. La contraseña se guarda con scrypt y una sal propia de cada cuenta; los intentos para entrar tienen límite. Si alguien olvida la contraseña, le llega un código de 6 números por correo (con Resend) para elegir otra. El servidor guarda solo una huella del código y de cada sesión.
- La sincronización es por clave: gana el último cambio. Las claves que empiezan con `_` nunca salen del dispositivo.
- La web es una app instalable (PWA) con un service worker que guarda la app para usarla sin conexión.
- Las apps de Android e iOS llevan la app adentro; solo usan internet para la cuenta y la sincronización, contra `https://` + la dirección del sitio.

## Probar en tu computadora

Hace falta Node 24 (el servidor anda desde Node 22.9, pero Capacitor pide 24) y Postgres 16.

```sh
npm ci
# una base para desarrollo y otra para las pruebas (las pruebas borran sus tablas)
sudo -u postgres psql -c "create user sendero with password 'sendero' createdb"
createdb -h 127.0.0.1 -U sendero sendero_dev
createdb -h 127.0.0.1 -U sendero sendero_test
cp .env.example .env
npm run dev        # arma dist/web y abre el servidor en http://localhost:8080
```

Con `MAIL_PROVIDER=log` (lo que trae `.env.example`) el código para recuperar la contraseña aparece en la consola del servidor. El servidor crea sus tablas solo al arrancar.

## Pruebas

```sh
npm test           # pruebas del núcleo de la app y del servidor; las del servidor usan TEST_DATABASE_URL o, si no está, la base sendero_test local
npm run test:core  # solo las del núcleo (rachas, cuñas, repaso, puntos, desafíos, respuestas, niveles, certificados): no necesitan base
npm run build      # además revisa que estén todos los archivos de cada curso del catálogo
```

Los cursos se revisan aparte: `python3 contenido/construir.py` corre cada ejemplo de código, rehace cada cuenta, revisa la ortografía en inglés y el estilo de la marca, y recién ahí escribe `cursos/`.

## Armar

```sh
node scripts/build.js                      # dist/web: sitio, páginas legales, manifiesto y service worker
node scripts/build.js --native             # mobile/www: lo que llevan las apps
node scripts/build.js --native --release   # se detiene si falta algún dato en app.config.json
```

`PUBLIC_URL` (o, en Render, `RENDER_EXTERNAL_URL`) reemplaza la dirección de `app.config.json`. El armado nunca copia `contenido/`, `server/`, las pruebas ni las notas.

## Las apps

Hacen falta JDK 21 y el Android SDK (Android Studio) para Android, y una Mac con Xcode para iOS. Sin Mac, la app de iOS se compila en GitHub con `.github/workflows/ios.yml`.

```sh
cd mobile
npm ci
npm run sync           # arma mobile/www y lo copia a los dos proyectos
npm run android:apk    # APK de prueba: android/app/build/outputs/apk/debug/app-debug.apk
npm run android:aab    # paquete para Google Play; se firma con android/keystore.properties (ver PUBLICAR.md)
npm run ios            # abre el proyecto en Xcode
```

Las capturas y la imagen destacada para las tiendas salen de la app de verdad: `node scripts/build.js && node scripts/capturas.js` (escribe `tiendas/imagenes/` y `marca/web/compartir.png`).

Si cambia el logo: `node scripts/iconos.js` (usa Playwright y Python con Pillow) y después, en `mobile/`, `npx capacitor-assets generate --android --ios --assetPath assets`.

La versión sale de `package.json`: `1.2.3` es la versión 1.2.3 en las dos tiendas, con el número interno 10203. Cada subida a una tienda necesita una versión nueva.

## Variables del servidor

Están explicadas en `.env.example`. En producción el servidor no arranca si falta algo importante (`DATABASE_URL`, `SESSION_SECRET` de 32 caracteres o más, `PUBLIC_URL`) y lo dice en el registro.
