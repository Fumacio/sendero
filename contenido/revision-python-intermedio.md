# Python desde cero · Intermedio

Copia para revisar las 12 lecciones. Cada lección tiene 4 tarjetas y 8 ejercicios; los 8 ejercicios alternativos aparecen cuando la lección se repite.

## Unidad: Funciones

### py2-01 · Tus propias funciones

Agrupás instrucciones bajo un nombre con def y las usás todas las veces que quieras.

#### Tarjeta: Definir una función

Una **función** es un grupo de instrucciones con nombre. Se define con `def`, el nombre, paréntesis y dos puntos; las instrucciones van abajo, con sangría.

Definirla no la ejecuta: Python solo aprende que existe. Por eso este ejemplo muestra únicamente `Listo`.

```python
def saludar():
    print("Hola")
    print("¿Cómo estás?")

print("Listo")
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
def avisar():
    print("Atención")

print("Fin")
```

- **[correcta]** `Fin`
- `Atención`
- `Atención`, `Fin`
- Nada

Explicación: La función se define, pero nadie la llama, así que su `print` no se ejecuta. Solo se muestra `Fin`.

Pista: ¿En algún lugar se llama a avisar()?

*Ejercicio, ordenar*

**2. Ordená las líneas para definir la función `despedir` y después llamarla.**

Orden correcto:

```python
def despedir():
    print("Chau")
despedir()
```

Explicación: Primero va la definición, con el `print` adentro y con sangría. La llamada va después y sin sangría: antes de la definición, Python todavía no conocería la función.

Pista: Una función se puede usar recién después de definirla.

#### Tarjeta: Llamar a una función

Para ejecutar una función se la **llama**: se escribe su nombre con paréntesis. Cada llamada ejecuta todas sus instrucciones, en orden.

Podés llamarla todas las veces que quieras, y desde cualquier parte del programa que venga después de la definición.

```python
def separador():
    print("----------")

separador()
print("Menú")
separador()
```

*Ejercicio, elegir*

**3. ¿Cuántas líneas muestra este código?**

```python
def linea():
    print("*")
    print("**")

linea()
linea()
linea()
```

- **[correcta]** 6
- 2
- 3
- 5

Explicación: Cada llamada ejecuta los dos `print` de la función, y hay tres llamadas: 3 por 2 son 6 líneas.

Pista: Contá cuántas líneas muestra cada llamada.

*Ejercicio, escribir código*

**4. Definí una función `aplaudir` que muestre `Bravo` y llamala dos veces.**

Una solución:

```python
def aplaudir():
    print("Bravo")

aplaudir()
aplaudir()
```

Tiene que mostrar:

```
Bravo
Bravo
```

Tiene que cumplir `def\s+aplaudir\s*\(`: Definí la función con def aplaudir():

Explicación: La función se define una vez y se llama dos: cada llamada muestra `Bravo`.

Pista: Primero def aplaudir(): con el print adentro, y después dos llamadas sin sangría.

#### Tarjeta: Parámetros: datos para la función

Entre los paréntesis de `def` podés poner un **parámetro**: una variable que recibe un dato cada vez que llamás a la función.

El valor que pasás en la llamada se llama **argumento**. Así, la misma función sirve para datos distintos.

```python
def saludar(nombre):
    print("Hola,", nombre)

saludar("Ana")
saludar("Leo")
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
def doble(n):
    print(n * 2)

doble(4)
doble(10)
```

- **[correcta]** `8`, `20`
- `4`, `10`
- `n * 2`, `n * 2`
- `8`

Explicación: En la primera llamada `n` vale 4 y se muestra 8; en la segunda vale 10 y se muestra 20.

Pista: ¿Cuánto vale n en cada llamada?

*Ejercicio, escribir código*

**6. Definí `cuadrado(n)`, que muestre `n` multiplicado por sí mismo, y llamala con 7.**

Una solución:

```python
def cuadrado(n):
    print(n * n)

cuadrado(7)
```

Tiene que mostrar:

```
49
```

Tiene que cumplir `def\s+cuadrado\s*\(\s*n\s*\)`: Definí la función con def cuadrado(n):

Tiene que cumplir `cuadrado\s*\(\s*7\s*\)`: Llamala con 7: cuadrado(7).

Explicación: El 7 de la llamada se guarda en el parámetro `n`, y la función muestra 7 por 7, que da `49`.

Pista: Adentro de la función, `print(n * n)`.

#### Tarjeta: Para qué sirven

Las funciones evitan repetir código: si algo se hace en varios lugares, lo escribís una vez y lo llamás donde haga falta.

También ordenan el programa, porque un buen nombre, como `mostrar_ticket`, dice qué hace ese grupo de líneas. Y si hay que corregir algo, se cambia en un solo lugar.

```python
def titulo(texto):
    print("==", texto, "==")

titulo("Ventas")
titulo("Gastos")
```

*Ejercicio, unir con flechas*

**7. Uní cada parte con lo que es.**

- `def` con empieza la definición
- `saludar("Ana")` con una llamada
- `nombre, en def saludar(nombre)` con un parámetro
- `"Ana", en saludar("Ana")` con un argumento

Explicación: `def` empieza la definición. El parámetro es la variable de la definición, y el argumento es el valor concreto que se pasa en la llamada.

Pista: El parámetro está en la definición; el argumento, en la llamada.

*Ejercicio, completar*

**8. Completá para definir la función y llamarla con el texto `Cata`.**

```python
___ felicitar(nombre):
    print("Felicidades,", nombre)

felicitar(___)
```

Piezas correctas, en orden: `def`, `"Cata"`. De más: `function`, `Cata`, `nombre`.

Explicación: Las funciones se definen con `def`. En la llamada, el texto va entre comillas: sin comillas, Python buscaría una variable llamada `Cata`.

Pista: La palabra para definir funciones tiene tres letras.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Este código muestra `A`.**

```python
def f():
    print("A")
```

Respuesta: **Falso**

Explicación: Definir una función solo se la enseña a Python. Sus instrucciones se ejecutan recién cuando alguien la llama, y acá nadie la llama.

Pista: ¿Qué hace falta para que se ejecute el print?

*Alternativo, completar*

**2. Completá para definir la función `bienvenida`.**

```python
def bienvenida___
    print("Bienvenida")

bienvenida()
```

Piezas correctas, en orden: `():`. De más: `()`, `:`, `[]:`.

Explicación: Después del nombre van los paréntesis y los dos puntos: `def bienvenida():`. Sin alguno de los dos, Python da error.

Pista: Faltan los paréntesis y algo más.

*Alternativo, escribir código*

**3. Definí una función `menu` que muestre `1. Jugar` y `2. Salir`, en dos líneas, y llamala una vez.**

Una solución:

```python
def menu():
    print("1. Jugar")
    print("2. Salir")

menu()
```

Tiene que mostrar:

```
1. Jugar
2. Salir
```

Tiene que cumplir `def\s+menu\s*\(`: Definí la función con def menu():

Explicación: Los dos `print` van adentro de la función, con la misma sangría. Al llamarla una vez, se ejecutan los dos.

Pista: Los dos print con sangría, y la llamada al final, sin sangría.

*Alternativo, elegir*

**4. ¿Qué muestra este código?**

```python
def hola():
    print("Hola")

hola
print("Fin")
```

- **[correcta]** `Fin`
- `Hola`, `Fin`
- Da un error
- `hola`, `Fin`

Explicación: Sin paréntesis, `hola` nombra la función pero no la llama. Para ejecutarla hace falta escribir `hola()`.

Pista: Mirá la línea donde aparece hola: ¿tiene paréntesis?

*Alternativo, escribir código*

**5. Definí `presentar(ciudad)`, que muestre `Soy de` y la ciudad, y llamala con `"Salta"`.**

Una solución:

```python
def presentar(ciudad):
    print("Soy de", ciudad)

presentar("Salta")
```

Tiene que mostrar:

```
Soy de Salta
```

Tiene que cumplir `def\s+presentar\s*\(\s*ciudad\s*\)`: Definí la función con def presentar(ciudad):

Explicación: El argumento `"Salta"` se guarda en el parámetro `ciudad`, y el `print` lo muestra después de `Soy de`.

Pista: Adentro de la función, un print con el texto y la variable, separados por una coma.

*Alternativo, elegir*

**6. ¿Qué pasa al ejecutar este código?**

```python
def triple(n):
    print(n * 3)

triple()
```

- **[correcta]** Da un error
- Muestra `0`
- Muestra `3`
- No muestra nada

Explicación: La función tiene un parámetro, así que hay que pasarle un valor. Llamarla con los paréntesis vacíos da un error.

Pista: ¿Cuántos datos espera triple?

*Alternativo, elegir*

**7. ¿Qué ventaja tiene poner en una función algo que el programa hace en varios lugares?**

- **[correcta]** Se escribe una vez y, si hay que corregirlo, se cambia en un solo lugar
- El programa ya no necesita sangría
- Python lo ejecuta solo al empezar
- Las variables dejan de hacer falta

Explicación: Con una función, el código repetido queda en un solo lugar: se llama donde haga falta y cualquier arreglo se hace una vez.

Pista: Pensá en qué pasa cuando hay que corregir algo que está repetido.

*Alternativo, escribir la respuesta*

**8. Escribí exactamente lo que muestra este programa.**

```python
def saludar(nombre):
    print("Hola,", nombre)

saludar("Sol")
```

Respuesta exacta: `Hola, Sol`

Explicación: El argumento `"Sol"` llega a `nombre`, y `print` lo muestra después de `Hola,`, separado por un espacio.

Pista: ¿Qué valor recibe nombre?

### py2-02 · Devolver un resultado

Con return, una función te devuelve un valor que podés guardar, usar en cuentas o mostrar.

#### Tarjeta: Devolver con return

Muchas funciones calculan algo y lo **devuelven** con `return`. El valor devuelto queda en el lugar de la llamada, como si la llamada se reemplazara por el resultado.

Así lo podés guardar en una variable y usarlo después.

```python
def doble(n):
    return n * 2

resultado = doble(6)
print(resultado)
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
def mitad(n):
    return n / 2

print(mitad(9))
```

- **[correcta]** `4.5`
- `4`
- `9`
- Nada

Explicación: La función devuelve 9 / 2, que es `4.5`, y el `print` de afuera muestra ese valor.

Pista: La división con / da decimales.

*Ejercicio, escribir código*

**2. Definí `siguiente(n)`, que devuelva el número que sigue a `n`.**

Ya escrito al empezar:

```python
def siguiente(n):
    pass
```

Una solución:

```python
def siguiente(n):
    return n + 1
```

Pruebas:

```python
assert siguiente(4) == 5, "siguiente(4) tendría que devolver 5"
assert siguiente(-1) == 0, "siguiente(-1) tendría que devolver 0"
```

Tiene que cumplir `\breturn\b`: Usá return para devolver el resultado.

Explicación: `return n + 1` devuelve el número siguiente. Las pruebas llaman a la función con distintos valores y revisan lo que devuelve.

Pista: Cambiá pass por un return con la cuenta.

#### Tarjeta: return no es print

`print` **muestra** un valor en la pantalla; `return` lo **devuelve** al lugar de la llamada, para que el programa lo siga usando.

Una función que solo hace `print` no devuelve nada útil: lo que muestra no se puede guardar ni sumar.

```python
def por_diez(n):
    return n * 10

x = por_diez(5)
print(x + 1)
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
def precio_final(p):
    return p * 2

precio_final(100)
print("Listo")
```

- **[correcta]** `Listo`
- `200`, `Listo`
- `100`, `Listo`
- Da un error

Explicación: La función devuelve 200, pero nadie guarda ni muestra ese valor: `return` no muestra nada por sí solo. Solo se ve `Listo`.

Pista: ¿Hay algún print que muestre lo que devuelve?

*Ejercicio, unir con flechas*

**4. Uní cada línea con lo que hace.**

- `print(total)` con muestra el valor en pantalla
- `return total` con devuelve el valor a quien llamó
- `x = calcular()` con guarda lo que devuelve la función
- `def calcular():` con empieza a definir la función

Explicación: `print` muestra y `return` devuelve. Para usar lo que se devuelve, se guarda la llamada en una variable.

Pista: Mostrar en pantalla no es lo mismo que devolver.

#### Tarjeta: Usar lo que devuelve

Una llamada que devuelve un valor se puede usar en cualquier lugar donde iría un número o un texto: en una cuenta, en un `if`, dentro de otra llamada o entre las llaves de una f-string.

```python
def con_recargo(precio):
    return precio + precio // 10

total = con_recargo(1000) + 500
print(total)
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
def cuadrado(n):
    return n * n

print(cuadrado(3) + cuadrado(4))
```

- **[correcta]** `25`
- `49`
- `9`, `16`
- `7`

Explicación: `cuadrado(3)` devuelve 9 y `cuadrado(4)` devuelve 16. Se suman los dos valores y da 25.

Pista: Reemplazá cada llamada por lo que devuelve.

*Ejercicio, escribir código*

**6. Definí `es_par(n)`, que devuelva `True` si `n` es par y `False` si no.**

Ya escrito al empezar:

```python
def es_par(n):
    pass
```

Una solución:

```python
def es_par(n):
    return n % 2 == 0
```

Pruebas:

```python
assert es_par(4) == True, "es_par(4) tendría que devolver True"
assert es_par(7) == False, "es_par(7) tendría que devolver False"
assert es_par(0) == True, "es_par(0) tendría que devolver True"
```

Tiene que cumplir `\breturn\b`: Usá return.

Explicación: Un número es par si el resto de dividirlo por 2 es 0. La comparación `n % 2 == 0` ya da `True` o `False`, así que se puede devolver directo.

Pista: Usá el resto de dividir por 2.

#### Tarjeta: Sin return: None

Si una función no tiene `return`, igual devuelve algo: el valor especial `None`, que significa que no hay nada.

Es un error común: escribir un `print` adentro de la función y después intentar usar el resultado.

```python
def saludo():
    print("Hola")

x = saludo()
print(x)
```

*Ejercicio, elegir*

**7. ¿Qué muestra la última línea?**

```python
def avisar(msg):
    print(msg)

r = avisar("Cuidado")
print(r)
```

- **[correcta]** `None`
- `Cuidado`
- `msg`
- Da un error

Explicación: `avisar` muestra el mensaje pero no tiene `return`, así que devuelve `None`. Eso es lo que guarda `r` y lo que muestra la última línea.

Pista: ¿Qué devuelve una función sin return?

*Ejercicio, escribir código*

**8. Esta función muestra el resultado pero no lo devuelve, y por eso la suma da error. Arreglala para que el programa muestre `30`.**

Ya escrito al empezar:

```python
def por_diez(n):
    print(n * 10)

print(por_diez(2) + 10)
```

Una solución:

```python
def por_diez(n):
    return n * 10

print(por_diez(2) + 10)
```

Tiene que mostrar:

```
30
```

Explicación: Con `print`, la función devuelve `None`, y `None + 10` da error. Con `return n * 10`, la llamada vale 20 y la suma da 30.

Pista: Cambiá el print de adentro por un return.

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para que la función devuelva el triple.**

```python
def triple(n):
    ___ n * 3

print(triple(5))
```

Piezas correctas, en orden: `return`. De más: `print`, `def`, `n`.

Explicación: `return` devuelve el resultado a la llamada, y el `print` de afuera lo muestra. Con `print` adentro, se vería 15 y después `None`.

Pista: ¿Qué palabra devuelve un valor?

*Alternativo, escribir código*

**2. Definí `area(lado)`, que devuelva el área de un cuadrado: el lado por el lado.**

Ya escrito al empezar:

```python
def area(lado):
    pass
```

Una solución:

```python
def area(lado):
    return lado * lado
```

Pruebas:

```python
assert area(3) == 9, "area(3) tendría que devolver 9"
assert area(10) == 100, "area(10) tendría que devolver 100"
```

Tiene que cumplir `\breturn\b`: Usá return.

Explicación: La función calcula `lado * lado` y lo devuelve con `return`, para que el programa lo use donde quiera.

Pista: Cambiá pass por un return con la cuenta.

*Alternativo, verdadero o falso*

**3. Este código muestra `8`.**

```python
def cubo(n):
    return n ** 3

cubo(2)
```

Respuesta: **Falso**

Explicación: `cubo(2)` devuelve 8, pero `return` no muestra nada: haría falta un `print` para verlo.

Pista: ¿Hay algún print?

*Alternativo, elegir*

**4. ¿Cuál es la diferencia entre `print` y `return` dentro de una función?**

- **[correcta]** `print` muestra el valor y `return` lo devuelve para seguir usándolo
- Son lo mismo, con distinto nombre
- `return` muestra el valor y `print` lo guarda
- `print` termina la función y `return` no

Explicación: `print` solo muestra en pantalla. `return` entrega el valor a quien llamó a la función, para guardarlo o usarlo en una cuenta.

Pista: Uno es para la pantalla; el otro, para el programa.

*Alternativo, elegir*

**5. ¿Qué muestra este código?**

```python
def mayor_de_edad(edad):
    return edad >= 18

if mayor_de_edad(20):
    print("Pasa")
else:
    print("No pasa")
```

- **[correcta]** `Pasa`
- `No pasa`
- `True`
- `20`

Explicación: La función devuelve `True` porque 20 es mayor o igual a 18, y el `if` usa ese valor directamente.

Pista: ¿Qué devuelve mayor_de_edad(20)?

*Alternativo, escribir código*

**6. Usá la función `descuento` en una f-string para mostrar `Pagás 6400`, el precio de 8000 con descuento.**

Ya escrito al empezar:

```python
def descuento(precio):
    return precio * 8 // 10
```

Una solución:

```python
def descuento(precio):
    return precio * 8 // 10

print(f"Pagás {descuento(8000)}")
```

Tiene que mostrar:

```
Pagás 6400
```

Tiene que cumplir `descuento\s*\(\s*8000\s*\)`: Llamá a la función: descuento(8000).

Tiene que cumplir `f"|f\'`: Usá una f-string.

Explicación: Una llamada puede ir entre las llaves de una f-string: se reemplaza por lo que devuelve, 6400.

Pista: Dentro de las llaves va la llamada a descuento.

*Alternativo, verdadero o falso*

**7. Una función sin `return` devuelve `None`.**

Respuesta: **Verdadero**

Explicación: Si no hay `return`, Python devuelve igual un valor: `None`, que quiere decir que no hay nada.

Pista: Pensá en lo que mostró la tarjeta.

*Alternativo, elegir*

**8. ¿Qué muestra este código?**

```python
def suma_mal(a):
    total = a + 1

print(suma_mal(5))
```

- **[correcta]** `None`
- `6`
- `5`
- Da un error

Explicación: La función calcula `total`, pero no lo devuelve. Sin `return`, la llamada vale `None`.

Pista: ¿Hay un return?

### py2-03 · Parámetros y alcance

Funciones con varios datos, valores por defecto y argumentos con nombre, y qué variables ve cada función.

#### Tarjeta: Varios parámetros

Una función puede recibir varios datos: los parámetros se separan con comas. En la llamada, los argumentos se asignan **en orden**: el primero al primer parámetro, el segundo al segundo.

```python
def presentar(nombre, edad):
    print(f"{nombre} tiene {edad} años")

presentar("Sofía", 31)
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
def resta(a, b):
    return a - b

print(resta(10, 4))
print(resta(4, 10))
```

- **[correcta]** `6`, `-6`
- `6`, `6`
- `-6`, `6`
- `14`, `14`

Explicación: Los argumentos se asignan en orden. En la primera llamada `a` vale 10 y `b` 4; en la segunda es al revés, y por eso da -6.

Pista: ¿Qué valor toma a en cada llamada?

*Ejercicio, escribir código*

**2. Definí `promedio(a, b)`, que devuelva el promedio de los dos números.**

Ya escrito al empezar:

```python
def promedio(a, b):
    pass
```

Una solución:

```python
def promedio(a, b):
    return (a + b) / 2
```

Pruebas:

```python
assert promedio(4, 8) == 6, "promedio(4, 8) tendría que dar 6"
assert promedio(3, 4) == 3.5, "promedio(3, 4) tendría que dar 3.5"
```

Tiene que cumplir `\breturn\b`: Usá return.

Explicación: Primero se suman los dos y después se divide por 2. Los paréntesis hacen falta: sin ellos, Python dividiría solo `b`.

Pista: Sumá entre paréntesis y dividí por 2.

#### Tarjeta: Valores por defecto

Un parámetro puede tener un **valor por defecto**, escrito con `=` en la definición. Si la llamada no le pasa nada, usa ese valor.

Los parámetros con valor por defecto van al final.

```python
def saludar(nombre, saludo="Hola"):
    print(f"{saludo}, {nombre}")

saludar("Ana")
saludar("Leo", "Buenas")
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
def potencia(base, exp=2):
    return base ** exp

print(potencia(5))
print(potencia(2, 3))
```

- **[correcta]** `25`, `8`
- `10`, `6`
- `5`, `8`
- `25`, `9`

Explicación: Sin segundo argumento, `exp` vale 2 y da 5 al cuadrado, 25. En la segunda llamada `exp` vale 3: 2 al cubo, 8.

Pista: ¿Cuánto vale exp si no se pasa?

*Ejercicio, completar*

**4. Completá para que `propina` use un 10 por ciento cuando no se indica otro.**

```python
def propina(total, porcentaje___):
    return total * porcentaje / 100

print(propina(5000))
```

Piezas correctas, en orden: `=10`. De más: `10`, `==10`, `=0`.

Explicación: Con `porcentaje=10` en la definición, la llamada que no lo pasa usa 10: el 10 % de 5000 es 500.

Pista: El valor por defecto se escribe con un solo signo igual.

#### Tarjeta: Argumentos por nombre

En la llamada podés indicar el **nombre** del parámetro: `funcion(param=valor)`. Así el orden no importa y la llamada se entiende mejor.

Sirve sobre todo cuando hay varios parámetros con valor por defecto y querés cambiar uno solo.

```python
def pedido(plato, cantidad=1, para_llevar=False):
    print(plato, cantidad, para_llevar)

pedido("Empanada", para_llevar=True)
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
def dividir(a, b):
    return a / b

print(dividir(b=2, a=10))
```

- **[correcta]** `5.0`
- `0.2`
- `5`
- Da un error

Explicación: Con nombres, cada valor va a su parámetro aunque estén en otro orden: `a` vale 10 y `b` vale 2.

Pista: Fijate a qué parámetro va cada valor, no el orden.

*Ejercicio, escribir código*

**6. Llamá a `ticket` para que muestre `Café x2 con descuento`, pasando `descuento=True` por nombre.**

Ya escrito al empezar:

```python
def ticket(producto, cantidad=1, descuento=False):
    texto = f"{producto} x{cantidad}"
    if descuento:
        texto += " con descuento"
    print(texto)
```

Una solución:

```python
def ticket(producto, cantidad=1, descuento=False):
    texto = f"{producto} x{cantidad}"
    if descuento:
        texto += " con descuento"
    print(texto)

ticket("Café", 2, descuento=True)
```

Tiene que mostrar:

```
Café x2 con descuento
```

Tiene que cumplir `descuento\s*=\s*True`: Pasá descuento=True por nombre.

Explicación: El producto y la cantidad van en orden, y `descuento=True` va por nombre. Así queda claro qué significa ese `True`.

Pista: Primero el producto y la cantidad, y al final descuento=True.

#### Tarjeta: Variables locales

Las variables que se crean adentro de una función son **locales**: existen solo mientras la función se ejecuta y no se ven desde afuera.

Por eso dos funciones pueden usar el mismo nombre de variable sin pisarse. Para sacar un dato de una función, se lo devuelve con `return`.

```python
def calcular():
    resultado = 42
    return resultado

x = calcular()
print(x)
```

*Ejercicio, elegir*

**7. ¿Qué pasa al ejecutar este código?**

```python
def preparar():
    mensaje = "Listo"

preparar()
print(mensaje)
```

- **[correcta]** Da un error
- Muestra `Listo`
- Muestra `None`
- No muestra nada

Explicación: `mensaje` es local: existe solo adentro de `preparar`. Afuera, Python no la conoce y da un error.

Pista: ¿Dónde se creó mensaje?

*Ejercicio, verdadero o falso*

**8. Este código muestra `10`.**

```python
x = 10

def cambiar():
    x = 99

cambiar()
print(x)
```

Respuesta: **Verdadero**

Explicación: El `x = 99` de adentro crea una variable local nueva. La `x` de afuera no cambia y sigue valiendo 10.

Pista: La x de adentro y la de afuera son variables distintas.

#### Ejercicios alternativos

*Alternativo, escribir código*

**1. Definí `rectangulo(base, altura)`, que devuelva el área: la base por la altura.**

Ya escrito al empezar:

```python
def rectangulo(base, altura):
    pass
```

Una solución:

```python
def rectangulo(base, altura):
    return base * altura
```

Pruebas:

```python
assert rectangulo(3, 5) == 15, "rectangulo(3, 5) tendría que dar 15"
assert rectangulo(10, 2) == 20, "rectangulo(10, 2) tendría que dar 20"
```

Tiene que cumplir `\breturn\b`: Usá return.

Explicación: Con dos parámetros, la función recibe la base y la altura, y devuelve la multiplicación.

Pista: Multiplicá los dos parámetros y devolvé el resultado.

*Alternativo, ordenar*

**2. Ordená las líneas para que el programa muestre `Ana: 9`.**

Orden correcto:

```python
def mostrar(nombre, nota):
    print(f"{nombre}: {nota}")
mostrar("Ana", 9)
```

Explicación: Primero va la definición, con el `print` adentro, y después la llamada con los dos argumentos en orden.

Pista: La llamada va al final.

*Alternativo, verdadero o falso*

**3. Este código muestra `Hola, Mundo`.**

```python
def saludar(nombre="Mundo"):
    print(f"Hola, {nombre}")

saludar()
```

Respuesta: **Verdadero**

Explicación: La llamada no pasa ningún argumento, así que `nombre` toma su valor por defecto: `Mundo`.

Pista: ¿Qué valor toma nombre si no se pasa nada?

*Alternativo, escribir código*

**4. Agregale a `repetir` un valor por defecto de 2 para `veces`, así la llamada funciona y muestra `ja` dos veces.**

Ya escrito al empezar:

```python
def repetir(texto, veces):
    for i in range(veces):
        print(texto)

repetir("ja")
```

Una solución:

```python
def repetir(texto, veces=2):
    for i in range(veces):
        print(texto)

repetir("ja")
```

Tiene que mostrar:

```
ja
ja
```

Tiene que cumplir `veces\s*=\s*2`: Escribí veces=2 en la definición.

Explicación: Con `veces=2` en la definición, la llamada que no lo pasa usa 2 y muestra el texto dos veces.

Pista: El valor por defecto va en el def, con un signo igual.

*Alternativo, elegir*

**5. ¿Cuál de estas llamadas da error?**

```python
def envio(ciudad, express=False):
    print(ciudad, express)
```

- **[correcta]** `envio(express=True)`
- `envio("Jujuy")`
- `envio("Jujuy", True)`
- `envio(ciudad="Jujuy", express=True)`

Explicación: `ciudad` no tiene valor por defecto, así que siempre hay que pasarla. `envio(express=True)` la deja sin valor y da error.

Pista: ¿Qué parámetro no tiene valor por defecto?

*Alternativo, completar*

**6. Completá la llamada para pasar el 5 al parámetro `cantidad` por nombre.**

```python
def comprar(producto, cantidad=1):
    print(producto, cantidad)

comprar("Alfajor", ___5)
```

Piezas correctas, en orden: `cantidad=`. De más: `producto=`, `5=`, `cantidad==`.

Explicación: Se escribe el nombre del parámetro, un signo igual y el valor: `cantidad=5`.

Pista: El nombre del parámetro, un signo igual y el valor.

*Alternativo, escribir código*

**7. Este programa da error porque usa afuera una variable local. Hacé que la función devuelva `total` y que el programa muestre `350`.**

Ya escrito al empezar:

```python
def sumar_compras():
    total = 200 + 150

sumar_compras()
print(total)
```

Una solución:

```python
def sumar_compras():
    total = 200 + 150
    return total

total = sumar_compras()
print(total)
```

Tiene que mostrar:

```
350
```

Explicación: `total` existe solo adentro de la función. Para usarlo afuera, la función lo devuelve con `return` y el programa lo guarda o lo muestra.

Pista: Agregá un return en la función y usá lo que devuelve.

*Alternativo, elegir*

**8. ¿Qué muestra este código?**

```python
def a():
    n = 1
    return n

def b():
    n = 2
    return n

print(a() + b())
```

- **[correcta]** `3`
- `2`
- `4`
- Da un error

Explicación: Cada función tiene su propia `n` local, así que no se pisan: `a()` devuelve 1, `b()` devuelve 2 y la suma da 3.

Pista: Cada n vive en su función.

## Unidad: Más listas

### py2-04 · Cambiar una lista

Modificás una lista ya creada: cambiás elementos, agregás en cualquier lugar, sacás los que sobran y preguntás si algo está.

#### Tarjeta: Cambiar un elemento

Las listas se pueden modificar. Para cambiar un elemento, se asigna un valor nuevo a su posición: `lista[1] = "nuevo"` reemplaza lo que había en la posición 1.

Recordá que las posiciones empiezan en 0.

```python
pizzas = ["muzza", "napo", "fugazza"]
pizzas[1] = "calabresa"
print(pizzas)
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
notas = [7, 4, 9]
notas[0] = 10
print(notas)
```

- **[correcta]** `[10, 4, 9]`
- `[7, 10, 9]`
- `[10, 7, 4, 9]`
- `[7, 4, 9, 10]`

Explicación: `notas[0] = 10` reemplaza el primer elemento, el 7. La lista sigue teniendo tres elementos.

Pista: La posición 0 es la primera.

*Ejercicio, escribir código*

**2. Cambiá el último elemento de `dias` por `"domingo"` y mostrá la lista.**

Ya escrito al empezar:

```python
dias = ["viernes", "sábado", "lunes"]
```

Una solución:

```python
dias = ["viernes", "sábado", "lunes"]
dias[2] = "domingo"
print(dias)
```

Tiene que mostrar:

```
['viernes', 'sábado', 'domingo']
```

Pruebas:

```python
assert dias == ["viernes", "sábado", "domingo"], "dias no quedó como se pedía"
```

Tiene que cumplir `dias\s*\[\s*-?\d\s*\]\s*=`: Asigná el valor nuevo a una posición de dias.

Explicación: El último de tres elementos está en la posición 2. Asignar ahí reemplaza `"lunes"` por `"domingo"`.

Pista: Con tres elementos, las posiciones son 0, 1 y 2.

#### Tarjeta: insert, remove y pop

Además de `append`, las listas tienen otras herramientas:

- `insert(pos, valor)` agrega en una posición y corre los demás.
- `remove(valor)` saca la primera vez que aparece ese valor.
- `pop()` saca el último y lo devuelve; `pop(pos)` saca el de esa posición.

```python
fila = ["Ana", "Beto"]
fila.insert(0, "Caro")
fila.remove("Beto")
ultimo = fila.pop()
print(fila, ultimo)
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
x = [1, 2, 3, 4]
x.pop(1)
x.insert(1, 9)
print(x)
```

- **[correcta]** `[1, 9, 3, 4]`
- `[1, 9, 2, 3, 4]`
- `[9, 1, 3, 4]`
- `[1, 2, 9, 4]`

Explicación: `pop(1)` saca el elemento de la posición 1, el 2. Después `insert(1, 9)` pone el 9 en ese lugar y corre el resto.

Pista: Hacé los dos pasos en orden.

*Ejercicio, unir con flechas*

**4. Con `x = [5, 6, 7]`, uní cada línea con lo que hace.**

- `x.append(8)` con agrega 8 al final
- `x.insert(0, 4)` con agrega 4 al principio
- `x.remove(6)` con saca el 6
- `x.pop()` con saca el último, el 7

Explicación: `append` agrega al final e `insert` en la posición que le digas. `remove` saca por valor y `pop` saca por posición: sin número, el último.

Pista: remove recibe un valor; pop, una posición.

#### Tarjeta: Preguntar con in

Para saber si un valor está en una lista se usa `in`, que da `True` o `False`. Con `not in` se pregunta lo contrario.

Es muy útil en un `if`, por ejemplo para no agregar algo repetido o para evitar el error de `remove` cuando el valor no está.

```python
invitados = ["Ana", "Leo"]
print("Ana" in invitados)
if "Sol" not in invitados:
    invitados.append("Sol")
print(invitados)
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
colores = ["rojo", "azul"]
print("verde" in colores)
print("azul" in colores)
```

- **[correcta]** `False`, `True`
- `True`, `True`
- `False`, `False`
- `True`, `False`

Explicación: `verde` no está en la lista, así que da `False`; `azul` sí está y da `True`.

Pista: Revisá la lista elemento por elemento.

*Ejercicio, escribir código*

**6. Recorré `nuevos` y agregá a `compras` solo los que todavía no están. Después mostrá `compras`.**

Ya escrito al empezar:

```python
compras = ["pan", "queso"]
nuevos = ["queso", "leche"]
```

Una solución:

```python
compras = ["pan", "queso"]
nuevos = ["queso", "leche"]
for n in nuevos:
    if n not in compras:
        compras.append(n)
print(compras)
```

Tiene que mostrar:

```
['pan', 'queso', 'leche']
```

Pruebas:

```python
assert compras == ["pan", "queso", "leche"], "compras tiene que quedar sin repetidos"
```

Tiene que cumplir `\bin\b`: Preguntá con in o not in si ya está.

Explicación: En cada vuelta, `not in` revisa si ya está. `queso` ya estaba y se saltea; `leche` no estaba y se agrega.

Pista: Adentro del for, un if con not in y el append.

#### Tarjeta: Empezar con una lista vacía

Muchas veces una lista empieza **vacía**, con `[]`, y se va llenando con `append` a medida que el programa avanza. `len` de una lista vacía da 0.

Una lista vacía cuenta como falsa en un `if`: `if lista:` se cumple solo si tiene algo.

```python
pares = []
for n in range(1, 7):
    if n % 2 == 0:
        pares.append(n)
print(pares)
```

*Ejercicio, completar*

**7. Completá para empezar con una lista vacía y llenarla con los cuadrados del 1 al 3.**

```python
cuadrados = ___
for n in range(1, 4):
    cuadrados.___(n * n)
print(cuadrados)
```

Piezas correctas, en orden: `[]`, `append`. De más: `()`, `add`, `0`.

Explicación: `[]` crea una lista vacía, y `append` agrega cada cuadrado al final: 1, 4 y 9.

Pista: Una lista vacía son dos corchetes.

*Ejercicio, elegir*

**8. ¿Qué muestra este código?**

```python
pendientes = []
if pendientes:
    print("Hay tareas")
else:
    print("Nada pendiente")
```

- **[correcta]** `Nada pendiente`
- `Hay tareas`
- `[]`
- Da un error

Explicación: Una lista vacía cuenta como falsa en un `if`, así que se ejecuta el `else`.

Pista: ¿Tiene algo la lista?

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para reemplazar `"té"` por `"mate"`.**

```python
bebidas = ["café", "té", "jugo"]
bebidas[___] = "mate"
print(bebidas)
```

Piezas correctas, en orden: `1`. De más: `2`, `0`, `"té"`.

Explicación: `"té"` está en la posición 1, porque la primera es la 0. Asignar en esa posición lo reemplaza.

Pista: Contá desde 0.

*Alternativo, verdadero o falso*

**2. Este código muestra `[1, 2, 3]`.**

```python
x = [1, 2, 3]
x[3] = 4
print(x)
```

Respuesta: **Falso**

Explicación: La posición 3 no existe en una lista de tres elementos, y asignar ahí da un error. Para agregar al final se usa `append`.

Pista: ¿Hasta qué posición llega una lista de 3?

*Alternativo, escribir código*

**3. Sacá `"Beto"` de la fila con `remove` y mostrá la fila.**

Ya escrito al empezar:

```python
fila = ["Ana", "Beto", "Caro"]
```

Una solución:

```python
fila = ["Ana", "Beto", "Caro"]
fila.remove("Beto")
print(fila)
```

Tiene que mostrar:

```
['Ana', 'Caro']
```

Pruebas:

```python
assert fila == ["Ana", "Caro"], "fila tiene que quedar sin Beto"
```

Tiene que cumplir `\.remove\s*\(`: Usá remove().

Explicación: `remove` busca el valor en la lista y saca la primera vez que aparece. No hace falta saber en qué posición está.

Pista: fila.remove con el nombre entre comillas.

*Alternativo, elegir*

**4. ¿Qué muestra este código?**

```python
pila = ["a", "b", "c"]
x = pila.pop()
print(x, len(pila))
```

- **[correcta]** `c 2`
- `c 3`
- `a 2`
- `b 2`

Explicación: `pop()` sin número saca el último elemento y lo devuelve: `x` vale `c` y en la lista quedan dos.

Pista: ¿Cuál es el último?

*Alternativo, verdadero o falso*

**5. Este código muestra `True`.**

```python
numeros = [10, 20, 30]
print(2 in numeros)
```

Respuesta: **Falso**

Explicación: `in` busca elementos completos: el 2 no es ningún elemento de la lista, aunque aparezca dentro del 20.

Pista: ¿Hay algún elemento que sea exactamente 2?

*Alternativo, escribir código*

**6. Completá el programa: si el nombre que escribe la persona está en `invitados`, que muestre `Está invitado`; si no, `No está invitado`.**

Ya escrito al empezar:

```python
invitados = ["Ana", "Leo", "Sol"]
nombre = input("Nombre: ")
```

Datos para input(): `Leo`

Una solución:

```python
invitados = ["Ana", "Leo", "Sol"]
nombre = input("Nombre: ")
if nombre in invitados:
    print("Está invitado")
else:
    print("No está invitado")
```

Tiene que mostrar:

```
Nombre: Leo
Está invitado
```

Tiene que cumplir `\bin\s+invitados`: Preguntá con in si el nombre está en la lista.

Explicación: `nombre in invitados` da `True` si el nombre está en la lista. Como `Leo` está, se muestra `Está invitado`.

Pista: Un if con nombre in invitados y un else.

*Alternativo, ordenar*

**7. Ordená las líneas para que el programa muestre `[3, 6, 9]`.**

Orden correcto:

```python
multiplos = []
for n in range(1, 4):
    multiplos.append(n * 3)
print(multiplos)
```

Explicación: Primero se crea la lista vacía, después el `for` la llena y al final se muestra, afuera del bucle.

Pista: La lista tiene que existir antes de agregarle cosas.

*Alternativo, elegir*

**8. ¿Qué muestra este código?**

```python
x = []
print(len(x))
```

- **[correcta]** `0`
- `1`
- `[]`
- Da un error

Explicación: Una lista vacía no tiene elementos, así que `len` da 0.

Pista: ¿Cuántos elementos hay entre los corchetes?

### py2-05 · Recorrer y calcular

Sacás cuentas con los datos de una lista: totales, el más grande y el más chico, cuántos cumplen algo y cómo ordenarlos.

#### Tarjeta: sum, max y min

Python trae funciones listas para trabajar con los números de una lista:

- `sum(lista)` suma todos los elementos.
- `max(lista)` devuelve el más grande.
- `min(lista)` devuelve el más chico.

Con `sum` y `len` se calcula el promedio.

```python
temps = [18, 24, 21, 15]
print(sum(temps), max(temps), min(temps))
print(sum(temps) / len(temps))
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
ventas = [300, 1200, 450]
print(max(ventas) - min(ventas))
```

- **[correcta]** `900`
- `1950`
- `750`
- `1200`

Explicación: El mayor es 1200 y el menor es 300. La diferencia entre los dos es 900.

Pista: Buscá el más grande y el más chico.

*Ejercicio, escribir código*

**2. Mostrá el promedio de `notas` usando `sum` y `len`.**

Ya escrito al empezar:

```python
notas = [8, 6, 10, 7]
```

Una solución:

```python
notas = [8, 6, 10, 7]
print(sum(notas) / len(notas))
```

Tiene que mostrar:

```
7.75
```

Tiene que cumplir `sum\s*\(`: Usá sum() para sumar.

Tiene que cumplir `len\s*\(`: Usá len() para contar.

Explicación: El promedio es la suma dividida por la cantidad: 31 dividido 4 da 7.75.

Pista: Dividí la suma por la cantidad de notas.

#### Tarjeta: Acumular en un bucle

Cuando la cuenta es más que una suma, se **acumula** a mano: se crea una variable antes del `for` y se actualiza en cada vuelta.

Por ejemplo, para el total de una compra con dos unidades de cada precio, se suma el doble de cada uno.

```python
precios = [100, 250, 80]
total = 0
for p in precios:
    total += p * 2
print(total)
```

*Ejercicio, completar*

**3. Completá para multiplicar todos los números de la lista.**

```python
x = ___
for n in [2, 3, 4]:
    x ___ n
print(x)
```

Piezas correctas, en orden: `1`, `*=`. De más: `0`, `+=`, `=`.

Explicación: Para multiplicar, el acumulador empieza en 1: si empezara en 0, todo daría 0. Con `*=` se multiplica en cada vuelta: 2 por 3 por 4 da 24.

Pista: ¿Qué número no cambia el resultado de una multiplicación?

*Ejercicio, escribir código*

**4. Encontrá el número más grande de `numeros` con un `for`, sin usar `max`: guardalo en `mayor` y mostralo.**

Ya escrito al empezar:

```python
numeros = [7, 19, 3, 12]
mayor = numeros[0]
```

Una solución:

```python
numeros = [7, 19, 3, 12]
mayor = numeros[0]
for n in numeros:
    if n > mayor:
        mayor = n
print(mayor)
```

Tiene que mostrar:

```
19
```

Pruebas:

```python
assert mayor == 19, "mayor tiene que terminar en 19"
```

Tiene que cumplir `\bfor\b`: Usá un for.

Tiene que cumplir `\bif\b`: Usá un if para comparar.

Explicación: `mayor` empieza con el primer número. En cada vuelta, si aparece uno más grande, pasa a ser el nuevo `mayor`.

Pista: Adentro del for, un if que compare n con mayor.

#### Tarjeta: Contar los que cumplen algo

Para contar cuántos elementos cumplen una condición, se usa un **contador**: empieza en 0 y suma 1 cada vez que el `if` se cumple.

El mismo patrón sirve para sumar solo algunos, por ejemplo los gastos de más de 1000.

```python
edades = [12, 34, 17, 50, 8]
mayores = 0
for e in edades:
    if e >= 18:
        mayores += 1
print(mayores)
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
notas = [4, 8, 6, 9, 3]
aprobadas = 0
for n in notas:
    if n >= 6:
        aprobadas += 1
print(aprobadas)
```

- **[correcta]** `3`
- `2`
- `5`
- `23`

Explicación: Cumplen la condición el 8, el 6 y el 9. El contador suma 1 por cada uno: 3.

Pista: ¿Cuántas notas son 6 o más?

*Ejercicio, escribir código*

**6. Contá cuántos gastos de `gastos` superan los 1000 y mostrá ese número.**

Ya escrito al empezar:

```python
gastos = [500, 1500, 2200, 800, 1000]
```

Una solución:

```python
gastos = [500, 1500, 2200, 800, 1000]
contador = 0
for g in gastos:
    if g > 1000:
        contador += 1
print(contador)
```

Tiene que mostrar:

```
2
```

Tiene que cumplir `\bfor\b`: Usá un for para recorrer.

Tiene que cumplir `\bif\b`: Usá un if para la condición.

Explicación: Solo 1500 y 2200 son mayores que 1000. El 1000 no cuenta, porque superar es ser mayor, no igual.

Pista: Un contador en 0, un for y adentro un if.

#### Tarjeta: Ordenar con sort y sorted

`lista.sort()` **ordena la misma lista**, de menor a mayor, y no devuelve nada. `sorted(lista)`, en cambio, **devuelve una lista nueva** ordenada y deja la original como estaba.

Con `reverse=True` ordenan de mayor a menor. Los textos se ordenan alfabéticamente.

```python
x = [3, 1, 2]
y = sorted(x)
print(x, y)
x.sort(reverse=True)
print(x)
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
frutas = ["pera", "banana", "uva"]
frutas.sort()
print(frutas)
```

- **[correcta]** `['banana', 'pera', 'uva']`
- `['pera', 'banana', 'uva']`
- `['uva', 'pera', 'banana']`
- `None`

Explicación: `sort` ordena la lista en el lugar, alfabéticamente: banana, pera, uva.

Pista: Ordená por la primera letra.

*Ejercicio, verdadero o falso*

**8. Este código muestra `None`.**

```python
x = [2, 1]
y = x.sort()
print(y)
```

Respuesta: **Verdadero**

Explicación: `sort` ordena la lista pero no devuelve nada, así que `y` guarda `None`. Para obtener una lista nueva ordenada se usa `sorted`.

Pista: ¿Qué devuelve sort?

#### Ejercicios alternativos

*Alternativo, unir con flechas*

**1. Con `x = [2, 3, 4]`, uní cada cuenta con su resultado.**

- `sum(x)` con 9
- `max(x)` con 4
- `min(x)` con 2
- `len(x)` con 3

Explicación: La suma es 9, el mayor es 4, el menor es 2 y hay 3 elementos.

Pista: len cuenta los elementos; no los suma.

*Alternativo, elegir*

**2. ¿Qué muestra este código?**

```python
print(min([7, -2, 0, 5]))
```

- **[correcta]** `-2`
- `0`
- `7`
- `5`

Explicación: El más chico es -2: los negativos son menores que el 0.

Pista: ¿Qué número queda más a la izquierda en la recta numérica?

*Alternativo, escribir código*

**3. Recorré `palabras` y sumá en `letras` la cantidad de letras de todas. Mostrá el total.**

Ya escrito al empezar:

```python
palabras = ["sol", "mar", "cielo"]
letras = 0
```

Una solución:

```python
palabras = ["sol", "mar", "cielo"]
letras = 0
for p in palabras:
    letras += len(p)
print(letras)
```

Tiene que mostrar:

```
11
```

Pruebas:

```python
assert letras == 11, "letras tiene que terminar en 11"
```

Tiene que cumplir `\bfor\b`: Usá un for.

Explicación: En cada vuelta se suma el largo de una palabra: 3, 3 y 5 dan 11.

Pista: En cada vuelta, sumá len(p).

*Alternativo, verdadero o falso*

**4. Este código muestra `9`.**

```python
total = 0
for n in [4, 5]:
    total = n
print(total)
```

Respuesta: **Falso**

Explicación: En cada vuelta, `total = n` reemplaza el valor en lugar de sumarlo, así que termina con el último número, 5. Para acumular se usa `+=`.

Pista: ¿Qué hace = en cada vuelta?

*Alternativo, escribir código*

**5. Sumá solo los números positivos de `movimientos` y mostrá el resultado.**

Ya escrito al empezar:

```python
movimientos = [1500, -300, 200, -800, 400]
```

Una solución:

```python
movimientos = [1500, -300, 200, -800, 400]
total = 0
for m in movimientos:
    if m > 0:
        total += m
print(total)
```

Tiene que mostrar:

```
2100
```

Tiene que cumplir `\bif\b`: Usá un if para elegir los positivos.

Explicación: El `if` deja pasar solo los mayores que 0, y esos se suman: 1500, 200 y 400 dan 2100.

Pista: Un acumulador en 0, un for y un if con la condición.

*Alternativo, elegir*

**6. ¿Qué muestra este código?**

```python
palabras = ["casa", "árbol", "sol", "camino"]
n = 0
for p in palabras:
    if len(p) > 4:
        n += 1
print(n)
```

- **[correcta]** `2`
- `3`
- `1`
- `4`

Explicación: Solo `árbol` y `camino` tienen más de 4 letras. `casa` tiene 4 justas, así que no cuenta.

Pista: Más de 4 no incluye el 4.

*Alternativo, completar*

**7. Completá para mostrar la lista ordenada de mayor a menor sin cambiar la original.**

```python
puntos = [40, 90, 70]
print(___(puntos, reverse=___))
print(puntos)
```

Piezas correctas, en orden: `sorted`, `True`. De más: `sort`, `False`, `0`.

Explicación: `sorted` devuelve una lista nueva y deja `puntos` como estaba. Con `reverse=True` ordena de mayor a menor.

Pista: La que devuelve una lista nueva termina en ed.

*Alternativo, elegir*

**8. ¿Qué diferencia hay entre `lista.sort()` y `sorted(lista)`?**

- **[correcta]** `sort` cambia la misma lista; `sorted` devuelve una nueva y deja la original igual
- Ninguna, hacen lo mismo
- `sorted` cambia la misma lista; `sort` devuelve una nueva
- `sort` ordena de mayor a menor y `sorted` de menor a mayor

Explicación: `sort` ordena en el lugar y no devuelve nada. `sorted` arma una lista nueva ordenada, sin tocar la original.

Pista: Pensá en qué pasa con la lista original.

### py2-06 · Rebanadas

Tomás partes de una lista o de un texto: desde el final, de una posición a otra, salteando elementos o al revés.

#### Tarjeta: Índices negativos

Las posiciones también se pueden contar **desde el final**, con números negativos: `-1` es el último, `-2` el anteúltimo, y así.

Así no hace falta saber cuántos elementos tiene la lista para llegar al último.

```python
meses = ["enero", "febrero", "marzo", "abril"]
print(meses[-1])
print(meses[-2])
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
x = [10, 20, 30, 40, 50]
print(x[-3])
```

- **[correcta]** `30`
- `20`
- `40`
- Da un error

Explicación: Desde el final: -1 es 50, -2 es 40 y -3 es 30.

Pista: Contá desde el final, empezando en -1.

*Ejercicio, unir con flechas*

**2. Con `letras = ["a", "b", "c", "d"]`, uní cada índice con lo que da.**

- `letras[0]` con a
- `letras[-1]` con d
- `letras[-2]` con c
- `letras[1]` con b

Explicación: Con positivos se cuenta desde el principio, empezando en 0; con negativos, desde el final, empezando en -1.

Pista: El -1 es el último.

#### Tarjeta: Rebanar con [a:b]

Una **rebanada** toma una parte de la lista: `lista[a:b]` va desde la posición `a` hasta la `b`, **sin incluir** la `b`. Devuelve una lista nueva.

Si no ponés `a`, empieza desde el principio; si no ponés `b`, llega hasta el final.

```python
x = [0, 10, 20, 30, 40]
print(x[1:3])
print(x[:2])
print(x[3:])
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
dias = ["lun", "mar", "mié", "jue", "vie"]
print(dias[1:4])
```

- **[correcta]** `['mar', 'mié', 'jue']`
- `['lun', 'mar', 'mié', 'jue']`
- `['mar', 'mié', 'jue', 'vie']`
- `['mar', 'mié']`

Explicación: Empieza en la posición 1, `mar`, y llega hasta la 4 sin incluirla: `mar`, `mié` y `jue`.

Pista: El segundo número no se incluye.

*Ejercicio, escribir código*

**4. Mostrá los tres primeros puestos del ranking con una rebanada.**

Ya escrito al empezar:

```python
ranking = ["Ana", "Leo", "Sol", "Teo", "Bruno"]
```

Una solución:

```python
ranking = ["Ana", "Leo", "Sol", "Teo", "Bruno"]
print(ranking[:3])
```

Tiene que mostrar:

```
['Ana', 'Leo', 'Sol']
```

Tiene que cumplir `ranking\s*\[[^\]]*:`: Usá una rebanada, con dos puntos entre los corchetes.

Explicación: `ranking[:3]` toma desde el principio hasta la posición 3 sin incluirla: las posiciones 0, 1 y 2.

Pista: Sin número antes de los dos puntos, empieza desde el principio.

#### Tarjeta: El paso y [::-1]

Una rebanada puede tener un tercer número, el **paso**: `lista[a:b:paso]`. Con paso 2 toma uno sí y uno no.

Con paso -1 recorre al revés, y `lista[::-1]` devuelve una copia dada vuelta.

```python
x = [1, 2, 3, 4, 5, 6]
print(x[::2])
print(x[::-1])
```

*Ejercicio, completar*

**5. Completá para quedarte con un día sí y uno no, empezando por el lunes.**

```python
semana = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
print(semana[___])
```

Piezas correctas, en orden: `::2`. De más: `1::2`, `::-1`, `:2`.

Explicación: Con paso 2 desde el principio, toma una posición sí y una no: 0, 2, 4 y 6.

Pista: Sin inicio ni fin, solo el paso.

*Ejercicio, escribir código*

**6. Mostrá la lista `cuenta` dada vuelta, usando una rebanada.**

Ya escrito al empezar:

```python
cuenta = [1, 2, 3, 4, 5]
```

Una solución:

```python
cuenta = [1, 2, 3, 4, 5]
print(cuenta[::-1])
```

Tiene que mostrar:

```
[5, 4, 3, 2, 1]
```

Tiene que cumplir `\[\s*:\s*:\s*-\s*1\s*\]`: Usá la rebanada [::-1].

Explicación: Con paso -1, la rebanada recorre la lista desde el final hasta el principio.

Pista: Dos veces dos puntos y el paso negativo.

#### Tarjeta: Rebanar texto

Los textos funcionan como listas de caracteres: se pueden recorrer, pedir una posición y rebanar.

A diferencia de las listas, los textos **no se pueden cambiar** por posición. Para modificar uno, se arma un texto nuevo con rebanadas.

```python
palabra = "Sendero"
print(palabra[0], palabra[-1])
print(palabra[:4])
print(palabra[::-1])
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
patente = "AB123CD"
print(patente[2:5])
```

- **[correcta]** `123`
- `B12`
- `123C`
- `AB1`

Explicación: Las posiciones 2, 3 y 4 son `1`, `2` y `3`. La 5 no se incluye.

Pista: Contá desde 0: A es la 0 y B la 1.

*Ejercicio, escribir código*

**8. Escribí `es_palindromo(texto)`, que devuelva `True` si el texto se lee igual al derecho y al revés.**

Ya escrito al empezar:

```python
def es_palindromo(texto):
    pass
```

Una solución:

```python
def es_palindromo(texto):
    return texto == texto[::-1]
```

Pruebas:

```python
assert es_palindromo("neuquen") == True, "neuquen se lee igual al revés"
assert es_palindromo("salta") == False, "salta no se lee igual al revés"
assert es_palindromo("oso") == True, "oso se lee igual al revés"
```

Explicación: `texto[::-1]` da el texto al revés. Si es igual al original, la comparación da `True`.

Pista: Compará el texto con su versión dada vuelta.

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para mostrar el último de la cola sin contar cuántos hay.**

```python
cola = ["Ana", "Leo", "Sol", "Teo"]
print(cola[___])
```

Piezas correctas, en orden: `-1`. De más: `4`, `0`, `-0`.

Explicación: El índice -1 siempre es el último, tenga la lista los elementos que tenga.

Pista: Los negativos cuentan desde el final.

*Alternativo, escribir código*

**2. Mostrá el anteúltimo elemento de `temperaturas` usando un índice negativo.**

Ya escrito al empezar:

```python
temperaturas = [21, 25, 19, 23]
```

Una solución:

```python
temperaturas = [21, 25, 19, 23]
print(temperaturas[-2])
```

Tiene que mostrar:

```
19
```

Tiene que cumplir `\[\s*-\s*2\s*\]`: Usá el índice -2.

Explicación: -1 es el último y -2 el anteúltimo: 19.

Pista: ¿Qué número negativo es el anteúltimo?

*Alternativo, verdadero o falso*

**3. Este código muestra `[20, 30, 40]`.**

```python
x = [10, 20, 30, 40]
print(x[1:3])
```

Respuesta: **Falso**

Explicación: La rebanada llega hasta la posición 3 sin incluirla, así que muestra `[20, 30]`.

Pista: ¿Se incluye la posición del segundo número?

*Alternativo, escribir código*

**4. Guardá en `resto` todos los elementos de `fila` menos el primero, con una rebanada, y mostralo.**

Ya escrito al empezar:

```python
fila = ["Ana", "Leo", "Sol", "Teo"]
```

Una solución:

```python
fila = ["Ana", "Leo", "Sol", "Teo"]
resto = fila[1:]
print(resto)
```

Tiene que mostrar:

```
['Leo', 'Sol', 'Teo']
```

Pruebas:

```python
assert resto == ["Leo", "Sol", "Teo"], "resto tiene que tener a todos menos a Ana"
```

Tiene que cumplir `fila\s*\[\s*1\s*:`: Usá una rebanada que empiece en 1.

Explicación: `fila[1:]` empieza en la posición 1 y, sin segundo número, llega hasta el final.

Pista: Sin número después de los dos puntos, llega hasta el final.

*Alternativo, elegir*

**5. ¿Qué muestra este código?**

```python
print([1, 2, 3, 4][::-2])
```

- **[correcta]** `[4, 2]`
- `[3, 1]`
- `[1, 3]`
- `[4, 3, 2, 1]`

Explicación: Con paso -2 empieza por el último, el 4, y va hacia atrás de a dos: 4 y 2.

Pista: Con paso negativo, empieza desde el final.

*Alternativo, verdadero o falso*

**6. Después de ejecutar este código, `x` sigue siendo `[1, 2, 3]`.**

```python
x = [1, 2, 3]
y = x[::-1]
print(x)
```

Respuesta: **Verdadero**

Explicación: Una rebanada arma una lista nueva: `y` queda dada vuelta, pero `x` no cambia.

Pista: ¿La rebanada modifica la lista original?

*Alternativo, unir con flechas*

**7. Con `t = "Python"`, uní cada expresión con lo que da.**

- `t[0]` con P
- `t[-1]` con n
- `t[:2]` con Py
- `t[::-1]` con nohtyP

Explicación: Con un texto pasa lo mismo que con una lista: posiciones desde 0, negativos desde el final y rebanadas.

Pista: La P es la posición 0.

*Alternativo, elegir*

**8. ¿Qué pasa al ejecutar este código?**

```python
nombre = "lucas"
nombre[0] = "L"
print(nombre)
```

- **[correcta]** Da un error
- Muestra `Lucas`
- Muestra `lucas`
- Muestra `L`

Explicación: Los textos no se pueden cambiar por posición. Para tener `Lucas` hay que armar un texto nuevo, por ejemplo `"L" + nombre[1:]`.

Pista: ¿Se puede cambiar un texto letra por letra?

## Unidad: Texto a fondo

### py2-07 · Métodos de texto

Cambiás mayúsculas, limpiás espacios, reemplazás palabras y buscás adentro de un texto.

#### Tarjeta: Mayúsculas y minúsculas

Los textos tienen **métodos**: funciones que se escriben después de un punto. `upper()` pasa todo a mayúsculas, `lower()` a minúsculas y `capitalize()` deja en mayúscula solo la primera letra.

No cambian el texto original: devuelven uno nuevo. Para quedarte con el cambio, hay que guardarlo.

```python
nombre = "mARíA"
print(nombre.upper())
print(nombre.lower())
print(nombre.capitalize())
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
ciudad = "córdoba"
print(ciudad.capitalize())
```

- **[correcta]** `Córdoba`
- `CÓRDOBA`
- `córdoba`
- `C`

Explicación: `capitalize` pone en mayúscula la primera letra y deja el resto en minúscula.

Pista: Solo cambia la primera letra.

*Ejercicio, escribir código*

**2. Si la persona escribe `PARÍS` en mayúsculas, el programa dice que está mal. Arreglalo para que acepte la respuesta escrita de cualquier forma.**

Ya escrito al empezar:

```python
respuesta = input("Capital de Francia: ")
if respuesta == "parís":
    print("Correcto")
else:
    print("Incorrecto")
```

Datos para input(): `PARÍS`

Una solución:

```python
respuesta = input("Capital de Francia: ")
if respuesta.lower() == "parís":
    print("Correcto")
else:
    print("Incorrecto")
```

Tiene que mostrar:

```
Capital de Francia: PARÍS
Correcto
```

Tiene que cumplir `\.(lower|upper|casefold)\s*\(`: Usá lower() para comparar sin importar las mayúsculas.

Explicación: Al pasar la respuesta a minúsculas con `lower()`, `PARÍS`, `París` y `parís` quedan iguales y la comparación da `True`.

Pista: Pasá la respuesta a minúsculas antes de compararla.

#### Tarjeta: Sacar espacios con strip

`strip()` saca los espacios del principio y del final de un texto, y también los saltos de línea. Los de adentro los deja.

Es clave con lo que escribe la gente: un espacio de más hace que dos textos ya no sean iguales.

```python
dato = "   Ana   "
print("[" + dato + "]")
print("[" + dato.strip() + "]")
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
clave = " sendero "
print(clave == "sendero")
print(clave.strip() == "sendero")
```

- **[correcta]** `False`, `True`
- `True`, `True`
- `False`, `False`
- `True`, `False`

Explicación: Con los espacios, `" sendero "` no es igual a `"sendero"`. Después de `strip()`, sí.

Pista: Un espacio también es un carácter.

*Ejercicio, completar*

**4. Completá para que el programa muestre `AB12`, sin los espacios.**

```python
codigo = "  ab12 "
print(codigo.___().upper())
```

Piezas correctas, en orden: `strip`. De más: `lower`, `capitalize`, `replace`.

Explicación: `strip()` saca los espacios de los costados y después `upper()` pasa todo a mayúsculas.

Pista: ¿Qué método saca los espacios de los costados?

#### Tarjeta: Reemplazar con replace

`replace(viejo, nuevo)` devuelve un texto con todas las apariciones de `viejo` cambiadas por `nuevo`. Si no encuentra nada, lo deja igual.

Sirve también para borrar: se reemplaza por un texto vacío, `""`.

```python
frase = "Me gusta el té. El té es rico."
print(frase.replace("té", "mate"))
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
tel = "381-555-1234"
print(tel.replace("-", ""))
```

- **[correcta]** `3815551234`
- `381 555 1234`
- `381-555-1234`
- `381`

Explicación: Cada guion se reemplaza por un texto vacío, así que desaparecen todos.

Pista: ¿Por qué se cambia cada guion?

*Ejercicio, escribir código*

**6. El precio viene escrito con coma decimal. Usá `replace` para cambiar la coma por un punto, convertilo con `float` y mostrá el doble.**

Ya escrito al empezar:

```python
precio = "1250,50"
```

Una solución:

```python
precio = "1250,50"
numero = float(precio.replace(",", "."))
print(numero * 2)
```

Tiene que mostrar:

```
2501.0
```

Tiene que cumplir `\.replace\s*\(`: Usá replace() para cambiar la coma.

Tiene que cumplir `float\s*\(`: Convertí el texto con float().

Explicación: `float` necesita el punto como separador decimal. Con `replace` queda `"1250.50"`, que se convierte en 1250.5, y el doble es 2501.0.

Pista: Primero replace y después float.

#### Tarjeta: Buscar adentro de un texto

Para buscar adentro de un texto:

- `startswith(x)` y `endswith(x)` dicen si empieza o termina con `x`.
- `find(x)` da la posición donde aparece `x` por primera vez, o -1 si no está.
- `count(x)` cuenta cuántas veces aparece.

```python
archivo = "foto_playa.jpg"
print(archivo.startswith("foto"))
print(archivo.endswith(".png"))
print(archivo.find("_"))
print(archivo.count("a"))
```

*Ejercicio, unir con flechas*

**7. Con `t = "banana"`, uní cada expresión con lo que da.**

- `t.count("a")` con 3
- `t.find("n")` con 2
- `t.find("z")` con -1
- `t.startswith("ba")` con True

Explicación: `count` cuenta las apariciones y `find` da la primera posición, empezando en 0. Si no encuentra nada, `find` da -1.

Pista: La b está en la posición 0.

*Ejercicio, escribir código*

**8. Escribí `es_mail(texto)`, que devuelva `True` si el texto tiene una `@` y termina en `.com`.**

Ya escrito al empezar:

```python
def es_mail(texto):
    pass
```

Una solución:

```python
def es_mail(texto):
    return "@" in texto and texto.endswith(".com")
```

Pruebas:

```python
assert es_mail("ana@correo.com") == True, "ana@correo.com tendría que dar True"
assert es_mail("ana.correo.com") == False, "sin arroba tendría que dar False"
assert es_mail("ana@correo.ar") == False, "si no termina en .com tendría que dar False"
```

Explicación: Se unen dos condiciones con `and`: que la `@` esté en el texto y que el texto termine en `.com`.

Pista: Usá in para la arroba y endswith para el final.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Este código muestra `HOLA`.**

```python
t = "hola"
t.upper()
print(t)
```

Respuesta: **Falso**

Explicación: `upper()` devuelve un texto nuevo, pero acá nadie lo guarda. `t` sigue siendo `hola`. Haría falta `t = t.upper()`.

Pista: ¿Se guardó el resultado de upper()?

*Alternativo, escribir código*

**2. Mostrá `nombre` con la primera letra en mayúscula y el resto en minúscula.**

Ya escrito al empezar:

```python
nombre = "rOSARIO"
```

Una solución:

```python
nombre = "rOSARIO"
print(nombre.capitalize())
```

Tiene que mostrar:

```
Rosario
```

Tiene que cumplir `\.(capitalize|title)\s*\(`: Usá capitalize().

Explicación: `capitalize()` arregla las dos cosas a la vez: la primera letra en mayúscula y las demás en minúscula.

Pista: Hay un método que hace justo eso.

*Alternativo, elegir*

**3. ¿Qué muestra este código?**

```python
x = "  mate  "
print(len(x.strip()))
```

- **[correcta]** `4`
- `8`
- `6`
- `2`

Explicación: Después de `strip()` queda `mate`, sin los espacios de los costados: 4 caracteres.

Pista: Contá las letras sin los espacios de afuera.

*Alternativo, escribir código*

**4. La persona puede escribir espacios de más. Usá `strip` para que el programa salude sin espacios de sobra.**

Ya escrito al empezar:

```python
nombre = input("Nombre: ")
print("Bienvenido, " + nombre)
```

Datos para input(): `   Leo`

Una solución:

```python
nombre = input("Nombre: ").strip()
print("Bienvenido, " + nombre)
```

Tiene que mostrar:

```
Nombre:    Leo
Bienvenido, Leo
```

Tiene que cumplir `\.strip\s*\(`: Usá strip().

Explicación: Con `strip()` se van los espacios que la persona escribió antes del nombre, y el saludo queda prolijo.

Pista: Podés aplicar strip() directamente a lo que devuelve input().

*Alternativo, completar*

**5. Completá para borrar los puntos del número.**

```python
n = "1.250.000"
print(n.replace(".", ___))
```

Piezas correctas, en orden: `""`. De más: `" "`, `"."`, `0`.

Explicación: Reemplazar cada punto por un texto vacío, `""`, es lo mismo que borrarlo.

Pista: ¿Por qué hay que cambiar el punto para que desaparezca?

*Alternativo, elegir*

**6. ¿Qué muestra este código?**

```python
saludo = "Buen día"
print(saludo.replace("noche", "tarde"))
```

- **[correcta]** `Buen día`
- `Buen tarde`
- Da un error
- Nada

Explicación: Si `replace` no encuentra el texto, devuelve el original sin cambios y sin error.

Pista: ¿Aparece la palabra noche en el saludo?

*Alternativo, escribir código*

**7. Contá cuántas veces aparece la letra `e` en `frase` y mostrá el número.**

Ya escrito al empezar:

```python
frase = "el que espera desespera"
```

Una solución:

```python
frase = "el que espera desespera"
print(frase.count("e"))
```

Tiene que mostrar:

```
7
```

Tiene que cumplir `\.count\s*\(`: Usá count().

Explicación: `count("e")` recorre todo el texto y cuenta cada `e`: hay 7.

Pista: Usá el método count.

*Alternativo, elegir*

**8. ¿Qué muestra este código?**

```python
print("Sendero".find("x"))
```

- **[correcta]** `-1`
- `0`
- Da un error
- `None`

Explicación: Cuando no encuentra lo que busca, `find` da -1. No da error.

Pista: ¿Hay una x en Sendero?

### py2-08 · Partir y unir texto

Convertís un texto en una lista de palabras y una lista en un texto, para recorrer, contar y transformar.

#### Tarjeta: Partir con split

`split()` parte un texto en una **lista** de pedazos. Sin nada entre los paréntesis, corta en los espacios y no deja pedazos vacíos aunque sobren espacios.

Con un texto adentro, corta ahí: `split(",")` corta en cada coma.

```python
frase = "voy a la plaza"
palabras = frase.split()
print(palabras)
print(len(palabras))
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
fecha = "28/12/2026"
partes = fecha.split("/")
print(partes[1])
```

- **[correcta]** `12`
- `28`
- `2026`
- `/`

Explicación: La fecha se parte en cada barra: `["28", "12", "2026"]`. La posición 1 es la segunda: `12`.

Pista: La posición 1 es la segunda.

*Ejercicio, escribir código*

**2. Separá `datos` en cada coma y mostrá la lista que queda.**

Ya escrito al empezar:

```python
datos = "pan,leche,yerba"
```

Una solución:

```python
datos = "pan,leche,yerba"
print(datos.split(","))
```

Tiene que mostrar:

```
['pan', 'leche', 'yerba']
```

Tiene que cumplir `\.split\s*\(`: Usá split().

Explicación: Con `split(",")` el texto se corta en cada coma, y cada pedazo pasa a ser un elemento de la lista.

Pista: Pasale la coma a split.

#### Tarjeta: Unir con join

`join` hace lo contrario de `split`: une una lista de textos en uno solo. Primero va el **separador**, después `.join(lista)`.

Todos los elementos tienen que ser textos: para unir números, antes hay que pasarlos a texto.

```python
letras = ["S", "O", "L"]
print("".join(letras))
print("-".join(letras))
print(", ".join(["Ana", "Leo", "Sol"]))
```

*Ejercicio, completar*

**3. Completá para que el programa muestre `Ana y Leo`.**

```python
nombres = ["Ana", "Leo"]
print(___.join(nombres))
```

Piezas correctas, en orden: `" y "`. De más: `"y"`, `nombres`, `" "`.

Explicación: El separador va antes de `.join`, y tiene que llevar los espacios: `" y "`.

Pista: El separador es un texto con espacios a los costados.

*Ejercicio, elegir*

**4. ¿Qué pasa al ejecutar este código?**

```python
print("-".join([1, 2, 3]))
```

- **[correcta]** Da un error
- Muestra `1-2-3`
- Muestra `[1-2-3]`
- Muestra `6`

Explicación: `join` solo une textos. Con números da un error; habría que convertirlos antes con `str`.

Pista: ¿Qué tipo de datos acepta join?

#### Tarjeta: Recorrer las palabras

Como `split` devuelve una lista, se puede recorrer con `for` y hacer algo con cada palabra: cambiarla, medirla o guardarla en otra lista.

Un patrón muy común: partir, transformar cada parte y volver a unir con `join`.

```python
frase = "el sol sale temprano"
for palabra in frase.split():
    print(palabra.capitalize())
```

*Ejercicio, escribir código*

**5. Armá las iniciales de `nombre`: la primera letra de cada palabra, en mayúscula y todas juntas.**

Ya escrito al empezar:

```python
nombre = "jorge luis borges"
```

Una solución:

```python
nombre = "jorge luis borges"
iniciales = ""
for p in nombre.split():
    iniciales += p[0].upper()
print(iniciales)
```

Tiene que mostrar:

```
JLB
```

Tiene que cumplir `\.split\s*\(`: Partí el nombre con split().

Tiene que cumplir `\bfor\b`: Recorré las palabras con un for.

Explicación: Se recorre cada palabra, se toma su primera letra con `[0]`, se pasa a mayúscula y se suma al texto de las iniciales.

Pista: Empezá con un texto vacío y sumale una letra en cada vuelta.

*Ejercicio, ordenar*

**6. Ordená las líneas para que el programa muestre cada palabra con su largo.**

Orden correcto:

```python
frase = "mate amargo"
for p in frase.split():
    print(p, len(p))
```

Explicación: Primero se crea el texto, después el `for` recorre sus palabras y el `print`, con sangría, muestra cada una con su largo.

Pista: El texto tiene que existir antes del for.

#### Tarjeta: Contar palabras

Para contar palabras se parte el texto y se mide la lista con `len`. Para saber cuántas veces aparece una palabra, se usa `count` sobre la lista: así cuenta palabras enteras.

Sobre el texto, en cambio, `count("la")` también cuenta la `la` de `plaza`.

```python
texto = "la casa y la plaza y la calle"
palabras = texto.split()
print(len(palabras))
print(palabras.count("la"))
print(texto.count("la"))
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
print(len("  hola   mundo  ".split()))
```

- **[correcta]** `2`
- `3`
- `5`
- `9`

Explicación: Sin nada entre los paréntesis, `split` ignora los espacios que sobran: quedan solo `hola` y `mundo`.

Pista: Los espacios de más no forman palabras.

*Ejercicio, escribir código*

**8. Escribí `contar_palabras(texto)`, que devuelva cuántas palabras tiene el texto.**

Ya escrito al empezar:

```python
def contar_palabras(texto):
    pass
```

Una solución:

```python
def contar_palabras(texto):
    return len(texto.split())
```

Pruebas:

```python
assert contar_palabras("hola mundo") == 2, "hola mundo tiene 2 palabras"
assert contar_palabras("") == 0, "un texto vacío tiene 0 palabras"
assert contar_palabras("  uno  dos tres ") == 3, "con espacios de más tendría que dar 3"
```

Explicación: Se parte el texto en palabras y se cuenta cuántas quedaron con `len`. Un texto vacío da una lista vacía, con 0 palabras.

Pista: Combiná split y len.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Este código muestra `3`.**

```python
print(len("a,b,,c".split(",")))
```

Respuesta: **Falso**

Explicación: Con un separador, `split` deja un pedazo vacío entre dos comas seguidas: queda `["a", "b", "", "c"]`, con 4 elementos.

Pista: Fijate qué hay entre las dos comas seguidas.

*Alternativo, escribir código*

**2. La persona escribe dos números separados por un espacio. Partí lo que escribe y mostrá la suma.**

Ya escrito al empezar:

```python
linea = input("Dos números: ")
```

Datos para input(): `4 9`

Una solución:

```python
linea = input("Dos números: ")
partes = linea.split()
print(int(partes[0]) + int(partes[1]))
```

Tiene que mostrar:

```
Dos números: 4 9
13
```

Tiene que cumplir `\.split\s*\(`: Usá split().

Explicación: `split()` da una lista con los dos números como texto. Hay que convertir cada uno con `int` antes de sumar.

Pista: Partí la línea y convertí cada parte con int.

*Alternativo, escribir código*

**3. Uní los elementos de `pasos` con ` > ` entre cada uno y mostrá el resultado.**

Ya escrito al empezar:

```python
pasos = ["Inicio", "Cursos", "Python"]
```

Una solución:

```python
pasos = ["Inicio", "Cursos", "Python"]
print(" > ".join(pasos))
```

Tiene que mostrar:

```
Inicio > Cursos > Python
```

Tiene que cumplir `\.join\s*\(`: Usá join().

Explicación: El separador `" > "` va antes de `.join`, y queda entre cada par de elementos.

Pista: El separador lleva un espacio a cada lado.

*Alternativo, elegir*

**4. ¿Qué muestra este código?**

```python
print("".join(["10", "20"]))
```

- **[correcta]** `1020`
- `30`
- `10 20`
- Da un error

Explicación: Los elementos son textos, así que `join` los pega sin sumarlos. Con separador vacío, quedan juntos.

Pista: Son textos, no números.

*Alternativo, elegir*

**5. ¿Qué muestra este código?**

```python
largas = []
for p in "un día de mucho sol".split():
    if len(p) > 3:
        largas.append(p)
print(largas)
```

- **[correcta]** `['mucho']`
- `['día', 'mucho']`
- `['un', 'de', 'sol']`
- `['mucho', 'sol']`

Explicación: Solo `mucho` tiene más de 3 letras. `día` y `sol` tienen 3 justas, así que no entran.

Pista: Más de 3 no incluye el 3.

*Alternativo, escribir código*

**6. Mostrá cada palabra de `frase` dada vuelta, una por línea.**

Ya escrito al empezar:

```python
frase = "sol mar"
```

Una solución:

```python
frase = "sol mar"
for p in frase.split():
    print(p[::-1])
```

Tiene que mostrar:

```
los
ram
```

Tiene que cumplir `\bfor\b`: Recorré las palabras con un for.

Explicación: Se recorre cada palabra con `for`, y `[::-1]` la da vuelta antes de mostrarla.

Pista: La rebanada [::-1] da vuelta un texto.

*Alternativo, completar*

**7. Completá para contar cuántas veces aparece la palabra `no`.**

```python
texto = "no sé si no viene"
print(texto.split().___("no"))
```

Piezas correctas, en orden: `count`. De más: `find`, `len`, `index`.

Explicación: La lista de palabras tiene el método `count`, que cuenta cuántas veces está un elemento: `no` aparece 2 veces.

Pista: ¿Qué método cuenta apariciones?

*Alternativo, escribir código*

**8. Escribí `palabra_mas_larga(texto)`, que devuelva la palabra más larga del texto.**

Ya escrito al empezar:

```python
def palabra_mas_larga(texto):
    pass
```

Una solución:

```python
def palabra_mas_larga(texto):
    mayor = ""
    for p in texto.split():
        if len(p) > len(mayor):
            mayor = p
    return mayor
```

Pruebas:

```python
assert palabra_mas_larga("el camino es largo") == "camino", "la más larga es camino"
assert palabra_mas_larga("sol") == "sol", "con una sola palabra, es esa"
```

Explicación: Se guarda la más larga encontrada hasta ahora y se compara con cada palabra. Si aparece una más larga, la reemplaza.

Pista: Empezá con un texto vacío y comparalo con cada palabra.

### py2-09 · Mostrar números prolijos

Redondeás, elegís cuántos decimales se ven, agregás separador de miles y armás columnas derechas.

#### Tarjeta: Redondear con round

`round(numero, decimales)` redondea a esa cantidad de decimales. Sin el segundo número, redondea al entero más cercano y devuelve un `int`.

`round` cambia el número. Si solo querés que se vea prolijo, conviene el formato de la tarjeta siguiente.

```python
precio = 1234.5678
print(round(precio, 2))
print(round(precio))
print(round(7 / 3, 1))
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
print(round(3.14159, 3))
```

- **[correcta]** `3.142`
- `3.141`
- `3.14`
- `3`

Explicación: Con 3 decimales se mira el cuarto, que es 5, y se redondea para arriba: 3.142.

Pista: ¿Qué número viene después del tercer decimal?

*Ejercicio, escribir código*

**2. Calculá el promedio de `notas` y mostralo redondeado a un decimal.**

Ya escrito al empezar:

```python
notas = [7, 8, 8]
```

Una solución:

```python
notas = [7, 8, 8]
print(round(sum(notas) / len(notas), 1))
```

Tiene que mostrar:

```
7.7
```

Tiene que cumplir `round\s*\(`: Usá round().

Explicación: El promedio da 7.666... y `round(..., 1)` lo deja en 7.7.

Pista: Pasale a round el promedio y la cantidad de decimales.

#### Tarjeta: Decimales en una f-string

En una f-string, después del valor se pueden poner dos puntos y un **formato**. `:.2f` muestra el número con dos decimales exactos, aunque sean ceros.

El número guardado no cambia: solo cambia cómo se ve.

```python
total = 1500 / 7
print(total)
print(f"{total:.2f}")
print(f"{3:.2f}")
```

*Ejercicio, completar*

**3. Completá para mostrar el precio con dos decimales.**

```python
precio = 99.5
print(f"Total: ${precio___}")
```

Piezas correctas, en orden: `:.2f`. De más: `.2f`, `:2`, `:.2`.

Explicación: Adentro de las llaves van el valor, dos puntos y el formato: `.2f` quiere decir dos decimales.

Pista: El formato empieza con dos puntos.

*Ejercicio, elegir*

**4. ¿Qué muestra este código?**

```python
x = 2 / 3
print(f"{x:.1f}")
```

- **[correcta]** `0.7`
- `0.6`
- `0.67`
- `0.666`

Explicación: 2 dividido 3 es 0.666... y con un decimal se redondea a 0.7.

Pista: El formato redondea, no corta.

#### Tarjeta: Separador de miles

Con `:,` la f-string agrega un separador cada tres cifras. Python usa la coma, como en inglés; en la Argentina se usa el punto, así que se puede cambiar con `replace`.

También se combina con los decimales: `:,.2f`.

```python
visitas = 1250300
print(f"{visitas:,}")
print(f"{visitas:,}".replace(",", "."))
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
print(f"{2500000:,}")
```

- **[correcta]** `2,500,000`
- `2.500.000`
- `2500000`
- `2,500,000.00`

Explicación: El formato `:,` separa de a tres cifras con comas y, como el número es entero, no agrega decimales.

Pista: Python usa la coma para los miles.

*Ejercicio, escribir código*

**6. Mostrá `sueldo` con puntos como separador de miles, al estilo argentino: `Sueldo: $850.000`.**

Ya escrito al empezar:

```python
sueldo = 850000
```

Una solución:

```python
sueldo = 850000
texto = f"{sueldo:,}".replace(",", ".")
print(f"Sueldo: ${texto}")
```

Tiene que mostrar:

```
Sueldo: $850.000
```

Tiene que cumplir `:,`: Usá el formato :, en una f-string.

Tiene que cumplir `\.replace\s*\(`: Cambiá las comas por puntos con replace.

Explicación: Primero `:,` agrega las comas y después `replace` las cambia por puntos.

Pista: Armá el número con :, y cambiá las comas con replace.

#### Tarjeta: Ancho y alineación

Un número después de los dos puntos fija el **ancho**: cuántos lugares ocupa el valor. Con `<` se alinea a la izquierda, con `>` a la derecha y con `^` al centro.

Sirve para armar tablas y tickets con columnas derechas. Sin indicarlo, los números van a la derecha y los textos a la izquierda.

```python
print(f"{'Pan':<8}{450:>6}")
print(f"{'Yerba':<8}{2300:>6}")
print(f"[{'ok':^6}]")
```

*Ejercicio, unir con flechas*

**7. Uní cada formato con lo que hace.**

- `:<10` con alinea a la izquierda en 10 lugares
- `:>10` con alinea a la derecha en 10 lugares
- `:^10` con centra en 10 lugares
- `:.1f` con muestra un solo decimal

Explicación: `<`, `>` y `^` eligen la alineación, y el número, el ancho. `.1f` es otra cosa: la cantidad de decimales.

Pista: La flecha apunta hacia el lado donde queda el texto.

*Ejercicio, escribir código*

**8. Mostrá un ticket con cada producto alineado a la izquierda en 10 lugares y su precio a la derecha en 6.**

Ya escrito al empezar:

```python
nombres = ["Pan", "Leche", "Queso"]
precios = [450, 1200, 3800]
```

Una solución:

```python
nombres = ["Pan", "Leche", "Queso"]
precios = [450, 1200, 3800]
for i in range(len(nombres)):
    print(f"{nombres[i]:<10}{precios[i]:>6}")
```

Tiene que mostrar:

```
Pan          450
Leche       1200
Queso       3800
```

Tiene que cumplir `:\s*<\s*10`: Alineá el nombre con :<10.

Tiene que cumplir `:\s*>?\s*6\s*\}`: Alineá el precio con :>6.

Explicación: En cada vuelta, `:<10` ocupa 10 lugares con el nombre y `:>6` pone el precio contra la derecha, así las columnas quedan alineadas.

Pista: Recorré las posiciones con range(len(nombres)).

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Este código muestra `2.0`.**

```python
print(round(2.4))
```

Respuesta: **Falso**

Explicación: Sin segundo número, `round` devuelve un entero: muestra `2`, sin decimales.

Pista: ¿Qué devuelve round sin la cantidad de decimales?

*Alternativo, escribir código*

**2. Mostrá el precio con el IVA del 21 por ciento, redondeado a dos decimales.**

Ya escrito al empezar:

```python
precio = 1999.99
```

Una solución:

```python
precio = 1999.99
print(round(precio * 1.21, 2))
```

Tiene que mostrar:

```
2419.99
```

Tiene que cumplir `round\s*\(`: Usá round().

Explicación: Multiplicar por 1.21 suma el 21 por ciento. El resultado tiene muchos decimales, y `round(..., 2)` lo deja en 2419.99.

Pista: Multiplicá por 1.21 y redondeá a 2.

*Alternativo, escribir código*

**3. Mostrá `distancia` con un solo decimal usando una f-string: `Recorriste 12.3 km`.**

Ya escrito al empezar:

```python
distancia = 12.345
```

Una solución:

```python
distancia = 12.345
print(f"Recorriste {distancia:.1f} km")
```

Tiene que mostrar:

```
Recorriste 12.3 km
```

Tiene que cumplir `:\s*\.1f`: Usá el formato :.1f.

Explicación: El formato `.1f` muestra un solo decimal, sin cambiar el valor guardado en la variable.

Pista: Adentro de las llaves, la variable y :.1f.

*Alternativo, elegir*

**4. ¿Qué muestra este código?**

```python
print(f"{5:.2f}")
```

- **[correcta]** `5.00`
- `5`
- `5.0`
- `5.2`

Explicación: El formato `.2f` siempre muestra dos decimales, aunque el número sea entero.

Pista: Con .2f siempre hay dos decimales.

*Alternativo, completar*

**5. Completá para mostrar el número con separador de miles.**

```python
print(f"{1500000___}")
```

Piezas correctas, en orden: `:,`. De más: `,`, `:.`, `.,`.

Explicación: Adentro de las llaves, después del valor, van los dos puntos y la coma.

Pista: El formato empieza con dos puntos.

*Alternativo, elegir*

**6. ¿Qué muestra este código?**

```python
print(f"{1234.5:,.2f}")
```

- **[correcta]** `1,234.50`
- `1.234,50`
- `1234.50`
- `1,234.5`

Explicación: `:,.2f` combina las dos cosas: comas para los miles y dos decimales exactos.

Pista: Python usa la coma para los miles y el punto para los decimales.

*Alternativo, elegir*

**7. ¿Qué muestra este código?**

```python
print(f"[{'hola':>6}]")
```

- **[correcta]** `[  hola]`
- `[hola  ]`
- `[ hola ]`
- `[hola]`

Explicación: Con `:>6` el texto ocupa 6 lugares y queda contra la derecha: dos espacios y después `hola`.

Pista: La flecha apunta a la derecha.

*Alternativo, escribir código*

**8. Mostrá los números del 1 al 3, cada uno entre corchetes y alineado a la derecha en 4 lugares, como `[   1]`.**

Una solución:

```python
for n in range(1, 4):
    print(f"[{n:>4}]")
```

Tiene que mostrar:

```
[   1]
[   2]
[   3]
```

Tiene que cumplir `:\s*>?\s*4\s*\}`: Usá el formato :>4.

Explicación: Con `:>4` cada número ocupa 4 lugares contra la derecha. Los números ya se alinean a la derecha, así que `:4` también funciona.

Pista: Un for con range y una f-string con :>4.

## Unidad: Diccionarios y tuplas

### py2-10 · Diccionarios

Guardás datos con nombre: buscás por la clave y encontrás el valor, como en una agenda.

#### Tarjeta: Claves y valores

Un **diccionario** guarda pares de **clave** y **valor**, entre llaves: `{"pan": 450}`. La clave es el nombre con el que buscás, y el valor, lo que guardás.

Es como una agenda: buscás por el nombre y encontrás el teléfono. Las claves no se repiten.

```python
precios = {"pan": 450, "leche": 1200, "yerba": 2300}
print(precios)
print(len(precios))
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
edades = {"Ana": 30, "Leo": 25, "Sol": 41}
print(len(edades))
```

- **[correcta]** `3`
- `6`
- `2`
- `1`

Explicación: `len` cuenta los pares de clave y valor: hay 3, uno por persona.

Pista: Cada par cuenta una vez.

*Ejercicio, escribir código*

**2. Creá el diccionario `stock` con `"remeras"` en 12 y `"buzos"` en 5, y mostralo.**

Una solución:

```python
stock = {"remeras": 12, "buzos": 5}
print(stock)
```

Tiene que mostrar:

```
{'remeras': 12, 'buzos': 5}
```

Pruebas:

```python
assert stock == {"remeras": 12, "buzos": 5}, "stock tiene que tener remeras en 12 y buzos en 5"
```

Explicación: Entre llaves van los pares, separados por comas, y en cada par la clave y el valor se separan con dos puntos.

Pista: Cada par se escribe clave: valor.

#### Tarjeta: Leer con corchetes y con get

Para leer un valor se escribe la clave entre corchetes: `precios["pan"]`. Si la clave no existe, da un error.

`get` es la forma segura: si la clave no está, devuelve `None`, o el valor que le pases como segundo dato.

```python
precios = {"pan": 450, "leche": 1200}
print(precios["pan"])
print(precios.get("queso"))
print(precios.get("queso", 0))
```

*Ejercicio, elegir*

**3. ¿Qué pasa al ejecutar este código?**

```python
d = {"a": 1}
print(d["b"])
```

- **[correcta]** Da un error
- Muestra `None`
- Muestra `0`
- Muestra `b`

Explicación: Con corchetes, una clave que no existe da un error. Para que no falle hay que usar `get` o preguntar antes con `in`.

Pista: ¿Existe la clave b?

*Ejercicio, completar*

**4. Completá para que el programa muestre `0` cuando el producto no está.**

```python
stock = {"remeras": 12}
print(stock.___("medias", ___))
```

Piezas correctas, en orden: `get`, `0`. De más: `find`, `None`, `count`.

Explicación: `get` recibe la clave y el valor que devuelve si no la encuentra. Como `medias` no está, da 0.

Pista: El segundo dato de get es lo que devuelve si no encuentra la clave.

#### Tarjeta: Agregar y cambiar

Asignar a una clave la **agrega** si no existía, o **cambia** su valor si ya estaba. Es la misma línea para las dos cosas: `dic[clave] = valor`.

Para sumarle algo a un valor que ya está, se usa `+=`, como con cualquier variable.

```python
notas = {"Ana": 7}
notas["Leo"] = 9
notas["Ana"] = 8
print(notas)
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
puntos = {"rojo": 10}
puntos["rojo"] += 5
puntos["azul"] = 3
print(puntos)
```

- **[correcta]** `{'rojo': 15, 'azul': 3}`
- `{'rojo': 10, 'azul': 3}`
- `{'rojo': 5, 'azul': 3}`
- `{'rojo': 15}`

Explicación: `+= 5` le suma 5 al valor de `rojo`, que pasa a 15. Después se agrega la clave `azul` con 3.

Pista: Hacé las dos líneas en orden.

*Ejercicio, escribir código*

**6. Agregá `"queso"` con precio 3800 a `precios`, subí el pan a 500 y mostrá el diccionario.**

Ya escrito al empezar:

```python
precios = {"pan": 450, "leche": 1200}
```

Una solución:

```python
precios = {"pan": 450, "leche": 1200}
precios["queso"] = 3800
precios["pan"] = 500
print(precios)
```

Tiene que mostrar:

```
{'pan': 500, 'leche': 1200, 'queso': 3800}
```

Pruebas:

```python
assert precios == {"pan": 500, "leche": 1200, "queso": 3800}, "precios no quedó como se pedía"
```

Explicación: Las dos cosas se hacen igual, asignando a la clave. `pan` ya estaba, así que cambia; `queso` no estaba, así que se agrega al final.

Pista: Una línea para cada cambio, con corchetes y un signo igual.

#### Tarjeta: Preguntar con in

`in` pregunta si una **clave** está en el diccionario. Busca solo entre las claves, no entre los valores.

Antes de leer con corchetes, conviene preguntar con `in` para evitar el error.

```python
agenda = {"Ana": "381-1111", "Leo": "381-2222"}
print("Ana" in agenda)
print("381-1111" in agenda)
nombre = "Sol"
if nombre in agenda:
    print(agenda[nombre])
else:
    print("No está en la agenda")
```

*Ejercicio, verdadero o falso*

**7. Este código muestra `True`.**

```python
d = {"uno": 1, "dos": 2}
print(2 in d)
```

Respuesta: **Falso**

Explicación: `in` busca entre las claves, que son `uno` y `dos`. El 2 es un valor, no una clave.

Pista: ¿Dónde busca in en un diccionario?

*Ejercicio, escribir código*

**8. Si el producto que escribe la persona está en `precios`, mostrá su precio; si no, mostrá `No tenemos`.**

Ya escrito al empezar:

```python
precios = {"pan": 450, "leche": 1200}
producto = input("Producto: ")
```

Datos para input(): `leche`

Una solución:

```python
precios = {"pan": 450, "leche": 1200}
producto = input("Producto: ")
if producto in precios:
    print(precios[producto])
else:
    print("No tenemos")
```

Tiene que mostrar:

```
Producto: leche
1200
```

Tiene que cumplir `\bin\s+precios`: Preguntá con in si el producto está.

Tiene que cumplir `\belse\b`: Agregá un else para cuando no está.

Explicación: Primero se pregunta con `in` si la clave está. Si está, se lee con corchetes sin riesgo de error; si no, se avisa.

Pista: Un if con producto in precios y un else.

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Cuál de estas líneas crea un diccionario sin errores?**

- **[correcta]** `x = {"a": 1, "b": 2}`
- `x = {"a" 1, "b" 2}`
- `x = ["a": 1]`
- `x = ("a" = 1)`

Explicación: Un diccionario va entre llaves, y en cada par la clave y el valor se separan con dos puntos.

Pista: Fijate en las llaves y en los dos puntos.

*Alternativo, escribir código*

**2. Creá el diccionario `capitales` con Argentina y Buenos Aires, y Perú y Lima. Después mostrá la capital de Perú usando el diccionario.**

Una solución:

```python
capitales = {"Argentina": "Buenos Aires", "Perú": "Lima"}
print(capitales["Perú"])
```

Tiene que mostrar:

```
Lima
```

Pruebas:

```python
assert capitales == {"Argentina": "Buenos Aires", "Perú": "Lima"}, "capitales tiene que tener los dos países"
```

Tiene que cumplir `capitales\s*\[`: Leé la capital del diccionario con corchetes.

Explicación: Cada país es una clave y su capital, el valor. Con `capitales["Perú"]` se busca por la clave.

Pista: Primero el diccionario y después la búsqueda con corchetes.

*Alternativo, unir con flechas*

**3. Con `pais = {"nombre": "Chile", "capital": "Santiago"}`, uní cada expresión con lo que da.**

- `pais["nombre"]` con Chile
- `pais["capital"]` con Santiago
- `pais.get("idioma")` con None
- `pais.get("idioma", "-")` con -

Explicación: Con corchetes se lee el valor de una clave. `get` no da error si la clave no está: devuelve `None` o el valor que le pases.

Pista: La clave idioma no existe.

*Alternativo, escribir código*

**4. Usá `get` para mostrar cuántas `"gorras"` hay en `stock`, o 0 si no están.**

Ya escrito al empezar:

```python
stock = {"remeras": 12, "buzos": 5}
```

Una solución:

```python
stock = {"remeras": 12, "buzos": 5}
print(stock.get("gorras", 0))
```

Tiene que mostrar:

```
0
```

Tiene que cumplir `\.get\s*\(`: Usá get().

Explicación: `get("gorras", 0)` busca la clave y, como no está, devuelve el 0 en lugar de dar un error.

Pista: El segundo dato de get es el valor por si no está.

*Alternativo, completar*

**5. Completá para sumar 1 a las visitas de `"ana"`.**

```python
visitas = {"ana": 3}
visitas["ana"] ___ 1
print(visitas)
```

Piezas correctas, en orden: `+=`. De más: `=`, `==`, `+`.

Explicación: Con `+=` se suma al valor que ya tenía la clave: de 3 pasa a 4.

Pista: Es el mismo signo que para sumar a una variable.

*Alternativo, escribir código*

**6. Agregá a `carrito`, que empieza vacío, `"yerba"` con cantidad 2 y `"azúcar"` con cantidad 1. Después mostralo.**

Ya escrito al empezar:

```python
carrito = {}
```

Una solución:

```python
carrito = {}
carrito["yerba"] = 2
carrito["azúcar"] = 1
print(carrito)
```

Tiene que mostrar:

```
{'yerba': 2, 'azúcar': 1}
```

Pruebas:

```python
assert carrito == {"yerba": 2, "azúcar": 1}, "carrito no quedó como se pedía"
```

Explicación: Un diccionario vacío se crea con `{}`. Cada asignación con una clave nueva agrega un par.

Pista: Asigná cada producto con corchetes.

*Alternativo, elegir*

**7. ¿Qué muestra este código?**

```python
colores = {"rojo": "#f00", "azul": "#00f"}
print("verde" in colores, "azul" in colores)
```

- **[correcta]** `False True`
- `True True`
- `False False`
- `True False`

Explicación: `verde` no es una clave del diccionario y `azul` sí.

Pista: Revisá las claves.

*Alternativo, escribir código*

**8. Escribí `precio_de(producto)`, que devuelva el precio si el producto está en `precios`, y -1 si no está.**

Ya escrito al empezar:

```python
precios = {"pan": 450, "leche": 1200}

def precio_de(producto):
    pass
```

Una solución:

```python
precios = {"pan": 450, "leche": 1200}

def precio_de(producto):
    if producto in precios:
        return precios[producto]
    return -1
```

Pruebas:

```python
assert precio_de("pan") == 450, "precio_de(\"pan\") tendría que dar 450"
assert precio_de("queso") == -1, "si no está tendría que dar -1"
```

Explicación: Con `in` se pregunta si la clave está. También funciona `precios.get(producto, -1)`, que hace lo mismo en una línea.

Pista: Preguntá con in o usá get con un valor por defecto.

### py2-11 · Recorrer un diccionario

Recorrés claves y valores, contás cosas con un diccionario y borrás lo que ya no hace falta.

#### Tarjeta: Recorrer las claves

Un `for` sobre un diccionario recorre sus **claves**, en el orden en que se agregaron. Con cada clave, se puede leer su valor con corchetes.

`values()` da solo los valores: sirve, por ejemplo, para sumarlos con `sum`.

```python
precios = {"pan": 450, "leche": 1200, "yerba": 2300}
for producto in precios:
    print(producto)
print(sum(precios.values()))
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
edades = {"Ana": 30, "Leo": 25}
for x in edades:
    print(x)
```

- **[correcta]** `Ana`, `Leo`
- `30`, `25`
- `Ana 30`, `Leo 25`
- `edades`

Explicación: El `for` sobre un diccionario recorre las claves, así que `x` toma los nombres.

Pista: ¿Qué recorre un for sobre un diccionario?

*Ejercicio, escribir código*

**2. Mostrá el total de `gastos`, sumando todos los valores.**

Ya escrito al empezar:

```python
gastos = {"alquiler": 250000, "luz": 30000, "internet": 18000}
```

Una solución:

```python
gastos = {"alquiler": 250000, "luz": 30000, "internet": 18000}
print(sum(gastos.values()))
```

Tiene que mostrar:

```
298000
```

Tiene que cumplir `\.values\s*\(|\bfor\b`: Recorré los valores con values() o con un for.

Explicación: `values()` da los montos y `sum` los suma. También se puede acumular con un `for` sobre las claves.

Pista: Sumá los valores con sum y values().

#### Tarjeta: Claves y valores con items

`items()` da los pares de clave y valor. En el `for` se ponen **dos** variables separadas por coma: la primera recibe la clave y la segunda, el valor.

Así no hace falta escribir `notas[nombre]` en cada vuelta.

```python
notas = {"Ana": 9, "Leo": 6}
for nombre, nota in notas.items():
    print(f"{nombre}: {nota}")
```

*Ejercicio, ordenar*

**3. Ordená las líneas para mostrar cada país con su capital.**

Orden correcto:

```python
capitales = {"Chile": "Santiago", "Perú": "Lima"}
for pais, capital in capitales.items():
    print(pais, "->", capital)
```

Explicación: Primero el diccionario; después el `for` con `items()`, que da cada país con su capital, y el `print` con sangría.

Pista: El diccionario tiene que existir antes del for.

*Ejercicio, escribir código*

**4. Mostrá solo los productos de `stock` que tienen menos de 5 unidades, cada uno con su cantidad.**

Ya escrito al empezar:

```python
stock = {"remeras": 12, "gorras": 3, "buzos": 5, "medias": 1}
```

Una solución:

```python
stock = {"remeras": 12, "gorras": 3, "buzos": 5, "medias": 1}
for producto, cantidad in stock.items():
    if cantidad < 5:
        print(producto, cantidad)
```

Tiene que mostrar:

```
gorras 3
medias 1
```

Tiene que cumplir `\.items\s*\(`: Recorré con items().

Explicación: Con `items()` se recorren los pares, y el `if` deja pasar solo los que tienen menos de 5. Los buzos tienen 5 justos, así que no entran.

Pista: Un for con items() y adentro un if.

#### Tarjeta: Contar con un diccionario

Un diccionario sirve para contar: cada clave es lo que contás y su valor, cuántas veces apareció. Si la clave ya está, se le suma 1; si no, se agrega con 1.

Con `get` queda en una sola línea: `conteo[v] = conteo.get(v, 0) + 1`.

```python
votos = ["sí", "no", "sí", "sí", "no"]
conteo = {}
for v in votos:
    if v in conteo:
        conteo[v] += 1
    else:
        conteo[v] = 1
print(conteo)
```

*Ejercicio, completar*

**5. Completá para contar las letras de la palabra.**

```python
conteo = {}
for letra in "ala":
    conteo[letra] = conteo.___(letra, ___) + 1
print(conteo)
```

Piezas correctas, en orden: `get`, `0`. De más: `count`, `1`, `find`.

Explicación: La primera vez que aparece una letra, `get` devuelve 0 y se guarda 1. Las siguientes veces suma al valor que ya tenía.

Pista: Si la letra todavía no está, se arranca desde cero.

*Ejercicio, escribir código*

**6. Contá cuántas veces aparece cada palabra de `texto` y mostrá el diccionario.**

Ya escrito al empezar:

```python
texto = "mate y más mate y pan"
```

Una solución:

```python
texto = "mate y más mate y pan"
conteo = {}
for p in texto.split():
    conteo[p] = conteo.get(p, 0) + 1
print(conteo)
```

Tiene que mostrar:

```
{'mate': 2, 'y': 2, 'más': 1, 'pan': 1}
```

Tiene que cumplir `\.split\s*\(`: Partí el texto con split().

Explicación: Se parte el texto en palabras y se cuenta cada una con el diccionario. Las claves quedan en el orden en que aparecieron por primera vez.

Pista: Partí con split y contá con get.

#### Tarjeta: Borrar con del y pop

`del dic[clave]` borra un par del diccionario. Si la clave no existe, da un error, así que conviene preguntar antes con `in`.

`pop(clave)` también lo saca, pero además devuelve el valor que tenía.

```python
agenda = {"Ana": "381-1111", "Leo": "381-2222"}
del agenda["Leo"]
print(agenda)
telefono = agenda.pop("Ana")
print(telefono, agenda)
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
d = {"a": 1, "b": 2, "c": 3}
del d["b"]
print(len(d), list(d))
```

- **[correcta]** `2 ['a', 'c']`
- `3 ['a', 'b', 'c']`
- `2 ['a', 'b']`
- Da un error

Explicación: `del` borra el par de la clave `b`. Quedan 2 pares, con las claves `a` y `c`.

Pista: ¿Qué clave se borró?

*Ejercicio, escribir código*

**8. Si el producto que escribe la persona está en `carrito`, borralo. Después mostrá el carrito.**

Ya escrito al empezar:

```python
carrito = {"yerba": 2, "azúcar": 1, "galletas": 3}
quitar = input("¿Qué sacás? ")
```

Datos para input(): `azúcar`

Una solución:

```python
carrito = {"yerba": 2, "azúcar": 1, "galletas": 3}
quitar = input("¿Qué sacás? ")
if quitar in carrito:
    del carrito[quitar]
print(carrito)
```

Tiene que mostrar:

```
¿Qué sacás? azúcar
{'yerba': 2, 'galletas': 3}
```

Tiene que cumplir `\bdel\b|\.pop\s*\(`: Borrá con del o con pop().

Tiene que cumplir `\bin\s+carrito`: Preguntá antes con in.

Explicación: Primero se pregunta con `in`, así no hay error si la persona escribe algo que no está. Después `del` borra el par.

Pista: Un if con in y adentro un del.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Este código muestra `3`.**

```python
d = {"x": 10, "y": 20, "z": 30}
cuenta = 0
for k in d:
    cuenta += 1
print(cuenta)
```

Respuesta: **Verdadero**

Explicación: El `for` da una vuelta por cada clave, y hay 3. El contador termina en 3.

Pista: ¿Cuántas claves tiene el diccionario?

*Alternativo, escribir código*

**2. Mostrá el promedio de las temperaturas de `temperaturas`.**

Ya escrito al empezar:

```python
temperaturas = {"lunes": 20, "martes": 24, "miércoles": 19}
```

Una solución:

```python
temperaturas = {"lunes": 20, "martes": 24, "miércoles": 19}
print(sum(temperaturas.values()) / len(temperaturas))
```

Tiene que mostrar:

```
21.0
```

Tiene que cumplir `\.values\s*\(|\bfor\b`: Recorré los valores con values() o con un for.

Explicación: La suma de los valores es 63 y hay 3 días: el promedio es 21.0. `len` de un diccionario cuenta sus pares.

Pista: Sumá los valores y dividí por la cantidad.

*Alternativo, elegir*

**3. ¿Qué muestra este código?**

```python
precios = {"pan": 450, "queso": 3800}
for k, v in precios.items():
    if v > 1000:
        print(k)
```

- **[correcta]** `queso`
- `pan`
- `3800`
- `pan`, `queso`

Explicación: Solo el queso cuesta más de 1000, y se muestra la clave, `k`, no el valor.

Pista: ¿Qué se muestra, la clave o el valor?

*Alternativo, escribir código*

**4. Mostrá cada alumno con su nota y, al lado, `aprobado` si la nota es 6 o más, o `desaprobado` si no.**

Ya escrito al empezar:

```python
notas = {"Ana": 9, "Leo": 4}
```

Una solución:

```python
notas = {"Ana": 9, "Leo": 4}
for nombre, nota in notas.items():
    if nota >= 6:
        print(nombre, nota, "aprobado")
    else:
        print(nombre, nota, "desaprobado")
```

Tiene que mostrar:

```
Ana 9 aprobado
Leo 4 desaprobado
```

Tiene que cumplir `\.items\s*\(`: Recorré con items().

Explicación: Con `items()` se tienen el nombre y la nota en cada vuelta, y el `if` elige qué palabra mostrar.

Pista: Un for con items() y un if con else adentro.

*Alternativo, elegir*

**5. ¿Qué muestra este código?**

```python
conteo = {}
for n in [1, 2, 1, 1]:
    conteo[n] = conteo.get(n, 0) + 1
print(conteo)
```

- **[correcta]** `{1: 3, 2: 1}`
- `{1: 1, 2: 1}`
- `{3: 1, 1: 2}`
- `[3, 1]`

Explicación: El 1 aparece tres veces y el 2 una. Cada vez que aparece un número, `get` da lo que llevaba y se le suma 1.

Pista: Contá cuántas veces está cada número.

*Alternativo, escribir código*

**6. Contá cuántas veces salió cada número en `tiradas` y mostrá el diccionario.**

Ya escrito al empezar:

```python
tiradas = [3, 6, 3, 1, 6, 3]
```

Una solución:

```python
tiradas = [3, 6, 3, 1, 6, 3]
conteo = {}
for t in tiradas:
    conteo[t] = conteo.get(t, 0) + 1
print(conteo)
```

Tiene que mostrar:

```
{3: 3, 6: 2, 1: 1}
```

Tiene que cumplir `\bfor\b`: Recorré las tiradas con un for.

Explicación: Cada número es una clave y su valor cuenta las veces que salió: el 3 tres veces, el 6 dos y el 1 una.

Pista: Un diccionario vacío y un for que cuente con get.

*Alternativo, completar*

**7. Completá para borrar la clave `"Leo"`.**

```python
edades = {"Ana": 30, "Leo": 25}
___ edades["Leo"]
print(edades)
```

Piezas correctas, en orden: `del`. De más: `remove`, `pop`, `not`.

Explicación: `del` borra el par que tiene esa clave. Las listas usan `remove`, pero los diccionarios no lo tienen.

Pista: Es una palabra de tres letras.

*Alternativo, escribir código*

**8. Sacá a `"Leo"` de `agenda` con `pop` y mostrá el teléfono que tenía.**

Ya escrito al empezar:

```python
agenda = {"Ana": "381-1111", "Leo": "381-2222"}
```

Una solución:

```python
agenda = {"Ana": "381-1111", "Leo": "381-2222"}
print(agenda.pop("Leo"))
```

Tiene que mostrar:

```
381-2222
```

Pruebas:

```python
assert "Leo" not in agenda, "Leo tiene que salir de la agenda"
```

Tiene que cumplir `\.pop\s*\(`: Usá pop().

Explicación: `pop` saca el par del diccionario y devuelve el valor, así que se puede mostrar en la misma línea.

Pista: pop devuelve el valor que saca.

### py2-12 · Tuplas y conjuntos

Usás tuplas para datos que van juntos y no cambian, y conjuntos para guardar cosas sin repetir.

#### Tarjeta: Tuplas

Una **tupla** es como una lista, pero entre paréntesis y **sin poder cambiarla**: no se le agregan, sacan ni cambian elementos.

Sirve para datos que van juntos y no deberían cambiar, como las coordenadas de un punto o una fecha. Se lee igual que una lista: con posiciones y con `len`.

```python
punto = (3, 7)
print(punto[0])
print(len(punto))
```

*Ejercicio, elegir*

**1. ¿Qué pasa al ejecutar este código?**

```python
t = (1, 2, 3)
t[0] = 10
print(t)
```

- **[correcta]** Da un error
- Muestra `(10, 2, 3)`
- Muestra `(1, 2, 3)`
- Muestra `[10, 2, 3]`

Explicación: Las tuplas no se pueden cambiar. Asignar a una posición da un error.

Pista: ¿Se puede cambiar una tupla?

*Ejercicio, unir con flechas*

**2. Uní cada colección con su tipo.**

- `[1, 2]` con list
- `(1, 2)` con tuple
- `{"a": 1}` con dict
- `"12"` con str

Explicación: Corchetes para las listas, paréntesis para las tuplas y llaves con pares para los diccionarios. Entre comillas, siempre es texto.

Pista: Fijate en los signos que encierran cada valor.

#### Tarjeta: Desarmar en variables

Una tupla se puede **desarmar**: se ponen tantas variables como elementos, separadas por comas, y cada una recibe uno.

Con eso se intercambian dos variables en una línea, y una función puede devolver varios valores a la vez.

```python
fecha = (28, 12, 2026)
dia, mes, año = fecha
print(dia, mes, año)
a, b = 1, 2
a, b = b, a
print(a, b)
```

*Ejercicio, escribir código*

**3. Escribí `min_max(numeros)`, que devuelva el menor y el mayor de la lista, en ese orden.**

Ya escrito al empezar:

```python
def min_max(numeros):
    pass
```

Una solución:

```python
def min_max(numeros):
    return min(numeros), max(numeros)
```

Pruebas:

```python
assert min_max([4, 1, 9]) == (1, 9), "min_max([4, 1, 9]) tendría que dar (1, 9)"
assert min_max([5]) == (5, 5), "min_max([5]) tendría que dar (5, 5)"
```

Explicación: Al devolver dos valores separados por una coma, la función devuelve una tupla, que después se puede desarmar.

Pista: return con dos valores separados por una coma.

*Ejercicio, elegir*

**4. ¿Qué muestra este código?**

```python
x, y = 5, 8
x, y = y, x
print(x, y)
```

- **[correcta]** `8 5`
- `5 8`
- `8 8`
- `5 5`

Explicación: La segunda línea intercambia los valores: `x` recibe el 8 de `y`, e `y` el 5 de `x`, al mismo tiempo.

Pista: Los dos valores se asignan a la vez.

#### Tarjeta: Conjuntos

Un **conjunto** guarda elementos **sin repetir** y sin un orden fijo. Se escribe entre llaves, sin claves: `{"Ana", "Leo"}`. Con `add` se agrega uno; si ya estaba, no pasa nada.

Un conjunto vacío se crea con `set()`, porque `{}` es un diccionario vacío.

```python
vistos = {"Ana", "Leo"}
vistos.add("Sol")
vistos.add("Ana")
print(len(vistos))
print("Leo" in vistos)
```

*Ejercicio, verdadero o falso*

**5. Este código muestra `4`.**

```python
s = {1, 2, 2, 3, 3, 3}
print(len(s))
```

Respuesta: **Falso**

Explicación: Un conjunto guarda cada elemento una sola vez. Quedan el 1, el 2 y el 3: son 3.

Pista: ¿Cuántos números distintos hay?

*Ejercicio, escribir código*

**6. Recorré `asistencias` y agregá cada nombre al conjunto `personas`. Después mostrá cuántas personas distintas vinieron.**

Ya escrito al empezar:

```python
asistencias = ["Ana", "Leo", "Ana", "Sol", "Leo", "Ana"]
personas = set()
```

Una solución:

```python
asistencias = ["Ana", "Leo", "Ana", "Sol", "Leo", "Ana"]
personas = set()
for nombre in asistencias:
    personas.add(nombre)
print(len(personas))
```

Tiene que mostrar:

```
3
```

Pruebas:

```python
assert personas == {"Ana", "Leo", "Sol"}, "personas tiene que tener a Ana, Leo y Sol"
```

Tiene que cumplir `\.add\s*\(`: Agregá cada nombre con add().

Explicación: Al agregar al conjunto, los nombres repetidos no se suman otra vez. Quedan Ana, Leo y Sol: 3 personas.

Pista: Un for con add y al final len.

#### Tarjeta: Quitar repetidos

Para quitar los repetidos de una lista, se la convierte en conjunto con `set(lista)`. Como el conjunto no tiene orden, si lo necesitás ordenado se usa `sorted`, que devuelve una lista.

También se comparan conjuntos: `a & b` da lo que está en los dos, y `a | b`, lo que está en alguno.

```python
numeros = [3, 1, 3, 2, 1]
sin_repetir = set(numeros)
print(len(sin_repetir))
print(sorted(sin_repetir))
```

*Ejercicio, completar*

**7. Completá para mostrar la lista ordenada y sin repetidos.**

```python
x = ["b", "a", "b", "c"]
print(___(___(x)))
```

Piezas correctas, en orden: `sorted`, `set`. De más: `tuple`, `sort`, `len`.

Explicación: Primero `set` quita los repetidos y después `sorted` devuelve una lista ordenada.

Pista: La función de adentro se ejecuta primero.

*Ejercicio, escribir código*

**8. Escribí `sin_repetidos(lista)`, que devuelva una lista ordenada con los elementos de `lista`, sin repetir.**

Ya escrito al empezar:

```python
def sin_repetidos(lista):
    pass
```

Una solución:

```python
def sin_repetidos(lista):
    return sorted(set(lista))
```

Pruebas:

```python
assert sin_repetidos([3, 1, 3]) == [1, 3], "sin_repetidos([3, 1, 3]) tendría que dar [1, 3]"
assert sin_repetidos([]) == [], "una lista vacía da una lista vacía"
```

Explicación: `set` quita los repetidos y `sorted` arma una lista ordenada con lo que queda.

Pista: Combiná set y sorted.

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Qué muestra este código?**

```python
colores = ("rojo", "verde", "azul")
print(colores[-1], len(colores))
```

- **[correcta]** `azul 3`
- `rojo 3`
- `azul 2`
- Da un error

Explicación: Las tuplas se leen igual que las listas: -1 es el último elemento y `len` cuenta 3.

Pista: El -1 es el último.

*Alternativo, escribir código*

**2. Creá una tupla `meses` con `"ene"`, `"feb"` y `"mar"`, y mostrá el segundo.**

Una solución:

```python
meses = ("ene", "feb", "mar")
print(meses[1])
```

Tiene que mostrar:

```
feb
```

Pruebas:

```python
assert meses == ("ene", "feb", "mar"), "meses tiene que ser una tupla con los tres meses"
```

Explicación: La tupla va entre paréntesis. El segundo elemento está en la posición 1.

Pista: Paréntesis para crearla y corchetes para leerla.

*Alternativo, completar*

**3. Completá para desarmar la tupla en dos variables.**

```python
persona = ("Ana", 30)
___ = persona
print(nombre, "tiene", edad)
```

Piezas correctas, en orden: `nombre, edad`. De más: `nombre edad`, `(nombre)`, `edad, nombre`.

Explicación: Se ponen las variables separadas por una coma, en el mismo orden que los datos de la tupla.

Pista: El orden importa: primero el nombre.

*Alternativo, escribir código*

**4. Escribí `dividir(a, b)`, que devuelva dos valores: el cociente entero y el resto.**

Ya escrito al empezar:

```python
def dividir(a, b):
    pass
```

Una solución:

```python
def dividir(a, b):
    return a // b, a % b
```

Pruebas:

```python
assert dividir(17, 5) == (3, 2), "dividir(17, 5) tendría que dar (3, 2)"
c, r = dividir(9, 3)
assert (c, r) == (3, 0), "dividir(9, 3) tendría que dar (3, 0)"
```

Explicación: `//` da el cociente entero y `%` el resto. Separados por una coma, la función devuelve los dos juntos.

Pista: Usá // y %.

*Alternativo, elegir*

**5. ¿Qué se crea con `x = {}`?**

- **[correcta]** Un diccionario vacío
- Un conjunto vacío
- Una lista vacía
- Una tupla vacía

Explicación: Las llaves vacías crean un diccionario. Para un conjunto vacío hay que escribir `set()`.

Pista: Los diccionarios llegaron antes que los conjuntos.

*Alternativo, escribir código*

**6. Agregá `"mate"` al conjunto `gustos` y después mostrá si `"café"` está en el conjunto.**

Ya escrito al empezar:

```python
gustos = {"té", "café"}
```

Una solución:

```python
gustos = {"té", "café"}
gustos.add("mate")
print("café" in gustos)
```

Tiene que mostrar:

```
True
```

Pruebas:

```python
assert gustos == {"té", "café", "mate"}, "gustos tiene que tener té, café y mate"
```

Tiene que cumplir `\.add\s*\(`: Usá add().

Explicación: `add` suma un elemento al conjunto, e `in` pregunta si está: `café` está, así que da `True`.

Pista: Primero add y después un print con in.

*Alternativo, elegir*

**7. ¿Qué muestra este código?**

```python
print(len(set("banana")))
```

- **[correcta]** `3`
- `6`
- `2`
- `1`

Explicación: `set` arma un conjunto con las letras de `banana` sin repetir: `b`, `a` y `n`.

Pista: ¿Cuántas letras distintas tiene banana?

*Alternativo, escribir código*

**8. Mostrá ordenados los gustos que tienen en común `ana` y `leo`, usando conjuntos.**

Ya escrito al empezar:

```python
ana = {"chocolate", "dulce de leche", "limón"}
leo = {"limón", "frutilla", "chocolate"}
```

Una solución:

```python
ana = {"chocolate", "dulce de leche", "limón"}
leo = {"limón", "frutilla", "chocolate"}
print(sorted(ana & leo))
```

Tiene que mostrar:

```
['chocolate', 'limón']
```

Tiene que cumplir `&|\.intersection\s*\(`: Usá & para quedarte con lo que está en los dos.

Explicación: `&` da los elementos que están en los dos conjuntos, y `sorted` los devuelve en una lista ordenada.

Pista: Usá & entre los dos conjuntos.
