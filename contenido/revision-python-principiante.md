# Python desde cero · Principiante

Copia para revisar las 12 lecciones. Cada lección tiene 4 tarjetas y 8 ejercicios; los 8 ejercicios alternativos aparecen cuando la lección se repite.

## Unidad: Primeros pasos

### py1-01 · Tu primer programa

Escribís tus primeras líneas de Python: mostrar texto con print, usar comillas y dejar notas en el código.

#### Tarjeta: Un programa es una lista de instrucciones

Un **programa** es una lista de instrucciones que la computadora sigue en orden, de arriba hacia abajo. Python es un lenguaje de programación pensado para que esas instrucciones se lean casi como texto común.

La primera instrucción que vas a usar es `print()`: muestra en pantalla lo que pongas entre los paréntesis. Este programa muestra `Hola, mundo`.

```python
print("Hola, mundo")
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
print("Buen día")
```

- **[correcta]** `Buen día`
- `"Buen día"`
- `print("Buen día")`
- Nada, falta algo

Explicación: `print()` muestra el texto que tiene adentro, sin las comillas: las comillas solo le indican a Python dónde empieza y dónde termina el texto.

Pista: Las comillas marcan el texto, pero no se muestran.

*Ejercicio, ordenar*

**2. Ordená las líneas para que el programa muestre primero `Uno`, después `Dos` y al final `Tres`.**

Orden correcto:

```python
print("Uno")
print("Dos")
print("Tres")
```

Explicación: Las líneas se ejecutan en el orden en que están escritas, así que el orden del programa es el orden de lo que aparece en pantalla.

Pista: La línea que se ejecuta primero va arriba.

#### Tarjeta: El texto va entre comillas

Para Python, un texto es una **cadena** (en inglés, *string*). Se escribe entre comillas dobles o simples: las dos funcionan igual, siempre que abras y cierres con la misma.

Si te olvidás las comillas, Python cree que la palabra es el nombre de algo y da un error.

> **Ojo:** las comillas tienen que ser rectas, como las de tu teclado. Las curvas, “así”, que agregan algunos procesadores de texto, dan error.

```python
print("Me llamo Ana")
print('Tengo un perro')
```

*Ejercicio, elegir*

**3. ¿Cuál de estas líneas está bien escrita?**

- `print("Hola')`
- **[correcta]** `print('Hola')`
- `print(Hola")`
- `print("Hola)`

Explicación: Las comillas tienen que abrir y cerrar con el mismo tipo: `'Hola'` o `"Hola"`. Si se mezclan o falta una, Python no sabe dónde termina el texto.

Pista: Fijate que la comilla de apertura y la de cierre sean iguales.

*Ejercicio, escribir código*

**4. Escribí una línea que muestre el texto `Buen viaje`.**

Una solución:

```python
print("Buen viaje")
```

Tiene que mostrar:

```
Buen viaje
```

Tiene que cumplir `print\s*\(`: Usá print() para mostrar el texto.

Explicación: El texto va entre comillas dentro de `print()`. Sin comillas, Python buscaría algo llamado `Buen` y daría error.

Pista: Empezá con print y abrí paréntesis.

#### Tarjeta: Varias cosas en un print

Dentro de `print()` podés poner varias cosas separadas por comas. Python las muestra en la misma línea, con un espacio entre cada una. También podés mostrar números: van sin comillas.

Cada `print()` termina su línea, así que el siguiente empieza en una línea nueva. Y un `print()` vacío deja una línea en blanco.

```python
print("Tengo", 2, "perros")
print()
print("Chau")
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
print("Tengo", 3, "gatos")
```

- **[correcta]** `Tengo 3 gatos`
- `Tengo3gatos`
- `Tengo, 3, gatos`
- `"Tengo" 3 "gatos"`

Explicación: Las comas separan lo que querés mostrar, pero no aparecen en pantalla: `print()` pone un espacio entre cada parte.

Pista: ¿Qué pone print entre las partes separadas por comas?

*Ejercicio, escribir código*

**6. Mostrá `Mi edad es 30` con un solo `print`, poniendo el número 30 fuera de las comillas, después de una coma.**

Una solución:

```python
print("Mi edad es", 30)
```

Tiene que mostrar:

```
Mi edad es 30
```

Tiene que cumplir `,\s*30\s*\)`: Poné el 30 fuera de las comillas, después de una coma.

Explicación: Con comas, `print` muestra cada parte separada por un espacio: el texto, un espacio y el número.

Pista: El texto va entre comillas, después una coma y el 30 sin comillas.

#### Tarjeta: Comentarios: notas para personas

Todo lo que escribís después de un `#` es un **comentario**: Python lo ignora. Sirve para dejar notas que explican el código, para vos o para quien lo lea después.

Un comentario puede ocupar una línea entera o ir al final de una instrucción.

```python
# Saludo de bienvenida
print("Bienvenida")  # esto sí se muestra
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
# print("Uno")
print("Dos")
# print("Tres")
```

- **[correcta]** `Dos`
- `Uno`, `Dos` y `Tres`
- Nada
- `Uno` y `Tres`

Explicación: Las líneas que empiezan con `#` son comentarios y Python no las ejecuta. Solo queda `print("Dos")`.

Pista: Fijate qué líneas empiezan con #.

*Ejercicio, completar*

**8. Completá para que la primera línea sea un comentario.**

```python
___ Muestra un saludo
print("Hola")
```

Piezas correctas, en orden: `#`. De más: `//`, `--`.

Explicación: En Python los comentarios empiezan con `#`. Otros lenguajes usan `//` o `--`, pero en Python esas marcas dan error.

Pista: Es el símbolo que viste en la tarjeta.

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para que el programa muestre `Hola`.**

```python
___("Hola")
```

Piezas correctas, en orden: `print`. De más: `show`, `Print`.

Explicación: La instrucción se llama `print`, en minúscula. Python distingue mayúsculas de minúsculas, así que `Print` no existe.

Pista: Es la palabra que usaste en el ejemplo, en minúscula.

*Alternativo, escribir código*

**2. Escribí un programa de dos líneas que muestre `Uno` y, abajo, `Dos`.**

Una solución:

```python
print("Uno")
print("Dos")
```

Tiene que mostrar:

```
Uno
Dos
```

Explicación: Python ejecuta las líneas en orden, de arriba hacia abajo, y cada `print` muestra su texto en un renglón nuevo.

Pista: Hacen falta dos print, uno en cada línea.

*Alternativo, unir con flechas*

**3. Uní cada línea con lo que pasa al ejecutarla.**

- `print("Sol")` con Muestra Sol
- `print("sol")` con Muestra sol
- `print(sol)` con Da un error

Explicación: Con comillas, `print()` muestra el texto tal como está escrito, mayúsculas incluidas. Sin comillas, Python busca algo llamado `sol` y da error porque no existe.

Pista: Prestá atención a las comillas y a las mayúsculas.

*Alternativo, completar*

**4. Completá para mostrar el texto `Buenas noches`.**

```python
print(___)
```

Piezas correctas, en orden: `"Buenas noches"`. De más: `Buenas noches`, `"Buenas noches'`.

Explicación: El texto tiene que ir entre comillas del mismo tipo. Sin comillas, Python lee las palabras como si fueran nombres y da error.

Pista: Buscá la opción que abre y cierra con la misma comilla.

*Alternativo, verdadero o falso*

**5. Este código muestra `Uno` y `Dos` en la misma línea.**

```python
print("Uno")
print("Dos")
```

Respuesta: **Falso**

Explicación: Cada `print()` termina su línea, así que `Dos` aparece en la línea siguiente. Para verlos juntos podés escribir `print("Uno", "Dos")`.

Pista: ¿Qué hace cada print al terminar?

*Alternativo, elegir*

**6. ¿Cuántas líneas ocupa lo que muestra este código?**

```python
print("A")
print()
print("B")
```

- **[correcta]** 3
- 2
- 1
- 4

Explicación: Se ven tres líneas: `A`, una línea en blanco por el `print()` vacío, y `B`.

Pista: Un print vacío también ocupa una línea.

*Alternativo, escribir código*

**7. Convertí en comentario la segunda línea, para que el programa muestre solo `Hola`.**

Ya escrito al empezar:

```python
print("Hola")
print("Chau")
```

Una solución:

```python
print("Hola")
# print("Chau")
```

Tiene que mostrar:

```
Hola
```

Explicación: Con `#` al principio, Python saltea la línea: queda en el programa como nota, pero no se ejecuta.

Pista: ¿Qué signo convierte una línea en comentario?

*Alternativo, elegir*

**8. ¿Qué muestra este código?**

```python
print("Hola")  # saludo
```

- **[correcta]** `Hola`
- `Hola # saludo`
- `Hola saludo`
- Da un error

Explicación: El comentario puede ir al final de una línea: Python ejecuta la instrucción y descarta todo lo que viene después del `#`.

Pista: ¿Qué hace Python con lo que sigue al #?

### py1-02 · Números y operaciones

Usás Python como calculadora: sumas, restas, divisiones y el orden en que se resuelven las cuentas.

#### Tarjeta: Python como calculadora

Python sabe hacer cuentas. Los números se escriben sin comillas: `7` es un número entero y `2.5` es un número con decimales. Ojo: el decimal va con **punto**, no con coma.

Las operaciones básicas son `+` (suma), `-` (resta), `*` (multiplicación) y `/` (división).

```python
print(7 + 3)
print(10 - 4)
print(6 * 2)
print(2.5 + 1)
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
print(4 * 5)
```

- **[correcta]** `20`
- `9`
- `4 * 5`
- `45`

Explicación: El asterisco `*` es la multiplicación en Python: 4 por 5 da 20. Como no hay comillas, se hace la cuenta y no se muestra el texto.

Pista: En Python, `*` significa "por".

*Ejercicio, unir con flechas*

**2. Uní cada cuenta con su resultado.**

- `8 + 2` con 10
- `8 - 2` con 6
- `8 * 2` con 16
- `3.5 + 1` con 4.5

Explicación: `+` suma, `-` resta y `*` multiplica. Si un número tiene decimales, el resultado también los tiene: `3.5 + 1` da `4.5`.

Pista: Resolvé cada cuenta por separado.

#### Tarjeta: La división siempre da decimales

La división con `/` siempre da un número con decimales, aunque la cuenta sea exacta: `6 / 2` da `3.0`.

A los números enteros Python los llama `int` y a los que tienen decimales, `float`. Si en una cuenta aparece un `float`, el resultado también es `float`.

```python
print(7 / 2)
print(6 / 2)
print(2 * 1.5)
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
print(9 / 3)
```

- **[correcta]** `3.0`
- `3`
- `3,0`
- `0.3`

Explicación: La división con `/` siempre da un `float`, aunque sea exacta: por eso aparece `3.0` y no `3`.

Pista: Mirá qué devuelve siempre la división con /.

*Ejercicio, escribir código*

**4. Escribí un programa que muestre el resultado de dividir 7 por 2.**

Una solución:

```python
print(7 / 2)
```

Tiene que mostrar:

```
3.5
```

Tiene que cumplir `7\s*/\s*2`: Escribí la cuenta: 7 / 2.

Explicación: La división con `/` siempre da un número con decimales: 7 dividido 2 da `3.5`.

Pista: La división se escribe con /.

#### Tarjeta: División entera, resto y potencia

Hay tres operaciones más que se usan mucho:

- `//` divide y se queda solo con la parte entera: `7 // 2` da `3`.
- `%` da el **resto** de la división: `7 % 2` da `1`.
- `**` es la potencia: `2 ** 3` es 2 × 2 × 2, o sea `8`.

El resto sirve, por ejemplo, para saber si un número es par: si el resto de dividirlo por 2 es `0`, es par.

```python
print(17 // 5)
print(17 % 5)
print(3 ** 2)
```

*Ejercicio, completar*

**5. Completá para que el programa muestre el resto de dividir 10 por 3.**

```python
print(10 ___ 3)
```

Piezas correctas, en orden: `%`. De más: `//`, `/`, `**`.

Explicación: `%` da el resto: 10 entre 3 da 3 y sobra 1, porque 3 × 3 = 9.

Pista: Buscá la operación que da lo que sobra.

*Ejercicio, escribir código*

**6. Escribí un programa que muestre el resto de dividir 17 por 5.**

Una solución:

```python
print(17 % 5)
```

Tiene que mostrar:

```
2
```

Tiene que cumplir `17\s*%\s*5`: Escribí la cuenta con %: 17 % 5.

Explicación: 17 dividido 5 da 3 y sobran 2. El operador `%` devuelve justamente lo que sobra: `2`.

Pista: El resto se calcula con %.

#### Tarjeta: El orden de las operaciones

Python resuelve las cuentas en el mismo orden que en matemática: primero las potencias (`**`), después multiplicaciones y divisiones (`*`, `/`, `//` y `%`) y al final sumas y restas. Si hay empate, de izquierda a derecha.

Para cambiar el orden se usan **paréntesis**: lo que está entre paréntesis se resuelve primero.

```python
print(2 + 3 * 4)
print((2 + 3) * 4)
```

*Ejercicio, ordenar*

**7. Ordená los pasos que sigue Python para resolver `8 - 2 * 3 ** 2`.**

Orden correcto:

1. 3 ** 2 da 9
2. 2 * 9 da 18
3. 8 - 18 da -10

Explicación: Primero la potencia (`3 ** 2` da 9), después la multiplicación (`2 * 9` da 18) y al final la resta: `8 - 18` da -10.

Pista: Empezá por la potencia.

*Ejercicio, completar*

**8. Agregá los paréntesis para que el resultado sea `16`.**

```python
print(___2 + 6___ * 2)
```

Piezas correctas, en orden: `(`, `)`. De más: `[`, `]`.

Explicación: Con paréntesis, la suma va primero: `(2 + 6)` da 8, y 8 por 2 es 16. Sin ellos, Python multiplicaría primero y daría 14.

Pista: Encerrá la parte que tiene que resolverse primero.

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para que el programa muestre `12`.**

```python
print(3 ___ 4)
```

Piezas correctas, en orden: `*`. De más: `+`, `x`, `/`.

Explicación: Para multiplicar se usa `*`. La `x` no sirve: Python la tomaría como un nombre.

Pista: ¿Qué operación da 12 con 3 y 4?

*Alternativo, escribir código*

**2. Escribí un programa que muestre cuánto es 2,5 por 4. En Python el decimal se escribe con punto.**

Una solución:

```python
print(2.5 * 4)
```

Tiene que mostrar:

```
10.0
```

Tiene que cumplir `2\.5`: Escribí dos y medio con punto: 2.5.

Explicación: En Python, dos y medio se escribe `2.5`. Con coma, `2,5` serían dos números separados. Como uno de los números tiene decimales, el resultado es `10.0`.

Pista: Escribí 2.5, el signo de multiplicar y el 4.

*Alternativo, elegir*

**3. ¿Cuál de estas cuentas da `5.0`?**

- **[correcta]** `10 / 2`
- `10 - 5`
- `2 + 3`
- `5 * 1`

Explicación: Solo la división con `/` da un `float`: `10 / 2` es `5.0`. Las otras cuentas, con enteros, dan `5`, sin decimales.

Pista: ¿Qué operación siempre devuelve decimales?

*Alternativo, unir con flechas*

**4. Uní cada cuenta con lo que muestra Python.**

- `7 / 2` con 3.5
- `8 / 2` con 4.0
- `3 * 1.5` con 4.5
- `1 + 2` con 3

Explicación: La división con `/` siempre da decimales, y una cuenta con un número con decimales también. `1 + 2` es la única que queda entera.

Pista: Fijate cuáles dan un resultado con punto.

*Alternativo, unir con flechas*

**5. Uní cada operación con su resultado.**

- `9 // 2` con 4
- `9 % 2` con 1
- `9 / 2` con 4.5
- `2 ** 4` con 16

Explicación: `//` se queda con la parte entera (4), `%` con el resto (1), `/` hace la división completa (4.5) y `**` es la potencia: 2 × 2 × 2 × 2 = 16.

Pista: Repasá qué hace cada operador.

*Alternativo, escribir código*

**6. Escribí un programa que muestre 3 elevado a la 4, con el operador de potencia.**

Una solución:

```python
print(3 ** 4)
```

Tiene que mostrar:

```
81
```

Tiene que cumplir `3\s*\*\*\s*4`: Usá **: 3 ** 4.

Explicación: `3 ** 4` es 3 multiplicado por sí mismo cuatro veces: 3 × 3 × 3 × 3, que da `81`.

Pista: La potencia se escribe con dos asteriscos.

*Alternativo, elegir*

**7. ¿Qué muestra este código?**

```python
print(10 - 2 * 3)
```

- **[correcta]** `4`
- `24`
- `2`
- `-4`

Explicación: La multiplicación va antes que la resta: `2 * 3` da 6, y 10 menos 6 es 4.

Pista: ¿Qué se resuelve primero, la resta o la multiplicación?

*Alternativo, elegir*

**8. ¿Cuál de estas cuentas da `16`?**

- **[correcta]** `(2 + 6) * 2`
- `2 + 6 * 2`
- `2 + (6 * 2)`
- `2 * 2 + 6`

Explicación: El paréntesis obliga a sumar primero: 2 + 6 da 8, y 8 por 2 es 16. En `2 + 6 * 2` se multiplica primero y da 14.

Pista: Resolvé primero lo que está entre paréntesis.

### py1-03 · Variables

Guardás datos con un nombre para usarlos después, y los cambiás cuando hace falta.

#### Tarjeta: Una variable guarda un dato

Una **variable** es un nombre que guarda un dato para usarlo después. Se crea con `=`: a la izquierda va el nombre y a la derecha, el valor.

Después, cada vez que escribís el nombre, Python usa el valor guardado. El `=` no compara: asigna, como decir "guardá esto acá".

```python
edad = 30
nombre = "Lucía"
print(nombre, "tiene", edad, "años")
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
precio = 250
print(precio)
```

- **[correcta]** `250`
- `precio`
- `precio = 250`
- Da un error

Explicación: Sin comillas, `precio` es el nombre de la variable, así que `print()` muestra el valor que guarda: 250.

Pista: ¿Se muestra el nombre o lo que guarda?

*Ejercicio, escribir código*

**2. Guardá `"Mendoza"` en una variable llamada `ciudad` y después mostrala con `print`.**

Una solución:

```python
ciudad = "Mendoza"
print(ciudad)
```

Tiene que mostrar:

```
Mendoza
```

Pruebas:

```python
assert ciudad == "Mendoza", "La variable ciudad tiene que guardar Mendoza"
```

Tiene que cumplir `print\s*\(\s*ciudad\s*\)`: Mostrá la variable sin comillas: print(ciudad).

Explicación: Con `=` la variable guarda el texto. Para mostrarla, va su nombre sin comillas: `print(ciudad)`.

Pista: Primero ciudad = "Mendoza" y en otra línea el print.

#### Tarjeta: Cómo nombrar variables

Los nombres de variables pueden tener letras, números y guion bajo, pero:

- no pueden empezar con un número;
- no pueden tener espacios ni guiones: para separar palabras se usa el guion bajo, como en `precio_final`;
- no pueden ser palabras reservadas de Python, como `if` o `for`.

Además, Python distingue mayúsculas: `nota` y `Nota` son dos variables distintas. Conviene usar nombres que digan qué guardan.

```python
precio_final = 1200
cantidad2 = 3
print(precio_final, cantidad2)
```

*Ejercicio, elegir*

**3. ¿Cuál de estos nombres de variable es válido?**

- **[correcta]** `mi_edad`
- `mi edad`
- `2edad`
- `mi-edad`

Explicación: `mi_edad` usa guion bajo para separar las palabras. Los espacios y los guiones no se permiten, y un nombre no puede empezar con un número.

Pista: Repasá las tres reglas de la tarjeta.

*Ejercicio, verdadero o falso*

**4. Este código muestra `8`.**

```python
nota = 8
print(Nota)
```

Respuesta: **Falso**

Explicación: Python distingue mayúsculas de minúsculas: la variable se llama `nota` y el código pide `Nota`, que no existe. Por eso da un error.

Pista: Compará cómo está escrito el nombre en las dos líneas.

#### Tarjeta: Una variable puede cambiar

El valor de una variable se puede reemplazar: si asignás otra vez, el valor anterior se pierde y queda el nuevo.

También podés calcular el valor nuevo a partir del viejo. En `vidas = vidas - 1`, Python primero resuelve la derecha con el valor actual y después guarda el resultado en `vidas`.

```python
vidas = 3
vidas = vidas - 1
print(vidas)
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
x = 5
x = 8
print(x)
```

- **[correcta]** `8`
- `5`
- `13`
- `5` y `8`

Explicación: La segunda asignación reemplaza a la primera: `x` deja de valer 5 y pasa a valer 8.

Pista: ¿Cuál fue la última asignación?

*Ejercicio, escribir código*

**6. El jugador perdió una vida. Agregá una línea entre las dos que le reste 1 a `vidas`, para que se muestre `2`.**

Ya escrito al empezar:

```python
vidas = 3
print(vidas)
```

Una solución:

```python
vidas = 3
vidas = vidas - 1
print(vidas)
```

Tiene que mostrar:

```
2
```

Tiene que cumplir `vidas\s*=\s*3`: Dejá la primera línea como está.

Tiene que cumplir `vidas\s*(=\s*vidas\s*-\s*1|-=\s*1)`: Restale 1 a vidas: vidas = vidas - 1.

Explicación: `vidas = vidas - 1` toma el valor que tenía la variable, le resta 1 y guarda el resultado en la misma variable.

Pista: Usá la misma variable a los dos lados del =.

#### Tarjeta: Atajos para actualizar

Como actualizar una variable es muy común, Python tiene atajos: `x += 1` es lo mismo que `x = x + 1`.

Funciona con las otras operaciones: `-=` resta, `*=` multiplica y `/=` divide. Se leen así: `saldo -= 200` es "al saldo, restale 200".

```python
saldo = 1000
saldo -= 200
saldo += 50
print(saldo)
```

*Ejercicio, unir con flechas*

**7. Uní cada atajo con su forma larga.**

- `x += 2` con x = x + 2
- `x -= 2` con x = x - 2
- `x *= 2` con x = x * 2
- `x /= 2` con x = x / 2

Explicación: El atajo pone la operación antes del igual: `+=` suma, `-=` resta, `*=` multiplica y `/=` divide, y el resultado queda en la misma variable.

Pista: Mirá qué signo va antes del igual.

*Ejercicio, completar*

**8. Completá para que `puntos` aumente en 10.**

```python
puntos = 40
puntos ___ 10
print(puntos)
```

Piezas correctas, en orden: `+=`. De más: `=+`, `-=`, `==`.

Explicación: `+=` suma al valor que ya tiene: 40 más 10 da 50. Ojo con `=+`: Python lo lee como `= +10` y guarda 10.

Pista: Primero va la operación y después el igual.

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para guardar `"Rosario"` en la variable `ciudad` y mostrarla.**

```python
ciudad ___ "Rosario"
print(___)
```

Piezas correctas, en orden: `=`, `ciudad`. De más: `==`, `"ciudad"`.

Explicación: Con `=` se guarda el texto en `ciudad`. Después, `print(ciudad)` sin comillas muestra lo que guarda la variable; con comillas mostraría la palabra "ciudad".

Pista: Primero asigná y después usá el nombre, sin comillas.

*Alternativo, ordenar*

**2. Ordená las líneas para que el programa muestre `16`.**

Orden correcto:

```python
base = 4
area = base * base
print(area)
```

Explicación: Una variable tiene que existir antes de usarla: primero se crea `base`, después `area` usa `base` y al final se muestra `area`.

Pista: ¿Qué variable necesita a cuál?

*Alternativo, elegir*

**3. ¿Cuál de estos nombres no sirve para una variable?**

- **[correcta]** `for`
- `fortuna`
- `total_2`
- `precio_final`

Explicación: `for` es una palabra reservada de Python: ya tiene un uso propio y no se puede usar como nombre. `fortuna` sí sirve, aunque empiece igual.

Pista: Buscá una palabra que Python ya usa para otra cosa.

*Alternativo, completar*

**4. Completá con el nombre correcto para que el programa muestre `5`.**

```python
Goles = 5
print(___)
```

Piezas correctas, en orden: `Goles`. De más: `goles`, `GOLES`, `"Goles"`.

Explicación: Mayúsculas y minúsculas cuentan: la variable se creó como `Goles`, así que hay que escribirla igual. Con comillas sería un texto, no la variable.

Pista: Copiá el nombre exactamente como está arriba.

*Alternativo, escribir código*

**5. Hacé que `color` pase a valer `"azul"` antes de mostrarse, sin borrar la primera línea.**

Ya escrito al empezar:

```python
color = "rojo"
print(color)
```

Una solución:

```python
color = "rojo"
color = "azul"
print(color)
```

Tiene que mostrar:

```
azul
```

Tiene que cumplir `color\s*=\s*"rojo"`: Dejá la primera línea como está.

Tiene que cumplir `color\s*=\s*"azul"`: Guardá "azul" en color.

Explicación: Una variable puede cambiar: con una segunda asignación, `color` deja de guardar `rojo` y pasa a guardar `azul`.

Pista: Agregá una línea entre las dos.

*Alternativo, elegir*

**6. ¿Qué muestra este código?**

```python
a = 4
a = a * a
a = a - 6
print(a)
```

- **[correcta]** `10`
- `-2`
- `2`
- `16`

Explicación: `a` empieza en 4; `a * a` da 16 y, restando 6, queda 10.

Pista: Seguí el valor de `a` línea por línea.

*Alternativo, elegir*

**7. ¿Qué muestra este código?**

```python
km = 12
km *= 3
print(km)
```

- **[correcta]** `36`
- `15`
- `3`
- `12`

Explicación: `km *= 3` es lo mismo que `km = km * 3`: 12 por 3 da 36.

Pista: Leelo como: a km, multiplicalo por 3.

*Alternativo, escribir código*

**8. Agregá una línea con el atajo `+=` para sumarle 250 a `ahorro` antes de mostrarlo.**

Ya escrito al empezar:

```python
ahorro = 500
print(ahorro)
```

Una solución:

```python
ahorro = 500
ahorro += 250
print(ahorro)
```

Tiene que mostrar:

```
750
```

Tiene que cumplir `ahorro\s*\+=\s*250`: Usá el atajo: ahorro += 250.

Explicación: `ahorro += 250` es lo mismo que `ahorro = ahorro + 250`: la variable pasa de 500 a 750.

Pista: El atajo va entre las dos líneas.

## Unidad: Texto y datos

### py1-04 · Trabajar con texto

Unís textos, los repetís, contás sus caracteres y armás frases con datos usando f-strings.

#### Tarjeta: Unir textos con +

Con `+` podés unir dos textos en uno. Python los pega tal cual, sin agregar nada en el medio: si querés un espacio, lo tenés que poner vos.

A unir textos se le dice **concatenar**.

```python
nombre = "Sofía"
saludo = "Hola, " + nombre
print(saludo)
print("buen" + "día")
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
print("Mar" + "del" + "Plata")
```

- **[correcta]** `MardelPlata`
- `Mar del Plata`
- `Mar + del + Plata`
- `Mar, del, Plata`

Explicación: `+` pega los textos sin agregar espacios, así que las tres palabras quedan juntas.

Pista: ¿El + agrega algo entre los textos?

*Ejercicio, completar*

**2. Completá para que el programa muestre `Buenos Aires`.**

```python
print("Buenos" + ___ + "Aires")
```

Piezas correctas, en orden: `" "`. De más: `""`, `","`.

Explicación: `+` pega los textos sin espacios. Para que haya uno entre las palabras, hay que sumar un texto que tenga solo un espacio: `" "`.

Pista: Lo que falta es un texto con un espacio adentro.

#### Tarjeta: Repetir y medir

Un texto multiplicado por un número entero se repite: `"ja" * 3` da `jajaja`.

La función `len()` cuenta cuántos caracteres tiene un texto. Cuenta todo: letras, números, signos y también los espacios.

```python
print("-" * 10)
print(len("Hola"))
print(len("Hola mundo"))
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
print(len("Buen día"))
```

- **[correcta]** `8`
- `7`
- `2`
- `9`

Explicación: `Buen día` tiene 7 letras y un espacio: `len()` cuenta los dos tipos de caracteres y da 8.

Pista: Contá también el espacio.

*Ejercicio, unir con flechas*

**4. Uní cada expresión con su resultado.**

- `"ab" * 3` con ababab
- `"ab" + "c"` con abc
- `len("abc")` con 3
- `"a" * 2 + "b"` con aab

Explicación: `*` repite el texto, `+` lo une con otro y `len()` cuenta sus caracteres. En `"a" * 2 + "b"` primero se repite y después se une.

Pista: Resolvé cada una por separado.

#### Tarjeta: Texto y números no se suman

Si intentás sumar un texto y un número con `+`, Python da un error (`TypeError`): no sabe si querés sumar o unir.

La solución es convertir el número en texto con `str()`. Así los dos son textos y `+` los une.

```python
edad = 25
print("Tengo " + str(edad) + " años")
```

*Ejercicio, elegir*

**5. ¿Qué pasa al ejecutar este código?**

```python
cantidad = 3
print("Compré " + cantidad + " libros")
```

- **[correcta]** Da un error, porque suma texto y número
- Muestra `Compré 3 libros`
- Muestra `Compré cantidad libros`
- Muestra `Compré libros`

Explicación: `cantidad` es un número y lo demás es texto: `+` no puede mezclarlos y Python da un `TypeError`. Se arregla con `str(cantidad)`.

Pista: ¿De qué tipo es cada parte que se suma?

*Ejercicio, escribir código*

**6. Este programa da error. Arreglalo para que muestre `Faltan 7 días`.**

Ya escrito al empezar:

```python
dias = 7
print("Faltan " + dias + " días")
```

Una solución:

```python
dias = 7
print("Faltan " + str(dias) + " días")
```

Tiene que mostrar:

```
Faltan 7 días
```

Explicación: Con `+` no se puede unir texto con un número. `str(dias)` convierte el 7 en el texto `"7"`, y ahí sí se pueden unir.

Pista: Convertí el número en texto antes de unirlo.

#### Tarjeta: Frases con f-strings

Hay una forma más cómoda de armar frases con datos: las **f-strings**. Ponés una `f` antes de las comillas y escribís las variables entre llaves `{}`. Python reemplaza cada llave por su valor, sea texto o número, sin necesidad de `str()`.

Adentro de las llaves también podés hacer cuentas, como `{edad + 5}`.

```python
nombre = "Ana"
edad = 25
print(f"{nombre} tiene {edad} años")
print(f"En 5 años va a tener {edad + 5}")
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
fruta = "manzanas"
kilos = 2
print(f"Compré {kilos} kilos de {fruta}")
```

- **[correcta]** `Compré 2 kilos de manzanas`
- `Compré {kilos} kilos de {fruta}`
- `Compré kilos kilos de fruta`
- Da un error

Explicación: La `f` antes de las comillas hace que cada llave se reemplace por el valor de la variable.

Pista: Fijate qué hay antes de las comillas.

*Ejercicio, escribir código*

**8. Agregá un `print` con una f-string que muestre `Lucía tiene 25 años`, usando las dos variables.**

Ya escrito al empezar:

```python
nombre = "Lucía"
edad = 25
```

Una solución:

```python
nombre = "Lucía"
edad = 25
print(f"{nombre} tiene {edad} años")
```

Tiene que mostrar:

```
Lucía tiene 25 años
```

Tiene que cumplir `f"|f\'`: Usá una f-string: una f antes de las comillas.

Tiene que cumplir `\{\s*nombre\s*\}`: Poné {nombre} dentro de la f-string.

Tiene que cumplir `\{\s*edad\s*\}`: Poné {edad} dentro de la f-string.

Explicación: En una f-string, cada variable entre llaves se reemplaza por su valor, y no hace falta convertir el número en texto.

Pista: Empezá con print(f" y poné cada variable entre llaves.

#### Ejercicios alternativos

*Alternativo, escribir código*

**1. Agregá un `print` que muestre `Juan Pérez`, uniendo las dos variables con `+` y un espacio en el medio.**

Ya escrito al empezar:

```python
nombre = "Juan"
apellido = "Pérez"
```

Una solución:

```python
nombre = "Juan"
apellido = "Pérez"
print(nombre + " " + apellido)
```

Tiene que mostrar:

```
Juan Pérez
```

Tiene que cumplir `nombre\s*\+`: Uní las variables con +.

Explicación: El `+` pega los textos tal cual, sin espacios. Por eso hace falta sumar `" "` entre el nombre y el apellido.

Pista: Sumá tres cosas: el nombre, un espacio y el apellido.

*Alternativo, ordenar*

**2. Ordená las líneas para que el programa muestre `Hola, Juan`.**

Orden correcto:

```python
nombre = "Juan"
frase = "Hola, " + nombre
print(frase)
```

Explicación: Primero se crea `nombre`; después `frase` lo usa para armar el saludo, y al final se muestra.

Pista: ¿Qué variable necesita a cuál?

*Alternativo, completar*

**3. Completá para que el programa muestre `10`.**

```python
print(___("sol y luna"))
```

Piezas correctas, en orden: `len`. De más: `print`, `int`.

Explicación: `len()` cuenta los caracteres: `sol y luna` tiene 8 letras y 2 espacios, en total 10.

Pista: ¿Qué función cuenta caracteres?

*Alternativo, verdadero o falso*

**4. Este código muestra `2`.**

```python
print(len("a b"))
```

Respuesta: **Falso**

Explicación: Los espacios también son caracteres: `"a b"` tiene la `a`, el espacio y la `b`, así que `len()` da 3.

Pista: Contá también el espacio.

*Alternativo, escribir código*

**5. Escribí un programa que muestre cuántos caracteres tiene `"Tierra del Fuego"`, usando `len`.**

Una solución:

```python
print(len("Tierra del Fuego"))
```

Tiene que mostrar:

```
16
```

Tiene que cumplir `len\s*\(`: Usá len() para contar.

Explicación: `len` cuenta todos los caracteres, también los espacios: 6 letras, un espacio, 3 letras, otro espacio y 5 letras dan `16`.

Pista: Poné el texto entre comillas dentro de len().

*Alternativo, elegir*

**6. ¿Cuál de estas líneas muestra `Lote 4` sin error?**

- **[correcta]** `print("Lote " + str(4))`
- `print("Lote " + 4)`
- `print("Lote" + str(4))`
- `print(Lote + " 4")`

Explicación: Hay que convertir el 4 con `str()` y dejar el espacio dentro del primer texto. Sin `str()` da error y sin el espacio queda `Lote4`.

Pista: Revisá dos cosas: la conversión y el espacio.

*Alternativo, completar*

**7. Completá para que el programa muestre `Hola, Leo`.**

```python
nombre = "Leo"
print(___"Hola, {___}")
```

Piezas correctas, en orden: `f`, `nombre`. De más: `s`, `"nombre"`.

Explicación: La `f` antes de las comillas activa las llaves, y adentro va el nombre de la variable, sin comillas.

Pista: Una pieza va antes de las comillas y la otra, entre las llaves.

*Alternativo, elegir*

**8. ¿Qué muestra este código?**

```python
precio = 300
print(f"Dos cuestan {precio * 2}")
```

- **[correcta]** `Dos cuestan 600`
- `Dos cuestan {precio * 2}`
- `Dos cuestan 300300`
- `Dos cuestan precio * 2`

Explicación: Dentro de las llaves de una f-string se puede hacer una cuenta: `precio * 2` da 600.

Pista: ¿Qué hace Python con lo que está entre llaves?

### py1-05 · Tipos de datos

Conocés los tipos básicos de Python, averiguás de qué tipo es un dato y lo convertís en otro.

#### Tarjeta: Cada dato tiene un tipo

Cada valor en Python tiene un **tipo**, que dice qué clase de dato es y qué se puede hacer con él. Los cuatro básicos son:

- `int`: números enteros, como `42` o `-7`.
- `float`: números con decimales, como `3.14`.
- `str`: textos, como `"hola"`.
- `bool`: verdadero o falso, que se escriben `True` y `False`, con mayúscula.

```python
edad = 42          # int
altura = 1.75      # float
nombre = "Marta"   # str
socio = True       # bool
```

*Ejercicio, unir con flechas*

**1. Uní cada valor con su tipo.**

- `42` con int
- `4.2` con float
- `"42"` con str
- `False` con bool

Explicación: Un número sin punto es `int`, con punto es `float`, entre comillas es `str` aunque tenga números, y `True` o `False` son `bool`.

Pista: Fijate en el punto y en las comillas.

*Ejercicio, elegir*

**2. ¿De qué tipo es `"3.5"`, con comillas?**

- **[correcta]** `str`
- `float`
- `int`
- `bool`

Explicación: Las comillas mandan: cualquier cosa entre comillas es un texto, de tipo `str`, aunque parezca un número.

Pista: ¿Qué indican las comillas?

#### Tarjeta: Averiguar el tipo con type()

Si no estás seguro de qué tipo es un dato, la función `type()` te lo dice. Python responde con algo como `<class 'int'>`: lo importante es la palabra entre comillas.

El mismo número puede ser de tres tipos según cómo esté escrito: para Python, `5`, `5.0` y `"5"` no son lo mismo.

```python
print(type(5))
print(type(5.0))
print(type("5"))
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
print(type(10 / 2))
```

- **[correcta]** `<class 'float'>`
- `<class 'int'>`
- `<class 'str'>`
- `5.0`

Explicación: La división con `/` siempre da un `float`, así que el resultado, `5.0`, es de ese tipo.

Pista: Acordate de qué tipo da siempre la división con /.

*Ejercicio, escribir código*

**4. Escribí un programa que muestre el tipo de `3.14`, usando `type`.**

Una solución:

```python
print(type(3.14))
```

Tiene que mostrar:

```
<class 'float'>
```

Tiene que cumplir `type\s*\(`: Usá type() para averiguar el tipo.

Explicación: Un número con punto decimal es de tipo `float`, y `type` lo muestra como `<class 'float'>`.

Pista: Poné type(3.14) dentro de print().

#### Tarjeta: Convertir de un tipo a otro

Podés convertir un dato a otro tipo con funciones que se llaman igual que el tipo:

- `int("12")` convierte el texto en el entero `12`.
- `float("2.5")` lo convierte en el número `2.5`.
- `str(12)` convierte el número en el texto `"12"`.

Importa porque `"12" + "3"` une textos y da `"123"`, mientras que `12 + 3` suma y da `15`.

```python
texto = "12"
numero = int(texto)
print(numero + 3)
print(texto + "3")
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
print(int("40") + 2)
```

- **[correcta]** `42`
- `402`
- `40 + 2`
- Da un error

Explicación: `int("40")` convierte el texto en el número 40, y 40 más 2 da 42.

Pista: ¿Qué hace int() con el texto?

*Ejercicio, escribir código*

**6. Este programa da error porque `precio` es texto. Arreglalo para que muestre `2000`.**

Ya escrito al empezar:

```python
precio = "1500"
print(precio + 500)
```

Una solución:

```python
precio = "1500"
print(int(precio) + 500)
```

Tiene que mostrar:

```
2000
```

Tiene que cumplir `int\s*\(`: Convertí el texto en número con int().

Explicación: `"1500"` entre comillas es texto. `int(precio)` lo convierte en el número 1500, y así se le puede sumar 500.

Pista: Convertí precio en número entero dentro del print.

#### Tarjeta: Conversiones que fallan

No todo se puede convertir. `int("hola")` da un error (`ValueError`), porque `hola` no es un número. Tampoco funciona `int("3.5")`: para pasar ese texto a número hay que usar `float()`.

En cambio, `int()` sí acepta un `float`: le corta los decimales, sin redondear. `int(3.9)` da `3`.

```python
print(int(3.9))
print(float("3.5"))
print(int("007"))
```

*Ejercicio, unir con flechas*

**7. Uní cada conversión con su resultado.**

- `int(7.8)` con 7
- `float("7.8")` con 7.8
- `int("7.8")` con Error
- `str(7.8)` con "7.8"

Explicación: `int()` corta los decimales de un número, pero no acepta un texto con punto. `float()` sí lo convierte, y `str()` convierte el número en texto.

Pista: Fijate cuál recibe un texto con decimales.

*Ejercicio, elegir*

**8. ¿Cuál de estas conversiones da error?**

- **[correcta]** `int("diez")`
- `int("10")`
- `float("10")`
- `str(10)`

Explicación: `int()` solo entiende textos con cifras. `"diez"` está escrito con letras y da `ValueError`.

Pista: Buscá el texto que no tiene cifras.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. `true`, en minúscula, es un valor válido en Python.**

Respuesta: **Falso**

Explicación: Los valores booleanos se escriben con mayúscula: `True` y `False`. Escrito en minúscula, Python busca una variable llamada `true` y da error.

Pista: Fijate en la primera letra.

*Alternativo, elegir*

**2. ¿Cuál de estos valores es un `float`?**

- **[correcta]** `7.0`
- `7`
- `"7.0"`
- `True`

Explicación: Un número con punto es un `float`. `7` es `int`, `"7.0"` entre comillas es `str` y `True` es `bool`.

Pista: Buscá el número con punto y sin comillas.

*Alternativo, completar*

**3. Completá para que el programa muestre `<class 'int'>`.**

```python
print(___(7))
```

Piezas correctas, en orden: `type`. De más: `len`, `int`, `str`.

Explicación: `type()` responde de qué tipo es el dato: 7 es un entero, `int`.

Pista: ¿Qué función dice el tipo?

*Alternativo, unir con flechas*

**4. Uní cada línea con lo que muestra.**

- `type(8)` con <class 'int'>
- `type("8")` con <class 'str'>
- `type(8.5)` con <class 'float'>
- `type(False)` con <class 'bool'>

Explicación: Sin comillas y sin punto es `int`; con comillas, `str`; con punto, `float`; y `False` es `bool`.

Pista: Mirá las comillas y el punto.

*Alternativo, escribir código*

**5. Este programa muestra `22`. Cambialo para que sume los números y muestre `4`, sin tocar las dos primeras líneas.**

Ya escrito al empezar:

```python
a = "2"
b = "2"
print(a + b)
```

Una solución:

```python
a = "2"
b = "2"
print(int(a) + int(b))
```

Tiene que mostrar:

```
4
```

Tiene que cumplir `a\s*=\s*"2"`: Dejá a = "2" como está.

Tiene que cumplir `b\s*=\s*"2"`: Dejá b = "2" como está.

Explicación: Con textos, `+` los pega y da `22`. Si convertís cada uno con `int`, `+` suma números y da `4`.

Pista: Convertí a y b en números dentro del print.

*Alternativo, ordenar*

**6. Ordená las líneas para que el programa muestre `30`.**

Orden correcto:

```python
dato = "15"
numero = int(dato)
print(numero * 2)
```

Explicación: Primero se guarda el texto, después se convierte en número y recién ahí se puede multiplicar: 15 por 2 da 30.

Pista: ¿Qué hace falta antes de multiplicar?

*Alternativo, elegir*

**7. ¿Qué muestra este código?**

```python
print(int(9.99))
```

- **[correcta]** `9`
- `10`
- `9.99`
- Da un error

Explicación: `int()` corta los decimales sin redondear: de 9.99 queda 9.

Pista: ¿int() redondea o corta?

*Alternativo, escribir código*

**8. Escribí un programa que convierta el texto `"7.5"` en un número con decimales, le sume 2.5 y muestre el resultado.**

Una solución:

```python
print(float("7.5") + 2.5)
```

Tiene que mostrar:

```
10.0
```

Tiene que cumplir `float\s*\(`: Usá float() para convertir.

Explicación: `float` convierte el texto en el número 7.5. Sumado a 2.5 da `10.0`, con decimales porque los dos números los tienen.

Pista: Para números con decimales se usa float().

### py1-06 · Pedir datos con input

Hacés programas que le preguntan cosas a quien los usa y responden con lo que escribe.

#### Tarjeta: Preguntar con input()

Hasta ahora los programas mostraban cosas. Con `input()` también pueden **preguntar**: el programa se detiene, espera a que la persona escriba algo y presione Enter, y te devuelve lo que escribió.

Lo normal es guardar la respuesta en una variable para usarla después. Si en este programa la persona escribe `Dani`, se muestra `Hola, Dani`.

```python
nombre = input()
print("Hola,", nombre)
```

*Ejercicio, elegir*

**1. Si la persona escribe `verde`, ¿qué muestra el programa al final?**

```python
color = input()
print("Elegiste", color)
```

- **[correcta]** `Elegiste verde`
- `Elegiste color`
- `Elegiste input()`
- `verde`

Explicación: Lo que escribe la persona queda guardado en `color`, y `print()` muestra su valor.

Pista: ¿Qué guarda la variable color?

*Ejercicio, escribir código*

**2. Agregá un `print` que salude con `Hola,` y el nombre que escribió la persona.**

Ya escrito al empezar:

```python
nombre = input("¿Cómo te llamás? ")
```

Datos para input(): `Ana`

Una solución:

```python
nombre = input("¿Cómo te llamás? ")
print("Hola,", nombre)
```

Tiene que mostrar:

```
¿Cómo te llamás? Ana
Hola, Ana
```

Tiene que cumplir `print\s*\(.*nombre`: Mostrá el saludo con la variable nombre.

Explicación: Lo que escribe la persona queda guardado en `nombre`, y se usa como cualquier otra variable.

Pista: Usá print con el texto y la variable, separados por una coma.

#### Tarjeta: Mostrar la pregunta

Entre los paréntesis de `input()` podés poner un texto: se muestra antes de esperar la respuesta, para que la persona sepa qué tiene que escribir.

Conviene terminarlo con un espacio, así lo que escribe la persona no queda pegado a la pregunta.

```python
comida = input("¿Cuál es tu comida favorita? ")
print("A mí también me gusta", comida)
```

*Ejercicio, elegir*

**3. ¿Para qué sirve el texto que va entre los paréntesis de `input()`?**

- **[correcta]** Se muestra como pregunta antes de esperar la respuesta
- Es la respuesta que se guarda si la persona no escribe nada
- Es el nombre de la variable donde se guarda la respuesta
- Python lo ignora, como un comentario

Explicación: Es el mensaje que ve la persona: `input("Tu edad: ")` muestra `Tu edad: ` y espera.

Pista: Pensá en lo que ve la persona en pantalla.

*Ejercicio, completar*

**4. Completá para que el programa pregunte la edad.**

```python
edad = ___("¿Cuántos años tenés? ")
print("Tenés", edad, "años")
```

Piezas correctas, en orden: `input`. De más: `print`, `int`.

Explicación: `input()` muestra la pregunta y devuelve lo que escribe la persona, que queda guardado en `edad`.

Pista: ¿Qué función espera una respuesta?

#### Tarjeta: input() siempre da texto

Lo que devuelve `input()` es **siempre** un `str`, aunque la persona escriba un número. Si escribe `5`, recibís el texto `"5"`.

Por eso, si sumás lo que dio `input()`, se unen textos en vez de sumar números: `"5" + "5"` da `"55"`.

```python
dato = input("Escribí un número: ")
print(type(dato))
print(dato + dato)
```

*Ejercicio, elegir*

**5. Si la persona escribe `2` y después `3`, ¿qué muestra la última línea?**

```python
a = input()
b = input()
print(a + b)
```

- **[correcta]** `23`
- `5`
- `2 + 3`
- Da un error

Explicación: `a` y `b` son textos, `"2"` y `"3"`, así que `+` los une y queda `23`.

Pista: ¿De qué tipo es lo que devuelve input()?

*Ejercicio, verdadero o falso*

**6. Si la persona escribe `10`, `input()` devuelve el número entero 10.**

Respuesta: **Falso**

Explicación: `input()` siempre devuelve texto: devuelve `"10"`, de tipo `str`. Para usarlo como número hay que convertirlo.

Pista: ¿Qué tipo devuelve siempre input()?

#### Tarjeta: Convertir la respuesta

Para hacer cuentas con lo que escribe la persona, convertís la respuesta con `int()` o `float()`. Se puede hacer todo en una línea: `int(input("Tu edad: "))`. Python resuelve de adentro hacia afuera: primero pregunta y después convierte.

> **Ojo:** si la persona escribe algo que no es un número, como `hola`, `int()` da un error. Por ahora, suponé que escribe un número.

```python
edad = int(input("¿Cuántos años tenés? "))
print("El año que viene vas a tener", edad + 1)
```

*Ejercicio, ordenar*

**7. Ordená las líneas para que el programa pida un precio y muestre el doble.**

Orden correcto:

```python
texto = input("Precio: ")
precio = float(texto)
print(precio * 2)
```

Explicación: Primero se pide el dato, después se convierte en número y recién ahí se puede multiplicar.

Pista: ¿Qué hace falta antes de hacer la cuenta?

*Ejercicio, escribir código*

**8. Este programa muestra `45` en lugar de sumar. Arreglalo para que muestre `9`.**

Ya escrito al empezar:

```python
a = input("Primer número: ")
b = input("Segundo número: ")
print(a + b)
```

Datos para input(): `4`, `5`

Una solución:

```python
a = int(input("Primer número: "))
b = int(input("Segundo número: "))
print(a + b)
```

Tiene que mostrar:

```
Primer número: 4
Segundo número: 5
9
```

Explicación: `input()` siempre devuelve texto, y `"4" + "5"` es `"45"`. Con `int` se convierten en números antes de sumar.

Pista: Convertí lo que devuelve cada input con int().

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para guardar en `ciudad` lo que escriba la persona.**

```python
ciudad = ___()
print("Vivís en", ciudad)
```

Piezas correctas, en orden: `input`. De más: `print`, `str`, `type`.

Explicación: `input()` espera la respuesta y la devuelve, así que queda guardada en `ciudad`.

Pista: ¿Qué función lee lo que escribe la persona?

*Alternativo, ordenar*

**2. Ordená las líneas para que el programa pregunte un nombre y después salude.**

Orden correcto:

```python
print("¿Cómo te llamás?")
nombre = input()
print("Hola,", nombre)
```

Explicación: Primero se muestra la pregunta, después se espera la respuesta y al final se usa en el saludo.

Pista: ¿Qué tiene que ver la persona antes de escribir?

*Alternativo, escribir código*

**3. Agregá un `print` que muestre el nombre que escribió la persona seguido de `aprende Python`.**

Ya escrito al empezar:

```python
nombre = input("Tu nombre: ")
```

Datos para input(): `Leo`

Una solución:

```python
nombre = input("Tu nombre: ")
print(nombre, "aprende Python")
```

Tiene que mostrar:

```
Tu nombre: Leo
Leo aprende Python
```

Tiene que cumplir `print\s*\(\s*nombre`: Empezá el print con la variable nombre.

Explicación: Con una coma, `print` muestra la variable y el texto separados por un espacio.

Pista: Primero la variable, una coma y después el texto entre comillas.

*Alternativo, elegir*

**4. Si la persona escribe `gatos`, ¿qué muestra la última línea?**

```python
animal = input("Tu animal favorito: ")
print(f"Te gustan los {animal}")
```

- **[correcta]** `Te gustan los gatos`
- `Te gustan los {animal}`
- `Tu animal favorito: gatos`
- `Te gustan los animal`

Explicación: Primero se muestra la pregunta y la respuesta; después, la f-string reemplaza `{animal}` por `gatos`.

Pista: La última línea es la del print.

*Alternativo, escribir código*

**5. Cada entrada cuesta 2500. Completá el programa para que muestre el total a pagar por las entradas que pide la persona.**

Ya escrito al empezar:

```python
cantidad = input("¿Cuántas entradas? ")
```

Datos para input(): `3`

Una solución:

```python
cantidad = int(input("¿Cuántas entradas? "))
print(cantidad * 2500)
```

Tiene que mostrar:

```
¿Cuántas entradas? 3
7500
```

Explicación: Lo que devuelve `input()` es texto: hay que convertirlo con `int` para poder multiplicarlo. 3 entradas por 2500 dan `7500`.

Pista: Convertí la cantidad en número y multiplicala por 2500.

*Alternativo, elegir*

**6. Si la persona escribe `3.5`, ¿de qué tipo es lo que devuelve `input()`?**

- **[correcta]** `str`
- `float`
- `int`
- Depende de lo que escriba

Explicación: Siempre es `str`, escriba lo que escriba. Si necesitás un número con decimales, lo convertís con `float()`.

Pista: La respuesta no cambia según lo que se escriba.

*Alternativo, elegir*

**7. Si la persona escribe `21`, ¿qué muestra la última línea?**

```python
n = int(input("Un número: "))
print(n * 2)
```

- **[correcta]** `42`
- `2121`
- `21 * 2`
- Da un error

Explicación: `int()` convierte la respuesta en el número 21, y 21 por 2 da 42.

Pista: ¿La respuesta se usa como texto o como número?

*Alternativo, elegir*

**8. En `int(input())`, ¿qué pasa si la persona escribe `hola`?**

- **[correcta]** Da un error, porque `hola` no es un número
- Devuelve `0`
- Devuelve el texto `hola`
- Devuelve la cantidad de letras, `4`

Explicación: `int()` solo puede convertir textos que son números. Con `hola`, Python da un `ValueError`.

Pista: ¿Qué hace int() con un texto que no es un número?

## Unidad: Decisiones

### py1-07 · Comparaciones

Comparás valores y obtenés True o False, la base para que un programa tome decisiones.

#### Tarjeta: Verdadero o falso

Una **comparación** es una pregunta que solo puede responderse con sí o no. Python la contesta con un valor de tipo `bool`: `True` (verdadero) o `False` (falso).

Por ejemplo, `5 > 3` pregunta si 5 es mayor que 3, y Python responde `True`.

```python
print(5 > 3)
print(2 > 8)
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
print(10 > 20)
```

- **[correcta]** `False`
- `True`
- `10`
- `20`

Explicación: `10 > 20` pregunta si 10 es mayor que 20. No lo es, así que Python responde `False`.

Pista: ¿10 es mayor que 20?

*Ejercicio, escribir código*

**2. Escribí un programa que muestre si 15 es mayor que 9.**

Una solución:

```python
print(15 > 9)
```

Tiene que mostrar:

```
True
```

Tiene que cumplir `15\s*>\s*9`: Escribí la comparación: 15 > 9.

Explicación: La comparación `15 > 9` se cumple, así que Python responde `True`.

Pista: Poné la comparación dentro de print().

#### Tarjeta: Los operadores de comparación

Estos son los seis operadores para comparar:

| Operador | Pregunta |
|---|---|
| `==` | ¿son iguales? |
| `!=` | ¿son distintos? |
| `<` | ¿es menor? |
| `>` | ¿es mayor? |
| `<=` | ¿es menor o igual? |
| `>=` | ¿es mayor o igual? |

En `<=` y `>=` el signo `=` va siempre segundo.

```python
edad = 18
print(edad >= 18)
print(edad != 18)
```

*Ejercicio, unir con flechas*

**3. Uní cada operador con lo que pregunta.**

- `==` con son iguales
- `!=` con son distintos
- `<=` con es menor o igual
- `>=` con es mayor o igual

Explicación: Dos signos igual preguntan si son iguales; el signo de exclamación con igual, si son distintos. En `<=` y `>=` el igual se suma a menor o mayor.

Pista: El signo igual siempre va segundo.

*Ejercicio, elegir*

**4. ¿Qué muestra este código?**

```python
print(7 <= 7)
```

- **[correcta]** `True`
- `False`
- `7`
- Da un error

Explicación: `<=` pregunta si es menor **o igual**. 7 no es menor que 7, pero sí es igual, así que da `True`.

Pista: Leé el operador completo: menor o igual.

#### Tarjeta: = no es lo mismo que ==

Es un error muy común confundirlos:

- `=` **asigna**: guarda un valor en una variable.
- `==` **compara**: pregunta si dos valores son iguales.

`x = 5` guarda 5 en `x`. `x == 5` pregunta si `x` vale 5 y da `True` o `False`.

```python
x = 5
print(x == 5)
print(x == 6)
```

*Ejercicio, elegir*

**5. ¿Qué hace `nivel == 3`?**

- **[correcta]** Pregunta si `nivel` vale 3
- Guarda 3 en `nivel`
- Suma 3 a `nivel`
- Crea una variable nueva

Explicación: Con dos signos igual se compara: `nivel == 3` da `True` si `nivel` vale 3 y `False` si no. No cambia el valor de `nivel`.

Pista: Contá los signos igual.

*Ejercicio, completar*

**6. Completá: la primera línea guarda 10 en `x` y la segunda pregunta si `x` vale 10.**

```python
x ___ 10
print(x ___ 10)
```

Piezas correctas, en orden: `=`, `==`. De más: `=>`, `!=`.

Explicación: Con un `=` se guarda el valor; con `==` se pregunta si son iguales. Como `x` vale 10, se muestra `True`.

Pista: Primero se asigna y después se compara.

#### Tarjeta: Comparar textos

También podés comparar textos con `==` y `!=`. Python los compara letra por letra, así que tienen que ser exactamente iguales: mayúsculas, acentos y espacios incluidos.

`"sí" == "Sí"` da `False`, porque uno empieza con minúscula y el otro no.

```python
clave = "mate123"
print(clave == "mate123")
print(clave == "Mate123")
```

*Ejercicio, elegir*

**7. ¿Cuál de estas comparaciones da `True`?**

- **[correcta]** `"hola" == "hola"`
- `"hola" == "Hola"`
- `"hola" == "hola "`
- `"hola" != "hola"`

Explicación: Los textos tienen que coincidir en todo: una mayúscula o un espacio al final ya los hace distintos.

Pista: Buscá diferencias de mayúsculas y espacios.

*Ejercicio, escribir código*

**8. Agregá un `print` que muestre si `clave` es igual a `"Sendero"`, con mayúscula.**

Ya escrito al empezar:

```python
clave = "sendero"
```

Una solución:

```python
clave = "sendero"
print(clave == "Sendero")
```

Tiene que mostrar:

```
False
```

Tiene que cumplir `==`: Compará con ==.

Explicación: Python distingue mayúsculas: `sendero` y `Sendero` son textos distintos, así que la comparación da `False`.

Pista: Para preguntar si son iguales se usan dos signos igual.

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para que el programa muestre `True`.**

```python
print(9 ___ 4)
```

Piezas correctas, en orden: `>`. De más: `<`, `=`, `+`.

Explicación: `9 > 4` pregunta si 9 es mayor que 4, y lo es. Con `<` daría `False`, y con `=` Python daría error.

Pista: Buscá la comparación que se cumple.

*Alternativo, elegir*

**2. ¿De qué tipo es el resultado de `3 < 7`?**

- **[correcta]** `bool`
- `int`
- `str`
- `float`

Explicación: Toda comparación da `True` o `False`, que son valores de tipo `bool`.

Pista: ¿Qué tipo tienen True y False?

*Alternativo, completar*

**3. Completá para comprobar si `edad` es mayor o igual a 18.**

```python
edad = 18
print(edad ___ 18)
```

Piezas correctas, en orden: `>=`. De más: `=>`, `>`, `==`.

Explicación: `>=` es "mayor o igual", con el igual en segundo lugar. `=>` no existe en Python, y `>` dejaría afuera al 18.

Pista: El signo igual va segundo.

*Alternativo, escribir código*

**4. Agregá un `print` que muestre si `temperatura` es distinta de 37.**

Ya escrito al empezar:

```python
temperatura = 38
```

Una solución:

```python
temperatura = 38
print(temperatura != 37)
```

Tiene que mostrar:

```
True
```

Tiene que cumplir `!=`: Usá != para preguntar si son distintos.

Explicación: `!=` pregunta si son distintos. 38 no es 37, así que se muestra `True`.

Pista: El operador de distinto lleva un signo de exclamación y un igual.

*Alternativo, escribir código*

**5. Escribí dos líneas: la primera guarda 3 en `goles` y la segunda muestra si `goles` vale 5.**

Una solución:

```python
goles = 3
print(goles == 5)
```

Tiene que mostrar:

```
False
```

Tiene que cumplir `goles\s*=\s*3`: Guardá 3 en goles con un solo =.

Tiene que cumplir `goles\s*==\s*5`: Preguntá con ==: goles == 5.

Explicación: Con un `=` se guarda el valor; con `==` se pregunta. Como `goles` vale 3, la pregunta da `False`.

Pista: Un signo igual para guardar y dos para comparar.

*Alternativo, elegir*

**6. ¿Qué muestra este código?**

```python
a = 4
b = 4
print(a == b)
```

- **[correcta]** `True`
- `False`
- `4`
- Da un error

Explicación: `a` y `b` valen 4, así que `a == b` pregunta si 4 es igual a 4: `True`.

Pista: ¿Qué valor guarda cada variable?

*Alternativo, completar*

**7. Completá para que el programa muestre `True`.**

```python
print("Sol" ___ "sol")
```

Piezas correctas, en orden: `!=`. De más: `==`, `=`.

Explicación: `Sol` y `sol` son distintos por la mayúscula, así que preguntar si son distintos con `!=` da `True`.

Pista: ¿Son iguales o distintos esos textos?

*Alternativo, elegir*

**8. ¿Qué muestra este código?**

```python
respuesta = "si"
print(respuesta == "sí")
```

- **[correcta]** `False`
- `True`
- `si`
- Da un error

Explicación: Para Python, `si` y `sí` son textos distintos: uno tiene tilde y el otro no. Por eso la comparación da `False`.

Pista: Mirá la tilde.

### py1-08 · Decidir con if y else

Tu programa elige qué hacer según una condición: si se cumple hace una cosa y, si no, otra.

#### Tarjeta: Decidir con if

Con `if` (en inglés, "si") el programa ejecuta algo **solo si** se cumple una condición. Se escribe `if`, la condición y dos puntos.

Las líneas que dependen del `if` van debajo, corridas hacia la derecha. Si la condición da `False`, Python las salta y sigue con lo que viene después.

```python
temperatura = 32
if temperatura > 30:
    print("Hace calor")
print("Fin del pronóstico")
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
saldo = 50
if saldo > 100:
    print("Podés comprar")
print("Listo")
```

- **[correcta]** `Listo`
- `Podés comprar` y `Listo`
- `Podés comprar`
- Nada

Explicación: 50 no es mayor que 100, así que la condición da `False` y se salta el `print` de adentro. La última línea no depende del `if` y se ejecuta igual.

Pista: ¿Se cumple la condición?

*Ejercicio, escribir código*

**2. Agregá un `if` que muestre `Alcanza` si `saldo` es mayor o igual a 1000.**

Ya escrito al empezar:

```python
saldo = 1500
```

Una solución:

```python
saldo = 1500
if saldo >= 1000:
    print("Alcanza")
```

Tiene que mostrar:

```
Alcanza
```

Tiene que cumplir `if\s+.*saldo`: La condición del if tiene que usar saldo.

Explicación: Se escribe `if`, la condición y dos puntos. La línea que depende de la condición va abajo, corrida hacia la derecha.

Pista: No te olvides de los dos puntos ni de la sangría.

#### Tarjeta: La sangría marca el bloque

Los espacios al principio de la línea se llaman **sangría**. En Python no son decoración: indican qué líneas forman parte del `if`. Todas las líneas del bloque llevan la misma sangría; lo habitual son 4 espacios.

La primera línea sin sangría marca el final del bloque: esa se ejecuta siempre.

```python
puntos = 5
if puntos > 10:
    print("Ganaste")
    print("Pasás de nivel")
print("Partida terminada")
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
x = 1
if x > 5:
    print("A")
    print("B")
print("C")
```

- **[correcta]** `C`
- `B` y `C`
- `A`, `B` y `C`
- Nada

Explicación: `A` y `B` tienen sangría, así que las dos dependen del `if`, y como 1 no es mayor que 5 se saltan. `C` no tiene sangría y se muestra siempre.

Pista: Fijate qué líneas tienen sangría.

*Ejercicio, ordenar*

**4. Ordená las líneas para que el programa muestre `Aprobado` si la nota es 6 o más.**

Orden correcto:

```python
nota = 8
if nota >= 6:
    print("Aprobado")
```

Explicación: Primero se crea la variable, después va la condición y, debajo y con sangría, lo que se hace si se cumple.

Pista: La línea con sangría va debajo del if.

#### Tarjeta: Si no: else

Con `else` ("si no") indicás qué hacer cuando la condición **no** se cumple. Va a la misma altura que el `if`, termina con dos puntos y tiene su propio bloque con sangría.

De los dos bloques se ejecuta siempre uno solo: el del `if` si la condición da `True`, el del `else` si da `False`.

```python
dinero = 800
precio = 1000
if dinero >= precio:
    print("Te alcanza")
else:
    print("Te faltan", precio - dinero)
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
numero = 7
if numero % 2 == 0:
    print("Par")
else:
    print("Impar")
```

- **[correcta]** `Impar`
- `Par`
- `Par` y `Impar`
- Nada

Explicación: El resto de dividir 7 por 2 es 1, no 0, así que la condición da `False` y se ejecuta el bloque del `else`.

Pista: Calculá el resto de 7 dividido 2.

*Ejercicio, completar*

**6. Completá para que el programa muestre `Frío` cuando no hace calor.**

```python
grados = 12
if grados > 25:
    print("Calor")
___
    print("Frío")
```

Piezas correctas, en orden: `else:`. De más: `else`, `if:`.

Explicación: `else` va a la altura del `if` y, como toda línea que abre un bloque, termina con dos puntos.

Pista: No te olvides de los dos puntos.

#### Tarjeta: Decidir con lo que escribe la persona

Lo más útil del `if` es reaccionar a lo que escribe la persona: pedís un dato con `input()`, lo convertís si hace falta y decidís con él.

Recordá que `input()` devuelve texto: para compararlo con números, primero lo convertís con `int()`.

```python
edad = int(input("¿Cuántos años tenés? "))
if edad >= 18:
    print("Sos mayor de edad")
else:
    print("Sos menor de edad")
```

*Ejercicio, elegir*

**7. Si la persona escribe `Sendero`, con mayúscula, ¿qué muestra la última línea?**

```python
clave = input("Clave: ")
if clave == "sendero":
    print("Bienvenida")
else:
    print("Clave incorrecta")
```

- **[correcta]** `Clave incorrecta`
- `Bienvenida`
- `Sendero`
- Da un error

Explicación: La comparación distingue mayúsculas: `Sendero` no es igual a `sendero`, así que se ejecuta el `else`.

Pista: Compará letra por letra.

*Ejercicio, escribir código*

**8. Completá el programa: si la nota es 7 o más, que muestre `Promocionás`; si no, `Vas a final`.**

Ya escrito al empezar:

```python
nota = int(input("Nota: "))
```

Datos para input(): `7`

Una solución:

```python
nota = int(input("Nota: "))
if nota >= 7:
    print("Promocionás")
else:
    print("Vas a final")
```

Tiene que mostrar:

```
Nota: 7
Promocionás
```

Tiene que cumplir `\belse\s*:`: Usá else para el otro camino.

Explicación: Con 7 justo se promociona, así que la condición es `nota >= 7`. Con `>` el 7 quedaría afuera.

Pista: 7 o más se escribe con >=.

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para que el programa avise cuando la nota es 10.**

```python
nota = 10
___ nota == 10___
    print("Nota perfecta")
```

Piezas correctas, en orden: `if`, `:`. De más: `else`, `;`.

Explicación: Se escribe `if`, la condición y dos puntos. Debajo, con sangría, va lo que pasa si se cumple.

Pista: La línea empieza con una palabra y termina con un signo.

*Alternativo, elegir*

**2. ¿Qué muestra este código?**

```python
lluvia = True
if lluvia:
    print("Llevá paraguas")
print("Buen día")
```

- **[correcta]** `Llevá paraguas` y después `Buen día`
- Solo `Buen día`
- Solo `Llevá paraguas`
- Da un error

Explicación: `lluvia` vale `True`, así que la condición se cumple y se muestra el aviso. Después, la última línea se ejecuta siempre.

Pista: Una variable que vale True ya sirve como condición.

*Alternativo, escribir código*

**3. Este programa da error. Arreglalo para que muestre `Mayor de edad`.**

Ya escrito al empezar:

```python
edad = 20
if edad >= 18:
print("Mayor de edad")
```

Una solución:

```python
edad = 20
if edad >= 18:
    print("Mayor de edad")
```

Tiene que mostrar:

```
Mayor de edad
```

Tiene que cumplir `if\s+edad`: Dejá el if: el arreglo es la sangría.

Explicación: Las líneas que dependen de un `if` van corridas hacia la derecha. Sin esa sangría, Python da un error.

Pista: ¿Qué le falta a la línea del print?

*Alternativo, elegir*

**4. ¿Qué muestra este código?**

```python
x = 10
if x > 5:
    print("A")
print("B")
```

- **[correcta]** `A` y `B`
- Solo `A`
- Solo `B`
- Nada

Explicación: 10 es mayor que 5, así que se muestra `A`. `B` no tiene sangría: no depende del `if` y se muestra siempre.

Pista: Fijate qué línea está fuera del bloque.

*Alternativo, verdadero o falso*

**5. Si un `if` tiene `else`, puede pasar que se ejecuten los dos bloques.**

Respuesta: **Falso**

Explicación: Se ejecuta uno solo: el del `if` si la condición da `True`, o el del `else` si da `False`. Nunca los dos.

Pista: ¿La condición puede ser True y False a la vez?

*Alternativo, ordenar*

**6. Ordená las líneas para que el programa muestre `Te alcanza` si tenés suficiente dinero y `No te alcanza` si no.**

Orden correcto:

```python
dinero = 500
if dinero >= 300:
    print("Te alcanza")
else:
    print("No te alcanza")
```

Explicación: Después de crear `dinero` va el `if` con su bloque, y a la misma altura del `if`, el `else` con el suyo.

Pista: El else va a la altura del if.

*Alternativo, elegir*

**7. Si la persona escribe `0`, ¿qué muestra la última línea?**

```python
n = int(input("Un número: "))
if n > 0:
    print("Positivo")
else:
    print("Cero o negativo")
```

- **[correcta]** `Cero o negativo`
- `Positivo`
- `0`
- Nada

Explicación: 0 no es mayor que 0, así que la condición da `False` y se ejecuta el `else`.

Pista: ¿0 es mayor que 0?

*Alternativo, escribir código*

**8. Este programa da error cuando la persona escribe su edad. Arreglalo para que muestre `Adulto`.**

Ya escrito al empezar:

```python
edad = input("Edad: ")
if edad >= 18:
    print("Adulto")
```

Datos para input(): `30`

Una solución:

```python
edad = int(input("Edad: "))
if edad >= 18:
    print("Adulto")
```

Tiene que mostrar:

```
Edad: 30
Adulto
```

Explicación: `input()` devuelve texto, y un texto no se puede comparar con un número. Con `int` la edad pasa a ser un número.

Pista: Convertí lo que devuelve input en número.

### py1-09 · Más caminos: elif, and, or y not

Elegís entre más de dos caminos con elif y combinás condiciones con and, or y not.

#### Tarjeta: Más de dos caminos con elif

Cuando hay más de dos opciones, usás `elif` (abreviatura de "else if", "si no, si"). Podés poner todos los `elif` que necesites entre el `if` y el `else`.

Python revisa las condiciones de arriba hacia abajo y ejecuta el bloque de la **primera** que da `True`. Las demás ya no se revisan.

```python
nota = 7
if nota >= 9:
    print("Excelente")
elif nota >= 6:
    print("Aprobado")
else:
    print("Desaprobado")
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
hora = 15
if hora < 12:
    print("Buen día")
elif hora < 20:
    print("Buenas tardes")
else:
    print("Buenas noches")
```

- **[correcta]** `Buenas tardes`
- `Buen día`
- `Buenas noches`
- `Buenas tardes` y `Buenas noches`

Explicación: 15 no es menor que 12, pero sí es menor que 20: la primera condición verdadera es la del `elif`.

Pista: Revisá las condiciones de arriba hacia abajo.

*Ejercicio, ordenar*

**2. Ordená las líneas para que el programa muestre `Calor` si `grados` es mayor que 30, `Templado` si es mayor que 15 y `Frío` en los demás casos.**

Orden correcto:

```python
if grados > 30:
    print("Calor")
elif grados > 15:
    print("Templado")
else:
    print("Frío")
```

Explicación: Va primero la condición más exigente (más de 30), después la siguiente (más de 15) y al final el `else` para todo lo demás.

Pista: Empezá por la temperatura más alta.

#### Tarjeta: El orden de las condiciones importa

Como Python se queda con la primera condición verdadera, el orden en que las escribís cambia el resultado. Si una condición más amplia va primero, tapa a las más específicas.

En este ejemplo, un 10 cumple `nota >= 6` y nunca llega a "Excelente". La regla: de la condición más exigente a la menos exigente.

```python
nota = 10
# Mal ordenado: un 10 muestra "Aprobado"
if nota >= 6:
    print("Aprobado")
elif nota >= 9:
    print("Excelente")
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
edad = 70
if edad >= 18:
    print("Adulto")
elif edad >= 65:
    print("Jubilado")
else:
    print("Menor")
```

- **[correcta]** `Adulto`
- `Jubilado`
- `Adulto` y `Jubilado`
- `Menor`

Explicación: 70 ya cumple la primera condición, `edad >= 18`, así que se muestra `Adulto` y las demás no se revisan.

Pista: ¿Cuál es la primera condición que se cumple?

*Ejercicio, escribir código*

**4. Escribí un `if` con `elif` y `else` que muestre `Multa grave` si `velocidad` es mayor que 130, `Multa` si es mayor que 110 y `Bien` en los demás casos.**

Ya escrito al empezar:

```python
velocidad = 135
```

Una solución:

```python
velocidad = 135
if velocidad > 130:
    print("Multa grave")
elif velocidad > 110:
    print("Multa")
else:
    print("Bien")
```

Tiene que mostrar:

```
Multa grave
```

Tiene que cumplir `\belif\b`: Usá elif para el segundo camino.

Tiene que cumplir `\belse\s*:`: Usá else para los demás casos.

Explicación: Python revisa las condiciones de arriba hacia abajo y entra en la primera que se cumple. Por eso la más exigente, mayor que 130, va primero.

Pista: Empezá por la condición más alta.

#### Tarjeta: Combinar condiciones con and y or

A veces una decisión depende de dos condiciones:

- `and` ("y"): da `True` solo si **las dos** son verdaderas.
- `or` ("o"): da `True` si **al menos una** es verdadera.

Por ejemplo, para subir a un juego hay que tener 12 años o más **y** medir 140 centímetros o más.

```python
edad = 14
altura = 135
print(edad >= 12 and altura >= 140)
print(edad >= 12 or altura >= 140)
```

*Ejercicio, elegir*

**5. ¿Cuál de estas expresiones da `True`?**

- **[correcta]** `5 > 3 or 2 > 4`
- `5 > 3 and 2 > 4`
- `5 < 3 or 2 > 4`
- `5 < 3 and 2 < 4`

Explicación: Con `or` alcanza con que una parte sea verdadera, y `5 > 3` lo es. Con `and` harían falta las dos.

Pista: Resolvé cada comparación y después aplicá and u or.

*Ejercicio, escribir código*

**6. Agregá un `if` que muestre `Descuento` si `edad` es menor que 12 o mayor que 65, usando `or`.**

Ya escrito al empezar:

```python
edad = 70
```

Una solución:

```python
edad = 70
if edad < 12 or edad > 65:
    print("Descuento")
```

Tiene que mostrar:

```
Descuento
```

Tiene que cumplir `\bor\b`: Uní las dos condiciones con or.

Explicación: Con `or` alcanza con que se cumpla una de las dos condiciones. 70 no es menor que 12, pero sí es mayor que 65.

Pista: Escribí las dos comparaciones completas, unidas con or.

#### Tarjeta: Dar vuelta una condición con not

`not` invierte un valor: `not True` da `False` y `not False` da `True`. Sirve para preguntar lo contrario de algo, como "si **no** está lloviendo".

Podés combinarlo con `and` y `or`. Si una condición se vuelve difícil de leer, usá paréntesis para dejar claro qué va junto.

```python
lloviendo = False
if not lloviendo:
    print("Salgo a correr")
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
print(not 5 > 3)
```

- **[correcta]** `False`
- `True`
- `5`
- Da un error

Explicación: Primero se resuelve la comparación, `5 > 3`, que da `True`. Después `not` lo da vuelta: `False`.

Pista: Resolvé la comparación y después aplicá not.

*Ejercicio, unir con flechas*

**8. Uní cada condición con lo que significa.**

- `not abierto` con no está abierto
- `abierto and barato` con está abierto y es barato
- `abierto or barato` con está abierto o es barato
- `not barato` con no es barato

Explicación: `not` niega lo que sigue, `and` pide las dos cosas y `or` se conforma con una.

Pista: Leé cada palabra en castellano: no, y, o.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. En un `if` con varios `elif`, se pueden ejecutar varios bloques si varias condiciones son verdaderas.**

Respuesta: **Falso**

Explicación: Python ejecuta solo el bloque de la primera condición verdadera y saltea el resto, aunque otras también se cumplan.

Pista: ¿Qué pasa después de encontrar la primera condición verdadera?

*Alternativo, completar*

**2. Completá para que el programa tenga tres caminos.**

```python
puntos = 50
if puntos > 80:
    print("Oro")
___ puntos > 40:
    print("Plata")
___
    print("Bronce")
```

Piezas correctas, en orden: `elif`, `else:`. De más: `if`, `else`.

Explicación: `elif` agrega un camino que se revisa solo si el anterior no se cumplió, y `else:` cubre todo lo demás.

Pista: El segundo camino tiene condición; el último, no.

*Alternativo, elegir*

**3. ¿En qué orden conviene revisar estas condiciones para clasificar un puntaje?**

- **[correcta]** `puntos >= 90`, después `puntos >= 70` y después `puntos >= 50`
- `puntos >= 50`, después `puntos >= 70` y después `puntos >= 90`
- `puntos >= 70`, después `puntos >= 50` y después `puntos >= 90`
- Da lo mismo el orden

Explicación: De la más exigente a la menos exigente. Si `puntos >= 50` fuera primero, un 95 entraría ahí y nunca llegaría a la categoría más alta.

Pista: Pensá qué pasa con un 95 en cada orden.

*Alternativo, escribir código*

**4. Este programa muestra `Mayor que 10`, aunque 50 también es mayor que 40. Cambiá el orden de las condiciones para que muestre `Mayor que 40`.**

Ya escrito al empezar:

```python
x = 50
if x > 10:
    print("Mayor que 10")
elif x > 40:
    print("Mayor que 40")
```

Una solución:

```python
x = 50
if x > 40:
    print("Mayor que 40")
elif x > 10:
    print("Mayor que 10")
```

Tiene que mostrar:

```
Mayor que 40
```

Tiene que cumplir `\belif\b`: Mantené el if y el elif, en el otro orden.

Explicación: Python entra en la primera condición que se cumple y saltea las demás. La más exigente tiene que ir primero.

Pista: Intercambiá las dos condiciones con sus print.

*Alternativo, escribir código*

**5. Agregá un `if` que muestre `Puede votar` si `edad` es 16 o más y además `tiene_dni` es verdadero, usando `and`.**

Ya escrito al empezar:

```python
edad = 20
tiene_dni = True
```

Una solución:

```python
edad = 20
tiene_dni = True
if edad >= 16 and tiene_dni:
    print("Puede votar")
```

Tiene que mostrar:

```
Puede votar
```

Tiene que cumplir `\band\b`: Uní las dos condiciones con and.

Explicación: Con `and` se tienen que cumplir las dos condiciones. `tiene_dni` ya es `True` o `False`, así que se puede usar directo.

Pista: Uní edad >= 16 y tiene_dni con and.

*Alternativo, elegir*

**6. ¿Qué muestra este código?**

```python
tiene_entrada = True
edad = 10
if tiene_entrada and edad >= 13:
    print("Puede pasar")
else:
    print("No puede pasar")
```

- **[correcta]** `No puede pasar`
- `Puede pasar`
- `Puede pasar` y `No puede pasar`
- Da un error

Explicación: Tiene entrada, pero 10 no es mayor o igual a 13. Con `and` tienen que cumplirse las dos, así que se ejecuta el `else`.

Pista: ¿Se cumplen las dos condiciones?

*Alternativo, completar*

**7. Completá para que el programa muestre `Hay stock` cuando el producto no está agotado.**

```python
agotado = False
if ___ agotado:
    print("Hay stock")
```

Piezas correctas, en orden: `not`. De más: `and`, `or`.

Explicación: `not agotado` da `True` cuando `agotado` vale `False`, así que se muestra el mensaje.

Pista: Hay que dar vuelta el valor de agotado.

*Alternativo, verdadero o falso*

**8. `not (3 == 3)` da `False`.**

Respuesta: **Verdadero**

Explicación: `3 == 3` da `True`, y `not` lo da vuelta: el resultado es `False`.

Pista: Resolvé primero el paréntesis.

## Unidad: Repetir

### py1-10 · Repetir con while

Repetís instrucciones mientras se cumpla una condición, sin escribirlas una y otra vez.

#### Tarjeta: Repetir mientras se cumpla algo

Un **bucle** repite un bloque de código. Con `while` ("mientras") se repite **mientras** la condición dé `True`. Se escribe igual que un `if`: la condición, dos puntos y el bloque con sangría.

Cada vez que termina el bloque, Python vuelve a revisar la condición. Cuando da `False`, sale del bucle y sigue con lo que viene después.

```python
n = 1
while n <= 3:
    print(n)
    n = n + 1
print("Listo")
```

*Ejercicio, elegir*

**1. ¿Qué números muestra este código, en orden?**

```python
n = 1
while n <= 4:
    print(n)
    n = n + 1
```

- **[correcta]** 1, 2, 3, 4
- 1, 2, 3
- 0, 1, 2, 3, 4
- 2, 3, 4, 5

Explicación: `n` empieza en 1 y sube de a uno. Cuando llega a 5, la condición `n <= 4` da `False` y el bucle termina, así que el 5 no se muestra.

Pista: Seguí el valor de `n` en cada vuelta.

*Ejercicio, escribir código*

**2. Escribí un `while` que cuente para atrás desde 3: tiene que mostrar 3, 2 y 1, uno por línea.**

Ya escrito al empezar:

```python
n = 3
```

Una solución:

```python
n = 3
while n > 0:
    print(n)
    n = n - 1
```

Tiene que mostrar:

```
3
2
1
```

Tiene que cumplir `\bwhile\b`: Usá while para repetir.

Explicación: El bucle se repite mientras `n` sea mayor que 0. En cada vuelta muestra `n` y le resta 1, hasta que llega a 0 y termina.

Pista: Adentro del while, mostrá n y después restale 1.

#### Tarjeta: Contadores

La forma más común de usar `while` es con un **contador**: una variable que cambia en cada vuelta hasta que la condición deja de cumplirse.

El contador puede subir de a uno, de a varios o bajar, según lo que necesites. Los atajos `+=` y `-=` vienen muy bien acá.

```python
cuenta = 3
while cuenta > 0:
    print(cuenta)
    cuenta -= 1
print("Despegue")
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
n = 0
while n < 10:
    n += 3
print(n)
```

- **[correcta]** `12`
- `9`
- `10`
- `3`

Explicación: `n` va pasando por 3, 6, 9 y 12. Con 9 todavía se cumple `n < 10` y da otra vuelta; con 12 ya no, y se muestra 12.

Pista: Anotá el valor de `n` después de cada vuelta.

*Ejercicio, ordenar*

**4. Ordená las líneas para que el programa muestre `5`, `10` y `15`, uno por línea.**

Orden correcto:

```python
n = 5
while n <= 15:
    print(n)
    n += 5
```

Explicación: El contador empieza en 5; dentro del bucle primero se muestra y después aumenta. Si aumentara antes de mostrarse, empezaría en 10.

Pista: Dentro del bucle, ¿qué va primero: mostrar o aumentar?

#### Tarjeta: Cuidado con los bucles infinitos

Si la condición nunca llega a ser `False`, el bucle no termina más: es un **bucle infinito**. Pasa, por ejemplo, si te olvidás de actualizar el contador.

Antes de escribir un `while`, preguntate qué línea del bloque hace que, tarde o temprano, la condición deje de cumplirse.

> **Ojo:** si un programa queda atrapado en un bucle infinito, en la terminal lo detenés con Ctrl + C.

```python
n = 1
while n <= 3:
    print(n)
    # falta sumarle 1 a n: este bucle no termina nunca
```

*Ejercicio, elegir*

**5. ¿Qué pasa con este bucle?**

```python
n = 5
while n > 0:
    print(n)
    n += 1
```

- **[correcta]** No termina nunca, porque `n` crece y siempre es mayor que 0
- Muestra 5, 4, 3, 2 y 1
- Muestra solo el 5
- Da un error

Explicación: `n` empieza en 5 y en cada vuelta aumenta, así que `n > 0` se cumple siempre. Para una cuenta regresiva habría que usar `n -= 1`.

Pista: ¿El contador se acerca o se aleja de cumplir la condición de salida?

*Ejercicio, completar*

**6. Completá para que el bucle termine.**

```python
n = 1
while n < 4:
    print(n)
    ___
```

Piezas correctas, en orden: `n += 1`. De más: `n -= 1`, `n = 1`.

Explicación: Sumándole 1 en cada vuelta, `n` llega a 4 y la condición `n < 4` deja de cumplirse. Con las otras opciones, `n` nunca llega.

Pista: ¿Qué tiene que pasarle a `n` para llegar a 4?

#### Tarjeta: Repetir hasta que la persona escriba algo

`while` también sirve cuando no sabés cuántas vueltas va a haber. Por ejemplo, podés seguir preguntando hasta que la persona escriba la respuesta esperada.

Un truco común: crear la variable antes del bucle con un valor que haga entrar la primera vez, y pedir el dato adentro.

```python
respuesta = ""
while respuesta != "salir":
    respuesta = input("Escribí salir para terminar: ")
print("Chau")
```

*Ejercicio, elegir*

**7. Si la persona escribe `1111`, después `0000` y después `1234`, ¿qué muestra la última línea?**

```python
clave = ""
intentos = 0
while clave != "1234":
    clave = input("Clave: ")
    intentos += 1
print("Intentos:", intentos)
```

- **[correcta]** `Intentos: 3`
- `Intentos: 2`
- `Intentos: 1`
- `Intentos: 0`

Explicación: Cada vuelta pide la clave y suma un intento. Con `1234`, en el tercer intento, la condición deja de cumplirse y se muestra el total: 3.

Pista: Contá cuántas veces se pide la clave.

*Ejercicio, escribir código*

**8. Este programa termina sin preguntar nada. Arreglá la condición para que pregunte hasta que la persona escriba `sí`.**

Ya escrito al empezar:

```python
r = ""
while r == "sí":
    r = input("¿Seguimos? ")
print("Listo")
```

Datos para input(): `no`, `tal vez`, `sí`

Una solución:

```python
r = ""
while r != "sí":
    r = input("¿Seguimos? ")
print("Listo")
```

Tiene que mostrar:

```
¿Seguimos? no
¿Seguimos? tal vez
¿Seguimos? sí
Listo
```

Explicación: Al principio `r` está vacía, así que `r == "sí"` da `False` y el bucle ni empieza. Tiene que repetirse mientras `r` sea distinta de `sí`.

Pista: ¿Mientras qué tiene que seguir preguntando?

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para que el programa muestre los números del 1 al 5.**

```python
n = 1
___ n <= 5:
    print(n)
    n = n + 1
```

Piezas correctas, en orden: `while`. De más: `if`, `for`.

Explicación: `while` repite el bloque mientras `n <= 5`. Con `if` se ejecutaría una sola vez y mostraría solo el 1.

Pista: Hace falta algo que repita.

*Alternativo, elegir*

**2. ¿Qué muestra este código?**

```python
x = 10
while x < 5:
    print(x)
    x = x + 1
print("Fin")
```

- **[correcta]** `Fin`
- `10` y `Fin`
- Nada
- Los números del 10 al 4

Explicación: La condición `x < 5` ya es `False` al empezar, porque `x` vale 10. El bloque no se ejecuta ni una vez y el programa sigue con `Fin`.

Pista: ¿Se cumple la condición la primera vez?

*Alternativo, escribir código*

**3. Completá con un `while` que sume los números del 1 al 4 en `total`, y después mostrá el total.**

Ya escrito al empezar:

```python
total = 0
n = 1
```

Una solución:

```python
total = 0
n = 1
while n <= 4:
    total += n
    n += 1
print(total)
```

Tiene que mostrar:

```
10
```

Pruebas:

```python
assert total == 10, "total tiene que terminar en 10"
```

Tiene que cumplir `\bwhile\b`: Usá while para repetir.

Explicación: En cada vuelta se suma `n` al total y `n` aumenta en 1: 1 + 2 + 3 + 4 da `10`.

Pista: Adentro del while van dos cosas: sumar n al total y aumentar n.

*Alternativo, elegir*

**4. ¿Qué números muestra este código, en orden?**

```python
n = 10
while n > 0:
    print(n)
    n -= 4
```

- **[correcta]** 10, 6, 2
- 10, 6, 2, -2
- 10, 6
- 6, 2

Explicación: `n` baja de a 4: 10, 6 y 2. Después pasa a -2 y, como ya no es mayor que 0, el bucle termina sin mostrarlo.

Pista: Restale 4 cada vez y revisá la condición.

*Alternativo, verdadero o falso*

**5. Si dentro del `while` nada cambia la condición, el bucle se repite para siempre.**

Respuesta: **Verdadero**

Explicación: Si la condición empieza siendo `True` y nada la cambia, sigue siendo `True` en cada vuelta y el bucle nunca termina.

Pista: ¿Qué haría que la condición cambie?

*Alternativo, elegir*

**6. ¿Termina este bucle?**

```python
x = 0
while x != 5:
    x += 2
```

- **[correcta]** No: `x` pasa de 4 a 6 y nunca vale exactamente 5
- Sí, cuando `x` llega a 5
- Sí, después de dos vueltas
- No, porque `x` empieza en 0

Explicación: `x` toma los valores 0, 2, 4, 6, 8 y así: se saltea el 5, así que `x != 5` se cumple siempre. Con `x < 5` sí terminaría.

Pista: Anotá los valores de `x` vuelta por vuelta.

*Alternativo, escribir código*

**7. Completá el programa para que siga pidiendo números mientras no sea 0, los vaya sumando y al final muestre la suma.**

Ya escrito al empezar:

```python
suma = 0
n = int(input("Número: "))
```

Datos para input(): `5`, `2`, `0`

Una solución:

```python
suma = 0
n = int(input("Número: "))
while n != 0:
    suma += n
    n = int(input("Número: "))
print(suma)
```

Tiene que mostrar:

```
Número: 5
Número: 2
Número: 0
7
```

Explicación: El bucle suma el número y pide otro, mientras no sea 0. Con 5 y 2 la suma da `7`, y el 0 lo termina.

Pista: Adentro del while, sumá n y volvé a pedir un número con el mismo input.

*Alternativo, elegir*

**8. ¿Para qué se crea `respuesta = ""` antes del `while`?**

- **[correcta]** Para que la variable exista y el bucle entre la primera vez
- Para borrar lo que escribió la persona
- Porque `input()` necesita una variable vacía
- Para que el bucle termine enseguida

Explicación: La condición usa `respuesta`, así que tiene que existir antes. Como `""` es distinto de `salir`, el bucle entra y hace la primera pregunta.

Pista: ¿Qué pasaría en la primera revisión si la variable no existiera?

### py1-11 · Repetir con for y range

Repetís algo una cantidad fija de veces con for y range, y recorrés un texto letra por letra.

#### Tarjeta: Repetir una cantidad de veces

Cuando sabés cuántas veces querés repetir algo, `for` es más cómodo que `while`. Con `for i in range(3):` el bloque se repite 3 veces.

En cada vuelta, la variable `i` toma un valor distinto. Python la actualiza solo: no hace falta sumarle 1 ni preocuparse por bucles infinitos.

```python
for i in range(3):
    print("Hola")
```

*Ejercicio, elegir*

**1. ¿Cuántas veces muestra `Paso` este código?**

```python
for i in range(4):
    print("Paso")
```

- **[correcta]** 4
- 3
- 5
- 1

Explicación: `range(4)` hace que el bloque se repita 4 veces.

Pista: Mirá el número de range().

*Ejercicio, completar*

**2. Completá para que el programa muestre `Hola` 5 veces.**

```python
___ i in range(5):
    print("Hola")
```

Piezas correctas, en orden: `for`. De más: `while`, `if`.

Explicación: La forma es `for variable in range(cantidad):`. Con `while` o `if` esa línea no funciona.

Pista: Es el bucle que va con range().

#### Tarjeta: range() empieza en 0

`range(5)` genera los números 0, 1, 2, 3 y 4: empieza en **0** y llega hasta uno **antes** del número que le pasás. Son 5 números, pero el 5 no está.

Podés usar la variable del `for` dentro del bloque, por ejemplo para numerar.

```python
for i in range(3):
    print("Vuelta", i)
```

*Ejercicio, elegir*

**3. ¿Qué números muestra este código, en orden?**

```python
for i in range(4):
    print(i)
```

- **[correcta]** 0, 1, 2, 3
- 1, 2, 3, 4
- 0, 1, 2, 3, 4
- 1, 2, 3

Explicación: `range(4)` empieza en 0 y termina uno antes del 4: 0, 1, 2 y 3.

Pista: ¿Dónde empieza range() y dónde termina?

*Ejercicio, escribir código*

**4. Escribí un `for` con `range` que muestre los números del 0 al 4, uno por línea.**

Una solución:

```python
for i in range(5):
    print(i)
```

Tiene que mostrar:

```
0
1
2
3
4
```

Tiene que cumplir `\bfor\b`: Usá for para repetir.

Tiene que cumplir `range\s*\(`: Usá range().

Explicación: `range(5)` genera 0, 1, 2, 3 y 4: empieza en 0 y llega hasta el número anterior al que le pasás.

Pista: ¿Qué número va en range para terminar en 4?

#### Tarjeta: Elegir el inicio, el fin y el paso

`range()` acepta hasta tres números:

- `range(1, 6)` va del 1 al 5: el primero es el **inicio** y el segundo, el **fin**, que no se incluye.
- `range(0, 10, 2)` agrega el **paso**: va de 2 en 2 y da 0, 2, 4, 6 y 8.
- Con un paso negativo cuenta hacia atrás: `range(5, 0, -1)` da 5, 4, 3, 2 y 1.

```python
for n in range(1, 6):
    print(n)
```

*Ejercicio, unir con flechas*

**5. Uní cada range con los números que genera.**

- `range(3)` con 0, 1, 2
- `range(1, 4)` con 1, 2, 3
- `range(0, 6, 2)` con 0, 2, 4
- `range(3, 0, -1)` con 3, 2, 1

Explicación: Con un número empieza en 0; con dos, el primero es el inicio; el tercero es el paso. El fin nunca se incluye.

Pista: Empezá por el que tiene un solo número.

*Ejercicio, escribir código*

**6. Escribí un `for` que muestre 5, 10, 15 y 20, eligiendo el inicio, el fin y el paso de `range`.**

Una solución:

```python
for n in range(5, 21, 5):
    print(n)
```

Tiene que mostrar:

```
5
10
15
20
```

Tiene que cumplir `range\s*\(\s*5\s*,`: Empezá el range en 5.

Explicación: Empieza en 5, avanza de a 5 y el fin tiene que pasar el 20, porque el último número no se incluye: `range(5, 21, 5)`.

Pista: range(inicio, fin, paso), y el fin no se incluye.

#### Tarjeta: Recorrer un texto

`for` no solo trabaja con `range()`: también puede recorrer un texto, **letra por letra**. En cada vuelta, la variable toma el siguiente carácter.

Es útil para contar o revisar caracteres. Por ejemplo, este programa cuenta las letras `a` de una palabra.

```python
palabra = "banana"
cuenta = 0
for letra in palabra:
    if letra == "a":
        cuenta += 1
print(cuenta)
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
for letra in "sol":
    print(letra)
```

- **[correcta]** `s`, `o` y `l`, una letra por línea
- `sol` tres veces
- `sol`
- Solo `s`

Explicación: El `for` recorre el texto letra por letra, y cada `print()` muestra una letra en su propia línea.

Pista: ¿Qué toma la variable en cada vuelta?

*Ejercicio, ordenar*

**8. Ordená las líneas para que el programa cuente las letras `e` de `teclado` y muestre el total.**

Orden correcto:

```python
total = 0
for c in "teclado":
    if c == "e":
        total += 1
print(total)
```

Explicación: El contador empieza en 0 antes del bucle; adentro, el `if` suma uno por cada `e`, y el resultado se muestra al final, fuera del bucle.

Pista: El print va al final y sin sangría.

#### Ejercicios alternativos

*Alternativo, escribir código*

**1. Escribí un `for` que muestre `Práctica` cuatro veces.**

Una solución:

```python
for i in range(4):
    print("Práctica")
```

Tiene que mostrar:

```
Práctica
Práctica
Práctica
Práctica
```

Tiene que cumplir `\bfor\b`: Usá for para repetir.

Explicación: Con `range(4)` el bucle da cuatro vueltas, y en cada una se ejecuta el `print`.

Pista: for i in range(...) y el print corrido hacia la derecha.

*Alternativo, ordenar*

**2. Ordená las líneas para que el programa muestre `Vamos` tres veces y al final `Listo`.**

Orden correcto:

```python
for i in range(3):
    print("Vamos")
print("Listo")
```

Explicación: La línea con sangría se repite dentro del `for`; la que no tiene sangría va después y se ejecuta una sola vez.

Pista: ¿Qué línea se repite?

*Alternativo, completar*

**3. Completá para que el programa muestre los números del 0 al 6.**

```python
for n in range(___):
    print(n)
```

Piezas correctas, en orden: `7`. De más: `6`, `0`.

Explicación: `range(7)` da 0, 1, 2, 3, 4, 5 y 6: siempre llega hasta uno antes del número que le pasás.

Pista: El número que ponés no se incluye.

*Alternativo, elegir*

**4. ¿Qué muestra la última línea de este código?**

```python
for i in range(3):
    print(i * 10)
```

- **[correcta]** `20`
- `30`
- `10`
- `0`

Explicación: La última vuelta es con `i` igual a 2, porque `range(3)` termina en 2. Y 2 por 10 da 20.

Pista: ¿Cuál es el último valor de `i`?

*Alternativo, completar*

**5. Completá para que el programa muestre `2`, `4`, `6` y `8`.**

```python
for n in range(2, ___, 2):
    print(n)
```

Piezas correctas, en orden: `10`. De más: `8`, `6`.

Explicación: El fin no se incluye: para que el 8 entre, el fin tiene que ser mayor que 8. Con 10, va 2, 4, 6 y 8.

Pista: El fin queda afuera.

*Alternativo, escribir código*

**6. Escribí un `for` con `range` y paso -1 que muestre 5, 4, 3, 2 y 1.**

Una solución:

```python
for n in range(5, 0, -1):
    print(n)
```

Tiene que mostrar:

```
5
4
3
2
1
```

Tiene que cumplir `-\s*1\s*\)`: Usá un paso de -1.

Explicación: Con paso -1, `range` cuenta para atrás: empieza en 5 y para antes de llegar al 0.

Pista: El fin es el número donde para, sin incluirlo.

*Alternativo, completar*

**7. Completá para recorrer la palabra letra por letra.**

```python
for letra ___ "mate":
    print(letra)
```

Piezas correctas, en orden: `in`. De más: `=`, `of`.

Explicación: El `for` siempre lleva `in`: `for letra in "mate":` toma una letra por vuelta.

Pista: Es la misma palabra que usás con range().

*Alternativo, elegir*

**8. ¿Qué muestra este código?**

```python
n = 0
for c in "hola mundo":
    n += 1
print(n)
```

- **[correcta]** `10`
- `9`
- `2`
- `8`

Explicación: El bucle da una vuelta por cada carácter, y el espacio también cuenta: 9 letras más el espacio son 10.

Pista: ¿El espacio cuenta como carácter?

### py1-12 · Listas

Guardás varios datos en una sola variable, los buscás por su posición, agregás nuevos y los recorrés.

#### Tarjeta: Muchos datos en una variable

Una **lista** guarda varios valores en orden, dentro de una sola variable. Se escribe entre corchetes, con los valores separados por comas.

Puede tener textos, números o una mezcla, y también puede estar vacía: `[]`. Al mostrar una lista, Python escribe los textos con comillas simples.

```python
frutas = ["manzana", "pera", "uva"]
notas = [7, 9, 10]
print(frutas)
```

*Ejercicio, elegir*

**1. ¿Cuál de estas líneas crea bien una lista?**

- **[correcta]** `dias = ["lunes", "martes"]`
- `dias = ("lunes" "martes")`
- `dias = [lunes, martes]`
- `dias = "lunes", "martes"]`

Explicación: La lista va entre corchetes, con los valores separados por comas, y los textos entre comillas.

Pista: Fijate en los corchetes, las comillas y las comas.

*Ejercicio, escribir código*

**2. Creá una lista llamada `frutas` con `"banana"`, `"pera"` y `"uva"`, en ese orden, y mostrala.**

Una solución:

```python
frutas = ["banana", "pera", "uva"]
print(frutas)
```

Tiene que mostrar:

```
['banana', 'pera', 'uva']
```

Pruebas:

```python
assert frutas == ["banana", "pera", "uva"], "La lista frutas no tiene lo pedido"
```

Explicación: Una lista va entre corchetes, con los elementos separados por comas. `print` la muestra con sus corchetes y comillas.

Pista: Los elementos van entre corchetes, separados por comas.

#### Tarjeta: Cada elemento tiene una posición

Cada elemento de la lista tiene una posición, llamada **índice**. Como en `range()`, se empieza a contar desde **0**: el primer elemento es `lista[0]`, el segundo `lista[1]`, y así.

También podés contar desde el final con números negativos: `lista[-1]` es el último. Si pedís una posición que no existe, Python da un error (`IndexError`).

```python
frutas = ["manzana", "pera", "uva"]
print(frutas[0])
print(frutas[2])
print(frutas[-1])
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
colores = ["rojo", "verde", "azul"]
print(colores[1])
```

- **[correcta]** `verde`
- `rojo`
- `azul`
- Da un error

Explicación: Los índices empiezan en 0: `rojo` es el 0, `verde` el 1 y `azul` el 2.

Pista: Empezá a contar desde 0.

*Ejercicio, completar*

**4. Completá para mostrar `Leo`, el último de la lista.**

```python
nombres = ["Ana", "Luis", "Leo"]
print(nombres[___])
```

Piezas correctas, en orden: `2`. De más: `3`, `1`.

Explicación: Hay tres elementos, en las posiciones 0, 1 y 2. `Leo` está en la 2; la 3 no existe y daría error.

Pista: Con tres elementos, el último índice no es 3.

#### Tarjeta: Agregar y contar

Las listas pueden crecer: con `lista.append(valor)` agregás un elemento **al final**. Se escribe el nombre de la lista, un punto y `append`.

Con `len(lista)` sabés cuántos elementos tiene, igual que con los textos. Y podés cambiar un elemento asignando en su posición: `lista[0] = "nuevo"`.

```python
compras = ["pan", "leche"]
compras.append("yerba")
compras[0] = "galletitas"
print(compras)
print(len(compras))
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
nums = [1, 2]
nums.append(3)
nums.append(4)
print(len(nums))
```

- **[correcta]** `4`
- `2`
- `3`
- `[1, 2, 3, 4]`

Explicación: La lista empieza con 2 elementos y `append()` agrega dos más: `len()` da 4.

Pista: ¿Cuántos elementos quedan al final?

*Ejercicio, ordenar*

**6. Ordená las líneas para que el programa muestre `['mate', 'facturas']`.**

Orden correcto:

```python
pedido = []
pedido.append("mate")
pedido.append("facturas")
print(pedido)
```

Explicación: Primero se crea la lista vacía; después se agregan los elementos en el orden en que tienen que quedar, y al final se muestra.

Pista: `append()` agrega siempre al final.

#### Tarjeta: Recorrer una lista

Con `for` podés recorrer una lista elemento por elemento, igual que un texto. En cada vuelta, la variable toma el siguiente valor de la lista.

Es la forma más común de trabajar con listas: mostrar cada elemento, sumarlos todos o buscar alguno.

```python
precios = [100, 250, 50]
total = 0
for p in precios:
    total += p
print("Total:", total)
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
animales = ["perro", "gato", "loro"]
for a in animales:
    print(a)
```

- **[correcta]** `perro`, `gato` y `loro`, uno por línea
- `['perro', 'gato', 'loro']`
- Solo `perro`
- `a` tres veces

Explicación: El `for` da una vuelta por cada elemento, y en cada una `a` vale uno de los animales.

Pista: ¿Qué valor toma `a` en cada vuelta?

*Ejercicio, escribir código*

**8. Recorré `gastos` con un `for`, sumá cada gasto en `total` y mostrá el total al final.**

Ya escrito al empezar:

```python
gastos = [1500, 700, 2300]
total = 0
```

Una solución:

```python
gastos = [1500, 700, 2300]
total = 0
for g in gastos:
    total += g
print(total)
```

Tiene que mostrar:

```
4500
```

Pruebas:

```python
assert total == 4500, "total tiene que ser 4500"
```

Tiene que cumplir `\bfor\b`: Usá for para recorrer la lista.

Explicación: El `for` toma un gasto por vuelta y lo suma al total. El `print` va afuera del bucle, para mostrar el total una sola vez.

Pista: El print va sin sangría, después del for.

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para crear una lista con tres colores.**

```python
colores = ___"rojo", "verde", "azul"___
```

Piezas correctas, en orden: `[`, `]`. De más: `(`, `{`.

Explicación: Las listas se escriben entre corchetes: `[` para abrir y `]` para cerrar.

Pista: Las listas usan corchetes.

*Alternativo, elegir*

**2. ¿Qué muestra este código?**

```python
numeros = [4, 8, 15]
print(numeros)
```

- **[correcta]** `[4, 8, 15]`
- `4, 8, 15`
- `4 8 15`
- `numeros`

Explicación: Al mostrar una lista completa, Python la escribe con sus corchetes y comas.

Pista: ¿Cómo se ve una lista entera en pantalla?

*Alternativo, verdadero o falso*

**3. Este código muestra `c`.**

```python
letras = ["a", "b", "c"]
print(letras[3])
```

Respuesta: **Falso**

Explicación: Hay 3 elementos, en las posiciones 0, 1 y 2. La posición 3 no existe y Python da un error (`IndexError`). Para la `c` se usa `letras[2]` o `letras[-1]`.

Pista: ¿Cuál es el índice del último elemento?

*Alternativo, unir con flechas*

**4. Con `dias = ["lun", "mar", "mié", "jue"]`, uní cada índice con lo que devuelve.**

- `dias[0]` con lun
- `dias[1]` con mar
- `dias[2]` con mié
- `dias[-1]` con jue

Explicación: Se cuenta desde 0: `lun` es el 0, `mar` el 1 y `mié` el 2. El índice `-1` es el último, `jue`.

Pista: El primero es el 0 y el último, el -1.

*Alternativo, completar*

**5. Completá para agregar `"queso"` al final de la lista.**

```python
lista = ["pan", "jamón"]
lista.___("queso")
print(lista)
```

Piezas correctas, en orden: `append`. De más: `add`, `len`, `push`.

Explicación: `append()` agrega un elemento al final de la lista. `add` y `push` existen en otros lenguajes o tipos de datos, pero no en las listas de Python.

Pista: Es la palabra que viste en la tarjeta.

*Alternativo, escribir código*

**6. Agregá `"yerba"` al final de la lista con `append` y después mostrá cuántos elementos tiene.**

Ya escrito al empezar:

```python
compras = ["leche", "pan"]
```

Una solución:

```python
compras = ["leche", "pan"]
compras.append("yerba")
print(len(compras))
```

Tiene que mostrar:

```
3
```

Pruebas:

```python
assert compras == ["leche", "pan", "yerba"], "yerba tiene que quedar al final de compras"
```

Tiene que cumplir `\.append\s*\(`: Usá append() para agregar.

Tiene que cumplir `len\s*\(`: Usá len() para contar.

Explicación: `append` agrega un elemento al final de la lista, y `len` cuenta cuántos hay: ahora son `3`.

Pista: Primero compras.append(...) y después print(len(...)).

*Alternativo, escribir código*

**7. Recorré la lista con un `for` y saludá a cada persona: tiene que mostrar `Hola, Ana`, `Hola, Beto` y `Hola, Caro`.**

Ya escrito al empezar:

```python
nombres = ["Ana", "Beto", "Caro"]
```

Una solución:

```python
nombres = ["Ana", "Beto", "Caro"]
for n in nombres:
    print("Hola,", n)
```

Tiene que mostrar:

```
Hola, Ana
Hola, Beto
Hola, Caro
```

Tiene que cumplir `\bfor\b`: Usá for para recorrer la lista.

Explicación: En cada vuelta, la variable del `for` toma un nombre de la lista, en orden, y el `print` lo saluda.

Pista: for n in nombres: y el print corrido hacia la derecha.

*Alternativo, elegir*

**8. ¿Qué muestra este código?**

```python
notas = [6, 9, 7]
mayor = 0
for n in notas:
    if n > mayor:
        mayor = n
print(mayor)
```

- **[correcta]** `9`
- `7`
- `6`
- `22`

Explicación: El bucle guarda en `mayor` cada número que supera al anterior: primero 6, después 9. El 7 no supera al 9, así que queda 9.

Pista: Seguí el valor de `mayor` vuelta por vuelta.
