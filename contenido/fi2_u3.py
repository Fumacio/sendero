"""Finanzas personales, Intermedio. Unidad 3: Crédito con cuidado.

Los números van como se escriben en la Argentina: $45.000, 12,5 %. Cada cuenta de una tarjeta va en facts,
y cada ejercicio con números lleva calc para que construir.py rehaga la cuenta.
"""
from autor import *

UNIT = 'Crédito con cuidado'

L7 = L('fi2-07', 'Préstamos',
  'Leés la TNA, la TEA y el CFT de un préstamo, calculás cuánto devolvés con la cuota fija y comparás ofertas.',
  ['TNA y TEA', 'El costo financiero total', 'La cuota fija', 'Comparar préstamos'],
  [
  C('TNA y TEA',
    'La **TNA**, la tasa nominal anual, es la tasa que se anuncia. En un préstamo en cuotas mensuales, la tasa de cada mes es la TNA dividida por 12: con una TNA del 60 %, cada mes se paga el 5 %.\n\n'
    'Como los intereses de cada mes se acumulan, lo que crece la deuda en un año es más que la TNA. Eso mide la **TEA**, la tasa efectiva anual: con un 5 % mensual, la TEA es del 79,6 %.\n\n'
    '> **Idea clave:** la TNA hace ver el préstamo más barato de lo que es.',
    facts=[('60 // 12', '5'), ('round((1.05 ** 12 - 1) * 100, 1)', '79.6')]),
  NU('Un préstamo tiene una TNA del 48 %. ¿Qué tasa se paga cada mes?', 4,
     'La tasa mensual es la TNA dividida por 12: 48 % ÷ 12 = 4 %.',
     'Dividí por los 12 meses.', 'TNA y TEA', unit='%', calc='48 / 12'),
  CH('¿Por qué la TEA es más alta que la TNA?',
     ['Porque los intereses de cada mes se suman y generan más intereses.', 'Porque incluye el IVA.', 'Porque el banco la redondea.'], 0,
     'La TEA tiene en cuenta que los intereses se acumulan: es interés compuesto.',
     'Es interés sobre interés.', 'TNA y TEA'),

  C('El costo financiero total',
    'El **costo financiero total**, el **CFT**, suma todo lo que cuesta un préstamo: los intereses, el IVA sobre los intereses, los seguros y las comisiones. Se expresa como un porcentaje anual.\n\n'
    'Los bancos y los comercios tienen que informarlo de forma destacada, junto a la tasa.\n\n'
    'Para comparar préstamos, mirá el **CFT**, no la TNA. Un préstamo con TNA del 50 % y CFT del 75 % es más caro que otro con TNA del 55 % y CFT del 70 %.'),
  CH('Préstamo A: TNA 50 % y CFT 75 %. Préstamo B: TNA 55 % y CFT 70 %. ¿Cuál es más barato?',
     ['El B, porque tiene el CFT más bajo.', 'El A, porque tiene la TNA más baja.', 'Cuestan lo mismo.'], 0,
     'El CFT suma todos los costos. El B tiene una TNA más alta, pero en total cuesta menos.',
     'Mirá el costo total.', 'CFT'),
  CL('Clasificá cada costo: ¿lo muestra la TNA o solo el CFT?', ['La TNA', 'Solo el CFT'],
     [('Los intereses', 0), ('El IVA sobre los intereses', 1), ('Los seguros', 1), ('Las comisiones', 1)],
     'La TNA solo muestra los intereses. El CFT suma, además, el IVA, los seguros y las comisiones.',
     'La TNA es solo una tasa de interés.', 'CFT'),

  C('La cuota fija',
    'La mayoría de los préstamos personales usan el **sistema francés**: pagás la **misma cuota** todos los meses.\n\n'
    'Al principio, casi toda la cuota es interés; al final, casi toda es capital. Por eso, si cancelás antes, te ahorrás sobre todo intereses de las últimas cuotas.\n\n'
    'Para saber cuánto devolvés en total: **cuota × cantidad de cuotas**. Si pedís $1.000.000 y pagás 12 cuotas de $110.000, devolvés $1.320.000: $320.000 de intereses y gastos.',
    facts=[('110000 * 12', '1320000'), ('1320000 - 1000000', '320000')]),
  NU('Pedís $800.000 y pagás 12 cuotas de $95.000. ¿Cuánto devolvés en total?', 1140000,
     '$95.000 × 12 = $1.140.000. De eso, $340.000 son intereses y gastos.',
     'Multiplicá la cuota por las cuotas.', 'Cuota fija', unit='$', calc='95000 * 12'),
  TF('En el sistema francés, la cuota es la misma todos los meses.', True,
     'Es así: la cuota no cambia. Lo que cambia es cuánto de cada cuota es interés y cuánto es capital.',
     'Revisá la tarjeta.', 'Cuota fija'),

  C('Comparar préstamos',
    'Antes de firmar, pedí la simulación por escrito y compará:\n\n'
    '- El **CFT** y el **total a devolver**.\n'
    '- La cantidad de cuotas y si la tasa es **fija** o puede cambiar.\n'
    '- Cuánto cuesta **cancelarlo antes**.\n\n'
    'Y la pregunta clave: ¿la cuota entra en tu presupuesto? Una referencia común es que todas tus cuotas juntas no pasen del **30 %** de tu ingreso. Con un ingreso de $900.000, son $270.000 por mes como máximo.',
    facts=[('900000 * 30 // 100', '270000')]),
  NU('Cobrás $1.000.000 por mes. Si tus cuotas no tienen que pasar del 30 % de tu ingreso, ¿cuál es la cuota máxima?', 300000,
     '$1.000.000 × 30 ÷ 100 = $300.000.',
     'Calculá el 30 %.', 'Comparar préstamos', unit='$', calc='1000000 * 30 / 100'),
  OR('Ordená los pasos antes de pedir un préstamo.',
     ['Calcular qué cuota entra en tu presupuesto.', 'Pedir simulaciones a varios bancos.', 'Comparar el CFT y el total a devolver.', 'Leer el contrato antes de firmar.'],
     'Primero sabés cuánto podés pagar, después buscás ofertas, las comparás y, al final, leés el contrato.',
     'Empezá por tu presupuesto.', 'Comparar préstamos'),
  ],
  [
  NU('Un préstamo tiene una TNA del 36 %. ¿Qué tasa se paga cada mes?', 3,
     '36 % ÷ 12 = 3 % por mes.',
     'Dividí por 12.', 'TNA y TEA', unit='%', calc='36 / 12'),
  MA('Uní cada sigla con lo que es.',
     [['TNA', 'La tasa nominal que se anuncia'], ['TEA', 'Lo que crece la deuda en un año'], ['CFT', 'El costo total, con impuestos y cargos']],
     'La TNA es la tasa del aviso, la TEA suma el efecto de los intereses acumulados y el CFT, todos los costos.',
     'La N es de nominal.', 'TNA y TEA'),
  CH('Un aviso dice “TNA 39 %” en letra grande. ¿Qué otro dato tenés que buscar?',
     ['El CFT.', 'El color del banco.', 'El horario de atención.'], 0,
     'La TNA no muestra todos los costos. El CFT sí, y tiene que estar informado en el aviso.',
     'Es el costo total.', 'CFT'),
  CH('Un préstamo tiene una TNA del 40 % y un CFT del 62 %. ¿Qué explica la diferencia?',
     ['Los intereses que se acumulan, los impuestos y otros cargos.', 'Un error del banco.', 'La inflación del mes.'], 0,
     'El CFT es efectivo, así que suma el efecto de los intereses acumulados, y además el IVA, los seguros y las comisiones.',
     '¿Qué suma el CFT?', 'CFT'),
  CH('En el sistema francés, ¿qué pagás sobre todo en las primeras cuotas?',
     ['Intereses.', 'Capital.', 'El impuesto a las ganancias.'], 0,
     'Al principio casi toda la cuota es interés; al final, casi toda es capital.',
     'Revisá la tarjeta de la cuota fija.', 'Cuota fija'),
  NU('Pedís $1.200.000 y pagás 18 cuotas de $98.000. ¿Cuánto pagás de intereses y gastos?', 564000,
     'Devolvés $98.000 × 18 = $1.764.000. Si le restás lo que pediste, $1.200.000, quedan $564.000.',
     'Calculá el total y restale lo que pediste.', 'Cuota fija', unit='$', calc='98000 * 18 - 1200000'),
  TF('Conviene pedir la simulación del préstamo por escrito antes de firmar.', True,
     'Por escrito podés comparar con calma el CFT, el total a devolver y las condiciones.',
     'Revisá la tarjeta de comparar.', 'Comparar préstamos'),
  NU('Ganás $850.000 y ya pagás una cuota de $100.000. Si tus cuotas no tienen que pasar del 30 % del ingreso, ¿cuánto más podés sumar de cuota?', 155000,
     'El 30 % de $850.000 es $255.000. Si ya pagás $100.000, te quedan $155.000.',
     'Calculá el 30 % y restale lo que ya pagás.', 'Comparar préstamos', unit='$', calc='850000 * 30 / 100 - 100000'),
  ])


L8 = L('fi2-08', 'Tu historial',
  'Entendés qué es la Central de Deudores, leés tu situación, la consultás gratis y sabés cómo mejorarla.',
  ['La Central de Deudores', 'Las situaciones', 'Consultarla gratis', 'Mejorarla'],
  [
  C('La Central de Deudores',
    'El Banco Central arma la **Central de Deudores** con lo que le informan los bancos y otras empresas que dan crédito: cuánto debe cada persona y si paga a tiempo.\n\n'
    'Los bancos la consultan antes de darte un préstamo o una tarjeta. Por eso tu historial pesa: si pagás bien, te prestan más fácil y más barato.\n\n'
    '> **Ojo:** no es una lista negra. También muestra a quienes pagan al día.'),
  CH('¿Quién arma la Central de Deudores?',
     ['El Banco Central, con lo que informan los bancos y otras empresas que dan crédito.', 'Cada persona, con sus propios datos.', 'La policía.'], 0,
     'El Banco Central junta lo que le informan las entidades que dan crédito y lo publica.',
     'Lleva el nombre de un banco.', 'Central de Deudores'),
  TF('En la Central de Deudores solo aparecen las personas que no pagan.', False,
     'También aparecen quienes pagan al día, en situación 1. Por eso no es una lista negra.',
     'Revisá el aviso de la tarjeta.', 'Central de Deudores'),

  C('Las situaciones',
    'Cada deuda tiene una **situación** según los días de atraso:\n\n'
    '- **1, normal**: hasta 31 días.\n'
    '- **2, riesgo bajo**: de 31 a 90 días.\n'
    '- **3, riesgo medio**: de 90 a 180 días.\n'
    '- **4, riesgo alto**: de 180 días a un año.\n'
    '- **5, irrecuperable**: más de un año.\n\n'
    'Hay también una situación 6, para casos especiales. Cuanto más alta la situación, más difícil es conseguir crédito.'),
  MA('Uní cada situación con su atraso.',
     [['Situación 1', 'Hasta 31 días'], ['Situación 2', 'De 31 a 90 días'], ['Situación 3', 'De 90 a 180 días'], ['Situación 5', 'Más de un año']],
     'Cuantos más días de atraso, más alta la situación y más difícil conseguir crédito.',
     'La 1 es la normal.', 'Situaciones'),
  CH('Tenés una cuota con 45 días de atraso. ¿En qué situación quedás?',
     ['Situación 2, riesgo bajo.', 'Situación 1, normal.', 'Situación 5, irrecuperable.'], 0,
     'Pasaste los 31 días de la situación 1, pero no llegás a 90: es la situación 2.',
     '45 está entre 31 y 90.', 'Situaciones'),

  C('Consultarla gratis',
    'Podés ver tu situación gratis en la página del Banco Central, bcra.gob.ar, en la sección de la Central de Deudores. Solo ponés tu **CUIT** o tu **CUIL**.\n\n'
    'Vas a ver cada deuda, quién la informó y su situación en los últimos 24 meses.\n\n'
    'Si encontrás un error, reclamá primero a la **entidad que informó la deuda**: el Banco Central solo publica lo que le mandan, y quien lo informó es quien lo tiene que corregir.'),
  OR('Ordená los pasos para consultar tu situación.',
     ['Entrás a la página del Banco Central.', 'Buscás la Central de Deudores.', 'Escribís tu CUIT o tu CUIL.', 'Revisás cada deuda y su situación.'],
     'Es gratis y no necesitás clave: solo tu CUIT o tu CUIL.',
     'Lo último es revisar.', 'Consultarla'),
  CH('Encontrás en la Central de Deudores una deuda que ya pagaste. ¿A quién le reclamás primero?',
     ['A la entidad que informó la deuda.', 'Al Banco Central, que la puede borrar.', 'A la ARCA.'], 0,
     'El Banco Central solo publica lo que le informan. La entidad que mandó el dato es la que lo tiene que corregir.',
     '¿Quién mandó el dato?', 'Consultarla'),

  C('Mejorarla',
    'Para tener un buen historial:\n\n'
    '- **Pagá a tiempo**, aunque sea el mínimo.\n'
    '- Si te atrasaste, **ponete al día** cuanto antes: tu situación mejora a medida que regularizás.\n'
    '- No pidas una deuda nueva para tapar otra.\n'
    '- Si no podés pagar, **hablá con la entidad** antes de atrasarte: muchas ofrecen planes de pago.\n\n'
    'Los meses de atraso quedan a la vista en el historial por un tiempo. Por eso, cuanto antes te pongas al día, mejor.'),
  NU('Debés 3 cuotas atrasadas de $42.000 cada una, más $9.000 de intereses por el atraso. ¿Cuánto tenés que pagar para ponerte al día?', 135000,
     '3 × $42.000 = $126.000, más $9.000 de intereses: $135.000.',
     'Sumá las cuotas y los intereses.', 'Mejorarla', unit='$', calc='3 * 42000 + 9000'),
  CH('Te atrasaste con una tarjeta. ¿Qué es lo que más ayuda a mejorar tu historial?',
     ['Ponerte al día cuanto antes y pagar a tiempo desde ahora.', 'Pedir otra tarjeta para pagar la primera.', 'Cambiar de banco y no pagar.'], 0,
     'Tu situación mejora cuando regularizás. Tapar una deuda con otra solo agranda el problema.',
     'Cuanto antes, mejor.', 'Mejorarla'),
  ],
  [
  CH('¿Para qué consultan los bancos la Central de Deudores?',
     ['Para ver si pagás tus deudas a tiempo antes de prestarte.', 'Para saber cuánto ganás.', 'Para cobrarte un impuesto.'], 0,
     'Antes de prestarte, quieren saber cómo pagaste tus deudas.',
     'Pensá en lo que quiere saber quien presta.', 'Central de Deudores'),
  CH('Pagás todas tus cuotas a tiempo. ¿Qué muestra la Central de Deudores?',
     ['Que estás en situación 1, normal.', 'Nada: solo muestra a los que deben.', 'Que estás en situación 5.'], 0,
     'Si pagás a tiempo, tus deudas figuran en situación 1. Eso te ayuda a conseguir crédito.',
     'No es una lista negra.', 'Central de Deudores'),
  CH('Una deuda tiene 200 días de atraso. ¿En qué situación está?',
     ['Situación 4, riesgo alto.', 'Situación 2, riesgo bajo.', 'Situación 1, normal.'], 0,
     'De 180 días a un año de atraso es la situación 4.',
     '200 está entre 180 y 365.', 'Situaciones'),
  CH('¿Qué significa que una deuda esté en situación 5?',
     ['Que tiene más de un año de atraso.', 'Que se paga a tiempo.', 'Que tenés 5 tarjetas.'], 0,
     'La situación 5, irrecuperable, es la de las deudas con más de un año de atraso.',
     'Es la peor de la lista.', 'Situaciones'),
  FI('Completá qué necesitás para consultar la Central de Deudores.', ['CUIL'], ['clave', 'PIN'],
     'Con tu CUIT o tu CUIL la consultás gratis en la página del Banco Central, sin claves.',
     'Es tu número de trabajador.', 'Consultarla',
     text='Para consultarla, solo necesitás tu CUIT o tu ___.'),
  TF('Consultar la Central de Deudores del Banco Central es gratis.', True,
     'Es gratis y no necesitás clave: solo tu CUIT o tu CUIL.',
     'Revisá la tarjeta de consultarla.', 'Consultarla'),
  NU('Debés 2 cuotas atrasadas de $60.000 y $7.500 de intereses por el atraso. ¿Cuánto pagás para ponerte al día?', 127500,
     '2 × $60.000 = $120.000, más $7.500: $127.500.',
     'Sumá las cuotas y los intereses.', 'Mejorarla', unit='$', calc='2 * 60000 + 7500'),
  CH('Ves que el mes que viene no vas a poder pagar la cuota. ¿Qué conviene hacer?',
     ['Hablar con la entidad antes de atrasarte, para ver un plan de pago.', 'No pagar y esperar a que llamen.', 'Pedir otro préstamo para pagarla.'], 0,
     'Muchas entidades ofrecen planes de pago si avisás antes. Atrasarte sin hablar empeora tu situación.',
     'Adelantate al problema.', 'Mejorarla'),
  ])


L9 = L('fi2-09', 'Salir de las deudas',
  'Hacés la lista de tus deudas, elegís un método para pagarlas, bola de nieve o avalancha, y sabés cuándo conviene refinanciar.',
  ['Listar las deudas', 'Bola de nieve', 'Avalancha', 'Refinanciar'],
  [
  C('Listar las deudas',
    'El primer paso para salir de las deudas es verlas todas juntas. Anotá de cada una:\n\n'
    '- A quién le debés y **cuánto**.\n'
    '- La **tasa** de interés.\n'
    '- La **cuota** y cuántas cuotas faltan.\n\n'
    'Si debés $250.000 en una tarjeta, $500.000 en un préstamo y $100.000 a un familiar, debés $850.000 en total.\n\n'
    'Mientras pagás, dos reglas: pagá siempre la cuota mínima de todas, para no atrasarte, y no sumes deudas nuevas.',
    facts=[('250000 + 500000 + 100000', '850000')]),
  NU('Debés $180.000 en una tarjeta, $420.000 en un préstamo y $75.000 a un amigo. ¿Cuánto debés en total?', 675000,
     '$180.000 + $420.000 + $75.000 = $675.000.',
     'Sumá las tres deudas.', 'Listar las deudas', unit='$', calc='180000 + 420000 + 75000'),
  CH('¿Qué datos de cada deuda conviene anotar, además del monto?',
     ['La tasa y la cuota.', 'El color de la tarjeta.', 'El nombre del vendedor.'], 0,
     'Con la tasa sabés cuál te cuesta más, y con la cuota, cuánto sale de tu presupuesto cada mes.',
     'Lo que te cuesta cada mes.', 'Listar las deudas'),

  C('Bola de nieve',
    'Con el método **bola de nieve**:\n\n'
    '1. Pagás el mínimo de todas las deudas.\n'
    '2. Toda la plata extra que puedas va a la deuda **más chica**.\n'
    '3. Cuando la cancelás, sumás lo que pagabas por ella a la siguiente más chica.\n\n'
    'Así, lo que destinás a pagar crece como una bola de nieve. La ventaja es que **ves avances rápido**, y eso te ayuda a no abandonar.'),
  CH('Con el método bola de nieve, ¿a qué deuda le ponés la plata extra?',
     ['A la más chica.', 'A la de tasa más alta.', 'A la más nueva.'], 0,
     'La bola de nieve empieza por la deuda más chica, para cancelarla rápido y ganar impulso.',
     'Es la que cancelás más rápido.', 'Bola de nieve'),
  OR('Ordená el método bola de nieve.',
     ['Pagás el mínimo de todas las deudas.', 'Ponés la plata extra en la más chica.', 'Cuando la cancelás, sumás esa plata a la siguiente.', 'Repetís hasta cancelar todas.'],
     'El mínimo de todas va siempre. La plata extra empieza por la más chica y, al cancelarla, pasa a la siguiente.',
     'Lo primero es no atrasarte con ninguna.', 'Bola de nieve'),

  C('Avalancha',
    'Con el método **avalancha** también pagás el mínimo de todas, pero la plata extra va a la deuda con la **tasa más alta**, sin importar el monto.\n\n'
    'Como atacás primero la deuda que más intereses genera, la avalancha suele **ahorrar más intereses** que la bola de nieve.\n\n'
    'Si una tarjeta te cobra un 8 % por mes y un préstamo un 4 %, con la avalancha pagás primero la tarjeta.\n\n'
    '> **Idea clave:** el mejor método es el que vas a sostener. Si necesitás ver avances, la bola de nieve; si querés pagar menos, la avalancha.'),
  CH('Tus deudas: una tarjeta al 8 % mensual, un préstamo al 4 % mensual y un familiar sin interés. Con la avalancha, ¿qué pagás primero?',
     ['La tarjeta, al 8 % mensual.', 'El préstamo, al 4 % mensual.', 'La del familiar, sin interés.'], 0,
     'La avalancha empieza por la deuda con la tasa más alta, que es la que más intereses suma cada mes.',
     'Buscá la tasa más alta.', 'Avalancha'),
  TF('El método avalancha suele ahorrar más intereses que la bola de nieve.', True,
     'Es así: como empieza por la tasa más alta, reduce primero la deuda que más intereses genera.',
     'Revisá la tarjeta.', 'Avalancha'),

  C('Refinanciar',
    '**Refinanciar** es cambiar una o varias deudas por una nueva con otras condiciones: una tasa más baja, más cuotas o una sola cuota en lugar de varias.\n\n'
    'Conviene si el **CFT baja**. Pero ojo: más cuotas con la misma tasa bajan la cuota y suben el total a devolver.\n\n'
    'Si una deuda de $400.000 pasa del 8 % al 5 % mensual, el primer mes pagás $12.000 menos de interés.\n\n'
    '> **Ojo:** si refinanciás para volver a gastar con la tarjeta, la deuda vuelve.',
    facts=[('400000 * (8 - 5) // 100', '12000')]),
  NU('Tenés una deuda de $300.000 al 9 % mensual y te ofrecen pasarla al 6 % mensual. ¿Cuánto interés te ahorrás el primer mes?', 9000,
     'Al 9 % pagás $27.000 y al 6 %, $18.000: te ahorrás $9.000.',
     'Calculá el 3 % de diferencia.', 'Refinanciar', unit='$', calc='300000 * (9 - 6) / 100'),
  CH('Te ofrecen refinanciar tu deuda en más cuotas, con la misma tasa. ¿Qué tenés que mirar?',
     ['El total a devolver: más cuotas pueden sumar más intereses.', 'Solo que la cuota baje.', 'Nada: refinanciar siempre conviene.'], 0,
     'Una cuota más baja alivia el mes, pero con más cuotas y la misma tasa terminás pagando más intereses.',
     'Mirá el total, no solo la cuota.', 'Refinanciar'),
  ],
  [
  CH('Estás saliendo de las deudas. ¿Qué conviene no hacer?',
     ['Sumar deudas nuevas.', 'Pagar las cuotas mínimas.', 'Anotar cada deuda.'], 0,
     'Si sumás deudas mientras pagás las viejas, no salís nunca.',
     'Revisá las dos reglas de la tarjeta.', 'Listar las deudas'),
  NU('Tus cuotas suman $240.000 y cobrás $800.000. ¿Qué porcentaje de tu ingreso se va en cuotas?', 30,
     '$240.000 ÷ $800.000 × 100 = 30 %.',
     'Dividí las cuotas por el ingreso y multiplicá por 100.', 'Listar las deudas', unit='%', calc='240000 / 800000 * 100'),
  CH('¿Qué ventaja tiene el método bola de nieve?',
     ['Ves avances rápido, y eso te motiva.', 'Siempre pagás menos intereses.', 'No hace falta pagar los mínimos.'], 0,
     'Cancelar primero las deudas chicas te da avances rápidos. La que suele ahorrar más intereses es la avalancha.',
     'Pensá en la motivación.', 'Bola de nieve'),
  MA('Uní cada forma de salir de las deudas con lo que hace.',
     [['Bola de nieve', 'La plata extra va a la deuda más chica'], ['Avalancha', 'La plata extra va a la de tasa más alta'], ['Refinanciar', 'Cambia deudas por una con otras condiciones']],
     'Los dos métodos pagan el mínimo de todas y cambian en adónde va la plata extra. Refinanciar cambia las condiciones de la deuda.',
     'La avalancha mira la tasa.', 'Bola de nieve'),
  CH('Tenés una deuda de $50.000 al 3 % mensual y otra de $300.000 al 7 % mensual. Con la avalancha, ¿cuál pagás primero?',
     ['La de $300.000, al 7 %.', 'La de $50.000, al 3 %.', 'Las dos por igual.'], 0,
     'La avalancha mira la tasa, no el monto: va primero la del 7 %.',
     'Mirá la tasa, no el monto.', 'Avalancha'),
  NU('Tenés $500.000 de deuda en una tarjeta al 7 % mensual. ¿Cuánto interés se suma en un mes?', 35000,
     '$500.000 × 7 ÷ 100 = $35.000 por mes. Por eso conviene atacar primero esta deuda.',
     'Calculá el 7 %.', 'Avalancha', unit='$', calc='500000 * 7 / 100'),
  TF('Refinanciar en más cuotas, con la misma tasa, baja el total que devolvés.', False,
     'Baja la cuota, pero con más cuotas y la misma tasa el total sube: pagás intereses por más tiempo.',
     'Fijate en el total, no en la cuota.', 'Refinanciar'),
  CH('¿Cuándo conviene refinanciar una deuda?',
     ['Cuando la nueva deuda tiene un CFT más bajo.', 'Cuando querés volver a usar la tarjeta.', 'Siempre que te lo ofrezcan.'], 0,
     'Refinanciar conviene si baja el costo total. Si es para volver a gastar, la deuda vuelve.',
     'Mirá el costo total.', 'Refinanciar'),
  ])

LESSONS = [L7, L8, L9]
