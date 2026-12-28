"""Finanzas personales, Principiante. Unidad 2: El presupuesto."""
from autor import *

UNIT = 'El presupuesto'

L4 = L('fi1-04', 'Armar un presupuesto',
  'Armás un presupuesto mensual en cuatro pasos: ingresos, gastos fijos, ahorro y gastos variables.',
  ['Qué es un presupuesto', 'Los cuatro pasos', 'El ahorro también se presupuesta', 'Cuando el presupuesto no cierra'],
  [
  C('Qué es un presupuesto',
    'Un **presupuesto** es un plan de cómo vas a usar tu plata en el mes, hecho antes de gastarla. No es un registro de lo que ya pasó: es una decisión por adelantado.\n\n'
    'Sirve para llegar a fin de mes, para no depender de la tarjeta y para tener lugar para lo que te importa, como un viaje o un ahorro.\n\n'
    'Alcanza con una hoja, una planilla o una app: lo importante es hacerlo y revisarlo.'),
  TF('Un presupuesto se arma después de gastar, para ver qué pasó.', False,
     'El presupuesto se arma antes: es un plan. Lo que anotás después es el registro, que sirve para compararlo con el plan.',
     '¿Es un plan o un registro?', 'Presupuesto'),
  CH('¿Para qué sirve un presupuesto?',
     ['Para decidir antes cómo vas a usar tu plata en el mes.', 'Para saber cuánto vas a ganar el año que viene.', 'Para pedir un préstamo.', 'Para pagar menos impuestos.'], 0,
     'Un presupuesto es una decisión por adelantado: a qué va cada parte de tu plata antes de gastarla.',
     'Pensá en la palabra “plan”.', 'Presupuesto'),

  C('Los cuatro pasos',
    'Para armar tu presupuesto:\n\n'
    '1. Anotá tus **ingresos** del mes.\n'
    '2. Restá los **gastos fijos**: alquiler, servicios, cuotas.\n'
    '3. Separá el **ahorro** que querés hacer.\n'
    '4. Lo que queda es para los **gastos variables**: comida, transporte, salidas.\n\n'
    'Fijate que el ahorro va antes que los gastos variables: si lo dejás para el final, casi nunca sobra.'),
  OR('Ordená los pasos para armar un presupuesto.',
     ['Anotar los ingresos del mes.', 'Restar los gastos fijos.', 'Separar el ahorro.', 'Repartir lo que queda en gastos variables.'],
     'Se parte de lo que entra, se restan los compromisos fijos, se aparta el ahorro y el resto se reparte en los gastos variables.',
     'El ahorro va antes que los gastos variables.', 'Los cuatro pasos'),
  CH('Ingresos: $900.000. Gastos fijos: $420.000. Ahorro: $90.000. ¿Cuánto queda para gastos variables?',
     ['$390.000', '$480.000', '$810.000', '$510.000'], 0,
     'A los ingresos les restás los fijos y el ahorro: $900.000 − $420.000 − $90.000 = $390.000.',
     'Restá los gastos fijos y también el ahorro.', 'Los cuatro pasos', calc='900000 - 420000 - 90000'),

  C('El ahorro también se presupuesta',
    'En el presupuesto, el ahorro es una línea más, como el alquiler: se decide un monto o un porcentaje, y se aparta apenas cobrás.\n\n'
    'Para calcular un porcentaje, multiplicás el ingreso por el porcentaje y dividís por 100. Por ejemplo, el 10 % de $900.000 es $90.000.\n\n'
    'Si al principio solo podés ahorrar el 5 %, empezá por ahí: lo importante es el hábito.',
    facts=[('900000 * 10 // 100', '90000')]),
  FI('Completá: querés ahorrar el 10 % de un ingreso de $750.000.', ['$75.000'], ['$7.500', '$750'],
     'El 10 % es multiplicar por 10 y dividir por 100: $750.000 × 10 ÷ 100 = $75.000.',
     'El 10 % es la décima parte.', 'Ahorro en el presupuesto',
     text='Ahorro del mes: ___', calc='750000 * 10 / 100'),
  NU('¿Cuánto es el 5 % de $800.000?', 40000,
     'Multiplicás el ingreso por el porcentaje y dividís por 100: $800.000 × 5 ÷ 100 = $40.000.',
     'Multiplicá por 5 y dividí por 100.', 'Ahorro en el presupuesto', unit='$', calc='800000 * 5 / 100'),

  C('Cuando el presupuesto no cierra',
    'Si después de restar los gastos fijos y el ahorro no alcanza para los variables, el presupuesto **no cierra**. Hay tres caminos, y se pueden combinar:\n\n'
    '- **Bajar gastos variables**: menos salidas, delivery o compras chicas.\n'
    '- **Revisar gastos fijos**: un plan de celular más barato, una suscripción menos.\n'
    '- **Sumar ingresos**: horas extra, un trabajo independiente, vender algo que no usás.\n\n'
    'Lo que no conviene es cubrir la diferencia todos los meses con la tarjeta.'),
  CH('Tu presupuesto no cierra. ¿Qué es lo que menos conviene hacer?',
     ['Cubrir la diferencia todos los meses con la tarjeta.', 'Bajar algunos gastos variables.', 'Cambiar a un plan de celular más barato.', 'Vender algo que no usás.'], 0,
     'Cubrir la diferencia con la tarjeta todos los meses no la resuelve: la convierte en una deuda que crece.',
     'Tres de las opciones son caminos de la tarjeta.', 'Cuando no cierra'),
  CL('Tu presupuesto no cierra. Clasificá cada idea: ¿conviene o no conviene?', ['Conviene', 'No conviene'],
     [('Pedir menos delivery', 0), ('Pasarte a un plan de celular más barato', 0), ('Vender algo que no usás', 0),
      ('Cubrir la diferencia todos los meses con la tarjeta', 1), ('Sacar un préstamo cada mes para llegar', 1)],
     'Bajar gastos y sumar ingresos son caminos que conviene combinar. Tapar la diferencia con deuda todos los meses la hace crecer.',
     '¿Cuáles agregan una deuda?', 'Cuando no cierra'),
  ],
  [
  CH('¿Por qué conviene separar el ahorro antes que los gastos variables?',
     ['Porque si lo dejás para el final, casi nunca sobra.', 'Porque el banco lo pide.', 'Porque los gastos variables no se pueden planear.'], 0,
     'El ahorro va antes que los variables porque, si esperás a ver qué sobra, casi siempre se gasta todo.',
     'Pensá qué pasa con lo que queda para el final.', 'Los cuatro pasos'),
  CH('¿Cuánto es el 10 % de $650.000?',
     ['$65.000', '$6.500', '$650.000', '$10.000'], 0,
     '$650.000 × 10 ÷ 100 = $65.000. El 10 % es la décima parte.',
     'Dividí por 10.', 'Ahorro en el presupuesto', calc='650000 * 10 / 100'),
  FI('Completá lo que queda para gastos variables.', ['$400.000'], ['$500.000', '$600.000'],
     '$1.000.000 − $500.000 − $100.000 = $400.000.',
     'Restá las dos cosas.', 'Los cuatro pasos',
     text='Ingresos $1.000.000 − fijos $500.000 − ahorro $100.000 = ___', calc='1000000 - 500000 - 100000'),
  MA('Uní cada camino con un ejemplo, para cuando el presupuesto no cierra.',
     [['Bajar gastos variables', 'Pedir menos delivery'], ['Revisar gastos fijos', 'Cambiar a un plan de celular más barato'], ['Sumar ingresos', 'Vender algo que no usás']],
     'El delivery es un gasto variable, el plan de celular es fijo y vender algo suma un ingreso.',
     'Empezá por el que suma plata.', 'Cuando no cierra'),
  TF('Un presupuesto solo sirve si ganás mucho dinero.', False,
     'Con poco ingreso sirve todavía más: cada peso tiene que estar bien ubicado.',
     '¿Cuándo es más importante ordenar la plata?', 'Presupuesto'),
  CH('Ganás $600.000, tus gastos fijos son $350.000 y querés ahorrar $60.000. ¿Cuánto queda para los variables?',
     ['$190.000', '$250.000', '$540.000', '$410.000'], 0,
     '$600.000 − $350.000 − $60.000 = $190.000.',
     'Restá los fijos y el ahorro.', 'Los cuatro pasos', calc='600000 - 350000 - 60000'),
  NU('Querés ahorrar el 15 % de un ingreso de $600.000. ¿Cuánto apartás por mes?', 90000,
     '$600.000 × 15 ÷ 100 = $90.000.',
     'Multiplicá por 15 y dividí por 100.', 'Ahorro en el presupuesto', unit='$', calc='600000 * 15 / 100'),
  FI('Completá el porcentaje: ahorrás $45.000 de un ingreso de $900.000.', ['5 %'], ['45 %', '9 %'],
     'Dividís el ahorro por el ingreso y multiplicás por 100: $45.000 ÷ $900.000 × 100 = 5 %.',
     'Dividí el ahorro por el ingreso.', 'Ahorro en el presupuesto',
     text='Estás ahorrando el ___ de tu ingreso.', calc='45000 / 900000 * 100'),
  ])


L5 = L('fi1-05', 'La regla 50/30/20',
  'Usás una guía simple para repartir tus ingresos: la mitad para necesidades, un 30 % para deseos y un 20 % para ahorro.',
  ['Qué dice la regla 50/30/20', 'Calcular cada parte', 'Adaptarla a tu realidad', 'En qué parte va cada gasto'],
  [
  C('La regla 50/30/20',
    'La **regla 50/30/20** es una guía para repartir tu ingreso:\n\n'
    '- **50 %** para **necesidades**: vivienda, comida, servicios, transporte.\n'
    '- **30 %** para **deseos**: salidas, ropa, viajes, suscripciones.\n'
    '- **20 %** para **ahorro** o para terminar de pagar deudas.\n\n'
    'No es una ley: es un punto de partida para ver si tu plata está equilibrada.'),
  CH('Según la regla 50/30/20, ¿qué porcentaje va para necesidades?',
     ['50 %', '30 %', '20 %', '100 %'], 0,
     'La mitad del ingreso, el 50 %, va para necesidades. El 30 % es para deseos y el 20 %, para ahorro.',
     'Es la parte más grande.', 'Regla 50/30/20'),
  CL('Clasificá cada gasto según la regla 50/30/20.', ['Necesidades', 'Deseos', 'Ahorro'],
     [('La luz y el gas', 0), ('El colectivo para ir a trabajar', 0), ('Un viaje de fin de semana', 1),
      ('Una campera de marca', 1), ('Lo que guardás cada mes en una cuenta de ahorro', 2)],
     'Los servicios y el viaje al trabajo son necesidades; el viaje de fin de semana y la ropa de marca, deseos; lo que guardás es ahorro.',
     '¿Sin cuáles no podrías vivir o trabajar bien?', 'Regla 50/30/20'),

  C('Calcular cada parte',
    'Con un ingreso de $1.000.000, la regla queda así:\n\n'
    '- Necesidades: 50 % = $500.000.\n'
    '- Deseos: 30 % = $300.000.\n'
    '- Ahorro: 20 % = $200.000.\n\n'
    'Para calcular cada parte, multiplicás el ingreso por el porcentaje y dividís por 100. Las tres partes siempre suman el ingreso completo.',
    facts=[('1000000 * 50 // 100', '500000'), ('1000000 * 30 // 100', '300000'), ('1000000 * 20 // 100', '200000')]),
  NU('Tu ingreso es de $800.000. Según la regla 50/30/20, ¿cuánto va para ahorro?', 160000,
     'El ahorro es el 20 %: $800.000 × 20 ÷ 100 = $160.000.',
     'El ahorro es la parte del 20 %.', 'Calcular cada parte', unit='$', calc='800000 * 20 / 100'),
  MA('Uní cada parte con su monto, para un ingreso de $600.000.',
     [['Necesidades (50 %)', '$300.000'], ['Deseos (30 %)', '$180.000'], ['Ahorro (20 %)', '$120.000']],
     'Cada parte es el ingreso por su porcentaje, dividido por 100. Las tres suman $600.000.',
     'La mitad de $600.000 es fácil: empezá por ahí.', 'Calcular cada parte',
     calc=['600000 * 50 / 100', '600000 * 30 / 100', '600000 * 20 / 100']),

  C('Adaptarla a tu realidad',
    'Si tus necesidades ya ocupan más del 50 %, por ejemplo porque el alquiler es caro, no te frustres: ajustá las otras partes. Un 60/25/15 o un 70/20/10 también son un plan.\n\n'
    'Lo importante es que el ahorro no quede en cero y que sepas a dónde va cada parte.\n\n'
    'Con el tiempo, si tus ingresos suben, intentá acercarte de a poco al 50/30/20.'),
  CH('Tus necesidades ya ocupan el 60 % de tu ingreso. ¿Qué conviene hacer?',
     ['Ajustar las otras partes, por ejemplo a un 60/25/15.', 'Dejar de hacer el presupuesto.', 'Dejar el ahorro en cero hasta que cobres más.'], 0,
     'La regla es un punto de partida: si las necesidades pesan más, ajustás las otras partes sin dejar el ahorro en cero.',
     'Revisá la tarjeta de adaptar la regla.', 'Adaptar la regla'),
  CH('Con un ingreso de $900.000 usás un 60/25/15. ¿Cuánto ahorrás por mes?',
     ['$135.000', '$225.000', '$540.000', '$150.000'], 0,
     'En un 60/25/15, el ahorro es el último número, el 15 %: $900.000 × 15 ÷ 100 = $135.000.',
     'El ahorro es el último número.', 'Adaptar la regla', calc='900000 * 15 / 100'),

  C('¿En qué parte va cada gasto?',
    'Algunos gastos son fáciles de ubicar: el alquiler va en necesidades y una salida al cine, en deseos.\n\n'
    'Otros dependen de cómo los uses. El colectivo para ir a trabajar es una necesidad; un taxi para volver de una salida, un deseo. El supermercado es una necesidad, pero los gustos que sumás al carrito son deseos.\n\n'
    'Si tenés deudas, la cuota obligatoria de cada mes va en necesidades, y lo que pagás de más para terminarlas antes va en el 20 %, junto con el ahorro.'),
  CH('¿En qué parte de la regla va una salida al cine?',
     ['Deseos.', 'Necesidades.', 'Ahorro.', 'En ninguna.'], 0,
     'Una salida al cine es algo lindo, pero podrías vivir sin ella: es un deseo.',
     '¿Podrías vivir sin eso?', 'Cada gasto en su parte'),
  TF('Lo que pagás de más para terminar antes una deuda va en el 20 %, junto con el ahorro.', True,
     'La cuota obligatoria va en necesidades; lo que adelantás para cancelarla antes mejora tus finanzas, como el ahorro.',
     'Revisá el final de la tarjeta.', 'Cada gasto en su parte'),
  ],
  [
  CH('Con un ingreso de $700.000, ¿cuánto va para necesidades según la regla 50/30/20?',
     ['$350.000', '$210.000', '$140.000', '$500.000'], 0,
     'Necesidades es el 50 %, la mitad: $350.000.',
     'Es la mitad del ingreso.', 'Calcular cada parte', calc='700000 * 50 / 100'),
  NU('Con un ingreso de $500.000, ¿cuánto va para deseos según la regla 50/30/20?', 150000,
     'Los deseos son el 30 %: $500.000 × 30 ÷ 100 = $150.000.',
     'Los deseos son la parte del 30 %.', 'Calcular cada parte', unit='$', calc='500000 * 30 / 100'),
  FI('Completá el ahorro según la regla 50/30/20, con un ingreso de $1.200.000.', ['$240.000'], ['$360.000', '$600.000'],
     'El ahorro es el 20 %: $1.200.000 × 20 ÷ 100 = $240.000. $360.000 serían los deseos y $600.000, las necesidades.',
     'El ahorro es el 20 %.', 'Calcular cada parte',
     text='Ahorro: 20 % = ___', calc='1200000 * 20 / 100'),
  CH('¿En qué parte de la regla va el alquiler?',
     ['Necesidades.', 'Deseos.', 'Ahorro.', 'Depende del mes.'], 0,
     'La vivienda es una necesidad básica: el alquiler va en el 50 %.',
     '¿Podrías vivir sin vivienda?', 'Cada gasto en su parte'),
  MA('Uní cada gasto con la parte de la regla donde va.',
     [['El alquiler', 'Necesidades'], ['Una suscripción de series', 'Deseos'], ['Lo que apartás cada mes en una cuenta de ahorro', 'Ahorro']],
     'El alquiler es una necesidad, las series son un deseo y lo que apartás es el 20 % de ahorro.',
     'Empezá por el que no es un gasto, sino plata guardada.', 'Cada gasto en su parte'),
  TF('La regla 50/30/20 es una ley que hay que cumplir exacta.', False,
     'Es una guía: un punto de partida que podés adaptar, como un 60/25/15.',
     'Revisá la primera tarjeta.', 'Regla 50/30/20'),
  CH('Con un 70/20/10 y un ingreso de $800.000, ¿cuánto va para deseos?',
     ['$160.000', '$80.000', '$560.000', '$240.000'], 0,
     'En un 70/20/10 el orden sigue siendo necesidades, deseos y ahorro: los deseos son el 20 %, $160.000.',
     'El número del medio es para deseos.', 'Adaptar la regla', calc='800000 * 20 / 100'),
  OR('Ordená las partes de la regla 50/30/20 de la más grande a la más chica.',
     ['Necesidades', 'Deseos', 'Ahorro'],
     'Necesidades es el 50 %, deseos el 30 % y ahorro el 20 %.',
     'La más grande es la mitad del ingreso.', 'Regla 50/30/20'),
  ])


L6 = L('fi1-06', 'Registrar y ajustar',
  'Anotás tus gastos por categoría, comparás lo que planeaste con lo que pasó y ajustás el presupuesto del mes siguiente.',
  ['Cómo registrar los gastos', 'Categorías', 'Comparar lo planeado con lo real', 'Ajustar sin culpa'],
  [
  C('Registrar los gastos',
    'Un presupuesto funciona si después mirás qué pasó de verdad. Para eso tenés que **registrar** tus gastos: anotar cada uno, con el monto y en qué fue.\n\n'
    'Podés hacerlo en una libreta, en una planilla o en una app. Muchos bancos y billeteras virtuales ya muestran los movimientos ordenados, pero el efectivo hay que anotarlo a mano.\n\n'
    'El mejor método es el que vas a sostener: si anotar todo el día te cansa, hacelo una vez por día, a la noche.'),
  CH('¿Qué gastos hay que anotar a mano, porque no aparecen en el banco ni en la billetera virtual?',
     ['Los que pagás en efectivo.', 'Los que pagás con débito.', 'Los que pagás con la tarjeta de crédito.'], 0,
     'El banco y la billetera muestran los pagos con débito, crédito o QR. El efectivo no deja rastro: hay que anotarlo.',
     '¿Qué pago no pasa por ninguna cuenta?', 'Registrar'),
  CH('¿Cuál es el mejor método para registrar tus gastos?',
     ['El que vas a sostener en el tiempo.', 'Siempre una app paga.', 'Solo los resúmenes de la tarjeta.', 'Anotar solo los gastos grandes.'], 0,
     'No importa tanto la herramienta como la constancia. Un método simple que usás todos los días es mejor que uno perfecto que abandonás.',
     'Revisá el final de la tarjeta.', 'Registrar'),

  C('Categorías',
    'Para entender en qué se va la plata, agrupá los gastos en **categorías**: vivienda, comida, transporte, salud, salidas, ropa, suscripciones.\n\n'
    'No hace falta tener veinte: con seis a diez alcanza. Si una categoría como “varios” crece mes a mes, probablemente esconda gastos hormiga.\n\n'
    'Al final del mes, sumá cada categoría y mirá cuál se llevó la parte más grande.'),
  CH('Este mes gastaste en comida $80.000, $65.000 y $55.000. ¿Cuánto sumó la categoría?',
     ['$200.000', '$145.000', '$120.000', '$180.000'], 0,
     '$80.000 + $65.000 + $55.000 = $200.000.',
     'Sumá los tres gastos.', 'Categorías', calc='80000 + 65000 + 55000'),
  CL('Clasificá cada gasto en su categoría.', ['Comida', 'Transporte', 'Salidas'],
     [('El supermercado', 0), ('La verdulería', 0), ('La carga de la tarjeta del colectivo', 1),
      ('La nafta', 1), ('Una entrada al cine', 2), ('Una cena con amigos', 2)],
     'Agrupar los gastos en categorías muestra en qué se va la plata. Si una categoría como “varios” crece, puede esconder gastos hormiga.',
     '¿Para qué sirve cada gasto?', 'Categorías'),

  C('Planeado contra real',
    'Al final del mes, compará lo que **planeaste** con lo que **gastaste de verdad** en cada categoría. La diferencia es el **desvío**:\n\n'
    '**desvío = gasto real − gasto planeado**\n\n'
    'Si en salidas planeaste $60.000 y gastaste $84.000, te desviaste $24.000, un 40 % más de lo previsto.\n\n'
    'El desvío no es un reto: es información para el mes siguiente.',
    facts=[('84000 - 60000', '24000'), ('(84000 - 60000) * 100 // 60000', '40')]),
  FI('Completá el desvío de la categoría transporte.', ['$12.000'], ['$112.000', '$62.000'],
     'Desvío = real − planeado: $62.000 − $50.000 = $12.000.',
     'Restá lo planeado a lo real.', 'Desvío',
     text='Planeado: $50.000. Real: $62.000. Desvío: ___', calc='62000 - 50000'),
  NU('En supermercado planeaste $200.000 y gastaste $230.000. ¿En qué porcentaje te pasaste?', 15,
     'El desvío es $230.000 − $200.000 = $30.000, y $30.000 sobre $200.000 es el 15 %.',
     'Dividí el desvío por lo planeado y multiplicá por 100.', 'Desvío', unit='%', calc='(230000 - 200000) / 200000 * 100'),

  C('Ajustar sin culpa',
    'Con los desvíos a la vista, ajustás el presupuesto del mes siguiente. Hay dos opciones:\n\n'
    '- Si el plan era poco realista, **subís** ese monto y lo sacás de otra categoría.\n'
    '- Si el gasto se fue de las manos, **buscás la causa** y le ponés un límite.\n\n'
    'Casi nadie acierta el primer mes. Después de tres o cuatro meses de registrar y ajustar, el presupuesto se parece mucho más a tu vida real.'),
  OR('Ordená el ciclo de un presupuesto.',
     ['Planear el mes.', 'Registrar los gastos.', 'Comparar lo planeado con lo real.', 'Ajustar el mes siguiente.'],
     'Es un ciclo: planeás, registrás, comparás y ajustás. Y el mes siguiente empieza otra vez.',
     'Antes de comparar tenés que tener los datos.', 'Ajustar'),
  TF('Si el primer mes te desviaste, el presupuesto no sirve.', False,
     'Casi nadie acierta el primer mes. Los desvíos son la información para que el plan se parezca a tu vida real.',
     'Revisá la última tarjeta.', 'Ajustar'),
  ],
  [
  CH('¿Qué significa registrar un gasto?',
     ['Anotarlo con el monto y en qué fue.', 'Pagarlo con tarjeta.', 'Pedir factura.', 'Guardarlo para el mes siguiente.'], 0,
     'Registrar es anotar cada gasto: cuánto fue y en qué. Con eso después podés comparar con lo planeado.',
     'Revisá la primera tarjeta.', 'Registrar'),
  NU('En salidas planeaste $40.000 y gastaste $50.000. ¿De cuánto fue el desvío?', 10000,
     'Desvío = gasto real − gasto planeado: $50.000 − $40.000 = $10.000.',
     'Restá lo planeado a lo real.', 'Desvío', unit='$', calc='50000 - 40000'),
  MA('Uní cada categoría con su desvío.',
     [['Comida: planeado $150.000, real $165.000', 'Desvío de $15.000'], ['Salidas: planeado $50.000, real $80.000', 'Desvío de $30.000'], ['Transporte: planeado $40.000, real $45.000', 'Desvío de $5.000']],
     'En cada categoría, restás lo planeado a lo real.',
     'Restá lo planeado a lo real en cada una.', 'Desvío',
     calc=['165000 - 150000', '80000 - 50000', '45000 - 40000']),
  FI('Completá cuánto suma la categoría salidas en el mes.', ['$65.000'], ['$47.000', '$53.000'],
     '$12.000 + $35.000 + $18.000 = $65.000.',
     'Sumá los tres gastos.', 'Categorías',
     text='Cine $12.000 + cena $35.000 + bar $18.000 = ___', calc='12000 + 35000 + 18000'),
  CH('¿Cuántas categorías conviene tener, más o menos?',
     ['Entre seis y diez.', 'Una sola.', 'Más de cincuenta.', 'Una por cada gasto.'], 0,
     'Con pocas no aprendés nada y con demasiadas no las sostenés. Entre seis y diez es un buen equilibrio.',
     'Revisá la tarjeta de las categorías.', 'Categorías'),
  TF('El desvío entre lo planeado y lo real es información para ajustar el mes siguiente.', True,
     'El desvío no es un reto: te muestra dónde el plan no se parecía a tu vida real.',
     '¿Para qué sirve comparar?', 'Ajustar'),
  CH('En ropa planeaste $50.000 y gastaste $40.000. ¿Qué pasó?',
     ['Gastaste $10.000 menos de lo planeado.', 'Te pasaste $10.000.', 'Gastaste $90.000.', 'Te pasaste $40.000.'], 0,
     'Gastaste menos de lo planeado: $50.000 − $40.000 = $10.000 que no usaste. Podés pasarlos al ahorro o a otra categoría.',
     '¿Qué es más grande, lo planeado o lo real?', 'Desvío'),
  FI('Completá la fórmula del desvío.', ['real'], ['fijo', 'variable'],
     'El desvío compara lo que gastaste de verdad, el gasto real, con lo que habías planeado.',
     'Es lo que gastaste de verdad.', 'Desvío',
     text='Desvío = gasto ___ − gasto planeado'),
  ])

LESSONS = [L4, L5, L6]
