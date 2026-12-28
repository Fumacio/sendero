# Python desde cero · Avanzado

Copia para revisar las 12 lecciones. Cada lección tiene 4 tarjetas y 8 ejercicios; los 8 ejercicios alternativos aparecen cuando la lección se repite.

## Unidad: Errores

### py3-01 · Leer un error

Entendés qué dice un mensaje de error, reconocés los más comunes y encontrás dónde está el problema.

#### Tarjeta: El mensaje de error

Cuando algo falla, Python se detiene y muestra un **mensaje de error**. En la app lo ves en la salida con tres datos: el **tipo** de error, una explicación de Python, en inglés, y la **línea** donde pasó.

Por ejemplo, `ZeroDivisionError: division by zero (línea 2)` dice que en la línea 2 hubo una división por cero. Lo que estaba antes del error sí se ejecutó. Tocá Probalo para verlo.

```python
print("Antes")
x = 10 / 0
print("Después")
```

*Ejercicio, elegir*

**1. ¿Qué se ve al ejecutar este código?**

```python
print("Uno")
print(10 / 0)
print("Tres")
```

- **[correcta]** `Uno` y después el error
- Solo el error
- `Uno`, el error y `Tres`
- `Uno` y `Tres`, sin error

Explicación: Python ejecuta en orden: muestra `Uno`, se corta en la división por cero y ya no llega a `Tres`.

Pista: Lo que está antes del error se ejecuta; lo de después, no.

*Ejercicio, verdadero o falso*

**2. Este código muestra `Hola` antes de cortarse con un error.**

```python
print("Hola")
print(nombre)
```

Respuesta: **Verdadero**

Explicación: La primera línea se ejecuta bien. El error aparece en la segunda, porque `nombre` no existe.

Pista: ¿Qué pasa con las líneas que están antes del error?

#### Tarjeta: Los errores más comunes

Algunos errores aparecen todo el tiempo:

- `SyntaxError`: algo mal escrito, como un paréntesis o unas comillas sin cerrar.
- `NameError`: un nombre que no existe, muchas veces por un error de tipeo.
- `TypeError`: tipos que no se combinan, como sumar un texto y un número.
- `ValueError`: un valor que no sirve, como `int("hola")`.
- `IndexError` y `KeyError`: una posición o una clave que no existe.

*Ejercicio, unir con flechas*

**3. Uní cada línea con el error que da.**

- `x = int("hola")` con ValueError
- `x = "edad: " + 30` con TypeError
- `x = [1, 2][5]` con IndexError
- `x = {"a": 1}["b"]` con KeyError

Explicación: `int` no puede convertir `hola`, un texto y un número no se suman, la posición 5 no existe y la clave `b` tampoco.

Pista: Pensá qué intenta hacer cada línea.

*Ejercicio, elegir*

**4. ¿Qué error da este código?**

```python
print("Hola"
```

- **[correcta]** `SyntaxError`
- `NameError`
- `TypeError`
- `ValueError`

Explicación: Falta cerrar el paréntesis. Es un error de escritura, así que Python ni siquiera empieza a ejecutar el programa.

Pista: Contá los paréntesis.

#### Tarjeta: La línea del error

El número de **línea** te dice dónde mirar. A veces el problema está en esa línea y a veces en una anterior: una variable con un valor equivocado, o un bucle que da una vuelta de más.

En este ejemplo el error aparece en la línea 3, pero la causa está en la 2: `range(4)` pide la posición 3, que no existe. Una buena costumbre es leer la línea indicada y pensar qué valor tiene cada variable ahí.

```python
nombres = ["Ana", "Leo", "Sol"]
for i in range(4):
    print(nombres[i])
```

*Ejercicio, elegir*

**5. Este programa se corta en la línea 3 con `IndexError`. ¿Dónde está el problema de verdad?**

```python
dias = ["lun", "mar", "mié", "jue"]
for i in range(5):
    print(dias[i])
```

- **[correcta]** En la línea 2: `range(5)` da una vuelta de más
- En la línea 1: la lista está mal escrita
- En la línea 3: `print` no acepta listas
- En ninguna: es una falla de Python

Explicación: La lista tiene 4 elementos, con posiciones de 0 a 3, pero `range(5)` llega hasta 4. Con `range(4)`, o con `range(len(dias))`, anda bien.

Pista: ¿Hasta qué número llega i?

*Ejercicio, escribir código*

**6. Este programa se corta con un error. Arreglalo para que muestre `Total: 1650`.**

Ya escrito al empezar:

```python
precios = [450, 1200]
total = precios[0] + precios[1]
print("Total: " + total)
```

Una solución:

```python
precios = [450, 1200]
total = precios[0] + precios[1]
print("Total: " + str(total))
```

Tiene que mostrar:

```
Total: 1650
```

Explicación: El error es un `TypeError` en la línea 3: no se puede sumar un texto y un número. Con `str(total)`, o con `print("Total:", total)`, se arregla.

Pista: Mirá la línea 3: ¿qué tipos se están sumando?

#### Tarjeta: Errores de lógica

Los errores más difíciles no muestran ningún mensaje: el programa termina, pero el resultado está mal. Son **errores de lógica**: Python hace exactamente lo que escribiste, que no es lo que querías.

Este programa muestra 11.0 en lugar de 7.0, porque divide antes de sumar. Para encontrar estos errores, probá con datos cuyo resultado ya sabés y mostrá valores intermedios con `print`.

```python
nota1 = 8
nota2 = 6
promedio = nota1 + nota2 / 2
print(promedio)
```

*Ejercicio, elegir*

**7. Este programa tendría que mostrar el doble de 5. ¿Qué muestra en realidad?**

```python
n = "5"
print(n * 2)
```

- **[correcta]** `55`
- `10`
- Da un error
- `5 5`

Explicación: `n` es un texto, y un texto por 2 se repite: `55`. No hay mensaje de error, pero el resultado está mal. Con `int("5")` daría 10.

Pista: ¿De qué tipo es n?

*Ejercicio, escribir código*

**8. Este programa tendría que contar los números pares, pero da mal. Encontrá el error de lógica y arreglalo.**

Ya escrito al empezar:

```python
numeros = [2, 5, 8, 11, 14]
pares = 0
for n in numeros:
    if n % 2 == 1:
        pares += 1
print(pares)
```

Una solución:

```python
numeros = [2, 5, 8, 11, 14]
pares = 0
for n in numeros:
    if n % 2 == 0:
        pares += 1
print(pares)
```

Tiene que mostrar:

```
3
```

Explicación: Un número es par si el resto de dividirlo por 2 es 0. Con `== 1` el programa contaba los impares.

Pista: Revisá la condición del if.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Si un programa da error en la línea 3, las líneas 1 y 2 ya se ejecutaron.**

```python
print("a")
print("b")
print(1 / 0)
```

Respuesta: **Verdadero**

Explicación: Python ejecuta las líneas en orden. Lo que está antes del error ya pasó; por eso a veces se ve parte de la salida.

Pista: ¿En qué orden ejecuta Python?

*Alternativo, elegir*

**2. ¿Qué quiere decir el mensaje `NameError: name 'totl' is not defined`?**

- **[correcta]** Que se usó el nombre `totl` y Python no lo conoce
- Que `totl` vale cero
- Que falta un paréntesis
- Que `totl` es un texto

Explicación: Un `NameError` aparece cuando se usa un nombre que no existe. Muchas veces es un error de tipeo: seguramente quería decir `total`.

Pista: El mensaje dice el tipo de error y el nombre que falló.

*Alternativo, elegir*

**3. ¿Qué error da este código?**

```python
edad = int("veinte")
```

- **[correcta]** `ValueError`
- `TypeError`
- `NameError`
- `SyntaxError`

Explicación: `int` recibe un texto, que es el tipo correcto, pero ese valor no es un número: por eso es un `ValueError`.

Pista: El tipo está bien; el valor, no.

*Alternativo, escribir código*

**4. Este programa da `TypeError`. Arreglalo para que muestre `Tenés 30 años`.**

Ya escrito al empezar:

```python
edad = 30
print("Tenés " + edad + " años")
```

Una solución:

```python
edad = 30
print("Tenés " + str(edad) + " años")
```

Tiene que mostrar:

```
Tenés 30 años
```

Explicación: No se puede sumar un texto con un número. Con `str(edad)` el número pasa a ser texto y la suma los une.

Pista: Convertí la edad en texto.

*Alternativo, escribir código*

**5. El programa se corta con `IndexError`. Arreglalo para que muestre los tres colores, en orden.**

Ya escrito al empezar:

```python
colores = ["rojo", "verde", "azul"]
i = 1
while i <= 3:
    print(colores[i])
    i += 1
```

Una solución:

```python
colores = ["rojo", "verde", "azul"]
i = 0
while i < 3:
    print(colores[i])
    i += 1
```

Tiene que mostrar:

```
rojo
verde
azul
```

Explicación: El error aparece en la línea 4, pero la causa está en la 2 y la 3: las posiciones van de 0 a 2, así que `i` tiene que empezar en 0 y frenar antes de 3.

Pista: Las posiciones empiezan en 0.

*Alternativo, elegir*

**6. Este código da `SyntaxError`. ¿Qué le falta?**

```python
if 5 > 3
    print("Sí")
```

- **[correcta]** Los dos puntos al final del `if`
- Un paréntesis
- Unas comillas
- Un `else`

Explicación: Toda línea con `if`, `for`, `while` o `def` termina con dos puntos. Sin ellos, Python no entiende el bloque que sigue.

Pista: Mirá el final de la primera línea.

*Alternativo, verdadero o falso*

**7. Este código muestra el promedio de 4 y 8.**

```python
print(4 + 8 / 2)
```

Respuesta: **Falso**

Explicación: Python divide antes de sumar: hace 8 / 2 y le suma 4, y da 8.0. El promedio, 6.0, sale con `(4 + 8) / 2`.

Pista: ¿Qué cuenta hace primero Python?

*Alternativo, escribir código*

**8. Este programa tendría que mostrar la suma del 1 al 5, que es 15, pero muestra 10. Arreglalo.**

Ya escrito al empezar:

```python
total = 0
for n in range(1, 5):
    total += n
print(total)
```

Una solución:

```python
total = 0
for n in range(1, 6):
    total += n
print(total)
```

Tiene que mostrar:

```
15
```

Explicación: `range(1, 5)` llega hasta 4, sin incluir el 5. Para sumar hasta 5, el final tiene que ser 6.

Pista: El segundo número de range no se incluye.

### py3-02 · try y except

Atrapás los errores para que el programa no se corte y reaccione con un mensaje propio.

#### Tarjeta: Atrapar un error

Con `try` y `except` un error no corta el programa. Python intenta el bloque de `try`; si algo falla, salta al bloque de `except` y después sigue.

Lo que estaba en el `try` después del error no se ejecuta.

```python
try:
    x = 10 / 0
    print("No llega acá")
except:
    print("Algo salió mal")
print("El programa sigue")
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
try:
    print("A")
    print(int("x"))
    print("B")
except:
    print("C")
print("D")
```

- **[correcta]** `A`, `C`, `D`
- `A`, `B`, `C`, `D`
- `C`, `D`
- `A`, `B`, `D`

Explicación: Se muestra `A`; después `int("x")` falla, así que `B` no llega a mostrarse y se salta al `except`, que muestra `C`. Al final, `D`.

Pista: Seguí el camino línea por línea.

*Ejercicio, escribir código*

**2. Usá `try` y `except` para que, si la persona escribe algo que no es un número, el programa muestre `Eso no es un número`.**

Ya escrito al empezar:

```python
texto = input("Un número: ")
n = int(texto)
print(n * 2)
```

Datos para input(): `hola`

Una solución:

```python
texto = input("Un número: ")
try:
    n = int(texto)
    print(n * 2)
except ValueError:
    print("Eso no es un número")
```

Tiene que mostrar:

```
Un número: hola
Eso no es un número
```

Tiene que cumplir `\btry\s*:`: Usá try.

Tiene que cumplir `\bexcept\b`: Usá except.

Explicación: La conversión va adentro del `try`. Si falla, el `except` muestra el aviso en lugar de cortar el programa.

Pista: Poné el int() y el print adentro del try.

#### Tarjeta: Atrapar un tipo de error

Conviene escribir el **tipo** de error después de `except`. Así se atrapa solo ese error, y si pasa otro distinto, igual se ve.

Un `except` sin tipo atrapa todo, incluso errores de tipeo que preferirías ver.

```python
try:
    edad = int("treinta")
except ValueError:
    print("Escribí la edad con números")
```

*Ejercicio, elegir*

**3. ¿Qué pasa al ejecutar este código?**

```python
try:
    print(10 / 0)
except ValueError:
    print("Valor")
```

- **[correcta]** Da un error
- Muestra `Valor`
- Muestra `0`
- No muestra nada

Explicación: El error es una división por cero, `ZeroDivisionError`, y el `except` solo atrapa `ValueError`. Como no coincide, el error corta el programa.

Pista: ¿Coincide el tipo del except con el error?

*Ejercicio, completar*

**4. Completá para atrapar solo el error de convertir un texto que no es un número.**

```python
try:
    n = int("doce")
except ___:
    print("No es un número")
```

Piezas correctas, en orden: `ValueError`. De más: `TypeError`, `NameError`, `error`.

Explicación: `int("doce")` da `ValueError`: el tipo es correcto, porque es un texto, pero el valor no es un número.

Pista: ¿Qué error da int() con un texto que no es un número?

#### Tarjeta: Varios except

Un `try` puede tener varios `except`, uno por cada tipo de error, y cada uno reacciona distinto. Python usa el primero que coincide.

También se pueden agrupar varios tipos: `except (ValueError, TypeError):`.

```python
def dividir(a, b):
    try:
        return int(a) / int(b)
    except ValueError:
        return "Escribí números"
    except ZeroDivisionError:
        return "No se divide por cero"

print(dividir("10", "2"))
print(dividir("10", "x"))
print(dividir("10", "0"))
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
datos = [10, 0, "a"]
for d in datos:
    try:
        print(100 / d)
    except ZeroDivisionError:
        print("cero")
    except TypeError:
        print("tipo")
```

- **[correcta]** `10.0`, `cero`, `tipo`
- `10.0`, `cero`
- `10.0`, `tipo`, `cero`
- `cero`, `tipo`

Explicación: 100 / 10 da 10.0. Con 0 hay `ZeroDivisionError`, que muestra `cero`. Con `"a"`, dividir un número por un texto da `TypeError`, que muestra `tipo`.

Pista: Pensá qué error da cada dato.

*Ejercicio, escribir código*

**6. Escribí `leer_numero(texto)`, que devuelva el número entero que hay en `texto`, o `None` si no es un número.**

Ya escrito al empezar:

```python
def leer_numero(texto):
    pass
```

Una solución:

```python
def leer_numero(texto):
    try:
        return int(texto)
    except ValueError:
        return None
```

Pruebas:

```python
assert leer_numero("42") == 42, "leer_numero(\"42\") tendría que dar 42"
assert leer_numero("hola") is None, "con hola tendría que dar None"
assert leer_numero("") is None, "con un texto vacío tendría que dar None"
```

Tiene que cumplir `\btry\s*:`: Usá try.

Explicación: Se intenta convertir con `int`. Si da `ValueError`, la función devuelve `None` en lugar de cortarse.

Pista: Un return adentro del try y otro adentro del except.

#### Tarjeta: else y finally

`else` se ejecuta solo si el `try` **no** tuvo errores: ahí va lo que depende de que todo haya salido bien.

`finally` se ejecuta **siempre**, haya error o no: sirve para cerrar algo o avisar que terminó.

```python
try:
    n = int("8")
except ValueError:
    print("No es un número")
else:
    print("El doble es", n * 2)
finally:
    print("Listo")
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
try:
    x = 1 / 0
except ZeroDivisionError:
    print("falla")
else:
    print("bien")
finally:
    print("fin")
```

- **[correcta]** `falla`, `fin`
- `bien`, `fin`
- `falla`, `bien`, `fin`
- `fin`

Explicación: Hubo un error, así que se ejecuta el `except` y no el `else`. El `finally` se ejecuta siempre.

Pista: ¿Cuándo se ejecuta else?

*Ejercicio, escribir código*

**8. Agregá un `else` que muestre `Tenés` y la edad, y un `finally` que muestre `Gracias`.**

Ya escrito al empezar:

```python
texto = input("Edad: ")
try:
    edad = int(texto)
except ValueError:
    print("Edad inválida")
```

Datos para input(): `25`

Una solución:

```python
texto = input("Edad: ")
try:
    edad = int(texto)
except ValueError:
    print("Edad inválida")
else:
    print("Tenés", edad)
finally:
    print("Gracias")
```

Tiene que mostrar:

```
Edad: 25
Tenés 25
Gracias
```

Tiene que cumplir `\belse\s*:`: Agregá un else.

Tiene que cumplir `\bfinally\s*:`: Agregá un finally.

Explicación: Como la conversión salió bien, se ejecuta el `else`. Después, el `finally`, que se ejecuta siempre.

Pista: El else y el finally van a la misma altura que el try.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. La última línea que muestra este código es `Fin`.**

```python
try:
    print(lista[0])
except:
    print("Error")
print("Fin")
```

Respuesta: **Verdadero**

Explicación: `lista` no existe, así que hay un error y se muestra `Error`. Como estaba atrapado, el programa sigue y muestra `Fin`.

Pista: ¿El error corta el programa?

*Alternativo, escribir código*

**2. Este programa se corta si la lista está vacía. Usá `try` y `except` para que muestre `Sin datos` en ese caso.**

Ya escrito al empezar:

```python
notas = []
promedio = sum(notas) / len(notas)
print(promedio)
```

Una solución:

```python
notas = []
try:
    promedio = sum(notas) / len(notas)
    print(promedio)
except ZeroDivisionError:
    print("Sin datos")
```

Tiene que mostrar:

```
Sin datos
```

Tiene que cumplir `\btry\s*:`: Usá try.

Explicación: Con la lista vacía, `len(notas)` da 0 y la división da `ZeroDivisionError`. El `except` lo atrapa y avisa.

Pista: La cuenta va adentro del try.

*Alternativo, elegir*

**3. ¿Qué tipo de error conviene poner en el `except` para atrapar el error de `int("abc")`?**

- **[correcta]** `ValueError`
- `TypeError`
- `ZeroDivisionError`
- `IndexError`

Explicación: `int("abc")` da `ValueError`, porque `abc` no es un número válido.

Pista: El tipo de dato está bien, el valor no.

*Alternativo, escribir código*

**4. Atrapá solo el `KeyError`, para que el programa muestre `No hay precio` cuando el producto no está.**

Ya escrito al empezar:

```python
precios = {"pan": 450}
print(precios["queso"])
```

Una solución:

```python
precios = {"pan": 450}
try:
    print(precios["queso"])
except KeyError:
    print("No hay precio")
```

Tiene que mostrar:

```
No hay precio
```

Tiene que cumplir `except\s+KeyError`: Atrapá el KeyError con except KeyError.

Explicación: Leer una clave que no existe da `KeyError`. Con ese tipo en el `except`, se atrapa solo ese error.

Pista: Escribí el tipo después de except.

*Alternativo, completar*

**5. Completá para que cada error tenga su mensaje.**

```python
for x in ["5", "a", "0"]:
    try:
        print(10 / int(x))
    except ___:
        print("no es número")
    except ___:
        print("es cero")
```

Piezas correctas, en orden: `ValueError`, `ZeroDivisionError`. De más: `TypeError`, `NameError`.

Explicación: `int("a")` da `ValueError` y dividir por cero da `ZeroDivisionError`. Cada `except` tiene que tener el tipo que corresponde a su mensaje.

Pista: ¿Qué error da int("a")?

*Alternativo, elegir*

**6. ¿Qué muestra este código?**

```python
try:
    x = [1, 2][5]
except (IndexError, KeyError):
    print("no existe")
except Exception:
    print("otro")
```

- **[correcta]** `no existe`
- `otro`
- `no existe`, `otro`
- Da un error

Explicación: La posición 5 no existe y da `IndexError`, que está en el primer `except`. Python usa ese y no mira los siguientes.

Pista: ¿Qué error da pedir la posición 5?

*Alternativo, verdadero o falso*

**7. La última línea que muestra este código es `siempre`.**

```python
try:
    print(1 / 0)
except ZeroDivisionError:
    print("cero")
finally:
    print("siempre")
```

Respuesta: **Verdadero**

Explicación: `finally` se ejecuta siempre, haya error o no. Acá primero se muestra `cero` y después `siempre`.

Pista: ¿Cuándo se ejecuta finally?

*Alternativo, escribir código*

**8. Usá `else` para mostrar el resultado solo si no hubo error, y `finally` para mostrar `Fin` siempre.**

Ya escrito al empezar:

```python
a = 10
b = 4
try:
    r = a / b
except ZeroDivisionError:
    print("No se puede")
```

Una solución:

```python
a = 10
b = 4
try:
    r = a / b
except ZeroDivisionError:
    print("No se puede")
else:
    print(r)
finally:
    print("Fin")
```

Tiene que mostrar:

```
2.5
Fin
```

Tiene que cumplir `\belse\s*:`: Agregá un else.

Tiene que cumplir `\bfinally\s*:`: Agregá un finally.

Explicación: La división salió bien, así que se ejecuta el `else` y muestra 2.5. Después, el `finally` muestra `Fin`.

Pista: El else muestra r y el finally muestra Fin.

### py3-03 · Validar datos

Revisás lo que escribe la persona, lo pedís de nuevo hasta que sirva y avisás con mensajes claros.

#### Tarjeta: Pedir hasta que sea válido

Lo que escribe la gente puede venir mal. Para **validar**, se pide el dato y, mientras no sirva, se avisa y se vuelve a pedir.

`isdigit()` dice si un texto tiene solo dígitos: sirve para saber si se puede convertir con `int` sin error.

```python
edad = input("Edad: ")
while not edad.isdigit():
    print("Escribí solo números")
    edad = input("Edad: ")
print("Edad guardada:", int(edad))
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
print("2026".isdigit(), "20.5".isdigit(), "-3".isdigit())
```

- **[correcta]** `True False False`
- `True True True`
- `True True False`
- `False False False`

Explicación: `isdigit` da `True` solo si todos los caracteres son dígitos. El punto y el signo menos no lo son.

Pista: ¿El punto y el signo menos son dígitos?

*Ejercicio, escribir código*

**2. Pedí un número del 1 al 10 y, mientras esté fuera de ese rango, mostrá `Fuera de rango` y volvé a pedirlo. Al final mostrá `Elegiste` y el número.**

Ya escrito al empezar:

```python
n = int(input("Número del 1 al 10: "))
```

Datos para input(): `15`, `0`, `7`

Una solución:

```python
n = int(input("Número del 1 al 10: "))
while n < 1 or n > 10:
    print("Fuera de rango")
    n = int(input("Número del 1 al 10: "))
print("Elegiste", n)
```

Tiene que mostrar:

```
Número del 1 al 10: 15
Fuera de rango
Número del 1 al 10: 0
Fuera de rango
Número del 1 al 10: 7
Elegiste 7
```

Tiene que cumplir `\bwhile\b`: Usá un while para volver a pedir.

Explicación: El `while` se repite mientras el número no sirva. Adentro se avisa y se vuelve a pedir; cuando sale del bucle, el número ya es válido.

Pista: La condición del while es que esté fuera de rango.

#### Tarjeta: while True y break

Otra forma muy usada: `while True` repite para siempre, y `break` corta el bucle cuando el dato es válido. Así el `input` se escribe una sola vez.

Cuidado: si nunca se llega al `break`, el bucle no termina.

```python
while True:
    clave = input("Clave: ")
    if clave == "sendero":
        break
    print("Incorrecta")
print("Adentro")
```

*Ejercicio, elegir*

**3. ¿Cuántas veces muestra `Hola` este código?**

```python
n = 0
while True:
    print("Hola")
    n += 1
    if n == 2:
        break
```

- **[correcta]** 2
- 1
- 3
- 0

Explicación: En cada vuelta se muestra `Hola` y se suma 1. Cuando `n` llega a 2, el `break` corta el bucle.

Pista: Seguí el valor de n en cada vuelta.

*Ejercicio, escribir código*

**4. Completá el bucle: si la palabra es `fin`, cortá con `break`; si no, sumá 1 a `cantidad`. Al final mostrá cuántas palabras se escribieron, sin contar `fin`.**

Ya escrito al empezar:

```python
cantidad = 0
while True:
    palabra = input("Palabra: ")
```

Datos para input(): `sol`, `mar`, `fin`

Una solución:

```python
cantidad = 0
while True:
    palabra = input("Palabra: ")
    if palabra == "fin":
        break
    cantidad += 1
print(cantidad)
```

Tiene que mostrar:

```
Palabra: sol
Palabra: mar
Palabra: fin
2
```

Tiene que cumplir `\bbreak\b`: Cortá el bucle con break.

Explicación: El `if` revisa la palabra antes de contarla: con `fin`, el `break` corta y `fin` no se cuenta.

Pista: Primero el if con el break, después la suma.

#### Tarjeta: Lanzar errores con raise

Tus funciones también pueden avisar que algo está mal con `raise`, que **lanza** un error con el mensaje que elijas. Quien llama a la función lo puede atrapar con `except`.

Con `except ValueError as e`, la variable `e` guarda el error, y al mostrarla se ve su mensaje.

```python
def retirar(saldo, monto):
    if monto > saldo:
        raise ValueError("No alcanza el saldo")
    return saldo - monto

print(retirar(1000, 300))
try:
    retirar(1000, 5000)
except ValueError as e:
    print("Error:", e)
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
def raiz(n):
    if n < 0:
        raise ValueError("negativo")
    return n ** 0.5

try:
    print(raiz(-4))
except ValueError as e:
    print(e)
```

- **[correcta]** `negativo`
- `2.0`
- `-2.0`
- `ValueError`

Explicación: Con -4, la función lanza el `ValueError` antes de calcular. El `except` lo atrapa y muestra su mensaje.

Pista: ¿Qué pasa cuando n es negativo?

*Ejercicio, escribir código*

**6. Hacé que `cargar_nota(n)` lance un `ValueError` si la nota no está entre 1 y 10, y que la devuelva si está bien.**

Ya escrito al empezar:

```python
def cargar_nota(n):
    return n
```

Una solución:

```python
def cargar_nota(n):
    if n < 1 or n > 10:
        raise ValueError("La nota va del 1 al 10")
    return n
```

Pruebas:

```python
assert cargar_nota(7) == 7, "con 7 tendría que devolver 7"
try:
    cargar_nota(11)
    assert False, "con 11 tendría que lanzar ValueError"
except ValueError:
    pass
try:
    cargar_nota(0)
    assert False, "con 0 tendría que lanzar ValueError"
except ValueError:
    pass
```

Tiene que cumplir `\braise\b`: Usá raise.

Explicación: Antes de devolver la nota, el `if` revisa el rango. Si está afuera, `raise` corta la función con un error.

Pista: Un if con raise antes del return.

#### Tarjeta: Mensajes claros

Un buen mensaje de error dice **qué** pasó y **qué hacer**. "Dato inválido" no ayuda; "La edad va con números, por ejemplo 34" sí.

Avisá en el momento, cerca del dato que falló. Y nunca le muestres un error de Python a quien usa tu programa: atrapalo y explicalo con tus palabras.

```python
texto = "abc"
try:
    cantidad = int(texto)
except ValueError:
    print(f"{texto} no es una cantidad: escribí un número entero, como 3.")
```

*Ejercicio, elegir*

**7. ¿Cuál es el mejor mensaje para alguien que escribió su edad con letras?**

- **[correcta]** La edad va con números, por ejemplo 34
- Error
- ValueError: invalid literal for int()
- Dato inválido

Explicación: El mejor mensaje dice qué está mal y cómo arreglarlo, con un ejemplo. Los otros no le dicen a la persona qué hacer.

Pista: ¿Cuál le dice a la persona qué hacer?

*Ejercicio, escribir código*

**8. Pedí `Cantidad: ` hasta que la persona escriba un entero mayor que 0. Cada vez que no sirva, mostrá `Escribí un número mayor que 0`. Al final mostrá `Vas a llevar` y la cantidad.**

Datos para input(): `0`, `dos`, `3`

Una solución:

```python
while True:
    texto = input("Cantidad: ")
    if texto.isdigit() and int(texto) > 0:
        break
    print("Escribí un número mayor que 0")
print("Vas a llevar", int(texto))
```

Tiene que mostrar:

```
Cantidad: 0
Escribí un número mayor que 0
Cantidad: dos
Escribí un número mayor que 0
Cantidad: 3
Vas a llevar 3
```

Tiene que cumplir `\bwhile\b`: Usá un while para volver a pedir.

Explicación: `isdigit()` evita el error de convertir letras, y `int(texto) > 0` descarta el cero. Solo con las dos condiciones se corta el bucle.

Pista: Usá while True, un if con isdigit() y break.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Este código muestra `True`.**

```python
print("3.5".isdigit())
```

Respuesta: **Falso**

Explicación: El punto no es un dígito, así que `isdigit` da `False`. Por eso no sirve para validar números con decimales.

Pista: ¿El punto es un dígito?

*Alternativo, escribir código*

**2. Pedí la contraseña con `input("Contraseña: ")` hasta que tenga al menos 6 caracteres. Mientras sea más corta, mostrá `Muy corta`. Al final mostrá `Guardada`.**

Datos para input(): `abc`, `abcdef`

Una solución:

```python
clave = input("Contraseña: ")
while len(clave) < 6:
    print("Muy corta")
    clave = input("Contraseña: ")
print("Guardada")
```

Tiene que mostrar:

```
Contraseña: abc
Muy corta
Contraseña: abcdef
Guardada
```

Tiene que cumplir `\bwhile\b`: Usá un while.

Explicación: El `while` se repite mientras la contraseña tenga menos de 6 caracteres. Cuando sale, ya es válida.

Pista: Usá len() en la condición del while.

*Alternativo, elegir*

**3. ¿Qué pasa si la persona nunca escribe `salir`?**

```python
while True:
    t = input("> ")
    if t == "salir":
        break
```

- **[correcta]** El programa sigue pidiendo para siempre
- Se corta después de tres intentos
- Da un error enseguida
- Termina solo

Explicación: `while True` no termina nunca por sí solo: el único modo de salir es el `break`, que depende de que la persona escriba `salir`.

Pista: ¿Qué corta el bucle?

*Alternativo, escribir código*

**4. Usá `while True` y `break` para sumar los números que escribe la persona con `input("Número: ")`, hasta que escriba 0. Después mostrá la suma.**

Ya escrito al empezar:

```python
suma = 0
```

Datos para input(): `5`, `10`, `0`

Una solución:

```python
suma = 0
while True:
    n = int(input("Número: "))
    if n == 0:
        break
    suma += n
print(suma)
```

Tiene que mostrar:

```
Número: 5
Número: 10
Número: 0
15
```

Tiene que cumplir `while\s+True`: Usá while True.

Tiene que cumplir `\bbreak\b`: Cortá con break.

Explicación: Cada vuelta pide un número. Si es 0, `break` corta; si no, se suma. Al salir del bucle se muestra el total.

Pista: Revisá si es 0 antes de sumar.

*Alternativo, completar*

**5. Completá para lanzar un error cuando el precio es negativo.**

```python
def cargar_precio(p):
    if p < 0:
        ___ ValueError("El precio no puede ser negativo")
    return p

try:
    cargar_precio(-5)
except ValueError as e:
    print(e)
```

Piezas correctas, en orden: `raise`. De más: `return`, `print`, `except`.

Explicación: `raise` lanza el error y corta la función. Con `return`, la función devolvería el error como un valor, sin cortar nada.

Pista: ¿Qué palabra lanza un error?

*Alternativo, escribir código*

**6. Hacé que `crear_usuario(nombre)` lance un `ValueError` si el nombre está vacío o tiene espacios. Si está bien, que lo devuelva en minúsculas.**

Ya escrito al empezar:

```python
def crear_usuario(nombre):
    return nombre.lower()
```

Una solución:

```python
def crear_usuario(nombre):
    if nombre == "" or " " in nombre:
        raise ValueError("El usuario no puede estar vacío ni tener espacios")
    return nombre.lower()
```

Pruebas:

```python
assert crear_usuario("Ana") == "ana", "con Ana tendría que devolver ana"
for malo in ["", "ana paz"]:
    try:
        crear_usuario(malo)
        assert False, "con un nombre vacío o con espacios tendría que lanzar ValueError"
    except ValueError:
        pass
```

Tiene que cumplir `\braise\b`: Usá raise.

Explicación: Primero se revisan los casos inválidos y se lanza el error. Si pasa los controles, se devuelve en minúsculas.

Pista: Un if con dos condiciones unidas por or.

*Alternativo, elegir*

**7. ¿Qué mensaje ayuda más a alguien que escribió `31/02` como fecha?**

- **[correcta]** Febrero no tiene 31 días: revisá el día
- Fecha inválida
- ValueError
- Error 400

Explicación: Dice qué está mal y qué revisar. Los otros solo avisan que algo falló, o hablan en el idioma del programa.

Pista: ¿Cuál le dice a la persona qué arreglar?

*Alternativo, escribir código*

**8. Si la persona escribe algo que no es un número, mostrá `Escribí la cantidad con números, por ejemplo 2` en lugar del error de Python.**

Ya escrito al empezar:

```python
texto = input("Cantidad: ")
cantidad = int(texto)
print("Llevás", cantidad)
```

Datos para input(): `dos`

Una solución:

```python
texto = input("Cantidad: ")
try:
    cantidad = int(texto)
    print("Llevás", cantidad)
except ValueError:
    print("Escribí la cantidad con números, por ejemplo 2")
```

Tiene que mostrar:

```
Cantidad: dos
Escribí la cantidad con números, por ejemplo 2
```

Tiene que cumplir `\btry\s*:`: Usá try.

Tiene que cumplir `\bexcept\b`: Usá except.

Explicación: El `except` reemplaza el mensaje técnico por uno que dice qué hacer, con un ejemplo.

Pista: Atrapá el ValueError y mostrá el mensaje.

## Unidad: Módulos

### py3-04 · Importar módulos

Usás las herramientas que trae Python: importás módulos y sacás cuentas con math.

#### Tarjeta: Importar un módulo

Un **módulo** es un archivo con funciones listas para usar. Python trae muchos: para matemática, azar, fechas, archivos y más.

Con `import` se carga un módulo, y sus funciones se usan con el nombre del módulo, un punto y la función: `math.sqrt(81)`.

```python
import math
print(math.sqrt(81))
print(math.pi)
```

*Ejercicio, elegir*

**1. ¿Qué pasa al ejecutar este código?**

```python
print(sqrt(16))
```

- **[correcta]** Da un error
- Muestra `4.0`
- Muestra `4`
- Muestra `16`

Explicación: `sqrt` está en el módulo `math`, que no se importó. Python no conoce ese nombre y da `NameError`.

Pista: ¿Se importó algo?

*Ejercicio, escribir código*

**2. Importá `math` y mostrá la raíz cuadrada de 144.**

Una solución:

```python
import math
print(math.sqrt(144))
```

Tiene que mostrar:

```
12.0
```

Tiene que cumplir `import\s+math`: Importá math.

Tiene que cumplir `sqrt\s*\(`: Usá sqrt().

Explicación: Después de `import math`, la raíz se calcula con `math.sqrt`. Da 12.0, con decimales.

Pista: import math arriba y math.sqrt abajo.

#### Tarjeta: Traer solo lo que hace falta

Con `from módulo import nombre` traés solo lo que necesitás, y lo usás sin el prefijo: `sqrt(25)` en vez de `math.sqrt(25)`.

Se pueden traer varios nombres separados por comas. Con `import ... as` se le pone un nombre más corto: `import math as m`.

```python
from math import sqrt, pi
print(sqrt(25))
print(round(pi, 2))
```

*Ejercicio, completar*

**3. Completá para traer `sqrt` del módulo `math`.**

```python
___ math ___ sqrt
print(sqrt(49))
```

Piezas correctas, en orden: `from`, `import`. De más: `as`, `in`, `def`.

Explicación: Primero va `from` con el módulo, y después `import` con lo que se trae.

Pista: Se lee como en castellano: desde math, traé sqrt.

*Ejercicio, elegir*

**4. ¿Qué muestra este código?**

```python
from math import pi
print(round(pi, 3))
```

- **[correcta]** `3.142`
- `3.14`
- `3.1416`
- Da un error

Explicación: `pi` se trajo con `from`, así que se usa sin prefijo. Redondeado a 3 decimales da 3.142.

Pista: ¿Cuántos decimales pide round?

#### Tarjeta: El módulo math

`math` tiene funciones y constantes de matemática: `math.pi`, `math.sqrt` para la raíz cuadrada y `math.hypot` para la hipotenusa de un triángulo rectángulo, entre muchas otras.

No hace falta saberlas de memoria: lo importante es saber que existen y buscarlas cuando hacen falta.

```python
import math
radio = 3
area = math.pi * radio ** 2
print(round(area, 2))
print(math.hypot(3, 4))
```

*Ejercicio, unir con flechas*

**5. Uní cada cuenta de math con su resultado.**

- `math.sqrt(9)` con 3.0
- `math.hypot(6, 8)` con 10.0
- `abs(-7)` con 7
- `round(math.pi, 1)` con 3.1

Explicación: `sqrt` da la raíz, `hypot` la hipotenusa y `abs`, que no necesita módulo, el valor sin signo.

Pista: abs viene con Python, sin importar nada.

*Ejercicio, escribir código*

**6. Escribí `area_circulo(radio)`, que devuelva el área de un círculo: pi por el radio al cuadrado.**

Ya escrito al empezar:

```python
import math

def area_circulo(radio):
    pass
```

Una solución:

```python
import math

def area_circulo(radio):
    return math.pi * radio ** 2
```

Pruebas:

```python
assert abs(area_circulo(1) - 3.14159) < 0.001, "area_circulo(1) tendría que dar casi 3.14159"
assert abs(area_circulo(2) - 12.566) < 0.01, "area_circulo(2) tendría que dar casi 12.566"
```

Tiene que cumplir `math\.pi|\bpi\b`: Usá math.pi.

Explicación: `math.pi` tiene muchos más decimales que 3.14, así que el resultado es más preciso.

Pista: Usá `math.pi` y elevá el radio al cuadrado con `** 2`.

#### Tarjeta: Para arriba y para abajo

`math.ceil` redondea **para arriba**, al entero siguiente, y `math.floor` **para abajo**, al anterior. No miran si el decimal es mayor o menor que 5.

Sirven para cuentas de la vida real: si 10 personas van en autos de 3 lugares, hacen falta `math.ceil(10 / 3)`, es decir, 4 autos.

```python
import math
print(math.ceil(4.1))
print(math.floor(4.9))
print(math.ceil(10 / 3))
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
import math
print(math.floor(-2.5))
```

- **[correcta]** `-3`
- `-2`
- `-2.5`
- `2`

Explicación: `floor` va siempre para abajo. En los negativos, abajo es más lejos del cero: de -2.5 baja a -3.

Pista: En la recta numérica, ¿qué entero está abajo de -2.5?

*Ejercicio, escribir código*

**8. Cada caja lleva 12 alfajores. Calculá con `math.ceil` cuántas cajas hacen falta para `pedido` y mostralo.**

Ya escrito al empezar:

```python
import math
pedido = 50
```

Una solución:

```python
import math
pedido = 50
print(math.ceil(pedido / 12))
```

Tiene que mostrar:

```
5
```

Tiene que cumplir `ceil\s*\(`: Usá math.ceil().

Explicación: 50 dividido 12 da 4.16..., y no se puede mandar una caja parcial a medias: hacen falta 5 cajas.

Pista: Dividí y redondeá para arriba.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Después de `import math`, se puede escribir `sqrt(9)` sin el prefijo.**

Respuesta: **Falso**

Explicación: Con `import math` hay que escribir `math.sqrt(9)`. Para usarlo sin prefijo, hace falta `from math import sqrt`.

Pista: ¿Qué cambia entre import y from?

*Alternativo, escribir código*

**2. Importá `math` y mostrá pi redondeado a 4 decimales.**

Una solución:

```python
import math
print(round(math.pi, 4))
```

Tiene que mostrar:

```
3.1416
```

Tiene que cumplir `math\.pi`: Usá math.pi.

Explicación: `math.pi` es una constante del módulo, y `round(..., 4)` deja 4 decimales: 3.1416.

Pista: Combiná round y math.pi.

*Alternativo, elegir*

**3. ¿Cuál de estas líneas permite escribir `floor(2.7)` sin el prefijo `math.`?**

- **[correcta]** `from math import floor`
- `import math`
- `import floor from math`
- `math import floor`

Explicación: Solo `from math import floor` trae el nombre para usarlo solo. Las dos últimas están mal escritas.

Pista: El orden es from, módulo, import, nombre.

*Alternativo, escribir código*

**4. Traé `sqrt` con `from` y mostrá la raíz de 2, redondeada a 3 decimales.**

Una solución:

```python
from math import sqrt
print(round(sqrt(2), 3))
```

Tiene que mostrar:

```
1.414
```

Tiene que cumplir `from\s+math\s+import`: Traé sqrt con from math import.

Explicación: Con `from math import sqrt` se usa `sqrt` directo. La raíz de 2 redondeada a 3 decimales es 1.414.

Pista: from math import sqrt y después round.

*Alternativo, elegir*

**5. ¿Qué muestra este código?**

```python
import math
print(math.hypot(5, 12))
```

- **[correcta]** `13.0`
- `17.0`
- `13`
- `60.0`

Explicación: `hypot(5, 12)` es la raíz de 5 al cuadrado más 12 al cuadrado: la raíz de 169, que es 13.0.

Pista: Es la hipotenusa de un triángulo de lados 5 y 12.

*Alternativo, escribir código*

**6. Escribí `distancia(x1, y1, x2, y2)`, que devuelva la distancia entre dos puntos usando `math.hypot`.**

Ya escrito al empezar:

```python
import math

def distancia(x1, y1, x2, y2):
    pass
```

Una solución:

```python
import math

def distancia(x1, y1, x2, y2):
    return math.hypot(x2 - x1, y2 - y1)
```

Pruebas:

```python
assert distancia(0, 0, 3, 4) == 5.0, "de (0, 0) a (3, 4) hay 5"
assert distancia(1, 1, 4, 5) == 5.0, "de (1, 1) a (4, 5) hay 5"
```

Tiene que cumplir `hypot\s*\(`: Usá math.hypot().

Explicación: La distancia es la hipotenusa de un triángulo cuyos lados son las diferencias en x y en y.

Pista: Pasale a hypot las dos diferencias.

*Alternativo, unir con flechas*

**7. Uní cada redondeo con su resultado.**

- `math.ceil(2.1)` con 3
- `math.floor(2.9)` con 2
- `round(4.6)` con 5
- `math.ceil(-2.5)` con -2

Explicación: `ceil` sube y `floor` baja, sin mirar los decimales. `round` va al entero más cercano.

Pista: En los negativos, subir es acercarse al cero.

*Alternativo, escribir código*

**8. Un viaje se hace en tramos de 100 km. Mostrá con `math.floor` cuántos tramos completos hay en `km`.**

Ya escrito al empezar:

```python
import math
km = 365
```

Una solución:

```python
import math
km = 365
print(math.floor(km / 100))
```

Tiene que mostrar:

```
3
```

Tiene que cumplir `floor\s*\(`: Usá math.floor().

Explicación: 365 dividido 100 da 3.65, y los tramos completos son 3: hay que redondear para abajo.

Pista: Dividí y redondeá para abajo.

### py3-05 · El azar

Sorteás números, elegís y mezclás al azar, repetís resultados con una semilla y simulás un dado.

#### Tarjeta: Números al azar

El módulo `random` elige números al azar. `random.randint(a, b)` da un entero entre `a` y `b`, **incluidos los dos**.

Cada vez que se ejecuta puede dar otro resultado: tocá Probalo varias veces.

```python
import random
dado = random.randint(1, 6)
print(dado)
```

*Ejercicio, elegir*

**1. ¿Qué valores puede dar `random.randint(1, 3)`?**

- **[correcta]** 1, 2 o 3
- Solo 1 o 2
- 0, 1, 2 o 3
- Cualquier número con decimales entre 1 y 3

Explicación: `randint` da enteros e incluye los dos extremos: 1, 2 o 3.

Pista: Los dos números de los extremos se incluyen.

*Ejercicio, escribir código*

**2. Escribí `tirar_moneda()`, que devuelva `"cara"` o `"ceca"` al azar, usando `random.randint`.**

Ya escrito al empezar:

```python
import random

def tirar_moneda():
    pass
```

Una solución:

```python
import random

def tirar_moneda():
    if random.randint(1, 2) == 1:
        return "cara"
    return "ceca"
```

Pruebas:

```python
r = [tirar_moneda() for i in range(300)]
assert set(r) <= {"cara", "ceca"}, "tiene que devolver cara o ceca"
assert set(r) == {"cara", "ceca"}, "en 300 tiradas tendrían que salir las dos caras"
```

Tiene que cumplir `randint\s*\(`: Usá random.randint().

Explicación: Un número al azar entre 1 y 2 sirve como moneda: si sale 1 es cara, y si no, ceca.

Pista: Sorteá entre 1 y 2 y devolvé un texto según lo que salga.

#### Tarjeta: Elegir y mezclar

`random.choice(lista)` elige un elemento al azar. `random.shuffle(lista)` **mezcla** la lista en el lugar, como un mazo de cartas, y no devuelve nada.

`random.random()` da un número con decimales entre 0 y 1.

```python
import random
colores = ["rojo", "verde", "azul"]
print(random.choice(colores))
random.shuffle(colores)
print(colores)
```

*Ejercicio, verdadero o falso*

**3. Este código muestra una lista mezclada.**

```python
import random
x = [1, 2, 3]
print(random.shuffle(x))
```

Respuesta: **Falso**

Explicación: `shuffle` mezcla la lista pero devuelve `None`, y eso es lo que se muestra. Para ver la lista mezclada hay que mostrar `x` después.

Pista: ¿Qué devuelve shuffle?

*Ejercicio, escribir código*

**4. Escribí `sortear(nombres)`, que devuelva un nombre al azar de la lista.**

Ya escrito al empezar:

```python
import random

def sortear(nombres):
    pass
```

Una solución:

```python
import random

def sortear(nombres):
    return random.choice(nombres)
```

Pruebas:

```python
gente = ["Ana", "Leo", "Sol"]
r = [sortear(gente) for i in range(300)]
assert set(r) <= set(gente), "tiene que devolver alguien de la lista"
assert len(set(r)) == 3, "en 300 sorteos tendrían que ganar los tres alguna vez"
```

Tiene que cumplir `choice\s*\(`: Usá random.choice().

Explicación: `random.choice` hace justo eso: elige un elemento de la lista, cada uno con la misma chance.

Pista: Hay una función de random que elige de una lista.

#### Tarjeta: Repetir el azar con seed

El azar de la computadora sale de una cuenta. `random.seed(n)` fija el punto de partida: con la misma semilla salen los mismos números, en el mismo orden.

Sirve para probar un programa con azar y obtener siempre el mismo resultado.

```python
import random
random.seed(7)
print(random.randint(1, 100))
random.seed(7)
print(random.randint(1, 100))
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
import random
random.seed(1)
a = random.randint(1, 1000)
random.seed(1)
b = random.randint(1, 1000)
print(a == b)
```

- **[correcta]** `True`
- `False`
- Depende de la suerte
- Da un error

Explicación: Con la misma semilla, el primer número que sale es siempre el mismo, así que `a` y `b` son iguales.

Pista: ¿Qué pasa si se usa dos veces la misma semilla?

*Ejercicio, escribir código*

**6. Fijá la semilla en 42 con `random.seed` antes del `for`, así las 5 tiradas salen siempre iguales.**

Ya escrito al empezar:

```python
import random
for i in range(5):
    print(random.randint(1, 6))
```

Una solución:

```python
import random
random.seed(42)
for i in range(5):
    print(random.randint(1, 6))
```

Tiene que mostrar:

```
6
1
1
6
3
```

Tiene que cumplir `seed\s*\(\s*42\s*\)`: Usá random.seed(42).

Explicación: Con `random.seed(42)` al principio, las tiradas salen en el mismo orden cada vez que se ejecuta el programa.

Pista: La semilla va antes de tirar.

#### Tarjeta: Simular un dado

Con el azar se pueden **simular** cosas: tirar un dado muchas veces y contar cuánto sale cada cara. Con 600 tiradas, cada cara sale cerca de 100 veces, pero casi nunca exactamente.

Simular sirve para estimar probabilidades sin hacer la cuenta.

```python
import random
random.seed(3)
conteo = {}
for i in range(600):
    cara = random.randint(1, 6)
    conteo[cara] = conteo.get(cara, 0) + 1
for cara in range(1, 7):
    print(cara, conteo[cara])
```

*Ejercicio, elegir*

**7. Si tirás dos dados y sumás, ¿qué valores puede dar la suma?**

- **[correcta]** De 2 a 12
- De 1 a 12
- De 2 a 6
- De 0 a 12

Explicación: Lo mínimo es 1 más 1, que da 2, y lo máximo 6 más 6, que da 12.

Pista: Pensá en la suma más chica y en la más grande.

*Ejercicio, escribir código*

**8. Simulá 1000 tiradas de un dado con `random.randint(1, 6)` y mostrá cuántas veces salió el 6.**

Ya escrito al empezar:

```python
import random
random.seed(5)
```

Una solución:

```python
import random
random.seed(5)
seis = 0
for i in range(1000):
    if random.randint(1, 6) == 6:
        seis += 1
print(seis)
```

Tiene que mostrar:

```
158
```

Tiene que cumplir `\bfor\b`: Usá un for.

Tiene que cumplir `randint\s*\(\s*1\s*,\s*6\s*\)`: Tirá con random.randint(1, 6).

Explicación: Un `for` de 1000 vueltas tira el dado y un contador suma cuando sale 6. Sale cerca de un sexto de las veces, unas 167.

Pista: Un contador, un for de 1000 vueltas y un if.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. `random.randint(1, 10)` puede dar 10.**

Respuesta: **Verdadero**

Explicación: `randint` incluye los dos extremos, así que el 10 puede salir.

Pista: ¿Se incluye el segundo número?

*Alternativo, escribir código*

**2. Escribí `numero_secreto()`, que devuelva un entero al azar entre 1 y 100, incluidos.**

Ya escrito al empezar:

```python
import random

def numero_secreto():
    pass
```

Una solución:

```python
import random

def numero_secreto():
    return random.randint(1, 100)
```

Pruebas:

```python
r = [numero_secreto() for i in range(500)]
assert all(1 <= x <= 100 and x == int(x) for x in r), "tiene que dar enteros entre 1 y 100"
assert len(set(r)) > 20, "tendría que dar números distintos"
```

Tiene que cumplir `randint\s*\(`: Usá random.randint().

Explicación: `random.randint(1, 100)` incluye el 1 y el 100.

Pista: randint con los dos extremos.

*Alternativo, completar*

**3. Completá para elegir una fruta al azar.**

```python
import random
frutas = ["pera", "uva"]
print(random.___(frutas) in frutas)
```

Piezas correctas, en orden: `choice`. De más: `shuffle`, `randint`, `seed`.

Explicación: `choice` elige un elemento de la lista, así que siempre está en ella y el programa muestra `True`.

Pista: ¿Qué función elige un elemento?

*Alternativo, escribir código*

**4. Escribí `mezclar(lista)`, que devuelva una copia mezclada de la lista sin cambiar la original.**

Ya escrito al empezar:

```python
import random

def mezclar(lista):
    pass
```

Una solución:

```python
import random

def mezclar(lista):
    copia = lista[:]
    random.shuffle(copia)
    return copia
```

Pruebas:

```python
x = [1, 2, 3, 4, 5]
r = [tuple(mezclar(x)) for i in range(50)]
assert x == [1, 2, 3, 4, 5], "la lista original no tiene que cambiar"
assert all(sorted(t) == x for t in r), "la copia tiene que tener los mismos elementos"
assert len(set(r)) > 1, "tendría que salir mezclada de formas distintas"
```

Tiene que cumplir `shuffle\s*\(`: Usá random.shuffle().

Explicación: `shuffle` mezcla en el lugar y no devuelve nada. Por eso se mezcla una copia, hecha con `[:]`, y se devuelve esa.

Pista: Copiá la lista con [:] y mezclá la copia.

*Alternativo, elegir*

**5. ¿Para qué sirve `random.seed(10)`?**

- **[correcta]** Para que el azar dé siempre la misma secuencia
- Para elegir 10 números
- Para que el azar sea más rápido
- Para que nunca salga el 10

Explicación: La semilla fija el punto de partida de la cuenta que produce el azar. Con la misma semilla, salen los mismos números.

Pista: Pensá en lo que pasó con la semilla 7.

*Alternativo, escribir código*

**6. Con la semilla 2026, mostrá 3 números al azar del 1 al 10 usando `random.randint`, uno por línea.**

Ya escrito al empezar:

```python
import random
```

Una solución:

```python
import random
random.seed(2026)
for i in range(3):
    print(random.randint(1, 10))
```

Tiene que mostrar:

```
2
6
9
```

Tiene que cumplir `seed\s*\(\s*2026\s*\)`: Usá random.seed(2026).

Explicación: La semilla va primero. Después, cada `randint(1, 10)` da el siguiente número de la secuencia de esa semilla.

Pista: random.seed(2026) y después tres randint.

*Alternativo, elegir*

**7. Si tirás una moneda 1000 veces, ¿qué es lo más probable?**

- **[correcta]** Que salga cara cerca de 500 veces, pero no justo 500
- Que salga cara exactamente 500 veces
- Que salga siempre lo mismo
- Que salga cara las 1000 veces

Explicación: Con muchas tiradas, cada lado sale cerca de la mitad de las veces. Que sea exactamente 500 es posible, pero poco probable.

Pista: Pensá en el dado de 600 tiradas.

*Alternativo, escribir código*

**8. Simulá 500 tiradas de dos dados, con `random.randint(1, 6)` para cada uno, y mostrá cuántas veces la suma dio 7.**

Ya escrito al empezar:

```python
import random
random.seed(8)
```

Una solución:

```python
import random
random.seed(8)
siete = 0
for i in range(500):
    a = random.randint(1, 6)
    b = random.randint(1, 6)
    if a + b == 7:
        siete += 1
print(siete)
```

Tiene que mostrar:

```
86
```

Tiene que cumplir `\bfor\b`: Usá un for.

Explicación: En cada vuelta se tiran los dos dados y se revisa la suma. El 7 es la suma más común: sale cerca de un sexto de las veces.

Pista: Dos randint por vuelta y un contador.

### py3-06 · Fechas

Creás fechas, calculás cuántos días faltan, sumás días y averiguás qué día de la semana cae algo.

#### Tarjeta: Crear fechas

El módulo `datetime` trabaja con fechas. `date(año, mes, día)` crea una fecha, que se muestra en el formato año-mes-día.

Cada fecha tiene sus partes: `.year`, `.month` y `.day`. `date.today()` da la fecha de hoy, según el reloj del dispositivo.

```python
from datetime import date
fecha = date(2026, 7, 9)
print(fecha)
print(fecha.year, fecha.month, fecha.day)
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
from datetime import date
d = date(2026, 5, 25)
print(d.month)
```

- **[correcta]** `5`
- `25`
- `2026`
- `mayo`

Explicación: `.month` da el número del mes: mayo es el 5.

Pista: El orden al crear la fecha es año, mes y día.

*Ejercicio, escribir código*

**2. Creá la fecha del 20 de junio de 2026 en la variable `dia_bandera` y mostrala.**

Ya escrito al empezar:

```python
from datetime import date
```

Una solución:

```python
from datetime import date
dia_bandera = date(2026, 6, 20)
print(dia_bandera)
```

Tiene que mostrar:

```
2026-06-20
```

Pruebas:

```python
assert dia_bandera == date(2026, 6, 20), "dia_bandera tiene que ser el 20 de junio de 2026"
```

Explicación: `date` recibe el año, el mes y el día, en ese orden. Al mostrarla, queda como 2026-06-20.

Pista: date(año, mes, día).

#### Tarjeta: Restar fechas

Restar dos fechas da la **distancia** entre ellas, y `.days` dice cuántos días son. Así se calcula cuánto falta para algo o cuántos días pasaron.

Las fechas también se comparan con `<`, `>` y `==`: la más temprana es la menor.

```python
from datetime import date
inicio = date(2026, 3, 1)
fin = date(2026, 12, 28)
diferencia = fin - inicio
print(diferencia.days)
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
from datetime import date
print((date(2026, 1, 31) - date(2026, 1, 1)).days)
```

- **[correcta]** `30`
- `31`
- `1`
- `-30`

Explicación: Del 1 al 31 de enero hay 30 días de diferencia: la resta cuenta los saltos de un día al otro.

Pista: Del 1 al 2 hay un día de diferencia.

*Ejercicio, escribir código*

**4. Calculá cuántos días faltan desde `hoy` hasta `vacaciones` y mostralo.**

Ya escrito al empezar:

```python
from datetime import date
hoy = date(2026, 12, 28)
vacaciones = date(2027, 1, 15)
```

Una solución:

```python
from datetime import date
hoy = date(2026, 12, 28)
vacaciones = date(2027, 1, 15)
print((vacaciones - hoy).days)
```

Tiene que mostrar:

```
18
```

Tiene que cumplir `vacaciones\s*-\s*hoy`: Restá vacaciones - hoy.

Explicación: Se resta la fecha más temprana a la más tardía y `.days` da los días: 18. Python cuenta solo el cambio de año.

Pista: La más tardía menos la más temprana, y después .days.

#### Tarjeta: Sumar días con timedelta

`timedelta` representa una cantidad de tiempo, como 7 días. Sumada a una fecha da otra fecha, y restada, una anterior.

Python se encarga de los meses de 30 y 31 días, de febrero y de los cambios de año.

```python
from datetime import date, timedelta
hoy = date(2026, 12, 28)
print(hoy + timedelta(days=7))
print(hoy - timedelta(days=30))
```

*Ejercicio, completar*

**5. Completá para mostrar la fecha 10 días después.**

```python
from datetime import date, timedelta
d = date(2026, 2, 25)
print(d + ___(days=10))
```

Piezas correctas, en orden: `timedelta`. De más: `date`, `days`, `int`.

Explicación: `timedelta(days=10)` son 10 días. Febrero de 2026 tiene 28 días, así que se pasa a marzo.

Pista: ¿Qué representa una cantidad de días?

*Ejercicio, escribir código*

**6. Un préstamo de libro dura 14 días. Escribí `vencimiento(fecha)`, que devuelva la fecha en que hay que devolverlo.**

Ya escrito al empezar:

```python
from datetime import date, timedelta

def vencimiento(fecha):
    pass
```

Una solución:

```python
from datetime import date, timedelta

def vencimiento(fecha):
    return fecha + timedelta(days=14)
```

Pruebas:

```python
assert vencimiento(date(2026, 12, 20)) == date(2027, 1, 3), "del 20/12/2026 tendría que dar el 3/1/2027"
assert vencimiento(date(2026, 3, 1)) == date(2026, 3, 15), "del 1/3 tendría que dar el 15/3"
```

Tiene que cumplir `timedelta\s*\(`: Usá timedelta.

Explicación: Sumar `timedelta(days=14)` da la fecha 14 días después, aunque cambie el mes o el año.

Pista: Sumale a la fecha un timedelta.

#### Tarjeta: El día de la semana

`weekday()` da el día de la semana como número: 0 es lunes y 6 es domingo. Con una lista de nombres en castellano, ese número sirve de posición.

`strftime` arma textos con formato: `fecha.strftime("%d/%m/%Y")` muestra la fecha como en la Argentina.

```python
from datetime import date
dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
fecha = date(2026, 7, 9)
print(dias[fecha.weekday()])
print(fecha.strftime("%d/%m/%Y"))
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
from datetime import date
print(date(2026, 12, 25).strftime("%d/%m/%Y"))
```

- **[correcta]** `25/12/2026`
- `2026-12-25`
- `12/25/2026`
- `25-12-2026`

Explicación: `%d` es el día, `%m` el mes y `%Y` el año, separados por las barras que se escriben en el formato.

Pista: Fijate el orden y los separadores del formato.

*Ejercicio, escribir código*

**8. Escribí `es_finde(fecha)`, que devuelva `True` si la fecha cae sábado o domingo.**

Ya escrito al empezar:

```python
from datetime import date

def es_finde(fecha):
    pass
```

Una solución:

```python
from datetime import date

def es_finde(fecha):
    return fecha.weekday() >= 5
```

Pruebas:

```python
assert es_finde(date(2026, 12, 26)) == True, "el 26/12/2026 es sábado"
assert es_finde(date(2026, 12, 27)) == True, "el 27/12/2026 es domingo"
assert es_finde(date(2026, 12, 28)) == False, "el 28/12/2026 es lunes"
```

Tiene que cumplir `weekday\s*\(`: Usá weekday().

Explicación: El sábado es el 5 y el domingo el 6, así que alcanza con preguntar si `weekday()` es 5 o más.

Pista: ¿Qué números corresponden al sábado y al domingo?

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. Este código muestra `9/7/2026`.**

```python
from datetime import date
print(date(2026, 7, 9))
```

Respuesta: **Falso**

Explicación: Una fecha se muestra en el formato año-mes-día: `2026-07-09`. Para otro formato hace falta `strftime`.

Pista: ¿En qué formato se muestra una fecha?

*Alternativo, escribir código*

**2. Mostrá el año que viene: el año de `fecha` más 1.**

Ya escrito al empezar:

```python
from datetime import date
fecha = date(2026, 12, 28)
```

Una solución:

```python
from datetime import date
fecha = date(2026, 12, 28)
print(fecha.year + 1)
```

Tiene que mostrar:

```
2027
```

Tiene que cumplir `\.year`: Usá .year.

Explicación: `.year` da el año como número, así que se le puede sumar 1.

Pista: Usá .year.

*Alternativo, elegir*

**3. ¿Qué muestra este código?**

```python
from datetime import date
print(date(2026, 3, 1) > date(2026, 2, 28))
```

- **[correcta]** `True`
- `False`
- Da un error
- `1`

Explicación: Las fechas se comparan: el 1 de marzo viene después del 28 de febrero, así que es mayor.

Pista: ¿Cuál de las dos fechas es más tardía?

*Alternativo, escribir código*

**4. Escribí `dias_vividos(nacimiento, hoy)`, que devuelva cuántos días pasaron entre las dos fechas.**

Ya escrito al empezar:

```python
from datetime import date

def dias_vividos(nacimiento, hoy):
    pass
```

Una solución:

```python
from datetime import date

def dias_vividos(nacimiento, hoy):
    return (hoy - nacimiento).days
```

Pruebas:

```python
assert dias_vividos(date(2026, 1, 1), date(2026, 1, 11)) == 10, "del 1 al 11 de enero hay 10 días"
assert dias_vividos(date(2025, 12, 28), date(2026, 12, 28)) == 365, "un año de 2026 tiene 365 días"
```

Tiene que cumplir `\.days`: Usá .days.

Explicación: La resta da la distancia y `.days` la pasa a días.

Pista: Restá y usá .days.

*Alternativo, elegir*

**5. ¿Qué muestra este código?**

```python
from datetime import date, timedelta
print(date(2026, 12, 31) + timedelta(days=1))
```

- **[correcta]** `2027-01-01`
- `2026-12-32`
- `2026-13-01`
- Da un error

Explicación: `timedelta` sabe que después del 31 de diciembre viene el 1 de enero del año siguiente.

Pista: ¿Qué día viene después del 31 de diciembre?

*Alternativo, escribir código*

**6. `hoy` es lunes. Mostrá las fechas de los 3 lunes siguientes, sumando 7 días cada vez.**

Ya escrito al empezar:

```python
from datetime import date, timedelta
hoy = date(2026, 12, 28)
```

Una solución:

```python
from datetime import date, timedelta
hoy = date(2026, 12, 28)
for i in range(1, 4):
    print(hoy + timedelta(days=7 * i))
```

Tiene que mostrar:

```
2027-01-04
2027-01-11
2027-01-18
```

Tiene que cumplir `timedelta\s*\(`: Usá timedelta.

Explicación: Cada lunes está 7 días después del anterior: se suman 7, 14 y 21 días.

Pista: Un for de 1 a 3 que sume 7 por i días.

*Alternativo, unir con flechas*

**7. Uní cada número de `weekday()` con su día.**

- `0` con lunes
- `4` con viernes
- `5` con sábado
- `6` con domingo

Explicación: `weekday()` empieza en 0 el lunes y termina en 6 el domingo.

Pista: El lunes es el 0.

*Alternativo, escribir código*

**8. Mostrá en castellano qué día de la semana cae `fecha`.**

Ya escrito al empezar:

```python
from datetime import date
dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
fecha = date(2027, 1, 1)
```

Una solución:

```python
from datetime import date
dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
fecha = date(2027, 1, 1)
print(dias[fecha.weekday()])
```

Tiene que mostrar:

```
viernes
```

Tiene que cumplir `weekday\s*\(`: Usá weekday().

Explicación: `weekday()` da 4, y la posición 4 de la lista es `viernes`.

Pista: Usá weekday() como posición de la lista.

## Unidad: Archivos

### py3-07 · Escribir un archivo

Guardás datos en archivos de texto: creás, reemplazás y agregás líneas.

#### Tarjeta: Escribir con open y write

Para guardar datos que duren, se escriben en un **archivo**. `open(nombre, "w")` abre un archivo para escribir, y lo crea si no existe. `write` le agrega texto y `close()` lo cierra, dejando todo guardado.

En la app, cada programa corre en una carpeta propia que se vacía al terminar: el archivo existe mientras corre el programa.

```python
archivo = open("saludo.txt", "w")
archivo.write("Hola desde Python")
archivo.close()
print(open("saludo.txt").read())
```

*Ejercicio, elegir*

**1. ¿Qué hace `open("datos.txt", "w")`?**

- **[correcta]** Abre el archivo para escribir, y lo crea si no existe
- Muestra lo que tiene el archivo
- Borra el archivo para siempre
- Abre el archivo solo para leer

Explicación: El modo `"w"` es para escribir. Si el archivo no existe, Python lo crea.

Pista: La w viene de write, escribir.

*Ejercicio, escribir código*

**2. Escribí el texto `yerba` en el archivo `compras.txt` y cerralo.**

Una solución:

```python
f = open("compras.txt", "w")
f.write("yerba")
f.close()
```

Pruebas:

```python
assert open("compras.txt").read() == "yerba", "compras.txt tiene que tener el texto yerba"
```

Tiene que cumplir `\bopen\s*\(`: Abrí el archivo con open().

Tiene que cumplir `\.write\s*\(`: Escribí con write().

Explicación: Se abre en modo `"w"`, se escribe con `write` y se cierra con `close()`. La prueba lee el archivo y revisa que diga `yerba`.

Pista: open con "w", write y close.

#### Tarjeta: Cerrar solo con with

La forma recomendada es `with open(...) as f:`. Adentro del bloque se usa el archivo, y al salir del bloque Python lo **cierra solo**, aunque haya un error.

Así no hay que acordarse de `close()`.

```python
with open("nota.txt", "w") as f:
    f.write("Comprar pan")

with open("nota.txt") as f:
    print(f.read())
```

*Ejercicio, completar*

**3. Completá para abrir el archivo con `with`.**

```python
with open("a.txt", "w") ___ f:
    f.write("ok")
with open("a.txt") as f:
    print(f.read())
```

Piezas correctas, en orden: `as`. De más: `in`, `is`, `=`.

Explicación: La forma es `with open(...) as f:`. Después de `as` va el nombre con el que se usa el archivo adentro del bloque.

Pista: Es una palabra de dos letras.

*Ejercicio, ordenar*

**4. Ordená las líneas para guardar `Hola` en `x.txt` y después mostrarlo.**

Orden correcto:

```python
with open("x.txt", "w") as f:
    f.write("Hola")
with open("x.txt") as f:
    print(f.read())
```

Explicación: Primero se escribe, en modo `"w"`, y después se abre de nuevo para leer. Si se leyera primero, el archivo todavía no existiría.

Pista: No se puede leer algo que todavía no se escribió.

#### Tarjeta: Reemplazar o agregar

El modo `"w"` **borra** lo que había y empieza de cero. El modo `"a"`, de agregar, escribe **al final**, sin borrar.

Si querés ir sumando datos a un archivo, como un registro de gastos, usá `"a"`.

```python
with open("log.txt", "w") as f:
    f.write("uno\n")
with open("log.txt", "a") as f:
    f.write("dos\n")
with open("log.txt") as f:
    print(f.read())
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
with open("x.txt", "w") as f:
    f.write("A")
with open("x.txt", "w") as f:
    f.write("B")
with open("x.txt") as f:
    print(f.read())
```

- **[correcta]** `B`
- `AB`
- `A`
- `BA`

Explicación: La segunda vez se abre otra vez en modo `"w"`, que borra lo anterior. Solo queda `B`.

Pista: ¿Qué hace el modo w con lo que ya había?

*Ejercicio, escribir código*

**6. Agregá la línea `Gasto: 1500`, con su salto de línea, al final de `gastos.txt`, sin borrar lo que ya tiene.**

Archivo `gastos.txt`:

```
Gasto: 800

```

Una solución:

```python
with open("gastos.txt", "a") as f:
    f.write("Gasto: 1500\n")
```

Pruebas:

```python
assert open("gastos.txt").read() == "Gasto: 800\nGasto: 1500\n", "gastos.txt tendría que tener las dos líneas, en orden"
```

Tiene que cumplir `["\']a["\']`: Abrí el archivo en modo "a".

Explicación: Con el modo `"a"` el texto se suma al final y lo que había se conserva.

Pista: Abrí el archivo en modo "a".

#### Tarjeta: Saltos de línea

`write` no agrega saltos de línea solo, a diferencia de `print`. Para que cada dato quede en su renglón, hay que sumar `"\n"` al final.

`write` solo acepta texto: los números se pasan con `str` o con una f-string.

```python
nombres = ["Ana", "Leo", "Sol"]
with open("lista.txt", "w") as f:
    for n in nombres:
        f.write(n + "\n")
with open("lista.txt") as f:
    print(f.read())
```

*Ejercicio, verdadero o falso*

**7. Este código guarda los dos números en renglones distintos.**

```python
with open("n.txt", "w") as f:
    f.write("1")
    f.write("2")
with open("n.txt") as f:
    print(f.read())
```

Respuesta: **Falso**

Explicación: `write` no agrega el salto de línea, así que el archivo queda con `12`, todo junto. Hacía falta escribir `"1\n"`.

Pista: ¿write agrega un salto de línea al final?

*Ejercicio, escribir código*

**8. Guardá en `tabla.txt` la tabla del 3, del 1 al 5, con una línea por número, como `3 x 1 = 3`.**

Una solución:

```python
with open("tabla.txt", "w") as f:
    for i in range(1, 6):
        f.write(f"3 x {i} = {3 * i}\n")
```

Pruebas:

```python
assert open("tabla.txt").read() == "3 x 1 = 3\n3 x 2 = 6\n3 x 3 = 9\n3 x 4 = 12\n3 x 5 = 15\n", "tabla.txt no tiene las líneas pedidas"
```

Tiene que cumplir `\.write\s*\(`: Escribí con write().

Explicación: Un `for` arma cada línea con una f-string y le suma el salto de línea. La prueba lee el archivo completo.

Pista: Un for adentro del with, y cada línea termina en \n.

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para abrir el archivo en modo escritura.**

```python
f = open("hola.txt", ___)
f.write("Hola")
f.close()
print(open("hola.txt").read())
```

Piezas correctas, en orden: `"w"`. De más: `"r"`, `w`, `"x.txt"`.

Explicación: El modo va entre comillas: `"w"`. Sin comillas, Python buscaría una variable llamada `w`.

Pista: El modo es un texto.

*Alternativo, escribir código*

**2. Guardá el texto `Salta` en `ciudad.txt` y después mostrá `Guardado`.**

Una solución:

```python
with open("ciudad.txt", "w") as f:
    f.write("Salta")
print("Guardado")
```

Tiene que mostrar:

```
Guardado
```

Pruebas:

```python
assert open("ciudad.txt").read() == "Salta", "ciudad.txt tiene que tener el texto Salta"
```

Explicación: Se escribe el archivo y después se avisa con `print`. La prueba revisa también que el archivo tenga `Salta`.

Pista: Escribí el archivo y después usá print.

*Alternativo, elegir*

**3. ¿Qué ventaja tiene `with open(...) as f`?**

- **[correcta]** Cierra el archivo solo al terminar el bloque
- Escribe más rápido
- Crea dos copias del archivo
- Hace que el archivo no se pueda borrar

Explicación: Al salir del bloque, Python cierra el archivo aunque haya habido un error. Así no queda nada sin guardar.

Pista: ¿Qué pasa al terminar el bloque?

*Alternativo, escribir código*

**4. Reescribí el programa con `with`, para no tener que cerrar el archivo a mano.**

Ya escrito al empezar:

```python
f = open("dia.txt", "w")
f.write("Lunes")
f.close()
```

Una solución:

```python
with open("dia.txt", "w") as f:
    f.write("Lunes")
```

Pruebas:

```python
assert open("dia.txt").read() == "Lunes", "dia.txt tiene que tener el texto Lunes"
```

Tiene que cumplir `with\s+open`: Usá with open(...).

Explicación: Con `with`, el archivo se cierra solo al terminar el bloque, así que el `close()` ya no hace falta.

Pista: El write va adentro del bloque, con sangría.

*Alternativo, completar*

**5. Completá para que el archivo termine con `AB`.**

```python
with open("x.txt", "w") as f:
    f.write("A")
with open("x.txt", ___) as f:
    f.write("B")
with open("x.txt") as f:
    print(f.read())
```

Piezas correctas, en orden: `"a"`. De más: `"w"`, `"r"`, `a`.

Explicación: Con `"a"` el segundo texto se agrega al final. Con `"w"` se borraría la `A`.

Pista: ¿Qué modo agrega sin borrar?

*Alternativo, escribir código*

**6. Registrá tres visitas: con un `for`, agregá tres veces la línea `visita` al final de `visitas.txt`.**

Archivo `visitas.txt`:

```
visita

```

Una solución:

```python
for i in range(3):
    with open("visitas.txt", "a") as f:
        f.write("visita\n")
```

Pruebas:

```python
assert open("visitas.txt").read() == "visita\n" * 4, "visitas.txt tendría que terminar con cuatro líneas"
```

Tiene que cumplir `\bfor\b`: Usá un for.

Tiene que cumplir `["\']a["\']`: Abrí el archivo en modo "a".

Explicación: El modo `"a"` agrega al final sin borrar, así que la línea que ya había se conserva y quedan cuatro.

Pista: Un for y adentro un with con modo "a".

*Alternativo, elegir*

**7. ¿Cuántas líneas muestra este código?**

```python
with open("x.txt", "w") as f:
    f.write("a\nb\nc\n")
with open("x.txt") as f:
    print(f.read())
```

- **[correcta]** 3
- 1
- 4
- 6

Explicación: El texto tiene tres saltos de línea, así que el archivo tiene tres renglones: `a`, `b` y `c`.

Pista: Contá los \n.

*Alternativo, escribir código*

**8. Guardá cada precio de `precios` en `precios.txt`, uno por línea.**

Ya escrito al empezar:

```python
precios = [450, 1200, 3800]
```

Una solución:

```python
precios = [450, 1200, 3800]
with open("precios.txt", "w") as f:
    for p in precios:
        f.write(str(p) + "\n")
```

Pruebas:

```python
assert open("precios.txt").read() == "450\n1200\n3800\n", "precios.txt tiene que tener un precio por línea"
```

Tiene que cumplir `\.write\s*\(`: Escribí con write().

Explicación: `write` solo acepta texto, así que cada número se convierte con `str`, y se le suma el salto de línea.

Pista: Convertí cada precio con str y sumale "\n".

### py3-08 · Leer un archivo

Leés archivos de texto completos o línea por línea, los limpiás y manejás el caso de que no existan.

#### Tarjeta: Leer todo con read

Para leer, se abre el archivo sin modo, o con `"r"`, de leer. `read()` devuelve **todo** el contenido como un solo texto, con sus saltos de línea.

En los ejercicios, el archivo ya existe en la carpeta del programa: lo podés abrir arriba del código para ver qué tiene.

```python
with open("nota.txt", "w") as f:
    f.write("El sendero sube\ny baja la montaña\n")

with open("nota.txt") as f:
    texto = f.read()
print(texto.split())
print(len(texto.split()))
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
with open("a.txt", "w") as f:
    f.write("uno dos tres")
with open("a.txt") as f:
    print(len(f.read().split()))
```

- **[correcta]** `3`
- `1`
- `12`
- `13`

Explicación: `read()` da el texto completo y `split()` lo parte en tres palabras.

Pista: Contá las palabras del archivo.

*Ejercicio, escribir código*

**2. Leé `mensaje.txt` y mostrá su contenido en mayúsculas.**

Archivo `mensaje.txt`:

```
nos vemos en la plaza
```

Una solución:

```python
with open("mensaje.txt") as f:
    print(f.read().upper())
```

Tiene que mostrar:

```
NOS VEMOS EN LA PLAZA
```

Tiene que cumplir `\bopen\s*\(`: Abrí el archivo con open().

Explicación: `read()` devuelve el texto completo, y `upper()` lo pasa a mayúsculas antes de mostrarlo.

Pista: Abrí el archivo, leelo con read() y usá upper().

#### Tarjeta: Recorrer las líneas

Un `for` sobre el archivo lo recorre **línea por línea**, y `readlines()` devuelve una lista con todas las líneas.

Cada línea trae su salto de línea al final, el `\n`, como se ve en la lista.

```python
with open("compras.txt", "w") as f:
    f.write("pan\nleche\nyerba\n")

with open("compras.txt") as f:
    lineas = f.readlines()
print(len(lineas))
print(lineas)
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
with open("x.txt", "w") as f:
    f.write("a\nb\nc\n")
total = 0
with open("x.txt") as f:
    for linea in f:
        total += 1
print(total)
```

- **[correcta]** `3`
- `1`
- `6`
- `4`

Explicación: El `for` da una vuelta por cada línea del archivo, y hay tres.

Pista: ¿Cuántas líneas tiene el archivo?

*Ejercicio, escribir código*

**4. Contá cuántas líneas de `asistencia.txt` empiezan con `presente` y mostrá el número.**

Archivo `asistencia.txt`:

```
presente
ausente
presente
presente

```

Una solución:

```python
n = 0
with open("asistencia.txt") as f:
    for linea in f:
        if linea.startswith("presente"):
            n += 1
print(n)
```

Tiene que mostrar:

```
3
```

Tiene que cumplir `\bfor\b`: Recorré las líneas con un for.

Explicación: Se recorre el archivo línea por línea, y `startswith` revisa cómo empieza cada una.

Pista: Un for sobre el archivo y un if con startswith.

#### Tarjeta: Limpiar con strip

El `\n` del final de cada línea molesta: hace que `"Ana\n"` no sea igual a `"Ana"` y que `print` deje renglones vacíos. Por eso, al leer, se limpia cada línea con `strip()`.

```python
with open("nombres.txt", "w") as f:
    f.write("Ana\nLeo\n")

with open("nombres.txt") as f:
    for linea in f:
        nombre = linea.strip()
        print(f"[{nombre}]")
```

*Ejercicio, verdadero o falso*

**5. Este código muestra `True`.**

```python
with open("x.txt", "w") as f:
    f.write("sol\n")
with open("x.txt") as f:
    for linea in f:
        print(linea == "sol")
```

Respuesta: **Falso**

Explicación: La línea leída es `"sol\n"`, con el salto de línea al final, así que no es igual a `"sol"`. Con `linea.strip()` daría `True`.

Pista: ¿Qué tiene la línea al final?

*Ejercicio, escribir código*

**6. Sumá los números de `ventas.txt`, uno por línea, y mostrá el total.**

Archivo `ventas.txt`:

```
1500
2300
800

```

Una solución:

```python
total = 0
with open("ventas.txt") as f:
    for linea in f:
        total += int(linea.strip())
print(total)
```

Tiene que mostrar:

```
4600
```

Tiene que cumplir `\bopen\s*\(`: Abrí el archivo con open().

Explicación: Cada línea es un texto: se limpia con `strip()`, se convierte con `int` y se acumula.

Pista: Recorré las líneas y convertí cada una con int.

#### Tarjeta: Archivos que no existen

Abrir para leer un archivo que no existe da `FileNotFoundError`. Es común la primera vez que corre un programa, antes de haber guardado nada.

Con `try` y `except FileNotFoundError` se puede avisar o empezar con datos vacíos.

```python
try:
    with open("no_existe.txt") as f:
        print(f.read())
except FileNotFoundError:
    print("Todavía no hay datos guardados")
```

*Ejercicio, elegir*

**7. ¿Qué pasa al ejecutar este código?**

```python
with open("fantasma.txt") as f:
    print(f.read())
```

- **[correcta]** Da un error
- No muestra nada
- Crea el archivo vacío
- Muestra `fantasma.txt`

Explicación: Abrir para leer un archivo que no existe da `FileNotFoundError`. Solo los modos de escritura lo crean.

Pista: ¿Existe el archivo?

*Ejercicio, escribir código*

**8. Leé `puntaje.txt` y mostrá su contenido. Si el archivo no existe, mostrá `0`.**

Ya escrito al empezar:

```python
with open("puntaje.txt") as f:
    print(f.read())
```

Una solución:

```python
try:
    with open("puntaje.txt") as f:
        print(f.read())
except FileNotFoundError:
    print(0)
```

Tiene que mostrar:

```
0
```

Tiene que cumplir `except\s+FileNotFoundError`: Atrapá el FileNotFoundError.

Explicación: Acá el archivo no existe, así que el `except` atrapa el `FileNotFoundError` y muestra 0.

Pista: Envolvé la lectura en un try.

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para leer todo el archivo.**

```python
with open("x.txt", "w") as f:
    f.write("hola")
with open("x.txt") as f:
    print(f.___())
```

Piezas correctas, en orden: `read`. De más: `write`, `open`, `close`.

Explicación: `read()` devuelve el contenido completo como un texto.

Pista: ¿Qué método lee?

*Alternativo, escribir código*

**2. Leé `cuento.txt` y mostrá cuántas palabras tiene.**

Archivo `cuento.txt`:

```
Había una vez un gato
que subía al cerro todos los días

```

Una solución:

```python
with open("cuento.txt") as f:
    print(len(f.read().split()))
```

Tiene que mostrar:

```
12
```

Tiene que cumplir `\bopen\s*\(`: Abrí el archivo con open().

Explicación: `read()` da todo el texto y `split()` lo parte en palabras, sin importar los saltos de línea.

Pista: Combiná read, split y len.

*Alternativo, elegir*

**3. ¿Qué muestra este código?**

```python
with open("x.txt", "w") as f:
    f.write("rojo\nazul\n")
with open("x.txt") as f:
    lineas = f.readlines()
print(lineas[1].strip())
```

- **[correcta]** `azul`
- `rojo`
- `['azul']`
- Da un error

Explicación: `readlines()` da la lista de líneas, y la posición 1 es la segunda: `azul`.

Pista: La posición 1 es la segunda.

*Alternativo, escribir código*

**4. Mostrá solo las líneas de `tareas.txt` que empiezan con `[ ]`, las pendientes, sin renglones vacíos entre medio.**

Archivo `tareas.txt`:

```
[x] pagar la luz
[ ] comprar pan
[x] llamar a Ana
[ ] estudiar Python

```

Una solución:

```python
with open("tareas.txt") as f:
    for linea in f:
        if linea.startswith("[ ]"):
            print(linea.strip())
```

Tiene que mostrar:

```
[ ] comprar pan
[ ] estudiar Python
```

Tiene que cumplir `\bfor\b`: Recorré las líneas con un for.

Explicación: Se recorren las líneas y se muestran las que empiezan con `[ ]`. El `strip()` evita el renglón vacío que dejaría el `\n`.

Pista: Usá startswith y strip.

*Alternativo, elegir*

**5. ¿Por qué conviene usar `strip()` en cada línea que se lee?**

- **[correcta]** Porque cada línea trae un salto de línea al final
- Porque las líneas vienen en mayúsculas
- Porque sin strip no se puede usar for
- Porque borra el archivo después de leerlo

Explicación: Cada línea leída termina en `\n`, que molesta al comparar y al mostrar. `strip()` lo saca.

Pista: ¿Qué tiene cada línea al final?

*Alternativo, escribir código*

**6. Leé `invitados.txt` y mostrá si `Leo` está en la lista de invitados: `True` o `False`.**

Archivo `invitados.txt`:

```
Ana
Leo
Sol

```

Una solución:

```python
nombres = []
with open("invitados.txt") as f:
    for linea in f:
        nombres.append(linea.strip())
print("Leo" in nombres)
```

Tiene que mostrar:

```
True
```

Tiene que cumplir `\bopen\s*\(`: Abrí el archivo con open().

Explicación: Si se guardan las líneas limpias con `strip()`, `"Leo"` coincide con la línea `"Leo\n"` del archivo.

Pista: Guardá cada nombre limpio en una lista y preguntá con in.

*Alternativo, verdadero o falso*

**7. Abrir con `open("x.txt", "w")` un archivo que no existe da `FileNotFoundError`.**

Respuesta: **Falso**

Explicación: El modo `"w"` crea el archivo si no existe. El error aparece al intentar leer un archivo que no está.

Pista: ¿Qué hace el modo w si el archivo no existe?

*Alternativo, escribir código*

**8. Escribí `leer_o_vacio(nombre)`, que devuelva el contenido del archivo, o un texto vacío si no existe.**

Ya escrito al empezar:

```python
def leer_o_vacio(nombre):
    pass
```

Archivo `datos.txt`:

```
hola
```

Una solución:

```python
def leer_o_vacio(nombre):
    try:
        with open(nombre) as f:
            return f.read()
    except FileNotFoundError:
        return ""
```

Pruebas:

```python
assert leer_o_vacio("datos.txt") == "hola", "con datos.txt tendría que devolver hola"
assert leer_o_vacio("no_esta.txt") == "", "si el archivo no existe tendría que devolver un texto vacío"
```

Tiene que cumplir `except\s+FileNotFoundError`: Atrapá el FileNotFoundError.

Explicación: Si el archivo existe, se devuelve lo que tiene. Si no, el `except` devuelve un texto vacío en lugar de cortar el programa.

Pista: Un try con la lectura y un except FileNotFoundError.

### py3-09 · Datos en CSV

Leés tablas guardadas como texto, partís cada fila en columnas y sacás cuentas con ellas.

#### Tarjeta: El formato CSV

Un **CSV** es una tabla guardada como texto: cada línea es una fila y las columnas se separan con comas. La primera línea suele tener los **encabezados**, con el nombre de cada columna.

Casi todas las planillas y muchos bancos exportan CSV, así que sirve para analizar datos reales.

```python
with open("gastos.csv", "w") as f:
    f.write("fecha,rubro,monto\n")
    f.write("01/12,super,45000\n")
    f.write("03/12,luz,30000\n")

with open("gastos.csv") as f:
    print(f.read())
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
fila = "03/12,luz,30000"
print(len(fila.split(",")))
```

- **[correcta]** `3`
- `1`
- `15`
- `2`

Explicación: La fila tiene dos comas, así que se parte en tres valores: la fecha, el rubro y el monto.

Pista: Contá los pedazos que quedan entre las comas.

*Ejercicio, escribir código*

**2. Mostrá los encabezados de `datos.csv`, uno por línea.**

Archivo `datos.csv`:

```
producto,precio,stock
pan,450,20

```

Una solución:

```python
with open("datos.csv") as f:
    encabezados = f.readline().strip().split(",")
for e in encabezados:
    print(e)
```

Tiene que mostrar:

```
producto
precio
stock
```

Tiene que cumplir `\.split\s*\(`: Partí la línea con split().

Explicación: La primera línea tiene los encabezados: se lee con `readline()`, se limpia y se parte en las comas.

Pista: Leé la primera línea con readline() y partila con split(",").

#### Tarjeta: Partir una fila

Para usar una fila, se le saca el salto de línea con `strip()` y se la parte en las comas con `split(",")`. Queda una lista con un valor por columna.

Todos los valores son texto: los números hay que convertirlos con `int` o `float` antes de hacer cuentas.

```python
fila = "01/12,super,45000\n"
partes = fila.strip().split(",")
print(partes)
print(int(partes[2]) * 2)
```

*Ejercicio, completar*

**3. Completá para quedarte con la ciudad de la fila.**

```python
fila = "Ana,30,Salta"
ciudad = fila.___(",")[___]
print(ciudad)
```

Piezas correctas, en orden: `split`, `2`. De más: `strip`, `3`, `join`.

Explicación: Al partir en las comas queda `["Ana", "30", "Salta"]`, y la ciudad está en la posición 2.

Pista: Las posiciones empiezan en 0.

*Ejercicio, escribir código*

**4. `notas.csv` tiene `nombre,nota` en cada línea. Mostrá cada nombre con su nota, como `Ana: 9`.**

Archivo `notas.csv`:

```
Ana,9
Leo,7
Sol,10

```

Una solución:

```python
with open("notas.csv") as f:
    for linea in f:
        nombre, nota = linea.strip().split(",")
        print(f"{nombre}: {nota}")
```

Tiene que mostrar:

```
Ana: 9
Leo: 7
Sol: 10
```

Tiene que cumplir `\.split\s*\(`: Partí cada línea con split().

Explicación: Cada línea se limpia y se parte en dos valores, que se pueden desarmar directamente en dos variables.

Pista: Partí cada línea con split(",").

#### Tarjeta: Sumar una columna

Para sumar una columna se recorren las filas, se toma la columna que importa y se acumula.

El encabezado no es un dato: `f.readline()` lee la primera línea y la descarta antes del `for`.

```python
with open("gastos.csv", "w") as f:
    f.write("fecha,rubro,monto\n01/12,super,45000\n03/12,luz,30000\n07/12,super,12000\n")

total = 0
with open("gastos.csv") as f:
    f.readline()
    for linea in f:
        partes = linea.strip().split(",")
        total += int(partes[2])
print(total)
```

*Ejercicio, elegir*

**5. ¿Qué pasa al ejecutar este código?**

```python
with open("x.csv", "w") as f:
    f.write("monto\n100\n200\n")
total = 0
with open("x.csv") as f:
    for linea in f:
        total += int(linea)
print(total)
```

- **[correcta]** Da un error
- Muestra `300`
- Muestra `0`
- Muestra `100200`

Explicación: No se descartó el encabezado: la primera línea es `monto`, e `int` no puede convertir esa palabra.

Pista: ¿Qué tiene la primera línea?

*Ejercicio, escribir código*

**6. Sumá solo los gastos del rubro `super` de `gastos.csv` y mostrá el total.**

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
total = 0
with open("gastos.csv") as f:
    f.readline()
    for linea in f:
        fecha, rubro, monto = linea.strip().split(",")
        if rubro == "super":
            total += int(monto)
print(total)
```

Tiene que mostrar:

```
57000
```

Tiene que cumplir `\.split\s*\(`: Partí cada fila con split().

Explicación: Se descarta el encabezado, se parte cada fila y el `if` deja pasar solo las del super: 45000 más 12000.

Pista: Descartá el encabezado y usá un if con la columna del rubro.

#### Tarjeta: El módulo csv

Un valor puede tener una coma adentro, como `"San Miguel, Tucumán"`: por eso va entre comillas, y `split` lo partiría mal. El módulo `csv` sabe leerlo bien.

`csv.DictReader` usa los encabezados: cada fila es un diccionario, y las columnas se leen por su nombre.

```python
import csv
with open("gente.csv", "w") as f:
    f.write('nombre,ciudad\nAna,"San Miguel, Tucumán"\n')

with open("gente.csv") as f:
    for fila in csv.DictReader(f):
        print(fila["nombre"], "-", fila["ciudad"])
```

*Ejercicio, verdadero o falso*

**7. Con `split(",")`, la fila `Ana,"Salta, Capital"` queda partida en 2 valores.**

Respuesta: **Falso**

Explicación: `split` corta en todas las comas, también en la que está entre comillas, y quedan 3 pedazos. El módulo `csv` sí la lee como 2 valores.

Pista: ¿Cuántas comas tiene la fila?

*Ejercicio, escribir código*

**8. Usá `csv.DictReader` para mostrar el promedio de la columna `nota` de `notas.csv`.**

Ya escrito al empezar:

```python
import csv
```

Archivo `notas.csv`:

```
nombre,nota
Ana,9
Leo,7
Sol,8

```

Una solución:

```python
import csv
notas = []
with open("notas.csv") as f:
    for fila in csv.DictReader(f):
        notas.append(int(fila["nota"]))
print(sum(notas) / len(notas))
```

Tiene que mostrar:

```
8.0
```

Tiene que cumplir `DictReader`: Usá csv.DictReader.

Explicación: Cada fila es un diccionario: `fila["nota"]` es un texto que se convierte con `int`. Después se calcula el promedio.

Pista: Recorré csv.DictReader(f) y guardá cada nota convertida.

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Qué tiene la primera línea de un CSV con encabezados?**

- **[correcta]** Los nombres de las columnas
- El primer dato
- La cantidad de filas
- El nombre del archivo

Explicación: Los encabezados dicen qué hay en cada columna. Los datos empiezan en la segunda línea.

Pista: Pensá en la primera fila de una planilla.

*Alternativo, escribir código*

**2. Contá cuántas filas de datos tiene `ventas.csv`, sin contar el encabezado, y mostrá el número.**

Archivo `ventas.csv`:

```
dia,monto
lunes,100
martes,250
miércoles,80

```

Una solución:

```python
with open("ventas.csv") as f:
    f.readline()
    filas = 0
    for linea in f:
        filas += 1
print(filas)
```

Tiene que mostrar:

```
3
```

Tiene que cumplir `\bopen\s*\(`: Abrí el archivo con open().

Explicación: Se descarta el encabezado y se cuentan las líneas que quedan: son 3.

Pista: Descartá la primera línea antes de contar.

*Alternativo, elegir*

**3. ¿Qué muestra este código?**

```python
fila = "Leo,25,Jujuy"
edad = fila.split(",")[1]
print(edad + "1")
```

- **[correcta]** `251`
- `26`
- Da un error
- `25`

Explicación: Lo que sale de `split` es texto, así que `"25" + "1"` pega los dos textos: `251`.

Pista: ¿Qué tipo de dato da split?

*Alternativo, escribir código*

**4. `producto.csv` tiene una sola fila, con el nombre y el precio. Mostrá el precio con IVA: multiplicado por 1.21 y redondeado a 2 decimales.**

Archivo `producto.csv`:

```
Mate,15000

```

Una solución:

```python
with open("producto.csv") as f:
    nombre, precio = f.read().strip().split(",")
print(round(float(precio) * 1.21, 2))
```

Tiene que mostrar:

```
18150.0
```

Tiene que cumplir `\.split\s*\(`: Partí la fila con split().

Explicación: Se parte la fila, se convierte el precio a número y se multiplica por 1.21: 15000 pasa a 18150.0.

Pista: Convertí el precio con float antes de multiplicar.

*Alternativo, completar*

**5. Completá para descartar el encabezado antes de sumar.**

```python
with open("x.csv", "w") as f:
    f.write("monto\n100\n250\n")
total = 0
with open("x.csv") as f:
    f.___()
    for linea in f:
        total += int(linea)
print(total)
```

Piezas correctas, en orden: `readline`. De más: `read`, `close`, `write`.

Explicación: `readline()` lee una sola línea, el encabezado, y el `for` sigue desde la segunda.

Pista: Hay que leer una sola línea.

*Alternativo, escribir código*

**6. Mostrá el monto más alto de la columna `monto` de `gastos.csv`.**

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
montos = []
with open("gastos.csv") as f:
    f.readline()
    for linea in f:
        montos.append(int(linea.strip().split(",")[2]))
print(max(montos))
```

Tiene que mostrar:

```
45000
```

Tiene que cumplir `\.split\s*\(`: Partí cada fila con split().

Explicación: Se juntan los montos convertidos a número en una lista y `max` da el mayor: 45000.

Pista: Guardá los montos en una lista y usá max.

*Alternativo, elegir*

**7. ¿Qué ventaja tiene `csv.DictReader`?**

- **[correcta]** Cada fila es un diccionario y las columnas se leen por su nombre
- Lee el archivo más rápido que read
- Corrige los errores de los datos
- Convierte todos los valores en números

Explicación: Con `DictReader` se escribe `fila["monto"]` en lugar de recordar la posición. Los valores siguen siendo texto.

Pista: ¿Cómo se lee una columna con DictReader?

*Alternativo, escribir código*

**8. Con `csv.DictReader`, mostrá los nombres de las personas de `gente.csv` que viven en `Salta`.**

Ya escrito al empezar:

```python
import csv
```

Archivo `gente.csv`:

```
nombre,ciudad
Ana,Salta
Leo,Jujuy
Sol,Salta

```

Una solución:

```python
import csv
with open("gente.csv") as f:
    for fila in csv.DictReader(f):
        if fila["ciudad"] == "Salta":
            print(fila["nombre"])
```

Tiene que mostrar:

```
Ana
Sol
```

Tiene que cumplir `DictReader`: Usá csv.DictReader.

Explicación: Cada fila es un diccionario: se compara la columna `ciudad` y se muestra la columna `nombre`.

Pista: Un for sobre csv.DictReader(f) y un if.

## Unidad: Clases y objetos

### py3-10 · Tu primera clase

Creás tus propios tipos de datos: una clase es el molde y cada objeto, una pieza hecha con él.

#### Tarjeta: Clases y objetos

Una **clase** es un molde para crear **objetos**: datos que van juntos, como el nombre y la edad de una persona. Se define con `class` y un nombre que empieza con mayúscula.

Para crear un objeto se escribe el nombre de la clase con paréntesis, como si fuera una función. Hay un solo molde, pero se pueden crear muchos objetos con él.

```python
class Perro:
    pass

firulais = Perro()
print(type(firulais).__name__)
```

*Ejercicio, elegir*

**1. ¿Qué hace la línea `p = Persona()`?**

- **[correcta]** Crea un objeto nuevo de la clase `Persona` y lo guarda en `p`
- Define la clase `Persona`
- Borra la clase `Persona`
- Copia la clase entera en `p`

Explicación: El nombre de la clase con paréntesis crea un objeto nuevo. La clase se define antes, con `class`.

Pista: ¿Qué pasa al escribir el nombre de la clase con paréntesis?

*Ejercicio, escribir código*

**2. Definí una clase vacía `Mascota` y creá un objeto `m` con ella.**

Una solución:

```python
class Mascota:
    pass

m = Mascota()
```

Pruebas:

```python
assert type(m).__name__ == "Mascota", "m tiene que ser un objeto de la clase Mascota"
```

Tiene que cumplir `class\s+Mascota`: Definí la clase con class Mascota:

Explicación: Una clase vacía lleva `pass` adentro. Después, `Mascota()` crea un objeto, que se guarda en `m`.

Pista: class Mascota: con pass adentro, y después m = Mascota().

#### Tarjeta: El constructor y self

`__init__` es una función especial de la clase: se ejecuta **sola** cada vez que se crea un objeto y prepara sus datos. Los valores que pasás al crear el objeto llegan a sus parámetros.

`self` es el objeto que se está creando. `self.nombre = nombre` guarda el nombre **adentro** del objeto.

```python
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

ana = Persona("Ana", 30)
print(ana.nombre, ana.edad)
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
class Punto:
    def __init__(self, x, y):
        self.x = x
        self.y = y

p = Punto(3, 4)
print(p.x + p.y)
```

- **[correcta]** `7`
- `34`
- `3`
- Da un error

Explicación: Al crear el punto, `__init__` guarda 3 en `x` y 4 en `y`. La suma da 7.

Pista: ¿Qué valores quedaron guardados en p?

*Ejercicio, completar*

**4. Completá para guardar el título adentro del objeto.**

```python
class Libro:
    def __init__(self, titulo):
        ___.titulo = titulo

l = Libro("Rayuela")
print(l.titulo)
```

Piezas correctas, en orden: `self`. De más: `this`, `titulo`, `l`.

Explicación: Adentro de la clase, `self` es el objeto. `self.titulo = titulo` guarda el dato en él.

Pista: ¿Cómo se llama el objeto adentro de la clase?

#### Tarjeta: Atributos

Los datos guardados en un objeto se llaman **atributos**. Se leen y se cambian con el nombre del objeto, un punto y el atributo: `c.saldo`.

Un atributo se usa como cualquier variable: en cuentas, en un `if` o en una f-string.

```python
class Cuenta:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

c = Cuenta("Leo", 1000)
c.saldo = c.saldo + 500
print(c.titular, c.saldo)
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

p = Producto("Yerba", 2300)
p.precio += 200
print(f"{p.nombre}: ${p.precio}")
```

- **[correcta]** `Yerba: $2500`
- `Yerba: $2300`
- `p: $2500`
- Da un error

Explicación: `+= 200` cambia el atributo `precio`, que pasa a 2500. La f-string muestra los dos atributos.

Pista: ¿Cuánto vale el precio después del +=?

*Ejercicio, escribir código*

**6. Creá una `Cuenta` para `Sol` con saldo 2000 en la variable `c`. Después depositá 750 cambiando el atributo `saldo`, y mostrá el saldo.**

Ya escrito al empezar:

```python
class Cuenta:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
```

Una solución:

```python
class Cuenta:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

c = Cuenta("Sol", 2000)
c.saldo += 750
print(c.saldo)
```

Tiene que mostrar:

```
2750
```

Pruebas:

```python
assert c.titular == "Sol" and c.saldo == 2750, "c tiene que ser la cuenta de Sol con 2750"
```

Explicación: Primero se crea el objeto con sus datos. Después se cambia el atributo con `+=` y se muestra: 2750.

Pista: Creá c con Cuenta("Sol", 2000) y usá c.saldo += 750.

#### Tarjeta: Muchos objetos, una clase

Con una misma clase se crean todos los objetos que quieras, y cada uno tiene **sus propios** atributos: cambiar la nota de un alumno no toca la de los demás.

Es la gran ventaja: escribís el molde una vez y lo usás para cada alumno, cada producto o cada cuenta.

```python
class Alumno:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

a = Alumno("Ana", 9)
b = Alumno("Leo", 6)
print(a.nombre, a.nota)
print(b.nombre, b.nota)
print((a.nota + b.nota) / 2)
```

*Ejercicio, verdadero o falso*

**7. Este código muestra `5`.**

```python
class Contador:
    def __init__(self):
        self.valor = 0

a = Contador()
b = Contador()
a.valor = 5
print(b.valor)
```

Respuesta: **Falso**

Explicación: Cada objeto tiene sus propios atributos. Cambiar `a.valor` no toca `b.valor`, que sigue en 0.

Pista: ¿Son el mismo objeto a y b?

*Ejercicio, escribir código*

**8. Definí la clase `Producto` con `nombre` y `precio`. Creá `p1` con `"Pan"` y 450 y `p2` con `"Leche"` y 1200, y mostrá la suma de los precios.**

Una solución:

```python
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

p1 = Producto("Pan", 450)
p2 = Producto("Leche", 1200)
print(p1.precio + p2.precio)
```

Tiene que mostrar:

```
1650
```

Pruebas:

```python
assert p1.nombre == "Pan" and p1.precio == 450, "p1 tiene que ser Pan a 450"
assert p2.nombre == "Leche" and p2.precio == 1200, "p2 tiene que ser Leche a 1200"
```

Tiene que cumplir `class\s+Producto`: Definí la clase Producto.

Tiene que cumplir `__init__`: Escribí el __init__.

Explicación: La clase se escribe una vez y sirve para los dos productos. Después se suman los atributos `precio`.

Pista: Un __init__ con self, nombre y precio.

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para definir la clase `Auto`.**

```python
___ Auto:
    pass

mi_auto = Auto()
print(type(mi_auto).__name__)
```

Piezas correctas, en orden: `class`. De más: `def`, `object`, `new`.

Explicación: Las clases se definen con `class`. Las funciones, con `def`.

Pista: Es la misma palabra que en inglés.

*Alternativo, elegir*

**2. ¿Qué muestra este código?**

```python
class Gato:
    pass

a = Gato()
b = Gato()
print(a is b)
```

- **[correcta]** `False`
- `True`
- Da un error
- `Gato`

Explicación: Cada llamada a `Gato()` crea un objeto nuevo y distinto, aunque salgan del mismo molde. `is` pregunta si son el mismo objeto.

Pista: ¿Cuántos objetos se crearon?

*Alternativo, escribir código*

**3. Completá `__init__` para que `Ciudad` guarde `nombre` y `habitantes`.**

Ya escrito al empezar:

```python
class Ciudad:
    def __init__(self, nombre, habitantes):
        pass

c = Ciudad("Salta", 600000)
print(c.nombre, c.habitantes)
```

Una solución:

```python
class Ciudad:
    def __init__(self, nombre, habitantes):
        self.nombre = nombre
        self.habitantes = habitantes

c = Ciudad("Salta", 600000)
print(c.nombre, c.habitantes)
```

Tiene que mostrar:

```
Salta 600000
```

Tiene que cumplir `self\.nombre\s*=`: Guardá el nombre con self.nombre = nombre.

Explicación: Cada dato que llega como parámetro se guarda en el objeto con `self.atributo = parámetro`.

Pista: Reemplazá pass por dos líneas con self.

*Alternativo, verdadero o falso*

**4. `__init__` se ejecuta al crear un objeto, sin que lo llames.**

Respuesta: **Verdadero**

Explicación: Python llama a `__init__` solo cada vez que se crea un objeto con la clase. Por eso ahí se preparan los datos.

Pista: ¿Qué pasó al crear la persona en la tarjeta?

*Alternativo, elegir*

**5. ¿Qué muestra este código?**

```python
class Termo:
    def __init__(self, litros):
        self.litros = litros

t = Termo(1)
t.litros = t.litros / 2
print(t.litros)
```

- **[correcta]** `0.5`
- `1`
- `0`
- Da un error

Explicación: El atributo `litros` vale 1 y se reemplaza por su mitad: 0.5.

Pista: Un atributo se cambia como una variable.

*Alternativo, escribir código*

**6. La mascota `m` cumplió años: sumale 1 a su atributo `edad` y mostrá `Toby tiene 4 años`.**

Ya escrito al empezar:

```python
class Mascota:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

m = Mascota("Toby", 3)
```

Una solución:

```python
class Mascota:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

m = Mascota("Toby", 3)
m.edad += 1
print(f"{m.nombre} tiene {m.edad} años")
```

Tiene que mostrar:

```
Toby tiene 4 años
```

Pruebas:

```python
assert m.edad == 4, "la edad de m tiene que quedar en 4"
```

Explicación: Se cambia el atributo con `m.edad += 1` y después se usan los dos atributos en una f-string.

Pista: Usá m.edad += 1 y una f-string.

*Alternativo, elegir*

**7. ¿Qué muestra este código?**

```python
class Caja:
    def __init__(self, cosas):
        self.cosas = cosas

a = Caja(3)
b = Caja(10)
a.cosas += b.cosas
print(a.cosas, b.cosas)
```

- **[correcta]** `13 10`
- `13 13`
- `3 10`
- `10 13`

Explicación: Solo cambia `a.cosas`, que suma las 10 de `b` y queda en 13. `b` sigue con sus 10.

Pista: Cada caja tiene su propio atributo.

*Alternativo, escribir código*

**8. Creá los puntos `(1, 2)` y `(4, 6)` con la clase `Punto` y mostrá la distancia entre ellos con `math.hypot`.**

Ya escrito al empezar:

```python
import math

class Punto:
    def __init__(self, x, y):
        self.x = x
        self.y = y
```

Una solución:

```python
import math

class Punto:
    def __init__(self, x, y):
        self.x = x
        self.y = y

a = Punto(1, 2)
b = Punto(4, 6)
print(math.hypot(b.x - a.x, b.y - a.y))
```

Tiene que mostrar:

```
5.0
```

Tiene que cumplir `Punto\s*\(`: Creá los puntos con Punto(...).

Tiene que cumplir `hypot\s*\(`: Usá math.hypot().

Explicación: Cada punto guarda su `x` y su `y`. La distancia es la hipotenusa de las diferencias: 3 y 4, que da 5.0.

Pista: Creá dos objetos y pasale a hypot las diferencias de sus atributos.

### py3-11 · Métodos

Les das acciones a tus objetos: métodos que calculan, que cambian el objeto y que deciden cómo se muestra.

#### Tarjeta: Métodos

Un **método** es una función que vive adentro de la clase. Se define con `def` y siempre recibe `self` primero: así puede usar los atributos del objeto.

Se llama con el objeto, un punto y el método: `r.area()`. Python pasa el objeto como `self` sin que lo escribas.

```python
class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

r = Rectangulo(3, 5)
print(r.area())
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def diametro(self):
        return self.radio * 2

c = Circulo(4)
print(c.diametro())
```

- **[correcta]** `8`
- `4`
- `16`
- Da un error

Explicación: El método usa el atributo `radio`, que vale 4, y devuelve el doble.

Pista: ¿Qué devuelve diametro?

*Ejercicio, escribir código*

**2. Agregale a `Rectangulo` el método `perimetro`, que devuelva la suma de los cuatro lados.**

Ya escrito al empezar:

```python
class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura
```

Una solución:

```python
class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)
```

Pruebas:

```python
assert Rectangulo(3, 5).perimetro() == 16, "un rectángulo de 3 por 5 tiene perímetro 16"
assert Rectangulo(1, 1).perimetro() == 4, "un cuadrado de lado 1 tiene perímetro 4"
```

Tiene que cumplir `def\s+perimetro\s*\(\s*self`: Definí def perimetro(self):

Explicación: El método va adentro de la clase, con sangría, recibe `self` y usa los atributos: dos bases y dos alturas.

Pista: def perimetro(self): adentro de la clase.

#### Tarjeta: Métodos que cambian el objeto

Un método puede **cambiar** los atributos del objeto. Así, en lugar de tocar `m.edad` desde afuera, se llama a `m.cumplir_años()`, y la clase decide cómo cambia.

Eso ordena el programa: las reglas de cada cosa quedan en su clase.

```python
class Mascota:
    def __init__(self, nombre):
        self.nombre = nombre
        self.edad = 0

    def cumplir_años(self):
        self.edad += 1

m = Mascota("Toby")
m.cumplir_años()
m.cumplir_años()
print(m.nombre, m.edad)
```

*Ejercicio, elegir*

**3. ¿Qué muestra este código?**

```python
class Contador:
    def __init__(self):
        self.n = 0

    def sumar(self):
        self.n += 1

c = Contador()
for i in range(3):
    c.sumar()
print(c.n)
```

- **[correcta]** `3`
- `1`
- `0`
- Da un error

Explicación: Cada llamada a `sumar` cambia el atributo `n`. Se llama tres veces, así que termina en 3.

Pista: ¿Cuántas veces se llama a sumar?

*Ejercicio, completar*

**4. Completá para que el método cambie el atributo del objeto.**

```python
class Lampara:
    def __init__(self):
        self.prendida = False

    def prender(self):
        ___.prendida = True

l = Lampara()
l.prender()
print(l.prendida)
```

Piezas correctas, en orden: `self`. De más: `Lampara`, `this`, `prendida`.

Explicación: Adentro del método, el objeto es `self`. Con `self.prendida = True` cambia el atributo de esa lámpara.

Pista: ¿Con qué nombre se llega al objeto adentro del método?

#### Tarjeta: Cómo se muestra: __str__

Si mostrás un objeto con `print`, por defecto se ve algo poco útil, como `<__main__.Producto object at 0x...>`.

El método especial `__str__` decide cómo se muestra: tiene que **devolver** un texto, y `print` usa ese texto.

```python
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def __str__(self):
        return f"{self.nombre} (${self.precio})"

p = Producto("Yerba", 2300)
print(p)
```

*Ejercicio, elegir*

**5. ¿Qué muestra este código?**

```python
class Ciudad:
    def __init__(self, nombre):
        self.nombre = nombre

    def __str__(self):
        return "Ciudad de " + self.nombre

print(Ciudad("Mendoza"))
```

- **[correcta]** `Ciudad de Mendoza`
- `Mendoza`
- `Ciudad`
- Da un error

Explicación: `print` usa lo que devuelve `__str__`: el texto `Ciudad de ` con el nombre.

Pista: ¿Qué devuelve __str__?

*Ejercicio, escribir código*

**6. Agregale `__str__` a `Alumno` para que `print(a)` muestre `Ana: 9`.**

Ya escrito al empezar:

```python
class Alumno:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

a = Alumno("Ana", 9)
print(a)
```

Una solución:

```python
class Alumno:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    def __str__(self):
        return f"{self.nombre}: {self.nota}"

a = Alumno("Ana", 9)
print(a)
```

Tiene que mostrar:

```
Ana: 9
```

Tiene que cumplir `def\s+__str__\s*\(\s*self`: Definí def __str__(self):

Explicación: `__str__` devuelve el texto armado con los atributos, y `print` lo usa en lugar del mensaje por defecto.

Pista: def __str__(self): con un return de una f-string.

#### Tarjeta: Métodos con parámetros

Los métodos reciben datos como cualquier función: después de `self` van los parámetros, y al llamarlos se pasan los valores, sin escribir `self`.

Así la clase pone sus reglas: acá no se puede retirar más de lo que hay en la cuenta.

```python
class Cuenta:
    def __init__(self, saldo):
        self.saldo = saldo

    def retirar(self, monto):
        if monto > self.saldo:
            return False
        self.saldo -= monto
        return True

c = Cuenta(1000)
print(c.retirar(300), c.saldo)
print(c.retirar(5000), c.saldo)
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
class Termometro:
    def __init__(self, grados):
        self.grados = grados

    def subir(self, n):
        self.grados += n

t = Termometro(20)
t.subir(5)
t.subir(-8)
print(t.grados)
```

- **[correcta]** `17`
- `25`
- `20`
- `12`

Explicación: Empieza en 20, sube 5 y después baja 8: 20 más 5 menos 8 da 17.

Pista: Hacé las dos llamadas en orden.

*Ejercicio, escribir código*

**8. Agregale a `Cuenta` el método `depositar(monto)`, que sume el monto al saldo. Los montos negativos o cero no se suman.**

Ya escrito al empezar:

```python
class Cuenta:
    def __init__(self, saldo):
        self.saldo = saldo
```

Una solución:

```python
class Cuenta:
    def __init__(self, saldo):
        self.saldo = saldo

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
```

Pruebas:

```python
c = Cuenta(100)
c.depositar(50)
assert c.saldo == 150, "después de depositar 50 el saldo tendría que ser 150"
c.depositar(-30)
assert c.saldo == 150, "un monto negativo no se tiene que sumar"
c.depositar(0)
assert c.saldo == 150, "un monto de 0 no cambia nada"
```

Tiene que cumplir `def\s+depositar\s*\(\s*self\s*,`: Definí def depositar(self, monto):

Explicación: El método recibe el monto después de `self`, y el `if` deja pasar solo los positivos.

Pista: def depositar(self, monto): con un if adentro.

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para que el método pueda usar los atributos del objeto.**

```python
class Cuadrado:
    def __init__(self, lado):
        self.lado = lado

    def area(___):
        return self.lado ** 2

print(Cuadrado(3).area())
```

Piezas correctas, en orden: `self`. De más: `lado`, `this`, `Cuadrado`.

Explicación: Todo método recibe primero a `self`, el objeto. Sin él, `self.lado` no existiría adentro del método.

Pista: ¿Qué va siempre primero en un método?

*Alternativo, escribir código*

**2. Agregale a `Persona` el método `es_mayor`, que devuelva `True` si la edad es 18 o más.**

Ya escrito al empezar:

```python
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
```

Una solución:

```python
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def es_mayor(self):
        return self.edad >= 18
```

Pruebas:

```python
assert Persona("Ana", 30).es_mayor() == True, "con 30 años tendría que dar True"
assert Persona("Leo", 12).es_mayor() == False, "con 12 años tendría que dar False"
assert Persona("Sol", 18).es_mayor() == True, "con 18 años tendría que dar True"
```

Tiene que cumplir `def\s+es_mayor\s*\(\s*self`: Definí def es_mayor(self):

Explicación: La comparación `self.edad >= 18` ya da `True` o `False`, así que se puede devolver directamente.

Pista: Un return con una comparación.

*Alternativo, elegir*

**3. ¿Qué muestra este código?**

```python
class Botella:
    def __init__(self):
        self.ml = 1000

    def tomar(self):
        self.ml -= 250

b = Botella()
b.tomar()
b.tomar()
print(b.ml)
```

- **[correcta]** `500`
- `750`
- `1000`
- `250`

Explicación: Cada vez que se toma, el método resta 250 mililitros. Dos veces: de 1000 a 500.

Pista: ¿Cuánto resta cada llamada?

*Alternativo, escribir código*

**4. Agregale a `Semaforo` el método `cambiar`, que pase de `"rojo"` a `"verde"`, de `"verde"` a `"amarillo"` y de `"amarillo"` a `"rojo"`.**

Ya escrito al empezar:

```python
class Semaforo:
    def __init__(self):
        self.color = "rojo"
```

Una solución:

```python
class Semaforo:
    def __init__(self):
        self.color = "rojo"

    def cambiar(self):
        if self.color == "rojo":
            self.color = "verde"
        elif self.color == "verde":
            self.color = "amarillo"
        else:
            self.color = "rojo"
```

Pruebas:

```python
s = Semaforo()
s.cambiar()
assert s.color == "verde", "de rojo tendría que pasar a verde"
s.cambiar()
assert s.color == "amarillo", "de verde tendría que pasar a amarillo"
s.cambiar()
assert s.color == "rojo", "de amarillo tendría que volver a rojo"
```

Tiene que cumplir `def\s+cambiar\s*\(\s*self`: Definí def cambiar(self):

Explicación: El método mira el color actual y lo reemplaza por el siguiente. Con `elif` se evalúa un solo caso por llamada.

Pista: Un if, un elif y un else sobre self.color.

*Alternativo, verdadero o falso*

**5. Si una clase no tiene `__str__`, `print` muestra sus atributos de forma prolija.**

Respuesta: **Falso**

Explicación: Sin `__str__`, `print` muestra algo como `<__main__.A object at 0x...>`, que no dice nada de los atributos.

Pista: Pensá en lo que decía la tarjeta.

*Alternativo, escribir código*

**6. Agregale `__str__` a `Fecha` para que se muestre como `9/7/2026`.**

Ya escrito al empezar:

```python
class Fecha:
    def __init__(self, dia, mes, año):
        self.dia = dia
        self.mes = mes
        self.año = año

print(Fecha(9, 7, 2026))
```

Una solución:

```python
class Fecha:
    def __init__(self, dia, mes, año):
        self.dia = dia
        self.mes = mes
        self.año = año

    def __str__(self):
        return f"{self.dia}/{self.mes}/{self.año}"

print(Fecha(9, 7, 2026))
```

Tiene que mostrar:

```
9/7/2026
```

Tiene que cumplir `def\s+__str__\s*\(\s*self`: Definí def __str__(self):

Explicación: `__str__` arma el texto con los tres atributos separados por barras.

Pista: Devolvé una f-string con las barras.

*Alternativo, elegir*

**7. ¿Qué muestra este código?**

```python
class Carrito:
    def __init__(self):
        self.total = 0

    def agregar(self, precio, cantidad=1):
        self.total += precio * cantidad

c = Carrito()
c.agregar(500, 2)
c.agregar(300)
print(c.total)
```

- **[correcta]** `1300`
- `1600`
- `800`
- `1000`

Explicación: La primera llamada suma 500 por 2. La segunda no pasa la cantidad, así que usa 1: suma 300. En total, 1300.

Pista: ¿Cuánto vale cantidad en la segunda llamada?

*Alternativo, escribir código*

**8. Agregale a `Cuenta` el método `transferir(otra, monto)`, que pase el monto de esta cuenta a la otra, solo si alcanza el saldo.**

Ya escrito al empezar:

```python
class Cuenta:
    def __init__(self, saldo):
        self.saldo = saldo
```

Una solución:

```python
class Cuenta:
    def __init__(self, saldo):
        self.saldo = saldo

    def transferir(self, otra, monto):
        if monto <= self.saldo:
            self.saldo -= monto
            otra.saldo += monto
```

Pruebas:

```python
a = Cuenta(1000)
b = Cuenta(0)
a.transferir(b, 400)
assert a.saldo == 600 and b.saldo == 400, "después de transferir 400, a tendría 600 y b 400"
a.transferir(b, 5000)
assert a.saldo == 600 and b.saldo == 400, "si no alcanza el saldo, no tiene que cambiar nada"
```

Tiene que cumplir `def\s+transferir\s*\(\s*self\s*,`: Definí def transferir(self, otra, monto):

Explicación: El método recibe la otra cuenta como parámetro y cambia los dos saldos. El `if` impide transferir más de lo que hay.

Pista: Restá en self.saldo y sumá en otra.saldo.

### py3-12 · Objetos en equipo

Combinás objetos: listas de objetos, búsquedas, objetos que guardan otros objetos y cuentas entre todos.

#### Tarjeta: Listas de objetos

Los objetos se pueden guardar en una lista, como cualquier dato. Recorrerla con `for` da un objeto en cada vuelta, con todos sus atributos.

Es la forma de manejar un catálogo, una lista de alumnos o los gastos del mes.

```python
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

productos = [Producto("Pan", 450), Producto("Leche", 1200), Producto("Queso", 3800)]
for p in productos:
    print(p.nombre, p.precio)
```

*Ejercicio, elegir*

**1. ¿Qué muestra este código?**

```python
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

productos = [Producto("Pan", 450), Producto("Queso", 3800), Producto("Vino", 5200)]
caros = 0
for p in productos:
    if p.precio > 1000:
        caros += 1
print(caros)
```

- **[correcta]** `2`
- `3`
- `1`
- `9000`

Explicación: El `for` revisa cada producto: el queso y el vino cuestan más de 1000, así que el contador termina en 2.

Pista: ¿Cuántos productos cuestan más de 1000?

*Ejercicio, escribir código*

**2. Recorré `alumnos` y mostrá solo los nombres de los que tienen nota 6 o más.**

Ya escrito al empezar:

```python
class Alumno:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

alumnos = [Alumno("Ana", 9), Alumno("Leo", 4), Alumno("Sol", 7)]
```

Una solución:

```python
class Alumno:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

alumnos = [Alumno("Ana", 9), Alumno("Leo", 4), Alumno("Sol", 7)]
for a in alumnos:
    if a.nota >= 6:
        print(a.nombre)
```

Tiene que mostrar:

```
Ana
Sol
```

Tiene que cumplir `\bfor\b`: Recorré la lista con un for.

Explicación: En cada vuelta, `a` es un alumno: el `if` mira su nota y, si aprobó, se muestra su nombre.

Pista: Un for sobre la lista y un if con a.nota.

#### Tarjeta: Buscar un objeto

Para encontrar un objeto se recorre la lista y se compara un atributo. Cuando aparece, se lo devuelve con `return`, que corta la búsqueda.

Si el `for` termina sin encontrarlo, se devuelve `None`. Quien llama tiene que revisar ese caso antes de usar el resultado.

```python
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

productos = [Producto("Pan", 450), Producto("Leche", 1200)]

def buscar(productos, nombre):
    for p in productos:
        if p.nombre == nombre:
            return p
    return None

print(buscar(productos, "Leche").precio)
print(buscar(productos, "Té"))
```

*Ejercicio, elegir*

**3. ¿Qué pasa al ejecutar este código?**

```python
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

productos = [Producto("Pan", 450)]

def buscar(productos, nombre):
    for p in productos:
        if p.nombre == nombre:
            return p
    return None

print(buscar(productos, "Té").precio)
```

- **[correcta]** Da un error
- Muestra `None`
- Muestra `0`
- No muestra nada

Explicación: `buscar` no encuentra el té y devuelve `None`. Pedirle `.precio` a `None` da un error: había que revisar antes si se encontró.

Pista: ¿Qué devuelve buscar si no encuentra nada?

*Ejercicio, escribir código*

**4. Escribí `mas_caro(productos)`, que devuelva el producto de mayor precio de la lista.**

Ya escrito al empezar:

```python
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

def mas_caro(productos):
    pass
```

Una solución:

```python
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

def mas_caro(productos):
    mayor = productos[0]
    for p in productos:
        if p.precio > mayor.precio:
            mayor = p
    return mayor
```

Pruebas:

```python
lista = [Producto("Pan", 450), Producto("Vino", 5200), Producto("Queso", 3800)]
assert mas_caro(lista).nombre == "Vino", "el más caro es el vino"
assert mas_caro([Producto("Té", 900)]).nombre == "Té", "con un solo producto, es ese"
```

Explicación: Se empieza con el primero y se compara cada producto con el mayor hasta ahora. Se devuelve el objeto entero, no solo el precio.

Pista: Guardá el mayor y compará los precios en un for.

#### Tarjeta: Un objeto con una lista adentro

Un atributo puede ser una lista, y así un objeto guarda **otros objetos**: un carrito tiene productos, una materia tiene alumnos.

La lista se crea vacía en `__init__`, y los métodos la llenan y la recorren.

```python
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

class Carrito:
    def __init__(self):
        self.items = []

    def agregar(self, producto):
        self.items.append(producto)

    def total(self):
        suma = 0
        for p in self.items:
            suma += p.precio
        return suma

c = Carrito()
c.agregar(Producto("Pan", 450))
c.agregar(Producto("Queso", 3800))
print(len(c.items), c.total())
```

*Ejercicio, completar*

**5. Completá para que cada carrito empiece con su propia lista vacía.**

```python
class Carrito:
    def __init__(self):
        self.items = ___

    def agregar(self, cosa):
        self.items.append(cosa)

c = Carrito()
c.agregar("pan")
print(c.items)
```

Piezas correctas, en orden: `[]`. De más: `None`, `0`, `{}`.

Explicación: Con `[]` cada carrito arranca con una lista vacía, a la que `append` le puede agregar cosas.

Pista: ¿Cómo se escribe una lista vacía?

*Ejercicio, escribir código*

**6. Agregale a `Materia` el método `promedio`, que devuelva el promedio de las notas de sus alumnos.**

Ya escrito al empezar:

```python
class Alumno:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

class Materia:
    def __init__(self):
        self.alumnos = []

    def inscribir(self, alumno):
        self.alumnos.append(alumno)
```

Una solución:

```python
class Alumno:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

class Materia:
    def __init__(self):
        self.alumnos = []

    def inscribir(self, alumno):
        self.alumnos.append(alumno)

    def promedio(self):
        suma = 0
        for a in self.alumnos:
            suma += a.nota
        return suma / len(self.alumnos)
```

Pruebas:

```python
m = Materia()
m.inscribir(Alumno("Ana", 9))
m.inscribir(Alumno("Leo", 6))
assert m.promedio() == 7.5, "con 9 y 6 el promedio es 7.5"
```

Tiene que cumplir `def\s+promedio\s*\(\s*self`: Definí def promedio(self):

Explicación: El método recorre la lista de alumnos de la materia, suma sus notas y divide por cuántos son.

Pista: Recorré self.alumnos y sumá a.nota.

#### Tarjeta: Cuentas entre varios objetos

Con varios objetos se sacan cuentas de conjunto: el total, el promedio o los totales por grupo. Se combinan herramientas que ya conocés: un `for` sobre la lista de objetos y un diccionario para agrupar.

```python
class Gasto:
    def __init__(self, rubro, monto):
        self.rubro = rubro
        self.monto = monto

gastos = [Gasto("super", 45000), Gasto("luz", 30000), Gasto("super", 12000)]
por_rubro = {}
for g in gastos:
    por_rubro[g.rubro] = por_rubro.get(g.rubro, 0) + g.monto
print(por_rubro)
```

*Ejercicio, elegir*

**7. ¿Qué muestra este código?**

```python
class Gasto:
    def __init__(self, rubro, monto):
        self.rubro = rubro
        self.monto = monto

gastos = [Gasto("super", 45000), Gasto("luz", 30000), Gasto("super", 12000)]
total = 0
for g in gastos:
    total += g.monto
print(total)
```

- **[correcta]** `87000`
- `57000`
- `3`
- Da un error

Explicación: El `for` suma el monto de cada gasto: 45000 más 30000 más 12000.

Pista: Sumá los tres montos.

*Ejercicio, escribir código*

**8. Escribí `total_por_rubro(gastos, rubro)`, que devuelva la suma de los montos de ese rubro.**

Ya escrito al empezar:

```python
class Gasto:
    def __init__(self, rubro, monto):
        self.rubro = rubro
        self.monto = monto

def total_por_rubro(gastos, rubro):
    pass
```

Una solución:

```python
class Gasto:
    def __init__(self, rubro, monto):
        self.rubro = rubro
        self.monto = monto

def total_por_rubro(gastos, rubro):
    total = 0
    for g in gastos:
        if g.rubro == rubro:
            total += g.monto
    return total
```

Pruebas:

```python
g = [Gasto("super", 45000), Gasto("luz", 30000), Gasto("super", 12000)]
assert total_por_rubro(g, "super") == 57000, "el super suma 57000"
assert total_por_rubro(g, "nafta") == 0, "si no hay gastos de ese rubro, da 0"
```

Explicación: Se recorren los gastos y se suman solo los del rubro pedido. Si no hay ninguno, la suma queda en 0.

Pista: Un acumulador, un for y un if con g.rubro.

#### Ejercicios alternativos

*Alternativo, completar*

**1. Completá para mostrar el nombre de cada alumno.**

```python
class Alumno:
    def __init__(self, nombre):
        self.nombre = nombre

clase = [Alumno("Ana"), Alumno("Leo")]
for a in clase:
    print(a.___)
```

Piezas correctas, en orden: `nombre`. De más: `Alumno`, `self`, `a`.

Explicación: En cada vuelta, `a` es un alumno, y su nombre está en el atributo `nombre`.

Pista: ¿Cómo se llama el atributo?

*Alternativo, escribir código*

**2. Creá la lista `equipo` con tres objetos `Jugador`: Ana con 10 goles, Leo con 4 y Sol con 7. Después mostrá el total de goles.**

Ya escrito al empezar:

```python
class Jugador:
    def __init__(self, nombre, goles):
        self.nombre = nombre
        self.goles = goles
```

Una solución:

```python
class Jugador:
    def __init__(self, nombre, goles):
        self.nombre = nombre
        self.goles = goles

equipo = [Jugador("Ana", 10), Jugador("Leo", 4), Jugador("Sol", 7)]
total = 0
for j in equipo:
    total += j.goles
print(total)
```

Tiene que mostrar:

```
21
```

Pruebas:

```python
assert len(equipo) == 3, "equipo tiene que tener tres jugadores"
```

Explicación: Los objetos se crean adentro de la lista. Después un `for` suma el atributo `goles` de cada uno.

Pista: Creá la lista con los tres Jugador(...) y sumá en un for.

*Alternativo, elegir*

**3. ¿Qué muestra este código?**

```python
class Alumno:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

clase = [Alumno("Ana", 9), Alumno("Leo", 6)]
encontrado = None
for a in clase:
    if a.nombre == "Sol":
        encontrado = a
print(encontrado)
```

- **[correcta]** `None`
- `Sol`
- Da un error
- No muestra nada

Explicación: No hay ninguna alumna llamada Sol, así que `encontrado` se queda con su valor inicial, `None`.

Pista: ¿Alguna vez se cumple el if?

*Alternativo, escribir código*

**4. Escribí `buscar_por_dni(personas, dni)`, que devuelva la persona con ese DNI, o `None` si no está.**

Ya escrito al empezar:

```python
class Persona:
    def __init__(self, nombre, dni):
        self.nombre = nombre
        self.dni = dni

def buscar_por_dni(personas, dni):
    pass
```

Una solución:

```python
class Persona:
    def __init__(self, nombre, dni):
        self.nombre = nombre
        self.dni = dni

def buscar_por_dni(personas, dni):
    for p in personas:
        if p.dni == dni:
            return p
    return None
```

Pruebas:

```python
gente = [Persona("Ana", 30111222), Persona("Leo", 40999888)]
assert buscar_por_dni(gente, 40999888).nombre == "Leo", "con 40999888 tendría que encontrar a Leo"
assert buscar_por_dni(gente, 1) is None, "si no está, tendría que devolver None"
```

Explicación: Se compara el atributo `dni` de cada persona. Al encontrarla se la devuelve; si el `for` termina, se devuelve `None`.

Pista: Un for con un return adentro y otro al final.

*Alternativo, elegir*

**5. ¿Qué muestra este código?**

```python
class Playlist:
    def __init__(self):
        self.temas = []

    def agregar(self, tema):
        self.temas.append(tema)

a = Playlist()
b = Playlist()
a.agregar("Zamba")
print(len(a.temas), len(b.temas))
```

- **[correcta]** `1 0`
- `1 1`
- `0 0`
- `0 1`

Explicación: Cada playlist crea su propia lista en `__init__`. Agregar un tema a `a` no cambia la lista de `b`.

Pista: ¿Las dos playlists comparten la lista?

*Alternativo, escribir código*

**6. Agregale a `Biblioteca` el método `disponibles`, que devuelva una lista con los títulos de los libros que no están prestados.**

Ya escrito al empezar:

```python
class Libro:
    def __init__(self, titulo):
        self.titulo = titulo
        self.prestado = False

class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar(self, libro):
        self.libros.append(libro)
```

Una solución:

```python
class Libro:
    def __init__(self, titulo):
        self.titulo = titulo
        self.prestado = False

class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar(self, libro):
        self.libros.append(libro)

    def disponibles(self):
        lista = []
        for l in self.libros:
            if not l.prestado:
                lista.append(l.titulo)
        return lista
```

Pruebas:

```python
b = Biblioteca()
x = Libro("Ficciones")
y = Libro("Rayuela")
b.agregar(x)
b.agregar(y)
y.prestado = True
assert b.disponibles() == ["Ficciones"], "solo Ficciones está disponible"
```

Tiene que cumplir `def\s+disponibles\s*\(\s*self`: Definí def disponibles(self):

Explicación: El método recorre los libros de la biblioteca y guarda en una lista nueva los títulos de los que no están prestados.

Pista: Una lista vacía, un for sobre self.libros y un if con not.

*Alternativo, verdadero o falso*

**7. Este código muestra `3`.**

```python
class Caja:
    def __init__(self, n):
        self.n = n

cajas = [Caja(1), Caja(2)]
print(cajas[0] + cajas[1])
```

Respuesta: **Falso**

Explicación: Python no sabe sumar dos objetos de una clase propia y da un error. Hay que sumar sus atributos: `cajas[0].n + cajas[1].n`.

Pista: ¿Qué significa sumar dos cajas?

*Alternativo, escribir código*

**8. Mostrá el promedio de las edades de `personas`.**

Ya escrito al empezar:

```python
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

personas = [Persona("Ana", 30), Persona("Leo", 20), Persona("Sol", 40)]
```

Una solución:

```python
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

personas = [Persona("Ana", 30), Persona("Leo", 20), Persona("Sol", 40)]
suma = 0
for p in personas:
    suma += p.edad
print(suma / len(personas))
```

Tiene que mostrar:

```
30.0
```

Tiene que cumplir `\bfor\b`: Recorré la lista con un for.

Explicación: Se suman las edades en un `for` y se divide por la cantidad de personas: 90 dividido 3.

Pista: Sumá p.edad en un for y dividí por len(personas).
