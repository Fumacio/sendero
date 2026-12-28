# Python desde cero · Experto

Copia para revisar las 12 lecciones. Cada lección tiene 4 tarjetas y 8 ejercicios; los 8 ejercicios alternativos aparecen cuando la lección se repite.

## Unidad: Escribir mejor

### py4-01 · Comprensiones

Armás listas y diccionarios en una sola línea, y aprendés cuándo conviene más un for común.

#### Tarjeta: Listas por comprensión

Una **comprensión** arma una lista nueva en una sola línea: `[expresión for x in lista]`. Hace lo mismo que un `for` con `append`, pero más corto.

Se lee casi como en castellano: "el cuadrado de n, para cada n del rango".

```python
nombres = ["ana", "leo", "sol"]
mayus = [n.upper() for n in nombres]
print(mayus)

cuadrados = [n * n for n in range(1, 6)]
print(cuadrados)
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
print([x + 1 for x in [1, 2, 3]])
```

- **[correcta]** `[2, 3, 4]`
- `[1, 2, 3]`
- `9`
- `[2, 4, 6]`

Explicación: La comprensión le suma 1 a cada elemento y arma una lista nueva con los resultados.

Pista: Sumale 1 a cada número.

*Ejercicio, escribir código*

**2. Usá una comprensión para crear `largos`, con el largo de cada palabra de `palabras`, y mostrala.**

Ya escrito al empezar:

```python
palabras = ["sol", "montaña", "río"]
```

Una solución:

```python
palabras = ["sol", "montaña", "río"]
largos = [len(p) for p in palabras]
print(largos)
```

Tiene que mostrar:

```
[3, 7, 3]
```

Pruebas:

```python
assert largos == [3, 7, 3], "largos tendría que ser [3, 7, 3]"
```

Tiene que cumplir `\[[^\]]*\bfor\b`: Usá una comprensión: [... for ... in ...].

Explicación: La expresión de la comprensión es `len(p)`, así que la lista nueva tiene el largo de cada palabra.

Pista: Usá [len(p) for p in palabras].

#### Tarjeta: Comprensiones con if

Al final de la comprensión se puede agregar un `if` para **filtrar**: solo entran los elementos que cumplen la condición.

`[x for x in lista if condición]` se lee: "cada x de la lista, si cumple la condición".

```python
notas = [9, 4, 7, 2, 10]
aprobadas = [n for n in notas if n >= 6]
print(aprobadas)

pares = [n for n in range(10) if n % 2 == 0]
print(pares)
```

*Ejercicio, completar*

**3. Completá para quedarte con los precios menores a 1000.**

```python
precios = [450, 1200, 800, 3000]
baratos = [p for p in precios ___ p < 1000]
print(baratos)
```

Piezas correctas, en orden: `if`. De más: `for`, `and`, `else`.

Explicación: El `if` al final de la comprensión deja pasar solo los precios que cumplen la condición.

Pista: ¿Qué palabra filtra?

*Ejercicio, escribir código*

**4. Con una comprensión, armá `largas` con las palabras de `palabras` que tienen más de 4 letras, y mostrala.**

Ya escrito al empezar:

```python
palabras = ["pan", "yerba", "té", "galletitas", "mate"]
```

Una solución:

```python
palabras = ["pan", "yerba", "té", "galletitas", "mate"]
largas = [p for p in palabras if len(p) > 4]
print(largas)
```

Tiene que mostrar:

```
['yerba', 'galletitas']
```

Tiene que cumplir `\[[^\]]*\bfor\b[^\]]*\bif\b`: Usá una comprensión con if.

Explicación: El `if len(p) > 4` deja pasar solo las palabras largas. Las demás no entran en la lista nueva.

Pista: Agregá un if al final de la comprensión.

#### Tarjeta: Diccionarios por comprensión

Con llaves se arma un **diccionario** por comprensión: `{clave: valor for x in lista}`.

Sirve para armar tablas rápido, como el largo de cada nombre o los precios con descuento. Con `.items()` se recorre otro diccionario.

```python
nombres = ["Ana", "Leo", "Valentina"]
largos = {n: len(n) for n in nombres}
print(largos)

precios = {"pan": 450, "leche": 1200}
mitad = {k: v // 2 for k, v in precios.items()}
print(mitad)
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
cuadrados = {n: n * n for n in range(1, 4)}
print(cuadrados[3])
```

- **[correcta]** `9`
- `3`
- `{3: 9}`
- Da un error

Explicación: El diccionario tiene cada número del 1 al 3 con su cuadrado. La clave 3 tiene el valor 9.

Pista: ¿Qué valor guarda la clave 3?

*Ejercicio, escribir código*

**6. Armá con una comprensión el diccionario `stock_bajo`, con los productos de `stock` que tienen menos de 5 unidades, y mostralo.**

Ya escrito al empezar:

```python
stock = {"yerba": 12, "azúcar": 3, "café": 0, "té": 8}
```

Una solución:

```python
stock = {"yerba": 12, "azúcar": 3, "café": 0, "té": 8}
stock_bajo = {k: v for k, v in stock.items() if v < 5}
print(stock_bajo)
```

Tiene que mostrar:

```
{'azúcar': 3, 'café': 0}
```

Tiene que cumplir `\{[^}]*\bfor\b`: Usá un diccionario por comprensión.

Explicación: Se recorre `stock.items()`, que da cada producto con su cantidad, y el `if` deja pasar solo los que tienen menos de 5.

Pista: Usá {k: v for k, v in stock.items() if ...}.

#### Tarjeta: Cuándo conviene un for común

Las comprensiones son buenas para armar una lista o un diccionario a partir de otro. Si hay que **mostrar** cosas, usar varios `if` o hacer varios pasos por vuelta, un `for` común se lee mejor.

Una regla práctica: si no entra cómoda en una línea, conviene el `for`.

```python
gastos = [45000, 30000, 12000]

altos = [g for g in gastos if g > 20000]
print(altos)

total = 0
for g in gastos:
    total += g
    print("Llevás", total)
```

*Ejercicio, elegir*

**7. ¿En cuál de estos casos conviene un `for` común en lugar de una comprensión?**

- **[correcta]** Para mostrar cada gasto con `print` e ir sumando el total
- Para armar la lista de los precios con IVA
- Para quedarse con los números pares de una lista
- Para pasar una lista de nombres a mayúsculas

Explicación: Mostrar y acumular son dos pasos por vuelta, y no arman una lista nueva. Los otros tres casos arman una lista a partir de otra: ahí la comprensión queda justa.

Pista: ¿Cuál de los casos no arma una lista nueva?

*Ejercicio, verdadero o falso*

**8. Este código muestra `[1, 2, 3]`.**

```python
resultado = [print(n) for n in [1, 2, 3]]
print(resultado)
```

Respuesta: **Falso**

Explicación: Muestra 1, 2 y 3, cada uno en su línea, y después `[None, None, None]`, porque `print` no devuelve nada. Para mostrar cosas conviene un `for` común.

Pista: ¿Qué devuelve print?

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá la comprensión para armar la lista de los triples.**

```python
triples = [n * 3 ___ n ___ range(1, 5)]
print(triples)
```

Piezas correctas, en orden: `for`, `in`. De más: `if`, `of`, `while`.

Explicación: La forma es `[expresión for variable in secuencia]`: primero `for` y después `in`.

Pista: Es la misma forma que un for común, adentro de corchetes.

*Alternativo, escribir código*

**2. Usá una comprensión para armar `fahrenheit`, con cada temperatura de `celsius` multiplicada por 9, dividida por 5 y con 32 sumado. Mostrala.**

Ya escrito al empezar:

```python
celsius = [0, 10, 25, 100]
```

Una solución:

```python
celsius = [0, 10, 25, 100]
fahrenheit = [c * 9 / 5 + 32 for c in celsius]
print(fahrenheit)
```

Tiene que mostrar:

```
[32.0, 50.0, 77.0, 212.0]
```

Tiene que cumplir `\[[^\]]*\bfor\b`: Usá una comprensión: [... for ... in ...].

Explicación: La expresión `c * 9 / 5 + 32` se aplica a cada temperatura. Como hay una división, los resultados quedan con decimales.

Pista: Usá `[c * 9 / 5 + 32 for c in celsius]`.

*Alternativo, elegir*

**3. ¿Qué muestra este código?**

```python
print([n for n in range(1, 11) if n % 3 == 0])
```

- **[correcta]** `[3, 6, 9]`
- `[1, 2, 3]`
- `[0, 3, 6, 9]`
- `[3, 6, 9, 12]`

Explicación: El rango va del 1 al 10, y el `if` deja pasar los múltiplos de 3: 3, 6 y 9.

Pista: ¿Qué números del 1 al 10 son múltiplos de 3?

*Alternativo, escribir código*

**4. Con una comprensión, armá `positivos` con los montos mayores que cero de `movimientos`, y mostrá su suma.**

Ya escrito al empezar:

```python
movimientos = [1500, -300, 2000, -800, 450]
```

Una solución:

```python
movimientos = [1500, -300, 2000, -800, 450]
positivos = [m for m in movimientos if m > 0]
print(sum(positivos))
```

Tiene que mostrar:

```
3950
```

Pruebas:

```python
assert positivos == [1500, 2000, 450], "positivos tendría que tener solo los montos mayores que cero"
```

Tiene que cumplir `\[[^\]]*\bfor\b[^\]]*\bif\b`: Usá una comprensión con if.

Explicación: La comprensión deja solo los ingresos: 1500, 2000 y 450. Después `sum` los suma.

Pista: Filtrá con if m > 0 y usá sum.

*Alternativo, elegir*

**5. ¿Qué muestra este código?**

```python
precios = {"pan": 450, "leche": 1200}
mas_caros = {k: v + 100 for k, v in precios.items()}
print(mas_caros["pan"])
```

- **[correcta]** `550`
- `450`
- `100`
- `{'pan': 550}`

Explicación: La comprensión arma un diccionario nuevo con cada precio más 100. El pan pasa de 450 a 550.

Pista: ¿Cuánto vale el pan en el diccionario nuevo?

*Alternativo, escribir código*

**6. Armá con una comprensión el diccionario `iniciales`, con cada nombre de `nombres` como clave y su primera letra como valor. Mostralo.**

Ya escrito al empezar:

```python
nombres = ["Ana", "Leo", "Sol"]
```

Una solución:

```python
nombres = ["Ana", "Leo", "Sol"]
iniciales = {n: n[0] for n in nombres}
print(iniciales)
```

Tiene que mostrar:

```
{'Ana': 'A', 'Leo': 'L', 'Sol': 'S'}
```

Tiene que cumplir `\{[^}]*\bfor\b`: Usá un diccionario por comprensión.

Explicación: Cada nombre es la clave, y `n[0]`, su primera letra, es el valor.

Pista: Usá {n: n[0] for n in nombres}.

*Alternativo, verdadero o falso*

**7. Una comprensión siempre se lee mejor que un `for` común.**

Respuesta: **Falso**

Explicación: Para armar una lista a partir de otra, sí. Pero si hay que mostrar cosas, usar varios `if` o hacer varios pasos por vuelta, un `for` común es más claro.

Pista: ¿Qué decía la regla práctica?

*Alternativo, elegir*

**8. ¿Qué muestra este código?**

```python
numeros = []
[numeros.append(n) for n in [1, 2, 3]]
print(len(numeros))
```

- **[correcta]** `3`
- `[1, 2, 3]`
- `6`
- `None`

Explicación: La comprensión llama a `append` tres veces, así que `numeros` termina con tres elementos. Funciona, pero es un mal uso: para eso va un `for` común.

Pista: ¿Cuántas veces se llama a append?

### py4-02 · Funciones como valores

Usás funciones como datos: las pasás a otras funciones, las escribís cortas con lambda y elegís cómo ordenar con key.

#### Tarjeta: Pasar una función

En Python, una función es un valor más: se puede guardar en una variable o **pasar a otra función**. Sin paréntesis, `doble` es la función; con paréntesis, `doble(3)` es su resultado.

Así se escriben funciones que sirven para muchos casos: `aplicar` recibe qué hacer con cada número.

```python
def doble(n):
    return n * 2

def aplicar(funcion, numeros):
    return [funcion(n) for n in numeros]

print(aplicar(doble, [1, 2, 3]))
print(aplicar(abs, [-4, 5, -6]))
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
def saludar():
    return "hola"

f = saludar
print(f())
```

- **[correcta]** `hola`
- `f`
- `saludar`
- Da un error

Explicación: `f = saludar` guarda la función en otra variable, sin llamarla. Después, `f()` la llama y devuelve `hola`.

Pista: ¿Qué guarda f?

*Ejercicio, escribir código*

**2. Escribí `aplicar_dos_veces(funcion, x)`, que le aplique la función a `x` y después otra vez al resultado.**

Ya escrito al empezar:

```python
def aplicar_dos_veces(funcion, x):
    pass
```

Una solución:

```python
def aplicar_dos_veces(funcion, x):
    return funcion(funcion(x))
```

Pruebas:

```python
def sumar3(n):
    return n + 3

assert aplicar_dos_veces(sumar3, 10) == 16, "con sumar3 y 10 tendría que dar 16"
assert aplicar_dos_veces(str.upper, "hola") == "HOLA", "con str.upper tendría que dar HOLA"
```

Explicación: La función que llega como parámetro se llama igual que cualquier otra: primero con `x` y después con lo que devolvió.

Pista: Devolvé funcion(funcion(x)).

#### Tarjeta: Funciones cortas con lambda

`lambda` crea una función **chica y sin nombre**, en una sola línea: `lambda n: n * 2` recibe `n` y devuelve el doble. Es lo mismo que un `def` con un `return`.

Se usa cuando la función es corta y se necesita una sola vez, como dato para otra función.

```python
doble = lambda n: n * 2
print(doble(5))

precio_final = lambda precio, desc: precio - precio * desc // 100
print(precio_final(2000, 15))
```

*Ejercicio, completar*

**3. Completá para que `triple` devuelva el triple del número.**

```python
triple = ___ n ___ n * 3
print(triple(4))
```

Piezas correctas, en orden: `lambda`, `:`. De más: `def`, `return`, `=`.

Explicación: La forma es `lambda parámetros: resultado`. No lleva `return`: devuelve lo que está después de los dos puntos.

Pista: Empieza con la palabra lambda.

*Ejercicio, elegir*

**4. ¿Qué muestra este código?**

```python
calcular = lambda a, b: a * b + 1
print(calcular(3, 4))
```

- **[correcta]** `13`
- `12`
- `15`
- `7`

Explicación: La lambda recibe 3 y 4 y devuelve `a * b + 1`: 12 más 1.

Pista: Primero la multiplicación, después la suma.

#### Tarjeta: Ordenar y buscar con key

`sorted`, `max` y `min` aceptan `key`: una función que dice **qué mirar** de cada elemento. `sorted(palabras, key=len)` ordena por largo, no por orden alfabético.

Con una `lambda` se elige cualquier criterio, como el segundo valor de cada tupla.

```python
palabras = ["mate", "té", "café"]
print(sorted(palabras, key=len))

productos = [("yerba", 2300), ("pan", 450), ("queso", 3800)]
print(max(productos, key=lambda p: p[1]))
print(sorted(productos, key=lambda p: p[1]))
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
nombres = ["Valentina", "Leo", "Ana"]
print(min(nombres, key=len))
```

- **[correcta]** `Leo`
- `Ana`
- `Valentina`
- `3`

Explicación: Con `key=len`, `min` busca el nombre más corto. `Leo` y `Ana` tienen 3 letras, y en un empate gana el primero de la lista.

Pista: Mirá el largo de cada nombre y el orden de la lista.

*Ejercicio, escribir código*

**6. Mostrá el alumno con la nota más alta de `alumnos`, usando `max` con `key`.**

Ya escrito al empezar:

```python
alumnos = [("Ana", 9), ("Leo", 6), ("Sol", 10), ("Juan", 7)]
```

Una solución:

```python
alumnos = [("Ana", 9), ("Leo", 6), ("Sol", 10), ("Juan", 7)]
print(max(alumnos, key=lambda a: a[1]))
```

Tiene que mostrar:

```
('Sol', 10)
```

Tiene que cumplir `max\s*\(.*key\s*=`: Usá max con key.

Explicación: Sin `key`, `max` compararía los nombres. Con `key=lambda a: a[1]` compara las notas y devuelve la tupla entera.

Pista: La nota está en la posición 1 de cada tupla.

#### Tarjeta: map y filter

`map(funcion, lista)` le aplica la función a cada elemento, y `filter(funcion, lista)` se queda con los que dan `True`. Devuelven un objeto que se recorre, así que se pasan a `list` para verlos.

Hacen lo mismo que las comprensiones. En Python se suelen preferir las comprensiones, pero vas a ver `map` y `filter` en código de otros.

```python
numeros = [1, 2, 3, 4, 5, 6]
print(list(map(lambda n: n * 10, numeros)))
print(list(filter(lambda n: n % 2 == 0, numeros)))
print(list(map(str, numeros)))
```

*Ejercicio, unir con flechas*

**7. Uní cada expresión con lo que da.**

- `list(map(abs, [-1, -2]))` con [1, 2]
- `list(filter(lambda n: n > 1, [1, 2, 3]))` con [2, 3]
- `list(map(len, ["ab", "c"]))` con [2, 1]
- `list(filter(lambda n: n < 0, [1, -2, 3]))` con [-2]

Explicación: `map` transforma cada elemento y `filter` deja los que cumplen la condición. Las dos devuelven algo que `list` convierte en lista.

Pista: map cambia todos; filter elige algunos.

*Ejercicio, escribir código*

**8. Usá `filter` con una `lambda` para quedarte con los gastos de más de 10000 de `gastos`, y mostrá la lista.**

Ya escrito al empezar:

```python
gastos = [4500, 12000, 800, 30000, 9999]
```

Una solución:

```python
gastos = [4500, 12000, 800, 30000, 9999]
print(list(filter(lambda g: g > 10000, gastos)))
```

Tiene que mostrar:

```
[12000, 30000]
```

Tiene que cumplir `filter\s*\(`: Usá filter().

Tiene que cumplir `lambda`: Usá una lambda.

Explicación: `filter` llama a la lambda con cada gasto y deja los que dan `True`. `list` convierte el resultado para mostrarlo.

Pista: Usá list(filter(lambda g: ..., gastos)).

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. En `aplicar(doble, [1, 2])`, `doble` va sin paréntesis porque se pasa la función, no su resultado.**

Respuesta: **Verdadero**

Explicación: Sin paréntesis se pasa la función, y `aplicar` la llama cuando la necesita. Con `doble()` se la llamaría antes de tiempo y sin el número.

Pista: ¿Qué es doble sin paréntesis?

*Alternativo, escribir código*

**2. Escribí `contar_si(condicion, lista)`, que devuelva cuántos elementos de la lista hacen que `condicion` dé `True`.**

Ya escrito al empezar:

```python
def contar_si(condicion, lista):
    pass
```

Una solución:

```python
def contar_si(condicion, lista):
    n = 0
    for x in lista:
        if condicion(x):
            n += 1
    return n
```

Pruebas:

```python
def es_par(n):
    return n % 2 == 0

assert contar_si(es_par, [1, 2, 3, 4]) == 2, "en [1, 2, 3, 4] hay 2 pares"
assert contar_si(str.isupper, ["A", "b", "C"]) == 2, "hay 2 letras mayúsculas"
assert contar_si(es_par, []) == 0, "en una lista vacía no hay ninguno"
```

Explicación: La función que llega como `condicion` se llama con cada elemento, y se cuentan los que dan `True`.

Pista: Un contador, un for y un if con condicion(x).

*Alternativo, elegir*

**3. ¿Cuál de estas funciones hace lo mismo que `lambda x: x + 1`?**

- **[correcta]** `def f(x): return x + 1`
- `def f(x): x + 1`
- `def f(): return x + 1`
- `def f(x): print(x + 1)`

Explicación: La lambda devuelve `x + 1`. Sin `return`, la función devuelve `None`, y con `print` muestra el número pero tampoco lo devuelve.

Pista: ¿Cuál devuelve el resultado?

*Alternativo, escribir código*

**4. Guardá en `con_iva` una `lambda` que reciba un precio y devuelva el precio por 1.21, redondeado con `round`.**

Una solución:

```python
con_iva = lambda precio: round(precio * 1.21)
```

Pruebas:

```python
assert con_iva(2000) == 2420, "con 2000 tendría que dar 2420"
assert con_iva(500) == 605, "con 500 tendría que dar 605"
```

Tiene que cumplir `lambda`: Usá una lambda.

Explicación: La lambda recibe el precio y devuelve la cuenta redondeada: 2000 pasa a 2420.

Pista: Usá con_iva = lambda precio: round(...).

*Alternativo, elegir*

**5. ¿Qué muestra este código?**

```python
ciudades = ["Salta", "Córdoba", "Jujuy", "Mendoza"]
print(sorted(ciudades, key=len)[0])
```

- **[correcta]** `Salta`
- `Jujuy`
- `Córdoba`
- `5`

Explicación: Ordenadas por largo, primero van las de 5 letras, Salta y Jujuy, en el orden en que estaban. La primera es Salta.

Pista: Cuando dos tienen el mismo largo, mantienen su orden.

*Alternativo, escribir código*

**6. Ordená `ciudades` por cantidad de habitantes, de menor a mayor, con `sorted` y `key`, y mostrá la lista.**

Ya escrito al empezar:

```python
ciudades = [("Córdoba", 1500000), ("Salta", 620000), ("Rosario", 1300000)]
```

Una solución:

```python
ciudades = [("Córdoba", 1500000), ("Salta", 620000), ("Rosario", 1300000)]
print(sorted(ciudades, key=lambda c: c[1]))
```

Tiene que mostrar:

```
[('Salta', 620000), ('Rosario', 1300000), ('Córdoba', 1500000)]
```

Tiene que cumplir `key\s*=`: Usá sorted con key.

Explicación: La `key` devuelve la cantidad de habitantes de cada tupla, y `sorted` ordena por ese número.

Pista: Los habitantes están en la posición 1.

*Alternativo, completar*

**7. Completá para pasar todos los números a texto.**

```python
numeros = [7, 8, 9]
textos = list(___(str, numeros))
print(textos)
```

Piezas correctas, en orden: `map`. De más: `filter`, `list`, `sorted`.

Explicación: `map(str, numeros)` le aplica `str` a cada número. `filter` dejaría los números como estaban.

Pista: ¿Cuál transforma cada elemento?

*Alternativo, escribir código*

**8. Usá `map` para armar la lista de los nombres en mayúsculas y mostrala.**

Ya escrito al empezar:

```python
nombres = ["ana", "leo", "sol"]
```

Una solución:

```python
nombres = ["ana", "leo", "sol"]
print(list(map(str.upper, nombres)))
```

Tiene que mostrar:

```
['ANA', 'LEO', 'SOL']
```

Tiene que cumplir `map\s*\(`: Usá map().

Explicación: `str.upper` es la función que pasa un texto a mayúsculas, y `map` se la aplica a cada nombre.

Pista: Usá list(map(str.upper, nombres)).

### py4-03 · Herencia

Reutilizás clases: una clase hija hereda del padre, cambia lo que necesita y se reconoce con isinstance.

#### Tarjeta: Una clase hija

Una clase puede **heredar** de otra: se escribe la clase padre entre paréntesis, `class Perro(Animal):`. La hija recibe todos los atributos y métodos del padre, y puede sumar los suyos.

Así no se repite código: lo común va en el padre y lo particular, en cada hija.

```python
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def presentarse(self):
        return "Soy " + self.nombre

class Perro(Animal):
    def ladrar(self):
        return "Guau"

t = Perro("Toby")
print(t.presentarse())
print(t.ladrar())
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
class Vehiculo:
    def __init__(self, ruedas):
        self.ruedas = ruedas

    def describir(self):
        return f"Tengo {self.ruedas} ruedas"

class Moto(Vehiculo):
    pass

print(Moto(2).describir())
```

- **[correcta]** `Tengo 2 ruedas`
- `Tengo 4 ruedas`
- Da un error
- `Moto`

Explicación: `Moto` no tiene nada propio, pero hereda el `__init__` y el método `describir` de `Vehiculo`.

Pista: ¿De dónde sale el método describir?

*Ejercicio, escribir código*

**2. Creá la clase `Gato`, hija de `Animal`, con un método `maullar` que devuelva `"Miau"`.**

Ya escrito al empezar:

```python
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def presentarse(self):
        return "Soy " + self.nombre
```

Una solución:

```python
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def presentarse(self):
        return "Soy " + self.nombre

class Gato(Animal):
    def maullar(self):
        return "Miau"
```

Pruebas:

```python
g = Gato("Michi")
assert g.maullar() == "Miau", "maullar tendría que devolver Miau"
assert g.presentarse() == "Soy Michi", "Gato tendría que heredar presentarse de Animal"
```

Tiene que cumplir `class\s+Gato\s*\(\s*Animal\s*\)`: Escribí class Gato(Animal):

Explicación: Con `class Gato(Animal):` el gato hereda el nombre y `presentarse`, y suma su propio método.

Pista: Poné Animal entre paréntesis después de Gato.

#### Tarjeta: Llamar al padre con super()

Si la hija necesita datos propios, escribe su `__init__`. Para no repetir lo que ya hace el padre, se lo llama con `super().__init__(...)`, y después se agregan los atributos nuevos.

`super()` es el padre: sirve para usar cualquiera de sus métodos desde la hija.

```python
class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

class Alumno(Persona):
    def __init__(self, nombre, nota):
        super().__init__(nombre)
        self.nota = nota

a = Alumno("Ana", 9)
print(a.nombre, a.nota)
```

*Ejercicio, completar*

**3. Completá para que `Empleado` use el `__init__` de `Persona`.**

```python
class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

class Empleado(Persona):
    def __init__(self, nombre, sueldo):
        ___().__init__(nombre)
        self.sueldo = sueldo

e = Empleado("Leo", 900000)
print(e.nombre, e.sueldo)
```

Piezas correctas, en orden: `super`. De más: `self`, `Empleado`, `init`.

Explicación: `super()` da acceso al padre, y `super().__init__(nombre)` guarda el nombre como lo hace `Persona`.

Pista: ¿Con qué palabra se llega al padre?

*Ejercicio, elegir*

**4. ¿Qué pasa al ejecutar este código?**

```python
class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

class Alumno(Persona):
    def __init__(self, nombre, nota):
        self.nota = nota

a = Alumno("Ana", 9)
print(a.nombre)
```

- **[correcta]** Da un error
- Muestra `Ana`
- Muestra `9`
- Muestra `None`

Explicación: El `__init__` de `Alumno` reemplaza al de `Persona` y no lo llama con `super()`, así que el nombre nunca se guarda: pedir `a.nombre` da `AttributeError`.

Pista: ¿Quién guarda el nombre?

#### Tarjeta: Reemplazar un método

Si la hija define un método con el **mismo nombre** que uno del padre, se usa el de la hija. Así cada clase hace lo mismo a su manera.

Fijate que `hablar` está en el padre, pero llama a `self.sonido()`, que cambia según el animal.

```python
class Animal:
    def sonido(self):
        return "..."

    def hablar(self):
        return "Dice " + self.sonido()

class Vaca(Animal):
    def sonido(self):
        return "Muu"

class Pato(Animal):
    def sonido(self):
        return "Cuac"

for a in [Vaca(), Pato(), Animal()]:
    print(a.hablar())
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
class Cuenta:
    def comision(self):
        return 100

class CuentaPremium(Cuenta):
    def comision(self):
        return 0

print(Cuenta().comision() + CuentaPremium().comision())
```

- **[correcta]** `100`
- `0`
- `200`
- Da un error

Explicación: La cuenta común usa su comisión, 100, y la premium usa la suya, que la reemplaza: 0. La suma da 100.

Pista: ¿Qué comisión usa cada una?

*Ejercicio, escribir código*

**6. Reemplazá en `Cuadrado` el método `area`, para que devuelva el lado al cuadrado.**

Ya escrito al empezar:

```python
class Figura:
    def area(self):
        return 0

    def describir(self):
        return f"Área: {self.area()}"

class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado
```

Una solución:

```python
class Figura:
    def area(self):
        return 0

    def describir(self):
        return f"Área: {self.area()}"

class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado ** 2
```

Pruebas:

```python
assert Cuadrado(3).area() == 9, "un cuadrado de lado 3 tiene área 9"
assert Cuadrado(3).describir() == "Área: 9", "describir, que viene de Figura, tendría que usar el área nueva"
```

Explicación: El `area` de `Cuadrado` reemplaza al de `Figura`. Como `describir` llama a `self.area()`, también usa el nuevo.

Pista: Definí def area(self): adentro de Cuadrado.

#### Tarjeta: Preguntar el tipo con isinstance

`isinstance(objeto, Clase)` pregunta si el objeto es de esa clase **o de una hija**. Un `Perro` también es un `Animal`.

Sirve para tratar distinto a cada tipo de objeto, y también para revisar datos: `isinstance(x, int)` dice si `x` es un entero.

```python
class Animal:
    pass

class Perro(Animal):
    pass

t = Perro()
print(isinstance(t, Perro))
print(isinstance(t, Animal))
print(isinstance(Animal(), Perro))
print(isinstance(5, int), isinstance("5", int))
```

*Ejercicio, verdadero o falso*

**7. Este código muestra `True`.**

```python
class Empleado:
    pass

class Gerente(Empleado):
    pass

print(isinstance(Gerente(), Empleado))
```

Respuesta: **Verdadero**

Explicación: `Gerente` es hija de `Empleado`, así que un gerente también cuenta como empleado.

Pista: ¿De qué clase hereda Gerente?

*Ejercicio, escribir código*

**8. Escribí `sumar_enteros(lista)`, que sume solo los elementos que son enteros, usando `isinstance`.**

Ya escrito al empezar:

```python
def sumar_enteros(lista):
    pass
```

Una solución:

```python
def sumar_enteros(lista):
    total = 0
    for x in lista:
        if isinstance(x, int):
            total += x
    return total
```

Pruebas:

```python
assert sumar_enteros([1, "dos", 3, "cuatro"]) == 4, "los enteros de la lista suman 4"
assert sumar_enteros([]) == 0, "una lista vacía suma 0"
```

Tiene que cumplir `isinstance\s*\(`: Usá isinstance().

Explicación: El `if isinstance(x, int)` deja pasar solo los enteros. Los textos se saltean y no dan error al sumar.

Pista: Un acumulador, un for y un if con isinstance.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Una clase hija puede usar los métodos de su clase padre sin volver a escribirlos.**

Respuesta: **Verdadero**

Explicación: La hija hereda todo lo del padre: atributos y métodos. Solo escribe lo que cambia o lo que suma.

Pista: ¿Qué recibe la hija?

*Alternativo, escribir código*

**2. Creá la clase `Bicicleta`, hija de `Vehiculo`, con un método `tocar_timbre` que devuelva `"Rin rin"`.**

Ya escrito al empezar:

```python
class Vehiculo:
    def __init__(self, ruedas):
        self.ruedas = ruedas
```

Una solución:

```python
class Vehiculo:
    def __init__(self, ruedas):
        self.ruedas = ruedas

class Bicicleta(Vehiculo):
    def tocar_timbre(self):
        return "Rin rin"
```

Pruebas:

```python
b = Bicicleta(2)
assert b.ruedas == 2, "Bicicleta tendría que heredar el constructor de Vehiculo"
assert b.tocar_timbre() == "Rin rin", "tocar_timbre tendría que devolver Rin rin"
```

Tiene que cumplir `class\s+Bicicleta\s*\(\s*Vehiculo\s*\)`: Escribí class Bicicleta(Vehiculo):

Explicación: La bicicleta hereda el constructor de `Vehiculo`, así que guarda las ruedas sin escribir nada más.

Pista: Escribí class Bicicleta(Vehiculo): y el método adentro.

*Alternativo, elegir*

**3. ¿Para qué sirve `super().__init__(nombre)` en el `__init__` de una clase hija?**

- **[correcta]** Para que el padre guarde sus atributos sin repetir ese código
- Para crear un objeto nuevo del padre
- Para borrar los atributos del padre
- Para que la hija deje de heredar

Explicación: Llama al constructor del padre sobre el mismo objeto: el padre guarda lo suyo y la hija agrega lo propio.

Pista: ¿Qué hace el constructor del padre?

*Alternativo, escribir código*

**4. Completá el constructor de `Profesor` para que llame al de `Persona` con `super()` y guarde también `materia`.**

Ya escrito al empezar:

```python
class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

class Profesor(Persona):
    def __init__(self, nombre, materia):
        pass
```

Una solución:

```python
class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

class Profesor(Persona):
    def __init__(self, nombre, materia):
        super().__init__(nombre)
        self.materia = materia
```

Pruebas:

```python
p = Profesor("Sol", "Historia")
assert p.nombre == "Sol", "el nombre tendría que guardarse con super()"
assert p.materia == "Historia", "la materia tendría que guardarse en self.materia"
```

Tiene que cumplir `super\s*\(\s*\)`: Llamá al constructor del padre con super().

Explicación: Primero `super().__init__(nombre)` guarda el nombre como lo hace `Persona`, y después se agrega la materia.

Pista: Reemplazá pass por la llamada con super() y la línea de la materia.

*Alternativo, elegir*

**5. ¿Qué muestra este código?**

```python
class Saludo:
    def texto(self):
        return "Hola"

class SaludoFormal(Saludo):
    def texto(self):
        return super().texto() + ", buenos días"

print(SaludoFormal().texto())
```

- **[correcta]** `Hola, buenos días`
- `Hola`
- `, buenos días`
- Da un error

Explicación: El método de la hija reemplaza al del padre, pero lo usa con `super().texto()` y le suma el resto.

Pista: ¿Qué devuelve super().texto()?

*Alternativo, escribir código*

**6. Reemplazá en `Descuento10` el método `aplicar`, para que devuelva el precio con un 10 % menos.**

Ya escrito al empezar:

```python
class SinDescuento:
    def aplicar(self, precio):
        return precio

    def total(self, precios):
        return sum([self.aplicar(p) for p in precios])

class Descuento10(SinDescuento):
    pass
```

Una solución:

```python
class SinDescuento:
    def aplicar(self, precio):
        return precio

    def total(self, precios):
        return sum([self.aplicar(p) for p in precios])

class Descuento10(SinDescuento):
    def aplicar(self, precio):
        return precio * 0.9
```

Pruebas:

```python
assert Descuento10().aplicar(1000) == 900, "1000 con 10 % menos da 900"
assert Descuento10().total([1000, 2000]) == 2700, "total tendría que usar el aplicar nuevo"
assert SinDescuento().total([1000, 2000]) == 3000, "SinDescuento no tendría que cambiar"
```

Explicación: El nuevo `aplicar` reemplaza al del padre. Como `total` llama a `self.aplicar`, también descuenta.

Pista: Definí def aplicar(self, precio): en Descuento10.

*Alternativo, elegir*

**7. ¿Qué muestra este código?**

```python
class Animal:
    pass

class Gato(Animal):
    pass

class Perro(Animal):
    pass

mascotas = [Gato(), Perro(), Gato()]
gatos = 0
for m in mascotas:
    if isinstance(m, Gato):
        gatos += 1
print(gatos, isinstance(mascotas[1], Animal))
```

- **[correcta]** `2 True`
- `2 False`
- `3 True`
- `1 True`

Explicación: Hay dos gatos en la lista. Y el perro, como es hijo de `Animal`, también es un `Animal`.

Pista: Contá los gatos y pensá de quién hereda Perro.

*Alternativo, escribir código*

**8. Escribí `describir(x)`, que devuelva `"número"` si `x` es un `int` o un `float`, y `"texto"` si es un `str`.**

Ya escrito al empezar:

```python
def describir(x):
    pass
```

Una solución:

```python
def describir(x):
    if isinstance(x, int) or isinstance(x, float):
        return "número"
    if isinstance(x, str):
        return "texto"
```

Pruebas:

```python
assert describir(5) == "número", "5 es un número"
assert describir(2.5) == "número", "2.5 es un número"
assert describir("hola") == "texto", "hola es un texto"
```

Tiene que cumplir `isinstance\s*\(`: Usá isinstance().

Explicación: Cada `isinstance` pregunta por un tipo. Para los números hay que preguntar por los dos: enteros y con decimales.

Pista: Usá isinstance con int, float y str.

## Unidad: Pruebas

### py4-04 · assert

Escribís pruebas que revisan solas que tus funciones den lo que tienen que dar.

#### Tarjeta: Revisar con assert

`assert condición` revisa que algo sea cierto. Si lo es, no pasa nada y el programa sigue. Si no, el programa se corta con `AssertionError`.

Después de una coma se puede poner un mensaje que explique qué falló: `assert stock >= 0, "el stock no puede ser negativo"`.

```python
precio = 1500
assert precio > 0, "el precio tiene que ser positivo"
print("El precio está bien")

notas = [9, 7, 10]
assert len(notas) == 3
print("Hay tres notas")
```

*Ejercicio, elegir*

**1. ¿Qué pasa al ejecutar este código?**

```python
stock = -2
assert stock >= 0, "el stock no puede ser negativo"
print("Stock:", stock)
```

- **[correcta]** Da un error con el mensaje del assert
- Muestra `Stock: -2`
- Muestra `Stock: 0`
- No muestra nada

Explicación: La condición `stock >= 0` es falsa, así que el `assert` corta el programa con `AssertionError` y el mensaje. El `print` nunca se ejecuta.

Pista: ¿Es cierto que -2 es mayor o igual que 0?

*Ejercicio, escribir código*

**2. Escribí `cargar_edad(edad)`, que revise con `assert` que la edad esté entre 0 y 120 y, si está bien, la devuelva.**

Ya escrito al empezar:

```python
def cargar_edad(edad):
    pass
```

Una solución:

```python
def cargar_edad(edad):
    assert 0 <= edad <= 120, "la edad tiene que estar entre 0 y 120"
    return edad
```

Pruebas:

```python
assert cargar_edad(30) == 30, "con 30 tendría que devolver 30"
for mala in [-5, 150]:
    try:
        cargar_edad(mala)
    except AssertionError:
        continue
    assert False, f"con {mala} el assert tendría que cortar el programa"
```

Tiene que cumplir `\bassert\b`: Usá assert.

Explicación: Si la edad está fuera del rango, el `assert` corta con un mensaje claro. Si está bien, el programa sigue y la función la devuelve.

Pista: Un assert con 0 <= edad <= 120 y después el return.

#### Tarjeta: Probar una función

Una **prueba** llama a una función con datos de los que ya sabés el resultado, y lo compara con `assert`. Si todas pasan, el programa sigue en silencio.

Conviene escribirlas apenas se escribe la función: así, si después la cambiás y rompés algo, te enterás enseguida.

```python
def precio_con_iva(precio):
    return round(precio * 1.21)

assert precio_con_iva(100) == 121
assert precio_con_iva(2000) == 2420
assert precio_con_iva(0) == 0
print("Pasaron todas las pruebas")
```

*Ejercicio, elegir*

**3. ¿Cuál de estas pruebas está bien escrita para `doble(n)`, que devuelve el doble de `n`?**

- **[correcta]** `assert doble(4) == 8`
- `assert doble(4) = 8`
- `assert doble(4) == 6`
- `assert doble == 8`

Explicación: Para comparar se usa `==`, no `=`, y el resultado esperado tiene que ser el correcto: el doble de 4 es 8. La última compara la función misma, sin llamarla.

Pista: Compará con == y el resultado correcto.

*Ejercicio, escribir código*

**4. Escribí `es_par(n)` para que pasen las pruebas que ya están escritas.**

Ya escrito al empezar:

```python
def es_par(n):
    pass

assert es_par(4) == True
assert es_par(7) == False
assert es_par(0) == True
print("Todo bien")
```

Una solución:

```python
def es_par(n):
    return n % 2 == 0

assert es_par(4) == True
assert es_par(7) == False
assert es_par(0) == True
print("Todo bien")
```

Tiene que mostrar:

```
Todo bien
```

Pruebas:

```python
assert es_par(10) == True and es_par(3) == False, "es_par no da lo que esperan las pruebas"
```

Explicación: Las pruebas dicen qué tiene que dar la función en cada caso. `n % 2 == 0` da `True` para los pares, el 0 incluido.

Pista: Un número es par si el resto de dividirlo por 2 es 0.

#### Tarjeta: Casos borde

Los **casos borde** son los datos de las puntas: una lista vacía, el 0, un número negativo, el límite justo de una condición. Ahí se esconden la mayoría de los errores.

Una buena prueba no usa solo el caso fácil: también prueba los bordes.

```python
def promedio(numeros):
    if len(numeros) == 0:
        return 0
    return sum(numeros) / len(numeros)

assert promedio([8, 6, 10]) == 8
assert promedio([5]) == 5
assert promedio([]) == 0
print("Pasaron los casos comunes y los bordes")
```

*Ejercicio, elegir*

**5. ¿Cuál de estos datos es un caso borde para una función que calcula el promedio de una lista?**

- **[correcta]** Una lista vacía
- Una lista con tres notas
- Una lista con notas del 1 al 10
- Una lista de números enteros

Explicación: Con una lista vacía, `len` da 0, y dividir por 0 da error. Los otros datos son casos comunes.

Pista: ¿Con cuál se rompería la cuenta?

*Ejercicio, escribir código*

**6. La función `aprobo(nota)` falla en el borde: con 6 tendría que dar `True`. Corregila para que pasen las pruebas.**

Ya escrito al empezar:

```python
def aprobo(nota):
    return nota > 6

assert aprobo(9) == True
assert aprobo(2) == False
assert aprobo(6) == True, "con 6 se aprueba"
print("Pruebas aprobadas")
```

Una solución:

```python
def aprobo(nota):
    return nota >= 6

assert aprobo(9) == True
assert aprobo(2) == False
assert aprobo(6) == True, "con 6 se aprueba"
print("Pruebas aprobadas")
```

Tiene que mostrar:

```
Pruebas aprobadas
```

Pruebas:

```python
assert aprobo(6) and aprobo(9) and not aprobo(5), "aprobo tendría que dar True desde el 6"
```

Explicación: Con `>` el 6 justo queda afuera. La prueba del borde lo encontró, y `>=` lo arregla.

Pista: Revisá el signo de la comparación.

#### Tarjeta: Cuando una prueba falla

Si una prueba falla, Python muestra `AssertionError` con el mensaje y la línea. Conviene que el mensaje diga **qué se esperaba**, así se entiende el problema sin buscar.

Una prueba que falla es una buena noticia: encontraste un error antes que quien use el programa. Se arregla la función, no la prueba.

```python
def descuento(precio, porcentaje):
    return precio * porcentaje / 100

assert descuento(1000, 10) == 900, "1000 con 10 % menos tendría que dar 900"
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
def area(base, altura):
    return base + altura

assert area(2, 3) == 6, "un rectángulo de 2 por 3 tiene área 6"
print("Listo")
```

- **[correcta]** `AssertionError: un rectángulo de 2 por 3 tiene área 6`
- `Listo`
- `5`
- Nada

Explicación: La función suma en lugar de multiplicar y da 5. La prueba lo detecta, corta el programa y muestra su mensaje.

Pista: ¿Cuánto da area(2, 3) con esta función?

*Ejercicio, escribir código*

**8. La prueba de `descuento` falla. Arreglá la función, no la prueba, para que devuelva el precio con el descuento ya aplicado.**

Ya escrito al empezar:

```python
def descuento(precio, porcentaje):
    return precio * porcentaje / 100

assert descuento(1000, 10) == 900, "1000 con 10 % menos tendría que dar 900"
assert descuento(500, 50) == 250, "500 con 50 % menos tendría que dar 250"
print("Pruebas aprobadas")
```

Una solución:

```python
def descuento(precio, porcentaje):
    return precio - precio * porcentaje / 100

assert descuento(1000, 10) == 900, "1000 con 10 % menos tendría que dar 900"
assert descuento(500, 50) == 250, "500 con 50 % menos tendría que dar 250"
print("Pruebas aprobadas")
```

Tiene que mostrar:

```
Pruebas aprobadas
```

Pruebas:

```python
assert descuento(1000, 10) == 900 and descuento(200, 0) == 200, "descuento tendría que devolver el precio con el descuento aplicado"
```

Explicación: La función devolvía cuánto se descuenta, no cuánto queda. Restándolo del precio, las dos pruebas pasan.

Pista: Al precio hay que restarle lo que se descuenta.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Si la condición de un `assert` es verdadera, el programa sigue sin mostrar nada.**

Respuesta: **Verdadero**

Explicación: El `assert` solo se hace notar cuando la condición es falsa. Si es verdadera, el programa sigue como si nada.

Pista: ¿Cuándo corta el programa un assert?

*Alternativo, completar*

**2. Completá para que el programa se corte si la lista está vacía.**

```python
nombres = ["Ana", "Leo"]
___ len(nombres) > 0, "la lista no puede estar vacía"
print("Hay", len(nombres))
```

Piezas correctas, en orden: `assert`. De más: `if`, `print`, `return`.

Explicación: `assert` revisa la condición y, si es falsa, corta el programa con el mensaje.

Pista: ¿Qué palabra revisa y corta si algo no es cierto?

*Alternativo, elegir*

**3. ¿Qué muestra este código?**

```python
def mayor(a, b):
    if a > b:
        return a
    return b

assert mayor(3, 8) == 8
assert mayor(9, 2) == 9
assert mayor(5, 5) == 5
print("OK")
```

- **[correcta]** `OK`
- Da un error
- Nada
- `8`

Explicación: Las tres pruebas pasan, el empate incluido, así que el programa sigue y muestra `OK`.

Pista: Probá cada assert con la función.

*Alternativo, escribir código*

**4. Escribí `iniciales(nombre, apellido)` para que pasen las pruebas.**

Ya escrito al empezar:

```python
def iniciales(nombre, apellido):
    pass

assert iniciales("Ana", "Pérez") == "A.P."
assert iniciales("leo", "gómez") == "L.G."
print("Todo bien")
```

Una solución:

```python
def iniciales(nombre, apellido):
    return nombre[0].upper() + "." + apellido[0].upper() + "."

assert iniciales("Ana", "Pérez") == "A.P."
assert iniciales("leo", "gómez") == "L.G."
print("Todo bien")
```

Tiene que mostrar:

```
Todo bien
```

Pruebas:

```python
assert iniciales("sol", "díaz") == "S.D.", "con sol díaz tendría que dar S.D."
```

Explicación: La segunda prueba muestra que las iniciales van en mayúscula aunque el nombre venga en minúscula: por eso hace falta `upper()`.

Pista: Tomá la primera letra de cada uno con [0] y pasala a mayúscula.

*Alternativo, elegir*

**5. ¿Qué valores conviene probar en `aprobo(nota)`, que da `True` desde el 6?**

- **[correcta]** El 5, el 6 y el 7, alrededor del límite
- Solo el 10
- Solo el 6
- El 1, el 2 y el 3

Explicación: Los errores suelen estar en el límite. Probar justo el 6, uno antes y uno después muestra si la comparación está bien.

Pista: ¿Dónde está el límite de la condición?

*Alternativo, escribir código*

**6. Escribí `primero(lista)`, que devuelva el primer elemento de la lista, o `None` si está vacía.**

Ya escrito al empezar:

```python
def primero(lista):
    pass
```

Una solución:

```python
def primero(lista):
    if len(lista) == 0:
        return None
    return lista[0]
```

Pruebas:

```python
assert primero([7, 8]) == 7, "con [7, 8] tendría que dar 7"
assert primero(["a"]) == "a", "con una lista de un elemento tendría que dar ese elemento"
assert primero([]) is None, "con una lista vacía tendría que dar None"
```

Explicación: Sin revisar el caso borde, `lista[0]` daría `IndexError` con una lista vacía.

Pista: Revisá primero si la lista está vacía.

*Alternativo, elegir*

**7. ¿Qué muestra este código?**

```python
def total(precios):
    suma = 0
    for p in precios:
        suma = p
    return suma

assert total([100, 200]) == 300, "100 más 200 tendría que dar 300"
print("Listo")
```

- **[correcta]** `AssertionError: 100 más 200 tendría que dar 300`
- `Listo`
- `300`
- `200`

Explicación: La función reemplaza la suma en cada vuelta y devuelve 200. La prueba lo detecta y corta con su mensaje.

Pista: ¿Qué hace suma = p en cada vuelta?

*Alternativo, escribir código*

**8. La prueba de `total` falla. Arreglá la función para que sume todos los precios.**

Ya escrito al empezar:

```python
def total(precios):
    suma = 0
    for p in precios:
        suma = p
    return suma

assert total([100, 200]) == 300, "100 más 200 tendría que dar 300"
print("Pruebas aprobadas")
```

Una solución:

```python
def total(precios):
    suma = 0
    for p in precios:
        suma += p
    return suma

assert total([100, 200]) == 300, "100 más 200 tendría que dar 300"
print("Pruebas aprobadas")
```

Tiene que mostrar:

```
Pruebas aprobadas
```

Pruebas:

```python
assert total([]) == 0 and total([5, 5, 5]) == 15, "total tendría que sumar todos los precios"
```

Explicación: Con `suma = p` cada precio reemplaza al anterior. Con `suma += p` se van acumulando.

Pista: Mirá la línea de adentro del for.

### py4-05 · Pensar en los casos

Anticipás lo que puede romper un programa: listas vacías, límites, textos con sorpresas, y armás una prueba por cada caso.

#### Tarjeta: Listas vacías

Una lista vacía rompe muchas funciones: `max([])` da error, y dividir por `len(lista)` es dividir por cero. Antes de escribir la función conviene preguntarse: **¿qué tiene que pasar si no hay datos?**

A veces se devuelve 0, a veces `None`. Lo importante es decidirlo. `not lista` es verdadero cuando la lista está vacía.

```python
def mas_caro(precios):
    if not precios:
        return None
    return max(precios)

print(mas_caro([450, 1200, 800]))
print(mas_caro([]))
```

*Ejercicio, elegir*

**1. ¿Qué pasa al ejecutar este código?**

```python
def promedio(notas):
    return sum(notas) / len(notas)

print(promedio([]))
```

- **[correcta]** Da un error
- Muestra `0`
- Muestra `None`
- Nada

Explicación: La lista está vacía: `len(notas)` es 0 y dividir por 0 da `ZeroDivisionError`.

Pista: ¿Cuánto vale len de una lista vacía?

*Ejercicio, escribir código*

**2. Arreglá `promedio` para que, si la lista está vacía, devuelva 0 en lugar de dar un error.**

Ya escrito al empezar:

```python
def promedio(notas):
    return sum(notas) / len(notas)
```

Una solución:

```python
def promedio(notas):
    if not notas:
        return 0
    return sum(notas) / len(notas)
```

Pruebas:

```python
assert promedio([]) == 0, "con una lista vacía tendría que dar 0"
assert promedio([8, 6]) == 7, "con 8 y 6 tendría que dar 7"
```

Explicación: Se revisa el caso vacío antes de dividir. Así la división solo ocurre cuando hay al menos una nota.

Pista: Agregá un if not notas: antes de la división.

#### Tarjeta: Valores límite

Muchos errores están en el **límite** de una condición: `>` en lugar de `>=`, o un rango que se queda corto por uno. Por eso se prueba justo en el límite, uno antes y uno después.

Si el envío es gratis desde $20000, hay que probar 19999, 20000 y 20001.

```python
def envio(total):
    if total >= 20000:
        return 0
    return 1500

for t in [19999, 20000, 20001]:
    print(t, envio(t))
```

*Ejercicio, elegir*

**3. Los de 65 años o más tienen descuento. ¿Con cuál de estas edades da mal esta función?**

```python
def tiene_descuento(edad):
    return edad > 65
```

- **[correcta]** `65`
- `66`
- `40`
- `90`

Explicación: Con `>`, el 65 justo queda afuera y no tiene descuento. Es el único caso en que falla, y solo se ve probando el límite.

Pista: Probá la edad del límite.

*Ejercicio, escribir código*

**4. Escribí `categoria(edad)`, que devuelva `"menor"` hasta los 17 años, `"adulto"` de 18 a 64 y `"mayor"` desde los 65.**

Ya escrito al empezar:

```python
def categoria(edad):
    pass
```

Una solución:

```python
def categoria(edad):
    if edad < 18:
        return "menor"
    if edad < 65:
        return "adulto"
    return "mayor"
```

Pruebas:

```python
for edad, esperado in [(17, "menor"), (18, "adulto"), (64, "adulto"), (65, "mayor"), (0, "menor"), (90, "mayor")]:
    assert categoria(edad) == esperado, f"con {edad} tendría que dar {esperado}"
```

Explicación: Las pruebas revisan los dos lados de cada límite: 17 y 18, 64 y 65. Ahí es donde un `<` mal puesto se nota.

Pista: Usá dos if con los límites 18 y 65.

#### Tarjeta: Textos con espacios y mayúsculas

Lo que escribe una persona trae sorpresas: espacios de más, mayúsculas, un texto vacío. `" Si "` no es igual a `"si"`.

Antes de comparar conviene **normalizar**: `strip()` saca los espacios de las puntas y `lower()` pasa todo a minúsculas.

```python
def es_si(respuesta):
    return respuesta.strip().lower() == "si"

for r in ["si", " SI ", "Si", "no", ""]:
    print(f"[{r}]", es_si(r))
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
nombre = "  Leo "
print(nombre == "Leo", nombre.strip() == "Leo")
```

- **[correcta]** `False True`
- `True True`
- `False False`
- `True False`

Explicación: Con los espacios, el texto no es igual a `Leo`. Después de `strip()`, sí.

Pista: ¿Qué tiene el texto en las puntas?

*Ejercicio, escribir código*

**6. Escribí `mismo_nombre(a, b)`, que devuelva `True` si los dos nombres son iguales sin contar los espacios de las puntas ni las mayúsculas.**

Ya escrito al empezar:

```python
def mismo_nombre(a, b):
    pass
```

Una solución:

```python
def mismo_nombre(a, b):
    return a.strip().lower() == b.strip().lower()
```

Pruebas:

```python
assert mismo_nombre("Ana", " ana ") == True, "Ana con espacios y en minúscula es el mismo nombre"
assert mismo_nombre("LEO", "leo") == True, "LEO y leo son el mismo nombre"
assert mismo_nombre("Ana", "Sol") == False, "Ana y Sol son nombres distintos"
assert mismo_nombre("", "") == True, "dos textos vacíos son iguales"
```

Explicación: Se normalizan los dos nombres de la misma forma y después se comparan.

Pista: Usá strip() y lower() en los dos nombres.

#### Tarjeta: Una prueba por cada caso

Para no olvidar ningún caso se arma una **lista de casos**: cada uno con el dato y el resultado esperado. Un `for` los prueba a todos, y el mensaje dice cuál falló.

Agregar un caso nuevo es sumar un elemento a la lista.

```python
def signo(n):
    if n > 0:
        return "positivo"
    if n < 0:
        return "negativo"
    return "cero"

casos = [(5, "positivo"), (-3, "negativo"), (0, "cero")]
for dato, esperado in casos:
    assert signo(dato) == esperado, f"con {dato} se esperaba {esperado}"
print("Pasaron", len(casos), "casos")
```

*Ejercicio, ordenar*

**7. Ordená las líneas para probar `doble` con cada caso de la lista.**

Orden correcto:

```python
casos = [(2, 4), (0, 0), (-1, -2)]
for dato, esperado in casos:
    resultado = doble(dato)
    assert resultado == esperado
```

Explicación: Primero se arma la lista de casos y después el `for` la recorre: calcula el resultado y lo compara con el esperado.

Pista: Lo que se usa tiene que existir antes.

*Ejercicio, escribir código*

**8. La función `limpiar_dni` falla con los casos de la lista. Arreglala para que saque los puntos y los espacios antes de convertir el DNI en número.**

Ya escrito al empezar:

```python
def limpiar_dni(texto):
    return int(texto)

casos = [("30.111.222", 30111222), (" 30111222 ", 30111222), ("30 111 222", 30111222)]
for dato, esperado in casos:
    assert limpiar_dni(dato) == esperado, f"con [{dato}] se esperaba {esperado}"
print("Pasaron todos los casos")
```

Una solución:

```python
def limpiar_dni(texto):
    return int(texto.replace(".", "").replace(" ", ""))

casos = [("30.111.222", 30111222), (" 30111222 ", 30111222), ("30 111 222", 30111222)]
for dato, esperado in casos:
    assert limpiar_dni(dato) == esperado, f"con [{dato}] se esperaba {esperado}"
print("Pasaron todos los casos")
```

Tiene que mostrar:

```
Pasaron todos los casos
```

Pruebas:

```python
assert limpiar_dni("1.234") == 1234, "limpiar_dni tendría que sacar los puntos y los espacios"
```

Explicación: Cada caso de la lista muestra una forma distinta de escribir el mismo DNI. Sacando puntos y espacios, todos quedan iguales.

Pista: Usá replace para sacar los puntos y los espacios.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Este código muestra `0`.**

```python
print(max([]))
```

Respuesta: **Falso**

Explicación: `max` de una lista vacía da `ValueError`: no hay ningún elemento para elegir. Hay que revisar antes si la lista tiene datos.

Pista: ¿Cuál es el mayor de una lista sin elementos?

*Alternativo, escribir código*

**2. Escribí `mas_largo(palabras)`, que devuelva la palabra más larga, o un texto vacío si la lista está vacía.**

Ya escrito al empezar:

```python
def mas_largo(palabras):
    pass
```

Una solución:

```python
def mas_largo(palabras):
    if not palabras:
        return ""
    return max(palabras, key=len)
```

Pruebas:

```python
assert mas_largo(["sol", "montaña", "río"]) == "montaña", "la más larga es montaña"
assert mas_largo([]) == "", "con una lista vacía tendría que devolver un texto vacío"
```

Explicación: Primero se atiende el caso vacío, y después `max` con `key=len` busca la palabra más larga.

Pista: Revisá con if not palabras antes de usar max.

*Alternativo, elegir*

**3. ¿Qué muestra este código?**

```python
def envio(total):
    if total > 20000:
        return 0
    return 1500

print(envio(20000))
```

- **[correcta]** `1500`
- `0`
- `20000`
- Da un error

Explicación: Con `>`, el 20000 justo no entra y paga 1500. Si el envío es gratis desde 20000, hacía falta `>=`.

Pista: ¿20000 es mayor que 20000?

*Alternativo, escribir código*

**4. Escribí `en_rango(n)`, que devuelva `True` si `n` está entre 1 y 10, los dos incluidos.**

Ya escrito al empezar:

```python
def en_rango(n):
    pass
```

Una solución:

```python
def en_rango(n):
    return 1 <= n <= 10
```

Pruebas:

```python
for n, esperado in [(0, False), (1, True), (5, True), (10, True), (11, False)]:
    assert en_rango(n) == esperado, f"con {n} tendría que dar {esperado}"
```

Explicación: Las pruebas miran los dos bordes y un paso afuera de cada uno: 0, 1, 10 y 11.

Pista: Usá 1 <= n <= 10.

*Alternativo, completar*

**5. Completá para que la comparación no dependa de las mayúsculas.**

```python
respuesta = "  Salta "
print(respuesta.strip().___() == "salta")
```

Piezas correctas, en orden: `lower`. De más: `upper`, `split`, `title`.

Explicación: Después de `strip()`, `lower()` pasa el texto a minúsculas, y así coincide con `salta`.

Pista: El texto de la derecha está en minúsculas.

*Alternativo, escribir código*

**6. Escribí `contar_afirmativas(respuestas)`, que cuente cuántas respuestas dicen `si`, sin importar los espacios ni las mayúsculas.**

Ya escrito al empezar:

```python
def contar_afirmativas(respuestas):
    pass
```

Una solución:

```python
def contar_afirmativas(respuestas):
    n = 0
    for r in respuestas:
        if r.strip().lower() == "si":
            n += 1
    return n
```

Pruebas:

```python
assert contar_afirmativas(["si", " SI", "no", "Si ", ""]) == 3, "hay 3 respuestas que dicen si"
assert contar_afirmativas([]) == 0, "sin respuestas no hay ninguna"
```

Explicación: Cada respuesta se normaliza antes de comparar, así `" SI"` y `"Si "` también cuentan.

Pista: Un contador y un if con strip() y lower().

*Alternativo, elegir*

**7. ¿Qué muestra este código?**

```python
def triple(n):
    return n * 3

casos = [(1, 3), (0, 0), (-2, -6), (4, 12)]
for dato, esperado in casos:
    assert triple(dato) == esperado
print(len(casos), "casos")
```

- **[correcta]** `4 casos`
- `3 casos`
- Da un error
- `12`

Explicación: La función pasa los cuatro casos, así que el programa sigue y muestra cuántos son.

Pista: Probá cada caso con la función.

*Alternativo, escribir código*

**8. Armá la lista `casos` con al menos 3 casos para `cuadrado(n)`, cada uno con el número y su cuadrado, y probalos con un `for` y `assert`.**

Ya escrito al empezar:

```python
def cuadrado(n):
    return n * n
```

Una solución:

```python
def cuadrado(n):
    return n * n

casos = [(2, 4), (0, 0), (-3, 9)]
for dato, esperado in casos:
    assert cuadrado(dato) == esperado
```

Pruebas:

```python
assert len(casos) >= 3, "casos tendría que tener al menos 3 casos"
for dato, esperado in casos:
    assert dato * dato == esperado, f"el caso ({dato}, {esperado}) está mal: el cuadrado de {dato} es {dato * dato}"
```

Tiene que cumplir `\bassert\b`: Probá cada caso con assert.

Tiene que cumplir `\bfor\b`: Recorré los casos con un for.

Explicación: Cada caso es una tupla con el dato y el resultado esperado. Incluir el 0 y un negativo cubre los bordes.

Pista: Una lista de tuplas, un for y un assert.

### py4-06 · Depurar

Encontrás errores con método: mirás las variables, leés el error, revisás los extremos y cuidás las listas compartidas.

#### Tarjeta: Imprimir para ver qué pasa

Cuando un programa da un resultado raro, lo primero es **mirar adentro**: un `print` en el medio muestra cuánto valen las variables en cada vuelta.

Acá se ve que `total` no acumula: se reemplaza en cada vuelta. Cuando encontrás el problema, sacás esos `print`.

```python
precios = [100, 200, 300]
total = 0
for p in precios:
    total = p
    print("p:", p, "total:", total)
print("Total final:", total)
```

*Ejercicio, elegir*

**1. Este programa tendría que mostrar el promedio, 7, pero muestra 10.5. Según lo que muestran los `print`, ¿cuál es el error?**

```python
notas = [6, 8, 7]
suma = 0
for n in notas:
    suma += n
    print("suma:", suma)
print(suma / 2)
```

- **[correcta]** Divide por 2 en lugar de dividir por la cantidad de notas
- La suma no acumula las notas
- El for se saltea una nota
- Las notas no son números

Explicación: Los `print` muestran que la suma llega bien a 21. El problema está después: hay que dividir por `len(notas)`, que es 3.

Pista: Mirá hasta dónde llega bien la suma.

*Ejercicio, escribir código*

**2. El total tendría que ser 600. Encontrá el error y arreglalo: si te ayuda, agregá un `print` adentro del `for` para ver cada vuelta.**

Ya escrito al empezar:

```python
precios = [100, 200, 300]
total = 0
for p in precios:
    total = p
print(total)
```

Una solución:

```python
precios = [100, 200, 300]
total = 0
for p in precios:
    total += p
print(total)
```

Pruebas:

```python
assert total == 600, "total tendría que terminar en 600"
```

Explicación: Un `print` adentro del `for` muestra que `total` se reemplaza en cada vuelta. Con `+=` se acumula.

Pista: Mirá cómo cambia total en cada vuelta.

#### Tarjeta: Leer el error de abajo para arriba

Cuando hay un error, Python muestra un **traceback**: el camino de llamadas que llevó al problema. Se lee de abajo para arriba: la última línea dice **qué** pasó, y las de arriba, **dónde** y desde dónde se llamó.

Acá el error aparece en la línea 2, pero el dato que lo causa, la cantidad 0, viene de la última línea.

```python
def precio_unitario(total, cantidad):
    return total / cantidad

def informe(compras):
    for total, cantidad in compras:
        print(precio_unitario(total, cantidad))

informe([(1000, 4), (900, 0)])
```

*Ejercicio, elegir*

**3. El error de este código aparece en la línea 2. ¿Dónde está el problema?**

```python
def dividir(a, b):
    return a / b

def mitad(n):
    return dividir(n, 0)

print(mitad(10))
```

- **[correcta]** En la línea 5: `mitad` llama a `dividir` con 0
- En la línea 2: la división está mal escrita
- En la línea 7: `print` no puede mostrar números
- En la línea 1: falta un parámetro

Explicación: La línea 2 divide bien. El problema es el dato que recibe: `mitad` pasa un 0 como divisor. Por eso se lee el camino hacia arriba, hasta encontrar de dónde vino.

Pista: ¿Quién le pasa el 0 a dividir?

*Ejercicio, unir con flechas*

**4. Uní cada error con lo que conviene revisar primero.**

- `NameError` con Cómo se escribió el nombre de la variable
- `ZeroDivisionError` con Si el divisor puede valer cero
- `IndexError` con El largo de la lista y la posición pedida
- `KeyError` con Si la clave está en el diccionario

Explicación: La última línea del error dice qué tipo de problema hubo, y cada tipo apunta a algo distinto para revisar.

Pista: Pensá qué significa cada nombre.

#### Tarjeta: Errores por una posición

Un error muy común es pasarse o quedarse corto **por uno**: `range(1, 10)` llega hasta el 9, y la última posición de una lista es `len(lista) - 1`, no `len(lista)`.

Cuando un resultado da casi bien, revisá los extremos: el primero y el último.

```python
numeros = [4, 8, 15]
print(len(numeros))
print(numeros[len(numeros) - 1])

suma = 0
for i in range(1, 5):
    suma += i
print(suma)
```

*Ejercicio, elegir*

**5. ¿Qué pasa al ejecutar este código?**

```python
ciudades = ["Salta", "Jujuy", "Tucumán"]
print(ciudades[len(ciudades)])
```

- **[correcta]** Da un error
- Muestra `Tucumán`
- Muestra `3`
- Muestra `Salta`

Explicación: La lista tiene 3 elementos, en las posiciones 0, 1 y 2. La posición 3 no existe y da `IndexError`.

Pista: ¿Cuál es la última posición de una lista de 3?

*Ejercicio, escribir código*

**6. Este programa tendría que sumar los números del 1 al 100, que dan 5050, pero da otra cosa. Arreglalo.**

Ya escrito al empezar:

```python
suma = 0
for i in range(1, 100):
    suma += i
print(suma)
```

Una solución:

```python
suma = 0
for i in range(1, 101):
    suma += i
print(suma)
```

Tiene que mostrar:

```
5050
```

Explicación: `range(1, 100)` llega hasta el 99 y se pierde el 100. Con `range(1, 101)` el 100 entra.

Pista: ¿Hasta dónde llega range(1, 100)?

#### Tarjeta: Cambiar una lista sin querer

Asignar una lista a otra variable **no la copia**: las dos variables apuntan a la misma lista, y cambiar una cambia la otra. Lo mismo pasa cuando una función recibe una lista y la modifica.

Para trabajar con una copia aparte se usa `lista.copy()`.

```python
original = [3, 1, 2]
otra = original
otra.sort()
print(original)

copia = original.copy()
copia.append(99)
print(original, copia)
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
def duplicar(numeros):
    for i in range(len(numeros)):
        numeros[i] = numeros[i] * 2
    return numeros

lista = [10, 20]
nueva = duplicar(lista)
print(lista)
```

- **[correcta]** `[20, 40]`
- `[10, 20]`
- `[10, 20, 20, 40]`
- Da un error

Explicación: La función recibe la misma lista, no una copia, y la cambia. Por eso `lista` también queda duplicada.

Pista: ¿La función trabaja sobre una copia?

*Ejercicio, escribir código*

**8. La función `ordenados` tendría que devolver la lista ordenada sin cambiar la original, pero la cambia. Arreglala.**

Ya escrito al empezar:

```python
def ordenados(lista):
    lista.sort()
    return lista

numeros = [3, 1, 2]
print(ordenados(numeros))
print(numeros)
```

Una solución:

```python
def ordenados(lista):
    copia = lista.copy()
    copia.sort()
    return copia

numeros = [3, 1, 2]
print(ordenados(numeros))
print(numeros)
```

Tiene que mostrar:

```
[1, 2, 3]
[3, 1, 2]
```

Pruebas:

```python
x = [5, 4]
assert ordenados(x) == [4, 5] and x == [5, 4], "ordenados no tendría que cambiar la lista que recibe"
```

Explicación: Ordenando una copia, la lista original queda como estaba. `sorted(lista)` también sirve: devuelve una lista nueva.

Pista: Trabajá sobre lista.copy().

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá el `print` para ver cuánto vale `total` en cada vuelta.**

```python
precios = [100, 200]
total = 0
for p in precios:
    total += p
    print("total:", ___)
```

Piezas correctas, en orden: `total`. De más: `p`, `precios`, `print`.

Explicación: Para ver cómo se va acumulando, el `print` tiene que mostrar `total` adentro del `for`.

Pista: ¿Qué variable querés mirar?

*Alternativo, escribir código*

**2. El programa tendría que contar las notas de 6 o más, que son 3, pero muestra 1. Encontrá el error y arreglalo.**

Ya escrito al empezar:

```python
notas = [9, 4, 7, 6]
for n in notas:
    aprobadas = 0
    if n >= 6:
        aprobadas += 1
print(aprobadas)
```

Una solución:

```python
notas = [9, 4, 7, 6]
aprobadas = 0
for n in notas:
    if n >= 6:
        aprobadas += 1
print(aprobadas)
```

Pruebas:

```python
assert aprobadas == 3, "aprobadas tendría que terminar en 3"
```

Explicación: El contador se ponía en 0 en cada vuelta. Un `print` adentro del `for` lo muestra enseguida. Va antes del `for`.

Pista: Mirá dónde empieza el contador.

*Alternativo, elegir*

**3. ¿Qué parte de un error conviene leer primero?**

- **[correcta]** La última línea, que dice qué pasó
- La primera línea, que dice el nombre del archivo
- El número de la primera llamada
- Ninguna: hay que releer todo el código desde el principio

Explicación: La última línea dice el tipo de error y el mensaje. Después, las de arriba muestran el camino que llevó hasta ahí.

Pista: Se lee de abajo para arriba.

*Alternativo, escribir código*

**4. Este programa da un error. Encontrá el problema y arreglalo para que muestre el precio por unidad de cada compra, salteando las de cantidad 0.**

Ya escrito al empezar:

```python
def precio_unitario(total, cantidad):
    return total / cantidad

compras = [(1000, 4), (900, 0), (600, 3)]
for total, cantidad in compras:
    print(precio_unitario(total, cantidad))
```

Una solución:

```python
def precio_unitario(total, cantidad):
    return total / cantidad

compras = [(1000, 4), (900, 0), (600, 3)]
for total, cantidad in compras:
    if cantidad > 0:
        print(precio_unitario(total, cantidad))
```

Tiene que mostrar:

```
250.0
200.0
```

Explicación: El error es `ZeroDivisionError` en la división, pero el dato malo viene de la lista. Con un `if` se saltea la compra de cantidad 0.

Pista: Mirá qué cantidad hace fallar la división.

*Alternativo, elegir*

**5. ¿Qué muestra este código?**

```python
total = 0
for i in range(1, 4):
    total += i
print(total)
```

- **[correcta]** `6`
- `10`
- `3`
- `4`

Explicación: `range(1, 4)` da 1, 2 y 3: no llega al 4. La suma es 6.

Pista: ¿Hasta dónde llega range(1, 4)?

*Alternativo, escribir código*

**6. El programa tendría que mostrar las tres ciudades, pero da un error. Arreglá el rango.**

Ya escrito al empezar:

```python
ciudades = ["Salta", "Jujuy", "Tucumán"]
for i in range(1, len(ciudades) + 1):
    print(ciudades[i])
```

Una solución:

```python
ciudades = ["Salta", "Jujuy", "Tucumán"]
for i in range(len(ciudades)):
    print(ciudades[i])
```

Tiene que mostrar:

```
Salta
Jujuy
Tucumán
```

Explicación: Las posiciones van de 0 a `len(ciudades) - 1`. El rango empezaba en 1, se salteaba Salta, y terminaba pidiendo una posición que no existe.

Pista: Las posiciones empiezan en 0.

*Alternativo, verdadero o falso*

**7. Después de `b = a`, agregar un elemento a `b` también lo agrega a `a`.**

Respuesta: **Verdadero**

Explicación: `b = a` no copia la lista: las dos variables son la misma lista. Para una copia aparte se usa `a.copy()`.

Pista: ¿b = a crea una lista nueva?

*Alternativo, escribir código*

**8. Hacé que `copia` sea una copia aparte de `original`, así agregarle el 99 no cambia `original`.**

Ya escrito al empezar:

```python
original = [1, 2, 3]
copia = original
copia.append(99)
print(original)
print(copia)
```

Una solución:

```python
original = [1, 2, 3]
copia = original.copy()
copia.append(99)
print(original)
print(copia)
```

Tiene que mostrar:

```
[1, 2, 3]
[1, 2, 3, 99]
```

Explicación: Con `original.copy()`, `copia` es una lista nueva, y lo que se le agrega no toca a la original.

Pista: Usá original.copy().

## Unidad: Algoritmos

### py4-07 · Buscar

Comparás formas de buscar: mirar uno por uno, devolver la posición o partir una lista ordenada a la mitad.

#### Tarjeta: Búsqueda lineal

Un **algoritmo** es una receta paso a paso para resolver un problema. El más simple para buscar es la **búsqueda lineal**: mirar los elementos uno por uno, desde el principio, hasta encontrar el buscado.

Es lo que hace `in` por dentro. Funciona con cualquier lista, ordenada o no.

```python
def contiene(lista, buscado):
    for x in lista:
        if x == buscado:
            return True
    return False

print(contiene([7, 3, 9], 9))
print(contiene([7, 3, 9], 4))
```

*Ejercicio, elegir*

**1. ¿Cuántas comparaciones hace la búsqueda lineal para encontrar el 9 en `[7, 3, 9, 1]`?**

- **[correcta]** 3
- 1
- 4
- 9

Explicación: Compara con el 7, con el 3 y con el 9, y ahí para: lo encontró en la tercera comparación.

Pista: Contá desde el principio hasta llegar al 9.

*Ejercicio, escribir código*

**2. Escribí `contar(lista, buscado)`, que recorra la lista y devuelva cuántas veces aparece `buscado`.**

Ya escrito al empezar:

```python
def contar(lista, buscado):
    pass
```

Una solución:

```python
def contar(lista, buscado):
    n = 0
    for x in lista:
        if x == buscado:
            n += 1
    return n
```

Pruebas:

```python
assert contar([1, 2, 1, 1], 1) == 3, "el 1 aparece 3 veces"
assert contar([1, 2], 5) == 0, "el 5 no aparece"
assert contar([], 1) == 0, "en una lista vacía no aparece nada"
```

Tiene que cumplir `\bfor\b`: Recorré la lista con un for.

Explicación: Es una búsqueda lineal que no para en el primero: mira todos los elementos y cuenta los que coinciden.

Pista: Un contador, un for y un if.

#### Tarjeta: Devolver la posición

A veces no alcanza con saber si está: hace falta saber **dónde**. Se recorre con las posiciones, y al encontrarlo se devuelve la posición. Si no está, se suele devolver `-1`.

Es lo que hace el método `index`, que en lugar de -1 da un error si no lo encuentra.

```python
def posicion(lista, buscado):
    for i in range(len(lista)):
        if lista[i] == buscado:
            return i
    return -1

nombres = ["Ana", "Leo", "Sol"]
print(posicion(nombres, "Sol"))
print(posicion(nombres, "Juan"))
print(nombres.index("Leo"))
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
def posicion(lista, buscado):
    for i in range(len(lista)):
        if lista[i] == buscado:
            return i
    return -1

print(posicion([5, 8, 5, 2], 5), posicion([5, 8], 9))
```

- **[correcta]** `0 -1`
- `2 -1`
- `0 2`
- `1 -1`

Explicación: El 5 aparece primero en la posición 0, y ahí el `return` corta la búsqueda. El 9 no está en la segunda lista: da -1.

Pista: El return corta en la primera coincidencia.

*Ejercicio, escribir código*

**4. Escribí `posicion_mayor(lista)`, que devuelva la posición del número más grande de la lista.**

Ya escrito al empezar:

```python
def posicion_mayor(lista):
    pass
```

Una solución:

```python
def posicion_mayor(lista):
    mejor = 0
    for i in range(len(lista)):
        if lista[i] > lista[mejor]:
            mejor = i
    return mejor
```

Pruebas:

```python
assert posicion_mayor([3, 9, 4]) == 1, "el 9 está en la posición 1"
assert posicion_mayor([10, 2]) == 0, "el 10 está en la posición 0"
assert posicion_mayor([1, 2, 7]) == 2, "el 7 está en la posición 2"
```

Explicación: Se guarda la posición del mayor hasta ahora y se compara cada elemento con el que está en esa posición.

Pista: Guardá una posición, no un valor.

#### Tarjeta: Búsqueda binaria

Si la lista está **ordenada**, se puede buscar mucho más rápido, como en un diccionario de papel: se mira el medio y se descarta la mitad donde seguro no está. Se repite con la mitad que queda.

Esa es la **búsqueda binaria**. Acá encuentra el 23 mirando solo 3 de las 10 posiciones. Solo funciona con listas ordenadas.

```python
def binaria(lista, buscado):
    izq, der = 0, len(lista) - 1
    while izq <= der:
        medio = (izq + der) // 2
        print("miro la posición", medio)
        if lista[medio] == buscado:
            return medio
        if lista[medio] < buscado:
            izq = medio + 1
        else:
            der = medio - 1
    return -1

numeros = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print(binaria(numeros, 23))
```

*Ejercicio, elegir*

**5. ¿Por qué la búsqueda binaria necesita una lista ordenada?**

- **[correcta]** Porque descarta una mitad sabiendo que lo buscado no puede estar ahí
- Porque solo funciona con números
- Porque recorre la lista de atrás para adelante
- Porque necesita que no haya elementos repetidos

Explicación: Si el medio es menor que lo buscado, descarta toda la mitad izquierda. Eso solo es seguro si la lista está ordenada: si no, puede tirar justo la mitad donde estaba.

Pista: ¿Qué hace con la mitad que descarta?

*Ejercicio, completar*

**6. Completá la búsqueda binaria para que descarte la mitad correcta.**

```python
def binaria(lista, buscado):
    izq, der = 0, len(lista) - 1
    while izq <= der:
        medio = (izq + der) // 2
        if lista[medio] == buscado:
            return medio
        if lista[medio] < buscado:
            izq = ___
        else:
            der = ___
    return -1

numeros = [2, 5, 8, 12, 16, 23, 38]
print([binaria(numeros, n) for n in numeros + [1, 7, 50]])
```

Piezas correctas, en orden: `medio + 1`, `medio - 1`. De más: `medio`, `izq + der`, `0`.

Explicación: Si el medio es menor, lo buscado está a la derecha: se sigue desde `medio + 1`. Si es mayor, está a la izquierda: hasta `medio - 1`. El medio ya se miró.

Pista: El medio ya se revisó: no hace falta volver a mirarlo.

#### Tarjeta: Cuánto tarda cada búsqueda

Para comparar algoritmos se cuentan los **pasos**. En una lista de 1000 elementos, la búsqueda lineal puede necesitar 1000 comparaciones; la binaria, como mucho 10, porque cada paso parte la lista a la mitad.

Con un millón de elementos, la lineal puede llegar al millón y la binaria no pasa de 20. Por eso los programas grandes ordenan sus datos.

```python
def pasos_binaria(n):
    pasos = 0
    while n > 0:
        n = n // 2
        pasos += 1
    return pasos

for n in [10, 1000, 1000000]:
    print(n, "elementos:", pasos_binaria(n), "pasos como mucho")
```

*Ejercicio, elegir*

**7. Con una lista ordenada de 1000 elementos, ¿cuántas comparaciones hace como mucho la búsqueda binaria?**

- **[correcta]** Unas 10
- Unas 500
- Unas 1000
- Una sola

Explicación: Cada comparación parte la lista a la mitad: 1000, 500, 250 y así. En unos 10 pasos queda un solo elemento.

Pista: ¿Cuántas veces se puede partir 1000 a la mitad?

*Ejercicio, escribir código*

**8. Escribí `contar_pasos(lista, buscado)`, que haga una búsqueda lineal y devuelva cuántas comparaciones hizo hasta encontrarlo. Si no está, compara con todos.**

Ya escrito al empezar:

```python
def contar_pasos(lista, buscado):
    pass
```

Una solución:

```python
def contar_pasos(lista, buscado):
    pasos = 0
    for x in lista:
        pasos += 1
        if x == buscado:
            return pasos
    return pasos
```

Pruebas:

```python
assert contar_pasos([4, 8, 15, 16], 15) == 3, "el 15 se encuentra en la tercera comparación"
assert contar_pasos([4, 8], 4) == 1, "el 4 se encuentra en la primera"
assert contar_pasos([4, 8, 15], 99) == 3, "si no está, se compara con todos: 3"
assert contar_pasos([], 1) == 0, "en una lista vacía no hay comparaciones"
```

Explicación: Se suma un paso por cada comparación. Si lo encuentra, devuelve los pasos hasta ahí; si no, terminó comparando con todos.

Pista: Contá antes de comparar y devolvé al encontrarlo.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. La búsqueda lineal solo funciona si la lista está ordenada.**

Respuesta: **Falso**

Explicación: La lineal mira todos los elementos, uno por uno, así que funciona con cualquier lista. La que necesita una lista ordenada es la binaria.

Pista: ¿Saltea algún elemento la búsqueda lineal?

*Alternativo, escribir código*

**2. Escribí `hay_negativos(numeros)`, que devuelva `True` apenas encuentre un número negativo, y `False` si no hay ninguno.**

Ya escrito al empezar:

```python
def hay_negativos(numeros):
    pass
```

Una solución:

```python
def hay_negativos(numeros):
    for n in numeros:
        if n < 0:
            return True
    return False
```

Pruebas:

```python
assert hay_negativos([3, -1, 4]) == True, "hay un -1"
assert hay_negativos([3, 1]) == False, "no hay negativos"
assert hay_negativos([]) == False, "en una lista vacía no hay negativos"
```

Explicación: La búsqueda para en el primer negativo con `return True`. El `return False` va después del `for`: solo se llega ahí si no apareció ninguno.

Pista: El return False va afuera del for.

*Alternativo, elegir*

**3. ¿Qué pasa al ejecutar este código?**

```python
nombres = ["Ana", "Leo"]
print(nombres.index("Sol"))
```

- **[correcta]** Da un error
- Muestra `-1`
- Muestra `None`
- Muestra `2`

Explicación: `index` no devuelve -1 cuando no encuentra el elemento: da `ValueError`. Por eso conviene preguntar antes con `in`.

Pista: ¿Está Sol en la lista?

*Alternativo, escribir código*

**4. Escribí `ultima_posicion(lista, buscado)`, que devuelva la última posición donde aparece, o -1 si no está.**

Ya escrito al empezar:

```python
def ultima_posicion(lista, buscado):
    pass
```

Una solución:

```python
def ultima_posicion(lista, buscado):
    pos = -1
    for i in range(len(lista)):
        if lista[i] == buscado:
            pos = i
    return pos
```

Pruebas:

```python
assert ultima_posicion([5, 8, 5, 2], 5) == 2, "el último 5 está en la posición 2"
assert ultima_posicion([5, 8], 9) == -1, "el 9 no está"
assert ultima_posicion([7], 7) == 0, "el 7 está en la posición 0"
```

Explicación: Se recorre toda la lista sin cortar, y cada coincidencia reemplaza la posición guardada. Al final queda la última.

Pista: Guardá la posición en cada coincidencia, sin return adentro del for.

*Alternativo, elegir*

**5. En la búsqueda binaria del 23 en `[2, 5, 8, 12, 16, 23, 38]`, ¿qué posición mira primero?**

- **[correcta]** La 3, el medio de la lista
- La 0, la primera
- La 5, donde está el 23
- La 6, la última

Explicación: Empieza con `izq` en 0 y `der` en 6, así que el medio es `(0 + 6) // 2`, la posición 3.

Pista: Calculá el medio entre 0 y 6.

*Alternativo, escribir código*

**6. Usá la función `binaria` para buscar cada número de `pedidos` en `stock`, y mostrá los que no están, uno por línea.**

Ya escrito al empezar:

```python
def binaria(lista, buscado):
    izq, der = 0, len(lista) - 1
    while izq <= der:
        medio = (izq + der) // 2
        if lista[medio] == buscado:
            return medio
        if lista[medio] < buscado:
            izq = medio + 1
        else:
            der = medio - 1
    return -1

stock = [3, 8, 15, 21, 30, 42]
pedidos = [8, 10, 30, 7]
```

Una solución:

```python
def binaria(lista, buscado):
    izq, der = 0, len(lista) - 1
    while izq <= der:
        medio = (izq + der) // 2
        if lista[medio] == buscado:
            return medio
        if lista[medio] < buscado:
            izq = medio + 1
        else:
            der = medio - 1
    return -1

stock = [3, 8, 15, 21, 30, 42]
pedidos = [8, 10, 30, 7]
for p in pedidos:
    if binaria(stock, p) == -1:
        print(p)
```

Tiene que mostrar:

```
10
7
```

Tiene que cumplir `binaria\s*\(\s*stock`: Usá binaria(stock, ...).

Explicación: `stock` está ordenado, así que se puede usar la binaria. Cuando devuelve -1, el pedido no está.

Pista: Un for sobre pedidos y un if con binaria(stock, p) == -1.

*Alternativo, unir con flechas*

**7. Uní cada cantidad de elementos con los pasos que necesita como mucho la búsqueda binaria.**

- `8 elementos` con 4 pasos
- `100 elementos` con 7 pasos
- `1000 elementos` con 10 pasos
- `1000000 elementos` con 20 pasos

Explicación: Cada paso parte la lista a la mitad. Por eso, aunque los elementos se multipliquen por mil, los pasos apenas suben.

Pista: Contá cuántas veces se puede partir a la mitad.

*Alternativo, escribir código*

**8. Escribí `ahorro(n)`, que devuelva cuántas comparaciones menos hace la binaria que la lineal, en el peor caso, con `n` elementos. La lineal hace `n`, y la binaria, lo que da `pasos_binaria`.**

Ya escrito al empezar:

```python
def pasos_binaria(n):
    pasos = 0
    while n > 0:
        n = n // 2
        pasos += 1
    return pasos

def ahorro(n):
    pass
```

Una solución:

```python
def pasos_binaria(n):
    pasos = 0
    while n > 0:
        n = n // 2
        pasos += 1
    return pasos

def ahorro(n):
    return n - pasos_binaria(n)
```

Pruebas:

```python
assert ahorro(1000) == 990, "con 1000 elementos se ahorran 990 comparaciones"
assert ahorro(10) == 6, "con 10 elementos se ahorran 6"
```

Explicación: En el peor caso la lineal compara con los `n` elementos. Restando los pasos de la binaria se ve la diferencia: con 1000 elementos, 990 comparaciones menos.

Pista: Restale a n lo que da pasos_binaria(n).

### py4-08 · Ordenar

Ordenás datos como quieras: por un criterio, de mayor a menor, por varios criterios, y ves cómo funciona un ordenamiento por dentro.

#### Tarjeta: Ordenar con sort y key

`lista.sort()` ordena la lista **en el lugar**: la cambia y no devuelve nada. `sorted(lista)` en cambio devuelve una lista nueva y deja la original como estaba.

Los dos aceptan `key`, igual que `max`: `nombres.sort(key=len)` ordena por largo. Las mayúsculas van antes que las minúsculas; con `key=str.lower` se ordena sin importar eso.

```python
nombres = ["Valentina", "Leo", "Ana", "Juan"]
nombres.sort()
print(nombres)
nombres.sort(key=len)
print(nombres)

print(sorted(["Zoe", "ana", "Bruno"], key=str.lower))
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
numeros = [3, 1, 2]
resultado = numeros.sort()
print(resultado)
```

- **[correcta]** `None`
- `[1, 2, 3]`
- `[3, 1, 2]`
- Da un error

Explicación: `sort` ordena la lista en el lugar y no devuelve nada, así que `resultado` queda en `None`. La lista ordenada está en `numeros`.

Pista: ¿Qué devuelve sort?

*Ejercicio, escribir código*

**2. Ordená `palabras` sin importar las mayúsculas, con `sort` y `key`, y mostrala.**

Ya escrito al empezar:

```python
palabras = ["yerba", "Mate", "azúcar", "Café"]
```

Una solución:

```python
palabras = ["yerba", "Mate", "azúcar", "Café"]
palabras.sort(key=str.lower)
print(palabras)
```

Tiene que mostrar:

```
['azúcar', 'Café', 'Mate', 'yerba']
```

Tiene que cumplir `key\s*=`: Usá key.

Explicación: Con `key=str.lower`, cada palabra se compara en minúsculas, pero la lista guarda las palabras como estaban.

Pista: Usá key=str.lower.

#### Tarjeta: De mayor a menor con reverse

Con `reverse=True` se ordena **de mayor a menor**: los precios más caros primero, las notas más altas primero. Se puede combinar con `key`.

Sirve para armar rankings: ordenar de mayor a menor y tomar los primeros con una rebanada.

```python
notas = [7, 10, 4, 9]
print(sorted(notas, reverse=True))

alumnos = [("Ana", 9), ("Leo", 6), ("Sol", 10)]
ranking = sorted(alumnos, key=lambda a: a[1], reverse=True)
print(ranking[:2])
```

*Ejercicio, completar*

**3. Completá para ordenar los precios de mayor a menor.**

```python
precios = [450, 3800, 1200]
precios.sort(___=___)
print(precios)
```

Piezas correctas, en orden: `reverse`, `True`. De más: `key`, `False`, `0`.

Explicación: `reverse=True` invierte el orden: queda de mayor a menor.

Pista: Se escribe nombre=valor adentro del paréntesis.

*Ejercicio, escribir código*

**4. Mostrá los 3 gastos más altos de `gastos`, de mayor a menor.**

Ya escrito al empezar:

```python
gastos = [12000, 45000, 800, 30000, 25000]
```

Una solución:

```python
gastos = [12000, 45000, 800, 30000, 25000]
print(sorted(gastos, reverse=True)[:3])
```

Tiene que mostrar:

```
[45000, 30000, 25000]
```

Explicación: Se ordena de mayor a menor y la rebanada `[:3]` se queda con los tres primeros.

Pista: Ordená con reverse=True y tomá [:3].

#### Tarjeta: Ordenar por varios criterios

Para ordenar por **varios criterios**, la `key` devuelve una tupla: Python compara el primer valor y, si empatan, el segundo.

Así se ordena por nota y, a igual nota, por nombre. Para invertir un criterio numérico se le pone un menos adelante: `-a[1]` ordena las notas de mayor a menor.

```python
alumnos = [("Leo", 8), ("Ana", 9), ("Sol", 8), ("Juan", 9)]
print(sorted(alumnos, key=lambda a: (-a[1], a[0])))
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
print(sorted([(2, "b"), (1, "z"), (2, "a")]))
```

- **[correcta]** `[(1, 'z'), (2, 'a'), (2, 'b')]`
- `[(2, 'a'), (2, 'b'), (1, 'z')]`
- `[(1, 'z'), (2, 'b'), (2, 'a')]`
- Da un error

Explicación: Las tuplas se comparan por el primer valor: el 1 va primero. Las dos que empiezan con 2 se desempatan por el segundo valor: `a` antes que `b`.

Pista: Primero el número; si empatan, la letra.

*Ejercicio, escribir código*

**6. Ordená `productos` por rubro y, dentro de cada rubro, del más caro al más barato. Mostrá la lista.**

Ya escrito al empezar:

```python
productos = [("bebidas", 1200), ("almacén", 450), ("bebidas", 800), ("almacén", 2300)]
```

Una solución:

```python
productos = [("bebidas", 1200), ("almacén", 450), ("bebidas", 800), ("almacén", 2300)]
print(sorted(productos, key=lambda p: (p[0], -p[1])))
```

Tiene que mostrar:

```
[('almacén', 2300), ('almacén', 450), ('bebidas', 1200), ('bebidas', 800)]
```

Explicación: La tupla `(p[0], -p[1])` ordena primero por rubro y, a igual rubro, por precio al revés, gracias al menos.

Pista: Usá una key que devuelva (rubro, -precio).

#### Tarjeta: Cómo funciona un ordenamiento

¿Cómo ordena una computadora? Una forma simple es la **ordenación por selección**: buscar el menor de lo que falta ordenar y ponerlo adelante; después, el menor del resto, y así.

Acá se ve la lista después de cada vuelta. `sort` usa un método más rápido, pero la idea de fondo es la misma: comparar e intercambiar.

```python
def ordenar(lista):
    for i in range(len(lista)):
        menor = i
        for j in range(i + 1, len(lista)):
            if lista[j] < lista[menor]:
                menor = j
        lista[i], lista[menor] = lista[menor], lista[i]
        print(lista)

ordenar([5, 2, 9, 1])
```

*Ejercicio, elegir*

**7. En la ordenación por selección de `[4, 3, 1]`, ¿cómo queda la lista después de la primera vuelta?**

- **[correcta]** `[1, 3, 4]`
- `[3, 4, 1]`
- `[1, 4, 3]`
- `[4, 3, 1]`

Explicación: La primera vuelta busca el menor de toda la lista, el 1, y lo cambia de lugar con el primero, el 4.

Pista: ¿Cuál es el menor y con quién se intercambia?

*Ejercicio, escribir código*

**8. Escribí `posicion_menor(lista, desde)`, que devuelva la posición del menor elemento, buscando desde la posición `desde` hasta el final.**

Ya escrito al empezar:

```python
def posicion_menor(lista, desde):
    pass
```

Una solución:

```python
def posicion_menor(lista, desde):
    menor = desde
    for j in range(desde + 1, len(lista)):
        if lista[j] < lista[menor]:
            menor = j
    return menor
```

Pruebas:

```python
assert posicion_menor([5, 2, 9, 1], 0) == 3, "desde el principio, el menor es el 1, en la posición 3"
assert posicion_menor([5, 2, 9, 7], 2) == 3, "desde la posición 2, el menor es el 7, en la posición 3"
assert posicion_menor([5, 2, 9, 7], 1) == 1, "desde la posición 1, el menor es el 2"
assert posicion_menor([4], 0) == 0, "con un solo elemento, es ese"
```

Explicación: Es la búsqueda de cada vuelta de la ordenación por selección: empieza suponiendo que el menor está en `desde` y revisa el resto.

Pista: Empezá con menor = desde y recorré desde + 1 en adelante.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Después de `nueva = sorted(lista)`, `lista` queda ordenada.**

Respuesta: **Falso**

Explicación: `sorted` devuelve una lista nueva y no toca la original. La que cambia la lista es `lista.sort()`.

Pista: ¿sorted cambia la lista o crea otra?

*Alternativo, escribir código*

**2. Ordená `ciudades` de la más corta a la más larga, con `key`, y mostrala.**

Ya escrito al empezar:

```python
ciudades = ["Mendoza", "Salta", "Bariloche", "Jujuy"]
```

Una solución:

```python
ciudades = ["Mendoza", "Salta", "Bariloche", "Jujuy"]
ciudades.sort(key=len)
print(ciudades)
```

Tiene que mostrar:

```
['Salta', 'Jujuy', 'Mendoza', 'Bariloche']
```

Tiene que cumplir `key\s*=\s*len`: Usá key=len.

Explicación: Con `key=len` se comparan los largos. Salta y Jujuy tienen 5 letras y quedan en el orden en que estaban.

Pista: Usá key=len.

*Alternativo, elegir*

**3. ¿Qué muestra este código?**

```python
print(sorted(["b", "c", "a"], reverse=True))
```

- **[correcta]** `['c', 'b', 'a']`
- `['a', 'b', 'c']`
- `['b', 'c', 'a']`
- `['a', 'c', 'b']`

Explicación: Con `reverse=True` el orden alfabético se invierte: de la `c` a la `a`.

Pista: Es el orden alfabético al revés.

*Alternativo, escribir código*

**4. Mostrá los nombres de los dos alumnos con mejor nota de `alumnos`, del mejor al segundo, uno por línea.**

Ya escrito al empezar:

```python
alumnos = [("Ana", 7), ("Leo", 10), ("Sol", 8), ("Juan", 5)]
```

Una solución:

```python
alumnos = [("Ana", 7), ("Leo", 10), ("Sol", 8), ("Juan", 5)]
ranking = sorted(alumnos, key=lambda a: a[1], reverse=True)
for nombre, nota in ranking[:2]:
    print(nombre)
```

Tiene que mostrar:

```
Leo
Sol
```

Explicación: Se ordena por nota de mayor a menor, se toman los dos primeros y se muestra solo el nombre de cada uno.

Pista: Ordená con key y reverse, y recorré [:2].

*Alternativo, completar*

**5. Completá para ordenar por nota de mayor a menor y, a igual nota, por nombre.**

```python
alumnos = [("Sol", 8), ("Ana", 9), ("Leo", 8)]
print(sorted(alumnos, key=lambda a: (___a[1], a[0])))
```

Piezas correctas, en orden: `-`. De más: `+`, `*`, `abs`.

Explicación: El menos invierte el orden de las notas, y el nombre desempata en orden alfabético.

Pista: ¿Qué signo invierte un orden numérico?

*Alternativo, escribir código*

**6. Ordená `inscriptos`, que tiene nombre y apellido, por apellido y, a igual apellido, por nombre. Mostrá la lista.**

Ya escrito al empezar:

```python
inscriptos = [("Ana", "Pérez"), ("Leo", "Gómez"), ("Sol", "Pérez"), ("Juan", "Gómez")]
```

Una solución:

```python
inscriptos = [("Ana", "Pérez"), ("Leo", "Gómez"), ("Sol", "Pérez"), ("Juan", "Gómez")]
print(sorted(inscriptos, key=lambda p: (p[1], p[0])))
```

Tiene que mostrar:

```
[('Juan', 'Gómez'), ('Leo', 'Gómez'), ('Ana', 'Pérez'), ('Sol', 'Pérez')]
```

Explicación: El apellido está en la posición 1, así que la tupla de la `key` lo pone primero: `(p[1], p[0])`.

Pista: La key devuelve (apellido, nombre).

*Alternativo, verdadero o falso*

**7. La ordenación por selección deja la lista ordenada aunque empiece al revés.**

Respuesta: **Verdadero**

Explicación: En cada vuelta pone el menor de lo que falta en su lugar. Después de recorrer todas las posiciones, la lista queda ordenada, sin importar cómo empezó.

Pista: ¿Qué queda en su lugar después de cada vuelta?

*Alternativo, escribir código*

**8. Completá `ordenar`: en cada vuelta, buscá la posición del menor desde `i + 1` hasta el final, así se intercambia con el de la posición `i`.**

Ya escrito al empezar:

```python
def ordenar(lista):
    for i in range(len(lista)):
        menor = i
        # buscá acá la posición del menor
        lista[i], lista[menor] = lista[menor], lista[i]
```

Una solución:

```python
def ordenar(lista):
    for i in range(len(lista)):
        menor = i
        for j in range(i + 1, len(lista)):
            if lista[j] < lista[menor]:
                menor = j
        lista[i], lista[menor] = lista[menor], lista[i]
```

Pruebas:

```python
x = [5, 2, 9, 1]
ordenar(x)
assert x == [1, 2, 5, 9], "la lista tendría que quedar [1, 2, 5, 9]"
y = [3, 3, 1]
ordenar(y)
assert y == [1, 3, 3], "con repetidos tendría que quedar [1, 3, 3]"
```

Tiene que cumplir `lista\s*\[\s*\w+\s*\]\s*<`: Compará dos elementos de la lista con <.

Explicación: Falta el `for` de adentro: recorre desde `i + 1` y guarda la posición del menor. Después, el intercambio lo pone en su lugar.

Pista: Un for j in range(i + 1, len(lista)) con un if.

### py4-09 · Recursión

Resolvés problemas con funciones que se llaman a sí mismas, con un caso base que las hace terminar.

#### Tarjeta: Una función que se llama a sí misma

Una función **recursiva** se llama a sí misma con un problema más chico. La cuenta regresiva desde 3 es: mostrar 3 y hacer la cuenta regresiva desde 2.

Cada llamada espera a que termine la siguiente, como muñecas rusas que se abren una dentro de otra.

```python
def cuenta_regresiva(n):
    if n == 0:
        print("Despegue")
        return
    print(n)
    cuenta_regresiva(n - 1)

cuenta_regresiva(3)
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
def repetir(texto, n):
    if n == 0:
        return
    print(texto)
    repetir(texto, n - 1)

repetir("hola", 2)
```

- **[correcta]** `hola, hola`
- `hola`
- Nada
- Da un error

Explicación: Con 2 muestra `hola` y se llama con 1; con 1 lo muestra otra vez y se llama con 0, que corta. Sale dos veces.

Pista: Seguí las llamadas con 2, 1 y 0.

*Ejercicio, escribir código*

**2. Escribí `contar_hasta(n)`, recursiva, que muestre los números del 1 a `n`, en orden.**

Ya escrito al empezar:

```python
def contar_hasta(n):
    pass

contar_hasta(4)
```

Una solución:

```python
def contar_hasta(n):
    if n == 0:
        return
    contar_hasta(n - 1)
    print(n)

contar_hasta(4)
```

Tiene que mostrar:

```
1
2
3
4
```

Tiene que cumplir `contar_hasta\s*\(\s*n\s*-\s*1\s*\)`: Llamá a contar_hasta(n - 1) adentro de la función.

Explicación: Para que salgan en orden, primero se resuelve el problema más chico, del 1 a `n - 1`, y recién después se muestra `n`.

Pista: Primero llamá con n - 1 y después mostrá n.

#### Tarjeta: El caso base

Toda recursión necesita un **caso base**: un caso tan chico que se resuelve sin volver a llamarse, como `n == 0`. Sin él, la función se llama para siempre y Python la corta con `RecursionError`.

Además, cada llamada tiene que acercarse al caso base: por eso se llama con `exp - 1`.

```python
def potencia(base, exp):
    if exp == 0:
        return 1
    return base * potencia(base, exp - 1)

print(potencia(2, 10))
print(potencia(5, 0))
```

*Ejercicio, elegir*

**3. ¿Qué pasa al ejecutar este código?**

```python
def bajar(n):
    return bajar(n - 1)

print(bajar(3))
```

- **[correcta]** Da un error
- Muestra `0`
- Muestra `3`
- Muestra `-1`

Explicación: No hay caso base: `bajar` se llama con 2, 1, 0, -1 y sigue sin parar, hasta que Python la corta con `RecursionError`.

Pista: ¿Qué hace que la función deje de llamarse?

*Ejercicio, completar*

**4. Completá el caso base para que `suma_hasta(n)` sume los números de 1 a `n`.**

```python
def suma_hasta(n):
    if n == 0:
        return ___
    return n + suma_hasta(n - 1)

print(suma_hasta(4))
```

Piezas correctas, en orden: `0`. De más: `1`, `-1`, `None`.

Explicación: La suma de los números hasta 0 es 0. Desde ahí, cada llamada suma su número: 1, 2, 3 y 4 dan 10.

Pista: ¿Cuánto suman los números de 1 a 0?

#### Tarjeta: Factorial

El **factorial** de un número es la multiplicación de todos los números de 1 hasta él: el de 5 es 5 · 4 · 3 · 2 · 1, que da 120. Sirve para contar de cuántas formas se pueden ordenar cosas: 5 libros se ordenan de 120 maneras.

Con recursión se escribe tal cual se define: el factorial de n es n por el factorial de n - 1, y el de 0 es 1.

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

for n in range(6):
    print(n, factorial(n))
```

*Ejercicio, ordenar*

**5. Ordená las líneas para escribir el factorial con recursión y mostrar el de 4.**

Orden correcto:

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
print(factorial(4))
```

Explicación: Primero va el caso base, que corta, y después la llamada con `n - 1`. El `print` va al final, sin sangría, cuando la función ya está definida.

Pista: El caso base va antes de la llamada recursiva.

*Ejercicio, escribir código*

**6. Escribí `multiplicar(a, b)` con recursión y sin usar el signo de multiplicar: multiplicar por 0 da 0, y multiplicar por `b` es sumar `a` al resultado de multiplicar por `b - 1`.**

Ya escrito al empezar:

```python
def multiplicar(a, b):
    pass
```

Una solución:

```python
def multiplicar(a, b):
    if b == 0:
        return 0
    return a + multiplicar(a, b - 1)
```

Pruebas:

```python
assert multiplicar(3, 4) == 12, "3 por 4 es 12"
assert multiplicar(7, 0) == 0, "7 por 0 es 0"
assert multiplicar(0, 5) == 0, "0 por 5 es 0"
```

Tiene que cumplir `^(?![\s\S]*\*)`: No uses el signo de multiplicar.

Tiene que cumplir `multiplicar\s*\(\s*a\s*,\s*b\s*-\s*1\s*\)`: Llamá a multiplicar(a, b - 1) adentro de la función.

Explicación: El caso base es `b == 0`. Cada llamada suma `a` una vez y deja el resto a una llamada con `b - 1`.

Pista: El caso base es b == 0; después, a más multiplicar(a, b - 1).

#### Tarjeta: Sumar una lista con recursión

La recursión también sirve con listas: la suma de una lista es el primer elemento más la suma **del resto**. El caso base es la lista vacía, que suma 0.

`lista[1:]` es el resto: todo menos el primero. Cada llamada recibe una lista más corta, hasta llegar a la vacía.

```python
def sumar(lista):
    if not lista:
        return 0
    return lista[0] + sumar(lista[1:])

print(sumar([4, 8, 15]))
print(sumar([]))
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
def contar(lista):
    if not lista:
        return 0
    return 1 + contar(lista[1:])

print(contar(["a", "b", "c", "d"]))
```

- **[correcta]** `4`
- `3`
- `0`
- `abcd`

Explicación: Cada llamada suma 1 y sigue con el resto de la lista. Con cuatro elementos suma 1 cuatro veces, y la lista vacía suma 0.

Pista: ¿Cuántas veces se suma 1?

*Ejercicio, escribir código*

**8. Escribí `maximo(lista)` con recursión: el máximo de una lista de un elemento es ese elemento; si no, es el mayor entre el primero y el máximo del resto.**

Ya escrito al empezar:

```python
def maximo(lista):
    pass
```

Una solución:

```python
def maximo(lista):
    if len(lista) == 1:
        return lista[0]
    resto = maximo(lista[1:])
    if lista[0] > resto:
        return lista[0]
    return resto
```

Pruebas:

```python
assert maximo([3, 9, 4]) == 9, "el máximo de [3, 9, 4] es 9"
assert maximo([7]) == 7, "con un solo elemento es ese"
assert maximo([-5, -2, -8]) == -2, "con negativos es -2"
```

Tiene que cumplir `maximo\s*\(\s*lista\s*\[\s*1\s*:\s*\]\s*\)`: Llamá a maximo(lista[1:]) adentro de la función.

Explicación: El caso base es la lista de un elemento. Si no, se calcula el máximo del resto con recursión y se compara con el primero.

Pista: El caso base es len(lista) == 1.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Este código muestra `3`, `2` y `1`, en ese orden.**

```python
def mostrar(n):
    if n == 0:
        return
    mostrar(n - 1)
    print(n)

mostrar(3)
```

Respuesta: **Falso**

Explicación: El `print` está después de la llamada: cada llamada primero termina las más chicas y recién después muestra su número. Sale 1, 2 y 3.

Pista: ¿Qué pasa primero, la llamada o el print?

*Alternativo, escribir código*

**2. Escribí `escalera(n)`, recursiva, que muestre una línea con `n` signos `#`, después una con uno menos, y así hasta una con uno.**

Ya escrito al empezar:

```python
def escalera(n):
    pass

escalera(3)
```

Una solución:

```python
def escalera(n):
    if n == 0:
        return
    print("#" * n)
    escalera(n - 1)

escalera(3)
```

Tiene que mostrar:

```
###
##
#
```

Tiene que cumplir `escalera\s*\(\s*n\s*-\s*1\s*\)`: Llamá a escalera(n - 1) adentro de la función.

Explicación: Cada llamada muestra su línea y le deja el resto a una llamada con `n - 1`. Con 0 no hay nada más que mostrar.

Pista: Mostrá la línea y llamá a escalera(n - 1).

*Alternativo, elegir*

**3. ¿Qué le falta a esta función recursiva?**

```python
def sumar_hasta(n):
    return n + sumar_hasta(n - 1)
```

- **[correcta]** El caso base, que corta las llamadas
- Un print al final
- Un parámetro más
- Nada: está completa

Explicación: Sin caso base, `sumar_hasta` se llama para siempre con números cada vez más chicos, hasta que Python la corta con `RecursionError`.

Pista: ¿Cuándo deja de llamarse?

*Alternativo, escribir código*

**4. A `cuenta` le falta el caso base y nunca para. Agregalo para que con 0 muestre `Listo` y no siga.**

Ya escrito al empezar:

```python
def cuenta(n):
    print(n)
    cuenta(n - 1)

cuenta(3)
```

Una solución:

```python
def cuenta(n):
    if n == 0:
        print("Listo")
        return
    print(n)
    cuenta(n - 1)

cuenta(3)
```

Tiene que mostrar:

```
3
2
1
Listo
```

Explicación: El caso base va al principio: con 0 muestra `Listo` y el `return` corta, así no se llama con -1.

Pista: Un if n == 0 al principio, con un return.

*Alternativo, elegir*

**5. ¿Qué muestra este código?**

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(3) + factorial(2))
```

- **[correcta]** `8`
- `5`
- `6`
- `12`

Explicación: El factorial de 3 es 6 y el de 2 es 2. La suma da 8.

Pista: Calculá cada factorial por separado.

*Alternativo, escribir código*

**6. Escribí `digitos(n)` con recursión, que cuente cuántos dígitos tiene un número positivo: si es menor que 10 tiene 1, y si no, tiene 1 más que `n // 10`.**

Ya escrito al empezar:

```python
def digitos(n):
    pass
```

Una solución:

```python
def digitos(n):
    if n < 10:
        return 1
    return 1 + digitos(n // 10)
```

Pruebas:

```python
assert digitos(7) == 1, "7 tiene 1 dígito"
assert digitos(2026) == 4, "2026 tiene 4 dígitos"
assert digitos(100000) == 6, "100000 tiene 6 dígitos"
```

Tiene que cumplir `digitos\s*\(\s*n\s*//\s*10\s*\)`: Llamá a digitos(n // 10) adentro de la función.

Explicación: `n // 10` le saca la última cifra al número. Cada llamada cuenta una cifra, hasta que queda un número de una sola.

Pista: El caso base es n < 10.

*Alternativo, completar*

**7. Completá para que la función sume el resto de la lista.**

```python
def sumar(lista):
    if not lista:
        return 0
    return lista[0] + sumar(lista[___])

print(sumar([5, 10, 20]))
```

Piezas correctas, en orden: `1:`. De más: `0`, `1`, `:1`.

Explicación: `lista[1:]` es todo menos el primero, así que cada llamada recibe una lista más corta.

Pista: Hace falta una rebanada que deje afuera el primero.

*Alternativo, escribir código*

**8. Escribí `invertir(texto)` con recursión: un texto vacío queda igual; si no, es la inversión del resto más la primera letra.**

Ya escrito al empezar:

```python
def invertir(texto):
    pass
```

Una solución:

```python
def invertir(texto):
    if texto == "":
        return ""
    return invertir(texto[1:]) + texto[0]
```

Pruebas:

```python
assert invertir("sol") == "los", "sol al revés es los"
assert invertir("") == "", "un texto vacío queda vacío"
assert invertir("a") == "a", "una letra queda igual"
```

Tiene que cumplir `invertir\s*\(\s*texto\s*\[\s*1\s*:\s*\]\s*\)`: Llamá a invertir(texto[1:]) adentro de la función.

Explicación: La primera letra pasa al final, y el resto se invierte con la misma función, hasta llegar al texto vacío.

Pista: El caso base es el texto vacío.

## Unidad: Programas completos

### py4-10 · Expresiones regulares

Buscás patrones en un texto: números, fechas y códigos, y revisás que un dato tenga la forma correcta.

#### Tarjeta: Buscar un patrón

Una **expresión regular** es un patrón para buscar en un texto. El módulo `re` las maneja: `re.search(patrón, texto)` busca el patrón y devuelve un resultado, o `None` si no lo encuentra. Con `.group()` se ve lo que encontró.

Los patrones se escriben con una `r` adelante, como `r"Salta"`, para que Python no toque las barras invertidas que vas a usar después.

```python
import re

mensaje = "Llego a las 18 hs a Salta"
resultado = re.search(r"Salta", mensaje)
print(resultado is not None)
print(resultado.group())
print(re.search(r"Jujuy", mensaje))
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
import re
print(re.search(r"mate", "Tomamos mate con facturas") is None)
```

- **[correcta]** `False`
- `True`
- `mate`
- Da un error

Explicación: `re.search` encuentra `mate` en el texto y devuelve un resultado, no `None`. Por eso `is None` da `False`.

Pista: ¿Está la palabra mate en el texto?

*Ejercicio, escribir código*

**2. Mostrá solo los mensajes de `mensajes` que dicen `urgente`, usando `re.search`.**

Ya escrito al empezar:

```python
import re

mensajes = ["Pago urgente de la luz", "Cumple de Ana", "Turno urgente", "Recordatorio"]
```

Una solución:

```python
import re

mensajes = ["Pago urgente de la luz", "Cumple de Ana", "Turno urgente", "Recordatorio"]
for m in mensajes:
    if re.search(r"urgente", m):
        print(m)
```

Tiene que mostrar:

```
Pago urgente de la luz
Turno urgente
```

Tiene que cumplir `re\.search\s*\(`: Usá re.search().

Explicación: Un resultado de `re.search` cuenta como verdadero en un `if`, y `None` como falso. Así se filtran los mensajes.

Pista: Un for y un if con re.search.

#### Tarjeta: Dígitos y repeticiones

Lo útil de los patrones son los símbolos especiales. `\d` es cualquier dígito, `+` significa "uno o más del anterior", y `{4}` significa "exactamente 4 veces".

Así, `\d+` encuentra un número de cualquier largo, y `\d{4}`, cuatro dígitos seguidos, como un año. El resto del patrón se busca tal cual: `\d+:\d+` encuentra una hora.

```python
import re

texto = "Sala 7, turno 14:30, año 2026"
print(re.search(r"\d+", texto).group())
print(re.search(r"\d{4}", texto).group())
print(re.search(r"\d+:\d+", texto).group())
```

*Ejercicio, unir con flechas*

**3. Uní cada patrón con lo que encuentra primero en el texto "Sala 12, año 2026".**

- `\d` con 1
- `\d+` con 12
- `\d{4}` con 2026
- `Sala \d+` con Sala 12

Explicación: `\d` es un solo dígito, `\d+` todos los dígitos seguidos que encuentre primero, y `\d{4}` necesita cuatro seguidos, que recién aparecen en el año.

Pista: Contá cuántos dígitos pide cada patrón.

*Ejercicio, escribir código*

**4. Usá `re.search` para encontrar el año, cuatro dígitos seguidos, en `texto`, y mostralo.**

Ya escrito al empezar:

```python
import re

texto = "La ruta 40 se inauguró en 1935 y cruza 11 provincias"
```

Una solución:

```python
import re

texto = "La ruta 40 se inauguró en 1935 y cruza 11 provincias"
print(re.search(r"\d{4}", texto).group())
```

Tiene que mostrar:

```
1935
```

Tiene que cumplir `re\.search\s*\(`: Usá re.search().

Explicación: Con `\d+` saldría el 40, el primer número. `\d{4}` exige cuatro dígitos seguidos, así que salta al año.

Pista: Usá el patrón con {4} y .group().

#### Tarjeta: Encontrar todos con findall

`re.search` se queda con la primera coincidencia. `re.findall(patrón, texto)` devuelve una **lista con todas**, como textos.

Sirve para sacar todos los números de un mensaje o todos los precios de un ticket. Para sumarlos, hay que convertirlos con `int`.

```python
import re

ticket = "Pan 450, leche 1200, yerba 2300"
precios = re.findall(r"\d+", ticket)
print(precios)
print(sum([int(p) for p in precios]))
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
import re
print(re.findall(r"\d+", "3 cafés y 12 medialunas"))
```

- **[correcta]** `['3', '12']`
- `[3, 12]`
- `['3', '1', '2']`
- `['312']`

Explicación: `\d+` toma cada número entero, con todos sus dígitos seguidos, y `findall` los devuelve como textos.

Pista: findall devuelve textos.

*Ejercicio, escribir código*

**6. Sumá todos los montos que aparecen en `resumen` usando `re.findall`, y mostrá el total.**

Ya escrito al empezar:

```python
import re

resumen = "Luz 30000, gas 12500, internet 18000, agua 9500"
```

Una solución:

```python
import re

resumen = "Luz 30000, gas 12500, internet 18000, agua 9500"
montos = re.findall(r"\d+", resumen)
print(sum([int(m) for m in montos]))
```

Tiene que mostrar:

```
70000
```

Tiene que cumplir `findall`: Usá re.findall().

Explicación: `findall` da la lista de montos como textos. Cada uno se convierte con `int` antes de sumar.

Pista: Usá findall con \d+ y convertí cada monto con int.

#### Tarjeta: Validar un dato

Para revisar que un dato tenga **exactamente** una forma, se usa `re.fullmatch`: exige que el patrón cubra todo el texto, no solo una parte.

Un DNI de 8 dígitos se valida con `\d{8}`. Con `re.search`, `"30111222abc"` pasaría, porque adentro tiene 8 dígitos; con `fullmatch`, no.

```python
import re

def dni_valido(texto):
    return re.fullmatch(r"\d{8}", texto) is not None

for dato in ["30111222", "3011122", "30111222abc", "30.111.222"]:
    print(dato, dni_valido(dato))
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
import re
codigo = "AB1234"
print(re.search(r"\d{4}", codigo) is not None, re.fullmatch(r"\d{4}", codigo) is not None)
```

- **[correcta]** `True False`
- `True True`
- `False False`
- `False True`

Explicación: `search` encuentra los cuatro dígitos adentro de `AB1234`. `fullmatch` pide que todo el texto sean cuatro dígitos, y las letras lo impiden.

Pista: ¿El texto entero son cuatro dígitos?

*Ejercicio, escribir código*

**8. Escribí `cp_valido(texto)`, que devuelva `True` si el texto es un código postal de 4 dígitos, como `4000`, y `False` si no.**

Ya escrito al empezar:

```python
import re

def cp_valido(texto):
    pass
```

Una solución:

```python
import re

def cp_valido(texto):
    return re.fullmatch(r"\d{4}", texto) is not None
```

Pruebas:

```python
assert cp_valido("4000") == True, "4000 es un código postal válido"
assert cp_valido("400") == False, "400 tiene 3 dígitos"
assert cp_valido("40000") == False, "40000 tiene 5 dígitos"
assert cp_valido("T4000") == False, "T4000 tiene una letra"
```

Explicación: `fullmatch` con `\d{4}` acepta solo textos de exactamente cuatro dígitos: ni tres, ni cinco, ni con letras.

Pista: Usá re.fullmatch y compará con None.

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para buscar `tarjeta` en el texto.**

```python
import re
if re.___(r"tarjeta", "Pago con tarjeta"):
    print("Pagó con tarjeta")
else:
    print("Pagó de otra forma")
```

Piezas correctas, en orden: `search`. De más: `fullmatch`, `print`, `group`.

Explicación: `re.search` busca el patrón en cualquier parte del texto. `fullmatch` pediría que el texto entero fuera `tarjeta`.

Pista: ¿Qué función busca en cualquier parte?

*Alternativo, escribir código*

**2. Escribí `menciona_pago(texto)`, que devuelva `True` si el texto contiene la palabra `pago` y `False` si no, usando `re.search`.**

Ya escrito al empezar:

```python
import re

def menciona_pago(texto):
    pass
```

Una solución:

```python
import re

def menciona_pago(texto):
    return re.search(r"pago", texto) is not None
```

Pruebas:

```python
assert menciona_pago("Recordá el pago de la luz") == True, "el texto menciona pago"
assert menciona_pago("Cumple de Ana") == False, "el texto no menciona pago"
```

Tiene que cumplir `re\.search\s*\(`: Usá re.search().

Explicación: `re.search` devuelve un resultado o `None`. Comparando con `None` se obtiene `True` o `False`.

Pista: Devolvé re.search(...) is not None.

*Alternativo, elegir*

**3. ¿Qué encuentra `\d{3}` primero en `"Llamá al 4512-889"`?**

- **[correcta]** `451`
- `4512`
- `889`
- `45`

Explicación: Busca tres dígitos seguidos desde el principio: los primeros que aparecen son `451`, dentro de `4512`.

Pista: Mirá desde la izquierda.

*Alternativo, escribir código*

**4. Mostrá la hora de `aviso`, escrita con dos dígitos, dos puntos y dos dígitos, usando `re.search`.**

Ya escrito al empezar:

```python
import re

aviso = "El turno 3 es a las 09:45 en el consultorio 12"
```

Una solución:

```python
import re

aviso = "El turno 3 es a las 09:45 en el consultorio 12"
print(re.search(r"\d{2}:\d{2}", aviso).group())
```

Tiene que mostrar:

```
09:45
```

Tiene que cumplir `re\.search\s*\(`: Usá re.search().

Explicación: El patrón pide dos dígitos, los dos puntos tal cual y otros dos dígitos. El 3 y el 12 no tienen dos puntos, así que no coinciden.

Pista: Usá \d{2}:\d{2}.

*Alternativo, elegir*

**5. ¿Qué muestra este código?**

```python
import re
print(len(re.findall(r"a", "banana")))
```

- **[correcta]** `3`
- `1`
- `6`
- `['a']`

Explicación: `findall` encuentra las tres letras `a` de banana, y `len` cuenta cuántas son.

Pista: Contá las a de banana.

*Alternativo, escribir código*

**6. Con `re.findall`, mostrá la lista de todas las horas de `agenda`, escritas con dos dígitos, dos puntos y dos dígitos.**

Ya escrito al empezar:

```python
import re

agenda = "Dentista 09:30, almuerzo 13:00, clase 18:45"
```

Una solución:

```python
import re

agenda = "Dentista 09:30, almuerzo 13:00, clase 18:45"
print(re.findall(r"\d{2}:\d{2}", agenda))
```

Tiene que mostrar:

```
['09:30', '13:00', '18:45']
```

Tiene que cumplir `findall`: Usá re.findall().

Explicación: El mismo patrón de la hora, con `findall`, devuelve todas las coincidencias en una lista.

Pista: Usá findall con \d{2}:\d{2}.

*Alternativo, verdadero o falso*

**7. Con el patrón `\d{8}` y el texto `"DNI 30111222"`, `re.search` encuentra algo, pero `re.fullmatch`, no.**

Respuesta: **Verdadero**

Explicación: `search` encuentra los 8 dígitos adentro del texto. `fullmatch` pide que todo el texto sean 8 dígitos, y `DNI ` lo impide.

Pista: ¿El texto entero son ocho dígitos?

*Alternativo, escribir código*

**8. Escribí `patente_valida(texto)`, que valide patentes como `AB123CD`: dos letras mayúsculas, tres dígitos y dos letras mayúsculas. Una letra mayúscula se escribe `[A-Z]`.**

Ya escrito al empezar:

```python
import re

def patente_valida(texto):
    pass
```

Una solución:

```python
import re

def patente_valida(texto):
    return re.fullmatch(r"[A-Z]{2}\d{3}[A-Z]{2}", texto) is not None
```

Pruebas:

```python
assert patente_valida("AB123CD") == True, "AB123CD es válida"
assert patente_valida("ab123cd") == False, "tiene que estar en mayúsculas"
assert patente_valida("AB1234CD") == False, "tiene 4 dígitos"
assert patente_valida("XAB123CD") == False, "tiene una letra de más"
```

Explicación: `[A-Z]{2}` son dos letras mayúsculas y `\d{3}`, tres dígitos. Con `fullmatch` no se acepta nada de más.

Pista: Combiná [A-Z]{2}, \d{3} y [A-Z]{2} con fullmatch.

### py4-11 · Organizar un programa

Ordenás un programa como lo hacen los profesionales: una función main, constantes con nombre y nombres que se entienden.

#### Tarjeta: Una función main

Un programa grande se organiza en funciones, y una de ellas, por costumbre llamada `main`, **arranca todo**: lee los datos, llama a las demás y muestra el resultado.

Así, leyendo `main` se entiende de un vistazo qué hace el programa, y cada parte se puede probar por separado.

```python
def leer_gastos():
    return [45000, 30000, 12000]

def calcular_total(gastos):
    return sum(gastos)

def mostrar(total):
    print(f"Gastaste ${total} este mes")

def main():
    gastos = leer_gastos()
    total = calcular_total(gastos)
    mostrar(total)

main()
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
def saludar():
    print("Hola")

def main():
    print("Empieza")
    saludar()

print("Antes")
```

- **[correcta]** `Antes`
- `Empieza, Hola, Antes`
- `Antes, Empieza, Hola`
- Nada

Explicación: Definir `main` no la ejecuta: falta llamarla con `main()`. Solo corre el `print` de la última línea.

Pista: ¿Alguien llama a main?

*Ejercicio, escribir código*

**2. Escribí `main()` para que lea las notas, calcule el promedio y lo muestre con las funciones que ya están. Después llamala.**

Ya escrito al empezar:

```python
def leer_notas():
    return [8, 6, 10]

def promedio(notas):
    return sum(notas) / len(notas)

def mostrar(valor):
    print("Promedio:", valor)
```

Una solución:

```python
def leer_notas():
    return [8, 6, 10]

def promedio(notas):
    return sum(notas) / len(notas)

def mostrar(valor):
    print("Promedio:", valor)

def main():
    notas = leer_notas()
    p = promedio(notas)
    mostrar(p)

main()
```

Tiene que mostrar:

```
Promedio: 8.0
```

Tiene que cumplir `def\s+main\s*\(`: Definí la función main.

Explicación: `main` solo coordina: pide los datos, los pasa a la función que calcula y le da el resultado a la que muestra.

Pista: Llamá a las tres funciones en orden y después a main().

#### Tarjeta: Arrancar solo al ejecutar el archivo

Un archivo de Python se puede **ejecutar** o **importar** desde otro programa. Para que `main()` corra solo cuando se ejecuta el archivo, se la llama adentro de `if __name__ == "__main__":`.

Al ejecutar el archivo, `__name__` vale `"__main__"` y el programa arranca. Al importarlo, no: el otro programa usa sus funciones sin que se ejecute todo. En la app, tus programas siempre se ejecutan.

```python
def main():
    print("Arranca el programa")

print(__name__)

if __name__ == "__main__":
    main()
```

*Ejercicio, completar*

**3. Completá para que `main` arranque solo cuando se ejecuta el archivo.**

```python
def main():
    print("Arranca")

if __name__ == ___:
    main()
```

Piezas correctas, en orden: `"__main__"`. De más: `"main"`, `__main__`, `main`.

Explicación: Al ejecutar el archivo, `__name__` vale el texto `"__main__"`, con comillas. Sin comillas, Python buscaría una variable con ese nombre.

Pista: Es un texto, con guiones bajos a los dos lados.

*Ejercicio, elegir*

**4. ¿Qué vale `__name__` cuando ejecutás un archivo directamente?**

- **[correcta]** `"__main__"`
- El nombre del archivo
- `None`
- `"main"`

Explicación: Al ejecutarlo, vale `"__main__"`. El nombre del archivo es lo que vale cuando se lo importa desde otro programa.

Pista: Mirá lo que mostró la tarjeta.

#### Tarjeta: Constantes con mayúsculas

Los valores fijos del programa, como el IVA o un límite, se guardan en **constantes**: variables con el nombre en mayúsculas, escritas arriba de todo.

Python no impide cambiarlas, pero las mayúsculas avisan que no se tocan. Y si el valor cambia, se cambia en un solo lugar.

```python
IVA = 0.21
ENVIO_GRATIS_DESDE = 20000

def total_con_iva(neto):
    return neto + neto * IVA

def costo_envio(total):
    if total >= ENVIO_GRATIS_DESDE:
        return 0
    return 1500

total = total_con_iva(18000)
print(total, costo_envio(total))
```

*Ejercicio, elegir*

**5. ¿Qué ventaja tiene guardar el 0.21 del IVA en una constante `IVA`?**

- **[correcta]** Si el porcentaje cambia, se cambia en un solo lugar
- El programa corre más rápido
- Python no deja que nadie la cambie
- Ocupa menos memoria

Explicación: El valor se escribe una sola vez y se usa en todos lados por su nombre. Python sí deja cambiarla: las mayúsculas son un aviso para quien lee.

Pista: ¿Qué pasa si sube el IVA?

*Ejercicio, escribir código*

**6. Pasá los números fijos a dos constantes, `PRECIO_ENTRADA` con 5000 y `DESCUENTO_JUBILADO` con 50, y usalas en la función en lugar de los números.**

Ya escrito al empezar:

```python
def precio(jubilado):
    if jubilado:
        return 5000 - 5000 * 50 // 100
    return 5000

print(precio(True), precio(False))
```

Una solución:

```python
PRECIO_ENTRADA = 5000
DESCUENTO_JUBILADO = 50

def precio(jubilado):
    if jubilado:
        return PRECIO_ENTRADA - PRECIO_ENTRADA * DESCUENTO_JUBILADO // 100
    return PRECIO_ENTRADA

print(precio(True), precio(False))
```

Tiene que mostrar:

```
2500 5000
```

Pruebas:

```python
assert PRECIO_ENTRADA == 5000 and DESCUENTO_JUBILADO == 50, "las constantes tendrían que valer 5000 y 50"
```

Tiene que cumplir `^(?![\s\S]*\b5000\b[\s\S]*\b5000\b)`: Escribí el 5000 una sola vez, en la constante.

Explicación: Con las constantes arriba, el 5000 se escribe una sola vez. Si sube la entrada, se cambia una línea.

Pista: Definí las constantes arriba y reemplazá cada número por su nombre.

#### Tarjeta: Nombres claros

Un buen nombre ahorra comentarios: `precio_con_descuento` dice qué hace; `f` no. Las funciones se nombran con lo que hacen y las variables, con lo que guardan.

En Python se escribe en minúsculas con guiones bajos, como `total_mensual`. Acá las dos funciones hacen lo mismo, pero solo una se entiende sin leerla por dentro.

```python
def f(a, b):
    return a - a * b / 100

def precio_con_descuento(precio, porcentaje):
    return precio - precio * porcentaje / 100

print(f(2000, 10))
print(precio_con_descuento(2000, 10))
```

*Ejercicio, elegir*

**7. ¿Cuál es el mejor nombre para una función que revisa si un email tiene arroba?**

- **[correcta]** `tiene_arroba`
- `f`
- `hacer`
- `Email1`

Explicación: `tiene_arroba` dice qué revisa y suena a pregunta de sí o no, como lo que devuelve. Los otros no dicen nada de lo que hace.

Pista: ¿Cuál se entiende sin leer la función?

*Ejercicio, escribir código*

**8. Cambiá los nombres poco claros: la función se tiene que llamar `promedio`, y sus parámetros, `suma` y `cantidad`. El resultado tiene que ser el mismo.**

Ya escrito al empezar:

```python
def f(a, b):
    return a / b

print(f(24, 3))
```

Una solución:

```python
def promedio(suma, cantidad):
    return suma / cantidad

print(promedio(24, 3))
```

Tiene que mostrar:

```
8.0
```

Pruebas:

```python
import inspect
assert promedio(10, 4) == 2.5, "promedio(10, 4) tendría que dar 2.5"
assert list(inspect.signature(promedio).parameters) == ["suma", "cantidad"], "los parámetros tendrían que llamarse suma y cantidad"
```

Explicación: Hay que cambiar cada nombre en todos los lugares donde aparece: en la definición, adentro de la función y en la llamada.

Pista: Cambiá f, a y b en todas las líneas.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Definir una función `main` alcanza para que el programa arranque.**

Respuesta: **Falso**

Explicación: Definirla solo la deja lista. El programa arranca cuando alguien la llama con `main()`.

Pista: ¿Qué hace falta para que una función se ejecute?

*Alternativo, escribir código*

**2. Escribí `main()`, que use `es_bisiesto` para mostrar los años bisiestos de 2020 a 2030, uno por línea, y llamala al final.**

Ya escrito al empezar:

```python
def es_bisiesto(anio):
    return anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0)
```

Una solución:

```python
def es_bisiesto(anio):
    return anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0)

def main():
    for anio in range(2020, 2031):
        if es_bisiesto(anio):
            print(anio)

main()
```

Tiene que mostrar:

```
2020
2024
2028
```

Tiene que cumplir `def\s+main\s*\(`: Definí la función main.

Explicación: `main` recorre los años y le pregunta a `es_bisiesto` por cada uno. La función que decide ya existía: `main` solo la usa.

Pista: Un for con range(2020, 2031) adentro de main.

*Alternativo, elegir*

**3. ¿Qué muestra este código?**

```python
def main():
    print("Programa")

if __name__ == "__main__":
    main()
print("Fin")
```

- **[correcta]** `Programa, Fin`
- `Fin`
- `Programa`
- Nada

Explicación: Al ejecutar el archivo, `__name__` vale `"__main__"`, así que `main()` corre. Después sigue la última línea, que está afuera del `if`.

Pista: ¿Se cumple la condición del if?

*Alternativo, escribir código*

**4. Hacé que `main()` se llame solo cuando el archivo se ejecuta, adentro de `if __name__ == "__main__":`.**

Ya escrito al empezar:

```python
def main():
    print("Calculando")

main()
```

Una solución:

```python
def main():
    print("Calculando")

if __name__ == "__main__":
    main()
```

Tiene que mostrar:

```
Calculando
```

Tiene que cumplir `if\s+__name__\s*==\s*["\']__main__["\']\s*:`: Llamá a main() adentro del if que pregunta por __name__.

Explicación: La llamada pasa adentro del `if`, con sangría. Al ejecutar el archivo se cumple la condición y el programa arranca igual.

Pista: Mové main() adentro del if, con sangría.

*Alternativo, completar*

**5. Completá con el nombre de la constante.**

```python
LIMITE = 3

intentos = 0
while intentos < ___:
    intentos += 1
print("Intentos:", intentos)
```

Piezas correctas, en orden: `LIMITE`. De más: `limite`, `Limite`, `LIMITE()`.

Explicación: Python distingue mayúsculas de minúsculas: la constante se llama `LIMITE`, todo en mayúsculas.

Pista: Escribila tal cual se definió.

*Alternativo, escribir código*

**6. Agregá arriba de todo la constante `MINIMO_APROBACION` con el valor 6, y usala en `aprobo` en lugar del número.**

Ya escrito al empezar:

```python
def aprobo(nota):
    return nota >= 6

print(aprobo(7), aprobo(5))
```

Una solución:

```python
MINIMO_APROBACION = 6

def aprobo(nota):
    return nota >= MINIMO_APROBACION

print(aprobo(7), aprobo(5))
```

Tiene que mostrar:

```
True False
```

Pruebas:

```python
assert MINIMO_APROBACION == 6, "MINIMO_APROBACION tendría que valer 6"
```

Tiene que cumplir `nota\s*>=\s*MINIMO_APROBACION`: Usá la constante en la comparación.

Explicación: Con la constante, el 6 tiene un nombre que explica qué es, y si cambia la nota mínima se toca una sola línea.

Pista: Definí la constante y reemplazá el 6.

*Alternativo, unir con flechas*

**7. Uní cada línea con un mejor nombre para su variable.**

- `t = sum(gastos)` con total_gastos
- `n = len(alumnos)` con cantidad_alumnos
- `ok = monto <= saldo` con alcanza_el_saldo
- `d = fin - inicio` con duracion

Explicación: Cada nombre bueno dice qué guarda la variable, así se entiende la línea sin mirar el resto del programa.

Pista: Mirá qué calcula cada línea.

*Alternativo, escribir código*

**8. Renombrá la variable `x` por `total_compras`, sin cambiar lo que muestra el programa.**

Ya escrito al empezar:

```python
compras = [1200, 450, 3800]
x = 0
for c in compras:
    x += c
print(x)
```

Una solución:

```python
compras = [1200, 450, 3800]
total_compras = 0
for c in compras:
    total_compras += c
print(total_compras)
```

Tiene que mostrar:

```
5450
```

Pruebas:

```python
assert total_compras == 5450, "total_compras tendría que valer 5450"
```

Tiene que cumplir `^(?![\s\S]*\bx\b)`: Cambiá todas las x por total_compras.

Explicación: El nombre se cambia en todas las líneas donde aparece. Si queda una sola `x`, Python da `NameError`.

Pista: La x aparece en cuatro lugares.

### py4-12 · Proyecto final

Armás un programa completo, un resumen de gastos del mes, y ves cómo seguir aprendiendo después del curso.

#### Tarjeta: Un programa con todo

Para cerrar, vas a armar un programa completo: un **resumen de gastos** del mes. Lee un archivo CSV, suma por rubro, ordena de mayor a menor y muestra un informe prolijo.

Usa casi todo lo que aprendiste: archivos, diccionarios, funciones, ordenamiento, pruebas y un `main` que lo arranca. Se arma por partes, probando cada una. Esta es la primera: agrupar por rubro.

```python
GASTOS = [("super", 45000), ("luz", 30000), ("super", 12000), ("nafta", 25000)]

def por_rubro(gastos):
    totales = {}
    for rubro, monto in gastos:
        totales[rubro] = totales.get(rubro, 0) + monto
    return totales

def main():
    totales = por_rubro(GASTOS)
    for rubro, total in sorted(totales.items(), key=lambda r: -r[1]):
        print(f"{rubro:<8}{total:>8}")

main()
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
def por_rubro(gastos):
    totales = {}
    for rubro, monto in gastos:
        totales[rubro] = totales.get(rubro, 0) + monto
    return totales

print(por_rubro([("luz", 100), ("luz", 50), ("gas", 30)]))
```

- **[correcta]** `{'luz': 150, 'gas': 30}`
- `{'luz': 50, 'gas': 30}`
- `{'luz': 100, 'gas': 30}`
- `180`

Explicación: Los dos gastos de luz se acumulan en la misma clave: 100 más 50. El gas tiene uno solo.

Pista: ¿Qué pasa con la clave luz la segunda vez?

*Ejercicio, escribir código*

**2. Escribí `mas_alto(gastos)`, que devuelva la tupla del gasto de mayor monto.**

Ya escrito al empezar:

```python
def mas_alto(gastos):
    pass
```

Una solución:

```python
def mas_alto(gastos):
    return max(gastos, key=lambda g: g[1])
```

Pruebas:

```python
g = [("luz", 30000), ("super", 45000), ("nafta", 25000)]
assert mas_alto(g) == ("super", 45000), "el gasto más alto es el del super"
assert mas_alto([("gas", 10)]) == ("gas", 10), "con un solo gasto, es ese"
```

Explicación: `max` con `key` compara los montos, que están en la posición 1, y devuelve la tupla entera.

Pista: Usá max con key=lambda g: g[1].

#### Tarjeta: Leer los datos de un archivo

Los datos reales vienen de afuera, por ejemplo de un CSV exportado del banco. `leer_gastos` abre el archivo, saltea el encabezado y devuelve una lista de tuplas `(rubro, monto)` con el monto ya convertido a número.

Si el archivo no existe, devuelve una lista vacía en lugar de cortar el programa.

```python
with open("gastos.csv", "w") as f:
    f.write("fecha,rubro,monto\n01/12,super,45000\n03/12,luz,30000\n")

def leer_gastos(nombre):
    try:
        with open(nombre) as f:
            f.readline()
            gastos = []
            for linea in f:
                fecha, rubro, monto = linea.strip().split(",")
                gastos.append((rubro, int(monto)))
            return gastos
    except FileNotFoundError:
        return []

print(leer_gastos("gastos.csv"))
print(leer_gastos("otro.csv"))
```

*Ejercicio, elegir*

**3. ¿Por qué `leer_gastos` hace `f.readline()` antes del `for`?**

- **[correcta]** Para saltear la línea de encabezados
- Para leer el último gasto
- Para cerrar el archivo
- Para contar las líneas

Explicación: La primera línea tiene los nombres de las columnas. Si no se saltea, `int("monto")` da `ValueError`.

Pista: ¿Qué tiene la primera línea del CSV?

*Ejercicio, escribir código*

**4. Completá `leer_gastos` para que devuelva la lista de tuplas `(rubro, monto)` del archivo, con el monto como número, y una lista vacía si el archivo no existe.**

Ya escrito al empezar:

```python
def leer_gastos(nombre):
    pass

print(leer_gastos("gastos.csv"))
```

Archivo `gastos.csv`:

```
fecha,rubro,monto
01/12,super,45000
03/12,luz,30000
07/12,super,12000
09/12,nafta,25000

```

Una solución:

```python
def leer_gastos(nombre):
    try:
        with open(nombre) as f:
            f.readline()
            gastos = []
            for linea in f:
                fecha, rubro, monto = linea.strip().split(",")
                gastos.append((rubro, int(monto)))
            return gastos
    except FileNotFoundError:
        return []

print(leer_gastos("gastos.csv"))
```

Tiene que mostrar:

```
[('super', 45000), ('luz', 30000), ('super', 12000), ('nafta', 25000)]
```

Pruebas:

```python
assert leer_gastos("no_existe.csv") == [], "si el archivo no existe tendría que devolver una lista vacía"
```

Explicación: Se saltea el encabezado, se parte cada fila y se guarda una tupla con el monto convertido. El `except` cubre el archivo que no existe.

Pista: Usá try, with open, readline, split e int.

#### Tarjeta: Calcular y mostrar un resumen

Con los datos en una lista, el resto son funciones chicas: `por_rubro` agrupa con un diccionario, `sorted` ordena de mayor a menor, y un `for` muestra cada rubro con su porcentaje del total.

Cada función se prueba sola con `assert` antes de juntarlas.

```python
def por_rubro(gastos):
    totales = {}
    for rubro, monto in gastos:
        totales[rubro] = totales.get(rubro, 0) + monto
    return totales

def informe(totales):
    total = sum(totales.values())
    for rubro, monto in sorted(totales.items(), key=lambda r: r[1], reverse=True):
        print(f"{rubro}: ${monto} ({round(monto * 100 / total)} %)")
    print(f"Total: ${total}")

gastos = [("super", 45000), ("luz", 30000), ("super", 12000), ("nafta", 25000)]
assert por_rubro([("a", 1), ("a", 2)]) == {"a": 3}
informe(por_rubro(gastos))
```

*Ejercicio, completar*

**5. Completá para recorrer el diccionario de totales de mayor a menor.**

```python
totales = {"luz": 30000, "super": 57000, "nafta": 25000}
for rubro, monto in sorted(totales.___(), key=lambda r: r[1], ___=True):
    print(rubro, monto)
```

Piezas correctas, en orden: `items`, `reverse`. De más: `keys`, `values`, `key`.

Explicación: `items()` da cada rubro con su total, y `reverse=True` ordena de mayor a menor.

Pista: Hacen falta las claves y los valores juntos.

*Ejercicio, escribir código*

**6. Escribí `porcentajes(totales)`, que devuelva un diccionario con el porcentaje de cada rubro sobre el total, redondeado con `round`.**

Ya escrito al empezar:

```python
def porcentajes(totales):
    pass
```

Una solución:

```python
def porcentajes(totales):
    total = sum(totales.values())
    return {rubro: round(monto * 100 / total) for rubro, monto in totales.items()}
```

Pruebas:

```python
assert porcentajes({"super": 57000, "luz": 30000, "nafta": 25000}) == {"super": 51, "luz": 27, "nafta": 22}, "los porcentajes tendrían que ser 51, 27 y 22"
assert porcentajes({"gas": 500}) == {"gas": 100}, "un solo rubro es el 100 %"
```

Explicación: Primero se calcula el total y después, para cada rubro, qué parte del total representa. Una comprensión arma el diccionario en una línea.

Pista: Calculá el total con sum(totales.values()).

#### Tarjeta: Cómo seguir aprendiendo

Terminaste el curso: ya escribís programas completos. Para seguir, lo mejor es **practicar con algo tuyo**: automatizar una cuenta, ordenar tus gastos o armar un juego chico.

Si querés sumar un certificado de afuera, estos cursos son gratuitos y lo dan al aprobar: la certificación de Python de freeCodeCamp (freecodecamp.org), el curso de Python de la Universidad de Helsinki (mooc.fi), CS50P de la Universidad de Harvard (cs50.harvard.edu/python) y Python Essentials de Cisco y el Python Institute (pythoninstitute.org).

Y al terminar este nivel, Sendero te da la constancia del curso completo.

*Ejercicio, elegir*

**7. ¿Cuál es la mejor forma de seguir aprendiendo a programar después del curso?**

- **[correcta]** Armar programas propios que resuelvan algo real
- Releer las lecciones sin escribir código
- Memorizar todas las funciones de Python
- Esperar a tener una idea perfecta para empezar

Explicación: Programar se aprende programando. Un proyecto propio obliga a combinar lo aprendido y a buscar lo que falta.

Pista: ¿Cómo aprendiste en este curso?

*Ejercicio, escribir código*

**8. Armá el programa final: escribí `main()` para que lea `gastos.csv` con `leer_gastos`, agrupe con `por_rubro` y muestre el resumen con `informe`. Arrancalo adentro de `if __name__ == "__main__":`.**

Ya escrito al empezar:

```python
def leer_gastos(nombre):
    try:
        with open(nombre) as f:
            f.readline()
            gastos = []
            for linea in f:
                fecha, rubro, monto = linea.strip().split(",")
                gastos.append((rubro, int(monto)))
            return gastos
    except FileNotFoundError:
        return []

def por_rubro(gastos):
    totales = {}
    for rubro, monto in gastos:
        totales[rubro] = totales.get(rubro, 0) + monto
    return totales

def informe(totales):
    total = sum(totales.values())
    for rubro, monto in sorted(totales.items(), key=lambda r: r[1], reverse=True):
        print(f"{rubro}: ${monto} ({round(monto * 100 / total)} %)")
    print(f"Total: ${total}")
```

Archivo `gastos.csv`:

```
fecha,rubro,monto
01/12,super,45000
03/12,luz,30000
07/12,super,12000
09/12,nafta,25000

```

Una solución:

```python
def leer_gastos(nombre):
    try:
        with open(nombre) as f:
            f.readline()
            gastos = []
            for linea in f:
                fecha, rubro, monto = linea.strip().split(",")
                gastos.append((rubro, int(monto)))
            return gastos
    except FileNotFoundError:
        return []

def por_rubro(gastos):
    totales = {}
    for rubro, monto in gastos:
        totales[rubro] = totales.get(rubro, 0) + monto
    return totales

def informe(totales):
    total = sum(totales.values())
    for rubro, monto in sorted(totales.items(), key=lambda r: r[1], reverse=True):
        print(f"{rubro}: ${monto} ({round(monto * 100 / total)} %)")
    print(f"Total: ${total}")

def main():
    gastos = leer_gastos("gastos.csv")
    totales = por_rubro(gastos)
    informe(totales)

if __name__ == "__main__":
    main()
```

Tiene que mostrar:

```
super: $57000 (51 %)
luz: $30000 (27 %)
nafta: $25000 (22 %)
Total: $112000
```

Tiene que cumplir `def\s+main\s*\(`: Definí la función main.

Tiene que cumplir `if\s+__name__\s*==`: Arrancá main adentro del if que pregunta por __name__.

Explicación: Cada función hace una sola cosa y `main` las encadena: leer, agrupar y mostrar. Así se arman los programas grandes.

Pista: main llama a las tres funciones, una después de la otra.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Conviene escribir un programa largo de una sola vez y probarlo recién al final.**

Respuesta: **Falso**

Explicación: Es mejor armarlo por partes y probar cada función apenas está escrita: si algo falla, se sabe enseguida dónde está el problema.

Pista: ¿Cómo se armó el proyecto de esta lección?

*Alternativo, escribir código*

**2. Escribí `contar_por_rubro(gastos)`, que devuelva un diccionario con cuántos gastos hay de cada rubro.**

Ya escrito al empezar:

```python
def contar_por_rubro(gastos):
    pass
```

Una solución:

```python
def contar_por_rubro(gastos):
    cuenta = {}
    for rubro, monto in gastos:
        cuenta[rubro] = cuenta.get(rubro, 0) + 1
    return cuenta
```

Pruebas:

```python
g = [("super", 45000), ("luz", 30000), ("super", 12000)]
assert contar_por_rubro(g) == {"super": 2, "luz": 1}, "hay 2 gastos del super y 1 de luz"
assert contar_por_rubro([]) == {}, "sin gastos, el diccionario queda vacío"
```

Explicación: Es igual que `por_rubro`, pero en lugar de sumar el monto suma 1 por cada gasto.

Pista: Usá cuenta.get(rubro, 0) + 1.

*Alternativo, elegir*

**3. ¿Qué muestra este código?**

```python
def leer_gastos(nombre):
    try:
        with open(nombre) as f:
            f.readline()
            gastos = []
            for linea in f:
                fecha, rubro, monto = linea.strip().split(",")
                gastos.append((rubro, int(monto)))
            return gastos
    except FileNotFoundError:
        return []

print(len(leer_gastos("no_esta.csv")))
```

- **[correcta]** `0`
- Da un error
- `None`
- `1`

Explicación: El archivo no existe, así que el `except` devuelve una lista vacía, y su largo es 0.

Pista: ¿Qué devuelve leer_gastos si no encuentra el archivo?

*Alternativo, escribir código*

**4. Escribí `leer_rubros(nombre)`, que lea el CSV y devuelva la lista de rubros distintos, en orden alfabético.**

Ya escrito al empezar:

```python
def leer_rubros(nombre):
    pass

print(leer_rubros("gastos.csv"))
```

Archivo `gastos.csv`:

```
fecha,rubro,monto
01/12,super,45000
03/12,luz,30000
07/12,super,12000
09/12,nafta,25000

```

Una solución:

```python
def leer_rubros(nombre):
    rubros = set()
    with open(nombre) as f:
        f.readline()
        for linea in f:
            rubros.add(linea.strip().split(",")[1])
    return sorted(rubros)

print(leer_rubros("gastos.csv"))
```

Tiene que mostrar:

```
['luz', 'nafta', 'super']
```

Explicación: Un conjunto guarda cada rubro una sola vez, aunque aparezca en varias filas. `sorted` lo devuelve como lista ordenada.

Pista: Guardá los rubros en un set y devolvé sorted(rubros).

*Alternativo, elegir*

**5. ¿Qué muestra este código?**

```python
totales = {"luz": 30000, "gas": 10000}
total = sum(totales.values())
print(round(totales["gas"] * 100 / total))
```

- **[correcta]** `25`
- `10`
- `75`
- `40000`

Explicación: El total es 40000, y 10000 es la cuarta parte: el 25 %.

Pista: ¿Qué parte de 40000 es 10000?

*Alternativo, escribir código*

**6. Escribí `rubros_caros(totales, limite)`, que devuelva la lista de rubros cuyo total supera el límite, ordenada de mayor a menor gasto.**

Ya escrito al empezar:

```python
def rubros_caros(totales, limite):
    pass
```

Una solución:

```python
def rubros_caros(totales, limite):
    caros = [r for r in totales if totales[r] > limite]
    return sorted(caros, key=lambda r: totales[r], reverse=True)
```

Pruebas:

```python
t = {"super": 57000, "luz": 30000, "nafta": 25000, "gas": 8000}
assert rubros_caros(t, 20000) == ["super", "luz", "nafta"], "con 20000 de límite quedan super, luz y nafta"
assert rubros_caros(t, 100000) == [], "ningún rubro supera 100000"
```

Explicación: Primero se filtran los rubros que superan el límite y después se ordenan por su total, de mayor a menor.

Pista: Filtrá con una comprensión y ordená con key y reverse.

*Alternativo, elegir*

**7. ¿Cuál de estos cursos de Python es gratuito y da un certificado al aprobar?**

- **[correcta]** El curso de Python de la Universidad de Helsinki
- Ninguno: los certificados de programación siempre se pagan
- Solo los cursos que duran más de un año
- Solo los que se hacen en persona

Explicación: El curso de Helsinki da un certificado gratis al aprobar el examen. freeCodeCamp, CS50P y Python Essentials también tienen opciones gratuitas.

Pista: Mirá la lista de la tarjeta.

*Alternativo, escribir código*

**8. Último desafío: escribí `main()`, que lea `gastos.csv` y muestre el rubro con más gasto y su total, como `Mayor gasto: super ($57000)`. Después llamala.**

Ya escrito al empezar:

```python
def leer_gastos(nombre):
    try:
        with open(nombre) as f:
            f.readline()
            gastos = []
            for linea in f:
                fecha, rubro, monto = linea.strip().split(",")
                gastos.append((rubro, int(monto)))
            return gastos
    except FileNotFoundError:
        return []

def por_rubro(gastos):
    totales = {}
    for rubro, monto in gastos:
        totales[rubro] = totales.get(rubro, 0) + monto
    return totales
```

Archivo `gastos.csv`:

```
fecha,rubro,monto
01/12,super,45000
03/12,luz,30000
07/12,super,12000
09/12,nafta,25000

```

Una solución:

```python
def leer_gastos(nombre):
    try:
        with open(nombre) as f:
            f.readline()
            gastos = []
            for linea in f:
                fecha, rubro, monto = linea.strip().split(",")
                gastos.append((rubro, int(monto)))
            return gastos
    except FileNotFoundError:
        return []

def por_rubro(gastos):
    totales = {}
    for rubro, monto in gastos:
        totales[rubro] = totales.get(rubro, 0) + monto
    return totales

def main():
    totales = por_rubro(leer_gastos("gastos.csv"))
    rubro = max(totales, key=lambda r: totales[r])
    print(f"Mayor gasto: {rubro} (${totales[rubro]})")

main()
```

Tiene que mostrar:

```
Mayor gasto: super ($57000)
```

Tiene que cumplir `def\s+main\s*\(`: Definí la función main.

Explicación: Se reusan las funciones del proyecto: `leer_gastos` y `por_rubro` dan los totales, y `max` con `key` busca el rubro de mayor total.

Pista: max(totales, key=lambda r: totales[r]) da el rubro.
