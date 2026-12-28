# Plan de las 144 lecciones

Cada lección: 4 tarjetas y 8 ejercicios (tarjeta, ejercicio, ejercicio, cuatro veces) y 8 ejercicios alternativos
para cuando se repite. Cada unidad es un archivo de `contenido/` con 3 lecciones. Marcar con [x] lo que ya pasa
`python3 contenido/construir.py --borrador`.

Tipos de ejercicio: `CH` elegir, `TF` verdadero o falso, `FI` completar, `OR` ordenar, `MA` unir con flechas,
`CO` escribir y ejecutar código (Python), `TY` escribir la respuesta, `LI` escuchar y elegir (inglés),
`DI` completar un diálogo (inglés), `NU` escribir un número (finanzas), `CL` clasificar.
Mínimos por lección: Python, 2 `CO` entre los 8 ejercicios y 2 entre los alternativos; inglés, 1 `LI` y 1 `DI`
o `TY`; finanzas, 1 `NU` y como mucho 1 `TF`.

## Python desde cero

### Principiante (py1, escrito; sumar `CO`)
- [x] py1_u1 a py1_u4: sumar ejercicios de escribir código.

### Intermedio (py2)
- [x] py2_u1 Funciones
  - py2-01 Tus propias funciones: definir con def; llamar a una función; parámetros; para qué sirven
  - py2-02 Devolver un resultado: return; return o print; usar lo que devuelve; None
  - py2-03 Parámetros y alcance: varios parámetros; valores por defecto; argumentos por nombre; variables locales
- [x] py2_u2 Más listas
  - py2-04 Cambiar una lista: cambiar un elemento; insert, remove y pop; in; listas vacías
  - py2-05 Recorrer y calcular: sum, max y min; acumular en un bucle; contar los que cumplen algo; sort y sorted
  - py2-06 Rebanadas: índices negativos; rebanar con [a:b]; el paso y [::-1]; rebanar texto
- [x] py2_u3 Texto a fondo
  - py2-07 Métodos de texto: upper, lower y capitalize; strip; replace; startswith, find y count
  - py2-08 Partir y unir texto: split; join; recorrer las palabras; contar palabras
  - py2-09 Mostrar números prolijos: round; decimales en f-strings; separador de miles; ancho y alineación
- [x] py2_u4 Diccionarios y tuplas
  - py2-10 Diccionarios: claves y valores; leer con [] y get; agregar y cambiar; in
  - py2-11 Recorrer un diccionario: for sobre las claves; items(); contar con un diccionario; del
  - py2-12 Tuplas y conjuntos: tuplas; desarmar en variables; conjuntos; quitar repetidos

### Avanzado (py3)
- [x] py3_u1 Errores
  - py3-01 Leer un error: el mensaje de error; los errores más comunes; la línea del error; errores de lógica
  - py3-02 try y except: atrapar un error; except con el tipo; varios except; else y finally
  - py3-03 Validar datos: pedir hasta que sea válido; while True y break; raise; mensajes claros
- [x] py3_u2 Módulos
  - py3-04 Importar módulos: import; from ... import; el módulo math; redondear para arriba y para abajo
  - py3-05 El azar: random.randint; choice y shuffle; seed para repetir; simular un dado
  - py3-06 Fechas: date; restar fechas; timedelta; el día de la semana
- [x] py3_u3 Archivos
  - py3-07 Escribir un archivo: open y write; with; modo w y modo a; saltos de línea
  - py3-08 Leer un archivo: read; recorrer las líneas; strip al leer; archivos que no existen
  - py3-09 Datos en CSV: el formato CSV; split por comas; sumar una columna; el módulo csv
- [x] py3_u4 Clases y objetos
  - py3-10 Tu primera clase: class; __init__ y self; atributos; crear objetos
  - py3-11 Métodos: métodos; métodos que cambian el objeto; __str__; métodos con parámetros
  - py3-12 Objetos en equipo: listas de objetos; buscar un objeto; un objeto con una lista adentro; sumar entre objetos

### Experto (py4)
- [x] py4_u1 Escribir mejor
  - py4-01 Comprensiones: listas por comprensión; con if; diccionarios por comprensión; cuándo no usarlas
  - py4-02 Funciones como valores: pasar una función; lambda; sorted y max con key; map y filter
  - py4-03 Herencia: una clase hija; super(); reemplazar un método; isinstance
- [x] py4_u2 Pruebas
  - py4-04 assert: assert; probar una función; casos borde; pruebas que fallan
  - py4-05 Pensar en los casos: listas vacías; valores límite; textos raros; una prueba por caso
  - py4-06 Depurar: imprimir para ver; leer el error de abajo para arriba; errores de una posición; mutar sin querer
- [x] py4_u3 Algoritmos
  - py4-07 Buscar: búsqueda lineal; devolver la posición; búsqueda binaria; cuánto tarda
  - py4-08 Ordenar: sort con key; reverse; ordenar por varios criterios; ordenamiento por selección
  - py4-09 Recursión: una función que se llama a sí misma; el caso base; factorial; sumar una lista
- [x] py4_u4 Programas completos
  - py4-10 Expresiones regulares: re.search; dígitos y repeticiones; findall; validar un dato
  - py4-11 Organizar un programa: main; if __name__; constantes; nombres claros
  - py4-12 Proyecto final: un programa con todo; leer datos; calcular; cómo seguir aprendiendo

## Inglés para viajar

### Principiante (en1, escrito; sumar `LI`, `DI`, `TY`)
- [x] en1_u1 a en1_u4: sumar escucha, diálogos y frases para escribir.

### Intermedio (en2)
- [x] en2_u1 Planear el viaje
  - en2-01 Días, meses y fechas: los días; los meses; números ordinales; on, in y at
  - en2-02 Reservar: I'd like to book; noches y personas; deletrear tu nombre; confirmar la reserva
  - en2-03 Planes: going to; will para decidir; el presente continuo para lo arreglado; preguntar por planes
- [x] en2_u2 En camino
  - en2-04 Anuncios del aeropuerto: boarding y gate; delayed y cancelled; final call; las pantallas
  - en2-05 Vuelos y valijas con problemas: perdí la conexión; la valija no llegó; describir tu valija; el formulario
  - en2-06 Alquilar un auto: la licencia y el seguro; la estación de servicio; estacionar; las señales
- [x] en2_u3 Contar lo que pasó
  - en2-07 El pasado de los verbos regulares: -ed; was y were; preguntas con did; negaciones con didn't
  - en2-08 Verbos irregulares de viaje: went, took y saw; ate, bought y flew; got lost; preguntas con did
  - en2-09 Contar tu día: first, then y finally; ago y last; conectar con because y so; un relato corto
- [x] en2_u4 Charlas y tiempo libre
  - en2-10 Charlar con desconocidos: de dónde sos; primera vez; preguntas para seguir; despedirse bien
  - en2-11 El clima y la ropa: el clima; Fahrenheit y Celsius; qué ropa llevar; el pronóstico
  - en2-12 Visitas y entradas: horarios; comprar entradas; descuentos; tours y guías

### Avanzado (en3)
- [x] en3_u1 Comparar y elegir
  - en3-01 Comparar: -er y more; than; the best y the most; as ... as
  - en3-02 Pedir y dar recomendaciones: What do you recommend; should; Could you suggest; responder
  - en3-03 La comida con detalle: alergias; vegetariano y sin TACC; cómo está hecho; dividir la cuenta
- [x] en3_u2 Quejas y soluciones
  - en3-04 Quejarse con cortesía: I'm afraid; there seems to be; could y would; pedir una solución
  - en3-05 Cambios y devoluciones: refund y exchange; el ticket; no me queda; la garantía
  - en3-06 Banco y cambio: el cajero; el tipo de cambio; comisiones; tarjeta rechazada
- [x] en3_u3 Salud y seguridad
  - en3-07 En el médico: síntomas; desde cuándo; el cuerpo; la receta
  - en3-08 En la farmacia: remedios de venta libre; cada cuánto; efectos; preguntar al farmacéutico
  - en3-09 Seguridad: denunciar un robo; describir a alguien; describir un objeto; el consulado
- [x] en3_u4 Experiencias
  - en3-10 Experiencias: Have you ever; been to; never y already; yet
  - en3-11 Describir lugares: adjetivos de lugares; worth visiting; a lot of; recomendar un lugar
  - en3-12 Mensajes y reseñas: mensajes al anfitrión; un mail formal; una reseña; formal o informal

### Experto (en4)
- [x] en4_u1 Entender mejor
  - en4-01 Británico y americano: palabras distintas; la planta baja; la ortografía; la pronunciación
  - en4-02 Frases rápidas: contracciones; gonna y wanna; muletillas; pedir que repitan
  - en4-03 Phrasal verbs de viaje: check in y check out; pick up y drop off; get on y get off; run out of
- [x] en4_u2 Situaciones complejas
  - en4-04 Trabajar o estudiar afuera: visas; una entrevista; tu experiencia; preguntas para hacer
  - en4-05 Alquilar un departamento: depósito y contrato; servicios; el dueño; condiciones con if
  - en4-06 Negociar: pedir un descuento; ofrecer; aceptar o rechazar; cerrar el trato
- [x] en4_u3 Conversaciones
  - en4-07 Opinar: I think; estar de acuerdo; no estar de acuerdo con cortesía; dar razones
  - en4-08 Contar anécdotas: el pasado continuo; when y while; reaccionar; terminar una historia
  - en4-09 Invitar y responder: Would you like; aceptar; decir que no con cortesía; proponer otro día
- [x] en4_u4 Listo para viajar solo
  - en4-10 Llamadas: atender y presentarte; pedir que hablen más fuerte; dejar un mensaje; deletrear y números
  - en4-11 Buenos modales: propinas; hacer fila; temas de charla; pedir perdón y agradecer
  - en4-12 Un viaje completo: repaso del viaje; los errores más comunes; seguir practicando; medir tu nivel gratis

## Finanzas personales

### Principiante (fi1, escrito; sumar `NU` y `CL`, sacar `TF`)
- [x] fi1_u1 a fi1_u4: cambiar verdaderos o falsos por cuentas y clasificaciones.

### Intermedio (fi2)
- [x] fi2_u1 Bancos y pagos
  - fi2-01 Cuentas y billeteras: caja de ahorro; la cuenta sueldo; CBU, CVU y alias; transferencias
  - fi2-02 Medios de pago: efectivo y débito; crédito; QR y transferencias; el resumen
  - fi2-03 Estafas: el engaño por mensaje; las claves y los códigos; señales de alerta; qué hacer si te pasa
- [x] fi2_u2 Tu sueldo
  - fi2-04 Bruto y neto: el recibo de sueldo; los aportes; el aguinaldo; las vacaciones
  - fi2-05 Trabajar por tu cuenta: el monotributo; facturar; separar el dinero; ingresos que varían
  - fi2-06 Impuestos de todos los días: el IVA; impuestos en el precio; ganancias; para qué sirven
- [x] fi2_u3 Crédito con cuidado
  - fi2-07 Préstamos: TNA y TEA; el CFT; la cuota fija; comparar préstamos
  - fi2-08 Tu historial: la Central de Deudores; las situaciones; consultarla gratis; mejorarla
  - fi2-09 Salir de las deudas: listar las deudas; bola de nieve; avalancha; refinanciar
- [x] fi2_u4 Proteger lo que tenés
  - fi2-10 Seguros: la prima; la cobertura; la franquicia; cuándo conviene
  - fi2-11 La salud: obra social y prepaga; el PMO; los costos; los aumentos
  - fi2-12 Grandes compras: contado o cuotas; cuotas e inflación; el costo de tener un auto; comparar ofertas

### Avanzado (fi3)
- [x] fi3_u1 Tasas e inflación
  - fi3-01 Tasas: nominal anual; mensual; efectiva anual; tasa real
  - fi3-02 Plazo fijo: cómo funciona; calcular el interés; UVA; la garantía de los depósitos
  - fi3-03 El tiempo a tu favor: la regla del 72; aportes de cada mes; empezar antes; el costo de esperar
- [x] fi3_u2 Invertir: lo básico
  - fi3-04 Riesgo y rendimiento: qué es el riesgo; el rendimiento; el plazo; no hay ganancia sin riesgo
  - fi3-05 Tu perfil de inversor: conservador, moderado y agresivo; el horizonte; cuánto podés perder; el test de perfil
  - fi3-06 Diversificar: no todo en un lugar; mezclar instrumentos; mezclar plazos; rebalancear
- [x] fi3_u3 Instrumentos
  - fi3-07 Fondos comunes de inversión: cuotapartes; money market; renta fija y variable; rescatar
  - fi3-08 Bonos: qué es un bono; el cupón; el vencimiento; el riesgo de que no paguen
  - fi3-09 Acciones y CEDEARs: ser socio; dividendos; el precio cambia; CEDEARs
- [x] fi3_u4 Invertir con criterio
  - fi3-10 Cómo empezar a invertir: la ALyC; la cuenta comitente; comisiones; empezar de a poco
  - fi3-11 Estafas de inversión: ganancia garantizada; el esquema Ponzi; presión para decidir; verificar en la CNV
  - fi3-12 El dólar y otras monedas: el tipo de cambio; la brecha; el riesgo cambiario; repartir en monedas

### Experto (fi4)
- [x] fi4_u1 Metas grandes
  - fi4-01 Tu patrimonio y tu plan: activos y pasivos; patrimonio neto; metas medibles; un plan a 1, 5 y 10 años
  - fi4-02 La vivienda: alquilar o comprar; el contrato de alquiler; el crédito hipotecario; el anticipo y los gastos
  - fi4-03 Tu carrera: invertir en vos; cuánto vale tu hora; pedir un aumento; cambiar de trabajo
- [x] fi4_u2 El retiro
  - fi4-04 La jubilación: cómo funciona; los años de aportes; la edad; aportar por tu cuenta
  - fi4-05 Ahorrar para el retiro: empezar temprano; cuánto vas a necesitar; la regla del 4 %; dónde ahorrar
  - fi4-06 La familia y el dinero: hablar de plata en pareja; cuentas compartidas; hijos; dejar todo en orden
- [x] fi4_u3 Emprender
  - fi4-07 Los números de un emprendimiento: costos fijos y variables; el precio; el margen; el punto de equilibrio
  - fi4-08 El flujo de fondos: cuándo entra y cuándo sale; el capital de trabajo; cobrar a tiempo; separar las cuentas
  - fi4-09 Crecer en orden: formalizarte; financiarte; reinvertir; cuándo contratar
- [x] fi4_u4 Decidir mejor
  - fi4-10 Los sesgos: el presente pesa más; miedo a perder; seguir a la manada; el anclaje
  - fi4-11 Crisis y recuperación: perder el ingreso; el presupuesto de emergencia; negociar deudas; volver al orden
  - fi4-12 Tu plan completo: repaso; tu plan en una página; revisar cada año; seguir aprendiendo gratis
