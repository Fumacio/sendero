# Cómo publicar Sendero

Esta guía lleva a Sendero desde este código hasta el sitio en línea y la app en Google Play. Los pasos están en orden: cada uno usa algo del anterior. El iPhone queda para más adelante (paso 8).

Lo que ya está hecho:

- La app web, el servidor (cuentas con correo y contraseña, recuperación con un código por correo, sincronización, borrar la cuenta) y sus pruebas.
- La app de Android con Capacitor: ya compila (APK de prueba y paquete para Google Play). La de iOS también está armada, para cuando la quieras sumar.
- Las páginas legales (política de privacidad, términos y condiciones, licencias y créditos, borrar la cuenta), la casilla para aceptarlas al crear la cuenta y el registro de qué versión aceptó cada persona. Qué datos completar y qué trámites hacer está en [LEGAL.md](LEGAL.md).
- Los textos de la tienda (`tiendas/textos-tiendas.md`) y las imágenes (`tiendas/imagenes/`).
- La configuración de Render (`render.yaml`) y las compilaciones automáticas en GitHub (`.github/workflows/`).

Lo que falta depende de vos: elegir el dominio, crear las cuentas y pagar la de Google Play. Tus datos ya están en `app.config.json`; solo falta la dirección del sitio.

## Costos (aproximados, a diciembre de 2026)

| Qué | Para qué | Costo |
|---|---|---|
| Render | El servidor y el sitio | Gratis (se duerme a los 15 minutos sin uso y tarda cerca de 1 minuto en despertar) o Starter, unos US$7 por mes, que no se duerme |
| Neon | La base de datos | Gratis (1 GB y 100 horas de cómputo por mes; se duerme sola cuando no se usa) |
| Resend | El correo con el código para recuperar la contraseña | Gratis hasta 100 correos por día y 3.000 por mes |
| Dominio | La dirección propia | Desde unos US$12 por año; opciones en el paso 4. Para probar no hace falta: alcanza con la dirección gratis de Render |
| Google Play | Publicar en Android | US$25, una sola vez |
| Marca en el INPI | Registrar el nombre Sendero | Un arancel por clase (LEGAL.md, sección 4) |
| Apple Developer | Publicar en iPhone, más adelante | US$99 por año |

Revisá los precios en la página de cada servicio antes de pagar: cambian seguido.

## 1. Completar los datos de la app

Abrí `app.config.json` y completá:

- `site`: la dirección del sitio, con `https://` y sin barra al final: tu dominio, por ejemplo `https://misendero.app`. Si todavía no tenés dominio, completala en el paso 5 con la dirección que te da Render.
- `owner`, `taxId`, `address` y `contact`: tu nombre (o el de tu empresa), tu CUIT o CUIL, tu domicilio y el correo de contacto. Van en la política de privacidad y en los términos, porque la ley pide que digan quién responde y cómo encontrarlo. Qué poner en cada uno, y cómo evitar publicar el domicilio de tu casa, está en [LEGAL.md](LEGAL.md), sección 1.
- `aaip`: el número de inscripción de la base de datos, cuando lo tengas (LEGAL.md, sección 2). Mientras esté vacío, la política no lo menciona.
- `legalVersion` y `updated`: la versión y la fecha de los textos legales. Se cambian solo cuando cambian los textos (LEGAL.md, sección 5).

Mientras alguno de estos datos diga PENDIENTE, Render no publica el sitio y la app no se puede compilar para la tienda. Así las páginas legales nunca salen con datos a medias, y la app nunca sale con una dirección equivocada, que le mandaría los correos de la gente a un servidor ajeno.

**El identificador de la app.** Google Play reconoce la app por su nombre de paquete, que no se puede cambiar después de la primera subida.

- Hoy es `com.senderoestudio.app`, pero el dominio senderoestudio.com ya lo registró otra persona.
- Por convención, el nombre de paquete es tu dominio al revés: con `misendero.app`, por ejemplo, sería `app.misendero`.
- Cuando elijas el dominio, pedime que lo cambie. Tiene que estar resuelto antes de la primera subida a Play Console.
- Para probar la app en tu teléfono sirve el provisorio. El armado para las tiendas se detiene mientras siga ese.

## 2. Subir el código a GitHub

1. En github.com, creá un repositorio nuevo llamado `sendero`, **privado** y vacío (sin README).
2. En la carpeta del proyecto:

```sh
git init
git add -A
git commit -m "Sendero 1.0.0"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/sendero.git
git push -u origin main
```

El archivo `.gitignore` deja afuera las claves y lo que se arma solo (`.env`, llaves de firma, `node_modules`). Con cada cambio que subas, GitHub corre las pruebas (pestaña Actions, "Pruebas").

## 3. La base de datos en Neon

1. Entrá a neon.com y creá una cuenta.
2. Creá un proyecto llamado `sendero`, en la región **AWS US East 1 (N. Virginia)**, la misma que el servidor de Render. La versión de Postgres puede ser la que viene marcada.
3. En el proyecto, tocá **Connect** y copiá la dirección de conexión (empieza con `postgresql://`). Sirve la directa o la agrupada (pooled). Es tu `DATABASE_URL`: no la compartas.

Las tablas las crea el servidor solo, la primera vez que arranca.

## 4. El dominio y el correo con Resend

Resend manda el correo con el código para recuperar la contraseña. Crear la cuenta y entrar no necesitan correo, así que sin Resend la app funciona; lo único que falta es recuperar una contraseña olvidada (la app muestra tu correo de contacto para pedir ayuda). Sin un dominio propio verificado, Resend solo deja mandar correos de prueba a tu propia casilla: para que a cualquier persona le llegue el código hace falta un dominio.

**Para probar sin dominio:**

1. Creá la cuenta en resend.com con tu correo.
2. En **API Keys**, creá una clave con permiso de envío ("Sending access"). Empieza con `re_`.
3. En Render, usá esa clave como `RESEND_API_KEY` y `Sendero <onboarding@resend.dev>` como `MAIL_FROM`.

Así el código solo le llega al correo con el que creaste la cuenta de Resend, y alcanza para que pruebes vos. Sin Resend también podés probar las cuentas, con la cuenta de prueba (`REVIEW_LOGIN`, paso 5). Lo que sigue hace falta cuando otras personas tengan que crear sus cuentas.

**Qué dominio.** Estas direcciones están tomadas:

- sendero.com;
- sendero con las terminaciones .app, .io, .dev, .co, .net, .org y .ai, entre otras;
- senderoapp.com, getsendero.com, misendero.com y senderoestudio.com.

Opciones libres al 13 de diciembre de 2026 (precios en dólares, consultados en Vercel; en otros registradores pueden variar):

| Dominio | Primer año | Cada año después |
|---|---|---|
| misendero.app | 9,99 | 15 |
| aprendesendero.com | 11,90 | 11,90 |
| senderocursos.com | 11,90 | 11,90 |
| sendero.school | 9,99 | 35 |
| sendero.lat | 1,99 | 30,99 |
| sendero.academy | 21,99 | 44 |

Mis recomendaciones:

- **misendero.app:** corto, se entiende, y `.app` obliga a usar conexión segura.
- **aprendesendero.com:** un .com, barato de renovar.

Cuidado con las terminaciones que salen muy baratas el primer año (como .lat): se encarecen mucho al renovar. `sendero.com.ar` no lo pude consultar desde acá: se mira y se registra en NIC Argentina, con clave fiscal. Antes de comprar, buscá la marca en el INPI (LEGAL.md, sección 4).

1. Comprá el dominio (por ejemplo en Cloudflare, Namecheap o Vercel; para `.com.ar`, en NIC Argentina).
2. Entrá a resend.com, creá una cuenta y, en **Domains**, agregá tu dominio. Resend te muestra unos registros DNS (TXT y MX): cargalos donde compraste el dominio y esperá a que el dominio figure como verificado (puede tardar desde minutos hasta unas horas).
3. Conviene agregar también un registro TXT con nombre `_dmarc` y valor `v=DMARC1; p=none;`: ayuda a que Gmail no mande el código a spam.
4. En **API Keys**, creá una clave con permiso de envío ("Sending access"). Empieza con `re_`: es tu `RESEND_API_KEY`.
5. El remitente (`MAIL_FROM`) es, por ejemplo, `Sendero <hola@tu-dominio.com>`. Tiene que ser del dominio verificado.

## 5. El servidor en Render

1. Entrá a render.com con tu cuenta de GitHub.
2. Tocá **New**, después **Blueprint**, y elegí el repositorio `sendero`. Render lee `render.yaml` y te pide estos valores:
   - `DATABASE_URL`: la dirección de Neon.
   - `RESEND_API_KEY` y `MAIL_FROM`: los de Resend.
   - `PUBLIC_URL`: `https://tu-dominio.com` si ya tenés dominio. Si no, dejalo vacío y Render usa su propia dirección. Si el primer despliegue se detiene con `falta "site"`, copiá la dirección que Render muestra arriba de todo (del estilo `https://sendero-x1y2.onrender.com`) en `PUBLIC_URL`, en **Environment**, y tocá **Manual Deploy**.
   - `REVIEW_LOGIN`: la cuenta de prueba para quienes revisan las apps en las tiendas, con el formato `correo:contraseña`. Por ejemplo `revision@tu-dominio.com:Cumbre-del-Aconquija-27`, con una contraseña larga elegida por vos y sin espacios. Esa cuenta entra siempre con esa contraseña, no recibe correos y nadie más la puede crear.
   - `NOINDEX`: `1` mientras pruebes, para que los buscadores no muestren el sitio (las páginas legales tienen tu domicilio). Para el lanzamiento, cambialo a `0`.
   - `SESSION_SECRET` lo genera Render solo. No lo cambies después: si cambia, los códigos que estaban por usarse dejan de servir.
3. Tocá **Apply** y esperá a que termine el primer despliegue (unos minutos). En el registro (Logs) tiene que aparecer `Sendero 1.0.0 en el puerto ...`. Si aparece `No puedo arrancar:`, la línea siguiente dice qué falta.
4. Abrí `https://LA-DIRECCION-DE-RENDER/healthz`: tiene que decir `ok`.

Si no usás dominio propio, la dirección de Render (la que aparece arriba de todo en el servicio) es la del sitio: ponela en `site` de `app.config.json` y en la variable `PUBLIC_URL` de GitHub (paso 7.3).

**Tu dominio:** en el servicio, **Settings**, **Custom Domains**, agregá `tu-dominio.com` y `www.tu-dominio.com` y cargá los registros DNS que te indica Render. El certificado (el candado) se hace solo. Después cambiá `PUBLIC_URL` en Render y `site` en `app.config.json` a `https://tu-dominio.com`, y subí el cambio a GitHub.

### Entrar con Google

Es opcional: sin esto la app funciona igual, con correo y contraseña, y el botón **Continuar con Google** no aparece. Se configura una sola vez y es gratis:

1. Entrá a [console.cloud.google.com](https://console.cloud.google.com) con tu cuenta de Google y creá un proyecto llamado `Sendero`.
2. Buscá **Google Auth Platform** y tocá **Comenzar**. Como nombre de la app poné `Sendero`, tu correo como correo de asistencia y de contacto, y en **Público** elegí **Externo**. No subas un logo mientras pruebes: con logo, Google pide verificar la marca. Sin esa verificación, la ventana de Google muestra la dirección del sitio en lugar del nombre; para el lanzamiento, con el dominio propio, hacé la verificación de la marca (en **Desarrollo de la marca**), que es gratis.
3. En **Clientes**, tocá **Crear cliente**:
   - Tipo **Aplicación web**, nombre `Sendero web`. En **Orígenes autorizados de JavaScript** agregá la dirección del sitio, sin barra al final: `https://sendero-2b70.onrender.com` (y después `https://tu-dominio.com`). Para probar en tu computadora, agregá también `http://localhost` y `http://localhost:8080`. No hace falta ninguna dirección de redireccionamiento. Copiá el **ID de cliente**: termina en `.apps.googleusercontent.com`.
   - Otro cliente, tipo **Android**, nombre `Sendero Android (prueba)`: nombre del paquete `com.senderoestudio.app` y huella SHA-1 `C2:FC:5D:59:E4:E5:12:3B:C7:25:FA:EF:87:FF:04:CD:20:AF:51:94`. Es la de la clave de los APK de prueba (`mobile/android/prueba-debug.keystore`, ver el paso 6).
   - Cuando la app esté en Google Play, otro cliente **Android** con la huella SHA-1 de la **clave de firma de apps** que muestra Play Console (en **Prueba y lanzamiento**, **Integridad de la app**). Si cambiás el identificador de la app, que todavía es provisorio, cambiá también el paquete en los clientes de Android.
   - Cuando ya no repartas APK de prueba, borrá el cliente `Sendero Android (prueba)`. La clave de prueba está en el repositorio, así que cualquiera con acceso a él podría firmar una app que pida cuentas de Google en nombre de Sendero.
4. En **Público**: mientras la app esté **En prueba**, solo pueden entrar con Google las cuentas que agregues como usuarios de prueba (hasta 100). Agregá la tuya y las de quienes prueben la app. Para abrirla a todos, tocá **Publicar app**: Sendero solo pide el correo y el perfil básico, así que Google no exige verificar la app.
5. En Render, en **Environment**, agregá `GOOGLE_CLIENT_IDS` con el ID del cliente web y guardá: Render vuelve a desplegar solo. Los cambios en Google Cloud pueden tardar de 5 minutos a unas horas en funcionar.
6. Probalo: en el sitio y en el APK nuevo, tocá **Ya tengo una cuenta**: tiene que aparecer **Continuar con Google**. Si el botón no aparece en la web, revisá que la dirección del sitio esté en los orígenes autorizados, tal cual.

Cómo funciona: la app recibe de Google un comprobante firmado y el servidor lo verifica con las claves públicas de Google. Guardamos solo el correo y el identificador de la cuenta de Google. Si ya había una cuenta con ese correo, se unen. Si esa cuenta se creó con contraseña y nunca confirmó el correo con un código, su contraseña deja de valer y se cierran sus sesiones: así nadie puede crear una cuenta con el correo de otra persona y quedarse adentro. La app se lo explica a la persona al entrar.

**Sobre el plan gratis:** para probar alcanza. El servicio se duerme a los 15 minutos sin uso y el primer pedido después tarda hasta un minuto. La limpieza de códigos vencidos corre cada vez que el servidor arranca, así que también se hace aunque duerma. La app no se traba: guarda todo en el dispositivo y funciona sin conexión; solo entrar a la cuenta y sincronizar esperan (la app espera hasta 65 segundos y, si tarda más, lo avisa). Para el lanzamiento con gente de verdad conviene el plan Starter, que no se duerme.

## 6. Probar el sitio

Antes de seguir con las tiendas, probá esto en tu teléfono y en una computadora:

- Abrí el sitio, tocá Empezar, elegí un curso, el nivel, la meta y el recordatorio, y creá tu cuenta con tu correo y una contraseña. Después hacé una lección.
- En otro navegador o dispositivo, tocá Ya tengo una cuenta y entrá con el mismo correo y contraseña: tiene que aparecer tu progreso.
- Con Resend configurado, probá ¿Olvidaste tu contraseña?: el código tiene que llegar en menos de un minuto (si no llega, mirá en spam y en el registro de Resend).
- Abrí `/privacidad`, `/terminos`, `/licencias` y `/borrar-cuenta`: tienen que tener tus datos, sin nada PENDIENTE.
- Al crear una cuenta, tocá «Crear cuenta» sin marcar la casilla de los términos: la app tiene que pedirte que la marques.
- En Perfil, Cuenta, probá borrar la cuenta con un correo de prueba.

El sitio también se puede instalar como app: en Chrome, con "Instalar app"; en el iPhone, desde Safari con Compartir y "Agregar a inicio".

**La app de Android en tu teléfono, sin Google Play:**

1. En GitHub, en **Settings**, **Secrets and variables**, **Actions**, pestaña **Variables**, creá `PUBLIC_URL` con la dirección del sitio.
2. En **Actions**, elegí **APK de prueba** y tocá **Run workflow**. Tarda unos 10 minutos.
3. En la página de la ejecución, en **Artifacts**, descargá el `.apk`, pasalo al teléfono y abrilo. Android te va a pedir permiso para instalar apps que no vienen de la tienda.

Todos los APK de prueba se firman con la misma clave de depuración, `mobile/android/prueba-debug.keystore` (está en el repositorio a propósito: no sirve para Google Play), así que cada APK nuevo se instala encima del anterior sin borrar nada. Su huella SHA-1 es la que va en Google Cloud para Entrar con Google. La app de Google Play se firma con otra clave: para pasar del APK de prueba a la de Google Play, desinstalá primero el de prueba.

## 7. Android: Google Play

### 7.1 La cuenta

En play.google.com/console creá una cuenta de desarrollador (US$25, una sola vez). Google pide verificar tu identidad con un documento y una dirección (la de tu perfil de pagos; no acepta casillas postales). Puede tardar unos días.

- **Cuenta personal:** antes de publicar, la app tiene que pasar una prueba cerrada con **al menos 12 personas durante 14 días seguidos** (es la regla para las cuentas personales creadas después de noviembre de 2023). Conseguí esas 12 personas con tiempo: necesitan un teléfono Android y una cuenta de Google.
- **Cuenta de organización:** es para empresas y necesita su número D-U-N-S (gratis; puede tardar hasta 30 días). No pide la prueba de 12 personas. Si empezás con una cuenta personal y después armás una empresa, Google deja convertirla en cuenta de organización y la app sigue ahí, con sus usuarios. Cuándo conviene la empresa está en LEGAL.md, sección 1.
- **Comerciante o no:** antes del 1 de febrero de 2027 tenés que declarar en Play Console si sos «comerciante». Si te declarás comerciante, desde el 1 de marzo de 2027 tu dirección y tu teléfono se muestran en la ficha. Qué conviene está en LEGAL.md, sección 3.

### 7.2 La llave de subida

Las apps se firman con una llave tuya. Se crea una sola vez (hace falta Java, que viene con Android Studio):

```sh
keytool -genkeypair -v -keystore subida.jks -alias subida -keyalg RSA -keysize 2048 -validity 10000
```

Guardá el archivo `subida.jks` y sus contraseñas en un lugar seguro, con copia (por ejemplo en un gestor de contraseñas). Nunca lo subas al repositorio. Google firma la versión final con su propia llave ("Firma de apps de Play"), así que si algún día perdés esta, se puede reemplazar pidiéndolo en Play Console.

### 7.3 Compilar el paquete (.aab)

Antes de la primera subida, el identificador de la app tiene que estar definido (paso 1).

**En GitHub, sin instalar nada:** en el repositorio, **Settings**, **Secrets and variables**, **Actions**:

- En **Secrets**, creá:
  - `ANDROID_KEYSTORE_BASE64`: el archivo `subida.jks` convertido a texto. En Mac: `base64 -i subida.jks | pbcopy`. En Linux: `base64 -w0 subida.jks`. En Windows (PowerShell): `[Convert]::ToBase64String([IO.File]::ReadAllBytes("subida.jks")) | Set-Clipboard`.
  - `ANDROID_KEYSTORE_PASSWORD` y `ANDROID_KEY_PASSWORD`: las contraseñas que elegiste.
  - `ANDROID_KEY_ALIAS`: `subida`.
- En **Variables**, creá `PUBLIC_URL` con la dirección del sitio (`https://...`).

Después, en **Actions**, **App de Android**, **Run workflow**. Cuando termina, el paquete queda para descargar al final de la página de esa ejecución (sendero-android).

**En tu computadora:** con JDK 21 y Android Studio, creá `mobile/android/keystore.properties`:

```
storeFile=/ruta/completa/a/subida.jks
storePassword=...
keyAlias=subida
keyPassword=...
```

y corré `cd mobile && npm ci && npm run android:aab`. El paquete queda en `mobile/android/app/build/outputs/bundle/release/app-release.aab`.

### 7.4 La app en Play Console

1. **Crear app:** nombre `Sendero: aprendé paso a paso`, idioma predeterminado Español (Latinoamérica), app, gratis.
2. **Configurar la app** (en el Panel). Las respuestas están en `tiendas/textos-tiendas.md`:
   - Política de privacidad: `https://TU-SITIO/privacidad`.
   - Acceso a la app: indicá la cuenta de prueba (el correo y la contraseña de `REVIEW_LOGIN`).
   - Anuncios: no tiene.
   - Clasificación del contenido (cuestionario de IARC), público objetivo (13 años o más) y seguridad de los datos (ahí va también `https://TU-SITIO/borrar-cuenta` como dirección para borrar la cuenta). No marques que la app está pensada para chicos: eso la mete en las reglas de Familias.
   - Funciones financieras: la app enseña finanzas pero no ofrece servicios financieros ("Mi app no ofrece funciones financieras").
3. **Ficha de Play Store:** los textos de `tiendas/textos-tiendas.md`, el ícono `tiendas/imagenes/play-icono-512.png`, la imagen destacada `play-destacada.png` y las capturas `play-1.png` a `play-6.png`.

### 7.5 Pruebas y publicación

1. **Prueba interna:** subí el `.aab`, agregate como tester y probá la app en tu teléfono desde el enlace que da Play Console.
2. **Prueba cerrada:** creá una versión, agregá a tus 12 personas (por correo o con un grupo de Google) y mandales el enlace para que acepten. Tienen que quedar anotadas 14 días seguidos. Los mensajes para invitarlas, qué pedirles que prueben y las preguntas para después están en `tiendas/kit-testers.md`.
3. **Acceso a producción:** pasados los 14 días, en el Panel aparece "Solicitar acceso a producción". Google hace unas preguntas sobre la prueba y revisa en unos días.
4. **Producción:** creá la versión de producción con el mismo `.aab` (o uno más nuevo). En países, elegí **solo Argentina**: los textos legales están escritos para la ley argentina (LEGAL.md, sección 3). Mandala a revisión.

## 8. iPhone: App Store

**Por ahora no.** Decidiste empezar solo con Android. La app de iOS ya está armada. Esta sección queda para cuando quieras sumar iPhone:

- hace falta pagar Apple Developer (US$99 por año);
- el Bundle ID va a ser el mismo identificador del paso 1.

### 8.1 La cuenta

En developer.apple.com/programs, inscribite en el Apple Developer Program (US$99 por año). Hace falta un Apple Account con verificación en dos pasos. Como persona, en la tienda aparece tu nombre como vendedor; como organización, el de la empresa (y hace falta su número D-U-N-S).

### 8.2 El identificador y la app

1. En **Certificates, Identifiers & Profiles**, **Identifiers**, agregá un **App ID** de tipo App con el Bundle ID explícito: el identificador del paso 1 (hoy `com.senderoestudio.app`) (no hace falta marcar ninguna capacidad: los recordatorios son notificaciones locales).
2. En appstoreconnect.apple.com, **Apps**, **+**, **Nueva app**: iOS, nombre `Sendero: aprendé paso a paso` (si está tomado, probá otro), idioma principal Español (México), el Bundle ID de arriba y un SKU, por ejemplo `sendero-ios`.

### 8.3 Compilar y subir a TestFlight desde GitHub (sin Mac)

1. En App Store Connect, **Usuarios y acceso**, **Integraciones**, **App Store Connect API**, **Claves de equipo**: generá una clave con el rol **Admin** (hace falta para que Apple cree los certificados de firma). Descargá el archivo `.p8` (se puede bajar una sola vez) y anotá el **Key ID** y el **Issuer ID**.
2. Tu **Team ID** está en developer.apple.com, **Account**, **Membership details**.
3. En GitHub, **Settings**, **Secrets and variables**, **Actions**, creá los secretos `APPLE_TEAM_ID`, `ASC_KEY_ID`, `ASC_ISSUER_ID` y `ASC_KEY_P8` (el contenido completo del `.p8`, abierto con un editor de texto, con las líneas BEGIN y END). La variable `PUBLIC_URL` es la misma que para Android.
4. En **Actions**, **App de iOS**, **Run workflow**. Tarda unos 20 minutos. Después Apple procesa la versión (otros 10 a 30 minutos) y aparece en **TestFlight**. Instalá la app TestFlight en tu iPhone, agregate como tester interno y probala.

Este paso no se pudo probar desde acá porque necesita una Mac de GitHub y tu cuenta de Apple. Si falla, el registro de la ejecución dice por qué; lo más común es que el Bundle ID no esté registrado, que la clave no tenga el rol Admin o que la versión ya se haya usado.

**Con una Mac:** `cd mobile && npm ci && npm run ios` abre el proyecto en Xcode. En **Signing & Capabilities** elegí tu equipo, y después **Product**, **Archive**, **Distribute App**, **App Store Connect**.

### 8.4 La ficha y la revisión

En la app de App Store Connect completá, con lo que está en `tiendas/textos-tiendas.md`:

- Textos (subtítulo, texto promocional, descripción, palabras clave), categoría Educación, precio gratis y países.
- Capturas de iPhone de 6,9 pulgadas: `tiendas/imagenes/iphone-1.png` a `iphone-6.png`.
- Privacidad de la app, clasificación por edad (queda 4+), URL de la política de privacidad y URL de soporte (puede ser la del sitio).
- **Información para la revisión:** tu contacto, las notas y la cuenta de prueba (el correo y la contraseña de `REVIEW_LOGIN`).

Elegí la versión que subiste y tocá **Enviar a revisión**. Apple suele responder en uno a tres días. A veces rechaza apps que ven como "un sitio web envuelto"; si pasa, respondé contando lo que la app hace en el teléfono: funciona sin conexión, lee las tarjetas con la voz del sistema, manda el recordatorio diario, vibra al fallar y comparte el certificado.

## 9. Cada actualización

- **El sitio:** cada cambio que subís a `main` en GitHub se publica solo en Render en unos minutos. Quien ya usaba el sitio recibe la versión nueva al volver a abrirlo (a veces, la segunda vez que lo abre: la primera la descarga).
- **Las apps:** cambiá la versión en `package.json` (por ejemplo de `1.0.0` a `1.0.1`; cada subida a una tienda necesita una versión nueva), subí el cambio y corré **App de Android** y **App de iOS** en Actions. Para Android también sirve crear una etiqueta: `git tag v1.0.1 && git push --tags`. Después subí el `.aab` a Play Console y mandá la versión de iOS a revisión.
- **Lecciones nuevas:** van dentro de las apps, así que llegan con una versión nueva de la app (y al sitio con el siguiente despliegue).
- **Los textos legales:** si cambiás la política o los términos, seguí LEGAL.md, sección 5. Hay que avisar con 15 días de anticipación y pedir que la gente acepte la versión nueva.

## 10. Lo que conviene guardar

- `subida.jks` y sus contraseñas (Android).
- El archivo `.p8` de App Store Connect, su Key ID y el Issuer ID (iOS).
- La dirección de Neon y la clave de Resend.
- El correo y la contraseña de `REVIEW_LOGIN`.

Ninguna de estas cosas va en el repositorio: se cargan en Render y en los secretos de GitHub.
