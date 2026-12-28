"""Finanzas personales, Experto. Unidad 3: Emprender.

Los números van como se escriben en la Argentina: $45.000, 12,5 %. Cada cuenta de una tarjeta va en facts,
y cada ejercicio con números lleva calc para que construir.py rehaga la cuenta.
"""
from autor import *

UNIT = 'Emprender'

L7 = L('fi4-07', 'Los números de un emprendimiento',
  'Separás costos fijos y variables, ponés un precio con criterio, calculás el margen y encontrás el punto de equilibrio.',
  ['Costos fijos y variables', 'El precio', 'El margen', 'El punto de equilibrio'],
  [
  C('Costos fijos y variables',
    'Los costos de un emprendimiento son de dos tipos:\n\n'
    '- **Fijos**: los pagás aunque no vendas nada, como el alquiler, internet o la cuota del monotributo.\n'
    '- **Variables**: crecen con cada unidad que vendés, como los ingredientes o los envases.\n\n'
    'Si vendés viandas, tus costos fijos son de $300.000 por mes y cada vianda lleva $2.500 de ingredientes y envase, 100 viandas te cuestan $300.000 + $250.000 = $550.000.',
    facts=[('2500 * 100', '250000'), ('300000 + 250000', '550000')]),
  CL('Clasificá cada costo de un emprendimiento de viandas.', ['Fijo', 'Variable'],
     [('El alquiler de la cocina', 0), ('Internet', 0), ('La cuota del monotributo', 0), ('Los ingredientes', 1), ('Los envases', 1)],
     'El alquiler, internet y el monotributo se pagan aunque no vendas. Los ingredientes y los envases suben con cada vianda.',
     '¿Cuáles pagás aunque no vendas nada?', 'Costos'),
  NU('Tus costos fijos son de $200.000 por mes y cada unidad lleva $1.000 de costo variable. Si hacés 150 unidades, ¿cuánto te cuesta el mes?', 350000,
     '$200.000 + 150 × $1.000 = $200.000 + $150.000 = $350.000.',
     'Sumá los fijos y los variables de las 150 unidades.', 'Costos', unit='$', calc='200000 + 150 * 1000'),

  C('El precio',
    'Para poner el **precio**, mirá tres cosas:\n\n'
    '- Lo que te cuesta cada unidad, contando una parte de los costos fijos.\n'
    '- Lo que cobran otros por algo parecido.\n'
    '- Lo que tu cliente valora: calidad, rapidez, trato.\n\n'
    'Si cobrás menos de lo que te cuesta, cuanto más vendés, más perdés. Y no te olvides de tu propio sueldo: tu tiempo también es un costo.'),
  CH('Cada vianda te cuesta $3.000, contando todo, y la vendés a $2.800. ¿Qué pasa si vendés más?',
     ['Perdés más plata.', 'Ganás más.', 'No cambia nada.'], 0,
     'Cada vianda te hace perder $200. Cuantas más vendés, más perdés.',
     'Compará el costo con el precio.', 'Precio'),
  CH('¿Qué conviene mirar para poner el precio?',
     ['Lo que te cuesta, lo que cobran otros y lo que valora tu cliente.', 'Solo lo que cobran otros.', 'Solo lo que te gustaría ganar.'], 0,
     'Las tres cosas juntas te dan un precio que cubre tus costos y que el cliente acepta.',
     'Son tres cosas.', 'Precio'),

  C('El margen',
    'El **margen** es lo que te queda de cada venta después de pagar su costo variable:\n\n'
    '**margen = precio − costo variable**\n\n'
    'Si vendés cada vianda a $4.000 y su costo variable es de $2.500, el margen es de $1.500 por vianda: el 37,5 % del precio.\n\n'
    'Con ese margen tenés que cubrir los costos fijos. Lo que sobra es tu ganancia.',
    facts=[('4000 - 2500', '1500'), ('1500 * 100 / 4000', '37.5')]),
  NU('Vendés cada torta a $12.000 y su costo variable es de $7.000. ¿Cuál es el margen por torta?', 5000,
     '$12.000 − $7.000 = $5.000 por torta.',
     'Restá el costo variable al precio.', 'Margen', unit='$', calc='12000 - 7000'),
  TF('El margen de cada venta es ganancia, aunque todavía no hayas cubierto los costos fijos.', False,
     'Primero el margen tiene que cubrir los costos fijos. Solo lo que sobra es ganancia.',
     'Revisá la última frase de la tarjeta.', 'Margen'),

  C('El punto de equilibrio',
    'El **punto de equilibrio** es cuántas unidades tenés que vender para no ganar ni perder:\n\n'
    '**punto de equilibrio = costos fijos ÷ margen por unidad**\n\n'
    'Con $300.000 de costos fijos y un margen de $1.500 por vianda, necesitás vender 200 viandas por mes. Desde la vianda 201, empezás a ganar.',
    facts=[('300000 // 1500', '200')]),
  NU('Tus costos fijos son de $250.000 por mes y el margen es de $1.000 por unidad. ¿Cuántas unidades tenés que vender para llegar al punto de equilibrio?', 250,
     '$250.000 ÷ $1.000 = 250 unidades por mes.',
     'Dividí los costos fijos por el margen.', 'Punto de equilibrio', calc='250000 / 1000'),
  CH('Vendés 300 viandas por mes y tu punto de equilibrio es de 200. ¿Qué pasa?',
     ['Ganás: cada vianda después de la 200 suma ganancia.', 'Perdés plata.', 'No ganás ni perdés.'], 0,
     'Las primeras 200 cubren los costos fijos. Las otras 100 dejan ganancia.',
     'Estás por encima del punto de equilibrio.', 'Punto de equilibrio'),
  ],
  [
  CH('¿Qué es un costo fijo?',
     ['Uno que pagás aunque no vendas nada.', 'Uno que crece con cada venta.', 'Uno que pagás una sola vez en la vida.'], 0,
     'El alquiler o internet se pagan igual, vendas mucho o poco.',
     'Revisá la tarjeta.', 'Costos'),
  NU('Tus costos fijos son de $150.000 y cada unidad cuesta $800. Si hacés 200 unidades, ¿cuánto te cuesta el mes?', 310000,
     '$150.000 + 200 × $800 = $150.000 + $160.000 = $310.000.',
     'Sumá los fijos y los variables.', 'Costos', unit='$', calc='150000 + 200 * 800'),
  CH('¿Por qué conviene contar tu propio sueldo al poner el precio?',
     ['Porque tu tiempo también es un costo.', 'Porque así el precio es más bajo.', 'Porque es obligatorio.'], 0,
     'Si no lo contás, el negocio parece ganar, pero vos trabajás gratis.',
     'Revisá la última frase de la tarjeta.', 'Precio'),
  CH('Otros venden algo parecido a $5.000 y a vos te cuesta $3.000. ¿Qué te dice eso?',
     ['Que hay espacio para un precio con margen, si tu calidad acompaña.', 'Que tenés que venderlo a $2.000.', 'Que no podés vender.'], 0,
     'Lo que cobran otros te da una referencia de lo que el cliente está dispuesto a pagar.',
     'Compará los dos números.', 'Precio'),
  NU('Vendés cada producto a $8.000 y su costo variable es de $6.000. ¿Qué porcentaje del precio es el margen?', 25,
     'El margen es de $2.000. $2.000 ÷ $8.000 = 0,25: el 25 % del precio.',
     'Calculá el margen y dividilo por el precio.', 'Margen', unit='%', calc='(8000 - 6000) / 8000 * 100'),
  CH('¿Para qué se usa el margen de cada venta?',
     ['Para cubrir los costos fijos, y lo que sobra es ganancia.', 'Para pagar solo los ingredientes.', 'Para nada.'], 0,
     'Los costos variables ya están descontados: el margen cubre los fijos.',
     'Revisá la tarjeta del margen.', 'Margen'),
  CH('Tus costos fijos son de $400.000 y el margen es de $2.000 por unidad. ¿Cuál es tu punto de equilibrio?',
     ['200 unidades.', '2.000 unidades.', '400 unidades.'], 0,
     '$400.000 ÷ $2.000 = 200 unidades.',
     'Dividí los costos fijos por el margen.', 'Punto de equilibrio', calc='400000 / 2000'),
  TF('Si subís el precio sin cambiar los costos, el punto de equilibrio baja.', True,
     'Es así: con más margen por unidad, necesitás vender menos unidades para cubrir los fijos.',
     'Pensá en qué pasa con el margen.', 'Punto de equilibrio'),
  ])


L8 = L('fi4-08', 'El flujo de fondos',
  'Seguís cuándo entra y cuándo sale la plata, calculás el capital de trabajo, cobrás a tiempo y separás las cuentas.',
  ['Cuándo entra y cuándo sale', 'El capital de trabajo', 'Cobrar a tiempo', 'Separar las cuentas'],
  [
  C('Cuándo entra y cuándo sale',
    'El **flujo de fondos** muestra cuándo entra y cuándo sale la plata. No alcanza con ganar: tenés que tener plata en el momento de pagar.\n\n'
    'Si en marzo vendés $800.000 pero te pagan en abril, y en marzo tenés que pagar $500.000 de proveedores, en marzo te falta plata aunque el negocio gane.\n\n'
    'Por eso conviene anotar, mes por mes, lo que entra y lo que sale.'),
  NU('En un mes entran $600.000 y salen $750.000. ¿Cuánta plata te falta ese mes?', 150000,
     '$750.000 − $600.000 = $150.000 que te faltan.',
     'Restá lo que entra a lo que sale.', 'Flujo de fondos', unit='$', calc='750000 - 600000'),
  CH('Tu negocio gana plata, pero este mes no te alcanza para pagar. ¿Qué puede estar pasando?',
     ['Que te pagan después de lo que vos tenés que pagar.', 'Que no tenés clientes.', 'Que ganás demasiado.'], 0,
     'Ganar no es lo mismo que tener la plata a tiempo. Lo muestra el flujo de fondos.',
     'Pensá en cuándo entra la plata.', 'Flujo de fondos'),

  C('El capital de trabajo',
    'El **capital de trabajo** es la plata que necesitás para funcionar mientras esperás cobrar: comprar materiales, pagar gastos y aguantar los meses flojos.\n\n'
    'Si tus gastos son de $400.000 por mes y te pagan a 30 días, necesitás al menos $400.000 de capital de trabajo para no quedarte sin plata.\n\n'
    'Muchos emprendimientos que venden bien cierran por no tenerlo.'),
  CH('¿Qué es el capital de trabajo?',
     ['La plata que necesitás para funcionar mientras esperás cobrar.', 'La ganancia del año.', 'El valor de tu marca.'], 0,
     'Te permite pagar materiales y gastos antes de que entre la plata de las ventas.',
     'Revisá la tarjeta.', 'Capital de trabajo'),
  TF('Un emprendimiento que vende bien no puede quedarse sin plata.', False,
     'Puede pasar: si cobra tarde y no tiene capital de trabajo, se queda sin plata para pagar.',
     'Revisá la última frase de la tarjeta.', 'Capital de trabajo'),

  C('Cobrar a tiempo',
    'Cobrar a tiempo es tan importante como vender:\n\n'
    '- Acordá por escrito **cuándo** te pagan.\n'
    '- Pedí una **seña** antes de empezar los trabajos grandes.\n'
    '- Ofrecé medios de pago que acrediten rápido, como transferencias o QR.\n\n'
    'Si pedís una seña del 30 % en un trabajo de $500.000, cobrás $150.000 antes de empezar.',
    facts=[('500000 * 30 // 100', '150000')]),
  NU('Te encargan un trabajo de $800.000 y pedís una seña del 40 %. ¿Cuánto cobrás antes de empezar?', 320000,
     '$800.000 × 40 ÷ 100 = $320.000.',
     'Calculá el 40 %.', 'Cobrar a tiempo', unit='$', calc='800000 * 40 / 100'),
  OR('Ordená los pasos de un trabajo grande, cuidando el cobro.',
     ['Acordás el precio y la fecha de pago por escrito.', 'Cobrás la seña.', 'Hacés el trabajo.', 'Cobrás el resto al entregar.'],
     'Con el acuerdo escrito y la seña, empezás el trabajo con menos riesgo.',
     'Lo primero es acordar.', 'Cobrar a tiempo'),

  C('Separar las cuentas',
    'Usá una cuenta para el emprendimiento y otra para tus gastos personales. Si las mezclás, no sabés si el negocio gana o pierde.\n\n'
    'Pagate un **sueldo fijo** desde la cuenta del negocio a tu cuenta personal, en lugar de sacar plata cuando la necesitás.\n\n'
    'Y guardá aparte lo que vas a tener que pagar de impuestos, como la cuota del monotributo.'),
  CH('¿Por qué conviene separar la cuenta del emprendimiento de la personal?',
     ['Para saber si el negocio gana o pierde.', 'Para pagar más impuestos.', 'Porque hay que tener diez cuentas.'], 0,
     'Con todo mezclado, no podés ver los números reales del negocio.',
     'Revisá la tarjeta.', 'Separar las cuentas'),
  CH('¿Cómo conviene sacar plata del negocio para vos?',
     ['Con un sueldo fijo, de la cuenta del negocio a la tuya.', 'Cada vez que necesitás algo.', 'Nunca.'], 0,
     'Un sueldo fijo ordena tus finanzas y las del negocio.',
     'Revisá la tarjeta.', 'Separar las cuentas'),
  ],
  [
  CH('¿Qué muestra el flujo de fondos?',
     ['Cuándo entra y cuándo sale la plata.', 'Solo cuánto ganás en el año.', 'El precio de tus productos.'], 0,
     'Te avisa antes de que te falte plata para pagar.',
     'Revisá la primera tarjeta.', 'Flujo de fondos'),
  NU('En marzo entran $900.000 y salen $700.000. ¿Cuánto te sobra ese mes?', 200000,
     '$900.000 − $700.000 = $200.000.',
     'Restá lo que sale a lo que entra.', 'Flujo de fondos', unit='$', calc='900000 - 700000'),
  CH('Tus gastos son de $300.000 por mes y te pagan a 60 días. ¿Cuánto capital de trabajo necesitás, como mínimo?',
     ['$600.000', '$300.000', '$60.000'], 0,
     'Tenés que cubrir dos meses de gastos hasta cobrar: $300.000 × 2 = $600.000.',
     '60 días son dos meses.', 'Capital de trabajo', calc='300000 * 2'),
  CH('¿Por qué muchos emprendimientos que venden bien cierran igual?',
     ['Porque se quedan sin capital de trabajo.', 'Porque venden demasiado.', 'Porque tienen muchos clientes.'], 0,
     'Sin plata para funcionar mientras esperan cobrar, no pueden pagar.',
     'Revisá la última frase de la tarjeta.', 'Capital de trabajo'),
  CH('¿Para qué sirve pedir una seña?',
     ['Para cobrar una parte antes de empezar y cubrir los materiales.', 'Para cobrar dos veces.', 'Para no tener que hacer el trabajo.'], 0,
     'La seña te da plata para empezar y compromete al cliente.',
     'Se cobra antes de empezar.', 'Cobrar a tiempo'),
  TF('Conviene acordar por escrito cuándo te van a pagar.', True,
     'Es así: un acuerdo escrito evita malentendidos y te ayuda a reclamar.',
     'Revisá la lista de la tarjeta.', 'Cobrar a tiempo'),
  CH('Mezclás la plata del negocio con la tuya. ¿Qué problema trae?',
     ['No sabés si el negocio gana o pierde.', 'Ninguno.', 'El negocio gana más.'], 0,
     'Con todo mezclado, los gastos personales parecen del negocio, y al revés.',
     'Revisá la tarjeta.', 'Separar las cuentas'),
  CH('¿Qué conviene guardar aparte en la cuenta del negocio?',
     ['Lo que vas a tener que pagar de impuestos.', 'Nada.', 'La plata de tus vacaciones.'], 0,
     'Así, cuando vence la cuota o el impuesto, la plata ya está.',
     'Revisá la última frase de la tarjeta.', 'Separar las cuentas'),
  ])


L9 = L('fi4-09', 'Crecer en orden',
  'Formalizás tu emprendimiento, elegís cómo financiarte, reinvertís parte de la ganancia y sabés cuándo conviene contratar.',
  ['Formalizarte', 'Financiarte', 'Reinvertir', 'Cuándo contratar'],
  [
  C('Formalizarte',
    'Formalizar tu emprendimiento te abre puertas: podés facturar, venderles a empresas, tener obra social y sumar aportes para tu jubilación.\n\n'
    'Para empezar, lo más común es el **monotributo**, que se tramita en ARCA. Si crecés mucho, pasás al régimen general o armás una sociedad.\n\n'
    'Además, según tu actividad, puede hacer falta una habilitación del municipio.'),
  CH('¿Qué ganás si formalizás tu emprendimiento?',
     ['Poder facturar, tener obra social y sumar aportes.', 'No pagar nunca impuestos.', 'Nada.'], 0,
     'Formalizarte te permite crecer: facturar, venderles a empresas y estar cubierto.',
     'Revisá la primera frase de la tarjeta.', 'Formalizarte'),
  CH('¿Dónde se tramita el monotributo?',
     ['En ARCA.', 'En el banco.', 'En la CNV.'], 0,
     'ARCA es el organismo de los impuestos nacionales, antes llamado AFIP.',
     'Es el organismo de los impuestos.', 'Formalizarte'),

  C('Financiarte',
    'Para crecer, a veces hace falta plata. Las opciones, de menos a más riesgo:\n\n'
    '- **Tus ahorros** y lo que gana el negocio.\n'
    '- **Créditos para emprendedores**, de bancos o programas públicos, que suelen tener mejores tasas.\n'
    '- **Préstamos personales o la tarjeta**, que son caros.\n\n'
    'Antes de endeudarte, hacé la cuenta: lo que vas a ganar con la inversión tiene que ser más que lo que te cuesta el crédito. Si un horno de $2.000.000 te deja $250.000 más por mes, se paga en 8 meses.',
    facts=[('2000000 // 250000', '8')]),
  NU('Una máquina cuesta $1.800.000 y te deja $300.000 más de ganancia por mes. ¿En cuántos meses se paga?', 6,
     '$1.800.000 ÷ $300.000 = 6 meses.',
     'Dividí lo que cuesta por lo que te deja por mes.', 'Financiarte', calc='1800000 / 300000'),
  CH('Querés comprar una máquina con un crédito. ¿Qué tiene que pasar para que convenga?',
     ['Que lo que vas a ganar con la máquina sea más que lo que cuesta el crédito.', 'Que el crédito sea muy largo.', 'Nada: siempre conviene.'], 0,
     'Si el crédito cuesta más de lo que te deja la máquina, perdés plata.',
     'Revisá la cuenta de la tarjeta.', 'Financiarte'),

  C('Reinvertir',
    '**Reinvertir** es usar parte de la ganancia para hacer crecer el negocio: más materiales, mejores herramientas, publicidad o aprender.\n\n'
    'Una forma de ordenarlo: de lo que gana el negocio, una parte para tu sueldo, una para los impuestos, una para un fondo de reserva del negocio y otra para reinvertir.\n\n'
    'Si el negocio ganó $1.000.000 este mes y reinvertís el 20 %, son $200.000.',
    facts=[('1000000 * 20 // 100', '200000')]),
  NU('Tu negocio ganó $1.500.000 este mes y decidís reinvertir el 15 %. ¿Cuánto reinvertís?', 225000,
     '$1.500.000 × 15 ÷ 100 = $225.000.',
     'Calculá el 15 %.', 'Reinvertir', unit='$', calc='1500000 * 15 / 100'),
  TF('Reinvertir es usar parte de la ganancia para hacer crecer el negocio.', True,
     'Es así: más materiales, mejores herramientas, publicidad o aprender.',
     'Revisá la tarjeta.', 'Reinvertir'),

  C('Cuándo contratar',
    'Contratar a alguien puede ayudarte a crecer, pero es un **costo fijo** grande.\n\n'
    'Antes de contratar, mirá si:\n\n'
    '- Tenés más trabajo del que podés hacer, de forma **sostenida**, no solo un mes.\n'
    '- El margen del negocio alcanza para pagar el sueldo, las cargas sociales y el seguro.\n'
    '- Lo que vas a hacer con ese tiempo libre genera más plata.\n\n'
    'Contratá en regla: un empleado sin registrar te expone a juicios y multas.'),
  CH('Tuviste un mes con mucho trabajo, pero los demás fueron normales. ¿Conviene contratar a alguien fijo?',
     ['Todavía no: tiene que ser algo sostenido.', 'Sí, ya mismo.', 'Sí, sin registrarlo.'], 0,
     'Un empleado es un costo fijo de todos los meses. Un pico de un mes no alcanza.',
     'Revisá la lista de la tarjeta.', 'Cuándo contratar'),
  CH('¿Qué riesgo tiene contratar a alguien sin registrar?',
     ['Juicios y multas.', 'Ninguno.', 'Que pagues menos impuestos sin problema.'], 0,
     'Contratar en regla te protege a vos y a quien trabaja con vos.',
     'Revisá la última frase de la tarjeta.', 'Cuándo contratar'),
  ],
  [
  CH('Querés venderle a una empresa grande. ¿Qué te suelen pedir?',
     ['Que puedas facturar.', 'Que tengas muchos seguidores.', 'Nada.'], 0,
     'Las empresas necesitan una factura para registrar la compra.',
     'Pensá en formalizarte.', 'Formalizarte'),
  CH('Según tu actividad, ¿qué más puede hacer falta además del monotributo?',
     ['Una habilitación del municipio.', 'Un título universitario.', 'Un permiso de la CNV.'], 0,
     'Algunas actividades, como un local de comida, necesitan habilitación municipal.',
     'Revisá la última frase de la tarjeta.', 'Formalizarte'),
  OR('Ordená estas formas de financiarte, de menos riesgo a más riesgo.',
     ['Tus ahorros y lo que gana el negocio.', 'Un crédito para emprendedores.', 'Un préstamo personal o la tarjeta.'],
     'Lo propio no te endeuda. Los créditos para emprendedores suelen ser más baratos que la tarjeta.',
     'Lo más caro es la tarjeta.', 'Financiarte'),
  NU('Un horno cuesta $2.400.000 y te deja $400.000 más por mes. ¿En cuántos meses se paga?', 6,
     '$2.400.000 ÷ $400.000 = 6 meses.',
     'Dividí lo que cuesta por lo que te deja por mes.', 'Financiarte', calc='2400000 / 400000'),
  CH('¿En qué partes conviene dividir lo que gana el negocio?',
     ['Tu sueldo, los impuestos, un fondo de reserva y lo que reinvertís.', 'Todo para gastos personales.', 'Todo para publicidad.'], 0,
     'Así cubrís tus gastos, cumplís con los impuestos, te protegés y crecés.',
     'Revisá la tarjeta.', 'Reinvertir'),
  CH('El negocio ganó $2.000.000 y reinvertís el 25 %. ¿Cuánto reinvertís?',
     ['$500.000', '$250.000', '$2.000.000'], 0,
     '$2.000.000 × 25 ÷ 100 = $500.000.',
     'Calculá el 25 %.', 'Reinvertir', calc='2000000 * 25 / 100'),
  TF('Un empleado es un costo fijo del negocio.', True,
     'Es así: el sueldo se paga todos los meses, vendas mucho o poco.',
     'Revisá la tarjeta.', 'Cuándo contratar'),
  CH('Antes de contratar, ¿qué tiene que poder pagar el margen del negocio?',
     ['El sueldo, las cargas sociales y el seguro.', 'Solo el sueldo.', 'Nada: lo paga el Estado.'], 0,
     'Un empleado cuesta más que su sueldo: también hay cargas sociales y seguro.',
     'Revisá la lista de la tarjeta.', 'Cuándo contratar'),
  ])

LESSONS = [L7, L8, L9]
