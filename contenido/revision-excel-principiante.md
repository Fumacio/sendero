# Excel y planillas · Principiante

Copia para revisar las 12 lecciones. Cada lección tiene 4 tarjetas y 8 ejercicios; los 8 ejercicios alternativos aparecen cuando la lección se repite.

## Unidad: Tu primera planilla

### ex1-01 · La planilla por dentro

Conocés las partes de una planilla: filas, columnas, celdas y la dirección de cada celda, como B3. Y escribís tu primera fórmula.

#### Tarjeta: Filas, columnas y celdas

Una **planilla** es una tabla muy grande. Las **columnas** van de arriba abajo y se nombran con letras: A, B, C... Las **filas** van de izquierda a derecha y se numeran: 1, 2, 3...

Donde se cruzan una columna y una fila hay una **celda**, y en cada celda va un dato.

Excel, Google Sheets y LibreOffice Calc funcionan igual, así que lo que aprendas acá te sirve en cualquiera de los tres.

| | A | B |
|---|---|---|
| 1 | Producto | Precio |
| 2 | Yerba | 3200 |
| 3 | Azúcar | 1100 |

*Ejercicio, elegir*

**1. En una planilla, ¿cómo se nombran las columnas?**

- **[correcta]** Con letras: A, B, C...
- Con números: 1, 2, 3...
- Con el nombre del dato que guardan.
- No tienen nombre.

Explicación: Las columnas llevan letras y las filas, números. Así cada celda tiene una dirección que no se repite.

Pista: ¿Qué ves arriba de la tabla, encima de cada columna?

*Ejercicio, clasificar*

**2. Clasificá cada nombre: ¿es de una fila o de una columna?**

- 7: **Fila**
- D: **Columna**
- 15: **Fila**
- AB: **Columna**
- B: **Columna**

Explicación: Las filas se numeran y las columnas llevan letras. Después de la Z siguen AA, AB, AC...

Pista: ¿Es una letra o un número?

#### Tarjeta: La dirección de una celda

Cada celda se nombra con la **letra de su columna** y el **número de su fila**, en ese orden y todo junto: la celda de la columna B y la fila 3 es **B3**.

Esa dirección se llama **referencia**, y es la clave de todo lo que sigue: las fórmulas usan referencias para encontrar los datos.

En esta planilla, el precio de la yerba está en **B2**. Tocá las celdas para ver la dirección de cada una.

| | A | B |
|---|---|---|
| 1 | Producto | Precio |
| 2 | Yerba | 3200 |
| 3 | Azúcar | 1100 |
| 4 | Fideos | 1450 |

*Ejercicio, escribir la respuesta*

**3. Mirá la planilla. ¿En qué celda está el precio del azúcar?**

| | A | B |
|---|---|---|
| 1 | Producto | Precio |
| 2 | Yerba | 3200 |
| 3 | Azúcar | 1100 |
| 4 | Fideos | 1450 |

Respuestas que valen: `B3`

Explicación: El azúcar está en la fila 3 y los precios en la columna B: la celda es B3.

Pista: Primero la letra de la columna, después el número de la fila.

*Ejercicio, elegir*

**4. ¿Qué dato hay en la celda A4?**

| | A | B |
|---|---|---|
| 1 | Producto | Precio |
| 2 | Yerba | 3200 |
| 3 | Azúcar | 1100 |
| 4 | Fideos | 1450 |

- **[correcta]** Fideos
- Azúcar
- 1.450
- Nada, está vacía.

Explicación: A4 es la columna A y la fila 4: ahí dice Fideos. El 1.450 está al lado, en B4.

Pista: Buscá la columna A y bajá hasta la fila 4.

#### Tarjeta: Una fórmula muestra un resultado

La **barra de fórmulas**, arriba de la tabla, muestra lo que hay adentro de la celda que elegiste. Si es un dato, muestra el dato.

Si es una **fórmula**, la barra muestra la fórmula y la celda muestra el resultado. Una fórmula empieza con el signo **=**: en esta planilla, B4 tiene `=B2+B3` y muestra la suma de los dos precios.

Si cambia un precio, el total se calcula de nuevo solo.

| | A | B |
|---|---|---|
| 1 | Producto | Precio |
| 2 | Yerba | 3200 |
| 3 | Azúcar | 1100 |
| 4 | Total | `=B2+B3` |

*Ejercicio, elegir*

**5. En la planilla, B4 muestra 4.300. ¿Qué hay escrito adentro de B4?**

| | A | B |
|---|---|---|
| 1 | Producto | Precio |
| 2 | Yerba | 3200 |
| 3 | Azúcar | 1100 |
| 4 | Total | `=B2+B3` |

- **[correcta]** La fórmula =B2+B3, que calcula 4.300.
- El número 4.300, escrito a mano.
- La palabra Total.
- Nada: es una celda vacía.

Explicación: La barra de fórmulas muestra =B2+B3: la celda guarda la fórmula y muestra su resultado.

Pista: Tocá B4 y mirá la barra de fórmulas.

*Ejercicio, escribir una fórmula*

**6. Escribí en C2 una fórmula que muestre el mismo precio que B2.**

| | A | B | C |
|---|---|---|---|
| 1 | Producto | Precio | Copia |
| 2 | Yerba | 3200 |  |

La fórmula va en C2. Una solución: `=B2`

No pasan: `=3200`, `=A2`, `B2`

Explicación: Una fórmula con una referencia muestra lo que hay en esa celda. Si cambia B2, C2 cambia sola.

Pista: Después del =, escribí la dirección de la celda del precio. También podés tocar la celda.

#### Tarjeta: Hojas y libros

Un archivo de Excel se llama **libro**, y adentro puede tener varias **hojas**, con sus pestañas abajo: por ejemplo, una hoja por mes.

Cada hoja es una planilla completa, con sus propias celdas A1, B2, C3... En Google Sheets pasa lo mismo: el archivo tiene varias hojas.

> **Tip:** poné un nombre claro a cada hoja, como Enero o Gastos, en vez de dejar Hoja1.

*Ejercicio, unir con flechas*

**7. Uní cada palabra con lo que es.**

- `Libro` con El archivo completo
- `Hoja` con Una de las pestañas del archivo
- `Celda` con El cruce de una fila y una columna

Explicación: El libro es el archivo; adentro tiene hojas, y cada hoja está hecha de celdas.

Pista: Empezá por la más grande: el archivo.

*Ejercicio, elegir*

**8. En un libro con las hojas Enero y Febrero, ¿cuántas celdas B2 hay?**

- **[correcta]** Dos: una en cada hoja.
- Una sola, compartida por las dos hojas.
- Ninguna.
- Depende de cuántos datos tenga.

Explicación: Cada hoja es una planilla completa, con todas sus celdas. B2 de Enero y B2 de Febrero son celdas distintas.

Pista: Cada hoja tiene sus propias celdas.

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Cuál es la dirección de la celda de la columna D y la fila 7?**

- **[correcta]** D7
- 7D
- D:7
- G4

Explicación: Primero va la letra de la columna y después el número de la fila, todo junto: D7.

Pista: Letra y número, en ese orden.

*Alternativo, escribir la respuesta*

**2. Mirá la planilla. ¿En qué celda está la palabra Fideos?**

| | A | B |
|---|---|---|
| 1 | Producto | Precio |
| 2 | Yerba | 3200 |
| 3 | Azúcar | 1100 |
| 4 | Fideos | 1450 |

Respuestas que valen: `A4`

Explicación: Fideos está en la columna A y en la fila 4: A4.

Pista: Buscá la columna y después la fila.

*Alternativo, clasificar*

**3. Clasificá cada referencia: ¿está bien escrita o no?**

- C5: **Bien escrita**
- 5C: **Mal escrita**
- AA12: **Bien escrita**
- B 3: **Mal escrita**
- Z1: **Bien escrita**

Explicación: Una referencia es la letra de la columna pegada al número de la fila, sin espacios: C5, AA12 o Z1.

Pista: Primero letras, después números, todo junto.

*Alternativo, verdadero o falso*

**4. Si una celda tiene la fórmula =B2, la barra de fórmulas muestra =B2 y la celda muestra lo que hay en B2.**

Respuesta: **Verdadero**

Explicación: La barra muestra lo que está escrito, la fórmula; la celda muestra su resultado, que acá es el dato de B2.

Pista: Pensá qué muestra cada lugar: la barra y la celda.

*Alternativo, escribir una fórmula*

**5. Escribí en C3 una fórmula que muestre el precio del azúcar.**

| | A | B | C |
|---|---|---|---|
| 1 | Producto | Precio | Copia |
| 2 | Yerba | 3200 |  |
| 3 | Azúcar | 1100 |  |

La fórmula va en C3. Una solución: `=B3`

No pasan: `=1100`, `=B2`

Explicación: El precio del azúcar está en B3, así que la fórmula es =B3. Si el precio cambia, C3 lo sigue.

Pista: Buscá en qué celda está el precio del azúcar y escribila después del =.

*Alternativo, elegir*

**6. ¿Qué muestra la barra de fórmulas cuando elegís una celda con la fórmula =B2+B3?**

- **[correcta]** La fórmula: =B2+B3.
- El resultado de la suma.
- Solo la dirección de la celda.
- Nada.

Explicación: La barra muestra lo que la celda tiene escrito. El resultado se ve en la celda.

Pista: La barra muestra lo que está escrito adentro.

*Alternativo, unir con flechas*

**7. Uní cada parte de la pantalla con lo que muestra.**

- `La barra de fórmulas` con Lo que está escrito en la celda
- `La celda con una fórmula` con El resultado de la cuenta
- `La pestaña de abajo` con El nombre de la hoja

Explicación: La barra muestra la fórmula, la celda el resultado y las pestañas, las hojas del libro.

Pista: Empezá por la barra de fórmulas.

*Alternativo, elegir*

**8. ¿Para qué sirve ponerle un nombre como Gastos a una hoja?**

- **[correcta]** Para encontrar rápido cada cosa en el libro.
- Para que las fórmulas calculen más rápido.
- Para que no se pueda borrar.
- Para que tenga más celdas.

Explicación: El nombre no cambia las cuentas: sirve para ordenarte, sobre todo cuando el libro tiene muchas hojas.

Pista: Pensá en un libro con diez hojas llamadas Hoja1, Hoja2...

### ex1-02 · Cargar datos

Escribís números, textos y fechas, y ves cómo los reconoce la planilla: los números a la derecha y los textos a la izquierda.

#### Tarjeta: Números y textos

Cuando escribís en una celda, la planilla decide qué es. Si es un **número**, lo alinea a la **derecha**; si es **texto**, a la **izquierda**.

Importa porque con los números se puede calcular y con los textos no. Si un número queda a la izquierda, seguro la planilla lo tomó como texto: por ejemplo, si escribiste `1100 pesos`.

| | A | B |
|---|---|---|
| 1 | Producto | Precio |
| 2 | Yerba | 3200 |
| 3 | Azúcar | 1100 pesos |

*Ejercicio, clasificar*

**1. Clasificá lo que se escribe en cada celda: ¿la planilla lo toma como número o como texto?**

- 3200: **Número**
- Yerba: **Texto**
- 12,5: **Número**
- 1100 pesos: **Texto**
- Cantidad: **Texto**

Explicación: Con solo cifras, y la coma para los decimales, es un número. Si tiene letras, como 1100 pesos, es texto.

Pista: ¿Tiene letras?

*Ejercicio, elegir*

**2. En una columna de precios, uno queda pegado a la izquierda y los demás a la derecha. ¿Qué pasa con ese precio?**

- **[correcta]** La planilla lo tomó como texto y no lo va a sumar.
- Es un precio más alto que los demás.
- Está bien: solo cambia cómo se ve.
- Es una fórmula.

Explicación: Los números se alinean a la derecha. Si uno queda a la izquierda es texto, y las cuentas lo dejan afuera.

Pista: ¿Qué se alinea a la izquierda?

#### Tarjeta: Decimales con coma

En una planilla en castellano de la Argentina, los decimales se escriben con **coma**: `12,5`. El punto separa los miles: `1.200` es mil doscientos.

Si tu Excel o tu Google Sheets están configurados para otro país, puede ser al revés: `12.5` y `1,200`. Si los números no se comportan como esperás, revisá la configuración regional del archivo.

Los signos `$` y `%` se agregan con el **formato**, que vas a ver más adelante: no hace falta escribirlos en cada celda.

*Ejercicio, elegir*

**3. En una planilla en castellano de la Argentina, ¿cómo escribís doce y medio?**

- **[correcta]** 12,5
- 12.5
- 12 1/2
- 12,5 pesos

Explicación: En la Argentina los decimales van con coma: 12,5. Con letras, como 12,5 pesos, sería texto.

Pista: Los decimales van con coma.

*Ejercicio, escribir una fórmula*

**4. Escribí en B4 una fórmula que sume los kilos de papa y de cebolla: el signo =, la primera celda, el signo + y la segunda.**

| | A | B |
|---|---|---|
| 1 | Producto | Kilos |
| 2 | Papa | 2,5 |
| 3 | Cebolla | 1,5 |
| 4 | Total |  |

La fórmula va en B4. Una solución: `=B2+B3`

También valen: `=B3+B2`

No pasan: `=4`, `=B2+B2`, `=A2+A3`

Explicación: Con =B2+B3 la planilla suma 2,5 y 1,5, y muestra 4. Los decimales con coma se suman como cualquier número.

Pista: Tocá la celda de la papa, el signo + y la celda de la cebolla.

#### Tarjeta: Fechas

Una **fecha** también es un dato especial: si escribís `15/03/2027`, la planilla la reconoce, la alinea a la derecha y la puede usar en cuentas. Por ejemplo, restar dos fechas da los días que hay entre ellas.

En la Argentina se escribe día, mes y año. Una planilla configurada para Estados Unidos espera mes, día y año, y leería `03/04/2027` como el 4 de marzo.

| | A | B |
|---|---|---|
| 1 | Fecha | Gasto |
| 2 | 2027-03-15 | 2500 |
| 3 | 2027-03-16 | 1800 |

*Ejercicio, elegir*

**5. En una planilla de la Argentina escribís 05/04/2027. ¿Qué fecha es?**

- **[correcta]** El 5 de abril de 2027.
- El 4 de mayo de 2027.
- Un texto, no una fecha.
- Un número con decimales.

Explicación: Acá las fechas van con el día primero: 05/04/2027 es el 5 de abril.

Pista: Primero el día, después el mes.

*Ejercicio, escribir una fórmula*

**6. Escribí en B4 una fórmula que reste la fecha de salida a la fecha de vuelta: así sabés cuántos días dura el viaje.**

| | A | B |
|---|---|---|
| 1 |  | Fecha |
| 2 | Salida | 2027-01-10 |
| 3 | Vuelta | 2027-01-24 |
| 4 | Días |  |

La fórmula va en B4. Una solución: `=B3-B2`

No pasan: `=14`, `=B2-B3`

Explicación: Las fechas se pueden restar: del 10 al 24 de enero hay 14 días. Si tu planilla muestra una fecha rara en vez de 14, cambiá el formato de la celda a Número.

Pista: La fecha más grande va primero: la vuelta menos la salida.

#### Tarjeta: Una fila por registro

Para cambiar un dato, elegí la celda y escribí encima, o corregilo en la barra de fórmulas. Para borrarlo, elegí la celda y apretá la tecla Suprimir.

Una planilla bien armada guarda **un registro por fila** y **un tipo de dato por columna**: cada fila es un gasto, un producto o una persona, y cada columna es una característica, como la fecha o el monto.

La primera fila lleva los **títulos** de las columnas.

| | A | B | C |
|---|---|---|---|
| 1 | Fecha | Rubro | Monto |
| 2 | 2027-03-01 | Alquiler | 250000 |
| 3 | 2027-03-02 | Supermercado | 38000 |

*Ejercicio, elegir*

**7. ¿Cuál de estas planillas está mejor armada?**

- **[correcta]** Una fila por gasto, con columnas Fecha, Rubro y Monto.
- Todos los gastos del mes escritos en una sola celda.
- Una columna por gasto y los títulos en la última fila.
- Cada monto en una hoja distinta.

Explicación: Un registro por fila y un dato por columna, con títulos arriba: así después se puede sumar, ordenar y filtrar.

Pista: Buscá la que tiene un gasto por fila.

*Ejercicio, clasificar*

**8. Clasificá cada cosa: ¿va como título de columna o como dato de una fila?**

- Fecha: **Título**
- 15/03/2027: **Dato**
- Monto: **Título**
- 2500: **Dato**
- Supermercado: **Dato**

Explicación: Los títulos dicen qué guarda cada columna: Fecha, Monto. Los datos son los valores de cada registro.

Pista: ¿Describe una columna o es un valor?

#### Ejercicios alternativos

*Alternativo, elegir*

**1. ¿Cómo alinea la planilla un número, si no le cambiás nada?**

- **[correcta]** A la derecha.
- A la izquierda.
- Al centro.
- Depende del número.

Explicación: Los números van a la derecha y los textos a la izquierda. Es una forma rápida de ver qué tomó como número.

Pista: Los textos van del otro lado.

*Alternativo, clasificar*

**2. Clasificá cada dato como lo toma una planilla en castellano de la Argentina.**

- 1.500: **Número**
- Alquiler: **Texto**
- 20/12/2027: **Fecha**
- 3,75: **Número**
- Pedido 45: **Texto**

Explicación: 1.500 y 3,75 son números, 20/12/2027 es una fecha y lo que tiene letras es texto.

Pista: Las fechas llevan barras entre el día, el mes y el año.

*Alternativo, escribir una fórmula*

**3. Escribí en B4 una fórmula que sume los litros de B2 y B3.**

| | A | B |
|---|---|---|
| 1 | Producto | Litros |
| 2 | Leche | 1,5 |
| 3 | Jugo | 2,25 |
| 4 | Total |  |

La fórmula va en B4. Una solución: `=B2+B3`

También valen: `=B3+B2`

No pasan: `=3,75`, `=B2+B2`

Explicación: Con =B2+B3 la planilla suma 1,5 y 2,25, y muestra 3,75.

Pista: El signo =, la primera celda, el + y la segunda celda.

*Alternativo, verdadero o falso*

**4. En una planilla de la Argentina, 1.200 es mil doscientos.**

Respuesta: **Verdadero**

Explicación: El punto separa los miles y la coma, los decimales: 1.200 es mil doscientos y 1,2 es uno coma dos.

Pista: Acá el punto separa los miles.

*Alternativo, elegir*

**5. Escribiste 1100 pesos en una celda. ¿Qué pasa si la querés sumar?**

- **[correcta]** No suma: la planilla lo tomó como texto.
- Suma 1100 sin problema.
- Suma 1100 y agrega la palabra pesos.
- Da un número negativo.

Explicación: Con letras es texto, y el texto no se suma. Escribí solo 1100 y, si querés el signo $, dale formato de moneda.

Pista: ¿Tiene letras?

*Alternativo, escribir una fórmula*

**6. ¿Cuántas noches dura la estadía? Escribí en B4 una fórmula que reste la fecha de llegada a la fecha de salida.**

| | A | B |
|---|---|---|
| 1 |  | Fecha |
| 2 | Llegada | 2027-02-03 |
| 3 | Salida | 2027-02-08 |
| 4 | Noches |  |

La fórmula va en B4. Una solución: `=B3-B2`

No pasan: `=5`, `=B2-B3`

Explicación: Del 3 al 8 de febrero hay 5 noches: =B3-B2 resta las dos fechas.

Pista: La fecha más grande menos la más chica.

*Alternativo, unir con flechas*

**7. Uní cada forma de escribir con lo que es, en una planilla de la Argentina.**

- `12,5` con Doce y medio
- `1.250` con Mil doscientos cincuenta
- `05/04/2027` con El 5 de abril de 2027

Explicación: La coma marca los decimales, el punto los miles y las fechas van con el día primero.

Pista: Empezá por la fecha.

*Alternativo, elegir*

**8. En una planilla de gastos, ¿qué conviene poner en la primera fila?**

- **[correcta]** Los títulos de cada columna.
- El gasto más grande.
- El total del mes.
- Nada: se deja vacía.

Explicación: Los títulos arriba dicen qué es cada columna, y muchas herramientas, como ordenar y filtrar, los usan.

Pista: Pensá en cómo se lee la tabla.

### ex1-03 · Tu primera fórmula

Escribís fórmulas que calculan solas: empiezan con =, usan los signos + - * / y siguen el orden de las cuentas de la escuela.

#### Tarjeta: Toda fórmula empieza con =

Una **fórmula** es una cuenta que la planilla hace por vos. Siempre empieza con el signo **=**: si escribís `=2+3`, la celda muestra 5.

Sin el =, la planilla lo toma como texto y muestra 2+3 tal cual.

En las prácticas de este curso el = ya viene escrito: vos seguís desde ahí.

| | A | B |
|---|---|---|
| 1 | Cuenta | Resultado |
| 2 | 2+3 | `=2+3` |

*Ejercicio, elegir*

**1. Escribís 2+3 en una celda, sin el signo =. ¿Qué muestra?**

- **[correcta]** 2+3, como texto.
- 5
- Un error.
- La celda queda vacía.

Explicación: Sin el = no es una fórmula: la planilla guarda el texto 2+3 y lo muestra tal cual.

Pista: ¿Con qué signo empieza toda fórmula?

*Ejercicio, escribir una fórmula*

**2. Escribí en B2 una fórmula que calcule 150 más 75.**

| | A | B |
|---|---|---|
| 1 | Cuenta | Resultado |
| 2 | 150 más 75 |  |

La fórmula va en B2. Una solución: `=150+75`

Tiene que cumplir `\+`: Usá el signo + para sumar.

También valen: `=75+150`

No pasan: `=150-75`, `=225`, `150+75`

Explicación: La fórmula =150+75 muestra 225. Más adelante vas a poner los números en celdas y usar sus referencias.

Pista: Seguí después del =: el primer número, el signo + y el segundo.

#### Tarjeta: Los signos de las cuentas

En una fórmula se usan estos signos:

- `+` para sumar y `-` para restar;
- `*`, el asterisco, para multiplicar;
- `/`, la barra, para dividir;
- `^` para elevar a una potencia: `=2^3` da 8.

La x no sirve para multiplicar: `=3x4` da error. Se escribe `=3*4`.

*Ejercicio, unir con flechas*

**3. Uní cada signo con la cuenta que hace.**

- `*` con Multiplicar
- `/` con Dividir
- `^` con Elevar a una potencia

Explicación: El asterisco multiplica, la barra divide y el ^ eleva a una potencia.

Pista: La barra es la de las fracciones.

*Ejercicio, escribir una fórmula*

**4. Escribí en B2 una fórmula que multiplique 12 por 450.**

| | A | B |
|---|---|---|
| 1 | Cuenta | Resultado |
| 2 | 12 por 450 |  |

La fórmula va en B2. Una solución: `=12*450`

Tiene que cumplir `\*`: Para multiplicar se usa el asterisco: *.

También valen: `=450*12`

No pasan: `=12x450`, `=5400`, `=12+450`

Explicación: Para multiplicar se usa el asterisco: `=12*450` da 5.400.

Pista: El signo de multiplicar es el asterisco.

#### Tarjeta: Primero multiplicar y dividir

La planilla sigue el mismo orden que las cuentas de la escuela: primero las potencias, después las multiplicaciones y divisiones, y al final las sumas y restas.

Por eso `=2+3*4` da 14 y no 20: primero hace `3*4`, que da 12, y después le suma 2.

Cuando dos signos tienen la misma prioridad, como `*` y `/`, va de izquierda a derecha.

| | A | B |
|---|---|---|
| 1 | Fórmula | Resultado |
| 2 | 2+3*4 | `=2+3*4` |

*Ejercicio, hacer la cuenta*

**5. Mirá la fórmula de A2 en la barra. ¿Qué número muestra la celda?**

| | A |
|---|---|
| 1 | Resultado |
| 2 | `=20-6*2` |

La celda A2 se ve con un ? hasta responder.

Respuesta: **8**

Explicación: Primero la multiplicación: `6*2` da 12. Después la resta: `20-12` da 8.

Pista: Resolvé primero la multiplicación.

*Ejercicio, elegir*

**6. ¿Cuánto da `=10+10/2`?**

- **[correcta]** 15
- 10
- 20
- 5

Explicación: Primero la división: `10/2` da 5. Después la suma: `10+5` da 15.

Pista: La división va antes que la suma.

#### Tarjeta: Los paréntesis cambian el orden

Si necesitás que una suma se haga antes que una multiplicación, usá **paréntesis**: lo que está adentro se calcula primero.

`=(2+3)*4` da 20, porque primero suma 2+3 y después multiplica por 4.

Cada paréntesis que abrís se tiene que cerrar. Si falta uno, la planilla te avisa y no acepta la fórmula como está.

*Ejercicio, escribir una fórmula*

**7. Un producto cuesta 800 y otro 1.200. Escribí en B2 una fórmula que sume los dos precios y multiplique el total por 3.**

| | A | B |
|---|---|---|
| 1 | Cuenta | Resultado |
| 2 | (800 + 1.200) por 3 |  |

La fórmula va en B2. Una solución: `=(800+1200)*3`

Tiene que cumplir `\(`: Usá paréntesis para que la suma se haga primero.

También valen: `=3*(800+1200)`, `=(1200+800)*3`

No pasan: `=800+1200*3`, `=6000`, `=(800+1200*3`

Explicación: Con paréntesis la suma va primero: `(800+1200)` da 2.000 y por 3 da 6.000. Sin paréntesis daría 4.400.

Pista: Poné la suma entre paréntesis y después multiplicá.

*Ejercicio, completar*

**8. Completá la fórmula para que primero reste y después divida. Tiene que dar 5.**

```python
=___20-10___/2
```

Piezas correctas, en orden: `(`, `)`. De más: `*`, `^`.

Explicación: Con `=(20-10)/2` la resta va primero: 20-10 da 10, y 10/2 da 5. Sin paréntesis daría 15.

Pista: El paréntesis que abre va antes del 20.

#### Ejercicios alternativos

*Alternativo, verdadero o falso*

**1. La fórmula `=3x4` multiplica 3 por 4.**

Respuesta: **Falso**

Explicación: Para multiplicar se usa el asterisco: `=3*4`. Con la x la planilla no entiende la fórmula.

Pista: Revisá cuál es el signo de multiplicar.

*Alternativo, escribir una fórmula*

**2. Escribí en B2 una fórmula que divida 900 entre 4.**

| | A | B |
|---|---|---|
| 1 | Cuenta | Resultado |
| 2 | 900 dividido 4 |  |

La fórmula va en B2. Una solución: `=900/4`

Tiene que cumplir `/`: Para dividir se usa la barra: /.

No pasan: `=900*4`, `=225`, `=4/900`

Explicación: Para dividir se usa la barra: =900/4 da 225.

Pista: El signo de dividir es la barra.

*Alternativo, elegir*

**3. ¿Cuánto da `=(10+10)/2`?**

- **[correcta]** 10
- 15
- 20
- 5

Explicación: Los paréntesis van primero: `10+10` da 20, y `20/2` da 10.

Pista: Primero lo que está entre paréntesis.

*Alternativo, hacer la cuenta*

**4. Mirá la fórmula de A2 en la barra. ¿Cuánto muestra la celda?**

| | A |
|---|---|
| 1 | Resultado |
| 2 | `=2*3^2` |

La celda A2 se ve con un ? hasta responder.

Respuesta: **18**

Explicación: Primero la potencia: `3^2` da 9. Después la multiplicación: `2*9` da 18.

Pista: La potencia va antes que todo lo demás.

*Alternativo, elegir*

**5. ¿Cuál de estas fórmulas da 20?**

- **[correcta]** `=(2+3)*4`
- `=2+3*4`
- `=2*3+4`
- `=2+3+4`

Explicación: Solo con paréntesis la suma va primero: `(2+3)*4` da 20. Las otras dan 14, 10 y 9.

Pista: Buscá la que suma antes de multiplicar.

*Alternativo, ordenar*

**6. Ordená los pasos que sigue la planilla para calcular `=2+3*4^2`.**

Orden correcto:

1. Calcula la potencia: 4 a la 2 da 16.
2. Multiplica: 3 por 16 da 48.
3. Suma: 2 más 48 da 50.

Explicación: Primero la potencia, después la multiplicación y al final la suma: el resultado es 50.

Pista: ¿Qué va antes que la multiplicación?

*Alternativo, elegir*

**7. A la fórmula `=(5+3*2` le falta algo. ¿Qué pasa cuando la querés aceptar?**

- **[correcta]** La planilla avisa que falta cerrar un paréntesis.
- Muestra 16.
- Muestra 11.
- La guarda como texto.

Explicación: Cada paréntesis que se abre se tiene que cerrar. Excel incluso te ofrece agregarlo.

Pista: Contá los paréntesis que abren y los que cierran.

*Alternativo, escribir una fórmula*

**8. Escribí en B2 una fórmula que reste 250 a 1.000 y multiplique el resultado por 2.**

| | A | B |
|---|---|---|
| 1 | Cuenta | Resultado |
| 2 | (1.000 - 250) por 2 |  |

La fórmula va en B2. Una solución: `=(1000-250)*2`

Tiene que cumplir `\(`: Usá paréntesis para que la resta se haga primero.

También valen: `=2*(1000-250)`

No pasan: `=1000-250*2`, `=1500`

Explicación: Con paréntesis la resta va primero: 1000-250 da 750, y por 2 da 1.500.

Pista: La resta entre paréntesis, después `*2`.

## Unidad: Fórmulas que trabajan solas

### ex1-04 · Fórmulas con celdas

Escribís fórmulas con las direcciones de las celdas, para que el resultado cambie solo cuando cambian los datos, y las copiás hacia abajo.

#### Tarjeta: Fórmulas con referencias

En vez de escribir los números en la fórmula, escribí las **celdas** donde están: para el total de la yerba, `=B2*C2` multiplica el precio de B2 por la cantidad de C2.

La ventaja es enorme: si cambia el precio o la cantidad, el total se calcula de nuevo solo. Con `=3200*2` tendrías que corregir la fórmula a mano cada vez.

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Producto | Precio | Cantidad | Total |
| 2 | Yerba | 3200 | 2 | `=B2*C2` |

*Ejercicio, escribir una fórmula*

**1. Escribí en D2 una fórmula que multiplique el precio por la cantidad.**

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Producto | Precio | Cantidad | Total |
| 2 | Yerba | 3200 | 2 |  |

La fórmula va en D2. Una solución: `=B2*C2`

También valen: `=C2*B2`

No pasan: `=3200*2`, `=B2+C2`, `=6400`

Explicación: Con `=B2*C2` la planilla multiplica lo que haya en las dos celdas: hoy da 6.400, y si cambia un dato, cambia solo.

Pista: Después del =, tocá la celda del precio, el signo `*` y la celda de la cantidad.

*Ejercicio, elegir*

**2. D2 tiene `=B2*C2` y muestra 6.400. Si cambiás el precio de B2 a 3.500, ¿qué pasa con D2?**

- **[correcta]** Se calcula de nuevo y muestra 7.000.
- Sigue en 6.400 hasta que escribas la fórmula otra vez.
- Muestra un error.
- Se borra.

Explicación: Las fórmulas con referencias se recalculan solas: 3.500 por 2 da 7.000.

Pista: La fórmula usa la celda, no el número.

#### Tarjeta: Copiar una fórmula hacia abajo

Cuando cada fila necesita la misma cuenta, no hace falta escribirla muchas veces: escribila en la primera fila y **copiala** hacia abajo.

En la computadora, elegí la celda y arrastrá el cuadradito de su esquina de abajo a la derecha hasta la última fila. También sirve copiar y pegar.

En esta planilla, la fórmula de D2 se copió hasta D4. Tocá D3: tiene `=B3*C3`, que da 2.200.

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Producto | Precio | Cantidad | Total |
| 2 | Yerba | 3200 | 2 | `=B2*C2` |
| 3 | Azúcar | 1100 | 2 | `=B3*C3` |
| 4 | Fideos | 1450 | 3 | `=B4*C4` |

*Ejercicio, escribir una fórmula*

**3. Escribí en D2 la fórmula del total, precio por cantidad, y copiala hasta D4.**

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Producto | Precio | Cantidad | Total |
| 2 | Yerba | 3200 | 2 |  |
| 3 | Azúcar | 1100 | 2 |  |
| 4 | Fideos | 1450 | 3 |  |

La fórmula va en D2 y se copia hasta D4. Una solución: `=B2*C2`

También valen: `=C2*B2`

No pasan: `=$B$2*$C$2`, `=3200*2`

Explicación: Al copiar `=B2*C2` hacia abajo, en D3 queda `=B3*C3` y en D4 `=B4*C4`: cada fila usa sus propios datos.

Pista: Escribí la fórmula para la fila 2: la app la copia hasta D4.

*Ejercicio, escribir la respuesta*

**4. Copiás la fórmula `=B2*C2` de D2 a D3. ¿Qué fórmula queda en D3? Escribila.**

Respuestas que valen: `=B3*C3`, `B3*C3`

Explicación: Al bajar una fila, cada referencia baja una fila: B2 pasa a B3 y C2 pasa a C3.

Pista: Sumale 1 al número de fila de cada referencia.

#### Tarjeta: Las referencias se mueven

Cuando copiás una fórmula, la planilla no copia las direcciones tal cual: las **mueve** lo mismo que te moviste vos.

- Una fila hacia abajo: `=A1+B1` pasa a `=A2+B2`.
- Una columna a la derecha: `=A1+B1` pasa a `=B1+C1`.

Por eso la misma fórmula sirve para todas las filas. Estas referencias que se mueven se llaman **relativas**. En la lección de referencias fijas vas a ver cómo evitar que una se mueva.

*Ejercicio, elegir*

**5. Copiás `=A1+B1` de C1 a C2. ¿Qué fórmula queda en C2?**

- **[correcta]** `=A2+B2`
- `=A1+B1`
- `=B2+C2`
- `=A2+B1`

Explicación: Bajaste una fila, así que las dos referencias bajan una fila: `=A2+B2`.

Pista: Te moviste una fila hacia abajo, no una columna.

*Ejercicio, unir con flechas*

**6. Uní cada fórmula de la fila 1 con cómo queda si la copiás a la celda de abajo.**

- `=A1+2` con =A2+2
- `=B1-A1` con =B2-A2
- `=A1/5` con =A2/5

Explicación: Cada referencia baja una fila; los números escritos en la fórmula, como el 2 o el 5, quedan iguales.

Pista: Los números que no son referencias no cambian.

#### Tarjeta: Revisar una fórmula

Si un resultado te parece raro, elegí la celda y mirá la barra de fórmulas. En la computadora, con doble clic o la tecla F2 ves la fórmula adentro de la celda, y cada referencia se pinta del mismo color que su celda.

Así encontrás rápido el error más común: una referencia que apunta a la celda equivocada.

> **Tip:** en el celular, tocá la celda y mirá la fórmula arriba, igual que en esta app.

*Ejercicio, escribir una fórmula*

**7. Cada fila tiene lo que entró y lo que salió en un mes. Escribí en D2 el saldo, lo que entró menos lo que salió, y copiá la fórmula hasta D4.**

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Mes | Entró | Salió | Saldo |
| 2 | Enero | 500000 | 420000 |  |
| 3 | Febrero | 520000 | 480000 |  |
| 4 | Marzo | 510000 | 530000 |  |

La fórmula va en D2 y se copia hasta D4. Una solución: `=B2-C2`

No pasan: `=C2-B2`, `=500000-420000`

Explicación: Con `=B2-C2` en D2 y copiada hacia abajo, cada mes muestra su saldo. Marzo queda en negativo: salió más de lo que entró.

Pista: Lo que entró está en B y lo que salió en C.

*Ejercicio, hacer la cuenta*

**8. La fórmula de D2 se copió hasta D4. ¿Qué número muestra D3?**

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Semana | Entró | Salió | Saldo |
| 2 | 1 | 80000 | 65000 | `=B2-C2` |
| 3 | 2 | 70000 | 90000 | `=B3-C3` |
| 4 | 3 | 95000 | 60000 | `=B4-C4` |

La celda D3 se ve con un ? hasta responder.

Respuesta: **-20000**

Explicación: En D3 quedó `=B3-C3`: 70.000 menos 90.000 da -20.000.

Pista: Pensá qué fórmula quedó en D3 al copiar la de D2.

#### Ejercicios alternativos

*Alternativo, escribir una fórmula*

**1. Escribí en D2 una fórmula que calcule el total de la fila: precio por cantidad.**

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Producto | Precio | Cantidad | Total |
| 2 | Café | 5400 | 3 |  |

La fórmula va en D2. Una solución: `=B2*C2`

También valen: `=C2*B2`

No pasan: `=5400*3`, `=B2+C2`

Explicación: Con `=B2*C2` el total sigue al precio y a la cantidad: hoy da 16.200.

Pista: Usá las celdas del precio y de la cantidad, con el signo `*` en el medio.

*Alternativo, elegir*

**2. En la planilla, D2 tiene `=B2*C2` y la cantidad de C2 está vacía. ¿Qué muestra D2?**

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Producto | Precio | Cantidad | Total |
| 2 | Yerba | 3200 |  | `=B2*C2` |

La celda D2 se ve con un ? hasta responder.

- **[correcta]** 0
- Un error
- 3.200
- Nada: queda vacía

Explicación: En una cuenta, una celda vacía vale 0, y 3.200 por 0 da 0.

Pista: ¿Cuánto vale una celda vacía en una cuenta?

*Alternativo, escribir una fórmula*

**3. Los precios de la columna B no tienen IVA. Escribí en C2 una fórmula que calcule el precio con IVA, multiplicando por 1,21, y copiala hasta C4.**

| | A | B | C |
|---|---|---|---|
| 1 | Producto | Precio | Con IVA |
| 2 | Mate | 10000 |  |
| 3 | Bombilla | 4500 |  |
| 4 | Termo | 38000 |  |

La fórmula va en C2 y se copia hasta C4. Una solución: `=B2*1,21`

También valen: `=1,21*B2`, `=B2+B2*21%`

No pasan: `=10000*1,21`, `=B2*21%`

Explicación: Con `=B2*1,21` copiada hacia abajo, cada fila calcula su precio con IVA: el mate queda en 12.100.

Pista: La celda del precio, el signo `*` y el número 1,21.

*Alternativo, escribir la respuesta*

**4. La fórmula `=B2-C2` de D2 se copia hasta D5. ¿Qué fórmula queda en D5?**

Respuestas que valen: `=B5-C5`, `B5-C5`

Explicación: De la fila 2 a la 5 bajaste tres filas, así que cada referencia baja tres: `=B5-C5`.

Pista: ¿Cuántas filas bajaste?

*Alternativo, elegir*

**5. Copiás `=A2*B2` de C2 a D2, una columna a la derecha. ¿Qué fórmula queda en D2?**

- **[correcta]** `=B2*C2`
- `=A2*B2`
- `=A3*B3`
- `=B3*C3`

Explicación: Te moviste una columna a la derecha: A pasa a B y B pasa a C. La fila no cambia.

Pista: Las letras se corren una columna.

*Alternativo, verdadero o falso*

**6. Si cambiás un dato que usa una fórmula, tenés que volver a escribir la fórmula para ver el resultado nuevo.**

Respuesta: **Falso**

Explicación: Las fórmulas se recalculan solas cada vez que cambia una celda que usan.

Pista: Pensá en lo que pasó con el total cuando cambió el precio.

*Alternativo, hacer la cuenta*

**7. Mirá la planilla: la fórmula del total se copió hacia abajo. ¿Cuánto muestra D3?**

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Producto | Precio | Cantidad | Total |
| 2 | Pan | 1800 | 3 | `=B2*C2` |
| 3 | Leche | 1350 | 4 | `=B3*C3` |

La celda D3 se ve con un ? hasta responder.

Respuesta: **5400**

Explicación: En D3 quedó `=B3*C3`: 1.350 por 4 da 5.400.

Pista: La fórmula de D3 usa los datos de la fila 3.

*Alternativo, ordenar*

**8. Ordená los pasos para copiar una fórmula hacia abajo en la computadora.**

Orden correcto:

1. Elegí la celda que tiene la fórmula.
2. Apoyá el puntero en el cuadradito de la esquina de abajo a la derecha.
3. Arrastrá hacia abajo hasta la última fila.

Explicación: Primero la celda, después el cuadradito de la esquina y al final arrastrar hasta donde termina la tabla.

Pista: Empezá por elegir la celda.

### ex1-05 · SUMA y los rangos

Usás tu primera función, SUMA, y aprendés a escribir rangos: todas las celdas de B2 a B5 en una sola referencia.

#### Tarjeta: Qué es un rango

Un **rango** es un grupo de celdas seguidas. Se escribe con la primera celda, dos puntos y la última: `B2:B5` son B2, B3, B4 y B5.

Un rango también puede ser un rectángulo: `A1:C3` va de A1 hasta C3 y tiene 9 celdas, tres columnas por tres filas.

| | A | B |
|---|---|---|
| 1 | Gasto | Monto |
| 2 | Alquiler | 250000 |
| 3 | Luz | 18000 |
| 4 | Internet | 22000 |
| 5 | Transporte | 30000 |

*Ejercicio, elegir*

**1. ¿Cuántas celdas tiene el rango B2:B6?**

- **[correcta]** 5
- 4
- 6
- 2

Explicación: B2:B6 va de la fila 2 a la 6, contando las dos puntas: B2, B3, B4, B5 y B6.

Pista: Contá las dos puntas.

*Ejercicio, escribir la respuesta*

**2. Escribí el rango que va desde la celda A2 hasta la celda A9.**

Respuesta exacta: `A2:A9`, `a2:a9`

Explicación: Primera celda, dos puntos y última celda: A2:A9.

Pista: Entre las dos celdas van dos puntos.

#### Tarjeta: La función SUMA

Una **función** es una cuenta que ya viene hecha: escribís su nombre y, entre paréntesis, los datos. `=SUMA(B2:B5)` suma todos los números del rango.

En esta planilla, B6 tiene `=SUMA(B2:B5)` y muestra 320.000. Si agregás una fila adentro del rango, la suma la incluye.

En un Excel en inglés la función se llama SUM, y en algunos países los datos se separan con coma en vez de punto y coma.

| | A | B |
|---|---|---|
| 1 | Gasto | Monto |
| 2 | Alquiler | 250000 |
| 3 | Luz | 18000 |
| 4 | Internet | 22000 |
| 5 | Transporte | 30000 |
| 6 | Total | `=SUMA(B2:B5)` |

*Ejercicio, escribir una fórmula*

**3. Escribí en B6 una fórmula que sume todos los gastos.**

| | A | B |
|---|---|---|
| 1 | Gasto | Monto |
| 2 | Alquiler | 250000 |
| 3 | Luz | 18000 |
| 4 | Internet | 22000 |
| 5 | Transporte | 30000 |
| 6 | Total |  |

La fórmula va en B6. Una solución: `=SUMA(B2:B5)`

También valen: `=B2+B3+B4+B5`

No pasan: `=SUMA(B2:B4)`, `=320000`, `=SUMA(A2:A5)`

Explicación: Con `=SUMA(B2:B5)` se suman las cuatro celdas, y si cambia un gasto el total cambia solo.

Pista: Escribí SUMA, abrí el paréntesis, el rango de B2 a B5, y cerralo.

*Ejercicio, completar*

**4. Completá la fórmula para que sume desde B2 hasta B5.**

| | A | B |
|---|---|---|
| 1 | Gasto | Monto |
| 2 | Alquiler | 250000 |
| 3 | Luz | 18000 |
| 4 | Internet | 22000 |
| 5 | Transporte | 30000 |

```python
=SUMA(___)
```

Piezas correctas, en orden: `B2:B5`. De más: `B2;B5`, `B2-B5`.

Explicación: Con dos puntos es el rango completo. Con punto y coma serían solo las dos celdas, B2 y B5.

Pista: Buscá la pieza que tiene dos puntos.

#### Tarjeta: Sumar partes de una tabla

Adentro de SUMA podés poner varias cosas separadas con **punto y coma**: `=SUMA(B2:B3;B5)` suma el rango B2:B3 y también la celda B5. Con los gastos de esta planilla da 298.000.

SUMA deja afuera las celdas vacías y las que tienen texto, así que no se rompe si en la columna hay un título o un hueco.

| | A | B |
|---|---|---|
| 1 | Gasto | Monto |
| 2 | Alquiler | 250000 |
| 3 | Luz | 18000 |
| 4 | Internet | 22000 |
| 5 | Transporte | 30000 |

*Ejercicio, elegir*

**5. ¿Qué celdas suma `=SUMA(B2:B4;B6)`?**

- **[correcta]** B2, B3, B4 y B6.
- Solo B2, B4 y B6.
- Todas, de B2 a B6.
- B2 y B4.

Explicación: B2:B4 es el rango de B2 a B4, y después del punto y coma se suma también B6. B5 queda afuera.

Pista: Los dos puntos marcan un rango y el punto y coma separa partes.

*Ejercicio, escribir una fórmula*

**6. Escribí en B7 una fórmula que sume solo los gastos fijos: el alquiler, la luz y el internet.**

| | A | B |
|---|---|---|
| 1 | Gasto | Monto |
| 2 | Alquiler | 250000 |
| 3 | Luz | 18000 |
| 4 | Internet | 22000 |
| 5 | Transporte | 30000 |
| 6 | Salidas | 45000 |
| 7 | Fijos |  |

La fórmula va en B7. Una solución: `=SUMA(B2:B4)`

También valen: `=B2+B3+B4`

No pasan: `=SUMA(B2:B6)`, `=290000`

Explicación: Los tres gastos fijos están seguidos, de B2 a B4: `=SUMA(B2:B4)` da 290.000.

Pista: Los fijos son las tres primeras filas de datos.

#### Tarjeta: Autosuma

El botón **Autosuma**, con la letra griega Σ, escribe la fórmula por vos: elegí la celda de abajo de una columna de números y tocalo. La planilla marca el rango que cree que querés sumar.

Antes de aceptar, **revisá el rango**: si hay una celda vacía en el medio, a veces marca solo una parte. En Excel para Windows, el atajo es Alt y la tecla =.

Google Sheets tiene el mismo botón Σ, en la barra de arriba.

*Ejercicio, elegir*

**7. Tocás Autosuma debajo de una columna de números. ¿Qué conviene hacer antes de aceptar la fórmula?**

- **[correcta]** Revisar que el rango marcado tenga todas las celdas que querés sumar.
- Borrar el título de la columna.
- Cambiar el formato de las celdas a texto.
- Nada: Autosuma nunca se equivoca.

Explicación: Autosuma adivina el rango, y un hueco en la columna puede hacer que marque menos celdas.

Pista: Autosuma adivina.

*Ejercicio, escribir una fórmula*

**8. Escribí en E2 una fórmula que sume las ventas de los tres meses y copiala hasta E3.**

| | A | B | C | D | E |
|---|---|---|---|---|---|
| 1 | Vendedor | Enero | Febrero | Marzo | Total |
| 2 | Ana | 120 | 95 | 140 |  |
| 3 | Luis | 80 | 110 | 105 |  |

La fórmula va en E2 y se copia hasta E3. Una solución: `=SUMA(B2:D2)`

También valen: `=B2+C2+D2`

No pasan: `=SUMA(B2:B3)`, `=B2+C2`

Explicación: Un rango también puede ir de izquierda a derecha: `=SUMA(B2:D2)` suma la fila de Ana, y copiada queda `=SUMA(B3:D3)` para Luis.

Pista: El rango va de la columna B a la D, en la fila 2.

#### Ejercicios alternativos

*Alternativo, escribir una fórmula*

**1. Escribí en B5 una fórmula que sume las tres compras.**

| | A | B |
|---|---|---|
| 1 | Compra | Monto |
| 2 | Verdulería | 8500 |
| 3 | Carnicería | 21000 |
| 4 | Panadería | 4200 |
| 5 | Total |  |

La fórmula va en B5. Una solución: `=SUMA(B2:B4)`

También valen: `=B2+B3+B4`

No pasan: `=SUMA(B2:B3)`, `=33700`

Explicación: Con `=SUMA(B2:B4)` se suman las tres compras: 33.700.

Pista: El rango va de la primera compra a la última.

*Alternativo, escribir la respuesta*

**2. Escribí el rango con todas las celdas desde C3 hasta C12.**

Respuesta exacta: `C3:C12`, `c3:c12`

Explicación: Primera celda, dos puntos y última celda: C3:C12.

Pista: Dos celdas con dos puntos en el medio.

*Alternativo, elegir*

**3. ¿Cuántas celdas tiene el rango A1:B3?**

- **[correcta]** 6
- 3
- 2
- 5

Explicación: Son dos columnas, A y B, por tres filas, de la 1 a la 3: 2 por 3 da 6 celdas.

Pista: Contá columnas y filas, y multiplicá.

*Alternativo, escribir una fórmula*

**4. Escribí en B6 la suma de las ventas. Una celda está vacía y otra dice sin datos.**

| | A | B |
|---|---|---|
| 1 | Día | Ventas |
| 2 | Lunes | 15000 |
| 3 | Martes |  |
| 4 | Miércoles | sin datos |
| 5 | Jueves | 22000 |
| 6 | Total |  |

La fórmula va en B6. Una solución: `=SUMA(B2:B5)`

No pasan: `=B2+B3+B4+B5`, `=37000`

Explicación: SUMA deja afuera la celda vacía y el texto, y da 37.000. Con `=B2+B3+B4+B5` la cuenta se rompe, porque no se puede sumar un texto con el signo +.

Pista: Usá la función SUMA con el rango de todos los días.

*Alternativo, completar*

**5. Completá la fórmula para que sume el alquiler, la luz y también el transporte.**

| | A | B |
|---|---|---|
| 1 | Gasto | Monto |
| 2 | Alquiler | 250000 |
| 3 | Luz | 18000 |
| 4 | Internet | 22000 |
| 5 | Transporte | 30000 |

```python
=SUMA(B2:B3;___)
```

Piezas correctas, en orden: `B5`. De más: `B4`, `B6`.

Explicación: B2:B3 son el alquiler y la luz, y el transporte está en B5: `=SUMA(B2:B3;B5)` da 298.000.

Pista: Mirá en qué fila está el transporte.

*Alternativo, verdadero o falso*

**6. La función SUMA deja afuera las celdas con texto del rango.**

Respuesta: **Verdadero**

Explicación: SUMA solo suma números: los textos y las celdas vacías no cuentan.

Pista: Pensá en los títulos de una columna.

*Alternativo, unir con flechas*

**7. Uní cada fórmula con las celdas que suma.**

- `=SUMA(A1:A3)` con A1, A2 y A3
- `=SUMA(A1;A3)` con Solo A1 y A3
- `=SUMA(A1:B2)` con A1, A2, B1 y B2

Explicación: Los dos puntos forman un rango, y un rango de dos columnas es un rectángulo. El punto y coma separa celdas sueltas.

Pista: Fijate si hay dos puntos o punto y coma.

*Alternativo, ordenar*

**8. Ordená los pasos para sumar una columna con Autosuma.**

Orden correcto:

1. Elegí la celda vacía de abajo de los números.
2. Tocá el botón Autosuma.
3. Revisá el rango marcado y confirmá con Enter.

Explicación: Autosuma necesita saber dónde va el resultado, propone un rango y vos lo confirmás.

Pista: Primero elegís dónde va el total.

### ex1-06 · PROMEDIO, MIN y MAX

Calculás el promedio, el valor más alto y el más bajo de una lista, y combinás funciones en una misma fórmula.

#### Tarjeta: PROMEDIO

`=PROMEDIO(B2:B5)` suma los números del rango y divide por cuántos son. En inglés se llama AVERAGE.

En esta planilla, las notas 7, 9, 6 y 8 suman 30, y 30 dividido 4 da 7,5.

| | A | B |
|---|---|---|
| 1 | Materia | Nota |
| 2 | Lengua | 7 |
| 3 | Matemática | 9 |
| 4 | Historia | 6 |
| 5 | Biología | 8 |
| 6 | Promedio | `=PROMEDIO(B2:B5)` |

*Ejercicio, escribir una fórmula*

**1. Escribí en B6 una fórmula que calcule la temperatura máxima promedio de los cuatro días.**

| | A | B |
|---|---|---|
| 1 | Día | Máxima |
| 2 | Lunes | 18 |
| 3 | Martes | 22 |
| 4 | Miércoles | 20 |
| 5 | Jueves | 24 |
| 6 | Promedio |  |

La fórmula va en B6. Una solución: `=PROMEDIO(B2:B5)`

También valen: `=SUMA(B2:B5)/4`

No pasan: `=SUMA(B2:B5)`, `=21`, `=PROMEDIO(B2:B4)`

Explicación: `=PROMEDIO(B2:B5)` suma las cuatro máximas, 84, y divide por 4: da 21.

Pista: La función es PROMEDIO y el rango va de B2 a B5.

*Ejercicio, hacer la cuenta*

**2. Mirá la planilla. ¿Qué número muestra B5?**

| | A | B |
|---|---|---|
| 1 | Mes | Gasto en luz |
| 2 | Enero | 21000 |
| 3 | Febrero | 18500 |
| 4 | Marzo | 16000 |
| 5 | Promedio | `=PROMEDIO(B2:B4)` |

La celda B5 se ve con un ? hasta responder.

Respuesta: **18500**

Explicación: Los tres meses suman 55.500, y dividido 3 da 18.500.

Pista: Sumá los tres gastos y dividí por 3.

#### Tarjeta: MIN y MAX

`=MAX(B2:B5)` muestra el valor más alto del rango y `=MIN(B2:B5)` el más bajo. En inglés se llaman igual.

Sirven para encontrar el precio más barato, la venta más grande o la temperatura más baja, sin ordenar la tabla. En esta planilla, `=MIN(B2:B5)` da 1.980: el mayorista.

| | A | B |
|---|---|---|
| 1 | Negocio | Precio |
| 2 | Almacén | 2350 |
| 3 | Súper | 2190 |
| 4 | Mayorista | 1980 |
| 5 | Kiosco | 2600 |
| 6 | Más barato | `=MIN(B2:B5)` |

*Ejercicio, escribir una fórmula*

**3. Escribí en B7 una fórmula que muestre el precio más caro.**

| | A | B |
|---|---|---|
| 1 | Negocio | Precio |
| 2 | Almacén | 2350 |
| 3 | Súper | 2190 |
| 4 | Mayorista | 1980 |
| 5 | Kiosco | 2600 |
| 6 | Más barato | `=MIN(B2:B5)` |
| 7 | Más caro |  |

La fórmula va en B7. Una solución: `=MAX(B2:B5)`

No pasan: `=MIN(B2:B5)`, `=2600`, `=B5`

Explicación: `=MAX(B2:B5)` encuentra el precio más alto, 2.600, aunque la tabla cambie de orden.

Pista: La función del valor más alto es MAX.

*Ejercicio, elegir*

**4. ¿Qué muestra `=MIN(B2:B5)` si en esas celdas hay 8, 3, 12 y 5?**

- **[correcta]** 3
- 12
- 28
- 7

Explicación: MIN busca el valor más bajo de los cuatro: 3.

Pista: MIN es el más chico.

#### Tarjeta: Celdas vacías y ceros

PROMEDIO deja afuera las celdas **vacías** y las que tienen texto, pero cuenta los **ceros**. No es lo mismo una celda vacía que un 0.

En esta planilla Tomás no tiene nota y su celda está vacía: `=PROMEDIO(B2:B4)` promedia solo 8 y 6, y da 7. Si en su celda hubiera un 0, el promedio bajaría a 4,67.

> **Ojo:** si alguien no rindió, dejá la celda vacía en vez de escribir 0.

| | A | B |
|---|---|---|
| 1 | Alumno | Nota |
| 2 | Sol | 8 |
| 3 | Tomás |  |
| 4 | Lara | 6 |
| 5 | Promedio | `=PROMEDIO(B2:B4)` |

*Ejercicio, elegir*

**5. Tomás faltó a la prueba. ¿Qué pasa con el promedio del curso si en su celda escribís 0 en vez de dejarla vacía?**

- **[correcta]** Baja, porque PROMEDIO cuenta el 0 como una nota más.
- No cambia nada.
- Sube.
- Da un error.

Explicación: El 0 es un número y PROMEDIO lo cuenta; la celda vacía queda afuera.

Pista: ¿Qué cuenta PROMEDIO y qué deja afuera?

*Ejercicio, clasificar*

**6. Clasificá cada celda del rango: ¿PROMEDIO la cuenta o la deja afuera?**

- Un 0: **La cuenta**
- Una celda vacía: **La deja afuera**
- Un 10: **La cuenta**
- El texto ausente: **La deja afuera**
- Un número negativo: **La cuenta**

Explicación: PROMEDIO cuenta todos los números, también el 0 y los negativos. Deja afuera lo vacío y el texto.

Pista: ¿Es un número?

#### Tarjeta: Combinar funciones

En una misma fórmula podés usar varias funciones y hacer cuentas con sus resultados. `=MAX(B2:B5)-MIN(B2:B5)` resta el precio más bajo al más alto: muestra cuánto cambia el precio de un negocio a otro.

En esta planilla da 620: 2.600 menos 1.980.

| | A | B |
|---|---|---|
| 1 | Negocio | Precio |
| 2 | Almacén | 2350 |
| 3 | Súper | 2190 |
| 4 | Mayorista | 1980 |
| 5 | Kiosco | 2600 |
| 6 | Diferencia | `=MAX(B2:B5)-MIN(B2:B5)` |

*Ejercicio, escribir una fórmula*

**7. Escribí en B6 una fórmula que calcule cuánto más cuesta la opción más cara que la más barata.**

| | A | B |
|---|---|---|
| 1 | Opción | Precio |
| 2 | A | 45000 |
| 3 | B | 39000 |
| 4 | C | 52000 |
| 5 | D | 41000 |
| 6 | Diferencia |  |

La fórmula va en B6. Una solución: `=MAX(B2:B5)-MIN(B2:B5)`

No pasan: `=52000-39000`, `=MAX(B2:B5)`, `=B4-B3`

Explicación: `=MAX(B2:B5)-MIN(B2:B5)` da 13.000, y sigue dando bien aunque cambien los precios o el orden de las filas.

Pista: Restale el MIN del rango al MAX del rango.

*Ejercicio, elegir*

**8. ¿Qué calcula `=MAX(B2:B9)-MIN(B2:B9)`?**

- **[correcta]** La diferencia entre el valor más alto y el más bajo.
- La suma de todos los valores.
- El promedio de los valores.
- Cuántos valores hay.

Explicación: Resta el mínimo al máximo: cuánto se separan los dos extremos.

Pista: Son dos funciones y un signo menos.

#### Ejercicios alternativos

*Alternativo, escribir una fórmula*

**1. Escribí en B6 una fórmula que calcule el promedio de kilómetros caminados por día.**

| | A | B |
|---|---|---|
| 1 | Día | Kilómetros |
| 2 | Lunes | 3,5 |
| 3 | Martes | 5 |
| 4 | Miércoles | 4 |
| 5 | Jueves | 6,5 |
| 6 | Promedio |  |

La fórmula va en B6. Una solución: `=PROMEDIO(B2:B5)`

También valen: `=SUMA(B2:B5)/4`

No pasan: `=SUMA(B2:B5)/5`, `=4,75`

Explicación: `=PROMEDIO(B2:B5)` da 4,75: los cuatro días suman 19 kilómetros.

Pista: La función es PROMEDIO, con el rango de los cuatro días.

*Alternativo, escribir una fórmula*

**2. Escribí en B6 una fórmula que muestre la nota más baja.**

| | A | B |
|---|---|---|
| 1 | Materia | Nota |
| 2 | Lengua | 7 |
| 3 | Matemática | 9 |
| 4 | Historia | 6 |
| 5 | Biología | 8 |
| 6 | La más baja |  |

La fórmula va en B6. Una solución: `=MIN(B2:B5)`

No pasan: `=MAX(B2:B5)`, `=6`, `=B4`

Explicación: `=MIN(B2:B5)` encuentra la nota más baja, 6, sin importar en qué fila esté.

Pista: La función del valor más bajo es MIN.

*Alternativo, elegir*

**3. ¿Qué muestra `=MAX(B2:B4)` si en esas celdas hay -5, -2 y -9?**

- **[correcta]** -2
- -9
- -5
- 0

Explicación: Con números negativos, el más alto es el que está más cerca del 0: -2.

Pista: En la recta numérica, ¿cuál está más a la derecha?

*Alternativo, hacer la cuenta*

**4. Mirá la planilla de ventas. ¿Cuánto muestra B5?**

| | A | B |
|---|---|---|
| 1 | Vendedor | Ventas |
| 2 | Ana | 42 |
| 3 | Luis | 36 |
| 4 | Marta | 51 |
| 5 | Promedio | `=PROMEDIO(B2:B4)` |

La celda B5 se ve con un ? hasta responder.

Respuesta: **43**

Explicación: Las ventas suman 129 y, divididas por 3, dan 43.

Pista: Sumá las tres ventas y dividí por 3.

*Alternativo, clasificar*

**5. Clasificá cada pregunta según la función que la responde.**

- ¿Cuál fue el gasto más alto del mes?: **MAX**
- ¿Cuánto gasté por día, en promedio?: **PROMEDIO**
- ¿Cuál es el precio más barato?: **MIN**
- ¿Cuál fue la temperatura más alta?: **MAX**
- ¿Qué nota saco en promedio?: **PROMEDIO**

Explicación: Lo más alto es MAX, lo más bajo es MIN y lo que pasa en promedio es PROMEDIO.

Pista: Buscá las palabras más alto, más barato y promedio.

*Alternativo, verdadero o falso*

**6. PROMEDIO cuenta las celdas vacías como si tuvieran un 0.**

Respuesta: **Falso**

Explicación: PROMEDIO deja afuera las celdas vacías. Solo cuenta los números, y el 0 sí es un número.

Pista: Acordate de la nota de Tomás.

*Alternativo, unir con flechas*

**7. Uní cada función con lo que calcula.**

- `PROMEDIO` con La suma dividida por la cantidad de números
- `MAX` con El valor más alto
- `MIN` con El valor más bajo

Explicación: MAX viene de máximo y MIN de mínimo; PROMEDIO reparte la suma en partes iguales.

Pista: Empezá por MAX.

*Alternativo, elegir*

**8. En una planilla de precios de B2 a B6, ¿qué fórmula muestra cuánto más caro es el precio más alto que el más bajo?**

- **[correcta]** `=MAX(B2:B6)-MIN(B2:B6)`
- `=MAX(B2:B6)+MIN(B2:B6)`
- `=PROMEDIO(B2:B6)`
- `=SUMA(B2:B6)`

Explicación: La diferencia entre dos valores es una resta: el máximo menos el mínimo.

Pista: Diferencia es una resta.

## Unidad: Contar, fijar y mostrar

### ex1-07 · CONTAR y CONTARA

Contás celdas: cuántas tienen números, cuántas tienen algo escrito y cuántas están vacías. Sirve para controlar que no falte nada.

#### Tarjeta: CONTAR

`=CONTAR(B2:B6)` cuenta cuántas celdas del rango tienen **números**. Las fechas también cuentan, porque para la planilla son números. En inglés se llama COUNT.

No suma los valores: solo dice cuántos hay. En esta planilla, tres socios tienen un pago anotado, así que `=CONTAR(B2:B6)` da 3. La celda vacía y el texto debe quedan afuera.

| | A | B |
|---|---|---|
| 1 | Socio | Pagó |
| 2 | Ana | 5000 |
| 3 | Bruno |  |
| 4 | Carla | 5000 |
| 5 | Diego | debe |
| 6 | Eva | 5000 |
| 7 | Pagaron | `=CONTAR(B2:B6)` |

*Ejercicio, escribir una fórmula*

**1. Escribí en B7 una fórmula que cuente cuántos socios pagaron: los que tienen un número en la columna B.**

| | A | B |
|---|---|---|
| 1 | Socio | Pagó |
| 2 | Ana | 5000 |
| 3 | Bruno |  |
| 4 | Carla | 4500 |
| 5 | Diego | debe |
| 6 | Eva | 5000 |
| 7 | Pagaron |  |

La fórmula va en B7. Una solución: `=CONTAR(B2:B6)`

No pasan: `=CONTARA(B2:B6)`, `=3`, `=SUMA(B2:B6)`

Explicación: `=CONTAR(B2:B6)` cuenta solo las celdas con números: 3. El texto debe y la celda vacía no cuentan.

Pista: La función que cuenta números es CONTAR.

*Ejercicio, elegir*

**2. Mirá la planilla. ¿Qué muestra A7, que tiene `=CONTAR(A2:A6)`?**

| | A |
|---|---|
| 1 | Dato |
| 2 | 10 |
| 3 |  |
| 4 | hola |
| 5 | 0 |
| 6 | 25 |
| 7 | `=CONTAR(A2:A6)` |

La celda A7 se ve con un ? hasta responder.

- **[correcta]** 3
- 4
- 5
- 2

Explicación: Los números son 10, 0 y 25: tres. El 0 también es un número. La celda vacía y el texto no cuentan.

Pista: Contá solo los números, también el 0.

#### Tarjeta: CONTARA

`=CONTARA(A2:A5)` cuenta las celdas que **no están vacías**, tengan lo que tengan: números, textos o fechas. En inglés se llama COUNTA.

Es la que sirve para contar nombres de una lista. En esta planilla hay cuatro invitados, y `=CONTARA(A2:A5)` da 4.

| | A | B |
|---|---|---|
| 1 | Invitado | Respuesta |
| 2 | Ana | sí |
| 3 | Bruno |  |
| 4 | Carla | sí |
| 5 | Diego | no |
| 6 | Invitados | `=CONTARA(A2:A5)` |

*Ejercicio, escribir una fórmula*

**3. Escribí en B6 una fórmula que cuente cuántos invitados respondieron: las celdas de la columna B que tienen algo escrito.**

| | A | B |
|---|---|---|
| 1 | Invitado | Respuesta |
| 2 | Ana | sí |
| 3 | Bruno |  |
| 4 | Carla | sí |
| 5 | Diego | no |
| 6 | Respondieron |  |

La fórmula va en B6. Una solución: `=CONTARA(B2:B5)`

No pasan: `=CONTAR(B2:B5)`, `=3`, `=CONTARA(A2:A5)`

Explicación: `=CONTARA(B2:B5)` cuenta las respuestas, sean sí o no: 3. Con CONTAR daría 0, porque son textos.

Pista: Las respuestas son textos: necesitás la función que cuenta todo lo que no está vacío.

*Ejercicio, clasificar*

**4. Clasificá lo que hay en cada celda: ¿la cuentan las dos funciones, o solo CONTARA?**

- 1500: **CONTAR y CONTARA**
- Juan: **Solo CONTARA**
- 15/03/2027: **CONTAR y CONTARA**
- pendiente: **Solo CONTARA**
- 0: **CONTAR y CONTARA**

Explicación: CONTAR solo cuenta números, y las fechas son números. CONTARA cuenta todo lo que no esté vacío.

Pista: ¿Es un número o una fecha?

#### Tarjeta: CONTAR.BLANCO

`=CONTAR.BLANCO(B2:B5)` cuenta las celdas **vacías** del rango. En inglés se llama COUNTBLANK.

Sirve para ver qué falta completar: en esta planilla, dos alumnos no entregaron el trabajo y `=CONTAR.BLANCO(B2:B5)` da 2.

| | A | B |
|---|---|---|
| 1 | Alumno | Trabajo práctico |
| 2 | Sol | entregó |
| 3 | Tomás |  |
| 4 | Lara | entregó |
| 5 | Nico |  |
| 6 | Faltan | `=CONTAR.BLANCO(B2:B5)` |

*Ejercicio, escribir una fórmula*

**5. Escribí en B7 una fórmula que cuente cuántos pagos faltan cargar: las celdas vacías de la columna B.**

| | A | B |
|---|---|---|
| 1 | Mes | Pago |
| 2 | Enero | 30000 |
| 3 | Febrero |  |
| 4 | Marzo | 30000 |
| 5 | Abril |  |
| 6 | Mayo |  |
| 7 | Sin cargar |  |

La fórmula va en B7. Una solución: `=CONTAR.BLANCO(B2:B6)`

No pasan: `=CONTAR(B2:B6)`, `=3`

Explicación: `=CONTAR.BLANCO(B2:B6)` encuentra los tres meses sin pago cargado.

Pista: Buscá la función que cuenta las celdas en blanco.

*Ejercicio, unir con flechas*

**6. Uní cada función con las celdas que cuenta.**

- `CONTAR` con Las que tienen números
- `CONTARA` con Las que no están vacías
- `CONTAR.BLANCO` con Las vacías

Explicación: CONTAR busca números, CONTARA cualquier cosa escrita y CONTAR.BLANCO los huecos.

Pista: BLANCO quiere decir vacío.

#### Tarjeta: Contar para controlar

Contar sirve para controlar que una tabla esté completa. Si hay cinco socios y tres pagos, faltan dos: `=CONTARA(A2:A6)-CONTAR(B2:B6)` resta los pagos a los nombres.

En esta planilla hay tres socios y dos pagos, así que la fórmula da 1.

| | A | B |
|---|---|---|
| 1 | Socio | Pago |
| 2 | Ana | 5000 |
| 3 | Bruno |  |
| 4 | Carla | 5000 |
| 5 | Sin pagar | `=CONTARA(A2:A4)-CONTAR(B2:B4)` |

*Ejercicio, escribir una fórmula*

**7. Escribí en B7 una fórmula que calcule cuántos socios no pagaron: la cantidad de nombres menos la cantidad de pagos.**

| | A | B |
|---|---|---|
| 1 | Socio | Pago |
| 2 | Ana | 5000 |
| 3 | Bruno |  |
| 4 | Carla | 4500 |
| 5 | Diego |  |
| 6 | Eva | 5000 |
| 7 | No pagaron |  |

La fórmula va en B7. Una solución: `=CONTARA(A2:A6)-CONTAR(B2:B6)`

También valen: `=CONTAR.BLANCO(B2:B6)`

No pasan: `=2`, `=CONTAR(B2:B6)`

Explicación: Cinco nombres menos tres pagos dan 2. También sirve contar los pagos vacíos con CONTAR.BLANCO.

Pista: Contá los nombres con CONTARA y restale los pagos contados con CONTAR.

*Ejercicio, hacer la cuenta*

**8. Mirá la planilla. ¿Qué número muestra B6?**

| | A | B |
|---|---|---|
| 1 | Producto | Stock |
| 2 | Arroz | 12 |
| 3 | Fideos | agotado |
| 4 | Aceite | 7 |
| 5 | Harina |  |
| 6 | Con stock | `=CONTAR(B2:B5)` |

La celda B6 se ve con un ? hasta responder.

Respuesta: **2**

Explicación: CONTAR cuenta los números de B2 a B5: 12 y 7. El texto agotado y la celda vacía no cuentan.

Pista: Contá solo las celdas con números.

#### Ejercicios alternativos

*Alternativo, escribir una fórmula*

**1. Escribí en B6 una fórmula que cuente cuántas notas hay cargadas: las celdas con números.**

| | A | B |
|---|---|---|
| 1 | Alumno | Nota |
| 2 | Sol | 8 |
| 3 | Tomás | ausente |
| 4 | Lara | 6 |
| 5 | Nico | 9 |
| 6 | Notas cargadas |  |

La fórmula va en B6. Una solución: `=CONTAR(B2:B5)`

No pasan: `=CONTARA(B2:B5)`, `=3`

Explicación: `=CONTAR(B2:B5)` da 3: el texto ausente no es una nota.

Pista: Las notas son números.

*Alternativo, escribir una fórmula*

**2. Escribí en B6 una fórmula que cuente cuántas tareas tienen un responsable anotado.**

| | A | B |
|---|---|---|
| 1 | Tarea | Responsable |
| 2 | Comprar bebida | Ana |
| 3 | Llevar parlante |  |
| 4 | Hacer la torta | Luis |
| 5 | Decorar | Sofi |
| 6 | Con responsable |  |

La fórmula va en B6. Una solución: `=CONTARA(B2:B5)`

No pasan: `=CONTAR(B2:B5)`, `=CONTARA(A2:A5)`

Explicación: Los responsables son textos, así que se cuentan con CONTARA: 3.

Pista: Los nombres son textos.

*Alternativo, elegir*

**3. ¿Qué celdas cuenta la función CONTAR?**

- **[correcta]** Solo las que tienen números, también las fechas.
- Todas las que tienen algo escrito.
- Las vacías.
- Solo las que tienen texto.

Explicación: CONTAR cuenta números, y las fechas lo son. Para contar todo lo escrito está CONTARA.

Pista: Su nombre en inglés es COUNT, de contar números.

*Alternativo, verdadero o falso*

**4. CONTARA cuenta también las celdas que tienen texto.**

Respuesta: **Verdadero**

Explicación: CONTARA cuenta todas las celdas que no están vacías, tengan texto, números o fechas.

Pista: La A del final es de todas.

*Alternativo, hacer la cuenta*

**5. Mirá la planilla de asistencia. ¿Qué número muestra B7?**

| | A | B |
|---|---|---|
| 1 | Día | Asistentes |
| 2 | Lunes | 14 |
| 3 | Martes | feriado |
| 4 | Miércoles | 18 |
| 5 | Jueves |  |
| 6 | Viernes | 21 |
| 7 | Días con clase | `=CONTAR(B2:B6)` |

La celda B7 se ve con un ? hasta responder.

Respuesta: **3**

Explicación: Los días con un número de asistentes son lunes, miércoles y viernes: 3. Feriado es un texto y el jueves está vacío.

Pista: CONTAR solo cuenta números.

*Alternativo, clasificar*

**6. Clasificá cada pregunta según la función que la responde.**

- ¿Cuántas ventas tienen un monto cargado?: **CONTAR**
- ¿Cuántos nombres hay en la lista?: **CONTARA**
- ¿Cuántos días quedaron sin anotar?: **CONTAR.BLANCO**
- ¿Cuántas notas numéricas hay?: **CONTAR**
- ¿Cuántos comentarios se escribieron?: **CONTARA**

Explicación: Para montos y notas, CONTAR. Para nombres y comentarios, que son textos, CONTARA. Para lo que falta, CONTAR.BLANCO.

Pista: ¿Se cuentan números, textos o huecos?

*Alternativo, unir con flechas*

**7. A1:A4 tiene el número 5, la palabra sí, una celda vacía y el número 8. Uní cada fórmula con lo que muestra.**

- `=CONTAR(A1:A4)` con 2
- `=CONTARA(A1:A4)` con 3
- `=CONTAR.BLANCO(A1:A4)` con 1

Explicación: Números hay dos, celdas con algo hay tres y vacía hay una.

Pista: Empezá por la vacía.

*Alternativo, elegir*

**8. Tenés 30 nombres en A2:A31 y los pagos en B2:B31. ¿Qué fórmula muestra cuántos no pagaron?**

- **[correcta]** `=CONTARA(A2:A31)-CONTAR(B2:B31)`
- `=CONTAR(B2:B31)`
- `=CONTARA(A2:A31)`
- `=SUMA(B2:B31)`

Explicación: Los nombres menos los pagos dan los que faltan. Las otras fórmulas cuentan los pagos, los nombres o suman plata.

Pista: Es una resta entre dos cuentas.

### ex1-08 · Referencias fijas con $

Usás el signo $ para que una referencia no se mueva al copiar la fórmula, como la celda del dólar o de un porcentaje que usan todas las filas.

#### Tarjeta: El problema al copiar

En esta planilla, C2 tiene `=B2*E2`: los dólares por el valor del dólar. Al copiarla a C3 quedó `=B3*E3`, y E3 está vacía. Por eso C3 muestra 0.

La referencia al dólar se movió con la copia, como todas las referencias relativas, pero el dólar está solo en E2.

| | A | B | C | D | E |
|---|---|---|---|---|---|
| 1 | Producto | Dólares | Pesos |  | Dólar |
| 2 | Auriculares | 25 | `=B2*E2` |  | 1200 |
| 3 | Teclado | 40 | `=B3*E3` |  |  |

*Ejercicio, elegir*

**1. En la planilla, ¿por qué C3 muestra 0?**

| | A | B | C | D | E |
|---|---|---|---|---|---|
| 1 | Producto | Dólares | Pesos |  | Dólar |
| 2 | Auriculares | 25 | `=B2*E2` |  | 1200 |
| 3 | Teclado | 40 | `=B3*E3` |  |  |

- **[correcta]** Al copiar la fórmula, E2 pasó a ser E3, que está vacía.
- Porque el teclado no tiene precio.
- Porque la fórmula está mal escrita.
- Porque la columna está en formato de texto.

Explicación: La referencia al dólar bajó una fila con la copia y quedó apuntando a una celda vacía. En una cuenta, una celda vacía vale 0.

Pista: Tocá C3 y mirá su fórmula.

*Ejercicio, elegir*

**2. Al copiar `=B2*E2` hacia abajo, ¿qué referencia tiene que quedar igual en todas las filas?**

- **[correcta]** E2, la celda del dólar.
- B2, la celda de los dólares de cada producto.
- Las dos.
- Ninguna.

Explicación: Cada fila usa sus propios dólares, que sí tienen que moverse, pero el valor del dólar es uno solo.

Pista: ¿Cuál de las dos es igual para todos los productos?

#### Tarjeta: El signo $

El signo **$** fija una referencia: `$E$2` no se mueve cuando copiás la fórmula. Se llama referencia **absoluta**.

Con `=B2*$E$2` en C2, al copiar hacia abajo queda `=B3*$E$2`, `=B4*$E$2`... La parte de cada producto se mueve y el dólar queda fijo. En esta planilla, C3 muestra 48.000.

El $ acá no tiene nada que ver con plata: es solo la marca que fija la referencia.

| | A | B | C | D | E |
|---|---|---|---|---|---|
| 1 | Producto | Dólares | Pesos |  | Dólar |
| 2 | Auriculares | 25 | `=B2*$E$2` |  | 1200 |
| 3 | Teclado | 40 | `=B3*$E$2` |  |  |

*Ejercicio, escribir una fórmula*

**3. Escribí en C2 una fórmula que pase los dólares a pesos con el valor de E2, y copiala hasta C4.**

| | A | B | C | D | E |
|---|---|---|---|---|---|
| 1 | Producto | Dólares | Pesos |  | Dólar |
| 2 | Auriculares | 25 |  |  | 1200 |
| 3 | Teclado | 40 |  |  |  |
| 4 | Mouse | 15 |  |  |  |

La fórmula va en C2 y se copia hasta C4. Una solución: `=B2*$E$2`

También valen: `=$E$2*B2`, `=B2*E$2`

No pasan: `=B2*E2`, `=B2*1200`

Explicación: Con `=B2*$E$2` cada fila usa sus dólares y todas usan el mismo dólar de E2. Sin los $, las filas de abajo darían 0.

Pista: Escribí la fórmula para la fila 2 y poné $ antes de la E y antes del 2.

*Ejercicio, escribir la respuesta*

**4. Copiás `=B2*$E$2` de C2 a C3. ¿Qué fórmula queda en C3?**

Respuestas que valen: `=B3*$E$2`, `B3*$E$2`

Explicación: B2 es relativa y baja a B3; $E$2 está fijada y no cambia.

Pista: La parte con $ no se mueve.

#### Tarjeta: La tecla F4

En la computadora no hace falta escribir los $ a mano: mientras escribís la fórmula, con el cursor sobre la referencia, apretá **F4**. E2 pasa a ser `$E$2`.

Si la seguís apretando, va cambiando: `$E$2`, `E$2`, `$E2` y de nuevo `E2`. En una Mac el atajo es Cmd y T. En Google Sheets también funciona F4.

En el celular escribís el signo $ desde el teclado, o con el botón $ de esta app.

*Ejercicio, ordenar*

**5. Ordená cómo va cambiando la referencia E2 cada vez que apretás F4.**

Orden correcto:

1. $E$2
2. E$2
3. $E2
4. E2

Explicación: Primero fija todo, después solo la fila, después solo la columna y al final vuelve a no fijar nada.

Pista: La primera vez fija las dos partes.

*Ejercicio, elegir*

**6. Estás escribiendo una fórmula en Excel y el cursor está sobre la referencia E2. ¿Qué hace la tecla F4?**

- **[correcta]** Le agrega los signos $ para fijarla.
- Borra la referencia.
- Copia la fórmula hacia abajo.
- Cambia E2 por E3.

Explicación: F4 agrega los $ a la referencia donde está el cursor, y cada vez que la apretás cambia qué parte queda fija.

Pista: Es un atajo para fijar referencias.

#### Tarjeta: Fijar solo la fila o la columna

Podés fijar una sola parte de la referencia. `$A2` fija la **columna** A y deja moverse la fila. `B$1` fija la **fila** 1 y deja moverse la columna.

Sirve para tablas de doble entrada, como esta tabla de multiplicar: en B2 va `=$A2*B$1`, y copiada a toda la tabla siempre multiplica el número de la columna A por el de la fila 1. C3 tiene `=$A3*C$1`, que da 4.

| | A | B | C | D |
|---|---|---|---|---|
| 1 |  | 1 | 2 | 3 |
| 2 | 1 | `=$A2*B$1` | `=$A2*C$1` | `=$A2*D$1` |
| 3 | 2 | `=$A3*B$1` | `=$A3*C$1` | `=$A3*D$1` |
| 4 | 3 | `=$A4*B$1` | `=$A4*C$1` | `=$A4*D$1` |

*Ejercicio, escribir una fórmula*

**7. Escribí en B2 una fórmula que multiplique el número de la columna A por el de la fila 1, y que sirva al copiarla a toda la tabla, hasta D4.**

| | A | B | C | D |
|---|---|---|---|---|
| 1 |  | 1 | 2 | 3 |
| 2 | 1 |  |  |  |
| 3 | 2 |  |  |  |
| 4 | 3 |  |  |  |

La fórmula va en B2 y se copia hasta D4. Una solución: `=$A2*B$1`

También valen: `=B$1*$A2`

No pasan: `=A2*B1`, `=$A$2*$B$1`

Explicación: En `=$A2*B$1` la columna A queda fija para los números de la izquierda y la fila 1 queda fija para los de arriba.

Pista: El número de la izquierda siempre está en la columna A, y el de arriba siempre en la fila 1.

*Ejercicio, elegir*

**8. ¿Qué queda fijo en la referencia `B$1` al copiar la fórmula?**

- **[correcta]** La fila 1: la columna se puede mover.
- La columna B: la fila se puede mover.
- Las dos.
- Ninguna.

Explicación: El $ fija lo que tiene inmediatamente después: en B$1, el número de fila.

Pista: Mirá qué tiene el $ a su derecha.

#### Ejercicios alternativos

*Alternativo, escribir una fórmula*

**1. Todos los productos tienen el mismo descuento, anotado en E2. Escribí en C2 el precio con descuento, el precio por 1 menos el descuento, y copiala hasta C4.**

| | A | B | C | D | E |
|---|---|---|---|---|---|
| 1 | Producto | Precio | Con descuento |  | Descuento |
| 2 | Campera | 60000 |  |  | 0,2 |
| 3 | Remera | 15000 |  |  |  |
| 4 | Gorra | 9000 |  |  |  |

Formato: columna E, %.

La fórmula va en C2 y se copia hasta C4. Una solución: `=B2*(1-$E$2)`

También valen: `=B2-B2*$E$2`, `=B2*(1-E$2)`

No pasan: `=B2*(1-E2)`, `=B2*0,8`

Explicación: Con `=B2*(1-$E$2)` cada precio queda con el 20 % menos: la campera, 48.000. El descuento queda fijo con los $.

Pista: Poné entre paréntesis 1 menos el descuento, y fijá el descuento con $.

*Alternativo, escribir la respuesta*

**2. Copiás `=$A2*B$1` de B2 a C3, una fila abajo y una columna a la derecha. ¿Qué fórmula queda en C3?**

Respuestas que valen: `=$A3*C$1`, `$A3*C$1`

Explicación: En $A2 la columna está fija y la fila baja: $A3. En B$1 la fila está fija y la columna se corre: C$1.

Pista: Lo que tiene $ adelante no cambia.

*Alternativo, elegir*

**3. El valor del dólar está en F1 y lo usás en una columna de fórmulas. ¿Cómo escribís la referencia para que no se mueva al copiar?**

- **[correcta]** $F$1
- F1
- F$
- $F

Explicación: Con $ antes de la columna y antes de la fila, la referencia queda fija en las dos direcciones.

Pista: Un $ antes de cada parte.

*Alternativo, escribir una fórmula*

**4. Escribí en C2 qué parte del total es cada gasto: el gasto dividido por el total de B6. Copiala hasta C5.**

| | A | B | C |
|---|---|---|---|
| 1 | Gasto | Monto | Parte |
| 2 | Alquiler | 250000 |  |
| 3 | Comida | 180000 |  |
| 4 | Transporte | 40000 |  |
| 5 | Otros | 30000 |  |
| 6 | Total | `=SUMA(B2:B5)` |  |

Formato: columna C, %.

La fórmula va en C2 y se copia hasta C5. Una solución: `=B2/$B$6`

También valen: `=B2/B$6`

No pasan: `=B2/B6`, `=B2/500000`

Explicación: Con `=B2/$B$6` todos los gastos se dividen por el mismo total: el alquiler es el 50 %. Sin el $, las filas de abajo dividirían por celdas vacías y darían error.

Pista: Fijá la celda del total con $.

*Alternativo, verdadero o falso*

**5. En la referencia $B2, al copiar la fórmula hacia abajo, la fila cambia.**

Respuesta: **Verdadero**

Explicación: El $ está antes de la B, así que solo la columna queda fija: la fila se mueve.

Pista: Mirá qué tiene el $ a su derecha.

*Alternativo, unir con flechas*

**6. Uní cada referencia con lo que queda fijo al copiarla.**

- `$C$3` con La columna y la fila
- `C$3` con Solo la fila
- `$C3` con Solo la columna

Explicación: El $ fija la parte que tiene a la derecha: la letra de la columna o el número de la fila.

Pista: Empezá por la que tiene dos $.

*Alternativo, ordenar*

**7. Ordená los pasos para fijar una referencia con F4 en Excel.**

Orden correcto:

1. Escribí la fórmula hasta la referencia, por ejemplo =B2/E2.
2. Dejá el cursor sobre E2.
3. Apretá F4: queda $E$2.

Explicación: F4 actúa sobre la referencia donde está el cursor, así que primero tiene que estar escrita.

Pista: La referencia tiene que existir antes de fijarla.

*Alternativo, elegir*

**8. ¿Qué pasa si copiás `=B2*E2` hacia abajo cuando el valor del dólar está solo en E2?**

- **[correcta]** Las filas de abajo usan E3, E4 y siguientes, que están vacías, y dan 0.
- Todas las filas usan E2.
- La planilla avisa que hay un error de escritura.
- La planilla agrega los $ sola.

Explicación: Sin $, la referencia se mueve con la copia. Por eso hay que escribir `$E$2`.

Pista: Las referencias sin $ se mueven.

### ex1-09 · El formato no cambia el valor

Le das formato de moneda, porcentaje, decimales y fecha a las celdas, y entendés que el formato cambia cómo se ve el número, no el número.

#### Tarjeta: Formato de moneda

El **formato** cambia cómo se ve un número, no el número. En esta planilla, B3 guarda 1100,5 y, con formato de moneda, se ve $ 1.100,50. Tocala y mirá la barra de fórmulas.

En Excel, el formato se elige en la pestaña Inicio, en el grupo Número. En Google Sheets, en el menú Formato, opción Número.

> **Ojo:** no escribas el signo $ a mano en cada celda: usá el formato, así el número sigue sirviendo para las cuentas.

| | A | B |
|---|---|---|
| 1 | Producto | Precio |
| 2 | Yerba | 3200 |
| 3 | Azúcar | 1100,5 |

Formato: columna B, $.

*Ejercicio, elegir*

**1. Una celda con formato de moneda muestra $ 1.100,50. ¿Qué número guarda?**

- **[correcta]** 1100,5
- El texto 1.100,50 pesos
- 110050
- 1100

Explicación: El formato agrega el signo, los puntos de los miles y los decimales, pero el valor guardado es 1100,5.

Pista: El formato solo cambia cómo se ve.

*Ejercicio, escribir una fórmula*

**2. Escribí en B4 una fórmula que sume los dos precios. Como la columna tiene formato de moneda, el total también se va a ver con el signo $.**

| | A | B |
|---|---|---|
| 1 | Producto | Precio |
| 2 | Yerba | 3200 |
| 3 | Azúcar | 1100,5 |
| 4 | Total |  |

Formato: columna B, $.

La fórmula va en B4. Una solución: `=B2+B3`

También valen: `=SUMA(B2:B3)`

No pasan: `=4300,5`, `=B2`

Explicación: `=B2+B3` suma los valores guardados, 3200 y 1100,5, y el formato muestra el total como $ 4.300,50.

Pista: Sumá las dos celdas, como siempre: el formato no cambia nada de la fórmula.

#### Tarjeta: Porcentajes

Un porcentaje es un número dividido por 100: 21 % es **0,21**. Con formato de porcentaje, una celda que guarda 0,21 se ve 21 %.

Podés escribir 21% directamente y la planilla guarda 0,21. En las fórmulas, multiplicar por ese porcentaje da la parte: en esta planilla, `=A2*B2` calcula el 21 % de 10.000, que es 2.100.

| | A | B | C |
|---|---|---|---|
| 1 | Precio | IVA | IVA en pesos |
| 2 | 10000 | 0,21 | `=A2*B2` |

Formato: columna B, %.

*Ejercicio, elegir*

**3. Una celda con formato de porcentaje muestra 35 %. ¿Qué número guarda?**

- **[correcta]** 0,35
- 35
- 3,5
- El texto 35 %

Explicación: 35 % es 35 dividido 100: 0,35. Por eso multiplicar por esa celda da el 35 % de algo.

Pista: Un porcentaje es una parte de 100.

*Ejercicio, escribir una fórmula*

**4. Escribí en C2 una fórmula que calcule el descuento en pesos: el precio por el porcentaje de B2.**

| | A | B | C |
|---|---|---|---|
| 1 | Precio | Descuento | Descuento en pesos |
| 2 | 24000 | 0,15 |  |

Formato: columna B, %.

La fórmula va en C2. Una solución: `=A2*B2`

También valen: `=B2*A2`

No pasan: `=A2*15`, `=A2*0,15`, `=3600`

Explicación: B2 guarda 0,15, así que `=A2*B2` da el 15 % de 24.000: 3.600.

Pista: Multiplicá el precio por la celda del descuento.

#### Tarjeta: Decimales a la vista

Los botones para **aumentar y disminuir decimales** cambian cuántos decimales se ven, no cuántos tiene el número.

En esta planilla, B2 tiene `=2/3` y muestra 0,67 porque el formato tiene dos decimales, pero guarda 0,666666... Las cuentas usan el número completo.

Por eso, a veces una suma parece no cerrar por un centavo. Para redondear de verdad hay funciones, que vas a ver más adelante.

| | A | B |
|---|---|---|
| 1 | Cuenta | Resultado |
| 2 | 2 dividido 3 | `=2/3` |

Formato: columna B, 0,00.

*Ejercicio, hacer la cuenta*

**5. B2 muestra 0,67 porque el formato tiene dos decimales, pero guarda 2 dividido 3. ¿Qué número muestra C2, que multiplica B2 por 3?**

| | A | B | C |
|---|---|---|---|
| 1 | Cuenta | Resultado | Por 3 |
| 2 | 2 dividido 3 | `=2/3` | `=B2*3` |

Formato: columna B, 0,00. La celda C2 se ve con un ? hasta responder.

Respuesta: **2**

Explicación: C2 usa el valor guardado, 0,666666..., y por 3 da 2. Si usara el 0,67 que se ve, daría 2,01.

Pista: Las cuentas usan el número completo, no el que se ve.

*Ejercicio, clasificar*

**6. Clasificá cada acción: ¿cambia el valor de la celda, o solo cómo se ve?**

- Aplicar formato de moneda: **Solo cambia cómo se ve**
- Escribir otro número encima: **Cambia el valor**
- Quitar decimales con el botón: **Solo cambia cómo se ve**
- Poner la letra en negrita: **Solo cambia cómo se ve**
- Borrar el contenido: **Cambia el valor**

Explicación: El formato, los decimales a la vista y la negrita solo cambian cómo se ve. Escribir o borrar sí cambia lo guardado.

Pista: ¿Cambia lo que muestra la barra de fórmulas?

#### Tarjeta: Fechas con formato

Para la planilla, una fecha es un número: la cantidad de días desde el comienzo de 1900. El 15 de marzo de 2027 es el 46.461.

Por eso, si una columna de fechas de repente muestra números de cinco cifras, no se rompió: cambió el formato. Volvé a elegir el formato Fecha. En esta planilla, la misma fecha se ve de las dos maneras.

Y como son números, a una fecha le podés sumar días.

| | A | B |
|---|---|---|
| 1 | Fecha | Como número |
| 2 | 2027-03-15 | `=A2` |

Formato: columna B, 0.

*Ejercicio, elegir*

**7. Una columna de fechas de repente muestra números como 46.461. ¿Qué pasó?**

- **[correcta]** Cambió el formato de las celdas a número: las fechas siguen ahí.
- Se borraron las fechas.
- Alguien escribió esos números encima.
- La planilla se rompió.

Explicación: Una fecha es un número con formato de fecha. Con formato de número se ve la cantidad de días.

Pista: Pensá en qué es una fecha para la planilla.

*Ejercicio, escribir una fórmula*

**8. Escribí en B3 una fórmula que calcule la fecha de vencimiento: 30 días después de la fecha de compra.**

| | A | B |
|---|---|---|
| 1 | Dato | Fecha |
| 2 | Compra | 2027-03-15 |
| 3 | Vence |  |

Formato: columna B, fecha.

La fórmula va en B3. Una solución: `=B2+30`

No pasan: `=30`, `=B2+1`

Explicación: A una fecha se le suman días como a cualquier número: `=B2+30` da el 14 de abril de 2027.

Pista: Sumale 30 a la celda de la compra.

#### Ejercicios alternativos

*Alternativo, escribir una fórmula*

**1. Escribí en B4 el total de la compra: la suma de los dos montos. La columna tiene formato de moneda.**

| | A | B |
|---|---|---|
| 1 | Concepto | Monto |
| 2 | Comida | 18500,8 |
| 3 | Bebida | 6200,25 |
| 4 | Total |  |

Formato: columna B, $.

La fórmula va en B4. Una solución: `=SUMA(B2:B3)`

También valen: `=B2+B3`

No pasan: `=24701`

Explicación: `=SUMA(B2:B3)` da 24701, y el formato de moneda lo muestra como $ 24.701,00.

Pista: Sumá las dos celdas.

*Alternativo, escribir una fórmula*

**2. Escribí en C2 el aumento en pesos: el sueldo por el porcentaje de aumento de B2.**

| | A | B | C |
|---|---|---|---|
| 1 | Sueldo | Aumento | Aumento en pesos |
| 2 | 850000 | 0,08 |  |

Formato: columna B, %, columna C, $.

La fórmula va en C2. Una solución: `=A2*B2`

También valen: `=B2*A2`

No pasan: `=A2*8`, `=A2*0,08`

Explicación: B2 guarda 0,08, así que `=A2*B2` da 68.000, el 8 % del sueldo.

Pista: Multiplicá el sueldo por la celda del porcentaje.

*Alternativo, elegir*

**3. ¿Qué muestra una celda que guarda 0,5 si le ponés formato de porcentaje?**

- **[correcta]** 50 %
- 0,5 %
- 5 %
- 0,50

Explicación: 0,5 es la mitad, y la mitad es el 50 %.

Pista: Multiplicá por 100 para ver el porcentaje.

*Alternativo, verdadero o falso*

**4. Si quitás decimales con el botón de formato, la planilla redondea el valor guardado en la celda.**

Respuesta: **Falso**

Explicación: El botón solo cambia cómo se ve: el valor guardado sigue con todos sus decimales.

Pista: Acordate del 0,67 que guardaba 2 dividido 3.

*Alternativo, hacer la cuenta*

**5. Mirá la planilla: C2 divide el precio en 8 cuotas. ¿De cuánto es cada cuota, en pesos?**

| | A | B | C |
|---|---|---|---|
| 1 | Precio | Cuotas | Cuota |
| 2 | 10000 | 8 | `=A2/B2` |

Formato: columna C, $. La celda C2 se ve con un ? hasta responder.

Respuesta: **1250**

Explicación: 10.000 dividido 8 da 1.250, y el formato de moneda lo muestra como $ 1.250,00.

Pista: Dividí el precio por la cantidad de cuotas.

*Alternativo, unir con flechas*

**6. Uní cada valor guardado con cómo se ve con el formato indicado.**

- `0,25 con formato de porcentaje` con 25 %
- `1500 con formato de moneda` con $ 1.500,00
- `2,5 con formato sin decimales` con 3

Explicación: El porcentaje multiplica por 100 lo que se ve, la moneda agrega el signo y dos decimales, y sin decimales se ve redondeado.

Pista: Empezá por el porcentaje.

*Alternativo, elegir*

**7. ¿Cuál de estas acciones cambia el valor guardado en la celda, y no solo cómo se ve?**

- **[correcta]** Escribir otro número encima.
- Aplicar formato de moneda.
- Aumentar los decimales.
- Cambiar el color de la letra.

Explicación: El formato, los decimales y el color cambian la apariencia. Escribir encima cambia lo que la celda guarda.

Pista: ¿Qué cambia la barra de fórmulas?

*Alternativo, ordenar*

**8. Ordená los pasos para darle formato de moneda a una columna en Excel.**

Orden correcto:

1. Elegí las celdas de la columna.
2. Andá a la pestaña Inicio.
3. En el grupo Número, elegí Moneda.

Explicación: Primero se eligen las celdas, y después se les aplica el formato desde la pestaña Inicio.

Pista: Primero elegís a qué celdas se lo das.

## Unidad: Ordenar, calcular y presupuestar

### ex1-10 · Ordenar y filtrar

Ordenás una tabla de muchas maneras y filtrás para ver solo las filas que te interesan, sin romper los datos.

#### Tarjeta: Ordenar una tabla

Para ordenar, elegí una celda de la tabla y andá a la pestaña **Datos**: Ordenar de A a Z para textos, o de menor a mayor para números. La planilla mueve las filas completas, así cada nombre sigue al lado de su número.

> **Ojo:** si elegís una sola columna, Excel pregunta si querés ampliar la selección. Decí que sí: si ordenás solo esa columna, los datos quedan mezclados.

En Google Sheets está en el menú Datos, opción Ordenar rango.

| | A | B |
|---|---|---|
| 1 | Vendedor | Ventas |
| 2 | Ana | 35000 |
| 3 | Luis | 42000 |
| 4 | Marta | 58000 |
| 5 | Nico | 21000 |
| 6 | Sofi | 44000 |

*Ejercicio, elegir*

**1. Elegís solo la columna de montos y la ordenás sin ampliar la selección. ¿Qué pasa?**

- **[correcta]** Los montos cambian de lugar y ya no quedan al lado de su nombre.
- Se ordena toda la tabla igual.
- La planilla borra los nombres.
- No pasa nada.

Explicación: Si ordenás una columna sola, las otras se quedan donde estaban, y cada monto termina al lado de otro nombre.

Pista: Pensá qué pasa con la columna que no elegiste.

*Ejercicio, ordenar*

**2. Ordená estos precios de menor a mayor, como los dejaría la planilla.**

Orden correcto:

1. 1.980
2. 2.190
3. 2.350
4. 2.600

Explicación: De menor a mayor, el más chico queda arriba: 1.980, 2.190, 2.350 y 2.600.

Pista: Empezá por el más barato.

#### Tarjeta: Ordenar por varias columnas

Con **Ordenar personalizado**, en el botón Ordenar de la pestaña Datos, podés ordenar por más de una columna: primero por una y, cuando hay empates, por otra.

Por ejemplo, primero por rubro de la A a la Z y, dentro de cada rubro, por monto de mayor a menor. Así quedan agrupados y con el gasto más grande arriba.

A veces no hace falta ordenar: para saber cuál es la venta más alta alcanza con `=MAX()`, y la tabla queda como estaba.

*Ejercicio, escribir una fórmula*

**3. Sin ordenar la tabla, escribí en B7 una fórmula que muestre la venta más alta.**

| | A | B |
|---|---|---|
| 1 | Vendedor | Ventas |
| 2 | Ana | 35000 |
| 3 | Luis | 42000 |
| 4 | Marta | 58000 |
| 5 | Nico | 21000 |
| 6 | Sofi | 44000 |
| 7 | La más alta |  |

La fórmula va en B7. Una solución: `=MAX(B2:B6)`

No pasan: `=B4`, `=58000`

Explicación: `=MAX(B2:B6)` encuentra la venta más alta, 58.000, y sigue funcionando si alguien ordena o cambia la tabla.

Pista: Usá la función del valor más alto con todas las ventas.

*Ejercicio, elegir*

**4. Querés la lista de gastos agrupada por rubro y, dentro de cada rubro, del más caro al más barato. ¿Cómo la ordenás?**

- **[correcta]** Primero por rubro y después por monto, de mayor a menor.
- Solo por monto, de mayor a menor.
- Primero por monto y después por rubro.
- Por fecha.

Explicación: El primer criterio agrupa y el segundo ordena adentro de cada grupo.

Pista: ¿Qué tiene que quedar junto?

#### Tarjeta: Filtrar

Con **Filtro**, en la pestaña Datos, aparecen flechas en los títulos. Tocá una flecha y elegí qué valores querés ver: por ejemplo, solo el rubro Comida.

Las demás filas quedan **ocultas**, no borradas. Te das cuenta porque los números de fila se ven salteados y de otro color. Para ver todo de nuevo, quitá el filtro.

En Google Sheets está en el menú Datos, opción Crear un filtro.

*Ejercicio, elegir*

**5. Filtraste la tabla para ver solo los gastos de Comida. ¿Qué pasó con las otras filas?**

- **[correcta]** Están ocultas y vuelven cuando quitás el filtro.
- Se borraron.
- Se movieron a otra hoja.
- Pasaron al final de la tabla.

Explicación: Un filtro esconde filas, no las borra: al quitarlo, la tabla vuelve a estar completa.

Pista: Filtrar no es borrar.

*Ejercicio, clasificar*

**6. Clasificá cada tarea: ¿la resolvés ordenando o filtrando?**

- Ver los productos del más caro al más barato: **Ordenar**
- Ver solo las ventas de marzo: **Filtrar**
- Poner los nombres en orden alfabético: **Ordenar**
- Mostrar solo los gastos de más de $ 10.000: **Filtrar**
- Ver primero las fechas más recientes: **Ordenar**

Explicación: Ordenar cambia el orden de todas las filas; filtrar deja ver solo algunas.

Pista: ¿Se ven todas las filas o solo algunas?

#### Tarjeta: Tablas listas para ordenar

Ordenar y filtrar funcionan bien si la tabla está bien armada:

- una sola fila de títulos, arriba;
- los datos seguidos, sin filas ni columnas vacías en el medio;
- sin celdas combinadas;
- un tipo de dato por columna.

Los cálculos que dependen de toda la tabla, como la diferencia de cada fila con el promedio, conviene hacerlos con referencias fijas, así sirven en cualquier orden.

*Ejercicio, escribir una fórmula*

**7. Escribí en C2 cuánto se aleja cada venta del promedio: la venta menos el promedio de todas las ventas. Copiala hasta C6.**

| | A | B | C |
|---|---|---|---|
| 1 | Vendedor | Ventas | Diferencia |
| 2 | Ana | 35000 |  |
| 3 | Luis | 42000 |  |
| 4 | Marta | 58000 |  |
| 5 | Nico | 21000 |  |
| 6 | Sofi | 44000 |  |

La fórmula va en C2 y se copia hasta C6. Una solución: `=B2-PROMEDIO($B$2:$B$6)`

También valen: `=B2-PROMEDIO(B$2:B$6)`

No pasan: `=B2-PROMEDIO(B2:B6)`, `=B2-40000`

Explicación: El promedio es 40.000. Con el rango fijo, `=B2-PROMEDIO($B$2:$B$6)` compara cada venta con el mismo promedio: Ana queda en -5.000.

Pista: Restale a B2 el PROMEDIO de todas las ventas, con el rango fijado con $.

*Ejercicio, elegir*

**8. ¿Cuál de estas tablas se puede ordenar y filtrar sin problemas?**

- **[correcta]** Una fila de títulos y los datos seguidos, sin filas vacías en el medio.
- Títulos en dos filas combinadas y una fila vacía cada cinco datos.
- Una con un total escrito en el medio de los datos.
- Dos tablas distintas pegadas, sin una columna vacía entre ellas.

Explicación: Las filas vacías, las celdas combinadas y los totales en el medio confunden a la planilla cuando ordena o filtra.

Pista: Buscá la más simple.

#### Ejercicios alternativos

*Alternativo, escribir una fórmula*

**1. Sin ordenar la tabla, escribí en B7 una fórmula que muestre el gasto más chico.**

| | A | B |
|---|---|---|
| 1 | Rubro | Monto |
| 2 | Comida | 85000 |
| 3 | Transporte | 32000 |
| 4 | Salidas | 18000 |
| 5 | Servicios | 41000 |
| 6 | Ropa | 27000 |
| 7 | El más chico |  |

La fórmula va en B7. Una solución: `=MIN(B2:B6)`

No pasan: `=B4`, `=18000`

Explicación: `=MIN(B2:B6)` encuentra el gasto más chico, 18.000, esté en la fila que esté.

Pista: La función del valor más bajo es MIN.

*Alternativo, escribir una fórmula*

**2. Escribí en C2 cuánto le falta a cada vendedor para llegar a la venta más alta, y copiala hasta C6.**

| | A | B | C |
|---|---|---|---|
| 1 | Vendedor | Ventas | Le falta |
| 2 | Ana | 35000 |  |
| 3 | Luis | 42000 |  |
| 4 | Marta | 58000 |  |
| 5 | Nico | 21000 |  |
| 6 | Sofi | 44000 |  |

La fórmula va en C2 y se copia hasta C6. Una solución: `=MAX($B$2:$B$6)-B2`

También valen: `=MAX(B$2:B$6)-B2`

No pasan: `=MAX(B2:B6)-B2`, `=58000-B2`

Explicación: Con `=MAX($B$2:$B$6)-B2` todas las filas comparan con la misma venta más alta: a Ana le faltan 23.000 y a Marta, 0.

Pista: El MAX de todas las ventas, con el rango fijo, menos la venta de la fila.

*Alternativo, ordenar*

**3. Ordená estos nombres de la A a la Z, como lo haría la planilla.**

Orden correcto:

1. Ana
2. Bruno
3. Carla
4. Diego

Explicación: En orden alfabético: Ana, Bruno, Carla y Diego.

Pista: Mirá la primera letra de cada nombre.

*Alternativo, verdadero o falso*

**4. Cuando filtrás una tabla, las filas que no se ven quedan borradas.**

Respuesta: **Falso**

Explicación: El filtro solo las oculta. Al quitarlo, vuelven todas.

Pista: Pensá en los números de fila salteados.

*Alternativo, elegir*

**5. Vas a ordenar una tabla por la columna de montos. ¿Qué conviene elegir antes?**

- **[correcta]** Una celda de la tabla, o la tabla entera.
- Solo la columna de montos, sin ampliar la selección.
- La fila de títulos sola.
- Una celda vacía afuera de la tabla.

Explicación: Con una celda de la tabla elegida, la planilla reconoce toda la tabla y mueve las filas completas.

Pista: La planilla tiene que saber cuál es la tabla entera.

*Alternativo, unir con flechas*

**6. Uní cada opción de la pestaña Datos con lo que hace.**

- `Ordenar de menor a mayor` con Los números más chicos quedan arriba
- `Ordenar de mayor a menor` con Los números más grandes quedan arriba
- `Filtro` con Agrega flechas a los títulos para elegir qué filas ver

Explicación: Las dos formas de ordenar cambian el orden; el filtro elige qué se ve.

Pista: Empezá por el filtro.

*Alternativo, clasificar*

**7. Clasificá cada cosa: ¿complica ordenar y filtrar, o no molesta?**

- Una fila vacía en el medio de la tabla: **Complica**
- Celdas combinadas en los títulos: **Complica**
- Una fila de títulos arriba: **No molesta**
- Un total escrito en el medio de los datos: **Complica**
- Datos del mismo tipo en cada columna: **No molesta**

Explicación: Las filas vacías, las celdas combinadas y los totales en el medio rompen la tabla. Los títulos arriba y las columnas prolijas ayudan.

Pista: ¿Corta la tabla en pedazos?

*Alternativo, elegir*

**8. Después de filtrar, los números de fila se ven salteados y de otro color. ¿Qué significa?**

- **[correcta]** Que hay filas ocultas por el filtro.
- Que se borraron filas.
- Que hay un error en la tabla.
- Que las filas quedaron ordenadas.

Explicación: Es la forma en que la planilla avisa que hay un filtro y que algunas filas no se ven.

Pista: Faltan números porque hay filas que no se muestran.

### ex1-11 · Porcentajes

Calculás porcentajes, aumentos y descuentos, qué parte del total es cada cosa y cuánto cambió un valor de un mes a otro.

#### Tarjeta: Calcular un porcentaje

Para calcular el 15 % de un número, multiplicalo por 15 %, que es 0,15. Si el porcentaje está en una celda, usá esa celda: `=A2*B2`.

En esta planilla, el 15 % de 8.000 da 1.200.

| | A | B | C |
|---|---|---|---|
| 1 | Precio | Porcentaje | Resultado |
| 2 | 8000 | 0,15 | `=A2*B2` |

Formato: columna B, %.

*Ejercicio, escribir una fórmula*

**1. Escribí en C2 una fórmula que calcule la propina: el total de la cuenta por el porcentaje de B2.**

| | A | B | C |
|---|---|---|---|
| 1 | Cuenta | Propina | Propina en pesos |
| 2 | 46000 | 0,1 |  |

Formato: columna B, %.

La fórmula va en C2. Una solución: `=A2*B2`

También valen: `=B2*A2`

No pasan: `=A2*10`, `=A2*10%`, `=4600`

Explicación: B2 guarda 0,1, el 10 %: `=A2*B2` da 4.600.

Pista: Multiplicá la cuenta por la celda del porcentaje.

*Ejercicio, hacer la cuenta*

**2. ¿Cuánto es el 30 % de 25.000?**

Respuesta: **7500**

Explicación: 25.000 por 0,3 da 7.500.

Pista: Multiplicá por 0,3.

#### Tarjeta: Aumentos y descuentos

Para sumarle un aumento a un precio, multiplicalo por **1 más el porcentaje**: con un 8 % de aumento, `=A2*(1+B2)`, que es el precio por 1,08.

Para un descuento, por **1 menos el porcentaje**: con un 20 % de descuento, `=A2*(1-B2)`, que es el precio por 0,8.

En esta planilla, 50.000 con un 8 % de aumento queda en 54.000.

| | A | B | C |
|---|---|---|---|
| 1 | Precio | Aumento | Precio nuevo |
| 2 | 50000 | 0,08 | `=A2*(1+B2)` |

Formato: columna B, %.

*Ejercicio, escribir una fórmula*

**3. Escribí en C2 el precio con el descuento de B2 aplicado.**

| | A | B | C |
|---|---|---|---|
| 1 | Precio | Descuento | Precio final |
| 2 | 36000 | 0,25 |  |

Formato: columna B, %.

La fórmula va en C2. Una solución: `=A2*(1-B2)`

También valen: `=A2-A2*B2`

No pasan: `=A2*B2`, `=A2-B2`, `=A2*0,75`

Explicación: Con un 25 % menos, se paga el 75 %: `=A2*(1-B2)` da 27.000.

Pista: Multiplicá el precio por 1 menos el descuento, con paréntesis.

*Ejercicio, elegir*

**4. Un precio sube 10 % y después baja 10 %. ¿Cómo queda comparado con el precio original?**

- **[correcta]** 1 % más bajo.
- Igual.
- 1 % más alto.
- 10 % más bajo.

Explicación: Con 100: sube a 110, y el 10 % de 110 es 11, así que baja a 99. El segundo porcentaje se calcula sobre otro número.

Pista: Probá con un precio de 100.

#### Tarjeta: Qué parte del total

Para saber qué parte del total es cada cosa, dividí la parte por el total y dale formato de porcentaje: `=B2/$B$5`. El total va fijo con $ para copiar la fórmula.

En esta planilla, las bebidas vendieron 120.000 de un total de 500.000: el 24 %.

| | A | B | C |
|---|---|---|---|
| 1 | Rubro | Ventas | Parte |
| 2 | Bebidas | 120000 | `=B2/$B$5` |
| 3 | Almacén | 300000 | `=B3/$B$5` |
| 4 | Limpieza | 80000 | `=B4/$B$5` |
| 5 | Total | `=SUMA(B2:B4)` |  |

Formato: columna C, %.

*Ejercicio, escribir una fórmula*

**5. Escribí en C2 qué porcentaje del total de votos sacó cada lista, y copiala hasta C4.**

| | A | B | C |
|---|---|---|---|
| 1 | Lista | Votos | Porcentaje |
| 2 | Lista A | 420 |  |
| 3 | Lista B | 330 |  |
| 4 | Lista C | 250 |  |
| 5 | Total | `=SUMA(B2:B4)` |  |

Formato: columna C, %.

La fórmula va en C2 y se copia hasta C4. Una solución: `=B2/$B$5`

También valen: `=B2/B$5`, `=B2/SUMA($B$2:$B$4)`

No pasan: `=B2/B5`, `=B2/1000`

Explicación: Cada lista dividida por el total fijo: la A sacó el 42 %, la B el 33 % y la C el 25 %.

Pista: Los votos de la lista dividido el total de B5, fijado con $.

*Ejercicio, elegir*

**6. Con formato de porcentaje, ¿qué muestra `=30/120`?**

- **[correcta]** 25 %
- 30 %
- 4 %
- 0,25 %

Explicación: 30 dividido 120 da 0,25, y con formato de porcentaje se ve 25 %.

Pista: 30 es la cuarta parte de 120.

#### Tarjeta: La variación entre dos valores

Para saber cuánto cambió algo en porcentaje, restá el valor viejo al nuevo y dividí por el viejo: `=(B2-A2)/A2`. Los paréntesis hacen que la resta vaya primero.

En esta planilla, pasar de 80.000 a 92.000 es un aumento del 15 %. Si el resultado da negativo, el valor bajó.

| | A | B | C |
|---|---|---|---|
| 1 | Antes | Ahora | Variación |
| 2 | 80000 | 92000 | `=(B2-A2)/A2` |

Formato: columna C, %.

*Ejercicio, escribir una fórmula*

**7. Escribí en D2 cuánto aumentó el alquiler, en porcentaje: lo nuevo menos lo viejo, dividido lo viejo.**

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Concepto | Antes | Ahora | Aumento |
| 2 | Alquiler | 250000 | 300000 |  |

Formato: columna D, %.

La fórmula va en D2. Una solución: `=(C2-B2)/B2`

También valen: `=C2/B2-1`

No pasan: `=C2-B2`, `=(C2-B2)/C2`, `=C2-B2/B2`

Explicación: La diferencia es 50.000, y 50.000 dividido 250.000 da 20 %.

Pista: Poné la resta entre paréntesis y dividí por el valor de antes.

*Ejercicio, ordenar*

**8. Ordená los pasos para calcular cuánto aumentó un precio, en porcentaje.**

Orden correcto:

1. Restá el precio viejo al precio nuevo.
2. Dividí esa diferencia por el precio viejo.
3. Dale formato de porcentaje al resultado.

Explicación: Primero la diferencia, después la división por el valor de partida y al final el formato.

Pista: Empezá por la diferencia.

#### Ejercicios alternativos

*Alternativo, escribir una fórmula*

**1. Escribí en C2 el precio con el aumento de B2 aplicado.**

| | A | B | C |
|---|---|---|---|
| 1 | Precio | Aumento | Precio nuevo |
| 2 | 12000 | 0,15 |  |

Formato: columna B, %.

La fórmula va en C2. Una solución: `=A2*(1+B2)`

También valen: `=A2+A2*B2`

No pasan: `=A2*B2`, `=A2+B2`

Explicación: Con un 15 % más, se paga el 115 %: `=A2*(1+B2)` da 13.800.

Pista: Multiplicá el precio por 1 más el aumento.

*Alternativo, escribir una fórmula*

**2. Escribí en D2 cuánto cambió el precio de la nafta de enero a febrero, en porcentaje, y copiala hasta D3.**

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Producto | Enero | Febrero | Variación |
| 2 | Nafta | 1200 | 1290 |  |
| 3 | Gasoil | 1100 | 1155 |  |

Formato: columna D, %.

La fórmula va en D2 y se copia hasta D3. Una solución: `=(C2-B2)/B2`

También valen: `=C2/B2-1`

No pasan: `=(C2-B2)/C2`

Explicación: La nafta subió 90 sobre 1.200, el 7,5 %, y el gasoil 55 sobre 1.100, el 5 %.

Pista: Lo nuevo menos lo viejo, entre paréntesis, dividido lo viejo.

*Alternativo, hacer la cuenta*

**3. ¿Cuánto es el 12 % de 45.000?**

Respuesta: **5400**

Explicación: 45.000 por 0,12 da 5.400.

Pista: Multiplicá por 0,12.

*Alternativo, verdadero o falso*

**4. Si un precio baja 20 % y después sube 20 %, vuelve a ser el mismo.**

Respuesta: **Falso**

Explicación: Con 100: baja a 80, y el 20 % de 80 es 16, así que sube a 96.

Pista: Probá con un precio de 100.

*Alternativo, elegir*

**5. Un producto costaba 40.000 y ahora cuesta 50.000. ¿Cuánto aumentó, en porcentaje?**

- **[correcta]** 25 %
- 20 %
- 10 %
- 50 %

Explicación: La diferencia es 10.000, y 10.000 dividido 40.000 da 25 %. Se divide por el precio viejo.

Pista: Dividí la diferencia por el precio de antes.

*Alternativo, unir con flechas*

**6. Si A2 es un precio y B2 un porcentaje, uní cada cuenta con lo que calcula.**

- `Multiplicar el precio por el porcentaje` con La parte que representa ese porcentaje
- `Multiplicar el precio por 1 más el porcentaje` con El precio con el aumento
- `Multiplicar el precio por 1 menos el porcentaje` con El precio con el descuento

Explicación: El porcentaje solo da la parte; sumado a 1 da el aumento y restado de 1, el descuento.

Pista: Empezá por la que no tiene 1.

*Alternativo, elegir*

**7. Mirá la planilla. ¿Qué muestra C3, la parte de la comida en el total?**

| | A | B | C |
|---|---|---|---|
| 1 | Gasto | Monto | Parte |
| 2 | Alquiler | 240000 | `=B2/$B$5` |
| 3 | Comida | 120000 | `=B3/$B$5` |
| 4 | Otros | 40000 | `=B4/$B$5` |
| 5 | Total | `=SUMA(B2:B4)` |  |

Formato: columna C, %. La celda C3 se ve con un ? hasta responder.

- **[correcta]** 30 %
- 50 %
- 10 %
- 3 %

Explicación: 120.000 dividido el total de 400.000 da 0,3, que con formato de porcentaje es 30 %.

Pista: Dividí la comida por el total.

*Alternativo, elegir*

**8. Querés el precio con un 21 % de IVA, y el precio está en A2. ¿Qué fórmula usás?**

- **[correcta]** `=A2*1,21`
- `=A2*21`
- `=A2+21%`
- `=A2*0,21`

Explicación: Con el IVA se paga el precio más el 21 %, o sea el 121 %: por 1,21. Por 0,21 daría solo el impuesto.

Pista: Es un aumento del 21 %.

### ex1-12 · Proyecto: tu presupuesto del mes

Armás un presupuesto completo: ingresos, gastos, totales, saldo, qué parte de la plata se va en cada cosa y cómo comparar con lo que gastaste de verdad.

#### Tarjeta: Ingresos y gastos

Un presupuesto es una planilla con la plata que entra y la que sale en un mes. Empezá simple: una columna para el concepto y otra para el monto.

Arriba van los **ingresos**, como el sueldo o un trabajo extra, y abajo los **gastos**, uno por fila. Dejá una fila vacía y, debajo, los totales.

Con fórmulas en los totales, cambiás un gasto y todo se recalcula solo.

| | A | B |
|---|---|---|
| 1 | Concepto | Monto |
| 2 | Sueldo | 850000 |
| 3 | Extra | 150000 |
| 4 | Alquiler | 300000 |
| 5 | Servicios | 60000 |
| 6 | Comida | 280000 |
| 7 | Transporte | 60000 |
| 8 | Salidas | 100000 |

*Ejercicio, escribir una fórmula*

**1. Escribí en B10 el total de ingresos: el sueldo más el extra.**

| | A | B |
|---|---|---|
| 1 | Concepto | Monto |
| 2 | Sueldo | 850000 |
| 3 | Extra | 150000 |
| 4 | Alquiler | 300000 |
| 5 | Servicios | 60000 |
| 6 | Comida | 280000 |
| 7 | Transporte | 60000 |
| 8 | Salidas | 100000 |
| 9 |  |  |
| 10 | Ingresos |  |

La fórmula va en B10. Una solución: `=SUMA(B2:B3)`

También valen: `=B2+B3`

No pasan: `=SUMA(B2:B8)`, `=1000000`

Explicación: `=SUMA(B2:B3)` suma los dos ingresos: 1.000.000.

Pista: Los ingresos están en B2 y B3.

*Ejercicio, escribir una fórmula*

**2. Escribí en B11 el total de gastos: desde el alquiler hasta las salidas.**

| | A | B |
|---|---|---|
| 1 | Concepto | Monto |
| 2 | Sueldo | 850000 |
| 3 | Extra | 150000 |
| 4 | Alquiler | 300000 |
| 5 | Servicios | 60000 |
| 6 | Comida | 280000 |
| 7 | Transporte | 60000 |
| 8 | Salidas | 100000 |
| 9 |  |  |
| 10 | Ingresos | `=SUMA(B2:B3)` |
| 11 | Gastos |  |

La fórmula va en B11. Una solución: `=SUMA(B4:B8)`

No pasan: `=SUMA(B2:B8)`, `=SUMA(B4:B7)`, `=800000`

Explicación: `=SUMA(B4:B8)` suma los cinco gastos: 800.000.

Pista: Los gastos van de la fila 4 a la 8.

#### Tarjeta: Totales y saldo

El **saldo** es lo que queda: los ingresos menos los gastos. En esta planilla, B12 tiene `=B10-B11` y da 200.000.

Si el saldo da positivo, esa plata se puede ahorrar. Si da negativo, el plan gasta más de lo que entra, y hay que ajustar algún gasto antes de que empiece el mes.

| | A | B |
|---|---|---|
| 1 | Concepto | Monto |
| 2 | Sueldo | 850000 |
| 3 | Extra | 150000 |
| 4 | Alquiler | 300000 |
| 5 | Servicios | 60000 |
| 6 | Comida | 280000 |
| 7 | Transporte | 60000 |
| 8 | Salidas | 100000 |
| 9 |  |  |
| 10 | Ingresos | `=SUMA(B2:B3)` |
| 11 | Gastos | `=SUMA(B4:B8)` |
| 12 | Saldo | `=B10-B11` |

*Ejercicio, escribir una fórmula*

**3. Escribí en B12 el saldo del mes: los ingresos menos los gastos.**

| | A | B |
|---|---|---|
| 1 | Concepto | Monto |
| 2 | Sueldo | 850000 |
| 3 | Extra | 150000 |
| 4 | Alquiler | 300000 |
| 5 | Servicios | 60000 |
| 6 | Comida | 280000 |
| 7 | Transporte | 60000 |
| 8 | Salidas | 100000 |
| 9 |  |  |
| 10 | Ingresos | `=SUMA(B2:B3)` |
| 11 | Gastos | `=SUMA(B4:B8)` |
| 12 | Saldo |  |

La fórmula va en B12. Una solución: `=B10-B11`

También valen: `=SUMA(B2:B3)-SUMA(B4:B8)`

No pasan: `=B11-B10`, `=200000`

Explicación: `=B10-B11` usa los dos totales: 1.000.000 menos 800.000 da 200.000.

Pista: Restale el total de gastos al total de ingresos.

*Ejercicio, elegir*

**4. Si el saldo del presupuesto da negativo, ¿qué quiere decir?**

- **[correcta]** Que los gastos planeados superan a los ingresos.
- Que la fórmula está mal.
- Que ahorraste.
- Que falta cargar el sueldo.

Explicación: Un saldo negativo es un aviso: con ese plan, al mes no le alcanza la plata.

Pista: Saldo es ingresos menos gastos.

#### Tarjeta: Cuánto se va en cada cosa

Para ver el peso de cada gasto, dividilo por los ingresos y dale formato de porcentaje: en C4, `=B4/$B$10`, copiada hasta C8. El alquiler se lleva el 30 % de lo que entra.

Y el saldo dividido por los ingresos muestra qué parte del mes podés ahorrar.

| | A | B | C |
|---|---|---|---|
| 1 | Concepto | Monto | Parte |
| 2 | Sueldo | 850000 |  |
| 3 | Extra | 150000 |  |
| 4 | Alquiler | 300000 | `=B4/$B$10` |
| 5 | Servicios | 60000 | `=B5/$B$10` |
| 6 | Comida | 280000 | `=B6/$B$10` |
| 7 | Transporte | 60000 | `=B7/$B$10` |
| 8 | Salidas | 100000 | `=B8/$B$10` |
| 9 |  |  |  |
| 10 | Ingresos | `=SUMA(B2:B3)` |  |
| 11 | Gastos | `=SUMA(B4:B8)` |  |
| 12 | Saldo | `=B10-B11` |  |

Formato: columna C, %.

*Ejercicio, escribir una fórmula*

**5. Escribí en C4 qué parte de los ingresos se va en el alquiler, y copiala hasta C8 para ver cada gasto.**

| | A | B | C |
|---|---|---|---|
| 1 | Concepto | Monto | Parte |
| 2 | Sueldo | 850000 |  |
| 3 | Extra | 150000 |  |
| 4 | Alquiler | 300000 |  |
| 5 | Servicios | 60000 |  |
| 6 | Comida | 280000 |  |
| 7 | Transporte | 60000 |  |
| 8 | Salidas | 100000 |  |
| 9 |  |  |  |
| 10 | Ingresos | `=SUMA(B2:B3)` |  |
| 11 | Gastos | `=SUMA(B4:B8)` |  |
| 12 | Saldo | `=B10-B11` |  |

Formato: columna C, %.

La fórmula va en C4 y se copia hasta C8. Una solución: `=B4/$B$10`

También valen: `=B4/B$10`

No pasan: `=B4/B10`, `=B4/1000000`

Explicación: Cada gasto dividido por el total de ingresos fijo: el alquiler es el 30 %, la comida el 28 % y las salidas el 10 %.

Pista: El gasto de la fila dividido el total de ingresos de B10, fijado con $.

*Ejercicio, elegir*

**6. Mirá la planilla. C12 divide el saldo por los ingresos. ¿Qué muestra?**

| | A | B | C |
|---|---|---|---|
| 1 | Concepto | Monto |  |
| 2 | Sueldo | 850000 |  |
| 3 | Extra | 150000 |  |
| 4 | Alquiler | 300000 |  |
| 5 | Servicios | 60000 |  |
| 6 | Comida | 280000 |  |
| 7 | Transporte | 60000 |  |
| 8 | Salidas | 100000 |  |
| 9 |  |  |  |
| 10 | Ingresos | `=SUMA(B2:B3)` |  |
| 11 | Gastos | `=SUMA(B4:B8)` |  |
| 12 | Saldo | `=B10-B11` | `=B12/B10` |

Formato: columna C, %. La celda C12 se ve con un ? hasta responder.

- **[correcta]** 20 %
- 80 %
- 25 %
- 2 %

Explicación: 200.000 dividido 1.000.000 da 0,2: se puede ahorrar el 20 % de lo que entra.

Pista: Dividí el saldo por los ingresos.

#### Tarjeta: Comparar con lo real

El presupuesto es un plan. Para que sirva, al final del mes anotá lo que gastaste **de verdad** en otra columna, y calculá la diferencia con lo planeado.

Una diferencia positiva quiere decir que gastaste más de lo planeado; negativa, que gastaste menos. Así ves dónde ajustar el mes siguiente.

> **Tip:** guardá una hoja por mes, con el mismo diseño, para comparar.

*Ejercicio, escribir una fórmula*

**7. Agregaste lo que gastaste de verdad en la columna C. Escribí en D2 la diferencia entre lo real y lo planeado, y copiala hasta D4.**

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Gasto | Planeado | Real | Diferencia |
| 2 | Comida | 280000 | 310000 |  |
| 3 | Transporte | 60000 | 52000 |  |
| 4 | Salidas | 100000 | 135000 |  |

La fórmula va en D2 y se copia hasta D4. Una solución: `=C2-B2`

No pasan: `=B2-C2`, `=310000-280000`

Explicación: Con `=C2-B2`, la comida da 30.000: te pasaste. El transporte da -8.000: gastaste menos de lo planeado.

Pista: Lo real menos lo planeado.

*Ejercicio, elegir*

**8. En la columna Diferencia, que resta lo planeado a lo real, ¿qué indica un número positivo?**

- **[correcta]** Que gastaste más de lo planeado.
- Que gastaste menos de lo planeado.
- Que la fórmula está mal.
- Que ahorraste.

Explicación: Si lo real es más grande que lo planeado, la resta da positiva: te pasaste en ese gasto.

Pista: Lo real menos lo planeado.

#### Ejercicios alternativos

*Alternativo, escribir una fórmula*

**1. Escribí en B6 el total de gastos del mes.**

| | A | B |
|---|---|---|
| 1 | Gasto | Monto |
| 2 | Alquiler | 280000 |
| 3 | Comida | 250000 |
| 4 | Servicios | 55000 |
| 5 | Transporte | 45000 |
| 6 | Total |  |

La fórmula va en B6. Una solución: `=SUMA(B2:B5)`

También valen: `=B2+B3+B4+B5`

No pasan: `=SUMA(B2:B4)`, `=630000`

Explicación: `=SUMA(B2:B5)` suma los cuatro gastos: 630.000.

Pista: Sumá el rango de todos los gastos.

*Alternativo, escribir una fórmula*

**2. Escribí en B4 cuánto podés gastar por día lo que queda del mes: lo que te queda dividido los días que faltan.**

| | A | B |
|---|---|---|
| 1 | Dato | Valor |
| 2 | Te queda | 93000 |
| 3 | Días que faltan | 12 |
| 4 | Por día |  |

La fórmula va en B4. Una solución: `=B2/B3`

No pasan: `=B3/B2`, `=93000/12`

Explicación: `=B2/B3` reparte lo que queda en los días que faltan: 7.750 por día.

Pista: La plata dividida por los días.

*Alternativo, elegir*

**3. ¿Qué conviene hacer en el presupuesto con los gastos que cambian mes a mes, como la comida?**

- **[correcta]** Poner un monto estimado y después compararlo con lo real.
- Dejarlos afuera del presupuesto.
- Anotarlos en la misma celda que el alquiler.
- Escribirlos como texto.

Explicación: Un estimado permite planear, y la comparación con lo real ayuda a estimar mejor el mes siguiente.

Pista: Aunque cambien, hay que tenerlos en cuenta.

*Alternativo, verdadero o falso*

**4. Si los totales del presupuesto son fórmulas, al cambiar un gasto el saldo se actualiza solo.**

Respuesta: **Verdadero**

Explicación: El saldo usa los totales y los totales usan los gastos: cualquier cambio se recalcula en cadena.

Pista: Las fórmulas se recalculan solas.

*Alternativo, escribir una fórmula*

**5. Escribí en C2 qué parte del sueldo se va en cada gasto, y copiala hasta C4.**

| | A | B | C |
|---|---|---|---|
| 1 | Gasto | Monto | Parte del sueldo |
| 2 | Alquiler | 270000 |  |
| 3 | Comida | 216000 |  |
| 4 | Transporte | 54000 |  |
| 5 | Sueldo | 900000 |  |

Formato: columna C, %.

La fórmula va en C2 y se copia hasta C4. Una solución: `=B2/$B$5`

También valen: `=B2/B$5`

No pasan: `=B2/B5`, `=B2/900000`

Explicación: Cada gasto dividido por el sueldo fijo de B5: el alquiler es el 30 %, la comida el 24 % y el transporte el 6 %.

Pista: El gasto dividido el sueldo de B5, con $.

*Alternativo, ordenar*

**6. Ordená los pasos para armar un presupuesto en una planilla.**

Orden correcto:

1. Anotá los ingresos del mes.
2. Anotá los gastos, uno por fila.
3. Sumá los ingresos y los gastos con SUMA.
4. Calculá el saldo: ingresos menos gastos.

Explicación: Primero los datos, después los totales y al final el saldo, que usa los totales.

Pista: El saldo necesita los totales.

*Alternativo, unir con flechas*

**7. Uní cada parte del presupuesto con su fórmula.**

- `Total de ingresos` con =SUMA(B2:B3)
- `Saldo` con =B10-B11
- `Parte del alquiler` con =B4/$B$10

Explicación: Los totales suman, el saldo resta los totales y las partes dividen por los ingresos.

Pista: Empezá por el saldo, que es una resta.

*Alternativo, clasificar*

**8. Clasificá cada gasto: ¿es fijo o variable?**

- El alquiler: **Fijo**
- La comida: **Variable**
- La cuota del gimnasio: **Fijo**
- Las salidas: **Variable**
- La carga de la SUBE: **Variable**

Explicación: Los fijos se repiten con el mismo monto cada mes; los variables dependen de cuánto uses.

Pista: ¿Cambia el monto de un mes a otro?
