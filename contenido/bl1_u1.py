"""Blood desde cero, Principiante. Unidad 1: Primeros pasos.

Blood está en pre-alfa: cada ejemplo y cada respuesta se comprueban con su compilador oficial (bl=...).
El código de los ejemplos con wrap='main' es lo que va dentro de main.
"""
from autor import *

UNIT = 'Primeros pasos'
M = lambda *ls: '\n'.join(ls)
MAIN = 'pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {'

L1 = L('bl1-01', 'Qué es Blood y tu primer programa',
  'Conocés Blood, un lenguaje nuevo en pre-alfa, y leés tu primer programa: el molde de main, write_out y los comentarios.',
  ['Qué es Blood y en qué estado está', 'El molde de un programa', 'Comentarios y líneas', 'Los comandos para probarlo'],
  [
  C('Qué es Blood',
    'Blood es un lenguaje de programación nuevo, de uso general, creado por el equipo de OpenCode y publicado a fines de 2026. Compila a programas nativos y a WebAssembly, y revisa los tipos y el uso de la memoria antes de ejecutar.\n\n'
    'Está en **pre-alfa**: cambia seguido y no promete que el código viejo siga andando hasta la versión 1.0. Este curso usa la versión 0.0.30, y cada ejemplo se comprobó con ese compilador.\n\n'
    '> **Ojo:** en la app leés, completás y predecís, pero Blood no se ejecuta en el teléfono. Para probarlo hace falta una computadora con Linux o Mac; en Windows todavía es experimental.'),
  CH('¿Qué quiere decir que Blood esté en pre-alfa?',
     ['Que cambia seguido y el código de una versión puede dejar de andar en la siguiente.', 'Que ya está terminado y no va a cambiar.', 'Que solo sirve para hacer páginas web.', 'Que se programa en castellano.'], 0,
     'Pre-alfa es una etapa muy temprana: el lenguaje cambia seguido y no promete compatibilidad hasta la versión 1.0.',
     'Pensá en una etapa muy temprana de un proyecto.', 'Qué es Blood'),
  TF('En esta app, los ejemplos de Blood se ejecutan en tu teléfono.', False,
     'La app no ejecuta Blood: leés, completás y predecís. Para ejecutarlo hace falta instalar Blood en una computadora.',
     'Releé el ojo de la tarjeta.', 'Qué es Blood'),

  C('El molde de un programa',
    'Este es un programa completo que escribe un saludo. Leelo de arriba abajo:\n\n'
    '- `namespace hola` le pone nombre a esta parte del código;\n'
    '- `fn main` es la función donde empieza el programa, y `pub` la deja a la vista;\n'
    '- `needs { std.sys.Stdio }` avisa que va a escribir en la pantalla, y `fails { std.sys.IoError }` que escribir puede fallar;\n'
    '- `write_out` escribe el texto, y `\\n` es el salto de línea;\n'
    '- el `?` del final pasa la falla hacia arriba si escribir no sale bien.\n\n'
    'Por ahora tomalo como un molde: lo vas a entender del todo en la última lección.',
    code=M('namespace hola', '', MAIN, r'    std.sys.Stdio.write_out("Hola, mundo\n")?', '}'),
    bl=RUN(out='Hola, mundo')),
  CH('¿Qué muestra este programa?', ['Buen día', 'Hola, mundo', 'write_out', 'Nada: no compila.'], 0,
     'El programa escribe el texto que está entre comillas: `Buen día`. El `\\n` es el salto de línea y no se ve.',
     'Mirá el texto entre comillas.', 'El molde de un programa',
     code=M('namespace hola', '', MAIN, r'    std.sys.Stdio.write_out("Buen día\n")?', '}'),
     bl=RUN()),
  FI('Completá con la función que escribe en la pantalla.', ['write_out'], ['print', 'println'],
     'En Blood se escribe con `std.sys.Stdio.write_out`. `print` y `println` son de otros lenguajes: el compilador no los conoce.',
     'Es la que aparece en el molde.', 'El molde de un programa',
     code=M(MAIN, r'    std.sys.Stdio.___("Hola\n")?', '}'),
     bl=RUN(out='Hola')),

  C('Comentarios y líneas',
    'Un **comentario** es una nota para las personas: el compilador la ignora. En Blood empieza con `//` y sigue hasta el final de la línea.\n\n'
    'Dos diferencias con otros lenguajes:\n\n'
    '- no hace falta punto y coma al final de cada línea;\n'
    '- no hay comentarios de varias líneas con `/*` y `*/`: el compilador los rechaza, así que cada línea lleva su `//`.',
    code=M('namespace hola', '', '// escribe dos líneas', MAIN, r'    std.sys.Stdio.write_out("uno\n")?', r'    std.sys.Stdio.write_out("dos\n")?', '}'),
    bl=RUN(out='uno\ndos')),
  OR('Ordená las líneas para que el programa muestre Hola, mundo.',
     [MAIN, r'    std.sys.Stdio.write_out("Hola, ")?', r'    std.sys.Stdio.write_out("mundo\n")?', '}'],
     'Primero va la línea de `main`, después lo que se escribe en orden y al final la llave que cierra.',
     'La llave que cierra va al final.', 'Comentarios y líneas', code=True,
     bl=RUN(out='Hola, mundo')),
  CH('¿Cuál de estas líneas es un comentario que Blood acepta?', ['`// suma los precios`', '`/* suma los precios */`', '`# suma los precios`', '`<!-- suma los precios -->`'], 0,
     'En Blood los comentarios empiezan con `//`. Los de `/*` no existen y los otros son de otros lenguajes.',
     'Son dos barras.', 'Comentarios y líneas',
     bl=CHECK(tpl=M('pub fn precio() -> u64 {', '    ___', '    100', '}'))),

  C('Los comandos para probarlo',
    'En la computadora, Blood se maneja desde la terminal con el comando `blood`:\n\n'
    '- `blood new hola` crea un proyecto nuevo llamado hola;\n'
    '- `blood run` compila y ejecuta el programa;\n'
    '- `blood check` revisa tipos y errores sin ejecutar nada;\n'
    '- `blood test` corre las pruebas del proyecto.\n\n'
    'La instalación y los pasos actualizados están en la página oficial, blood-lang.org.'),
  MA('Uní cada comando con lo que hace.',
     [['blood new', 'Crea un proyecto nuevo'], ['blood run', 'Compila y ejecuta'], ['blood check', 'Revisa sin ejecutar'], ['blood test', 'Corre las pruebas']],
     '`new` crea, `run` ejecuta, `check` revisa y `test` prueba.',
     'Empezá por el que crea el proyecto.', 'Los comandos'),
  TY('Escribí el comando que crea un proyecto nuevo llamado hola.', ['blood new hola'],
     '`blood new hola` crea la carpeta del proyecto con un programa de ejemplo adentro.',
     'Empieza con la palabra `blood`.', 'Los comandos'),
  ],
  [
  CH('¿Para qué sirve el signo `?` que va al final de `write_out(...)`?', ['Si escribir falla, pasa la falla hacia arriba.', 'Le pregunta algo a la persona que usa el programa.', 'Hace que el texto se muestre dos veces.', 'Marca el final del programa.'], 0,
     'El `?` se ocupa de la falla: si escribir no sale bien, la pasa a quien llamó a la función.',
     'Tiene que ver con `fails`.', 'El molde de un programa'),
  CH('¿Qué muestra este programa, que escribe dos veces?', ['Hola, Ana', 'Ana, Hola', 'Hola,', 'Nada: no compila.'], 0,
     'Cada `write_out` escribe a continuación del anterior: primero `Hola, ` y después `Ana`.',
     'Se escribe en el mismo orden que las líneas.', 'El molde de un programa',
     code=M(MAIN, r'    std.sys.Stdio.write_out("Hola, ")?', r'    std.sys.Stdio.write_out("Ana\n")?', '}'),
     bl=RUN()),
  FI('Completá las palabras que van en la línea de `main`.', ['needs', 'fails'], ['uses', 'errors'],
     '`needs` dice qué usa la función, acá la pantalla, y `fails` cómo puede fallar.',
     'Una dice lo que necesita y la otra cómo falla.', 'El molde de un programa',
     code=M('pub fn main() ___ { std.sys.Stdio } ___ { std.sys.IoError } {', r'    std.sys.Stdio.write_out("Hola\n")?', '}'),
     bl=RUN(out='Hola')),
  TF('Este programa compila, aunque su comentario usa `/*`.', False,
     'Blood no tiene comentarios con `/*`: el compilador lo rechaza y pide escribir cada línea con `//`.',
     'Acordate de la tarjeta de comentarios.', 'Comentarios y líneas',
     code=M(MAIN, '    /* saludo */', r'    std.sys.Stdio.write_out("Hola\n")?', '}'),
     bl=CHECK()),
  OR('Ordená las líneas para que el programa muestre uno, dos y tres, en ese orden.',
     [MAIN, r'    std.sys.Stdio.write_out("uno\n")?', r'    std.sys.Stdio.write_out("dos\n")?', r'    std.sys.Stdio.write_out("tres\n")?', '}'],
     'Las líneas de adentro se ejecutan de arriba abajo: primero `uno`, después `dos` y al final `tres`.',
     'El orden de las líneas es el orden en que se escribe.', 'Comentarios y líneas', code=True,
     bl=RUN(out='uno\ndos\ntres')),
  CL('Clasificá cada línea de adentro de `main`: ¿el compilador la acepta o la rechaza?', ['La acepta', 'La rechaza'],
     [(r'`std.sys.Stdio.write_out("Hola\n")?`', 0), ('`// hola`', 0), ('`/* hola */`', 1), (r'`std.sys.Stdio.write_out("Hola\n")`', 1), ('`print("Hola")`', 1)],
     'Sin el `?`, la falla posible de `write_out` queda sin manejar y el compilador lo rechaza. `/*` y `print` no existen en Blood.',
     'Fijate en el `?` del final.', 'El molde de un programa',
     bl=CHECK(wrap='main')),
  MA('Uní cada parte del programa con lo que hace.',
     [['namespace', 'Le pone nombre a esta parte'], ['fn main', 'Donde empieza el programa'], ['write_out', 'Escribe en la pantalla'], ['//', 'Empieza un comentario']],
     'Son las piezas del molde que viste en la tarjeta.',
     'Empezá por el comentario.', 'El molde de un programa'),
  TY('Escribí el comando que compila y ejecuta el programa del proyecto.', ['blood run'],
     '`blood run` compila el proyecto y lo ejecuta.',
     'En inglés, correr es *run*.', 'Los comandos'),
  ])

L2 = L('bl1-02', 'Valores, variables y tipos',
  'Guardás valores en variables con let, elegís el tipo justo para cada número, hacés cuentas y sabés qué pasa cuando una cuenta no se puede hacer.',
  ['Variables con let', 'Los tipos básicos', 'Cuentas con números', 'Cuentas que cortan el programa'],
  [
  C('Variables con let',
    'Una **variable** guarda un valor con un nombre. Se crea con `let`, el nombre, dos puntos, el tipo y el valor: `let edad: u64 = 30`.\n\n'
    'En Blood, una variable creada con `let` se puede cambiar después: `edad = edad + 1`. Muchos lenguajes piden una palabra extra para eso; Blood no.\n\n'
    'Desde ahora, los ejemplos muestran solo lo que va dentro de `main`. El `$edad` adentro del texto pone el valor: lo ves en la próxima lección.',
    code=M('let edad: u64 = 30', 'edad = edad + 1', r'std.sys.Stdio.write_out("$edad\n")?'),
    bl=RUN(out='31', wrap='main')),
  CH('¿Qué muestra este código?', ['15', '10', '5', '105'], 0,
     '`puntos` empieza en 10 y después se le suma 5: queda en 15.',
     'La segunda línea cambia el valor.', 'Variables con let',
     code=M('let puntos: u64 = 10', 'puntos = puntos + 5', r'std.sys.Stdio.write_out("$puntos\n")?'),
     bl=RUN(wrap='main')),
  FI('Completá con la palabra que crea una variable.', ['let'], ['var', 'mut'],
     'Las variables se crean con `let`. `var` y `mut` son de otros lenguajes.',
     'Es una palabra de tres letras.', 'Variables con let',
     code=M('___ edad: u64 = 30', r'std.sys.Stdio.write_out("$edad\n")?'),
     bl=RUN(out='30', wrap='main')),

  C('Los tipos básicos',
    'Cada valor tiene un **tipo**. Los que más vas a usar:\n\n'
    '- `u64`: un entero que nunca es negativo, como una cantidad;\n'
    '- `i64`: un entero que puede ser negativo, como una temperatura;\n'
    '- `f64`: un número con decimales;\n'
    '- `bool`: verdadero o falso, `true` o `false`;\n'
    '- `str`: un texto.\n\n'
    '> **Ojo:** un número escrito solo, como `5`, no tiene tipo. `let x = 5` no compila: el compilador lo rechaza con `untyped_literal`. Se arregla con `let x: u64 = 5` o con `5u64`.',
    code=M('let precio: u64 = 1500', 'let temperatura: i64 = -3', 'let promedio: f64 = 7.5', 'let listo: bool = true',
           r'std.sys.Stdio.write_out("$precio $temperatura $promedio $listo\n")?'),
    bl=RUN(out='1500 -3 7.5 true', wrap='main')),
  CH('¿Cuál de estas líneas compila?', ['`let x: u64 = 5`', '`let x = 5`', '`let x: u64 = "cinco"`', '`let x: u64 = 2.5`'], 0,
     'El número necesita un tipo, y el valor tiene que ser de ese tipo: ni un texto ni un número con decimales entran en un `u64`.',
     'Buscá la que dice el tipo y le da un entero.', 'Los tipos básicos',
     bl=CHECK(wrap='main', tpl='___')),
  MA('Uní cada tipo con lo que guarda.',
     [['u64', 'Un entero que nunca es negativo'], ['i64', 'Un entero que puede ser negativo'], ['f64', 'Un número con decimales'], ['bool', 'Verdadero o falso']],
     'La **u** de `u64` viene de *unsigned*, sin signo; la **i** de `i64`, de *integer*, entero. `f64` guarda decimales y `bool` solo `true` o `false`.',
     'Empezá por el que guarda verdadero o falso.', 'Los tipos básicos'),

  C('Cuentas con números',
    'Con números se usan `+`, `-`, `*`, `/` y `%`, que da el resto de una división.\n\n'
    'Entre enteros, `/` no da decimales: `17 / 5` es 3, y `17 % 5` es 2, lo que sobra. Con `f64` sí: `7.0 / 2.0` es 3.5.\n\n'
    '> **Ojo:** no se mezclan tipos en una cuenta. Un `u64` más un `i64` no compila: primero se convierte uno, con `.to_i64()`, `.to_u64()` o `.to_f64()`.',
    code=M('let total: u64 = 17', 'let cada_uno: u64 = total / 5', 'let sobra: u64 = total % 5', r'std.sys.Stdio.write_out("$cada_uno y sobran $sobra\n")?'),
    bl=RUN(out='3 y sobran 2', wrap='main')),
  CH('¿Qué muestra este código?', ['3', '3.4', '2', '4'], 0,
     'Entre enteros, la división no da decimales: 17 dividido 5 da 3, y lo que sobra se pierde.',
     'Son dos `u64`: no hay decimales.', 'Cuentas con números',
     code=M('let total: u64 = 17', 'let parte: u64 = total / 5', r'std.sys.Stdio.write_out("$parte\n")?'),
     bl=RUN(wrap='main')),
  FI('Completá la conversión para poder sumar los dos números.', ['to_i64'], ['to_u64', 'to_f64'],
     '`b` es un `i64`, así que `a` se convierte a `i64` con `.to_i64()`: 10 más -4 da 6.',
     'El resultado es un `i64`.', 'Cuentas con números',
     code=M('let a: u64 = 10', 'let b: i64 = -4', 'let c: i64 = a.___() + b', r'std.sys.Stdio.write_out("$c\n")?'),
     bl=RUN(out='6', wrap='main')),

  C('Cuentas que cortan el programa',
    'Algunas cuentas compilan pero no se pueden hacer. En vez de seguir con un resultado equivocado, el programa **se corta** y avisa por qué:\n\n'
    '- un `u64` no puede bajar de cero: `2 - 3` corta con `integer_overflow`;\n'
    '- dividir por cero corta con `division_by_zero`.\n\n'
    'Si un resultado puede ser negativo, usá `i64` desde el principio.',
    code=M('let a: u64 = 2', 'let b: u64 = 3', 'let c: u64 = a - b', r'std.sys.Stdio.write_out("$c\n")?'),
    bl=TRAP('integer_overflow', wrap='main')),
  TF('Este código muestra -1.', False,
     'Un `u64` no puede ser negativo: la resta corta el programa con `integer_overflow`. Con `i64` mostraría -1.',
     '¿Qué tipo tienen los números?', 'Cuentas que cortan',
     code=M('let a: u64 = 2', 'let b: u64 = 3', 'let c: u64 = a - b', r'std.sys.Stdio.write_out("$c\n")?'),
     bl=RUN(out='-1', wrap='main')),
  CH('¿Qué pasa con este código?', ['Se corta con `division_by_zero`.', 'Muestra 0.', 'Muestra 10.', 'El compilador lo rechaza.'], 0,
     'Compila, pero al ejecutar la división por cero el programa se corta con `division_by_zero`.',
     'Mirá el valor de `d`.', 'Cuentas que cortan',
     code=M('let n: u64 = 10', 'let d: u64 = 0', 'let r: u64 = n / d', r'std.sys.Stdio.write_out("$r\n")?'),
     bl=TRAP('division_by_zero', wrap='main')),
  ],
  [
  CH('¿Qué muestra este código con un `i64`?', ['-3', '3', '13', '5'], 0,
     '`x` empieza en 5 y se le restan 8. Como es `i64`, puede quedar en negativo: -3.',
     '5 menos 8.', 'Variables con let',
     code=M('let x: i64 = 5', 'x = x - 8', r'std.sys.Stdio.write_out("$x\n")?'),
     bl=RUN(wrap='main')),
  TY('Escribí el tipo que falta para que la variable pueda guardar -20.', ['i64', 'i32', 'i16', 'i8'],
     'Para un entero negativo hace falta un tipo con signo, como `i64`.',
     'Es el entero que puede ser negativo.', 'Los tipos básicos',
     code='let temperatura: ___ = -20', exact=True,
     bl=CHECK(wrap='main')),
  FI('Completá la cuenta para que muestre la mitad de 7.', ['/'], ['%', '-'],
     'Con `f64` la división da decimales: 7.0 dividido 2.0 es 3.5.',
     'Es el signo de dividir.', 'Cuentas con números',
     code=M('let mitad: f64 = 7.0 ___ 2.0', r'std.sys.Stdio.write_out("$mitad\n")?'),
     bl=RUN(out='3.5', wrap='main')),
  CL('Clasificá cada línea: ¿compila o no compila?', ['Compila', 'No compila'],
     [('`let a: u64 = 5`', 0), ('`let b = 5`', 1), ('`let c = 5u64`', 0), ('`let d: u64 = 2.5`', 1), ('`let e: bool = true`', 0)],
     'Un número solo no tiene tipo: va con `: u64` o con el final `u64`. Y `2.5` tiene decimales, así que no entra en un `u64`.',
     'Fijate si cada número tiene tipo y si el valor entra.', 'Los tipos básicos',
     bl=CHECK(wrap='main')),
  CH('¿Con qué código rechaza el compilador la línea `let x = 5`?', ['`untyped_literal`: el número no tiene tipo.', '`division_by_zero`', '`integer_overflow`', 'Ninguno: compila.'], 0,
     'El número `5` no dice de qué tipo es, y el compilador lo rechaza con `untyped_literal`.',
     'La palabra *untyped* quiere decir sin tipo.', 'Los tipos básicos',
     code='let x = 5',
     bl=REJECT('untyped_literal', wrap='main')),
  MA('Uní cada signo con la cuenta que hace.', [['+', 'Suma'], ['-', 'Resta'], ['/', 'División'], ['%', 'Resto de una división']],
     '`%` es el menos conocido: da lo que sobra al dividir, como `17 % 5`, que es 2.',
     'Empezá por el del resto.', 'Cuentas con números'),
  OR('Ordená las líneas para que el código muestre 650.',
     ['let precio: u64 = 200', 'let total: u64 = precio * 3', 'total = total + 50', r'std.sys.Stdio.write_out("$total\n")?'],
     'Primero se crea `precio`, después `total` con la multiplicación, se le suman 50 y al final se muestra.',
     'No se puede usar una variable antes de crearla.', 'Variables con let', code=True,
     bl=RUN(out='650', wrap='main')),
  FI('Completá el tipo para guardar un precio con centavos.', ['f64'], ['u64', 'bool'],
     'Un número con decimales, como 99.90, va en un `f64`.',
     'Tiene decimales.', 'Los tipos básicos',
     code=M('let precio: ___ = 99.9', r'std.sys.Stdio.write_out("$precio\n")?'),
     bl=RUN(out='99.9', wrap='main')),
  ])

L3 = L('bl1-03', 'Texto e interpolación',
  'Armás textos con str, metés valores adentro con $ y ${}, los juntás con push y les hacés preguntas como su largo o si contienen algo.',
  ['El tipo str', 'Meter valores en el texto', 'Juntar textos', 'Preguntas al texto'],
  [
  C('El tipo str',
    'Los textos son de tipo `str` y van entre comillas dobles: `let saludo: str = "Hola"`.\n\n'
    'Adentro de un texto, `\\n` es un salto de línea. Y si ponés `$` y el nombre de una variable, Blood pone su valor en ese lugar.',
    code=M('let nombre: str = "Sol"', 'let saludo: str = "Hola, $nombre"', r'std.sys.Stdio.write_out("$saludo\n")?'),
    bl=RUN(out='Hola, Sol', wrap='main')),
  CH('¿Qué muestra este código?', ['Hola, Luz', 'Hola, $nombre', 'Hola, nombre', 'Hola,'], 0,
     'El `$nombre` adentro del texto se reemplaza por el valor de la variable: `Luz`.',
     'El `$` pone el valor de la variable.', 'El tipo str',
     code=M('let nombre: str = "Luz"', r'std.sys.Stdio.write_out("Hola, $nombre\n")?'),
     bl=RUN(wrap='main')),
  FI('Completá para que muestre la edad guardada en la variable.', ['$edad'], ['edad', '{edad}'],
     'Con `$edad` se pone el valor. Sin el `$`, se escribe la palabra tal cual.',
     'Falta el signo que pone el valor.', 'El tipo str',
     code=M('let edad: u64 = 30', r'std.sys.Stdio.write_out("Tenés ___ años\n")?'),
     bl=RUN(out='Tenés 30 años', wrap='main')),

  C('Meter valores en el texto',
    'Para algo más que un nombre, como una cuenta, se usa `${...}`: `"${precio * 2}"` pone el resultado de la cuenta.\n\n'
    'El `$nombre` corto termina donde termina el nombre: en `"$ciudad."` el punto queda como texto.\n\n'
    'Para escribir el signo `$` tal cual se pone dos veces: `"$$500"` muestra $500.',
    code=M('let precio: u64 = 250', r'std.sys.Stdio.write_out("Total: ${precio * 2} pesos\n")?'),
    bl=RUN(out='Total: 500 pesos', wrap='main')),
  CH('¿Qué muestra este código que hace una cuenta adentro del texto?', ['`Total: 500`', '`Total: 250 * 2`', '`Total: 2502`', '`Total: $500`'], 0,
     '`${precio * 2}` calcula la cuenta y pone el resultado: 500.',
     'Lo de adentro de `${}` se calcula.', 'Meter valores en el texto',
     code=M('let precio: u64 = 250', r'std.sys.Stdio.write_out("Total: ${precio * 2}\n")?'),
     bl=RUN(wrap='main')),
  TY('¿Qué muestra este código? Escribilo tal cual.', ['Cuesta $900'],
     'El `$$` escribe un solo signo `$`, así que se ve `Cuesta $900`.',
     'Dos signos `$` seguidos muestran uno solo.', 'Meter valores en el texto',
     code=r'std.sys.Stdio.write_out("Cuesta $$900\n")?', exact=True,
     bl=RUN(wrap='main')),

  C('Juntar textos',
    'Los textos no se suman con `+`: el compilador lo rechaza con `invalid_operator`. Hay dos formas de juntarlos:\n\n'
    '- armar uno nuevo con interpolación: `"${a}${b}"`;\n'
    '- agregarle texto al final de una variable con `.push`: `frase.push(" y más")`.',
    code=M('let frase: str = "Hola"', 'frase.push(", Ana")', r'std.sys.Stdio.write_out("$frase\n")?'),
    bl=RUN(out='Hola, Ana', wrap='main')),
  CH('¿Con cuál de estas opciones `c` queda como buendía?', ['`"${a}${b}"`', '`a + b`', '`a.b`', '`"a" "b"`'], 0,
     'Los textos se juntan con interpolación: `"${a}${b}"`. Con `+` el compilador los rechaza.',
     'Los `str` no se suman.', 'Juntar textos',
     code=M('let a: str = "buen"', 'let b: str = "día"', 'let c: str = ___', r'std.sys.Stdio.write_out("$c\n")?'),
     bl=RUN(out='buendía', wrap='main', tpl=M('let a: str = "buen"', 'let b: str = "día"', 'let c: str = ___', r'std.sys.Stdio.write_out("$c\n")?'))),
  OR('Ordená las líneas para que el código muestre Hola, mundo.',
     ['let frase: str = "Hola"', 'frase.push(", ")', 'frase.push("mundo")', r'std.sys.Stdio.write_out("$frase\n")?'],
     'Primero se crea la frase, después se le agregan las partes en orden y al final se muestra.',
     'Cada `push` agrega al final.', 'Juntar textos', code=True,
     bl=RUN(out='Hola, mundo', wrap='main')),

  C('Preguntas al texto',
    'Un `str` responde preguntas con métodos, que se escriben después de un punto:\n\n'
    '- `.len()` da el largo en bytes;\n'
    '- `.contains("x")` dice si tiene ese texto adentro, con `true` o `false`;\n'
    '- `.starts_with` y `.ends_with` miran el principio y el final;\n'
    '- `.trim()` saca los espacios de las puntas, y `.replace(a, b)` cambia un texto por otro.\n\n'
    '> **Ojo:** `.len()` cuenta bytes, no letras. La ñ y las vocales con tilde ocupan dos: `"año".len()` da 4.',
    code=M('let mail: str = "ana@mail.com"', 'let valido: bool = mail.contains("@")', r'std.sys.Stdio.write_out("$valido\n")?'),
    bl=RUN(out='true', wrap='main')),
  CH('¿Qué muestra este código que mide una palabra?', ['4', '5', '3', 'casa'], 0,
     '`casa` tiene cuatro letras sin tilde, y cada una ocupa un byte: 4.',
     'Contá las letras: no hay tildes.', 'Preguntas al texto',
     code=M('let palabra: str = "casa"', 'let largo: u64 = palabra.len()', r'std.sys.Stdio.write_out("$largo\n")?'),
     bl=RUN(wrap='main')),
  CH('¿Qué muestra este código que busca un texto?', ['false', 'true', 'hola', '0'], 0,
     'El texto es `hola mundo` y no tiene `chau`: `.contains` da `false`.',
     '¿Aparece `chau` en el texto?', 'Preguntas al texto',
     code=M('let t: str = "hola mundo"', 'let tiene: bool = t.contains("chau")', r'std.sys.Stdio.write_out("$tiene\n")?'),
     bl=RUN(wrap='main')),
  ],
  [
  CH('¿Qué muestra este código con un punto después del nombre?', ['Vivo en Salta.', 'Vivo en $ciudad.', 'Vivo en ciudad.', 'Vivo en .'], 0,
     'El `$ciudad` corto termina con el nombre: el punto queda como texto.',
     'El punto no es parte del nombre.', 'Meter valores en el texto',
     code=M('let ciudad: str = "Salta"', r'std.sys.Stdio.write_out("Vivo en $ciudad.\n")?'),
     bl=RUN(wrap='main')),
  FI('Completá con el método que agrega texto al final.', ['push'], ['add', 'append'],
     '`.push` agrega texto al final de una variable de tipo `str`.',
     'Es el método de la tarjeta para juntar textos.', 'Juntar textos',
     code=M('let lista: str = "pan"', 'lista.___(" y leche")', r'std.sys.Stdio.write_out("$lista\n")?'),
     bl=RUN(out='pan y leche', wrap='main')),
  TY('¿Qué muestra este código? Escribilo tal cual.', ['solyluna'],
     'Cada `${}` pone un valor y la `y` del medio queda como texto: `solyluna`, todo junto.',
     'No hay espacios en el texto.', 'Juntar textos',
     code=M('let a: str = "sol"', 'let b: str = "luna"', r'std.sys.Stdio.write_out("${a}y${b}\n")?'), exact=True,
     bl=RUN(wrap='main')),
  CH('¿Por qué rechaza el compilador este código?', ['Porque los `str` no se suman con `+`.', 'Porque falta el tipo de los textos.', 'Porque un texto no puede tener la letra o.', 'Porque `c` ya existe.'], 0,
     'Los textos no tienen `+`: el compilador lo rechaza con `invalid_operator` y sugiere usar interpolación.',
     'Fijate en el signo de la última línea.', 'Juntar textos',
     code=M('let a: str = "uno"', 'let b: str = "dos"', 'let c: str = a + b'),
     bl=REJECT('invalid_operator', wrap='main')),
  TF('Este código muestra 3.', False,
     'La ñ ocupa dos bytes, y `.len()` cuenta bytes: `"año"` da 4.',
     'Acordate del ojo sobre la ñ.', 'Preguntas al texto',
     code=M('let s: str = "año"', 'let n: u64 = s.len()', r'std.sys.Stdio.write_out("$n\n")?'),
     bl=RUN(out='3', wrap='main')),
  MA('Uní cada método de texto con lo que hace.',
     [['len', 'Da el largo en bytes'], ['contains', 'Dice si tiene un texto adentro'], ['trim', 'Saca los espacios de las puntas'], ['replace', 'Cambia un texto por otro']],
     'Son los métodos de la última tarjeta: se escriben después de un punto, como `t.trim()`.',
     'Empezá por el que mide.', 'Preguntas al texto'),
  OR('Ordená las líneas para que el código muestre Hola, Ana.',
     ['let nombre: str = "Ana"', 'let saludo: str = "Hola, $nombre"', 'saludo.push(".")', r'std.sys.Stdio.write_out("$saludo\n")?'],
     'Primero el nombre, después el saludo que lo usa, se le agrega el punto y al final se muestra.',
     'El saludo usa el nombre.', 'Juntar textos', code=True,
     bl=RUN(out='Hola, Ana.', wrap='main')),
  CH('¿Qué muestra este código que limpia un texto?', ['`[listo]`', '`[  listo  ]`', '`[listo  ]`', '`listo`'], 0,
     '`.trim()` saca los espacios de las dos puntas, y los corchetes quedan como texto alrededor.',
     '`trim` saca los espacios de los dos lados.', 'Preguntas al texto',
     code=M('let t: str = "  listo  "', 'let limpio: str = t.trim()', r'std.sys.Stdio.write_out("[$limpio]\n")?'),
     bl=RUN(wrap='main')),
  ])

LESSONS = [L1, L2, L3]
