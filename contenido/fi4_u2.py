"""Finanzas personales, Experto. Unidad 2: El retiro.

Los números van como se escriben en la Argentina: $45.000, 12,5 %. Cada cuenta de una tarjeta va en facts,
y cada ejercicio con números lleva calc para que construir.py rehaga la cuenta.
"""
from autor import *

UNIT = 'El retiro'

L4 = L('fi4-04', 'La jubilación',
  'Entendés cómo funciona la jubilación en la Argentina, qué años de aportes y qué edad pide, y cómo aportar si trabajás por tu cuenta.',
  ['Cómo funciona', 'Los años de aportes', 'La edad', 'Aportar por tu cuenta'],
  [
  C('Cómo funciona',
    'En la Argentina, la jubilación es de **reparto**: los aportes de quienes trabajan hoy pagan las jubilaciones de hoy. La administra la **ANSES**.\n\n'
    'Si trabajás en relación de dependencia, se te descuenta un 11 % del sueldo bruto para la jubilación, y tu empleador aporta otra parte.\n\n'
    'Con un sueldo bruto de $1.000.000, tu aporte jubilatorio es de $110.000 por mes.',
    facts=[('1000000 * 11 // 100', '110000')]),
  NU('Tu sueldo bruto es de $1.400.000. ¿Cuánto es tu aporte del 11 % para la jubilación?', 154000,
     '$1.400.000 × 11 ÷ 100 = $154.000 por mes.',
     'Calculá el 11 %.', 'Cómo funciona', unit='$', calc='1400000 * 11 / 100'),
  CH('En un sistema de reparto, ¿con qué se pagan las jubilaciones de hoy?',
     ['Con los aportes de quienes trabajan hoy.', 'Con una cuenta propia de cada jubilado.', 'Con la plata de los bancos.'], 0,
     'En el reparto, los aportes de cada mes se usan para pagar las jubilaciones de ese mes.',
     'Revisá la primera frase de la tarjeta.', 'Cómo funciona'),

  C('Los años de aportes',
    'Para la jubilación ordinaria necesitás **30 años de aportes**.\n\n'
    'Cada trabajo registrado suma años: en relación de dependencia, como monotributista o como autónomo. El trabajo **en negro** no suma.\n\n'
    'En Mi ANSES, con tu Clave de la Seguridad Social, podés ver los aportes que tenés registrados. Revisalos: si falta algún trabajo, reclamalo a tiempo.'),
  CL('Clasificá cada trabajo: ¿suma años de aportes o no?', ['Suma aportes', 'No suma'],
     [('Un empleo registrado', 0), ('Ser monotributista y pagar la cuota', 0), ('Ser autónomo y pagar los aportes', 0),
      ('Un trabajo en negro', 1), ('Changas sin facturar', 1)],
     'Solo suma el trabajo registrado, con sus aportes pagos. Lo que no está registrado no cuenta para la jubilación.',
     '¿Cuáles están registrados?', 'Años de aportes'),
  NU('Ya tenés 18 años de aportes. ¿Cuántos te faltan para llegar a los 30?', 12,
     '30 − 18 = 12 años de aportes.',
     'Restá los que tenés a los 30.', 'Años de aportes', calc='30 - 18'),

  C('La edad',
    'Además de los años de aportes, la jubilación ordinaria pide una edad: **65 años** los varones y **60** las mujeres.\n\n'
    'Si llegás a los 65 sin los años de aportes, podés pedir la **PUAM**, la Pensión Universal para el Adulto Mayor, que paga el 80 % de la jubilación mínima.\n\n'
    'Y la jubilación suele ser bastante menor que tu último sueldo. Por eso conviene ahorrar también por tu cuenta.'),
  CH('¿Qué hace falta para la jubilación ordinaria?',
     ['30 años de aportes y la edad: 65 los varones y 60 las mujeres.', 'Solo cumplir 50 años.', 'Haber trabajado en una sola empresa.'], 0,
     'Hacen falta las dos cosas: los años de aportes y la edad.',
     'Son dos requisitos.', 'La edad'),
  TF('La jubilación suele ser igual a tu último sueldo.', False,
     'Suele ser bastante menor. Por eso conviene ahorrar también por tu cuenta.',
     'Revisá la última frase de la tarjeta.', 'La edad'),

  C('Aportar por tu cuenta',
    'Si trabajás por tu cuenta, tus aportes dependen de vos:\n\n'
    '- Como **monotributista**, la cuota incluye un aporte jubilatorio.\n'
    '- Como **autónomo**, pagás tus aportes todos los meses.\n\n'
    'Pagar a tiempo es clave: los meses que no pagás no suman. Y el aporte del monotributo suele dar una jubilación cercana a la mínima, así que conviene ahorrar aparte.'),
  CH('Sos monotributista. ¿Cómo hacés tus aportes jubilatorios?',
     ['Con la cuota del monotributo, que incluye un aporte jubilatorio.', 'No aportás nunca.', 'Te los paga la ANSES.'], 0,
     'La cuota del monotributo incluye el impuesto, la obra social y el aporte jubilatorio.',
     'Revisá qué incluye la cuota.', 'Aportar por tu cuenta'),
  CH('No pagaste la cuota del monotributo durante 6 meses. ¿Qué pasa con esos meses?',
     ['No suman para tu jubilación.', 'Suman igual.', 'Valen el doble.'], 0,
     'Los meses que no pagás no cuentan como aportes.',
     'Revisá la tarjeta.', 'Aportar por tu cuenta'),
  ],
  [
  CH('¿Quién administra las jubilaciones en la Argentina?',
     ['La ANSES.', 'Cada empresa.', 'La CNV.'], 0,
     'La ANSES cobra los aportes y paga las jubilaciones.',
     'Revisá la primera tarjeta.', 'Cómo funciona'),
  NU('Tu sueldo bruto es de $900.000. ¿Cuánto es tu aporte jubilatorio del 11 %?', 99000,
     '$900.000 × 11 ÷ 100 = $99.000.',
     'Calculá el 11 %.', 'Cómo funciona', unit='$', calc='900000 * 11 / 100'),
  CH('¿Dónde podés ver los aportes que tenés registrados?',
     ['En Mi ANSES, con tu Clave de la Seguridad Social.', 'En la factura de la luz.', 'En el banco donde cobrás.'], 0,
     'Revisarlos te permite reclamar a tiempo si falta algún trabajo.',
     'Revisá la tarjeta de los años de aportes.', 'Años de aportes'),
  CH('Trabajaste 5 años en negro. ¿Qué pasa con esos años para tu jubilación?',
     ['No suman aportes.', 'Suman igual.', 'Suman el doble.'], 0,
     'El trabajo en negro no tiene aportes registrados, así que no cuenta.',
     'No estaba registrado.', 'Años de aportes'),
  CH('¿Qué es la PUAM?',
     ['Una pensión para quienes llegan a los 65 sin los años de aportes.', 'Un plazo fijo para jubilados.', 'Un impuesto a la jubilación.'], 0,
     'La Pensión Universal para el Adulto Mayor paga el 80 % de la jubilación mínima.',
     'Revisá la tarjeta de la edad.', 'La edad'),
  NU('Tenés 52 años. ¿Cuántos años te faltan para cumplir 65?', 13,
     '65 − 52 = 13 años.',
     'Restá tu edad a 65.', 'La edad', calc='65 - 52'),
  TF('Como autónomo, los meses que no pagás tus aportes no suman para tu jubilación.', True,
     'Es así: solo cuentan los meses pagos.',
     'Revisá la tarjeta.', 'Aportar por tu cuenta'),
  CH('Sos monotributista y querés jubilarte con más que la mínima. ¿Qué conviene hacer?',
     ['Ahorrar aparte para tu retiro.', 'Dejar de pagar la cuota.', 'Nada: ya está asegurado.'], 0,
     'El aporte del monotributo suele dar una jubilación cercana a la mínima.',
     'Revisá la última frase de la tarjeta.', 'Aportar por tu cuenta'),
  ])


L5 = L('fi4-05', 'Ahorrar para el retiro',
  'Ves por qué conviene empezar temprano, estimás cuánto vas a necesitar, usás la regla del 4 % y elegís dónde ahorrar.',
  ['Empezar temprano', 'Cuánto vas a necesitar', 'La regla del 4 %', 'Dónde ahorrar'],
  [
  C('Empezar temprano',
    'Para el retiro, el tiempo pesa más que el monto. Con una tasa real de ejemplo del 4 % anual:\n\n'
    '- Si ahorrás $600.000 por año durante 40 años, ponés $24.000.000 y llegás a unos $57 millones.\n'
    '- Si ahorrás lo mismo durante 20 años, ponés $12.000.000 y llegás a unos $18 millones.\n\n'
    'Con el doble de años, juntás más del triple. Y recordá: ninguna inversión tiene una tasa real asegurada.',
    facts=[('600000 * 40', '24000000'), ('round(600000 * (1.04 ** 40 - 1) / 0.04 / 1000000)', '57'),
           ('600000 * 20', '12000000'), ('round(600000 * (1.04 ** 20 - 1) / 0.04 / 1000000)', '18')]),
  CH('Sofía ahorra para el retiro durante 40 años y Diego durante 20, la misma plata por año y con la misma tasa. ¿Qué pasa?',
     ['Sofía junta más del triple que Diego.', 'Sofía junta justo el doble.', 'Juntan lo mismo.'], 0,
     'Sofía pone el doble de plata, pero el interés compuesto trabaja 20 años más a su favor.',
     'Revisá el ejemplo de la tarjeta.', 'Empezar temprano'),
  NU('Ahorrás $50.000 por mes para el retiro. ¿Cuánto ponés en 30 años, sin contar lo que rinde?', 18000000,
     '$50.000 × 12 × 30 = $18.000.000.',
     'Multiplicá por 12 meses y por 30 años.', 'Empezar temprano', unit='$', calc='50000 * 12 * 30'),

  C('Cuánto vas a necesitar',
    'Para saber cuánto ahorrar, estimá tus gastos de cuando te jubiles y restales la jubilación que esperás cobrar.\n\n'
    'Si vas a gastar $1.000.000 por mes y esperás cobrar $400.000 de jubilación, te faltan $600.000 por mes: $7.200.000 por año.\n\n'
    'Ese faltante es lo que tus ahorros tienen que cubrir. Hacé la cuenta en pesos de hoy y actualizala cada año.',
    facts=[('1000000 - 400000', '600000'), ('600000 * 12', '7200000')]),
  NU('Vas a gastar $900.000 por mes y esperás cobrar $500.000 de jubilación. ¿Cuánto te falta por año?', 4800000,
     'Te faltan $400.000 por mes: $400.000 × 12 = $4.800.000 por año.',
     'Calculá lo que falta por mes y multiplicalo por 12.', 'Cuánto vas a necesitar', unit='$', calc='(900000 - 500000) * 12'),
  CH('¿Cómo estimás cuánto vas a necesitar ahorrar para el retiro?',
     ['Restando la jubilación que esperás a tus gastos de esa etapa.', 'Mirando cuánto ahorra un amigo.', 'No se puede estimar.'], 0,
     'Lo que la jubilación no cubre es lo que tienen que cubrir tus ahorros.',
     'Revisá la tarjeta.', 'Cuánto vas a necesitar'),

  C('La regla del 4 %',
    'La **regla del 4 %** es una guía: si cada año retirás el 4 % de lo que juntaste, ajustado por inflación, es poco probable que se te termine en 30 años.\n\n'
    'Dicho al revés: necesitás juntar **25 veces** el faltante de un año. Si te faltan $7.200.000 por año, necesitás $180.000.000.\n\n'
    '> **Ojo:** es una guía, no una garantía, y salió de datos de otros países. Tomala como punto de partida.',
    facts=[('100 // 4', '25'), ('7200000 * 25', '180000000')]),
  NU('Te faltan $4.800.000 por año para tus gastos de retiro. Según la regla del 4 %, ¿cuánto necesitás juntar?', 120000000,
     '25 veces el faltante: $4.800.000 × 25 = $120.000.000.',
     'Multiplicá el faltante del año por 25.', 'Regla del 4 %', unit='$', calc='4800000 * 25'),
  CH('Juntaste $100.000.000 para el retiro. Según la regla del 4 %, ¿cuánto podés retirar el primer año?',
     ['$4.000.000', '$25.000.000', '$400.000'], 0,
     'El 4 % de $100.000.000 es $4.000.000.',
     'Calculá el 4 %.', 'Regla del 4 %', calc='100000000 * 4 / 100'),

  C('Dónde ahorrar',
    'Para el retiro, la plata va a plazos muy largos. Algunas opciones:\n\n'
    '- Una cartera diversificada de fondos, bonos y acciones, según tu perfil.\n'
    '- Un **seguro de retiro**, que ofrecen las aseguradoras. Verificá que estén autorizadas por la Superintendencia de Seguros de la Nación y mirá bien los costos.\n\n'
    'A medida que se acerca el retiro, conviene ir **bajando el riesgo**: unos años antes, pasá una parte a inversiones más estables.'),
  CH('Faltan 3 años para tu retiro y casi todo tu ahorro está en acciones. ¿Qué conviene hacer?',
     ['Pasar una parte a inversiones más estables.', 'Pasar todo a acciones de una sola empresa.', 'Pedir un préstamo para comprar más acciones.'], 0,
     'Cerca del retiro no hay tiempo para recuperarse de una baja grande.',
     'Revisá la última frase de la tarjeta.', 'Dónde ahorrar'),
  TF('Antes de contratar un seguro de retiro, conviene verificar que la aseguradora esté autorizada.', True,
     'Es así: la Superintendencia de Seguros de la Nación es la que autoriza y controla a las aseguradoras.',
     'Revisá la tarjeta.', 'Dónde ahorrar'),
  ],
  [
  NU('Ahorrás $40.000 por mes para el retiro durante 25 años. ¿Cuánto ponés, sin contar lo que rinde?', 12000000,
     '$40.000 × 12 × 25 = $12.000.000.',
     'Multiplicá por 12 meses y por 25 años.', 'Empezar temprano', unit='$', calc='40000 * 12 * 25'),
  CH('¿Por qué conviene empezar a ahorrar para el retiro lo antes posible?',
     ['Porque más años de interés compuesto hacen crecer mucho más tu plata.', 'Porque después está prohibido.', 'Porque las tasas siempre bajan.'], 0,
     'Cada año que sumás es un año más de crecimiento sobre todo lo que ya juntaste.',
     'Pensá en el interés compuesto.', 'Empezar temprano'),
  CH('¿Por qué conviene hacer la cuenta del retiro en pesos de hoy?',
     ['Porque así la inflación no distorsiona los números.', 'Porque los precios no van a cambiar.', 'Porque no hay otra forma de contar.'], 0,
     'En pesos de hoy podés comparar con lo que gastás ahora, sin adivinar la inflación.',
     'Pensá en la inflación.', 'Cuánto vas a necesitar'),
  CH('Vas a gastar $1.200.000 por mes y esperás cobrar $500.000 de jubilación. ¿Cuánto te falta por mes?',
     ['$700.000', '$1.700.000', '$500.000'], 0,
     '$1.200.000 − $500.000 = $700.000 por mes.',
     'Restá la jubilación a los gastos.', 'Cuánto vas a necesitar', calc='1200000 - 500000'),
  CH('Según la regla del 4 %, ¿cuántas veces el faltante de un año necesitás juntar?',
     ['25 veces.', '4 veces.', '100 veces.'], 0,
     'Si retirás el 4 % por año, necesitás 100 ÷ 4 = 25 veces lo que retirás.',
     'Dividí 100 por 4.', 'Regla del 4 %', calc='100 / 4'),
  TF('La regla del 4 % garantiza que tu plata nunca se termine.', False,
     'Es una guía, no una garantía. Tomala como punto de partida y revisá tu plan.',
     'Revisá el aviso de la tarjeta.', 'Regla del 4 %'),
  CH('¿Qué es un seguro de retiro?',
     ['Un producto de las aseguradoras para ahorrar a largo plazo para el retiro.', 'Un plazo fijo de 30 días.', 'La jubilación de la ANSES.'], 0,
     'Lo ofrecen las aseguradoras, y conviene mirar bien sus costos.',
     'Revisá la tarjeta.', 'Dónde ahorrar'),
  CH('¿Qué conviene hacer con el riesgo de tus inversiones a medida que se acerca el retiro?',
     ['Ir bajándolo.', 'Ir subiéndolo.', 'Nada.'], 0,
     'Cuando falta poco, una baja grande no tiene tiempo de recuperarse.',
     'Pensá en el horizonte.', 'Dónde ahorrar'),
  ])


L6 = L('fi4-06', 'La familia y el dinero',
  'Hablás de plata en pareja, elegís cómo compartir los gastos, sumás a tus hijos al presupuesto y dejás todo en orden.',
  ['Hablar de plata en pareja', 'Cuentas compartidas', 'Hijos', 'Dejar todo en orden'],
  [
  C('Hablar de plata en pareja',
    'La plata es una de las causas más comunes de peleas en pareja. Hablar a tiempo ayuda:\n\n'
    '- Contá cuánto ganás, qué deudas tenés y qué metas querés.\n'
    '- Acuerden cómo van a decidir los gastos grandes.\n'
    '- Hagan una **charla de plata** una vez por mes, para revisar el presupuesto y las metas.\n\n'
    'No hace falta pensar igual: hace falta acordar.'),
  CH('¿Qué conviene contarle a tu pareja cuando hablan de plata?',
     ['Cuánto ganás, qué deudas tenés y qué metas querés.', 'Nada: la plata no se habla.', 'Solo lo que gastás en salidas.'], 0,
     'Con todo sobre la mesa, pueden armar un plan juntos.',
     'Revisá la lista de la tarjeta.', 'Hablar de plata'),
  CH('¿Cada cuánto conviene que una pareja revise junta el presupuesto y las metas?',
     ['Una vez por mes.', 'Una vez cada diez años.', 'Nunca.'], 0,
     'Una charla de plata por mes ayuda a ajustar a tiempo.',
     'Revisá la tarjeta.', 'Hablar de plata'),

  C('Cuentas compartidas',
    'Hay tres formas comunes de manejar la plata en pareja:\n\n'
    '- **Todo junto**: los ingresos van a un mismo lugar.\n'
    '- **Todo separado**: cada uno paga sus cosas, y los gastos comunes se dividen.\n'
    '- **Mixto**: cada uno pone en una cuenta común, en proporción a lo que gana, y el resto queda para cada uno.\n\n'
    'Si uno gana $1.200.000 y el otro $800.000, y los gastos comunes son $1.000.000, en proporción ponen $600.000 y $400.000.',
    facts=[('1000000 * 1200000 // 2000000', '600000'), ('1000000 * 800000 // 2000000', '400000')]),
  NU('Ganás $1.500.000 y tu pareja $500.000. Los gastos comunes son $800.000 y los reparten en proporción a lo que gana cada uno. ¿Cuánto ponés vos?', 600000,
     'Ganás el 75 % del total de $2.000.000, así que ponés el 75 % de $800.000: $600.000.',
     'Calculá qué parte del total ganás vos.', 'Cuentas compartidas', unit='$', calc='800000 * 1500000 / 2000000'),
  MA('Uní cada forma de manejar la plata en pareja con cómo funciona.',
     [['Todo junto', 'Los ingresos van a un mismo lugar'], ['Todo separado', 'Cada uno paga sus cosas'], ['Mixto', 'Una cuenta común en proporción, y el resto para cada uno']],
     'Ninguna es mejor que otra: lo importante es que las dos personas estén de acuerdo.',
     'Mixto mezcla las otras dos.', 'Cuentas compartidas'),

  C('Hijos',
    'Tener hijos cambia el presupuesto: hay gastos de todos los meses y gastos grandes, como el comienzo de clases.\n\n'
    '- Sumá una categoría para tus hijos en el presupuesto y un ahorro para sus estudios.\n'
    '- Averiguá en la ANSES si te corresponde alguna asignación por hijo.\n'
    '- Enseñales con el ejemplo y, cuando sean más grandes, con una mensualidad que tengan que administrar.\n\n'
    'Si ahorrás $20.000 por mes para los estudios de tu hija desde que nace, a los 18 años juntaste $4.320.000, más lo que rinda.',
    facts=[('20000 * 12 * 18', '4320000')]),
  NU('Ahorrás $15.000 por mes para los estudios de tu hijo durante 10 años. ¿Cuánto ponés, sin contar lo que rinde?', 1800000,
     '$15.000 × 12 × 10 = $1.800.000.',
     'Multiplicá por 12 meses y por 10 años.', 'Hijos', unit='$', calc='15000 * 12 * 10'),
  CH('Tu hija de 12 años quiere aprender a manejar plata. ¿Qué puede ayudar?',
     ['Darle una mensualidad que tenga que administrar.', 'No hablarle nunca de plata.', 'Darle tu tarjeta sin límite.'], 0,
     'Administrar una mensualidad le enseña a elegir y a ahorrar, con montos chicos.',
     'Revisá la lista de la tarjeta.', 'Hijos'),

  C('Dejar todo en orden',
    'Pensar en qué pasa si te pasa algo es parte de cuidar a tu familia:\n\n'
    '- Armá una lista con tus cuentas, inversiones, seguros y deudas, y contale a alguien de confianza dónde está.\n'
    '- Si alguien depende de tu ingreso, pensá en un **seguro de vida** y revisá quiénes son los beneficiarios.\n'
    '- En la Argentina, la ley reserva una parte de la herencia para la familia más cercana. Para el resto, podés hacer un **testamento** ante un escribano.\n\n'
    'Si convivís sin casarte, tu pareja no hereda por ley: si querés dejarle algo, tiene que estar en un testamento o en un seguro de vida.'),
  TF('Si convivís con tu pareja sin casarte, tu pareja hereda por ley igual que si estuvieran casados.', False,
     'No: la pareja conviviente no hereda por ley. Si querés dejarle algo, hace falta un testamento o un seguro de vida.',
     'Revisá la última frase de la tarjeta.', 'Dejar todo en orden'),
  CH('¿Qué conviene tener armado para que tu familia sepa qué hacer si te pasa algo?',
     ['Una lista con tus cuentas, inversiones, seguros y deudas.', 'Nada: es mejor no pensar en eso.', 'Tus claves anotadas en un papel pegado en la heladera.'], 0,
     'La lista le ahorra a tu familia meses de trámites. Las claves nunca se dejan a la vista.',
     'Revisá la lista de la tarjeta.', 'Dejar todo en orden'),
  ],
  [
  CH('Tu pareja y vos piensan distinto sobre la plata. ¿Qué hace falta?',
     ['Acordar cómo van a decidir.', 'Que uno decida todo sin hablar.', 'Dejar de hablar de plata.'], 0,
     'No hace falta pensar igual: hace falta acordar.',
     'Revisá la última frase de la tarjeta.', 'Hablar de plata'),
  CH('¿Por qué conviene hablar de plata en pareja a tiempo?',
     ['Porque la plata es una causa común de peleas, y acordar antes las evita.', 'Porque es obligatorio.', 'Porque así gastan más.'], 0,
     'Hablar antes de que aparezca un problema hace más fácil ponerse de acuerdo.',
     'Revisá la primera frase de la tarjeta.', 'Hablar de plata'),
  NU('Ganás $900.000 y tu pareja $1.100.000. Los gastos comunes son $1.000.000 y los reparten en proporción. ¿Cuánto ponés vos?', 450000,
     'Ganás el 45 % del total de $2.000.000, así que ponés el 45 % de $1.000.000: $450.000.',
     'Calculá qué parte del total ganás vos.', 'Cuentas compartidas', unit='$', calc='1000000 * 900000 / 2000000'),
  CH('En la forma mixta, ¿qué pasa con la plata que no va a la cuenta común?',
     ['Queda para cada uno.', 'Se la queda el que gana más.', 'Se pierde.'], 0,
     'La cuenta común cubre los gastos compartidos, y el resto lo maneja cada uno.',
     'Revisá la tarjeta.', 'Cuentas compartidas'),
  CH('¿Dónde averiguás si te corresponde una asignación por hijo?',
     ['En la ANSES.', 'En la escuela.', 'En el supermercado.'], 0,
     'Las asignaciones por hijo las paga la ANSES.',
     'Revisá la tarjeta.', 'Hijos'),
  CH('El comienzo de clases siempre te agarra sin plata. ¿Qué conviene hacer?',
     ['Ahorrar una parte todos los meses para ese gasto.', 'Pagarlo todo con la tarjeta y ver después.', 'No comprar nada.'], 0,
     'Un gasto grande que llega todos los años se puede repartir en el año.',
     'Es un gasto que sabés que viene.', 'Hijos'),
  TF('En la Argentina, la ley reserva una parte de la herencia para la familia más cercana.', True,
     'Es así: solo del resto podés disponer libremente con un testamento.',
     'Revisá la tarjeta.', 'Dejar todo en orden'),
  CH('Tenés un seguro de vida. ¿Qué conviene revisar cada tanto?',
     ['Quiénes son los beneficiarios.', 'El color de la póliza.', 'Nada.'], 0,
     'Si tu familia cambia, los beneficiarios también pueden tener que cambiar.',
     'Revisá la tarjeta.', 'Dejar todo en orden'),
  ])

LESSONS = [L4, L5, L6]
