# Kit para quienes prueban Sendero

Google Play pide que una cuenta de desarrollador personal nueva haga una **prueba cerrada con al menos 12 personas**, que estén anotadas **14 días seguidos**, antes de poder publicar la app para todos. Si alguien se da de baja antes, su cuenta de días vuelve a empezar. Google no dice más que eso, pero varios desarrolladores cuentan que les rechazaron el pedido cuando casi nadie abría la app: conviene que la usen varias veces en esas dos semanas, no solo que la instalen.

Este kit tiene dos etapas:

1. **Ahora, sin Google Play:** la gente prueba el sitio y el APK de prueba. Sirve para juntar a las 12 personas, encontrar errores y tener comentarios antes de pagar los US$25.
2. **Con la cuenta de Google Play:** la prueba cerrada de 14 días, con las mismas personas.

Guardá la lista de quienes prueban (nombre, correo de Google y fechas) **fuera del repositorio**, por ejemplo en una planilla tuya: son datos personales de otras personas.

## Etapa 1: probar antes de Google Play

### El mensaje

> Hola, [nombre]. Estoy haciendo Sendero, una app para aprender de a poco, con lecciones cortas de unos 5 minutos: Python, Excel y planillas, inglés para viajar, inglés para el trabajo, finanzas personales y Blood, un lenguaje de programación nuevo.
>
> Todavía no está en Google Play y me ayudaría mucho que la pruebes unos días. Se puede usar de dos formas:
>
> - En el navegador, en la compu o en el celular: https://sendero-2b70.onrender.com (la primera vez puede tardar hasta un minuto en abrir, porque el servidor de prueba se duerme).
> - En Android, instalando este archivo: [ENLACE AL APK]. El teléfono te va a pedir permiso para instalar una app que no viene de la tienda.
>
> Creás una cuenta con tu correo o con Google, elegís un curso y listo. Si algo no anda o ves un error en una lección, tocá «¿Ves un error en este ejercicio? Avisanos», abajo del ejercicio, o escribime. Dentro de una semana te mando cuatro preguntas cortas. Gracias.

Para Entrar con Google, mientras Google Cloud esté «En prueba», agregá el correo de cada persona como usuario de prueba (PUBLICAR.md, Entrar con Google, paso 4). Si no, que use su correo y una contraseña.

### Qué les pedís que prueben

Mandáselo a quien quiera ayudar más. No hace falta todo:

- Crear la cuenta: con correo y contraseña o con Google.
- Hacer la primera lección de un curso y volver al día siguiente.
- Un ejercicio de código en Python o una fórmula en Excel.
- Escuchar una frase en inglés (el botón del parlante) y escribir una respuesta.
- Activar el recordatorio diario y ver si llega.
- Cambiar el tema a oscuro en Perfil.
- Hacer una lección en modo avión: tiene que andar y guardarse al volver la conexión.
- Entrar a la misma cuenta en otro dispositivo y ver el progreso.

### Las cuatro preguntas (a la semana)

1. ¿Qué curso probaste y cuántas lecciones hiciste?
2. ¿Qué fue lo que más te gustó?
3. ¿Qué te confundió, te costó o no anduvo? Si algo falló, decime el modelo del celular o el navegador.
4. Del 0 al 10, ¿cuánto se la recomendarías a alguien? ¿Por qué?

Guardá las respuestas: al pedir el acceso a producción, Google pregunta cómo fue la prueba, qué comentarios hubo y qué cambiaste.

## Etapa 2: la prueba cerrada en Google Play

### Antes de invitar

1. Con la cuenta de Google Play creada y la app cargada (PUBLICAR.md, sección 7), en **Prueba**, **Prueba cerrada**, creá una pista y subí el `.aab`.
2. En **Verificadores**, creá una lista de correo con los correos de Google de las 12 personas o más (conviene invitar a 15 o 16, por si alguien se baja).
3. Copiá el **enlace para unirse en la web** que muestra esa pantalla.

### El mensaje

> Hola, [nombre]. Sendero ya está en Google Play, en una prueba cerrada, y para poder publicarla para todos Google pide que 12 personas la tengan instalada durante 14 días seguidos. ¿Me ayudás?
>
> 1. Desde el celular, entrá a este enlace con tu cuenta de Google [correo que me pasaste] y tocá «Convertirte en verificador»: [ENLACE PARA UNIRSE]
> 2. Instalá Sendero desde el enlace a Google Play que aparece ahí. Si tenías el APK de prueba, desinstalalo antes: tu progreso queda guardado en tu cuenta.
> 3. No la desinstales ni te des de baja de la prueba por 14 días.
> 4. Abrila cuando puedas, aunque sea para una lección corta algunos días de la semana.
>
> Si algo no anda, escribime o usá «Avisanos» en la app. Te aviso cuando terminen los 14 días. Gracias.

### Durante los 14 días

- Anotá en tu planilla el día en que cada persona se unió. Los 14 días cuentan desde que hay 12 anotadas a la vez.
- A la semana, mandá las cuatro preguntas de arriba.
- Si alguien se baja, invitá a otra persona enseguida.
- Podés publicar correcciones en la misma pista cerrada durante la prueba: lo que cuenta es que las personas sigan anotadas.

### Al pedir el acceso a producción

En Play Console, **Panel**, **Solicitar acceso a producción**. Google pregunta cómo encontraste a los testers, cómo fue la prueba, qué comentarios recibiste y qué cambiaste. Usá las respuestas de las cuatro preguntas y los mensajes de «Avisanos».
