# Lo legal de Sendero

Esta guía reúne lo que la app necesita para publicarse en Argentina con todo en regla:

- lo que ya está hecho;
- lo que tenés que completar o tramitar vos;
- lo que prometen los textos legales y tenés que cumplir.

Está armada con las normas vigentes a diciembre de 2026 (las fuentes están al final). **No reemplaza a un abogado.** Antes del lanzamiento, conviene que un abogado de Argentina la revise: qué revisar está en la sección 9.

## Lo que ya está hecho

**Las páginas legales.** Se publican en el sitio y también van dentro de la app de Android.

- **Política de privacidad** (`/privacidad`). Lo que pide la Ley 25.326 de protección de datos (art. 6):
  - quién es responsable y su domicilio;
  - qué datos se guardan y para qué;
  - con quién se comparten;
  - cuánto tiempo se guardan;
  - tus derechos y cómo ejercerlos.

  Además cubre el consentimiento para guardar datos en Estados Unidos (art. 12 de la ley y de su decreto), los menores, la seguridad y los cambios. Al final lleva las leyendas que pide la AAIP.
- **Términos y condiciones** (`/terminos`). Escritos según la Ley 24.240 de Defensa del Consumidor y la lista nueva de cláusulas abusivas (Disposición 377/2026). Tienen:
  - la identificación completa del proveedor, como pide la Resolución 270/2020;
  - un resumen de lo más importante;
  - avisos sobre los cursos: finanzas no es asesoramiento y los certificados no son títulos oficiales.

  No hay cláusulas que limiten tu responsabilidad, que te dejen cambiar las reglas sin aviso o que obliguen a la gente a litigar lejos de su domicilio.
- **Licencias y créditos** (`/licencias`). Las fotos (Unsplash), las letras (licencia OFL) y el software de terceros con sus licencias completas (MIT y Apache 2.0). Los avisos sobre las marcas Python y Android.
- **Borrar la cuenta** (`/borrar-cuenta`). Cómo borrar la cuenta y qué se borra. Google Play exige esta página.

**En la app.**

- **Cuenta obligatoria:** para usar la app hay que crear una cuenta con correo y contraseña (o entrar a una). La política explica que sin cuenta no se puede usar y por qué.
- **Crear la cuenta:** pide marcar una casilla que no viene marcada. Con ella, la persona acepta los términos y la política y da su consentimiento expreso para que sus datos se guarden en servidores de Estados Unidos (la ley no deja pasar datos a países sin una protección equivalente, salvo que la persona lo consienta de forma expresa). Sin la casilla, no se crea la cuenta (el servidor también lo controla).
- **El servidor** guarda qué versión de los textos aceptó cada cuenta y cuándo (`legal_version` y `legal_at`).
- **El correo con el código** (para recuperar la contraseña) lleva los enlaces a los términos y a la política.
- **En Perfil**, al pie, están los enlaces a las tres páginas.

**Las fotos.** Se revisaron las 46:

- las 17 que van en la app, a tamaño grande;
- las demás, a simple vista, y quedaron anotadas para revisarlas antes de usarlas;
- se retiraron las que muestran personas reconocibles o marcas;
- a dos se les borraron marcas (una etiqueta en una notebook y el logo de una mochila);
- en `fotos/FUENTES.md` está de dónde salió cada una.

La app solo trae las 17 que puede mostrar.

## 1. Tus datos en `app.config.json`

La ley exige que la política y los términos digan quién es responsable y cómo encontrarlo. Mientras alguno de estos datos diga PENDIENTE, el armado para publicar se detiene. Ya están tu nombre, tu CUIT o CUIL, tu domicilio y tu correo: falta `site`, que llega con el dominio o con la dirección que te da Render.

| Campo | Qué poner | Por qué |
|---|---|---|
| `owner` | Tu nombre completo, o la razón social si tenés una empresa | Identidad del responsable de los datos (Ley 25.326, art. 6) y del proveedor (Res. 270/2020) |
| `taxId` | Tu CUIT, o tu CUIL si todavía no estás inscripto en ARCA, con guiones | La Res. 270/2020 pide el CUIT del proveedor. En una persona, CUIT y CUIL suelen ser el mismo número. |
| `address` | Calle y número, localidad y provincia | La ley pide el domicilio del responsable. Este domicilio va a ser público. |
| `contact` | Un correo que leas seguido, por ejemplo `hola@tu-dominio` | Ahí llegan los pedidos de datos y los reclamos, que tienen plazos (sección 6) |
| `site` | La dirección del sitio, con `https://` | Los enlaces de la app y del correo |
| `aaip` | El número de inscripción en la AAIP, cuando lo tengas (sección 2) | Si está, la política lo muestra |
| `legalVersion` y `updated` | Ya están en `1` y en la fecha en que se escribieron los textos | Se cambian solo cuando cambian los textos (sección 5) |

**Sobre el domicilio.** Tiene que ser una dirección real donde puedas recibir notificaciones. Si no querés publicar tu casa, hay opciones:

- un local u oficina;
- una oficina virtual o un coworking que ofrezca domicilio comercial;
- el domicilio de un estudio contable que lo ofrezca.

**¿Tu nombre o una empresa?** Mientras Sendero sea gratis, alcanza con tu nombre. Una empresa (lo más simple es una SAS, que puede tener un solo socio) separa tu patrimonio del de Sendero, pero cuesta mucho para una app que todavía no cobra:

| | Con tu nombre | Con una SAS |
|---|---|---|
| Para empezar | Nada: alcanza con tu CUIL | En CABA, unos $700.000 a $820.000 entre tasas y honorarios, más el capital mínimo (unos $800.000, que no es un gasto: queda en la empresa) |
| Por mes | Nada mientras no cobres. Al cobrar, el monotributo: desde $49.527 (categoría A, de agosto de 2026 a enero de 2027), con la jubilación y la obra social incluidas | El contador (unos $120.000 a $250.000), IVA, Ingresos Brutos, Ganancias y el balance anual, aunque no facture. Una sociedad no puede estar en el monotributo |
| Si hay un reclamo | Respondés con todo lo tuyo | Responde la empresa con lo suyo. No es un escudo total: si la empresa se usa para no pagar, o si como administrador causás un daño por tu culpa, un juez puede hacerte responder igual |
| Qué se publica | Tu nombre, tu CUIT o CUIL y el domicilio que elijas (arriba) | Los datos de la empresa |
| Google Play | Cuenta personal: antes de publicar, una prueba cerrada con 12 personas durante 14 días | Cuenta de organización: hace falta el número D-U-N-S de la empresa (gratis; puede tardar hasta 30 días). No pide la prueba de 12 personas |

Conviene armar la empresa cuando pase alguna de estas cosas:

- vas a cobrar Pro y no querés que Google Play muestre la dirección de tu casa (sección 3);
- lo que facturás se acerca al tope del monotributo;
- se suman socios o inversores;
- contratás gente;
- Sendero tiene tantos usuarios que un problema con sus datos podría costar más que mantener la empresa.

Empezar con tu nombre no te ata: Google deja convertir una cuenta personal en cuenta de organización, y la app sigue en la misma cuenta, con sus usuarios y sus reseñas (al revés no se puede). Cuando pases a la empresa:

1. En Play Console, cambiá el tipo de cuenta. Google pide el número D-U-N-S y verificar el sitio de la empresa.
2. Inscribí a la empresa como responsable en la AAIP (sección 2).
3. Poné los datos de la empresa en `app.config.json`. Como cambia el responsable de los datos, es un cambio de textos: corre la sección 5, con aviso y aceptación.
4. Pasá a nombre de la empresa la marca, el dominio y las cuentas de Render, Neon y Resend.

Los montos son aproximados, de fines de 2026, y cambian seguido. Antes de decidir, pedile un presupuesto a un contador.

## 2. Inscribir la base de datos en la AAIP

La Agencia de Acceso a la Información Pública (AAIP) controla la protección de datos y pide inscribir las bases de datos personales privadas. Es gratis y se hace en línea, en Trámites a Distancia (TAD), con tu clave fiscal.

1. Entrá a TAD (tramitesadistancia.gob.ar) y buscá el trámite de inscripción como **responsable de bases de datos personales privadas**. Al terminarlo te dan un número de responsable.
2. Con ese número, hacé el trámite de inscripción de la **base de datos**. Datos para completarlo:
   - **Nombre:** Usuarios de Sendero.
   - **Datos que guarda:** correo, contraseña (solo su hash), apodo, progreso de estudio y ajustes, registro de aceptación de los términos y sesiones abiertas.
   - **Finalidad:** prestar el servicio (cuenta y sincronización del progreso).
   - **Dónde se guardan:** Render (servidor) y Neon (base de datos), en Estados Unidos. Resend manda los correos con el código para recuperar la contraseña.
   - **Seguridad:** conexiones cifradas, contraseñas guardadas con scrypt y una sal por cuenta, códigos y sesiones guardados con hash, límite de intentos, acceso restringido.
3. Cuando tengas el número de inscripción, ponelo en `"aaip"` de `app.config.json`. La política de privacidad lo muestra sola.

Los nombres de los trámites en TAD pueden cambiar un poco. Si no los encontrás, buscá «bases de datos personales».

## 3. Google Play

**La cuenta** (US$25, cuando decidas pagarla):

- Como persona, Google te pide nombre legal y dirección, y verifica tu identidad con un documento.
- La dirección sale de tu perfil de pagos. Google no acepta casillas postales.

**Comerciante o no comerciante.** Google avisó que:

- **Antes del 1 de febrero de 2027**, toda cuenta tiene que declarar si es «comerciante» (trader). Si no lo hace, Google puede bloquear las actualizaciones o sacar la app.
- **Desde el 1 de marzo de 2027**, la dirección y el teléfono de quienes se declaren comerciantes son públicos en la ficha.

La definición viene de la ley europea: es comerciante quien actúa con fines de su actividad comercial o profesional. Mientras Sendero sea gratis, sin anuncios ni compras, y lo hagas a título personal, podría corresponder «no comerciante». Como hay planes de cobrar (Pro), es una de las preguntas para el abogado. Si te declarás comerciante, usá el mismo domicilio que en `app.config.json`.

**La ficha de la app** (las respuestas completas están en `tiendas/textos-tiendas.md`):

- Política de privacidad: `https://TU-SITIO/privacidad`.
- Dirección para borrar la cuenta: `https://TU-SITIO/borrar-cuenta`.
- Seguridad de los datos: correo, apodo, progreso y, si entran con Google, el identificador de la cuenta de Google (en el formulario es un «ID de usuario»). Van cifrados en tránsito, no se comparten con terceros y se pueden borrar.
- Público objetivo: 13 años o más. No marques que la app está pensada para chicos: eso la mete en las reglas de Familias, que piden mucho más.
- Anuncios: no tiene. Funciones financieras: no ofrece (enseña finanzas, que es otra cosa).
- Países: empezá **solo con Argentina**. Los textos están escritos para la ley argentina. Para la Unión Europea, por ejemplo, harían falta cambios (sus reglas de datos personales son otras).

## 4. La marca «Sendero» en el INPI

Antes de invertir en el dominio y en la campaña, conviene saber si alguien ya registró «Sendero» para algo parecido. Si lo tiene registrado en educación o en software, podría pedirte que dejes de usar el nombre.

1. En el INPI, hacé la **búsqueda de marcas idénticas** (gratis, en línea).
2. Si querés más seguridad, pedí la **búsqueda fonética** (es paga y barata): encuentra marcas que suenan parecido.
3. Si está libre, registrala en estas clases:
   - **9:** apps y software que se descargan;
   - **41:** educación y cursos;
   - **42**, si querés: software como servicio.

Los aranceles se actualizan seguido (la Resolución 75/2026 los fija en módulos). Mirá el valor actual en la página del INPI.

## 5. Cuando cambien los textos legales

Por la Disposición 377/2026, el proveedor no puede cambiar las reglas por su cuenta. Lo que prometen los términos:

1. Avisar en la app y por correo **al menos 15 días antes**, contando qué cambia.
2. La versión nueva rige para cada persona **recién cuando la acepta**. Quien no la acepta puede borrar su cuenta sin costo.

Cada vez que cambies los términos o la política:

- subí `legalVersion` en `app.config.json` (de `1` a `2`, por ejemplo);
- cambiá `updated` a la fecha nueva;
- publicá una versión nueva.

**Si solo cambian tus datos de contacto** (`contact` o `address`), no hace falta todo eso: cambialos en `app.config.json` y publicá, sin subir `legalVersion`. Los términos (cláusula 16) y la política ya dicen que actualizar esos datos no cambia lo acordado. Si cambia el domicilio, actualizalo también en la AAIP y en Google Play.

**Historial:**

- Versión 1 (28 de diciembre de 2026): la primera.
- Versión 2 (2 de enero de 2027): se sumó Entrar con Google (qué datos da Google, el botón de Google en la web, la unión de cuentas con el mismo correo) en la política y en los términos. Se publicó en la etapa de prueba, sin usuarios reales, así que no hizo falta el aviso de 15 días. Las cuentas de prueba que aceptaron la versión 1 la conservan hasta aceptar la 2.

**Falta construir, antes del primer cambio con usuarios reales:**

- la pantalla que le pide a cada cuenta aceptar la versión nueva (el servidor ya guarda qué versión aceptó cada una y solo deja subirla);
- el envío del aviso por correo a todas las cuentas.

Cuando llegue ese momento, pedímelo: son cambios cortos.

## 6. Lo que prometen los textos (y tenés que cumplir)

| Qué | Plazo |
|---|---|
| Pedido de acceso a los datos | Responder dentro de los **10 días corridos** (Ley 25.326, art. 14) |
| Pedido de corrección o de supresión | Dentro de los **5 días hábiles** (art. 16) |
| Consultas y reclamos | Como máximo dentro de los **10 días hábiles** |
| Alguien entró a una cuenta sin permiso | Cerrar todas las sesiones de esa cuenta |
| Incidente de seguridad | Avisar por correo a las personas afectadas lo antes posible: qué pasó, qué datos alcanzó y qué se hizo |
| Cambio de la política de privacidad | Avisar en la app y por correo antes de que rija |
| Cambio de los términos | Avisar con 15 días de anticipación (sección 5) |
| Dejar de ofrecer Sendero | Avisar con al menos 30 días de anticipación |

**Cómo atender un pedido de datos.** La cuenta es el correo. Pedile a la persona que te escriba desde el mismo correo de su cuenta; así sabés que es ella. Guardá cada pedido en una lista simple: fecha, qué pidió y cuándo respondiste.

Las consultas se corren en la base de Neon (en su página, **SQL Editor**). Cambiá el correo de ejemplo por el de la persona.

```sql
-- ver qué datos hay de una cuenta (pedido de acceso)
select u.email, u.created_at, u.last_login, u.legal_version, u.legal_at,
       k.k as clave, k.v as valor
from users u left join kv k on k.user_id = u.id and not k.deleted
where u.email = 'persona@ejemplo.com';

-- cerrar todas las sesiones de una cuenta (alguien entró sin permiso)
delete from sessions where user_id = (select id from users where email = 'persona@ejemplo.com');

-- borrar una cuenta y todos sus datos (si no puede hacerlo desde la app)
delete from users where email = 'persona@ejemplo.com';
```

Al borrar la cuenta se borran también sus sesiones y su progreso: la base los borra en cascada. Si la persona solo pidió un código y nunca creó la cuenta, su correo queda en `login_codes` y se borra solo un día después de que el código vence (con el plan gratis de Render, cuando el servidor se despierta, si estaba dormido).

**Los proveedores.** Render, Neon y Resend procesan datos por cuenta tuya. Al crear cada cuenta, buscá si ofrecen un acuerdo de tratamiento de datos (DPA), aceptalo y guardá una copia. La AAIP aprobó cláusulas modelo para las transferencias internacionales: preguntale al abogado si conviene sumarlas.

## 7. Cuando llegue Pro (los pagos)

Cobrar cambia varias cosas. Antes de lanzar Pro:

- **Empresa:** fijate si ya conviene armarla (sección 1).
- **Impuestos:** inscribite en ARCA (el monotributo suele alcanzar al empezar) y emití facturas. Cómo facturar lo que paga Google es una pregunta para un contador.
- **Cobro:** dentro de la app de Android, los pagos de contenido digital van por la facturación de Google Play.
- **Botón de arrepentimiento** (Res. 424/2020): quien compra por internet tiene 10 días para arrepentirse, y el botón para hacerlo tiene que estar a la vista.
- **Botón de baja** (Res. 316/2018): si hay suscripción, darse de baja tiene que ser tan fácil como suscribirse.
- **Precios:** siempre el precio final, con impuestos.
- **Los textos:** actualizar los términos (la sección de funciones pagas) y la política (qué datos de pago maneja Google). Es un cambio de textos, así que corre la sección 5. Los términos ya prometen que el progreso y los certificados siguen siendo gratis.

## 8. Fotos y contenido

- **Una foto nueva:** seguí los pasos de `fotos/FUENTES.md`. Nada de caras reconocibles ni marcas, y anotá de dónde salió.
- **Cursos de finanzas:** son educativos. Dar asesoramiento de inversiones personalizado requiere registrarse en la CNV, así que los cursos no recomiendan productos ni inversiones concretas y llevan el aviso de los términos.
- **Python:** se usa el nombre para describir el curso, con el aviso de marca de la Python Software Foundation. No uses el logo de Python.

## 9. Qué tiene que revisar un abogado

Llevale esta guía y las cuatro páginas legales. En `revision-legal/` están en PDF, con tus datos (la dirección del sitio todavía es de ejemplo). Pedile que revise:

1. Que tus datos y el domicilio estén bien, y si te conviene publicar con tu nombre o con una empresa (sección 1).
2. La inscripción en la AAIP y si hace falta algo más para tu caso.
3. El texto de la casilla de consentimiento para guardar datos en Estados Unidos, y los acuerdos con Render, Neon y Resend.
4. Que los términos cumplan la Disposición 377/2026 y la Resolución 270/2020. Incluida la frase de la cláusula 16 que deja actualizar los datos de contacto sin pedir que se acepte nada de nuevo.
5. Lo de menores: desde 13 años, y de 13 a 17 con conocimiento de su madre, padre o persona a cargo (Resolución 4/2019 de la AAIP).
6. Si te conviene declararte comerciante en Google Play.
7. La marca: el resultado de la búsqueda en el INPI y el registro.
8. Para Pro: impuestos, el botón de arrepentimiento y el de baja.

## 10. Calendario

| Cuándo | Qué |
|---|---|
| Antes de publicar | Completar `site` en `app.config.json` (tus datos ya están), elegir el dominio, buscar la marca en el INPI, inscribir la base en la AAIP y hacer revisar todo por el abogado |
| Antes del 1 de febrero de 2027 | Declarar en Play Console si sos comerciante |
| 1 de marzo de 2027 | Google empieza a mostrar los datos de quienes son comerciantes |
| Cada cambio de textos | Aviso con 15 días de anticipación y aceptación (sección 5) |
| Antes de cobrar | La sección 7 completa |

## Fuentes

**Datos personales**

- [AAIP: inscribir bases de datos privadas](https://www.argentina.gob.ar/aaip/datospersonales/registrar-bases-privadas)
- [AAIP: inscribirse como responsable de bases de datos privadas](https://www.argentina.gob.ar/servicio/inscribir-un-responsable-de-bases-de-datos-personales-privadas)
- [AAIP: tus derechos y cómo reclamar](https://www.argentina.gob.ar/aaip/datospersonales/derechos)
- [AAIP: transferencias internacionales](https://www.argentina.gob.ar/transferencias-internacionales)
- [AAIP: cláusulas modelo para transferencias](https://www.argentina.gob.ar/noticias/la-aaip-aprobo-clausulas-contractuales-modelo-de-la-ripd-para-transferencias)
- [Decreto 1558/2001, que reglamenta la Ley 25.326](https://www.argentina.gob.ar/normativa/nacional/70368/texto)
- [Resolución AAIP 4/2019 (menores)](https://www.argentina.gob.ar/normativa/318874_res4AAIP_pdf/archivo)
- [Resolución AAIP 14/2018](https://www.argentina.gob.ar/normativa/nacional/norma-307621/texto)
- [Guía de privacidad para apps (Disposición 18/2015), comentada por Marval](https://www.marval.com/publicacion/privacidad-para-aplicaciones-de-software-12631)
- [Proyecto de reforma de la ley de datos personales (Allende)](https://allende.com/privacidad-y-ciberseguridad/se-reintroduce-en-el-congreso-el-proyecto-de-reforma-integral-del-regimen-argentino-de-proteccion-de-datos-personales-08-12-2026/)

**Defensa del consumidor**

- [Disposición 377/2026 (cláusulas abusivas)](https://www.argentina.gob.ar/normativa/nacional/disposici%C3%B3n-377-2026-423801/texto) y [el comentario de Allende](https://allende.com/privacidad-y-ciberseguridad/nuevo-listado-de-clausulas-abusivas-en-contratos-de-consumo-03-18-2026/)
- [Resolución 270/2020 (contratos por internet)](https://www.argentina.gob.ar/normativa/nacional/norma-341933/texto) y [el comentario de Marval](https://www.marval.com/publicacion/nueva-normativa-sobre-contrataciones-a-traves-de-plataformas-web-13794)
- [Resolución 424/2020 (botón de arrepentimiento)](https://www.argentina.gob.ar/normativa/nacional/norma-342869/texto)
- [Resolución 316/2018 (botón de baja)](https://www.argentina.gob.ar/normativa/nacional/norma-310734/texto)
- [Ley 24.240, artículo 37](https://proconsumer.org.ar/art-37/)
- [Disposición 890/2025 (Ventanilla Federal Única de Reclamos)](https://www.argentina.gob.ar/normativa/nacional/norma-416600/texto)

**Google Play**

- [Ayuda de Play Console: estado de comerciante](https://support.google.com/googleplay/android-developer/answer/13628312)
- [Android Authority: Google va a publicar las direcciones de los desarrolladores](https://www.androidauthority.com/google-forcing-developers-publish-addresses-online-3739622)
- [Shattered: la dirección pública desde el 1 de marzo de 2027](https://shattered.io/google-play-developer-address-public-trader-status-march-1-2027-nov-27/)
- [Ayuda de Play Console: elegir el tipo de cuenta](https://support.google.com/googleplay/android-developer/answer/13634885)
- [Ayuda de Play Console: pasar de cuenta personal a cuenta de organización](https://support.google.com/googleplay/android-developer/answer/16260648)
- [Ayuda de Play Console: la prueba cerrada de las cuentas personales](https://support.google.com/googleplay/android-developer/answer/14151465)

**Tu nombre o una empresa**

- [Ley 27.349, texto actualizado (la SAS, art. 34)](https://www.argentina.gob.ar/normativa/nacional/ley-27349-273567/actualizacion) y [su resumen en Derecho Fácil](https://www.argentina.gob.ar/justicia/derechofacil/leysimple/sociedad-por-acciones-simplificada-sas)
- [Contaonline: cuánto cuesta constituir y mantener una SAS en 2026](https://www.contaonline.com.ar/blog/cuanto-cuesta-mantener-una-sas-2026/)
- [Contablix: costo de mantener una SAS o SRL en 2026](https://contablix.ar/sociedades)
- [Perfil: la tabla del monotributo desde agosto de 2026](https://www.perfil.com/noticias/economia/arca-publico-nueva-tabla-monotributo-cuales-escalas-topes-cuotas-desde-agosto-2026-a40.phtml)

**Marcas, fotos y finanzas**

- [Python Software Foundation: uso de la marca](https://www.python.org/psf/trademarks/)
- [Licencia de Unsplash](https://unsplash.com/license) y [qué no cubre: personas y marcas](https://help.unsplash.com/articles/2612329-releases-and-trademarks)
- [CNV: agente asesor global de inversión](https://www.argentina.gob.ar/servicio/inscribirse-como-agente-asesor-global-de-inversion-aagi)
- [INPI: registrar una marca](https://www.argentina.gob.ar/inpi/marcas/registrar-una-marca), [Resolución 75/2026 (aranceles)](https://www.argentina.gob.ar/normativa/nacional/norma-424092/texto) y [cuánto cuesta (iProfesional)](https://www.iprofesional.com/legales/450317-cuanto-cuesta-registrar-una-marca-en-el-inpi-y-que-factores-influyen-en-el-precio)
