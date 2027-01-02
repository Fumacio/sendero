# Blood desde cero · Principiante

Copia para revisar las 12 lecciones. Cada lección tiene 4 tarjetas y 8 ejercicios; los 8 ejercicios alternativos aparecen cuando la lección se repite.

## Unidad: Primeros pasos

### bl1-01 · Qué es Blood y tu primer programa

Conocés Blood, un lenguaje nuevo en pre-alfa, y leés tu primer programa: el molde de main, write_out y los comentarios.

#### Tarjeta: Qué es Blood

Blood es un lenguaje de programación nuevo, de uso general, creado por el equipo de OpenCode y publicado a fines de 2026. Compila a programas nativos y a WebAssembly, y revisa los tipos y el uso de la memoria antes de ejecutar.

Está en **pre-alfa**: cambia seguido y no promete que el código viejo siga andando hasta la versión 1.0. Este curso usa la versión 0.0.30, y cada ejemplo se comprobó con ese compilador.

> **Ojo:** en la app leés, completás y predecís, pero Blood no se ejecuta en el teléfono. Para probarlo hace falta una computadora con Linux o Mac; en Windows todavía es experimental.

*Ejercicio, elegir*

**1. ¿Qué quiere decir que Blood esté en pre-alfa?**

- **[correcta]** Que cambia seguido y el código de una versión puede dejar de andar en la siguiente.
- Que ya está terminado y no va a cambiar.
- Que solo sirve para hacer páginas web.
- Que se programa en castellano.

Explicación: Pre-alfa es una etapa muy temprana: el lenguaje cambia seguido y no promete compatibilidad hasta la versión 1.0.

Pista: Pensá en una etapa muy temprana de un proyecto.

*Ejercicio, verdadero o falso*

**2. En esta app, los ejemplos de Blood se ejecutan en tu teléfono.**

Respuesta: **Falso**

Explicación: La app no ejecuta Blood: leés, completás y predecís. Para ejecutarlo hace falta instalar Blood en una computadora.

Pista: Releé el ojo de la tarjeta.

#### Tarjeta: El molde de un programa

Este es un programa completo que escribe un saludo. Leelo de arriba abajo:

- `namespace hola` le pone nombre a esta parte del código;
- `fn main` es la función donde empieza el programa, y `pub` la deja a la vista;
- `needs { std.sys.Stdio }` avisa que va a escribir en la pantalla, y `fails { std.sys.IoError }` que escribir puede fallar;
- `write_out` escribe el texto, y `\n` es el salto de línea;
- el `?` del final pasa la falla hacia arriba si escribir no sale bien.

Por ahora tomalo como un molde: lo vas a entender del todo en la última lección.

```blood
namespace hola

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    std.sys.Stdio.write_out("Hola, mundo\n")?
}
```

*Ejercicio, elegir*

**3. ¿Qué muestra este programa?**

```python
namespace hola

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    std.sys.Stdio.write_out("Buen día\n")?
}
```

- **[correcta]** Buen día
- Hola, mundo
- write_out
- Nada: no compila.

Explicación: El programa escribe el texto que está entre comillas: `Buen día`. El `\n` es el salto de línea y no se ve.

Pista: Mirá el texto entre comillas.

*Ejercicio, completar*

**4. Completá con la función que escribe en la pantalla.**

```python
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    std.sys.Stdio.___("Hola\n")?
}
```

Piezas correctas, en orden: `write_out`. De más: `print`, `println`.

Explicación: En Blood se escribe con `std.sys.Stdio.write_out`. `print` y `println` son de otros lenguajes: el compilador no los conoce.

Pista: Es la que aparece en el molde.

#### Tarjeta: Comentarios y líneas

Un **comentario** es una nota para las personas: el compilador la ignora. En Blood empieza con `//` y sigue hasta el final de la línea.

Dos diferencias con otros lenguajes:

- no hace falta punto y coma al final de cada línea;
- no hay comentarios de varias líneas con `/*` y `*/`: el compilador los rechaza, así que cada línea lleva su `//`.

```blood
namespace hola

// escribe dos líneas
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    std.sys.Stdio.write_out("uno\n")?
    std.sys.Stdio.write_out("dos\n")?
}
```

*Ejercicio, ordenar*

**5. Ordená las líneas para que el programa muestre Hola, mundo.**

Orden correcto:

```python
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    std.sys.Stdio.write_out("Hola, ")?
    std.sys.Stdio.write_out("mundo\n")?
}
```

Explicación: Primero va la línea de `main`, después lo que se escribe en orden y al final la llave que cierra.

Pista: La llave que cierra va al final.

*Ejercicio, elegir*

**6. ¿Cuál de estas líneas es un comentario que Blood acepta?**

- **[correcta]** `// suma los precios`
- `/* suma los precios */`
- `# suma los precios`
- `<!-- suma los precios -->`

Explicación: En Blood los comentarios empiezan con `//`. Los de `/*` no existen y los otros son de otros lenguajes.

Pista: Son dos barras.

#### Tarjeta: Los comandos para probarlo

En la computadora, Blood se maneja desde la terminal con el comando `blood`:

- `blood new hola` crea un proyecto nuevo llamado hola;
- `blood run` compila y ejecuta el programa;
- `blood check` revisa tipos y errores sin ejecutar nada;
- `blood test` corre las pruebas del proyecto.

La instalación y los pasos actualizados están en la página oficial, blood-lang.org.

*Ejercicio, unir con flechas*

**7. Uní cada comando con lo que hace.**

- `blood new` con Crea un proyecto nuevo
- `blood run` con Compila y ejecuta
- `blood check` con Revisa sin ejecutar
- `blood test` con Corre las pruebas

Explicación: `new` crea, `run` ejecuta, `check` revisa y `test` prueba.

Pista: Empezá por el que crea el proyecto.

*Ejercicio, escribir la respuesta*

**8. Escribí el comando que crea un proyecto nuevo llamado hola.**

Respuestas que valen: `blood new hola`

Explicación: `blood new hola` crea la carpeta del proyecto con un programa de ejemplo adentro.

Pista: Empieza con la palabra `blood`.

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Para qué sirve el signo `?` que va al final de `write_out(...)`?**

- **[correcta]** Si escribir falla, pasa la falla hacia arriba.
- Le pregunta algo a la persona que usa el programa.
- Hace que el texto se muestre dos veces.
- Marca el final del programa.

Explicación: El `?` se ocupa de la falla: si escribir no sale bien, la pasa a quien llamó a la función.

Pista: Tiene que ver con `fails`.

*Alternativo, elegir*

**2. ¿Qué muestra este programa, que escribe dos veces?**

```python
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    std.sys.Stdio.write_out("Hola, ")?
    std.sys.Stdio.write_out("Ana\n")?
}
```

- **[correcta]** Hola, Ana
- Ana, Hola
- Hola,
- Nada: no compila.

Explicación: Cada `write_out` escribe a continuación del anterior: primero `Hola, ` y después `Ana`.

Pista: Se escribe en el mismo orden que las líneas.

*Alternativo, completar*

**3. Completá las palabras que van en la línea de `main`.**

```python
pub fn main() ___ { std.sys.Stdio } ___ { std.sys.IoError } {
    std.sys.Stdio.write_out("Hola\n")?
}
```

Piezas correctas, en orden: `needs`, `fails`. De más: `uses`, `errors`.

Explicación: `needs` dice qué usa la función, acá la pantalla, y `fails` cómo puede fallar.

Pista: Una dice lo que necesita y la otra cómo falla.

*Alternativo, verdadero o falso*

**4. Este programa compila, aunque su comentario usa `/*`.**

```python
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    /* saludo */
    std.sys.Stdio.write_out("Hola\n")?
}
```

Respuesta: **Falso**

Explicación: Blood no tiene comentarios con `/*`: el compilador lo rechaza y pide escribir cada línea con `//`.

Pista: Acordate de la tarjeta de comentarios.

*Alternativo, ordenar*

**5. Ordená las líneas para que el programa muestre uno, dos y tres, en ese orden.**

Orden correcto:

```python
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    std.sys.Stdio.write_out("uno\n")?
    std.sys.Stdio.write_out("dos\n")?
    std.sys.Stdio.write_out("tres\n")?
}
```

Explicación: Las líneas de adentro se ejecutan de arriba abajo: primero `uno`, después `dos` y al final `tres`.

Pista: El orden de las líneas es el orden en que se escribe.

*Alternativo, clasificar*

**6. Clasificá cada línea de adentro de `main`: ¿el compilador la acepta o la rechaza?**

- `std.sys.Stdio.write_out("Hola\n")?`: **La acepta**
- `// hola`: **La acepta**
- `/* hola */`: **La rechaza**
- `std.sys.Stdio.write_out("Hola\n")`: **La rechaza**
- `print("Hola")`: **La rechaza**

Explicación: Sin el `?`, la falla posible de `write_out` queda sin manejar y el compilador lo rechaza. `/*` y `print` no existen en Blood.

Pista: Fijate en el `?` del final.

*Alternativo, unir con flechas*

**7. Uní cada parte del programa con lo que hace.**

- `namespace` con Le pone nombre a esta parte
- `fn main` con Donde empieza el programa
- `write_out` con Escribe en la pantalla
- `//` con Empieza un comentario

Explicación: Son las piezas del molde que viste en la tarjeta.

Pista: Empezá por el comentario.

*Alternativo, escribir la respuesta*

**8. Escribí el comando que compila y ejecuta el programa del proyecto.**

Respuestas que valen: `blood run`

Explicación: `blood run` compila el proyecto y lo ejecuta.

Pista: En inglés, correr es *run*.

### bl1-02 · Valores, variables y tipos

Guardás valores en variables con let, elegís el tipo justo para cada número, hacés cuentas y sabés qué pasa cuando una cuenta no se puede hacer.

#### Tarjeta: Variables con let

Una **variable** guarda un valor con un nombre. Se crea con `let`, el nombre, dos puntos, el tipo y el valor: `let edad: u64 = 30`.

En Blood, una variable creada con `let` se puede cambiar después: `edad = edad + 1`. Muchos lenguajes piden una palabra extra para eso; Blood no.

Desde ahora, los ejemplos muestran solo lo que va dentro de `main`. El `$edad` adentro del texto pone el valor: lo ves en la próxima lección.

```blood
let edad: u64 = 30
edad = edad + 1
std.sys.Stdio.write_out("$edad\n")?
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
let puntos: u64 = 10
puntos = puntos + 5
std.sys.Stdio.write_out("$puntos\n")?
```

- **[correcta]** 15
- 10
- 5
- 105

Explicación: `puntos` empieza en 10 y después se le suma 5: queda en 15.

Pista: La segunda línea cambia el valor.

*Ejercicio, completar*

**2. Completá con la palabra que crea una variable.**

```python
___ edad: u64 = 30
std.sys.Stdio.write_out("$edad\n")?
```

Piezas correctas, en orden: `let`. De más: `var`, `mut`.

Explicación: Las variables se crean con `let`. `var` y `mut` son de otros lenguajes.

Pista: Es una palabra de tres letras.

#### Tarjeta: Los tipos básicos

Cada valor tiene un **tipo**. Los que más vas a usar:

- `u64`: un entero que nunca es negativo, como una cantidad;
- `i64`: un entero que puede ser negativo, como una temperatura;
- `f64`: un número con decimales;
- `bool`: verdadero o falso, `true` o `false`;
- `str`: un texto.

> **Ojo:** un número escrito solo, como `5`, no tiene tipo. `let x = 5` no compila: el compilador lo rechaza con `untyped_literal`. Se arregla con `let x: u64 = 5` o con `5u64`.

```blood
let precio: u64 = 1500
let temperatura: i64 = -3
let promedio: f64 = 7.5
let listo: bool = true
std.sys.Stdio.write_out("$precio $temperatura $promedio $listo\n")?
```

*Ejercicio, elegir*

**3. ¿Cuál de estas líneas compila?**

- **[correcta]** `let x: u64 = 5`
- `let x = 5`
- `let x: u64 = "cinco"`
- `let x: u64 = 2.5`

Explicación: El número necesita un tipo, y el valor tiene que ser de ese tipo: ni un texto ni un número con decimales entran en un `u64`.

Pista: Buscá la que dice el tipo y le da un entero.

*Ejercicio, unir con flechas*

**4. Uní cada tipo con lo que guarda.**

- `u64` con Un entero que nunca es negativo
- `i64` con Un entero que puede ser negativo
- `f64` con Un número con decimales
- `bool` con Verdadero o falso

Explicación: La **u** de `u64` viene de *unsigned*, sin signo; la **i** de `i64`, de *integer*, entero. `f64` guarda decimales y `bool` solo `true` o `false`.

Pista: Empezá por el que guarda verdadero o falso.

#### Tarjeta: Cuentas con números

Con números se usan `+`, `-`, `*`, `/` y `%`, que da el resto de una división.

Entre enteros, `/` no da decimales: `17 / 5` es 3, y `17 % 5` es 2, lo que sobra. Con `f64` sí: `7.0 / 2.0` es 3.5.

> **Ojo:** no se mezclan tipos en una cuenta. Un `u64` más un `i64` no compila: primero se convierte uno, con `.to_i64()`, `.to_u64()` o `.to_f64()`.

```blood
let total: u64 = 17
let cada_uno: u64 = total / 5
let sobra: u64 = total % 5
std.sys.Stdio.write_out("$cada_uno y sobran $sobra\n")?
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
let total: u64 = 17
let parte: u64 = total / 5
std.sys.Stdio.write_out("$parte\n")?
```

- **[correcta]** 3
- 3.4
- 2
- 4

Explicación: Entre enteros, la división no da decimales: 17 dividido 5 da 3, y lo que sobra se pierde.

Pista: Son dos `u64`: no hay decimales.

*Ejercicio, completar*

**6. Completá la conversión para poder sumar los dos números.**

```python
let a: u64 = 10
let b: i64 = -4
let c: i64 = a.___() + b
std.sys.Stdio.write_out("$c\n")?
```

Piezas correctas, en orden: `to_i64`. De más: `to_u64`, `to_f64`.

Explicación: `b` es un `i64`, así que `a` se convierte a `i64` con `.to_i64()`: 10 más -4 da 6.

Pista: El resultado es un `i64`.

#### Tarjeta: Cuentas que cortan el programa

Algunas cuentas compilan pero no se pueden hacer. En vez de seguir con un resultado equivocado, el programa **se corta** y avisa por qué:

- un `u64` no puede bajar de cero: `2 - 3` corta con `integer_overflow`;
- dividir por cero corta con `division_by_zero`.

Si un resultado puede ser negativo, usá `i64` desde el principio.

```blood
let a: u64 = 2
let b: u64 = 3
let c: u64 = a - b
std.sys.Stdio.write_out("$c\n")?
```

*Ejercicio, verdadero o falso*

**7. Este código muestra -1.**

```python
let a: u64 = 2
let b: u64 = 3
let c: u64 = a - b
std.sys.Stdio.write_out("$c\n")?
```

Respuesta: **Falso**

Explicación: Un `u64` no puede ser negativo: la resta corta el programa con `integer_overflow`. Con `i64` mostraría -1.

Pista: ¿Qué tipo tienen los números?

*Ejercicio, elegir*

**8. ¿Qué pasa con este código?**

```python
let n: u64 = 10
let d: u64 = 0
let r: u64 = n / d
std.sys.Stdio.write_out("$r\n")?
```

- **[correcta]** Se corta con `division_by_zero`.
- Muestra 0.
- Muestra 10.
- El compilador lo rechaza.

Explicación: Compila, pero al ejecutar la división por cero el programa se corta con `division_by_zero`.

Pista: Mirá el valor de `d`.

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Qué muestra este código con un `i64`?**

```python
let x: i64 = 5
x = x - 8
std.sys.Stdio.write_out("$x\n")?
```

- **[correcta]** -3
- 3
- 13
- 5

Explicación: `x` empieza en 5 y se le restan 8. Como es `i64`, puede quedar en negativo: -3.

Pista: 5 menos 8.

*Alternativo, escribir la respuesta*

**2. Escribí el tipo que falta para que la variable pueda guardar -20.**

```python
let temperatura: ___ = -20
```

Respuesta exacta: `i64`, `i32`, `i16`, `i8`

Explicación: Para un entero negativo hace falta un tipo con signo, como `i64`.

Pista: Es el entero que puede ser negativo.

*Alternativo, completar*

**3. Completá la cuenta para que muestre la mitad de 7.**

```python
let mitad: f64 = 7.0 ___ 2.0
std.sys.Stdio.write_out("$mitad\n")?
```

Piezas correctas, en orden: `/`. De más: `%`, `-`.

Explicación: Con `f64` la división da decimales: 7.0 dividido 2.0 es 3.5.

Pista: Es el signo de dividir.

*Alternativo, clasificar*

**4. Clasificá cada línea: ¿compila o no compila?**

- `let a: u64 = 5`: **Compila**
- `let b = 5`: **No compila**
- `let c = 5u64`: **Compila**
- `let d: u64 = 2.5`: **No compila**
- `let e: bool = true`: **Compila**

Explicación: Un número solo no tiene tipo: va con `: u64` o con el final `u64`. Y `2.5` tiene decimales, así que no entra en un `u64`.

Pista: Fijate si cada número tiene tipo y si el valor entra.

*Alternativo, elegir*

**5. ¿Con qué código rechaza el compilador la línea `let x = 5`?**

```python
let x = 5
```

- **[correcta]** `untyped_literal`: el número no tiene tipo.
- `division_by_zero`
- `integer_overflow`
- Ninguno: compila.

Explicación: El número `5` no dice de qué tipo es, y el compilador lo rechaza con `untyped_literal`.

Pista: La palabra *untyped* quiere decir sin tipo.

*Alternativo, unir con flechas*

**6. Uní cada signo con la cuenta que hace.**

- `+` con Suma
- `-` con Resta
- `/` con División
- `%` con Resto de una división

Explicación: `%` es el menos conocido: da lo que sobra al dividir, como `17 % 5`, que es 2.

Pista: Empezá por el del resto.

*Alternativo, ordenar*

**7. Ordená las líneas para que el código muestre 650.**

Orden correcto:

```python
let precio: u64 = 200
let total: u64 = precio * 3
total = total + 50
std.sys.Stdio.write_out("$total\n")?
```

Explicación: Primero se crea `precio`, después `total` con la multiplicación, se le suman 50 y al final se muestra.

Pista: No se puede usar una variable antes de crearla.

*Alternativo, completar*

**8. Completá el tipo para guardar un precio con centavos.**

```python
let precio: ___ = 99.9
std.sys.Stdio.write_out("$precio\n")?
```

Piezas correctas, en orden: `f64`. De más: `u64`, `bool`.

Explicación: Un número con decimales, como 99.90, va en un `f64`.

Pista: Tiene decimales.

### bl1-03 · Texto e interpolación

Armás textos con str, metés valores adentro con $ y ${}, los juntás con push y les hacés preguntas como su largo o si contienen algo.

#### Tarjeta: El tipo str

Los textos son de tipo `str` y van entre comillas dobles: `let saludo: str = "Hola"`.

Adentro de un texto, `\n` es un salto de línea. Y si ponés `$` y el nombre de una variable, Blood pone su valor en ese lugar.

```blood
let nombre: str = "Sol"
let saludo: str = "Hola, $nombre"
std.sys.Stdio.write_out("$saludo\n")?
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
let nombre: str = "Luz"
std.sys.Stdio.write_out("Hola, $nombre\n")?
```

- **[correcta]** Hola, Luz
- Hola, $nombre
- Hola, nombre
- Hola,

Explicación: El `$nombre` adentro del texto se reemplaza por el valor de la variable: `Luz`.

Pista: El `$` pone el valor de la variable.

*Ejercicio, completar*

**2. Completá para que muestre la edad guardada en la variable.**

```python
let edad: u64 = 30
std.sys.Stdio.write_out("Tenés ___ años\n")?
```

Piezas correctas, en orden: `$edad`. De más: `edad`, `{edad}`.

Explicación: Con `$edad` se pone el valor. Sin el `$`, se escribe la palabra tal cual.

Pista: Falta el signo que pone el valor.

#### Tarjeta: Meter valores en el texto

Para algo más que un nombre, como una cuenta, se usa `${...}`: `"${precio * 2}"` pone el resultado de la cuenta.

El `$nombre` corto termina donde termina el nombre: en `"$ciudad."` el punto queda como texto.

Para escribir el signo `$` tal cual se pone dos veces: `"$$500"` muestra $500.

```blood
let precio: u64 = 250
std.sys.Stdio.write_out("Total: ${precio * 2} pesos\n")?
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código que hace una cuenta adentro del texto?**

```python
let precio: u64 = 250
std.sys.Stdio.write_out("Total: ${precio * 2}\n")?
```

- **[correcta]** `Total: 500`
- `Total: 250 * 2`
- `Total: 2502`
- `Total: $500`

Explicación: `${precio * 2}` calcula la cuenta y pone el resultado: 500.

Pista: Lo de adentro de `${}` se calcula.

*Ejercicio, escribir la respuesta*

**4. ¿Qué muestra este código? Escribilo tal cual.**

```python
std.sys.Stdio.write_out("Cuesta $$900\n")?
```

Respuesta exacta: `Cuesta $900`

Explicación: El `$$` escribe un solo signo `$`, así que se ve `Cuesta $900`.

Pista: Dos signos `$` seguidos muestran uno solo.

#### Tarjeta: Juntar textos

Los textos no se suman con `+`: el compilador lo rechaza con `invalid_operator`. Hay dos formas de juntarlos:

- armar uno nuevo con interpolación: `"${a}${b}"`;
- agregarle texto al final de una variable con `.push`: `frase.push(" y más")`.

```blood
let frase: str = "Hola"
frase.push(", Ana")
std.sys.Stdio.write_out("$frase\n")?
```

*Ejercicio, elegir*

**5. ¿Con cuál de estas opciones `c` queda como buendía?**

```python
let a: str = "buen"
let b: str = "día"
let c: str = ___
std.sys.Stdio.write_out("$c\n")?
```

- **[correcta]** `"${a}${b}"`
- `a + b`
- `a.b`
- `"a" "b"`

Explicación: Los textos se juntan con interpolación: `"${a}${b}"`. Con `+` el compilador los rechaza.

Pista: Los `str` no se suman.

*Ejercicio, ordenar*

**6. Ordená las líneas para que el código muestre Hola, mundo.**

Orden correcto:

```python
let frase: str = "Hola"
frase.push(", ")
frase.push("mundo")
std.sys.Stdio.write_out("$frase\n")?
```

Explicación: Primero se crea la frase, después se le agregan las partes en orden y al final se muestra.

Pista: Cada `push` agrega al final.

#### Tarjeta: Preguntas al texto

Un `str` responde preguntas con métodos, que se escriben después de un punto:

- `.len()` da el largo en bytes;
- `.contains("x")` dice si tiene ese texto adentro, con `true` o `false`;
- `.starts_with` y `.ends_with` miran el principio y el final;
- `.trim()` saca los espacios de las puntas, y `.replace(a, b)` cambia un texto por otro.

> **Ojo:** `.len()` cuenta bytes, no letras. La ñ y las vocales con tilde ocupan dos: `"año".len()` da 4.

```blood
let mail: str = "ana@mail.com"
let valido: bool = mail.contains("@")
std.sys.Stdio.write_out("$valido\n")?
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código que mide una palabra?**

```python
let palabra: str = "casa"
let largo: u64 = palabra.len()
std.sys.Stdio.write_out("$largo\n")?
```

- **[correcta]** 4
- 5
- 3
- casa

Explicación: `casa` tiene cuatro letras sin tilde, y cada una ocupa un byte: 4.

Pista: Contá las letras: no hay tildes.

*Ejercicio, elegir*

**8. ¿Qué muestra este código que busca un texto?**

```python
let t: str = "hola mundo"
let tiene: bool = t.contains("chau")
std.sys.Stdio.write_out("$tiene\n")?
```

- **[correcta]** false
- true
- hola
- 0

Explicación: El texto es `hola mundo` y no tiene `chau`: `.contains` da `false`.

Pista: ¿Aparece `chau` en el texto?

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Qué muestra este código con un punto después del nombre?**

```python
let ciudad: str = "Salta"
std.sys.Stdio.write_out("Vivo en $ciudad.\n")?
```

- **[correcta]** Vivo en Salta.
- Vivo en $ciudad.
- Vivo en ciudad.
- Vivo en .

Explicación: El `$ciudad` corto termina con el nombre: el punto queda como texto.

Pista: El punto no es parte del nombre.

*Alternativo, completar*

**2. Completá con el método que agrega texto al final.**

```python
let lista: str = "pan"
lista.___(" y leche")
std.sys.Stdio.write_out("$lista\n")?
```

Piezas correctas, en orden: `push`. De más: `add`, `append`.

Explicación: `.push` agrega texto al final de una variable de tipo `str`.

Pista: Es el método de la tarjeta para juntar textos.

*Alternativo, escribir la respuesta*

**3. ¿Qué muestra este código? Escribilo tal cual.**

```python
let a: str = "sol"
let b: str = "luna"
std.sys.Stdio.write_out("${a}y${b}\n")?
```

Respuesta exacta: `solyluna`

Explicación: Cada `${}` pone un valor y la `y` del medio queda como texto: `solyluna`, todo junto.

Pista: No hay espacios en el texto.

*Alternativo, elegir*

**4. ¿Por qué rechaza el compilador este código?**

```python
let a: str = "uno"
let b: str = "dos"
let c: str = a + b
```

- **[correcta]** Porque los `str` no se suman con `+`.
- Porque falta el tipo de los textos.
- Porque un texto no puede tener la letra o.
- Porque `c` ya existe.

Explicación: Los textos no tienen `+`: el compilador lo rechaza con `invalid_operator` y sugiere usar interpolación.

Pista: Fijate en el signo de la última línea.

*Alternativo, verdadero o falso*

**5. Este código muestra 3.**

```python
let s: str = "año"
let n: u64 = s.len()
std.sys.Stdio.write_out("$n\n")?
```

Respuesta: **Falso**

Explicación: La ñ ocupa dos bytes, y `.len()` cuenta bytes: `"año"` da 4.

Pista: Acordate del ojo sobre la ñ.

*Alternativo, unir con flechas*

**6. Uní cada método de texto con lo que hace.**

- `len` con Da el largo en bytes
- `contains` con Dice si tiene un texto adentro
- `trim` con Saca los espacios de las puntas
- `replace` con Cambia un texto por otro

Explicación: Son los métodos de la última tarjeta: se escriben después de un punto, como `t.trim()`.

Pista: Empezá por el que mide.

*Alternativo, ordenar*

**7. Ordená las líneas para que el código muestre Hola, Ana.**

Orden correcto:

```python
let nombre: str = "Ana"
let saludo: str = "Hola, $nombre"
saludo.push(".")
std.sys.Stdio.write_out("$saludo\n")?
```

Explicación: Primero el nombre, después el saludo que lo usa, se le agrega el punto y al final se muestra.

Pista: El saludo usa el nombre.

*Alternativo, elegir*

**8. ¿Qué muestra este código que limpia un texto?**

```python
let t: str = "  listo  "
let limpio: str = t.trim()
std.sys.Stdio.write_out("[$limpio]\n")?
```

- **[correcta]** `[listo]`
- `[  listo  ]`
- `[listo  ]`
- `listo`

Explicación: `.trim()` saca los espacios de las dos puntas, y los corchetes quedan como texto alrededor.

Pista: `trim` saca los espacios de los dos lados.

## Unidad: Funciones, decisiones y bucles

### bl1-04 · Funciones

Escribís tus propias funciones con parámetros y tipo de resultado, las llamás, usás return y sabés por qué un parámetro no se puede cambiar.

#### Tarjeta: Tu propia función

Una **función** es un bloque de código con nombre que se puede usar muchas veces. Se escribe con `fn`, el nombre, los parámetros con su tipo entre paréntesis, `->` y el tipo del resultado.

La última línea, sin nada más, es lo que la función **devuelve**. Para usarla, se la llama con valores: `doble(4)` da 8.

```blood
fn doble(n: u64) -> u64 {
    n * 2
}

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let r: u64 = doble(4)
    std.sys.Stdio.write_out("$r\n")?
}
```

*Ejercicio, elegir*

**1. ¿Qué devuelve `triple(4)`?**

```python
fn triple(n: u64) -> u64 {
    n * 3
}
```

- **[correcta]** 12
- 7
- 43
- 4

Explicación: La función multiplica lo que recibe por 3: 4 por 3 es 12.

Pista: Reemplazá `n` por 4.

*Ejercicio, completar*

**2. Completá el signo que va antes del tipo del resultado.**

```python
fn mitad(n: u64) ___ u64 {
    n / 2
}
```

Piezas correctas, en orden: `->`. De más: `=>`, `:`.

Explicación: El tipo del resultado va después de `->`, una flecha hecha con guion y mayor.

Pista: Es una flecha.

#### Tarjeta: Varios parámetros y return

Una función puede recibir varios valores, separados por comas, cada uno con su tipo. Al llamarla, los valores van en el mismo orden.

Adentro se pueden crear variables como en `main`. Y con `return` la función termina en ese momento con un valor: lo vas a usar mucho con `if`, en la próxima lección.

```blood
fn area(ancho: u64, alto: u64) -> u64 {
    ancho * alto
}
```

*Ejercicio, ordenar*

**3. Ordená las líneas de la función para que `area(3, 5)` devuelva 15.**

Orden correcto:

```python
fn area(ancho: u64, alto: u64) -> u64 {
    let a: u64 = ancho * alto
    a
}
```

Explicación: Primero la línea con el nombre y los parámetros, después la variable, la última línea devuelve `a` y la llave cierra.

Pista: Lo que se devuelve va al final, antes de la llave.

*Ejercicio, escribir la respuesta*

**4. ¿Qué devuelve `doble(suma(2, 3))`? Escribí el número.**

```python
fn suma(a: u64, b: u64) -> u64 {
    a + b
}

fn doble(n: u64) -> u64 {
    n * 2
}
```

Respuesta exacta: `10`

Explicación: Primero se calcula lo de adentro: `suma(2, 3)` da 5. Después `doble(5)` da 10.

Pista: Empezá por la función de adentro.

#### Tarjeta: Funciones que escriben

Una función sin `->` no devuelve nada. Si además escribe en la pantalla, lleva el mismo `needs` y `fails` que `main`, y quien la llama le pone `?`.

> **Ojo:** si la última línea da un número pero falta el `-> u64`, el compilador la rechaza: sin `->`, la función no puede devolver nada.

```blood
fn saludar(nombre: str) needs { std.sys.Stdio } fails { std.sys.IoError } {
    std.sys.Stdio.write_out("Hola, $nombre\n")?
}

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    saludar("Ana")?
    saludar("Beto")?
}
```

*Ejercicio, elegir*

**5. ¿Qué falta en la primera línea para que esta función compile?**

```python
fn cuadrado(n: u64) ___ {
    n * n
}
```

- **[correcta]** `-> u64`
- `-> str`
- `-> bool`
- `needs { std.sys.Stdio }`

Explicación: La función devuelve un número entero, así que necesita `-> u64`.

Pista: ¿De qué tipo es `n * n`?

*Ejercicio, completar*

**6. Completá para que la función pueda escribir en la pantalla.**

```python
fn saludar(nombre: str) ___ { std.sys.Stdio } fails { std.sys.IoError } {
    std.sys.Stdio.write_out("Hola, $nombre\n")?
}
```

Piezas correctas, en orden: `needs`. De más: `fails`, `uses`.

Explicación: Lo que la función usa, como la pantalla, va en `needs`. Lo que puede fallar va en `fails`.

Pista: Es la misma palabra que en `main`.

#### Tarjeta: Los parámetros son de solo lectura

Adentro de una función, los parámetros se pueden leer pero no cambiar: `n = n + 1` no compila. Es una protección: el valor que te pasan no se toca por accidente.

Si necesitás otro valor, creá una variable nueva, o devolvé directamente la cuenta.

```blood
fn siguiente(n: u64) -> u64 {
    let s: u64 = n + 1
    s
}
```

*Ejercicio, verdadero o falso*

**7. Este código compila.**

```python
fn sumar_uno(n: u64) -> u64 {
    n = n + 1
    n
}
```

Respuesta: **Falso**

Explicación: El parámetro `n` es de solo lectura: el compilador rechaza `n = n + 1`. Se arregla devolviendo `n + 1`.

Pista: Releé la última tarjeta.

*Ejercicio, elegir*

**8. ¿Con qué línea la función compila y `sumar_uno(4)` da 5?**

```python
fn sumar_uno(n: u64) -> u64 {
    ___
}
```

- **[correcta]** `n + 1`
- `n = n + 1`
- `n + "1"`
- `let n + 1`

Explicación: Alcanza con devolver la cuenta: `n + 1`. No hace falta cambiar el parámetro.

Pista: La última línea es lo que se devuelve.

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Qué devuelve `resto(17)`?**

```python
fn resto(n: u64) -> u64 {
    n % 5
}
```

- **[correcta]** 2
- 3
- 3.4
- 17

Explicación: `%` da lo que sobra de dividir: 17 dividido 5 da 3 y sobran 2.

Pista: Es el resto de la división.

*Alternativo, completar*

**2. Completá el tipo del parámetro para que `saludo("Ana")` funcione.**

```python
fn saludo(nombre: ___) -> str {
    "Hola, $nombre"
}
```

Piezas correctas, en orden: `str`. De más: `u64`, `bool`.

Explicación: Lo que se pasa es un texto, así que el parámetro es de tipo `str`.

Pista: "Ana" es un texto.

*Alternativo, escribir la respuesta*

**3. ¿Qué devuelve `promedio(4.0, 7.0)`? Escribí el número.**

```python
fn promedio(a: f64, b: f64) -> f64 {
    (a + b) / 2.0
}
```

Respuesta exacta: `5.5`

Explicación: Se suman 4.0 y 7.0, que dan 11.0, y se divide por 2.0: 5.5.

Pista: Sumá y dividí por dos.

*Alternativo, ordenar*

**4. Ordená las líneas para que `total(50, 3)` devuelva 250.**

Orden correcto:

```python
fn total(precio: u64, cantidad: u64) -> u64 {
    let subtotal: u64 = precio * cantidad
    subtotal + 100
}
```

Explicación: Se calcula el subtotal, la última línea le suma 100 y lo devuelve: 150 más 100.

Pista: La variable se crea antes de usarla.

*Alternativo, verdadero o falso*

**5. Esta función compila aunque no dice qué tipo devuelve.**

```python
fn cinco() {
    5u64
}
```

Respuesta: **Falso**

Explicación: Sin `->`, la función no puede devolver nada, y su última línea da un número: el compilador la rechaza.

Pista: Fijate si hay `->`.

*Alternativo, unir con flechas*

**6. Uní cada parte de una función con lo que es.**

- `fn` con Empieza una función
- `n: u64` con Un parámetro con su tipo
- `-> u64` con El tipo que devuelve
- `return` con Termina antes con un valor

Explicación: Son las piezas de la primera línea de una función, más `return`, que la termina antes.

Pista: Empezá por la que empieza todo.

*Alternativo, elegir*

**7. ¿Por qué rechaza el compilador esta función?**

```python
fn anterior(n: u64) -> u64 {
    n = n - 1
    n
}
```

- **[correcta]** Porque un parámetro no se puede cambiar.
- Porque falta el punto y coma.
- Porque `n` es una palabra reservada.
- Porque no se puede restar.

Explicación: Los parámetros son de solo lectura: `n = n - 1` no compila. Alcanza con devolver `n - 1`.

Pista: Mirá la línea que cambia `n`.

*Alternativo, completar*

**8. Completá el signo que va al llamar a una función que puede fallar.**

```python
fn avisar() needs { std.sys.Stdio } fails { std.sys.IoError } {
    std.sys.Stdio.write_out("Listo\n")?
}

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    avisar()___
}
```

Piezas correctas, en orden: `?`. De más: `!`, `;`.

Explicación: `avisar` puede fallar, como `write_out`, así que se la llama con `?` al final.

Pista: Es el mismo signo que va después de `write_out(...)`.

### bl1-05 · Decisiones: if y comparaciones

Hacés que el programa elija con if y else, comparás valores, combinás condiciones con && y || y usás un if que da un valor.

#### Tarjeta: if y else

Con `if` el programa elige: si la condición se cumple, hace lo que está entre las primeras llaves; si no, lo que va después de `else`.

La condición no lleva paréntesis, pero las llaves son obligatorias, aunque adentro haya una sola línea.

```blood
let edad: u64 = 20
if edad >= 18 {
    std.sys.Stdio.write_out("Puede votar\n")?
} else {
    std.sys.Stdio.write_out("Todavía no\n")?
}
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
let t: i64 = 12
if t > 25 {
    std.sys.Stdio.write_out("calor\n")?
} else {
    std.sys.Stdio.write_out("fresco\n")?
}
```

- **[correcta]** fresco
- calor
- Nada
- calor y fresco

Explicación: La temperatura es 12, que no es mayor que 25: se ejecuta lo del `else`.

Pista: ¿12 es mayor que 25?

*Ejercicio, completar*

**2. Completá la comparación para que con un 6 se apruebe.**

```python
let nota: u64 = 6
if nota ___ 6 {
    std.sys.Stdio.write_out("Aprobado\n")?
} else {
    std.sys.Stdio.write_out("Desaprobado\n")?
}
```

Piezas correctas, en orden: `>=`. De más: `=>`, `=`.

Explicación: Mayor o igual se escribe `>=`, primero el mayor y después el igual. Con un 6 justo, la condición se cumple.

Pista: Es mayor o igual.

#### Tarjeta: Comparaciones

Una comparación da `true` o `false`, un `bool`:

- `==` igual y `!=` distinto;
- `<` menor y `<=` menor o igual;
- `>` mayor y `>=` mayor o igual.

> **Ojo:** `=` guarda un valor y `==` compara. Dentro de un `if` va `==`.

```blood
let a: u64 = 5
let b: u64 = 8
let menor: bool = a < b
std.sys.Stdio.write_out("$menor\n")?
```

*Ejercicio, clasificar*

**3. Con a igual a 5 y b igual a 8, clasificá cada comparación según dé true o false.**

- `a < b`: **Da true**
- `a == b`: **Da false**
- `a != b`: **Da true**
- `a >= b`: **Da false**
- `b > a`: **Da true**

Explicación: 5 es menor que 8 y distinto de 8; no es igual ni mayor o igual.

Pista: Reemplazá las letras por los números.

*Ejercicio, elegir*

**4. ¿Qué signo va para que muestre Correcta cuando la clave es 1234?**

```python
let clave: u64 = 1234
if clave ___ 1234 {
    std.sys.Stdio.write_out("Correcta\n")?
} else {
    std.sys.Stdio.write_out("Incorrecta\n")?
}
```

- **[correcta]** `==`
- `=`
- `!=`
- `===`

Explicación: Para comparar si dos valores son iguales se usa `==`. Un solo `=` guarda un valor.

Pista: Son dos signos iguales.

#### Tarjeta: else if, && y ||

Para más de dos caminos se encadena `else if`: se prueban las condiciones en orden y se ejecuta solo la primera que se cumple.

Las condiciones se combinan:

- `&&` es **y**: se tienen que cumplir las dos;
- `||` es **o**: alcanza con una;
- `!` da vuelta un `bool`: `!true` es `false`.

```blood
let nota: u64 = 9
if nota >= 9 {
    std.sys.Stdio.write_out("Excelente\n")?
} else if nota >= 6 {
    std.sys.Stdio.write_out("Aprobado\n")?
} else {
    std.sys.Stdio.write_out("Desaprobado\n")?
}
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código con una nota de 7?**

```python
let nota: u64 = 7
if nota >= 9 {
    std.sys.Stdio.write_out("Excelente\n")?
} else if nota >= 6 {
    std.sys.Stdio.write_out("Aprobado\n")?
} else {
    std.sys.Stdio.write_out("Desaprobado\n")?
}
```

- **[correcta]** Aprobado
- Excelente
- Desaprobado
- Aprobado y Excelente

Explicación: 7 no llega a 9, pero sí a 6: se ejecuta el `else if` y ahí termina.

Pista: Se prueban las condiciones en orden.

*Ejercicio, completar*

**6. Para pasar alcanza con ser mayor de edad o tener permiso. Completá la condición.**

```python
let edad: u64 = 16
let permiso: bool = true
if edad >= 18 ___ permiso {
    std.sys.Stdio.write_out("Puede pasar\n")?
} else {
    std.sys.Stdio.write_out("No puede\n")?
}
```

Piezas correctas, en orden: `||`. De más: `&&`, `or`.

Explicación: Alcanza con una de las dos, así que va `||`. Con `&&` harían falta las dos.

Pista: Alcanza con una.

#### Tarjeta: Un if que da un valor

En Blood, un `if` puede dar un valor y guardarlo en una variable. Cada camino termina con el valor, sin `return`, y todos tienen que ser del mismo tipo.

Así se evita crear una variable vacía y cambiarla después.

```blood
let n: i64 = -4
let tipo: str = if n >= 0 { "positivo" } else { "negativo" }
std.sys.Stdio.write_out("$tipo\n")?
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código con un if que da un valor?**

```python
let n: u64 = 7
let tipo: str = if n % 2 == 0 { "par" } else { "impar" }
std.sys.Stdio.write_out("$tipo\n")?
```

- **[correcta]** impar
- par
- 7
- 1

Explicación: 7 dividido 2 deja resto 1, así que la condición es falsa y el valor es `impar`.

Pista: ¿Cuánto da `7 % 2`?

*Ejercicio, ordenar*

**8. Ordená las líneas para que `comprar` devuelva Comprado si el saldo alcanza, y No alcanza si no.**

Orden correcto:

```python
fn comprar(saldo: u64, precio: u64) -> str {
    let alcanza: bool = saldo >= precio
    if alcanza { "Comprado" } else { "No alcanza" }
}
```

Explicación: Primero se guarda si alcanza, y el `if` de la última línea da el valor que la función devuelve.

Pista: Lo que se devuelve va al final, antes de la llave.

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Qué muestra este código con la clave 1111?**

```python
let clave: u64 = 1111
if clave != 1234 {
    std.sys.Stdio.write_out("Incorrecta\n")?
} else {
    std.sys.Stdio.write_out("Correcta\n")?
}
```

- **[correcta]** Incorrecta
- Correcta
- 1111
- Nada

Explicación: `!=` pregunta si son distintos: 1111 es distinto de 1234, así que muestra Incorrecta.

Pista: `!=` es distinto.

*Alternativo, escribir la respuesta*

**2. ¿Qué muestra este código? Escribilo tal cual.**

```python
let a: u64 = 3
let b: u64 = 3
let iguales: bool = a == b
std.sys.Stdio.write_out("$iguales\n")?
```

Respuesta exacta: `true`

Explicación: `a == b` compara: los dos valen 3, así que da `true`.

Pista: ¿Son iguales?

*Alternativo, completar*

**3. Completá la palabra del otro camino.**

```python
let hora: u64 = 15
if hora < 12 {
    std.sys.Stdio.write_out("Buen día\n")?
} ___ {
    std.sys.Stdio.write_out("Buenas tardes\n")?
}
```

Piezas correctas, en orden: `else`. De más: `elif`, `otherwise`.

Explicación: El otro camino de un `if` va con `else`. `elif` es de otro lenguaje.

Pista: Es la misma palabra de la tarjeta.

*Alternativo, clasificar*

**4. Con x igual a 5, clasificá cada línea: ¿compila o no compila?**

- `if x > 3 { x = 0 }`: **Compila**
- `if x > 3 x = 0`: **No compila**
- `if x = 3 { x = 0 }`: **No compila**
- `if x == 3 { x = 0 } else { x = 1 }`: **Compila**
- `if x > "3" { x = 0 }`: **No compila**

Explicación: Las llaves son obligatorias, para comparar va `==` y no se compara un número con un texto.

Pista: Fijate en las llaves, el signo y los tipos.

*Alternativo, elegir*

**5. ¿Qué quiere decir `||` en una condición?**

- **[correcta]** O: alcanza con que se cumpla una.
- Y: se tienen que cumplir las dos.
- No: da vuelta el resultado.
- Igual a.

Explicación: `||` es **o**: la condición se cumple si se cumple al menos una de las dos partes.

Pista: Es el contrario de `&&` en cuanto a exigencia.

*Alternativo, verdadero o falso*

**6. Este código muestra Aprobado.**

```python
let nota: u64 = 5
if nota >= 6 {
    std.sys.Stdio.write_out("Aprobado\n")?
} else {
    std.sys.Stdio.write_out("Desaprobado\n")?
}
```

Respuesta: **Falso**

Explicación: La nota es 5, que no es mayor o igual que 6: se ejecuta el `else` y muestra Desaprobado.

Pista: ¿5 es mayor o igual que 6?

*Alternativo, unir con flechas*

**7. Uní cada signo de comparación con lo que pregunta.**

- `==` con Igual a
- `!=` con Distinto de
- `>=` con Mayor o igual que
- `<` con Menor que

Explicación: Los que tienen dos signos llevan el igual al final: `>=`, `<=`, `!=`.

Pista: Empezá por el igual.

*Alternativo, ordenar*

**8. Ordená las líneas para que el código muestre 7 es impar.**

Orden correcto:

```python
let n: u64 = 7
let tipo: str = if n % 2 == 0 { "par" } else { "impar" }
let mensaje: str = "$n es $tipo"
std.sys.Stdio.write_out("$mensaje\n")?
```

Explicación: Cada línea usa lo de la anterior: el número, el tipo, el mensaje y al final se muestra.

Pista: No se puede usar una variable antes de crearla.

### bl1-06 · Bucles: for, while y loop

Repetís tareas con for sobre rangos, acumulás resultados, usás while y break, y conocés loop, el bucle con estado propio de Blood.

#### Tarjeta: for con rangos

Un `for` repite un bloque una vez por cada valor de un rango:

- `0..5` va de 0 a 4: el final **no** se incluye;
- `1..=5` va de 1 a 5: con `=` el final se incluye.

En cada vuelta, la variable del `for`, acá `i`, tiene el valor que toca.

```blood
for i in 1..=3 {
    std.sys.Stdio.write_out("Vuelta $i\n")?
}
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
for i in 0..4 {
    std.sys.Stdio.write_out("$i ")?
}
std.sys.Stdio.write_out("\n")?
```

- **[correcta]** `0 1 2 3`
- `0 1 2 3 4`
- `1 2 3 4`
- `1 2 3`

Explicación: `0..4` empieza en 0 y no incluye el 4: da 0, 1, 2 y 3.

Pista: El final del rango no se incluye.

*Ejercicio, completar*

**2. Completá el rango para que muestre del 1 al 5, los dos incluidos.**

```python
for i in 1___5 {
    std.sys.Stdio.write_out("$i ")?
}
std.sys.Stdio.write_out("\n")?
```

Piezas correctas, en orden: `..=`. De más: `..`, `to`.

Explicación: Con `..=` el final se incluye: `1..=5` da 1, 2, 3, 4 y 5. Con `..` el 5 quedaría afuera.

Pista: Tiene que incluir el 5.

#### Tarjeta: Acumular en una variable

Para sumar o contar con un bucle se usa una variable creada **antes** del `for`, que cambia en cada vuelta. Al terminar, tiene el resultado.

Por ejemplo, la suma del 1 al 100 da 5050.

```blood
let total: u64 = 0
for i in 1..=100 {
    total = total + i
}
std.sys.Stdio.write_out("$total\n")?
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código que suma en un bucle?**

```python
let total: u64 = 0
for i in 1..=4 {
    total = total + i
}
std.sys.Stdio.write_out("$total\n")?
```

- **[correcta]** 10
- 4
- 15
- 6

Explicación: Suma 1, 2, 3 y 4: da 10.

Pista: Sumá los números del 1 al 4.

*Ejercicio, ordenar*

**4. Ordená las líneas para que el código muestre 6, la suma del 1 al 3.**

Orden correcto:

```python
let total: u64 = 0
for i in 1..=3 {
    total = total + i
}
std.sys.Stdio.write_out("$total\n")?
```

Explicación: La variable se crea antes del bucle, adentro se suma y se muestra después, una sola vez.

Pista: Se muestra cuando el bucle terminó.

#### Tarjeta: while y break

Un `while` repite **mientras** la condición se cumpla. Sirve cuando no sabés cuántas vueltas hacen falta.

Con `break` se sale del bucle en el momento.

> **Ojo:** si la condición nunca deja de cumplirse, el bucle no termina. Algo adentro tiene que cambiarla.

```blood
let n: u64 = 1
while n < 50 {
    n = n * 2
}
std.sys.Stdio.write_out("$n\n")?
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código con while?**

```python
let n: u64 = 1
while n < 10 {
    n = n * 2
}
std.sys.Stdio.write_out("$n\n")?
```

- **[correcta]** 16
- 10
- 8
- 32

Explicación: n pasa por 1, 2, 4, 8 y 16. Con 16 la condición ya no se cumple y el bucle termina.

Pista: Duplicá hasta pasar 10.

*Ejercicio, completar*

**6. Completá con el bucle que repite mientras se cumpla la condición.**

```python
let intentos: u64 = 0
___ intentos < 3 {
    intentos = intentos + 1
}
std.sys.Stdio.write_out("$intentos\n")?
```

Piezas correctas, en orden: `while`. De más: `for`, `loop`.

Explicación: `while` repite mientras la condición sea verdadera. `for` recorre un rango.

Pista: En inglés, mientras se dice *while*.

#### Tarjeta: loop con estado

Blood tiene un bucle propio: `loop` con **estado**. Entre paréntesis van sus variables con el valor inicial; `continue(...)` pasa a la próxima vuelta con los valores nuevos, y `break` termina y da el resultado.

Este calcula 1 por 2 por 3 por 4.

```blood
let r: u64 = loop (i: u64 = 1, acc: u64 = 1) {
    if i > 4 { break acc }
    continue(i + 1, acc * i)
}
std.sys.Stdio.write_out("$r\n")?
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código con loop?**

```python
let s: u64 = loop (i: u64 = 0, acc: u64 = 0) {
    if i > 3 { break acc }
    continue(i + 1, acc + i)
}
std.sys.Stdio.write_out("$s\n")?
```

- **[correcta]** 6
- 3
- 10
- 0

Explicación: Suma 0, 1, 2 y 3. Cuando `i` pasa de 3, `break acc` termina con 6.

Pista: Seguí las vueltas: `acc` suma cada `i`.

*Ejercicio, verdadero o falso*

**8. Este código muestra 3.**

```python
let ultimo: u64 = 0
for i in 0..3 {
    ultimo = i
}
std.sys.Stdio.write_out("$ultimo\n")?
```

Respuesta: **Falso**

Explicación: `0..3` no incluye el 3: la última vuelta tiene `i` igual a 2, así que muestra 2.

Pista: ¿El rango incluye el final?

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Qué muestra este código con el rango 2..5?**

```python
for i in 2..5 {
    std.sys.Stdio.write_out("$i ")?
}
std.sys.Stdio.write_out("\n")?
```

- **[correcta]** `2 3 4`
- `2 3 4 5`
- `3 4 5`
- `2 5`

Explicación: Empieza en 2 y no incluye el 5: 2, 3 y 4.

Pista: El final no se incluye.

*Alternativo, escribir la respuesta*

**2. ¿Qué muestra este código? Escribilo tal cual.**

```python
let n: u64 = 3
while n > 0 {
    std.sys.Stdio.write_out("$n ")?
    n = n - 1
}
std.sys.Stdio.write_out("\n")?
```

Respuesta exacta: `3 2 1`

Explicación: Empieza en 3 y resta uno por vuelta. Cuando llega a 0 la condición ya no se cumple.

Pista: Es una cuenta regresiva.

*Alternativo, completar*

**3. Completá la palabra que sale del bucle cuando `n` llega a 4.**

```python
let n: u64 = 0
while true {
    n = n + 1
    if n == 4 { ___ }
}
std.sys.Stdio.write_out("$n\n")?
```

Piezas correctas, en orden: `break`. De más: `stop`, `exit`.

Explicación: `break` sale del bucle en el momento. `stop` y `exit` no existen en Blood.

Pista: En inglés, romper es *break*.

*Alternativo, clasificar*

**4. Con n igual a 3, clasificá cada bucle: ¿compila o no compila?**

- `for i in 0..n { }`: **Compila**
- `for i in 1..=n { }`: **Compila**
- `for i in 0..n do { }`: **No compila**
- `for (i = 0; i < n; i++) { }`: **No compila**
- `while n > 5 { }`: **Compila**

Explicación: `for` va con `in` y un rango, sin `do` y sin la forma de tres partes de otros lenguajes.

Pista: Fijate en `in` y en el rango.

*Alternativo, unir con flechas*

**5. Uní cada palabra de los bucles con lo que hace.**

- `for` con Recorre un rango
- `while` con Repite mientras se cumpla algo
- `break` con Sale del bucle
- `continue` con Pasa a la próxima vuelta de loop

Explicación: `for` y `while` repiten; `break` sale; en `loop`, `continue(...)` pasa a la próxima vuelta con valores nuevos.

Pista: Empezá por el que sale.

*Alternativo, elegir*

**6. ¿Qué muestra este código que filtra los pares?**

```python
for i in 1..=6 {
    if i % 2 == 0 {
        std.sys.Stdio.write_out("$i ")?
    }
}
std.sys.Stdio.write_out("\n")?
```

- **[correcta]** `2 4 6`
- `1 3 5`
- `2 4`
- `1 2 3 4 5 6`

Explicación: Recorre del 1 al 6 y solo escribe los que dejan resto 0 al dividir por 2: 2, 4 y 6.

Pista: Son los que dan resto 0.

*Alternativo, ordenar*

**7. Ordená las líneas para que el código cuente los pares del 1 al 6 y muestre 3.**

Orden correcto:

```python
let pares: u64 = 0
for i in 1..=6 {
    if i % 2 == 0 { pares = pares + 1 }
}
std.sys.Stdio.write_out("$pares\n")?
```

Explicación: El contador se crea antes, el bucle suma uno por cada par y al final se muestra.

Pista: El contador va antes del bucle.

*Alternativo, verdadero o falso*

**8. Este código muestra 24.**

```python
let n: u64 = 3
while n < 20 {
    n = n * 2
}
std.sys.Stdio.write_out("$n\n")?
```

Respuesta: **Verdadero**

Explicación: n pasa por 3, 6, 12 y 24. Con 24 ya no es menor que 20, el bucle termina y muestra 24.

Pista: Duplicá desde 3 hasta pasar 20.

## Unidad: Listas, Option y tipos propios

### bl1-07 · Listas con Vec

Guardás varios valores en una lista Vec, los leés por posición, agregás, cambiás y sacás elementos, los recorrés con for y evitás posiciones que no existen.

#### Tarjeta: Una lista: Vec

Un `Vec` guarda varios valores del mismo tipo, en orden: `let precios: Vec<u64> = [100, 250, 80]`. Para textos es `Vec<str>`.

Cada valor tiene una **posición**, que empieza en 0: `precios[0]` es el primero. Y `.len()` dice cuántos hay.

```blood
let precios: Vec<u64> = [100, 250, 80]
let primero: u64 = precios[0]
let cantidad: u64 = precios.len()
std.sys.Stdio.write_out("$primero y $cantidad\n")?
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código con una lista de frutas?**

```python
let frutas: Vec<str> = ["pera", "uva", "kiwi"]
std.sys.Stdio.write_out("${frutas[1]}\n")?
```

- **[correcta]** uva
- pera
- kiwi
- frutas[1]

Explicación: Las posiciones empiezan en 0: la 0 es pera y la 1 es uva.

Pista: La primera posición es la 0.

*Ejercicio, completar*

**2. Completá con el método que dice cuántos elementos tiene la lista.**

```python
let frutas: Vec<str> = ["pera", "uva", "kiwi"]
let cantidad: u64 = frutas.___()
std.sys.Stdio.write_out("$cantidad\n")?
```

Piezas correctas, en orden: `len`. De más: `size`, `count`.

Explicación: `.len()` da la cantidad de elementos: acá, 3.

Pista: Es el mismo método que en los textos.

#### Tarjeta: Agregar, cambiar y sacar

Una lista se puede modificar:

- `.push(x)` agrega al final;
- `v[1] = 300` cambia el valor de una posición;
- `.pop()` saca el último. Como la lista puede estar vacía, se escribe `v.pop() ?? 0`: si no hay nada que sacar, da 0.

Con `$` se muestra la lista entera, entre corchetes.

```blood
let precios: Vec<u64> = [100, 250, 80]
precios.push(40)
precios[1] = 300
let ultimo: u64 = precios.pop() ?? 0
std.sys.Stdio.write_out("$precios y saqué $ultimo\n")?
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código después del push?**

```python
let v: Vec<u64> = [1, 2]
v.push(3)
std.sys.Stdio.write_out("$v\n")?
```

- **[correcta]** `[1, 2, 3]`
- `[3, 1, 2]`
- `[1, 2]`
- `[1, 2, 3, 3]`

Explicación: `.push` agrega al final, así que el 3 queda último.

Pista: Se agrega al final.

*Ejercicio, ordenar*

**4. Ordená las líneas para que el código muestre [7, 4, 6].**

Orden correcto:

```python
let notas: Vec<u64> = [7, 4]
notas.push(9)
notas[2] = 6
std.sys.Stdio.write_out("$notas\n")?
```

Explicación: La posición 2 existe recién después del `push`: primero se agrega el 9 y después se cambia por 6.

Pista: No se puede cambiar una posición que todavía no existe.

#### Tarjeta: Recorrer una lista

Con `for x in lista` el bucle da una vuelta por cada elemento, en orden. Es la forma más común de sumar, contar o buscar.

Si además necesitás la posición, recorré el rango `0..lista.len()` y leé `lista[i]`.

```blood
let gastos: Vec<u64> = [1200, 800, 500]
let total: u64 = 0
for g in gastos {
    total = total + g
}
std.sys.Stdio.write_out("$total\n")?
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código que recorre la lista?**

```python
let v: Vec<u64> = [5, 10, 15]
let suma: u64 = 0
for x in v {
    suma = suma + x
}
std.sys.Stdio.write_out("$suma\n")?
```

- **[correcta]** 30
- 15
- 3
- 51015

Explicación: El bucle suma cada elemento: 5 más 10 más 15 da 30.

Pista: Sumá los tres números.

*Ejercicio, completar*

**6. Completá la palabra que va en el for.**

```python
let precios: Vec<u64> = [300, 200]
let total: u64 = 0
for p ___ precios {
    total = total + p
}
std.sys.Stdio.write_out("$total\n")?
```

Piezas correctas, en orden: `in`. De más: `of`, `from`.

Explicación: El `for` se escribe con `in`: `for p in precios`, para cada `p` de la lista.

Pista: Es la misma palabra que con los rangos.

#### Tarjeta: Posiciones que no existen

En una lista de 3 elementos, las posiciones son 0, 1 y 2. Leer `v[3]` compila, pero el programa se corta con `bounds_check`.

Para leer sin riesgo se usa `.get(i)` con un valor por si no existe: `v.get(3) ?? 0`. Y `.contains(x)` dice si un valor está en la lista.

```blood
let v: Vec<u64> = [4, 8, 15]
let x: u64 = v.get(3) ?? 0
let hay: bool = v.contains(8)
std.sys.Stdio.write_out("$x $hay\n")?
```

*Ejercicio, elegir*

**7. ¿Qué pasa con este código?**

```python
let v: Vec<u64> = [1, 2, 3]
let x: u64 = v[3]
std.sys.Stdio.write_out("$x\n")?
```

- **[correcta]** Se corta con `bounds_check`.
- Muestra 3.
- Muestra 0.
- El compilador lo rechaza.

Explicación: La lista tiene las posiciones 0, 1 y 2. La 3 no existe, y el programa se corta con `bounds_check`.

Pista: ¿Qué posiciones tiene una lista de tres?

*Ejercicio, escribir la respuesta*

**8. ¿Qué muestra este código? Escribí el número.**

```python
let v: Vec<u64> = [4, 8]
let x: u64 = v.get(5) ?? 0
std.sys.Stdio.write_out("$x\n")?
```

Respuesta exacta: `0`

Explicación: La posición 5 no existe, así que `.get(5)` no da nada y `??` da el 0.

Pista: ¿Existe la posición 5 en una lista de dos?

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Qué muestra este código que junta dos letras?**

```python
let letras: Vec<str> = ["a", "b", "c"]
std.sys.Stdio.write_out("${letras[0]}${letras[2]}\n")?
```

- **[correcta]** ac
- ab
- bc
- a c

Explicación: La posición 0 es a y la 2 es c. Se escriben pegadas: ac.

Pista: Las posiciones empiezan en 0.

*Alternativo, completar*

**2. Completá con el método que agrega a Caro al final.**

```python
let nombres: Vec<str> = ["Ana", "Beto"]
nombres.___("Caro")
std.sys.Stdio.write_out("$nombres\n")?
```

Piezas correctas, en orden: `push`. De más: `add`, `append`.

Explicación: `.push` agrega un elemento al final de la lista.

Pista: Es el mismo método que agrega texto.

*Alternativo, escribir la respuesta*

**3. ¿Qué muestra este código? Escribilo tal cual.**

```python
let v: Vec<u64> = [3, 1, 2]
v.sort()
std.sys.Stdio.write_out("$v\n")?
```

Respuesta exacta: `[1, 2, 3]`

Explicación: `.sort()` ordena la lista de menor a mayor.

Pista: *Sort* es ordenar.

*Alternativo, clasificar*

**4. Clasificá cada línea: ¿compila o no compila?**

- `let v: Vec<u64> = [1, 2, 3]`: **Compila**
- `let v: Vec<u64> = [1, "dos"]`: **No compila**
- `let v: Vec<str> = ["a", "b"]`: **Compila**
- `let v: Vec<u64> = (1, 2)`: **No compila**
- `let v: Vec<u64> = []`: **Compila**

Explicación: Una lista va entre corchetes y todos sus elementos son del mismo tipo. También puede empezar vacía.

Pista: Fijate en los corchetes y en los tipos.

*Alternativo, elegir*

**5. ¿Qué muestra este código que saca de una lista vacía?**

```python
let v: Vec<u64> = []
let x: u64 = v.pop() ?? 0
std.sys.Stdio.write_out("$x\n")?
```

- **[correcta]** 0
- Se corta con `bounds_check`.
- El compilador lo rechaza.
- Nada.

Explicación: La lista está vacía: `.pop()` no tiene qué sacar y `??` da el 0.

Pista: ¿Para qué está el `??`?

*Alternativo, verdadero o falso*

**6. Este código muestra true.**

```python
let v: Vec<u64> = [2, 4, 6]
let tiene: bool = v.contains(3)
std.sys.Stdio.write_out("$tiene\n")?
```

Respuesta: **Falso**

Explicación: La lista tiene 2, 4 y 6: el 3 no está, así que `.contains(3)` da `false`.

Pista: ¿Está el 3 en la lista?

*Alternativo, unir con flechas*

**7. Uní cada método de las listas con lo que hace.**

- `push` con Agrega al final
- `pop` con Saca el último
- `len` con Dice cuántos hay
- `contains` con Dice si un valor está

Explicación: Son los métodos de las tarjetas: se escriben después de un punto, como `v.len()`.

Pista: Empezá por el que cuenta.

*Alternativo, ordenar*

**8. Ordená las líneas para que el código muestre 15, la suma de la lista.**

Orden correcto:

```python
let v: Vec<u64> = [3, 5, 7]
let suma: u64 = v[0]
for i in 1..v.len() {
    suma = suma + v[i]
}
std.sys.Stdio.write_out("$suma\n")?
```

Explicación: La suma empieza con el primer elemento y el bucle agrega los demás, desde la posición 1.

Pista: La suma empieza con `v[0]`.

### bl1-08 · Option: cuando puede no haber valor

Usás Option para los resultados que pueden faltar: devolvés .Some o .None, das un valor por si no hay, preguntás con is y cubrís los dos casos con match.

#### Tarjeta: Option: algo o nada

Algunas respuestas pueden faltar: buscar algo que no está, pedir el primero de una lista vacía. Para eso está `Option<T>`:

- `.Some(valor)` cuando hay un valor;
- `.None` cuando no hay.

En Blood no existe el valor nulo de otros lenguajes. Si algo puede faltar, el tipo lo dice, y el compilador te obliga a pensar en los dos casos.

```blood
fn mitad_exacta(n: u64) -> Option<u64> {
    if n % 2 == 0 { .Some(n / 2) } else { .None }
}
```

*Ejercicio, elegir*

**1. ¿Qué devuelve `mitad_exacta(7)`?**

```python
fn mitad_exacta(n: u64) -> Option<u64> {
    if n % 2 == 0 { .Some(n / 2) } else { .None }
}
```

- **[correcta]** `.None`
- `.Some(3)`
- `.Some(4)`
- `.Some(7)`

Explicación: 7 no es par, así que la función va por el `else` y devuelve `.None`.

Pista: ¿7 es par?

*Ejercicio, completar*

**2. Completá el tipo que devuelve la función, que puede no tener valor.**

```python
fn primero(v: Vec<u64>) -> ___<u64> {
    if v.len() == 0 { return .None }
    .Some(v[0])
}
```

Piezas correctas, en orden: `Option`. De más: `Maybe`, `Vec`.

Explicación: Un resultado que puede faltar es un `Option`: `.Some(v[0])` si hay, `.None` si la lista está vacía.

Pista: Es el tipo de esta lección.

#### Tarjeta: Un valor por si no hay

Para usar lo que hay adentro de un `Option`, lo más simple es `??`: da el valor si hay, o el de la derecha si es `.None`.

`mitad_exacta(10) ?? 0` da 5, y `mitad_exacta(7) ?? 0` da 0. El mismo `??` sirve con `.pop()` y `.get()` de las listas.

```blood
fn mitad_exacta(n: u64) -> Option<u64> {
    if n % 2 == 0 { .Some(n / 2) } else { .None }
}

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let a: u64 = mitad_exacta(10) ?? 0
    let b: u64 = mitad_exacta(7) ?? 0
    std.sys.Stdio.write_out("$a y $b\n")?
}
```

*Ejercicio, elegir*

**3. ¿Qué da `mitad_exacta(9) ?? 0`?**

```python
fn mitad_exacta(n: u64) -> Option<u64> {
    if n % 2 == 0 { .Some(n / 2) } else { .None }
}
```

- **[correcta]** 0
- 4
- 4.5
- 9

Explicación: 9 no es par: la función da `.None` y `??` da el valor de la derecha, 0.

Pista: ¿Hay mitad exacta de 9?

*Ejercicio, escribir la respuesta*

**4. ¿Qué da `mitad_exacta(12) ?? 0`? Escribí el número.**

```python
fn mitad_exacta(n: u64) -> Option<u64> {
    if n % 2 == 0 { .Some(n / 2) } else { .None }
}
```

Respuesta exacta: `6`

Explicación: 12 es par: la función da `.Some(6)` y `??` saca el 6.

Pista: ¿12 es par?

#### Tarjeta: Preguntar con is

Con `if r is .Some(v)` preguntás si hay un valor y, si hay, lo guardás en `v` para usarlo dentro de las llaves. Afuera, `v` no existe.

Sirve cuando querés hacer algo solo si hay valor, sin inventar uno por defecto.

```blood
fn buscar(nombres: Vec<str>, quien: str) -> Option<u64> {
    for i in 0..nombres.len() {
        if nombres[i] == quien { return .Some(i) }
    }
    .None
}

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let r = buscar(["Ana", "Beto"], "Beto")
    if r is .Some(i) {
        std.sys.Stdio.write_out("Está en la posición $i\n")?
    }
}
```

*Ejercicio, completar*

**5. Completá la palabra que pregunta si hay un valor.**

```python
let r: Option<u64> = .Some(2)
if r ___ .Some(i) {
    std.sys.Stdio.write_out("Encontrado en $i\n")?
}
```

Piezas correctas, en orden: `is`. De más: `==`, `=`.

Explicación: `if r is .Some(i)` pregunta por el caso y guarda el valor en `i`.

Pista: Es una palabra de dos letras.

*Ejercicio, elegir*

**6. ¿Qué muestra este código con un Option vacío?**

```python
let r: Option<u64> = .None
if r is .Some(v) {
    std.sys.Stdio.write_out("vale $v\n")?
} else {
    std.sys.Stdio.write_out("vacío\n")?
}
```

- **[correcta]** vacío
- vale 0
- vale
- Nada: no compila.

Explicación: `r` es `.None`, así que no es `.Some`: se ejecuta el `else`.

Pista: ¿`r` tiene un valor?

#### Tarjeta: match para los dos casos

`match` mira un valor y elige el camino de su caso. Con un `Option`, un camino para `.Some(v)` y otro para `.None`. Como `if`, da un valor.

> **Ojo:** `match` tiene que cubrir **todos** los casos. Si falta uno, el compilador lo rechaza con `non_exhaustive_match`.

```blood
let r: Option<u64> = .Some(8)
let msg: str = match r {
    .Some(v) => "vale $v",
    .None => "no hay",
}
std.sys.Stdio.write_out("$msg\n")?
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código con match?**

```python
let r: Option<u64> = .None
let msg: str = match r {
    .Some(v) => "vale $v",
    .None => "no hay",
}
std.sys.Stdio.write_out("$msg\n")?
```

- **[correcta]** no hay
- vale 3
- vale v
- 3

Explicación: `r` es `.None`: el `match` toma el segundo camino y da no hay.

Pista: ¿Qué caso es `r`?

*Ejercicio, verdadero o falso*

**8. Este código compila.**

```python
let r: Option<u64> = .Some(8)
let msg: str = match r {
    .Some(v) => "vale $v",
}
```

Respuesta: **Falso**

Explicación: Falta el caso `.None`: `match` tiene que cubrir todos, y el compilador lo rechaza con `non_exhaustive_match`.

Pista: ¿Están los dos casos?

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Qué da `buscar(["Ana", "Beto"], "Dani") ?? 99`?**

```python
fn buscar(nombres: Vec<str>, quien: str) -> Option<u64> {
    for i in 0..nombres.len() {
        if nombres[i] == quien { return .Some(i) }
    }
    .None
}
```

- **[correcta]** 99
- 0
- 2
- Dani

Explicación: Dani no está en la lista: `buscar` da `.None` y `??` da el 99.

Pista: ¿Está Dani en la lista?

*Alternativo, completar*

**2. Completá el caso que devuelve la posición encontrada.**

```python
fn buscar(nombres: Vec<str>, quien: str) -> Option<u64> {
    for i in 0..nombres.len() {
        if nombres[i] == quien { return .___(i) }
    }
    .None
}
```

Piezas correctas, en orden: `Some`. De más: `None`, `Ok`.

Explicación: Cuando encuentra el nombre, devuelve `.Some(i)`, con la posición adentro.

Pista: Es el caso que tiene un valor.

*Alternativo, escribir la respuesta*

**3. ¿Qué da `primero([]) ?? 5`? Escribí el número.**

```python
fn primero(v: Vec<u64>) -> Option<u64> {
    if v.len() == 0 { return .None }
    .Some(v[0])
}
```

Respuesta exacta: `5`

Explicación: La lista está vacía: `primero` da `.None` y `??` da el 5.

Pista: ¿Hay un primero en una lista vacía?

*Alternativo, clasificar*

**4. Con r igual a .Some(3), clasificá cada línea: ¿compila o no compila?**

- `let a: u64 = r ?? 0`: **Compila**
- `let b: u64 = r`: **No compila**
- `let c: Option<u64> = .None`: **Compila**
- `let d: Option<u64> = None`: **No compila**
- `let e: Option<u64> = .Some("tres")`: **No compila**

Explicación: Un `Option` no es un número: hace falta `??`. Los casos van con punto, `.None`, y adentro va el tipo correcto.

Pista: Fijate en el `??`, el punto y el tipo.

*Alternativo, unir con flechas*

**5. Uní cada pieza de Option con lo que hace.**

- `.Some(x)` con Hay un valor
- `.None` con No hay valor
- `is` con Pregunta si es un caso
- `match` con Cubre todos los casos

Explicación: Con `.Some` y `.None` se arma un `Option`; con `is` y `match` se mira qué caso es.

Pista: Empezá por el que no tiene valor.

*Alternativo, elegir*

**6. ¿Por qué rechaza el compilador este match?**

```python
let r: Option<u64> = .None
let msg: str = match r {
    .Some(v) => "vale $v",
}
```

- **[correcta]** Porque falta el caso `.None`.
- Porque falta `return`.
- Porque `msg` ya existe.
- Porque un `match` no puede dar un texto.

Explicación: `match` tiene que cubrir todos los casos de un `Option`: acá falta `.None`.

Pista: Contá los casos.

*Alternativo, ordenar*

**7. Ordená las líneas de la función para que devuelva el primero, o .None si la lista está vacía.**

Orden correcto:

```python
fn primero(v: Vec<u64>) -> Option<u64> {
    if v.len() == 0 { return .None }
    .Some(v[0])
}
```

Explicación: Primero se descarta la lista vacía con `return`, y la última línea devuelve el primero.

Pista: Lo que se devuelve al final va antes de la llave.

*Alternativo, verdadero o falso*

**8. Este código muestra 7.**

```python
let r: Option<u64> = .Some(7)
let x: u64 = r ?? 0
std.sys.Stdio.write_out("$x\n")?
```

Respuesta: **Verdadero**

Explicación: `r` es `.Some(7)`: `??` saca el 7 y el 0 no se usa.

Pista: ¿`r` tiene valor?

### bl1-09 · Structs y métodos

Creás tus propios tipos con struct, usás valores por defecto, escribís métodos que leen y cambian sus datos, y los mostrás y comparás con @derive.

#### Tarjeta: Tu propio tipo con struct

Un `struct` junta varios datos en un tipo nuevo. Cada **campo** tiene nombre y tipo.

Para crear un valor se escriben todos los campos entre llaves, y para leer uno se usa el punto: `p.precio`. Como con cualquier `let`, un campo se puede cambiar: `p.precio = 3500`.

```blood
struct Producto { nombre: str, precio: u64 }

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let p = Producto { nombre: "Yerba", precio: 3200 }
    p.precio = 3500
    std.sys.Stdio.write_out("${p.nombre}: ${p.precio}\n")?
}
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código con un struct?**

```python
struct Alumno { nombre: str, nota: u64 }

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let a = Alumno { nombre: "Lía", nota: 8 }
    std.sys.Stdio.write_out("${a.nombre} tiene ${a.nota}\n")?
}
```

- **[correcta]** Lía tiene 8
- Alumno tiene 8
- a.nombre tiene a.nota
- Lía tiene nota

Explicación: `${a.nombre}` y `${a.nota}` leen los campos: Lía y 8.

Pista: Cada `${}` pone el valor de un campo.

*Ejercicio, completar*

**2. Completá el campo que cambia para que el pan cueste 1000.**

```python
struct Producto { nombre: str, precio: u64 }

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let p = Producto { nombre: "Pan", precio: 900 }
    p.___ = 1000
    std.sys.Stdio.write_out("${p.nombre}: ${p.precio}\n")?
}
```

Piezas correctas, en orden: `precio`. De más: `nombre`, `valor`.

Explicación: El precio está en el campo `precio`: `p.precio = 1000`.

Pista: Es el campo con el número.

#### Tarjeta: Valores por defecto

Un campo puede tener un valor por defecto, escrito en el `struct`: `cantidad: u64 = 1`. Al crear el valor, si no lo das, toma ese.

Y con `..otro` se copian los campos que faltan desde otro valor: `Pedido { item: "té", ..a }`.

```blood
struct Pedido { item: str, cantidad: u64 = 1 }

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let a = Pedido { item: "café" }
    let b = Pedido { item: "medialuna", cantidad: 6 }
    std.sys.Stdio.write_out("${a.cantidad} y ${b.cantidad}\n")?
}
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código que no da la cantidad?**

```python
struct Pedido { item: str, cantidad: u64 = 1 }

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let p = Pedido { item: "café" }
    std.sys.Stdio.write_out("${p.cantidad}\n")?
}
```

- **[correcta]** 1
- 0
- café
- Nada: no compila.

Explicación: No se dio la cantidad, así que toma el valor por defecto del `struct`: 1.

Pista: Mirá el `= 1` del campo.

*Ejercicio, escribir la respuesta*

**4. ¿Qué muestra este código? Escribilo tal cual.**

```python
struct Pedido { item: str, cantidad: u64 = 1 }

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let a = Pedido { item: "café", cantidad: 4 }
    let b = Pedido { item: "té", ..a }
    std.sys.Stdio.write_out("${b.item} ${b.cantidad}\n")?
}
```

Respuesta exacta: `té 4`

Explicación: `b` tiene su propio `item`, té, y copia de `a` la cantidad que falta: 4.

Pista: `..a` completa lo que falta con los datos de `a`.

#### Tarjeta: Métodos

Un **método** es una función de un tipo: se escribe `fn Producto.con_iva(p: Producto)` y se llama con punto, `p.con_iva()`.

Para que un método cambie el valor, su primer parámetro lleva `mut`, como `depositar`. Al llamarlo no hace falta escribir nada más.

```blood
struct Cuenta { titular: str, saldo: u64 = 0 }

fn Cuenta.depositar(mut c: Cuenta, monto: u64) {
    c.saldo = c.saldo + monto
}

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let c = Cuenta { titular: "Ana" }
    c.depositar(500)
    c.depositar(250)
    std.sys.Stdio.write_out("${c.titular}: ${c.saldo}\n")?
}
```

*Ejercicio, elegir*

**5. ¿Qué muestra este programa que usa el método `con_iva`?**

```python
struct Producto { nombre: str, precio: u64 }

fn Producto.con_iva(p: Producto) -> u64 {
    p.precio * 121 / 100
}
```

- **[correcta]** 1210
- 1000
- 121
- 210

Explicación: El método multiplica el precio por 121 y divide por 100: 1000 con el 21 % es 1210.

Pista: Es el precio con el 21 % agregado.

*Ejercicio, completar*

**6. Completá para que el método pueda cambiar el saldo.**

```python
struct Cuenta { titular: str, saldo: u64 = 0 }

fn Cuenta.depositar(___ c: Cuenta, monto: u64) {
    c.saldo = c.saldo + monto
}
```

Piezas correctas, en orden: `mut`. De más: `move`, `let`.

Explicación: Para que un método cambie el valor, su primer parámetro lleva `mut`.

Pista: Es la palabra de la tarjeta.

#### Tarjeta: Mostrar y comparar

Con `@derive(Show)` antes del `struct`, el valor entero se puede mostrar con `$`. Con `@derive(Eq)` se puede comparar con `==`.

> **Ojo:** `"$p.x"` no muestra el campo: muestra `p` entero y después el texto `.x`. Para un campo va `"${p.x}"`.

```blood
@derive(Show, Eq) struct Punto { x: i64, y: i64 }

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let p = Punto { x: 3, y: 4 }
    let q = Punto { x: 3, y: 4 }
    let iguales: bool = p == q
    std.sys.Stdio.write_out("$p ${p.x} $iguales\n")?
}
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código con `$p.x`?**

```python
@derive(Show) struct Punto { x: i64, y: i64 }

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let p = Punto { x: 3, y: 4 }
    std.sys.Stdio.write_out("$p.x\n")?
}
```

- **[correcta]** `Punto { x: 3, y: 4 }.x`
- `3`
- `p.x`
- `Punto.x`

Explicación: `$p` termina en el nombre: muestra `p` entero y el `.x` queda como texto. Para el campo va `${p.x}`.

Pista: Releé el ojo de la tarjeta.

*Ejercicio, ordenar*

**8. Ordená las líneas para que el código muestre 12, el área de la caja después de cambiar el alto.**

Orden correcto:

```python
let c = Caja { ancho: 2, alto: 5 }
c.alto = 6
let a: u64 = c.area()
std.sys.Stdio.write_out("$a\n")?
```

Explicación: Se crea la caja, se cambia el alto a 6 y recién después se calcula el área: 2 por 6.

Pista: El área se calcula después del cambio.

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Qué muestra este código con un libro?**

```python
struct Libro { titulo: str, paginas: u64 }

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let l = Libro { titulo: "Rayuela", paginas: 600 }
    std.sys.Stdio.write_out("${l.titulo}: ${l.paginas} páginas\n")?
}
```

- **[correcta]** Rayuela: 600 páginas
- Libro: 600 páginas
- titulo: paginas
- Rayuela: paginas páginas

Explicación: Los `${}` leen los campos del libro: el título y la cantidad de páginas.

Pista: Cada `${}` pone el valor de un campo.

*Alternativo, completar*

**2. Completá con el método que calcula el precio con IVA.**

```python
struct Producto { nombre: str, precio: u64 }

fn Producto.con_iva(p: Producto) -> u64 {
    p.precio * 121 / 100
}

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let p = Producto { nombre: "Té", precio: 2000 }
    let total: u64 = p.___()
    std.sys.Stdio.write_out("$total\n")?
}
```

Piezas correctas, en orden: `con_iva`. De más: `precio`, `nombre`.

Explicación: El método se llama con punto y paréntesis: `p.con_iva()`. `precio` y `nombre` son campos, no métodos.

Pista: Es la función de `Producto`.

*Alternativo, escribir la respuesta*

**3. ¿Qué muestra este código? Escribilo tal cual.**

```python
@derive(Show) struct Punto { x: i64, y: i64 }

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let p = Punto { x: 1, y: 2 }
    std.sys.Stdio.write_out("$p\n")?
}
```

Respuesta exacta: `Punto { x: 1, y: 2 }`

Explicación: Con `@derive(Show)`, `$p` muestra el tipo y sus campos.

Pista: Se muestra el tipo con los campos entre llaves.

*Alternativo, clasificar*

**4. Con el struct Pedido de la lección, clasificá cada línea: ¿compila o no compila?**

- `let a = Pedido { item: "pan" }`: **Compila**
- `let b = Pedido { cantidad: 2 }`: **No compila**
- `let c = Pedido { item: "té", cantidad: 3 }`: **Compila**
- `let d = Pedido { item: "mate", precio: 5 }`: **No compila**
- `let e = Pedido("pan", 1)`: **No compila**

Explicación: `item` no tiene valor por defecto, así que no puede faltar. `precio` no es un campo de `Pedido`, y los valores se crean con llaves.

Pista: ¿Qué campo no puede faltar?

*Alternativo, unir con flechas*

**5. Uní cada pieza con lo que hace.**

- `struct` con Define un tipo propio
- `p.precio` con Lee un campo
- `p.con_iva()` con Llama a un método
- `@derive(Show)` con Permite mostrarlo con $

Explicación: Los campos se leen con punto; los métodos, con punto y paréntesis.

Pista: Empezá por la que define el tipo.

*Alternativo, elegir*

**6. ¿Por qué rechaza el compilador este método?**

```python
struct Cuenta { titular: str, saldo: u64 = 0 }

fn Cuenta.depositar(c: Cuenta, monto: u64) {
    c.saldo = c.saldo + monto
}
```

- **[correcta]** Porque el parámetro `c` no lleva `mut`.
- Porque falta `return`.
- Porque `saldo` no es un campo.
- Porque no se puede sumar un `u64`.

Explicación: Para cambiar `c.saldo`, el primer parámetro tiene que ser `mut c: Cuenta`.

Pista: Mirá el primer parámetro.

*Alternativo, ordenar*

**7. Ordená las líneas para que el código muestre 500 y 750.**

Orden correcto:

```python
let c = Cuenta { titular: "Ana" }
c.depositar(500)
let antes: u64 = c.saldo
c.depositar(250)
std.sys.Stdio.write_out("$antes y ${c.saldo}\n")?
```

Explicación: Después del primer depósito se guarda el saldo, 500; con el segundo llega a 750.

Pista: `antes` guarda el saldo después del primer depósito.

*Alternativo, verdadero o falso*

**8. Este código muestra true.**

```python
@derive(Eq) struct Punto { x: i64, y: i64 }

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let a = Punto { x: 1, y: 2 }
    let b = Punto { x: 1, y: 2 }
    let iguales: bool = a == b
    std.sys.Stdio.write_out("$iguales\n")?
}
```

Respuesta: **Verdadero**

Explicación: Con `@derive(Eq)`, `==` compara campo por campo: los dos puntos tienen 1 y 2.

Pista: ¿Los campos son iguales?

## Unidad: Enums, pruebas y errores

### bl1-10 · Enums y match

Definís tipos con opciones fijas con enum, cubrís cada opción con match, guardás datos dentro de una opción y sabés cuándo conviene el comodín.

#### Tarjeta: Un tipo con opciones: enum

Un `enum` define un tipo con una lista cerrada de opciones: `enum Estado { Pendiente, Enviado, Entregado }`. Un valor de ese tipo es siempre una de ellas, nunca otra cosa.

Se escribe `Estado.Enviado`, o solo `.Enviado` cuando el tipo ya se sabe, como en `let e: Estado = .Enviado`. Con `@derive(Show)` se puede mostrar con `$`.

```blood
@derive(Show) enum Estado { Pendiente, Enviado, Entregado }

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let e: Estado = .Enviado
    std.sys.Stdio.write_out("$e\n")?
}
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código con un enum?**

```python
@derive(Show) enum Clima { Sol, Nublado, Lluvia }

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let c: Clima = .Lluvia
    std.sys.Stdio.write_out("$c\n")?
}
```

- **[correcta]** `Clima.Lluvia`
- `Lluvia`
- `.Lluvia`
- `2`

Explicación: Con `@derive(Show)`, `$c` muestra el tipo, un punto y la opción: `Clima.Lluvia`.

Pista: Se muestra como en la tarjeta.

*Ejercicio, completar*

**2. Completá la palabra que define un tipo con opciones.**

```python
___ Talle { Chico, Mediano, Grande }

fn es_chico(t: Talle) -> bool {
    t is .Chico
}
```

Piezas correctas, en orden: `enum`. De más: `struct`, `match`.

Explicación: Un tipo con una lista de opciones se define con `enum`. Un `struct` junta campos, cada uno con su tipo.

Pista: Son opciones, no campos.

#### Tarjeta: match con enums

Con `match` se elige un camino para cada opción del `enum`. Como con `Option`, tiene que cubrirlas **todas**: si falta una, el compilador lo rechaza con `non_exhaustive_match`.

Eso es una ventaja: si mañana agregás una opción al `enum`, el compilador te marca cada `match` que hay que actualizar.

```blood
enum Estado { Pendiente, Enviado, Entregado }

fn texto(e: Estado) -> str {
    match e {
        .Pendiente => "Lo estamos preparando",
        .Enviado => "Va en camino",
        .Entregado => "Ya llegó",
    }
}
```

*Ejercicio, elegir*

**3. ¿Qué devuelve `texto(.Entregado)`?**

```python
enum Estado { Pendiente, Enviado, Entregado }

fn texto(e: Estado) -> str {
    match e {
        .Pendiente => "Lo estamos preparando",
        .Enviado => "Va en camino",
        .Entregado => "Ya llegó",
    }
}
```

- **[correcta]** Ya llegó
- Va en camino
- Lo estamos preparando
- Entregado

Explicación: El `match` toma el camino de `.Entregado`, que da Ya llegó.

Pista: Buscá la flecha de `.Entregado`.

*Ejercicio, verdadero o falso*

**4. Este código compila.**

```python
enum Estado { Pendiente, Enviado, Entregado }

fn texto(e: Estado) -> str {
    match e {
        .Pendiente => "Lo estamos preparando",
        .Enviado => "Va en camino",
    }
}
```

Respuesta: **Falso**

Explicación: Al `match` le falta la opción `.Entregado`, y el compilador lo rechaza con `non_exhaustive_match`.

Pista: Contá las opciones del `enum` y las del `match`.

#### Tarjeta: Opciones con datos

Una opción puede llevar datos, como un `struct`: `Tarjeta { cuotas: u64 }`. Se crea con sus valores, `.Tarjeta { cuotas: 3 }`, y en el `match` los datos se sacan por su nombre: `.Tarjeta { cuotas } => ...`.

Así cada opción tiene justo los datos que necesita: el efectivo no tiene cuotas.

```blood
enum Pago { Efectivo, Tarjeta { cuotas: u64 } }

fn recargo(p: Pago) -> u64 {
    match p {
        .Efectivo => 0,
        .Tarjeta { cuotas } => cuotas * 5,
    }
}

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let p: Pago = .Tarjeta { cuotas: 3 }
    let r: u64 = recargo(p)
    std.sys.Stdio.write_out("Recargo: $r %\n")?
}
```

*Ejercicio, elegir*

**5. ¿Qué devuelve `recargo(.Efectivo)`?**

```python
enum Pago { Efectivo, Tarjeta { cuotas: u64 } }

fn recargo(p: Pago) -> u64 {
    match p {
        .Efectivo => 0,
        .Tarjeta { cuotas } => cuotas * 5,
    }
}
```

- **[correcta]** 0
- 5
- 15
- Efectivo

Explicación: El efectivo va por el primer camino del `match`, que da 0: no tiene recargo.

Pista: Buscá la flecha de `.Efectivo`.

*Ejercicio, completar*

**6. Completá el nombre del dato que se saca de la opción.**

```python
enum Pago { Efectivo, Tarjeta { cuotas: u64 } }

fn recargo(p: Pago) -> u64 {
    match p {
        .Efectivo => 0,
        .Tarjeta { ___ } => cuotas * 5,
    }
}
```

Piezas correctas, en orden: `cuotas`. De más: `r`, `p`.

Explicación: En el `match`, los datos de la opción se sacan con el mismo nombre que tienen en el `enum`: `cuotas`.

Pista: Es el nombre del dato de `Tarjeta`.

#### Tarjeta: El comodín _

En un `match`, `_` cubre todas las opciones que no nombraste. Es cómodo cuando muchas van por el mismo camino.

> **Ojo:** con `_`, si agregás una opción nueva al `enum`, el compilador ya no te avisa en ese `match`: la opción nueva cae en `_` sin que nadie lo decida. Usalo cuando las demás opciones de verdad van todas por el mismo camino.

```blood
enum Clima { Sol, Nublado, Lluvia, Tormenta }

fn paraguas(c: Clima) -> bool {
    match c {
        .Lluvia => true,
        .Tormenta => true,
        _ => false,
    }
}
```

*Ejercicio, elegir*

**7. ¿Qué devuelve `paraguas(.Sol)`?**

```python
enum Clima { Sol, Nublado, Lluvia, Tormenta }

fn paraguas(c: Clima) -> bool {
    match c {
        .Lluvia => true,
        .Tormenta => true,
        _ => false,
    }
}
```

- **[correcta]** false
- true
- Sol
- Nada: falta el caso `.Sol`.

Explicación: `.Sol` no está nombrado, así que cae en `_`, que da `false`.

Pista: ¿Qué opciones nombra el `match`?

*Ejercicio, ordenar*

**8. Ordená las líneas para que el código muestre Total: 1030.**

Orden correcto:

```python
let p: Pago = .Tarjeta { cuotas: 6 }
let r: u64 = recargo(p)
let total: u64 = 1000 + r
std.sys.Stdio.write_out("Total: $total\n")?
```

Explicación: Cada línea usa lo de la anterior: el pago, su recargo, el total, y al final se muestra.

Pista: No se puede usar una variable antes de crearla.

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Qué muestra este código con una opción que lleva datos?**

```python
@derive(Show) enum Pago { Efectivo, Tarjeta { cuotas: u64 } }

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let p: Pago = .Tarjeta { cuotas: 3 }
    std.sys.Stdio.write_out("$p\n")?
}
```

- **[correcta]** `Pago.Tarjeta { cuotas: 3 }`
- `Tarjeta`
- `Pago.Tarjeta`
- `3`

Explicación: Con `@derive(Show)`, se muestra el tipo, la opción y sus datos entre llaves.

Pista: Se muestra todo, también los datos.

*Alternativo, clasificar*

**2. Con el enum Clima de la lección, clasificá cada línea: ¿compila o no compila?**

- `let a: Clima = .Sol`: **Compila**
- `let b: Clima = Sol`: **No compila**
- `let c: Clima = Clima.Tormenta`: **Compila**
- `let d: Clima = .Granizo`: **No compila**
- `let e: Clima = "Sol"`: **No compila**

Explicación: Las opciones se escriben con punto, `.Sol` o `Clima.Sol`, y solo valen las que el `enum` nombra.

Pista: Fijate en el punto y en las opciones del `enum`.

*Alternativo, elegir*

**3. ¿Por qué rechaza el compilador este match de talles?**

```python
enum Talle { Chico, Mediano, Grande }

fn precio(t: Talle) -> u64 {
    match t {
        .Chico => 100,
        .Mediano => 150,
    }
}
```

- **[correcta]** Porque falta la opción `.Grande`.
- Porque falta `return`.
- Porque un `match` no puede dar números.
- Porque `Talle` no tiene `@derive(Show)`.

Explicación: El `match` tiene que cubrir todas las opciones del `enum`, y acá falta `.Grande`.

Pista: Contá las opciones.

*Alternativo, escribir la respuesta*

**4. ¿Qué devuelve `recargo` con 12 cuotas? Escribí el número.**

```python
enum Pago { Efectivo, Tarjeta { cuotas: u64 } }

fn recargo(p: Pago) -> u64 {
    match p {
        .Efectivo => 0,
        .Tarjeta { cuotas } => cuotas * 5,
    }
}
```

Respuesta exacta: `60`

Explicación: Con tarjeta, el recargo es 5 por cuota: 12 por 5 da 60.

Pista: Multiplicá las cuotas por 5.

*Alternativo, completar*

**5. Completá el signo que separa cada opción de lo que da.**

```python
enum Talle { Chico, Mediano, Grande }

fn precio(t: Talle) -> u64 {
    match t {
        .Chico => 100,
        .Mediano ___ 150,
        .Grande => 200,
    }
}
```

Piezas correctas, en orden: `=>`. De más: `->`, `:`.

Explicación: En un `match`, cada camino se escribe con `=>`: la opción a la izquierda y lo que da a la derecha. `->` es para el tipo que devuelve una función.

Pista: Es una flecha hecha con un igual.

*Alternativo, verdadero o falso*

**6. Con el comodín `_` en un `match`, si agregás una opción nueva al `enum`, el compilador te avisa que falta en ese `match`.**

Respuesta: **Falso**

Explicación: El comodín cubre todo lo que no nombraste, también las opciones nuevas: por eso el compilador ya no avisa.

Pista: Releé el ojo de la última tarjeta.

*Alternativo, unir con flechas*

**7. Uní cada pieza de un enum y su match con lo que es.**

- `enum` con Define un tipo con opciones
- `.Lluvia` con Una de las opciones
- `=>` con Separa la opción de lo que da
- `_` con Cubre las opciones que faltan

Explicación: Con `enum` se definen las opciones, y en el `match` cada una va con `=>` hacia lo que da.

Pista: Empezá por la que define el tipo.

*Alternativo, ordenar*

**8. Ordená las líneas para que el código muestre Llevá paraguas.**

Orden correcto:

```python
let c: Clima = .Tormenta
let llevar: bool = paraguas(c)
let msg: str = if llevar { "Llevá paraguas" } else { "No hace falta" }
std.sys.Stdio.write_out("$msg\n")?
```

Explicación: Se elige el clima, se pregunta si hace falta paraguas, se arma el mensaje y se muestra.

Pista: Cada línea usa lo de la anterior.

### bl1-11 · Pruebas con test y assert

Escribís pruebas con test y assert, las corrés con blood test, entendés lo que muestra cuando una falla y elegís qué casos conviene probar.

#### Tarjeta: Qué es una prueba

Una **prueba** es un bloque `test` con un nombre entre comillas, que comprueba que tu código hace lo que tiene que hacer. Va en el mismo archivo que las funciones.

No es parte del programa: `blood run` no la ejecuta. Las pruebas corren con `blood test`.

```blood
fn doble(n: u64) -> u64 {
    n * 2
}

test "el doble de cuatro es ocho" {
    assert doble(4) == 8
}
```

*Ejercicio, elegir*

**1. ¿Cuál de estos assert pasa?**

```python
fn doble(n: u64) -> u64 {
    n * 2
}
```

- **[correcta]** `doble(5) == 10`
- `doble(5) == 25`
- `doble(5) == 7`
- `doble(5) != 10`

Explicación: `doble(5)` da 10, así que solo se cumple `doble(5) == 10`.

Pista: Calculá `doble(5)` primero.

*Ejercicio, completar*

**2. Completá la palabra que comprueba una condición dentro de la prueba.**

```python
fn triple(n: u64) -> u64 {
    n * 3
}

test "el triple de tres" {
    ___ triple(3) == 9
}
```

Piezas correctas, en orden: `assert`. De más: `check`, `test`.

Explicación: `assert` comprueba que la condición se cumpla; si no se cumple, la prueba falla.

Pista: Es la palabra que va adentro del bloque `test`.

#### Tarjeta: assert

`assert` recibe una condición. Si se cumple, la prueba sigue; si no, la prueba falla y `blood test` muestra los dos lados del `==`, por ejemplo `6 != 8`: a la izquierda lo que dio tu código y a la derecha lo que esperabas.

Una prueba puede tener varios `assert`, y pasa solo si se cumplen todos.

```blood
fn doble(n: u64) -> u64 {
    n * 2
}

test "el doble de varios números" {
    assert doble(0) == 0
    assert doble(3) == 6
    assert doble(10) == 20
}
```

*Ejercicio, verdadero o falso*

**3. Esta prueba pasa.**

```python
fn doble(n: u64) -> u64 {
    n + 2
}

test "el doble de cuatro es ocho" {
    assert doble(4) == 8
}
```

Respuesta: **Falso**

Explicación: La función suma 2 en lugar de multiplicar: `doble(4)` da 6, no 8, y la prueba falla con `6 != 8`.

Pista: Calculá lo que da la función con 4.

*Ejercicio, elegir*

**4. Una prueba con `assert doble(4) == 8` falla y `blood test` muestra `6 != 8`. ¿Qué quiere decir?**

- **[correcta]** Que `doble(4)` dio 6, y se esperaba 8.
- Que `doble(4)` dio 8, y se esperaba 6.
- Que hay 6 pruebas y fallaron 8.
- Que la falla está en la línea 6.

Explicación: Muestra los dos lados del `==`: a la izquierda lo que dio `doble(4)`, 6, y a la derecha lo que se esperaba, 8.

Pista: El primer número es el lado izquierdo del `==`.

#### Tarjeta: Correr las pruebas

`blood test` corre todas las pruebas del proyecto. Al final muestra, entre otros datos, cuántas pasaron y cuántas fallaron: `passed=2 failed=0`. Cuando una falla, dice su nombre, la línea y los dos valores.

Adentro de una prueba vale todo lo que ya sabés: variables, listas, bucles.

```blood
fn doble(n: u64) -> u64 {
    n * 2
}

test "los dobles son pares" {
    for i in 0..10 {
        assert doble(i) % 2 == 0
    }
}
```

*Ejercicio, ordenar*

**5. Ordená las líneas para armar una prueba que pase.**

Orden correcto:

```python
test "descuento del diez por ciento" {
    let precio: u64 = 1000
    let total: u64 = precio - precio / 10
    assert total == 900
}
```

Explicación: Primero el nombre de la prueba, después el precio y el total con descuento, y al final el `assert` que lo comprueba.

Pista: El `assert` va cuando ya existe lo que comprueba.

*Ejercicio, clasificar*

**6. Con la función doble, clasificá cada assert según la prueba pase o falle.**

- `doble(0) == 0`: **Pasa**
- `doble(3) == 6`: **Pasa**
- `doble(3) == 9`: **Falla**
- `doble(1) == 1`: **Falla**
- `doble(10) == 20`: **Pasa**

Explicación: El doble de 0 es 0, el de 3 es 6 y el de 10 es 20. En cambio, 9 no es el doble de 3, ni 1 el doble de 1.

Pista: Calculá cada doble.

#### Tarjeta: Qué probar

Probá los casos comunes y también los bordes: el cero, la lista vacía, el límite justo y uno menos. Ahí se esconden la mayoría de los errores.

Un buen nombre de prueba dice qué comprueba, para saber qué se rompió cuando falla.

```blood
fn envio(total: u64) -> u64 {
    if total >= 10000 { 0 } else { 1500 }
}

test "envío gratis desde 10000" {
    assert envio(10000) == 0
    assert envio(9999) == 1500
    assert envio(0) == 1500
}
```

*Ejercicio, elegir*

**7. La función tiene que aceptar a alguien de 18 años. ¿Qué signo va en lugar de `___` para que la prueba pase?**

```python
fn es_mayor(edad: u64) -> bool {
    edad ___ 18
}

test "18 cuenta como mayor" {
    assert es_mayor(18)
    assert !es_mayor(17)
    assert es_mayor(30)
}
```

- **[correcta]** `>=`
- `>`
- `<`
- `==`

Explicación: Con `>=`, 18 cuenta como mayor y 17 no. Con `>` fallaría el caso de 18, que es justo el borde.

Pista: Mirá el primer `assert`: 18 tiene que dar `true`.

*Ejercicio, unir con flechas*

**8. Uní cada pieza de las pruebas con lo que hace.**

- `test` con Define una prueba
- `assert` con Comprueba una condición
- `blood test` con Corre todas las pruebas
- `6 != 8` con Un lado dio 6 y el otro es 8

Explicación: Las pruebas se escriben con `test` y `assert`, se corren con `blood test`, y cuando una falla se ven los dos lados.

Pista: Empezá por la que define la prueba.

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Qué muestra `blood test` al final si pasan las dos pruebas del proyecto?**

- **[correcta]** `passed=2 failed=0`
- `passed=0 failed=2`
- `ok: check`
- Nada.

Explicación: Al final dice cuántas pasaron y cuántas fallaron: dos pasaron y ninguna falló.

Pista: *Passed* es pasó y *failed* es falló.

*Alternativo, completar*

**2. Completá la palabra que empieza una prueba.**

```python
fn triple(n: u64) -> u64 {
    n * 3
}

___ "el triple de tres" {
    assert triple(3) == 9
}
```

Piezas correctas, en orden: `test`. De más: `fn`, `assert`.

Explicación: Una prueba empieza con `test` y su nombre entre comillas.

Pista: Es el mismo nombre que el comando que las corre.

*Alternativo, verdadero o falso*

**3. Esta prueba pasa.**

```python
fn promedio(a: u64, b: u64) -> u64 {
    (a + b) / 2
}

test "promedio de dos notas" {
    assert promedio(6, 8) == 7
    assert promedio(7, 8) == 7
}
```

Respuesta: **Verdadero**

Explicación: Con números enteros, la división descarta lo que sobra: 7 más 8 da 15, y 15 dividido 2 da 7. Los dos `assert` se cumplen.

Pista: Con enteros, 15 dividido 2 no da 7.5.

*Alternativo, clasificar*

**4. Con la función doble de la lección, clasificá cada prueba: ¿compila y pasa, o no?**

- `test "dos por dos" { assert doble(2) == 4 }`: **Compila y pasa**
- `test dos_por_dos { assert doble(2) == 4 }`: **No compila**
- `test "dos por dos" { assert doble(2) }`: **No compila**
- `test "dos por dos" { assert doble(2) = 4 }`: **No compila**
- `test "dos por dos" { let r: u64 = doble(2); assert r == 4 }`: **Compila y pasa**

Explicación: El nombre va entre comillas, y `assert` necesita una condición que dé `true` o `false`, con `==` para comparar.

Pista: Fijate en las comillas y en el `==`.

*Alternativo, escribir la respuesta*

**5. Completá el número para que la prueba pase.**

```python
fn triple(n: u64) -> u64 {
    n * 3
}

test "el triple de cuatro" {
    assert triple(4) == ___
}
```

Respuesta exacta: `12`

Explicación: El triple de 4 es 12.

Pista: Multiplicá por tres.

*Alternativo, elegir*

**6. Una prueba tiene tres assert y uno no se cumple. ¿Qué pasa con la prueba?**

- **[correcta]** La prueba falla.
- La prueba pasa: dos de tres alcanza.
- Se saltea ese assert y la prueba pasa.
- El compilador la rechaza.

Explicación: Una prueba pasa solo si se cumplen todos sus `assert`. Con uno que no se cumpla, falla.

Pista: Releé la tarjeta de `assert`.

*Alternativo, ordenar*

**7. Ordená las líneas de la prueba para que pase.**

Orden correcto:

```python
test "el carrito suma bien" {
    let precios: Vec<u64> = [300, 200]
    let total: u64 = precios[0] + precios[1]
    assert total == 500
}
```

Explicación: Se arma la lista, se calcula el total y el `assert` comprueba que dé 500.

Pista: El total se calcula con la lista ya creada.

*Alternativo, elegir*

**8. La función tiene que dar el mayor de dos números. ¿Qué línea va en lugar de `___` para que la prueba pase?**

```python
fn mayor(a: u64, b: u64) -> u64 {
    ___
}

test "el mayor de dos" {
    assert mayor(3, 8) == 8
    assert mayor(9, 2) == 9
    assert mayor(5, 5) == 5
}
```

- **[correcta]** `if a > b { a } else { b }`
- `if a > b { b } else { a }`
- `a + b`
- `a`

Explicación: Si `a` es mayor da `a`, y si no, `b`. Con números iguales da cualquiera de los dos, que valen lo mismo.

Pista: Probá la línea con 3 y 8.

### bl1-12 · Errores con fails y cómo seguir

Declarás con fails lo que puede salir mal, cortás con fail, pasás la falla a quien llama o la manejás con un valor o con try, y sabés cómo seguir con Blood.

#### Tarjeta: Funciones que pueden fallar

Hay funciones que no siempre pueden dar su resultado: reservar más de lo que hay, leer un número de un texto que no lo es. En Blood, esas funciones lo dicen con `fails { ... }` y el tipo de la falla, y usan `fail` para cortar ahí.

La falla es un valor, casi siempre un `struct` con los datos de lo que pasó. Para usar el resultado, lo más simple es `??`, como con `Option`: `reservar(3, 10) ?? 0` da 7, y si la reserva falla, da 0.

```blood
struct SinStock { pedido: u64, hay: u64 }

fn reservar(pedido: u64, hay: u64) -> u64 fails { SinStock } {
    if pedido > hay { fail SinStock { pedido, hay } }
    hay - pedido
}
```

*Ejercicio, elegir*

**1. ¿Qué da `reservar(30, 10) ?? 0`?**

```python
struct SinStock { pedido: u64, hay: u64 }

fn reservar(pedido: u64, hay: u64) -> u64 fails { SinStock } {
    if pedido > hay { fail SinStock { pedido, hay } }
    hay - pedido
}
```

- **[correcta]** 0
- 20
- 10
- 30

Explicación: Se piden 30 y hay 10: `reservar` falla, y `??` da el valor de la derecha, 0.

Pista: ¿Alcanza lo que hay?

*Ejercicio, completar*

**2. Completá la palabra que dice con qué puede fallar la función.**

```python
struct SinStock { pedido: u64, hay: u64 }

fn reservar(pedido: u64, hay: u64) -> u64 ___ { SinStock } {
    if pedido > hay { fail SinStock { pedido, hay } }
    hay - pedido
}
```

Piezas correctas, en orden: `fails`. De más: `needs`, `throws`.

Explicación: `fails` dice con qué puede fallar la función; `needs`, lo que usa, como la pantalla.

Pista: Se parece a la palabra que corta con la falla.

#### Tarjeta: Pasar la falla

El compilador no deja ignorar una falla: llamar a `reservar(30, 10)` sin más no compila, con `unhandled_failure`.

Una salida es `?`: si la llamada falla, la función que la hizo también falla, con la misma falla, y por eso la declara en su `fails`. Es lo que hace `write_out(...)?` desde el primer programa: si escribir falla, `main` falla con `IoError`.

```blood
fn dos_reservas(a: u64, b: u64, hay: u64) -> u64 fails { SinStock } {
    let queda: u64 = reservar(a, hay)?
    reservar(b, queda)?
}
```

*Ejercicio, verdadero o falso*

**3. Este programa compila.**

```python
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let q: u64 = reservar(30, 10)
    std.sys.Stdio.write_out("$q\n")?
}
```

Respuesta: **Falso**

Explicación: Llama a `reservar` sin `?` ni `??`: el compilador no deja ignorar la falla y lo rechaza con `unhandled_failure`.

Pista: ¿Qué pasa si `reservar` falla?

*Ejercicio, escribir la respuesta*

**4. ¿Qué da `dos_reservas(5, 6, 10) ?? 99`? Escribí el número.**

```python
fn dos_reservas(a: u64, b: u64, hay: u64) -> u64 fails { SinStock } {
    let queda: u64 = reservar(a, hay)?
    reservar(b, queda)?
}
```

Respuesta exacta: `99`

Explicación: La primera reserva deja 5 y la segunda pide 6: falla, `?` pasa la falla hacia afuera y `??` da 99.

Pista: Seguí las dos reservas.

#### Tarjeta: Manejar la falla con try

Con `try { ... } catch { ... }` decidís qué hacer según la falla, y podés usar sus datos: `SinStock { hay, .. }` saca `hay`, y `..` deja de lado el resto.

> **Ojo:** si una falla llega al final de `main` sin que nadie la maneje, el programa termina con `blood failure` y el nombre de la falla.

```blood
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let r: u64 = try { reservar(30, 10)? } catch { SinStock { hay, .. } => hay }
    std.sys.Stdio.write_out("Solo quedan $r\n")?
}
```

*Ejercicio, elegir*

**5. ¿Qué pasa con este programa que no maneja la falla?**

```python
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError, SinStock } {
    let q: u64 = reservar(30, 10)?
    std.sys.Stdio.write_out("Quedan $q\n")?
}
```

- **[correcta]** Termina con la falla `SinStock`.
- `Quedan 0`
- `Quedan 20`
- Nada: no compila.

Explicación: `main` pasa la falla con `?` y nadie la maneja: el programa termina con `blood failure` y el nombre `SinStock`.

Pista: ¿Alguien maneja la falla?

*Ejercicio, elegir*

**6. ¿Qué va en lugar de `___` para que el programa muestre Quedan 0 si la reserva falla?**

```python
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let q: u64 = reservar(30, 10) ___
    std.sys.Stdio.write_out("Quedan $q\n")?
}
```

- **[correcta]** `?? 0`
- `?`
- `|| 0`
- `else 0`

Explicación: `?? 0` da 0 si la reserva falla. Con `?` la falla pasaría a `main`, que no la declara, y no compila.

Pista: Es lo mismo que con `Option`.

#### Tarjeta: Cómo seguir

Terminaste el nivel Principiante de Blood. Para escribir y correr tus propios programas:

- instalá Blood desde blood-lang.org: anda en macOS con Apple Silicon y en Linux, y en Windows es experimental;
- creá un proyecto con `blood new` y usá `blood run`, `blood check` y `blood test`;
- leé la guía oficial del lenguaje, que está en inglés.

> **Ojo:** Blood está en pre-alfa. Cambia seguido, y algo de este curso puede escribirse distinto en otra versión. Acá se usó la 0.0.30: si algo no compila igual, fijate en la guía.

*Ejercicio, unir con flechas*

**7. Uní cada palabra de las fallas con lo que hace.**

- `fails` con Dice con qué puede fallar
- `fail` con Corta con una falla
- `try` con Prueba algo que puede fallar
- `catch` con Decide qué hacer con la falla

Explicación: `fails` y `fail` van en la función que puede fallar; `try` y `catch`, en la que la maneja.

Pista: Empezá por la que corta.

*Ejercicio, ordenar*

**8. Ordená las líneas para que el programa muestre Quedan 0.**

Orden correcto:

```python
let hay: u64 = 10
let pedido: u64 = hay * 3
let q: u64 = reservar(pedido, hay) ?? 0
std.sys.Stdio.write_out("Quedan $q\n")?
```

Explicación: Se piden 30 y hay 10: la reserva falla y `??` da 0. Cada línea usa lo de la anterior.

Pista: El pedido se calcula con lo que hay.

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá la palabra que corta la función con una falla.**

```python
struct SinStock { pedido: u64, hay: u64 }

fn reservar(pedido: u64, hay: u64) -> u64 fails { SinStock } {
    if pedido > hay { ___ SinStock { pedido, hay } }
    hay - pedido
}
```

Piezas correctas, en orden: `fail`. De más: `return`, `throw`.

Explicación: `fail` corta la función con la falla. `return` tendría que devolver un número, y `throw` no existe en Blood.

Pista: Es la palabra que va con `fails`, sin la s.

*Alternativo, escribir la respuesta*

**2. ¿Qué muestra este código que lee un número de un texto? Escribí el número.**

```python
let n: u64 = std.num.parse_u64("4x") ?? 0
std.sys.Stdio.write_out("$n\n")?
```

Respuesta exacta: `0`

Explicación: El texto 4x no es un número: `parse_u64` falla con `std.Malformed` y `??` da 0.

Pista: ¿4x es un número?

*Alternativo, clasificar*

**3. Con reservar de la lección, clasificá cada línea de main: ¿compila o no compila?**

- `let a: u64 = reservar(3, 10) ?? 0`: **Compila**
- `let b: u64 = reservar(3, 10)`: **No compila**
- `let c: u64 = reservar(3, 10)?`: **No compila**
- `let d: u64 = try { reservar(3, 10)? } catch { _ => 0 }`: **Compila**
- `let e: str = reservar(3, 10) ?? 0`: **No compila**

Explicación: Una falla se maneja con `??` o con `try`. El `?` solo sirve si `main` la declara en su `fails`, y acá no la declara.

Pista: ¿Qué declara el `fails` de `main`?

*Alternativo, verdadero o falso*

**4. Este programa termina con una falla.**

```python
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError, SinStock } {
    let q: u64 = reservar(12, 10)?
    std.sys.Stdio.write_out("Quedan $q\n")?
}
```

Respuesta: **Verdadero**

Explicación: Se piden 12 y hay 10: `reservar` falla, `?` pasa la falla a `main` y nadie la maneja.

Pista: ¿Alcanza lo que hay?

*Alternativo, elegir*

**5. Para empezar tu propio proyecto de Blood, ¿qué comando usás primero?**

- **[correcta]** `blood new`
- `blood test`
- `blood run`
- `blood check`

Explicación: `blood new` crea la carpeta del proyecto con un programa de ejemplo. Después se usan los otros.

Pista: Es el que crea algo nuevo.

*Alternativo, elegir*

**6. ¿Qué muestra este programa con try y catch?**

```python
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let r: u64 = try { reservar(30, 10)? } catch { SinStock { pedido, hay } => pedido - hay }
    std.sys.Stdio.write_out("Faltan $r\n")?
}
```

- **[correcta]** `Faltan 20`
- `Faltan 0`
- `Faltan 30`
- Termina con la falla `SinStock`.

Explicación: La reserva falla y `catch` usa sus datos: se pidieron 30 y había 10, así que faltan 20.

Pista: Restá lo que había de lo que se pidió.

*Alternativo, ordenar*

**7. Ordená las líneas de la función para que pase la falla a quien la llama.**

Orden correcto:

```python
fn comprar(pedido: u64, hay: u64) -> str fails { SinStock } {
    let queda: u64 = reservar(pedido, hay)?
    "Reservado, quedan $queda"
}
```

Explicación: La primera línea declara la falla, la reserva la pasa con `?` y la última línea devuelve el texto.

Pista: Lo que se devuelve va al final, antes de la llave.

*Alternativo, elegir*

**8. ¿Dónde anda Blood hoy, según su página oficial?**

- **[correcta]** En macOS con Apple Silicon y en Linux; en Windows es experimental.
- Solo en Windows.
- Solo dentro del navegador.
- En cualquier celular.

Explicación: La página oficial lo da para macOS con Apple Silicon y para Linux, y marca Windows como experimental.

Pista: Releé la última tarjeta.
