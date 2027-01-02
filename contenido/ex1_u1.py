"""Excel y planillas, Principiante. Unidad 1: Tu primera planilla.

Las fórmulas van como en una planilla en castellano de la Argentina: funciones en castellano, punto y coma entre
los argumentos y coma para los decimales. Cada fórmula de una tarjeta o un ejercicio la comprueba planilla.js, el
mismo código que la calcula en la app: xl para lo que afirma una tarjeta, ask para la celda que se pregunta y, en los
ejercicios de escribir una fórmula, no con los errores típicos que no tienen que pasar.
"""
from autor import *

UNIT = 'Tu primera planilla'

PRECIOS = [['Producto', 'Precio'], ['Yerba', 3200], ['Azúcar', 1100], ['Fideos', 1450]]

L1 = L('ex1-01', 'La planilla por dentro',
  'Conocés las partes de una planilla: filas, columnas, celdas y la dirección de cada celda, como B3. Y escribís tu primera fórmula.',
  ['Filas, columnas y celdas', 'La dirección de cada celda', 'La barra de fórmulas', 'Hojas y libros'],
  [
  C('Filas, columnas y celdas',
    'Una **planilla** es una tabla muy grande. Las **columnas** van de arriba abajo y se nombran con letras: A, B, C... Las **filas** van de izquierda a derecha y se numeran: 1, 2, 3...\n\n'
    'Donde se cruzan una columna y una fila hay una **celda**, y en cada celda va un dato.\n\n'
    'Excel, Google Sheets y LibreOffice Calc funcionan igual, así que lo que aprendas acá te sirve en cualquiera de los tres.',
    grid=PRECIOS[:3]),
  CH('En una planilla, ¿cómo se nombran las columnas?',
     ['Con letras: A, B, C...', 'Con números: 1, 2, 3...', 'Con el nombre del dato que guardan.', 'No tienen nombre.'], 0,
     'Las columnas llevan letras y las filas, números. Así cada celda tiene una dirección que no se repite.',
     '¿Qué ves arriba de la tabla, encima de cada columna?', 'Filas y columnas'),
  CL('Clasificá cada nombre: ¿es de una fila o de una columna?', ['Fila', 'Columna'],
     [('7', 0), ('D', 1), ('15', 0), ('AB', 1), ('B', 1)],
     'Las filas se numeran y las columnas llevan letras. Después de la Z siguen AA, AB, AC...',
     '¿Es una letra o un número?', 'Filas y columnas'),

  C('La dirección de una celda',
    'Cada celda se nombra con la **letra de su columna** y el **número de su fila**, en ese orden y todo junto: la celda de la columna B y la fila 3 es **B3**.\n\n'
    'Esa dirección se llama **referencia**, y es la clave de todo lo que sigue: las fórmulas usan referencias para encontrar los datos.\n\n'
    'En esta planilla, el precio de la yerba está en **B2**. Tocá las celdas para ver la dirección de cada una.',
    grid=PRECIOS, sel='B2'),
  TY('Mirá la planilla. ¿En qué celda está el precio del azúcar?', ['B3'],
     'El azúcar está en la fila 3 y los precios en la columna B: la celda es B3.',
     'Primero la letra de la columna, después el número de la fila.', 'Referencias', grid=PRECIOS),
  CH('¿Qué dato hay en la celda A4?', ['Fideos', 'Azúcar', '1.450', 'Nada, está vacía.'], 0,
     'A4 es la columna A y la fila 4: ahí dice Fideos. El 1.450 está al lado, en B4.',
     'Buscá la columna A y bajá hasta la fila 4.', 'Referencias', grid=PRECIOS, xl=[('=A4', 'Fideos')]),

  C('Una fórmula muestra un resultado',
    'La **barra de fórmulas**, arriba de la tabla, muestra lo que hay adentro de la celda que elegiste. Si es un dato, muestra el dato.\n\n'
    'Si es una **fórmula**, la barra muestra la fórmula y la celda muestra el resultado. Una fórmula empieza con el signo **=**: en esta planilla, B4 tiene `=B2+B3` y muestra la suma de los dos precios.\n\n'
    'Si cambia un precio, el total se calcula de nuevo solo.',
    grid=[['Producto', 'Precio'], ['Yerba', 3200], ['Azúcar', 1100], ['Total', '=B2+B3']], sel='B4', xl=[('=B4', '4.300')]),
  CH('En la planilla, B4 muestra 4.300. ¿Qué hay escrito adentro de B4?',
     ['La fórmula =B2+B3, que calcula 4.300.', 'El número 4.300, escrito a mano.', 'La palabra Total.', 'Nada: es una celda vacía.'], 0,
     'La barra de fórmulas muestra =B2+B3: la celda guarda la fórmula y muestra su resultado.',
     'Tocá B4 y mirá la barra de fórmulas.', 'La barra de fórmulas',
     grid=[['Producto', 'Precio'], ['Yerba', 3200], ['Azúcar', 1100], ['Total', '=B2+B3']], sel='B4', xl=[('=B4', '4.300')]),
  FX('Escribí en C2 una fórmula que muestre el mismo precio que B2.',
     [['Producto', 'Precio', 'Copia'], ['Yerba', 3200]], 'C2', '=B2',
     'Una fórmula con una referencia muestra lo que hay en esa celda. Si cambia B2, C2 cambia sola.',
     'Después del =, escribí la dirección de la celda del precio. También podés tocar la celda.', 'Primera fórmula',
     no=[('=3200', 'noref'), ('=A2', 'value'), ('B2', 'syntax')]),

  C('Hojas y libros',
    'Un archivo de Excel se llama **libro**, y adentro puede tener varias **hojas**, con sus pestañas abajo: por ejemplo, una hoja por mes.\n\n'
    'Cada hoja es una planilla completa, con sus propias celdas A1, B2, C3... En Google Sheets pasa lo mismo: el archivo tiene varias hojas.\n\n'
    '> **Tip:** poné un nombre claro a cada hoja, como Enero o Gastos, en vez de dejar Hoja1.'),
  MA('Uní cada palabra con lo que es.',
     [['Libro', 'El archivo completo'], ['Hoja', 'Una de las pestañas del archivo'], ['Celda', 'El cruce de una fila y una columna']],
     'El libro es el archivo; adentro tiene hojas, y cada hoja está hecha de celdas.',
     'Empezá por la más grande: el archivo.', 'Hojas y libros'),
  CH('En un libro con las hojas Enero y Febrero, ¿cuántas celdas B2 hay?',
     ['Dos: una en cada hoja.', 'Una sola, compartida por las dos hojas.', 'Ninguna.', 'Depende de cuántos datos tenga.'], 0,
     'Cada hoja es una planilla completa, con todas sus celdas. B2 de Enero y B2 de Febrero son celdas distintas.',
     'Cada hoja tiene sus propias celdas.', 'Hojas y libros'),
  ],
  [
  CH('¿Cuál es la dirección de la celda de la columna D y la fila 7?', ['D7', '7D', 'D:7', 'G4'], 0,
     'Primero va la letra de la columna y después el número de la fila, todo junto: D7.',
     'Letra y número, en ese orden.', 'Referencias'),
  TY('Mirá la planilla. ¿En qué celda está la palabra Fideos?', ['A4'],
     'Fideos está en la columna A y en la fila 4: A4.',
     'Buscá la columna y después la fila.', 'Referencias', grid=PRECIOS),
  CL('Clasificá cada referencia: ¿está bien escrita o no?', ['Bien escrita', 'Mal escrita'],
     [('C5', 0), ('5C', 1), ('AA12', 0), ('B 3', 1), ('Z1', 0)],
     'Una referencia es la letra de la columna pegada al número de la fila, sin espacios: C5, AA12 o Z1.',
     'Primero letras, después números, todo junto.', 'Referencias'),
  TF('Si una celda tiene la fórmula =B2, la barra de fórmulas muestra =B2 y la celda muestra lo que hay en B2.', True,
     'La barra muestra lo que está escrito, la fórmula; la celda muestra su resultado, que acá es el dato de B2.',
     'Pensá qué muestra cada lugar: la barra y la celda.', 'La barra de fórmulas'),
  FX('Escribí en C3 una fórmula que muestre el precio del azúcar.',
     [['Producto', 'Precio', 'Copia'], ['Yerba', 3200], ['Azúcar', 1100]], 'C3', '=B3',
     'El precio del azúcar está en B3, así que la fórmula es =B3. Si el precio cambia, C3 lo sigue.',
     'Buscá en qué celda está el precio del azúcar y escribila después del =.', 'Primera fórmula',
     no=[('=1100', 'noref'), ('=B2', 'value')]),
  CH('¿Qué muestra la barra de fórmulas cuando elegís una celda con la fórmula =B2+B3?',
     ['La fórmula: =B2+B3.', 'El resultado de la suma.', 'Solo la dirección de la celda.', 'Nada.'], 0,
     'La barra muestra lo que la celda tiene escrito. El resultado se ve en la celda.',
     'La barra muestra lo que está escrito adentro.', 'La barra de fórmulas'),
  MA('Uní cada parte de la pantalla con lo que muestra.',
     [['La barra de fórmulas', 'Lo que está escrito en la celda'], ['La celda con una fórmula', 'El resultado de la cuenta'], ['La pestaña de abajo', 'El nombre de la hoja']],
     'La barra muestra la fórmula, la celda el resultado y las pestañas, las hojas del libro.',
     'Empezá por la barra de fórmulas.', 'La pantalla'),
  CH('¿Para qué sirve ponerle un nombre como Gastos a una hoja?',
     ['Para encontrar rápido cada cosa en el libro.', 'Para que las fórmulas calculen más rápido.', 'Para que no se pueda borrar.', 'Para que tenga más celdas.'], 0,
     'El nombre no cambia las cuentas: sirve para ordenarte, sobre todo cuando el libro tiene muchas hojas.',
     'Pensá en un libro con diez hojas llamadas Hoja1, Hoja2...', 'Hojas y libros'),
  ])

L2 = L('ex1-02', 'Cargar datos',
  'Escribís números, textos y fechas, y ves cómo los reconoce la planilla: los números a la derecha y los textos a la izquierda.',
  ['Números y textos', 'Decimales con coma', 'Fechas', 'Una fila por registro'],
  [
  C('Números y textos',
    'Cuando escribís en una celda, la planilla decide qué es. Si es un **número**, lo alinea a la **derecha**; si es **texto**, a la **izquierda**.\n\n'
    'Importa porque con los números se puede calcular y con los textos no. Si un número queda a la izquierda, seguro la planilla lo tomó como texto: por ejemplo, si escribiste `1100 pesos`.',
    grid=[['Producto', 'Precio'], ['Yerba', 3200], ['Azúcar', '1100 pesos']]),
  CL('Clasificá lo que se escribe en cada celda: ¿la planilla lo toma como número o como texto?', ['Número', 'Texto'],
     [('3200', 0), ('Yerba', 1), ('12,5', 0), ('1100 pesos', 1), ('Cantidad', 1)],
     'Con solo cifras, y la coma para los decimales, es un número. Si tiene letras, como 1100 pesos, es texto.',
     '¿Tiene letras?', 'Números y textos'),
  CH('En una columna de precios, uno queda pegado a la izquierda y los demás a la derecha. ¿Qué pasa con ese precio?',
     ['La planilla lo tomó como texto y no lo va a sumar.', 'Es un precio más alto que los demás.', 'Está bien: solo cambia cómo se ve.', 'Es una fórmula.'], 0,
     'Los números se alinean a la derecha. Si uno queda a la izquierda es texto, y las cuentas lo dejan afuera.',
     '¿Qué se alinea a la izquierda?', 'Números y textos'),

  C('Decimales con coma',
    'En una planilla en castellano de la Argentina, los decimales se escriben con **coma**: `12,5`. El punto separa los miles: `1.200` es mil doscientos.\n\n'
    'Si tu Excel o tu Google Sheets están configurados para otro país, puede ser al revés: `12.5` y `1,200`. Si los números no se comportan como esperás, revisá la configuración regional del archivo.\n\n'
    'Los signos `$` y `%` se agregan con el **formato**, que vas a ver más adelante: no hace falta escribirlos en cada celda.'),
  CH('En una planilla en castellano de la Argentina, ¿cómo escribís doce y medio?', ['12,5', '12.5', '12 1/2', '12,5 pesos'], 0,
     'En la Argentina los decimales van con coma: 12,5. Con letras, como 12,5 pesos, sería texto.',
     'Los decimales van con coma.', 'Decimales'),
  FX('Escribí en B4 una fórmula que sume los kilos de papa y de cebolla: el signo =, la primera celda, el signo + y la segunda.',
     [['Producto', 'Kilos'], ['Papa', 2.5], ['Cebolla', 1.5], ['Total']], 'B4', '=B2+B3',
     'Con =B2+B3 la planilla suma 2,5 y 1,5, y muestra 4. Los decimales con coma se suman como cualquier número.',
     'Tocá la celda de la papa, el signo + y la celda de la cebolla.', 'Decimales',
     ok=['=B3+B2'], no=[('=4', 'noref'), ('=B2+B2', 'value'), ('=A2+A3', 'value')]),

  C('Fechas',
    'Una **fecha** también es un dato especial: si escribís `15/03/2027`, la planilla la reconoce, la alinea a la derecha y la puede usar en cuentas. Por ejemplo, restar dos fechas da los días que hay entre ellas.\n\n'
    'En la Argentina se escribe día, mes y año. Una planilla configurada para Estados Unidos espera mes, día y año, y leería `03/04/2027` como el 4 de marzo.',
    grid=[['Fecha', 'Gasto'], [{'d': '2027-03-15'}, 2500], [{'d': '2027-03-16'}, 1800]]),
  CH('En una planilla de la Argentina escribís 05/04/2027. ¿Qué fecha es?',
     ['El 5 de abril de 2027.', 'El 4 de mayo de 2027.', 'Un texto, no una fecha.', 'Un número con decimales.'], 0,
     'Acá las fechas van con el día primero: 05/04/2027 es el 5 de abril.',
     'Primero el día, después el mes.', 'Fechas'),
  FX('Escribí en B4 una fórmula que reste la fecha de salida a la fecha de vuelta: así sabés cuántos días dura el viaje.',
     [[None, 'Fecha'], ['Salida', {'d': '2027-01-10'}], ['Vuelta', {'d': '2027-01-24'}], ['Días']], 'B4', '=B3-B2',
     'Las fechas se pueden restar: del 10 al 24 de enero hay 14 días. Si tu planilla muestra una fecha rara en vez de 14, cambiá el formato de la celda a Número.',
     'La fecha más grande va primero: la vuelta menos la salida.', 'Fechas',
     no=[('=14', 'noref'), ('=B2-B3', 'value')]),

  C('Una fila por registro',
    'Para cambiar un dato, elegí la celda y escribí encima, o corregilo en la barra de fórmulas. Para borrarlo, elegí la celda y apretá la tecla Suprimir.\n\n'
    'Una planilla bien armada guarda **un registro por fila** y **un tipo de dato por columna**: cada fila es un gasto, un producto o una persona, y cada columna es una característica, como la fecha o el monto.\n\n'
    'La primera fila lleva los **títulos** de las columnas.',
    grid=[['Fecha', 'Rubro', 'Monto'], [{'d': '2027-03-01'}, 'Alquiler', 250000], [{'d': '2027-03-02'}, 'Supermercado', 38000]]),
  CH('¿Cuál de estas planillas está mejor armada?',
     ['Una fila por gasto, con columnas Fecha, Rubro y Monto.', 'Todos los gastos del mes escritos en una sola celda.', 'Una columna por gasto y los títulos en la última fila.', 'Cada monto en una hoja distinta.'], 0,
     'Un registro por fila y un dato por columna, con títulos arriba: así después se puede sumar, ordenar y filtrar.',
     'Buscá la que tiene un gasto por fila.', 'Una fila por registro'),
  CL('Clasificá cada cosa: ¿va como título de columna o como dato de una fila?', ['Título', 'Dato'],
     [('Fecha', 0), ('15/03/2027', 1), ('Monto', 0), ('2500', 1), ('Supermercado', 1)],
     'Los títulos dicen qué guarda cada columna: Fecha, Monto. Los datos son los valores de cada registro.',
     '¿Describe una columna o es un valor?', 'Una fila por registro'),
  ],
  [
  CH('¿Cómo alinea la planilla un número, si no le cambiás nada?', ['A la derecha.', 'A la izquierda.', 'Al centro.', 'Depende del número.'], 0,
     'Los números van a la derecha y los textos a la izquierda. Es una forma rápida de ver qué tomó como número.',
     'Los textos van del otro lado.', 'Números y textos'),
  CL('Clasificá cada dato como lo toma una planilla en castellano de la Argentina.', ['Número', 'Texto', 'Fecha'],
     [('1.500', 0), ('Alquiler', 1), ('20/12/2027', 2), ('3,75', 0), ('Pedido 45', 1)],
     '1.500 y 3,75 son números, 20/12/2027 es una fecha y lo que tiene letras es texto.',
     'Las fechas llevan barras entre el día, el mes y el año.', 'Números y textos'),
  FX('Escribí en B4 una fórmula que sume los litros de B2 y B3.',
     [['Producto', 'Litros'], ['Leche', 1.5], ['Jugo', 2.25], ['Total']], 'B4', '=B2+B3',
     'Con =B2+B3 la planilla suma 1,5 y 2,25, y muestra 3,75.',
     'El signo =, la primera celda, el + y la segunda celda.', 'Decimales',
     ok=['=B3+B2'], no=[('=3,75', 'noref'), ('=B2+B2', 'value')]),
  TF('En una planilla de la Argentina, 1.200 es mil doscientos.', True,
     'El punto separa los miles y la coma, los decimales: 1.200 es mil doscientos y 1,2 es uno coma dos.',
     'Acá el punto separa los miles.', 'Decimales'),
  CH('Escribiste 1100 pesos en una celda. ¿Qué pasa si la querés sumar?',
     ['No suma: la planilla lo tomó como texto.', 'Suma 1100 sin problema.', 'Suma 1100 y agrega la palabra pesos.', 'Da un número negativo.'], 0,
     'Con letras es texto, y el texto no se suma. Escribí solo 1100 y, si querés el signo $, dale formato de moneda.',
     '¿Tiene letras?', 'Números y textos'),
  FX('¿Cuántas noches dura la estadía? Escribí en B4 una fórmula que reste la fecha de llegada a la fecha de salida.',
     [[None, 'Fecha'], ['Llegada', {'d': '2027-02-03'}], ['Salida', {'d': '2027-02-08'}], ['Noches']], 'B4', '=B3-B2',
     'Del 3 al 8 de febrero hay 5 noches: =B3-B2 resta las dos fechas.',
     'La fecha más grande menos la más chica.', 'Fechas',
     no=[('=5', 'noref'), ('=B2-B3', 'value')]),
  MA('Uní cada forma de escribir con lo que es, en una planilla de la Argentina.',
     [['12,5', 'Doce y medio'], ['1.250', 'Mil doscientos cincuenta'], ['05/04/2027', 'El 5 de abril de 2027']],
     'La coma marca los decimales, el punto los miles y las fechas van con el día primero.',
     'Empezá por la fecha.', 'Decimales'),
  CH('En una planilla de gastos, ¿qué conviene poner en la primera fila?', ['Los títulos de cada columna.', 'El gasto más grande.', 'El total del mes.', 'Nada: se deja vacía.'], 0,
     'Los títulos arriba dicen qué es cada columna, y muchas herramientas, como ordenar y filtrar, los usan.',
     'Pensá en cómo se lee la tabla.', 'Una fila por registro'),
  ])

L3 = L('ex1-03', 'Tu primera fórmula',
  'Escribís fórmulas que calculan solas: empiezan con =, usan los signos + - * / y siguen el orden de las cuentas de la escuela.',
  ['Toda fórmula empieza con =', 'Los signos de las cuentas', 'Primero multiplicar y dividir', 'Los paréntesis cambian el orden'],
  [
  C('Toda fórmula empieza con =',
    'Una **fórmula** es una cuenta que la planilla hace por vos. Siempre empieza con el signo **=**: si escribís `=2+3`, la celda muestra 5.\n\n'
    'Sin el =, la planilla lo toma como texto y muestra 2+3 tal cual.\n\n'
    'En las prácticas de este curso el = ya viene escrito: vos seguís desde ahí.',
    grid=[['Cuenta', 'Resultado'], ['2+3', '=2+3']], sel='B2', xl=[('=B2', '5')]),
  CH('Escribís 2+3 en una celda, sin el signo =. ¿Qué muestra?', ['2+3, como texto.', '5', 'Un error.', 'La celda queda vacía.'], 0,
     'Sin el = no es una fórmula: la planilla guarda el texto 2+3 y lo muestra tal cual.',
     '¿Con qué signo empieza toda fórmula?', 'El signo ='),
  FX('Escribí en B2 una fórmula que calcule 150 más 75.',
     [['Cuenta', 'Resultado'], ['150 más 75']], 'B2', '=150+75',
     'La fórmula =150+75 muestra 225. Más adelante vas a poner los números en celdas y usar sus referencias.',
     'Seguí después del =: el primer número, el signo + y el segundo.', 'El signo =',
     noref=True, must=[(r'\+', 'Usá el signo + para sumar.')], ok=['=75+150'], no=[('=150-75', 'value'), ('=225', 'must'), ('150+75', 'syntax')]),

  C('Los signos de las cuentas',
    'En una fórmula se usan estos signos:\n\n'
    '- `+` para sumar y `-` para restar;\n'
    '- `*`, el asterisco, para multiplicar;\n'
    '- `/`, la barra, para dividir;\n'
    '- `^` para elevar a una potencia: `=2^3` da 8.\n\n'
    'La x no sirve para multiplicar: `=3x4` da error. Se escribe `=3*4`.',
    xl=[('=2^3', '8')]),
  MA('Uní cada signo con la cuenta que hace.', [['*', 'Multiplicar'], ['/', 'Dividir'], ['^', 'Elevar a una potencia']],
     'El asterisco multiplica, la barra divide y el ^ eleva a una potencia.',
     'La barra es la de las fracciones.', 'Los signos'),
  FX('Escribí en B2 una fórmula que multiplique 12 por 450.',
     [['Cuenta', 'Resultado'], ['12 por 450']], 'B2', '=12*450',
     'Para multiplicar se usa el asterisco: `=12*450` da 5.400.',
     'El signo de multiplicar es el asterisco.', 'Los signos',
     noref=True, must=[(r'\*', 'Para multiplicar se usa el asterisco: *.')], ok=['=450*12'], no=[('=12x450', 'syntax'), ('=5400', 'must'), ('=12+450', 'value')]),

  C('Primero multiplicar y dividir',
    'La planilla sigue el mismo orden que las cuentas de la escuela: primero las potencias, después las multiplicaciones y divisiones, y al final las sumas y restas.\n\n'
    'Por eso `=2+3*4` da 14 y no 20: primero hace `3*4`, que da 12, y después le suma 2.\n\n'
    'Cuando dos signos tienen la misma prioridad, como `*` y `/`, va de izquierda a derecha.',
    grid=[['Fórmula', 'Resultado'], ['2+3*4', '=2+3*4']], sel='B2', xl=[('=2+3*4', '14')]),
  NU('Mirá la fórmula de A2 en la barra. ¿Qué número muestra la celda?', 8,
     'Primero la multiplicación: `6*2` da 12. Después la resta: `20-12` da 8.',
     'Resolvé primero la multiplicación.', 'El orden de las cuentas', grid=[['Resultado'], ['=20-6*2']], ask='A2'),
  CH('¿Cuánto da `=10+10/2`?', ['15', '10', '20', '5'], 0,
     'Primero la división: `10/2` da 5. Después la suma: `10+5` da 15.',
     'La división va antes que la suma.', 'El orden de las cuentas', xl=[('=10+10/2', '15')]),

  C('Los paréntesis cambian el orden',
    'Si necesitás que una suma se haga antes que una multiplicación, usá **paréntesis**: lo que está adentro se calcula primero.\n\n'
    '`=(2+3)*4` da 20, porque primero suma 2+3 y después multiplica por 4.\n\n'
    'Cada paréntesis que abrís se tiene que cerrar. Si falta uno, la planilla te avisa y no acepta la fórmula como está.',
    xl=[('=(2+3)*4', '20')]),
  FX('Un producto cuesta 800 y otro 1.200. Escribí en B2 una fórmula que sume los dos precios y multiplique el total por 3.',
     [['Cuenta', 'Resultado'], ['(800 + 1.200) por 3']], 'B2', '=(800+1200)*3',
     'Con paréntesis la suma va primero: `(800+1200)` da 2.000 y por 3 da 6.000. Sin paréntesis daría 4.400.',
     'Poné la suma entre paréntesis y después multiplicá.', 'Paréntesis',
     noref=True, must=[(r'\(', 'Usá paréntesis para que la suma se haga primero.')], ok=['=3*(800+1200)', '=(1200+800)*3'],
     no=[('=800+1200*3', 'value'), ('=6000', 'must'), ('=(800+1200*3', 'syntax')]),
  FI('Completá la fórmula para que primero reste y después divida. Tiene que dar 5.', ['(', ')'], ['*', '^'],
     'Con `=(20-10)/2` la resta va primero: 20-10 da 10, y 10/2 da 5. Sin paréntesis daría 15.',
     'El paréntesis que abre va antes del 20.', 'Paréntesis', code='=___20-10___/2', xlfill='5'),
  ],
  [
  TF('La fórmula `=3x4` multiplica 3 por 4.', False,
     'Para multiplicar se usa el asterisco: `=3*4`. Con la x la planilla no entiende la fórmula.',
     'Revisá cuál es el signo de multiplicar.', 'Los signos'),
  FX('Escribí en B2 una fórmula que divida 900 entre 4.',
     [['Cuenta', 'Resultado'], ['900 dividido 4']], 'B2', '=900/4',
     'Para dividir se usa la barra: =900/4 da 225.',
     'El signo de dividir es la barra.', 'Los signos',
     noref=True, must=[('/', 'Para dividir se usa la barra: /.')], no=[('=900*4', 'value'), ('=225', 'must'), ('=4/900', 'value')]),
  CH('¿Cuánto da `=(10+10)/2`?', ['10', '15', '20', '5'], 0,
     'Los paréntesis van primero: `10+10` da 20, y `20/2` da 10.',
     'Primero lo que está entre paréntesis.', 'Paréntesis', xl=[('=(10+10)/2', '10')]),
  NU('Mirá la fórmula de A2 en la barra. ¿Cuánto muestra la celda?', 18,
     'Primero la potencia: `3^2` da 9. Después la multiplicación: `2*9` da 18.',
     'La potencia va antes que todo lo demás.', 'El orden de las cuentas', grid=[['Resultado'], ['=2*3^2']], ask='A2'),
  CH('¿Cuál de estas fórmulas da 20?', ['`=(2+3)*4`', '`=2+3*4`', '`=2*3+4`', '`=2+3+4`'], 0,
     'Solo con paréntesis la suma va primero: `(2+3)*4` da 20. Las otras dan 14, 10 y 9.',
     'Buscá la que suma antes de multiplicar.', 'Paréntesis', xlpick='20'),
  OR('Ordená los pasos que sigue la planilla para calcular `=2+3*4^2`.',
     ['Calcula la potencia: 4 a la 2 da 16.', 'Multiplica: 3 por 16 da 48.', 'Suma: 2 más 48 da 50.'],
     'Primero la potencia, después la multiplicación y al final la suma: el resultado es 50.',
     '¿Qué va antes que la multiplicación?', 'El orden de las cuentas', xl=[('=2+3*4^2', '50')]),
  CH('A la fórmula `=(5+3*2` le falta algo. ¿Qué pasa cuando la querés aceptar?',
     ['La planilla avisa que falta cerrar un paréntesis.', 'Muestra 16.', 'Muestra 11.', 'La guarda como texto.'], 0,
     'Cada paréntesis que se abre se tiene que cerrar. Excel incluso te ofrece agregarlo.',
     'Contá los paréntesis que abren y los que cierran.', 'Paréntesis'),
  FX('Escribí en B2 una fórmula que reste 250 a 1.000 y multiplique el resultado por 2.',
     [['Cuenta', 'Resultado'], ['(1.000 - 250) por 2']], 'B2', '=(1000-250)*2',
     'Con paréntesis la resta va primero: 1000-250 da 750, y por 2 da 1.500.',
     'La resta entre paréntesis, después `*2`.', 'Paréntesis',
     noref=True, must=[(r'\(', 'Usá paréntesis para que la resta se haga primero.')], ok=['=2*(1000-250)'], no=[('=1000-250*2', 'value'), ('=1500', 'must')]),
  ])

LESSONS = [L1, L2, L3]
