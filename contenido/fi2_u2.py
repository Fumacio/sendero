"""Finanzas personales, Intermedio. Unidad 2: Tu sueldo.

Los números van como se escriben en la Argentina: $45.000, 12,5 %. Cada cuenta de una tarjeta va en facts,
y cada ejercicio con números lleva calc para que construir.py rehaga la cuenta.
"""
from autor import *

UNIT = 'Tu sueldo'

L4 = L('fi2-04', 'Bruto y neto',
  'Leés tu recibo de sueldo, calculás los aportes y sabés cuánto cobrás de aguinaldo y de vacaciones.',
  ['El recibo de sueldo', 'Los aportes', 'El aguinaldo', 'Las vacaciones'],
  [
  C('El recibo de sueldo',
    'Si trabajás en relación de dependencia, cada mes recibís un **recibo de sueldo**. Ahí figuran:\n\n'
    '- El **sueldo bruto**: lo que ganás antes de los descuentos.\n'
    '- Los **descuentos**: los aportes y otros conceptos.\n'
    '- El **sueldo neto**: lo que cobrás en tu cuenta.\n\n'
    '**neto = bruto − descuentos**\n\n'
    'Si tu bruto es de $1.000.000 y los descuentos suman $170.000, cobrás $830.000. Guardá tus recibos: prueban tu sueldo y tus aportes.',
    facts=[('1000000 - 170000', '830000')]),
  MA('Uní cada parte del recibo con lo que es.',
     [['Sueldo bruto', 'Lo que ganás antes de los descuentos'], ['Descuentos', 'Lo que se resta por aportes y otros conceptos'], ['Sueldo neto', 'Lo que cobrás en tu cuenta']],
     'Del bruto se restan los descuentos, y lo que queda es el neto: lo que te llega a la cuenta.',
     'El neto es lo que te llega.', 'Recibo de sueldo'),
  NU('Tu sueldo bruto es de $950.000 y los descuentos suman $161.500. ¿Cuál es tu sueldo neto?', 788500,
     'Neto = bruto − descuentos: $950.000 − $161.500 = $788.500.',
     'Restá los descuentos al bruto.', 'Recibo de sueldo', unit='$', calc='950000 - 161500'),

  C('Los aportes',
    'De tu sueldo bruto se descuentan los **aportes**:\n\n'
    '- **11 %** para tu jubilación.\n'
    '- **3 %** para el PAMI, la obra social de los jubilados.\n'
    '- **3 %** para tu obra social.\n\n'
    'En total, un **17 %**. Si estás afiliado a un sindicato, puede sumarse la cuota sindical.\n\n'
    'Con un bruto de $800.000, los aportes son $136.000 y el neto, $664.000. Tu empleador, además, paga sus propias **contribuciones**, que no salen de tu sueldo.',
    facts=[('11 + 3 + 3', '17'), ('800000 * 17 // 100', '136000'), ('800000 - 136000', '664000')]),
  NU('Tu sueldo bruto es de $1.200.000. Con aportes del 17 %, ¿cuánto te descuentan?', 204000,
     '$1.200.000 × 17 ÷ 100 = $204.000.',
     'Multiplicá por 17 y dividí por 100.', 'Aportes', unit='$', calc='1200000 * 17 / 100'),
  CH('¿Para qué es el 11 % que te descuentan del sueldo?',
     ['Para tu jubilación.', 'Para el aguinaldo.', 'Para las vacaciones.'], 0,
     'El 11 % va a tu jubilación. El 3 % es para el PAMI y otro 3 %, para tu obra social.',
     'Es el aporte más grande.', 'Aportes'),

  C('El aguinaldo',
    'El **aguinaldo**, o sueldo anual complementario, es un sueldo extra por año que se paga en dos cuotas: una a fin de junio y otra antes del 18 de diciembre.\n\n'
    'Cada cuota es el **50 % del mejor sueldo bruto** del semestre. Si tu mejor sueldo de enero a junio fue de $900.000, la cuota de junio es de $450.000, antes de los descuentos.\n\n'
    'Si trabajaste solo una parte del semestre, cobrás la parte proporcional.',
    facts=[('900000 // 2', '450000')]),
  NU('Tu mejor sueldo bruto del primer semestre fue de $1.100.000. ¿De cuánto es la cuota de junio del aguinaldo, antes de los descuentos?', 550000,
     'La cuota es el 50 % del mejor sueldo del semestre: $1.100.000 ÷ 2 = $550.000.',
     'El 50 % es la mitad.', 'Aguinaldo', unit='$', calc='1100000 / 2'),
  TF('El aguinaldo se cobra en dos cuotas, una en junio y otra en diciembre.', True,
     'Es así: cada cuota es la mitad del mejor sueldo bruto del semestre.',
     'Revisá cuándo se paga.', 'Aguinaldo'),

  C('Las vacaciones',
    'Los días de vacaciones dependen de tu **antigüedad** en el trabajo:\n\n'
    '- Hasta 5 años: 14 días corridos.\n'
    '- De 5 a 10 años: 21 días.\n'
    '- De 10 a 20 años: 28 días.\n'
    '- Más de 20 años: 35 días.\n\n'
    'Las vacaciones se pagan antes de que salgas. Para calcular cuánto vale cada día, el sueldo mensual se divide por **25**, no por 30: por eso cobrás un poco más. Con un sueldo de $750.000, cada día vale $30.000, y 14 días, $420.000.',
    facts=[('750000 // 25', '30000'), ('30000 * 14', '420000')]),
  CH('Trabajás hace 7 años en la misma empresa. ¿Cuántos días de vacaciones te corresponden?',
     ['21 días corridos.', '14 días corridos.', '28 días corridos.', '35 días corridos.'], 0,
     'Con más de 5 y hasta 10 años de antigüedad, te corresponden 21 días corridos.',
     'Fijate en qué escalón están los 7 años.', 'Vacaciones'),
  NU('Tu sueldo es de $1.000.000 y te tomás 14 días de vacaciones. ¿Cuánto cobrás por esos días?', 560000,
     'Cada día vale $1.000.000 ÷ 25 = $40.000, y 14 días, $560.000.',
     'Dividí el sueldo por 25 y multiplicá por los días.', 'Vacaciones', unit='$', calc='1000000 / 25 * 14'),
  ],
  [
  CH('¿Qué es el sueldo neto?',
     ['Lo que cobrás después de los descuentos.', 'Lo que ganás antes de los descuentos.', 'El sueldo más el aguinaldo.'], 0,
     'El neto es lo que te llega a la cuenta: el bruto menos los descuentos.',
     'Es lo que te llega a la cuenta.', 'Recibo de sueldo'),
  FI('Completá la cuenta del recibo.', ['$581.000'], ['$819.000', '$119.000'],
     '$700.000 − $119.000 = $581.000. Si sumaras, te daría $819.000, pero el neto es una resta.',
     'El neto es una resta.', 'Recibo de sueldo',
     text='Bruto $700.000 − descuentos $119.000 = neto de ___', calc='700000 - 119000'),
  MA('Uní cada sueldo bruto con sus aportes del 17 %.',
     [['Bruto de $500.000', '$85.000'], ['Bruto de $1.000.000', '$170.000'], ['Bruto de $1.500.000', '$255.000']],
     'En cada caso, el bruto por 17 y dividido por 100.',
     'Empezá por el de $1.000.000.', 'Aportes', calc=['500000 * 17 / 100', '1000000 * 17 / 100', '1500000 * 17 / 100']),
  CH('¿Quién paga las contribuciones patronales?',
     ['Tu empleador, aparte de tu sueldo.', 'Vos, con tu sueldo neto.', 'Nadie: son voluntarias.'], 0,
     'Las contribuciones las paga tu empleador, además de tu sueldo. Los aportes, en cambio, salen de tu bruto.',
     'No salen de tu sueldo.', 'Aportes'),
  CH('Empezaste a trabajar en abril. ¿Cuánto aguinaldo cobrás en junio?',
     ['La parte proporcional a los meses que trabajaste.', 'Nada, porque no completaste el semestre.', 'Un sueldo entero.'], 0,
     'Si trabajaste solo una parte del semestre, cobrás la parte proporcional.',
     'No trabajaste todo el semestre.', 'Aguinaldo'),
  NU('Tu mejor sueldo bruto del segundo semestre fue de $980.000. ¿De cuánto es la cuota de diciembre del aguinaldo, antes de los descuentos?', 490000,
     '$980.000 ÷ 2 = $490.000.',
     'Es la mitad del mejor sueldo.', 'Aguinaldo', unit='$', calc='980000 / 2'),
  TF('Para calcular las vacaciones, el sueldo mensual se divide por 25.', True,
     'Es así: se divide por 25 y no por 30, y por eso el día de vacaciones vale un poco más que un día común.',
     'Revisá el número de la tarjeta.', 'Vacaciones'),
  NU('Tu sueldo es de $900.000. ¿Cuánto vale un día de vacaciones?', 36000,
     '$900.000 ÷ 25 = $36.000.',
     'Dividí por 25.', 'Vacaciones', unit='$', calc='900000 / 25'),
  ])


L5 = L('fi2-05', 'Trabajar por tu cuenta',
  'Entendés el monotributo, facturás lo que cobrás, separás la plata del trabajo de la tuya y planeás con ingresos que varían.',
  ['El monotributo', 'Facturar', 'Separar el dinero', 'Ingresos que varían'],
  [
  C('El monotributo',
    'El **monotributo** es el régimen simple para quienes trabajan por su cuenta. Te inscribís en la **ARCA**, la ex AFIP, y pagás una cuota mensual que junta tres cosas:\n\n'
    '- El **impuesto integrado**, que reemplaza al IVA y a ganancias.\n'
    '- El **aporte para tu jubilación**.\n'
    '- La **obra social**.\n\n'
    'La cuota depende de tu **categoría**, de la A a la K, que se define sobre todo por lo que facturás por año. Las categorías se revisan dos veces por año.'),
  CL('Clasificá cada cosa: ¿está incluida en la cuota del monotributo?', ['Está incluida', 'No está incluida'],
     [('El impuesto integrado', 0), ('El aporte para tu jubilación', 0), ('La obra social', 0), ('El alquiler de tu local', 1), ('Los materiales que comprás para trabajar', 1)],
     'La cuota junta el impuesto integrado, el aporte jubilatorio y la obra social. Los gastos de tu trabajo los pagás aparte.',
     'Son tres cosas.', 'Monotributo'),
  CH('¿De qué depende, sobre todo, la categoría del monotributo?',
     ['De lo que facturás por año.', 'De tu edad.', 'De cuántos clientes tenés.'], 0,
     'La categoría se define sobre todo por lo que facturás en 12 meses. Cuanto más facturás, más alta la categoría y la cuota.',
     'Es un monto de plata.', 'Monotributo'),

  C('Facturar',
    'Cada vez que cobrás un trabajo o una venta, emitís una **factura**. En el monotributo es la **factura C**, electrónica, y la hacés desde la página o la app de la ARCA.\n\n'
    'Lo que facturás en 12 meses define tu categoría: si te pasás del tope, tenés que subirla.\n\n'
    'Facturar todo te conviene: tus ingresos quedan registrados, y eso te sirve para pedir un crédito, alquilar o demostrar cuánto ganás.'),
  TF('Si sos monotributista, emitís una factura cada vez que cobrás un trabajo o una venta.', True,
     'Es así: cada cobro lleva su factura C, y lo que facturás en el año define tu categoría.',
     'Revisá la tarjeta.', 'Facturar'),
  NU('En los últimos 12 meses facturaste $650.000 por mes. ¿Cuánto facturaste en total?', 7800000,
     '$650.000 × 12 = $7.800.000. Ese total es el que define tu categoría.',
     'Multiplicá por 12.', 'Facturar', unit='$', calc='650000 * 12'),

  C('Separar el dinero',
    'Cuando trabajás por tu cuenta, es fácil mezclar la plata del trabajo con la tuya. Para no perder el control:\n\n'
    '- Tené una **cuenta para el trabajo** y otra para tus gastos personales.\n'
    '- De cada cobro, separá primero la **cuota del monotributo** y los **gastos del trabajo**.\n'
    '- Pagate un **sueldo fijo** cada mes a tu cuenta personal.\n\n'
    'Si en un mes cobrás $1.400.000, separás $90.000 de cuota y $210.000 de gastos, y te quedan $1.100.000.',
    facts=[('1400000 - 90000 - 210000', '1100000')]),
  NU('Este mes cobraste $1.200.000. Separás $85.000 para la cuota del monotributo y $215.000 para gastos del trabajo. ¿Cuánto te queda?', 900000,
     '$1.200.000 − $85.000 − $215.000 = $900.000.',
     'Restá la cuota y los gastos.', 'Separar el dinero', unit='$', calc='1200000 - 85000 - 215000'),
  CH('¿Por qué conviene tener una cuenta para el trabajo y otra para lo personal?',
     ['Para saber cuánto deja tu trabajo y no mezclar los gastos.', 'Porque lo exige el banco.', 'Para pagar menos impuestos.'], 0,
     'Con cuentas separadas ves cuánto entra y sale por el trabajo, y tus gastos personales no se comen la plata de la cuota o de los materiales.',
     'Pensá en qué pasa si todo está junto.', 'Separar el dinero'),

  C('Ingresos que varían',
    'Si tus ingresos cambian mucho de un mes a otro:\n\n'
    '- Armá el presupuesto con un **mes flojo**, no con el mejor.\n'
    '- Mirá el **promedio** de los últimos meses. Si cobraste $900.000, $1.300.000 y $500.000, el promedio es de $900.000.\n'
    '- En los meses buenos, **guardá la diferencia** para cubrir los malos.\n'
    '- Armá un fondo de emergencia más cerca de los **6 meses** de gastos.',
    facts=[('(900000 + 1300000 + 500000) // 3', '900000')]),
  NU('Tus ingresos de los últimos tres meses fueron $700.000, $1.100.000 y $900.000. ¿Cuál es el promedio?', 900000,
     'Sumás los tres, $2.700.000, y dividís por 3: $900.000.',
     'Sumá y dividí por 3.', 'Ingresos que varían', unit='$', calc='(700000 + 1100000 + 900000) / 3'),
  CH('Tus ingresos varían mucho. ¿Con qué mes conviene armar el presupuesto?',
     ['Con un mes flojo.', 'Con el mejor mes del año.', 'Con el mes en que más gastaste.'], 0,
     'Si el presupuesto cierra en un mes flojo, cierra en todos. Lo que sobra en los meses buenos va al ahorro.',
     'Pensá en el peor caso.', 'Ingresos que varían'),
  ],
  [
  CH('¿En qué organismo te inscribís en el monotributo?',
     ['En la ARCA, la ex AFIP.', 'En el Banco Central.', 'En la ANSES.'], 0,
     'El monotributo se tramita en la ARCA, la agencia que reemplazó a la AFIP.',
     'Es la ex AFIP.', 'Monotributo'),
  MA('Uní cada parte de la cuota del monotributo con para qué sirve.',
     [['Impuesto integrado', 'Paga el impuesto de tu actividad'], ['Aporte jubilatorio', 'Suma años para tu jubilación'], ['Obra social', 'Te da cobertura de salud']],
     'La cuota junta las tres cosas en un solo pago por mes.',
     'Empezá por la obra social.', 'Monotributo'),
  CH('¿Qué tipo de factura emite un monotributista?',
     ['La factura C.', 'La factura A.', 'Ninguna.'], 0,
     'Los monotributistas emiten la factura C, electrónica, desde la página o la app de la ARCA.',
     'Revisá la tarjeta de facturar.', 'Facturar'),
  CH('¿Por qué te conviene facturar todo lo que cobrás?',
     ['Porque tus ingresos quedan registrados y te sirven para pedir un crédito o alquilar.', 'Porque así cobrás más.', 'Porque la factura sirve como descuento.'], 0,
     'Lo que facturás demuestra cuánto ganás. Sin facturas, para un banco o un dueño es como si no tuvieras ingresos.',
     '¿Cómo demostrás cuánto ganás?', 'Facturar'),
  NU('Cobraste $950.000 en el mes. Separás $70.000 para la cuota y $180.000 de gastos del trabajo. ¿Cuánto te queda?', 700000,
     '$950.000 − $70.000 − $180.000 = $700.000.',
     'Restá la cuota y los gastos.', 'Separar el dinero', unit='$', calc='950000 - 70000 - 180000'),
  TF('Conviene pagar los gastos personales desde la misma cuenta donde cobrás tu trabajo.', False,
     'Mezclar las dos cosas hace difícil saber cuánto deja tu trabajo. Mejor una cuenta para cada cosa.',
     'Revisá la tarjeta de separar el dinero.', 'Separar el dinero'),
  CH('Tuviste un mes muy bueno. ¿Qué conviene hacer con la diferencia?',
     ['Guardarla para cubrir los meses flojos.', 'Gastarla toda ese mes.', 'Subir tus gastos fijos.'], 0,
     'Con ingresos que varían, lo que sobra en un mes bueno cubre el próximo mes flojo.',
     'Pensá en el mes que viene.', 'Ingresos que varían'),
  NU('Tus ingresos de los últimos 4 meses fueron $600.000, $1.000.000, $800.000 y $1.200.000. ¿Cuál es el promedio?', 900000,
     'Sumás los cuatro, $3.600.000, y dividís por 4: $900.000.',
     'Sumá y dividí por 4.', 'Ingresos que varían', unit='$', calc='(600000 + 1000000 + 800000 + 1200000) / 4'),
  ])


L6 = L('fi2-06', 'Impuestos de todos los días',
  'Calculás el IVA de una compra, ves los impuestos que hay en los precios, entendés ganancias y sabés para qué sirven.',
  ['El IVA', 'Impuestos en el precio', 'Ganancias', 'Para qué sirven'],
  [
  C('El IVA',
    'El **impuesto al valor agregado**, el **IVA**, se paga en casi todo lo que comprás. La tasa general es del **21 %**, y algunos productos, como ciertos alimentos, tienen una más baja, del 10,5 %.\n\n'
    'En un comercio, el IVA ya está **incluido** en el precio. Si algo cuesta $121.000, tiene $21.000 de IVA: sin el impuesto costaría $100.000.\n\n'
    'Para sacar el IVA de un precio, dividís por 1,21.',
    facts=[('121000 * 21 // 121', '21000'), ('121000 * 100 // 121', '100000')]),
  NU('Un producto cuesta $100.000 sin IVA. Con el 21 % de IVA, ¿cuánto pagás?', 121000,
     '$100.000 × 1,21 = $121.000: el precio más $21.000 de IVA.',
     'Sumale el 21 %.', 'IVA', unit='$', calc='100000 * 1.21'),
  CH('¿Cuál es la tasa general del IVA en la Argentina?',
     ['21 %', '10,5 %', '50 %'], 0,
     'La tasa general es del 21 %. Algunos productos tienen una más baja, del 10,5 %.',
     'Es la que se usa en casi todo.', 'IVA'),

  C('Impuestos en el precio',
    'Además del IVA, en muchos precios hay otros impuestos: en la nafta, en las bebidas, en los cigarrillos, en la luz y el gas. También hay impuestos de la provincia y del municipio que el comercio paga y suma a sus costos.\n\n'
    'En muchos tickets ya figura cuánto pagaste de IVA.\n\n'
    '> **Idea clave:** para comparar precios, mirá siempre el **precio final**. Un precio con “+ IVA” va a ser más caro de lo que parece.'),
  CH('Dos negocios venden lo mismo. Uno dice “$10.000 + IVA” y el otro, “$11.500 final”. ¿Cuál es más barato?',
     ['El de $11.500 final.', 'El de $10.000 + IVA.', 'Cuestan lo mismo.'], 0,
     '$10.000 + IVA son $10.000 × 1,21 = $12.100. El de $11.500 final es más barato.',
     'Calculá el precio final del primero.', 'Impuestos en el precio'),
  TF('En el precio que pagás en un comercio ya está incluido el IVA.', True,
     'Es así: en el precio final ya está el IVA. Por eso, para comparar, se mira siempre el precio final.',
     'Revisá la tarjeta del IVA.', 'Impuestos en el precio'),

  C('Ganancias',
    'El **impuesto a las ganancias** se paga sobre lo que ganás en el año.\n\n'
    '- Si trabajás en relación de dependencia, solo lo pagás si tu sueldo supera un **mínimo**, que se actualiza. Te lo descuenta tu empleador en el recibo.\n'
    '- Podés pagar menos si informás tus **deducciones**, como el alquiler de tu casa, la prepaga o los hijos, en el sistema SiRADIG de la ARCA.\n'
    '- Si sos monotributista, no lo pagás aparte: el impuesto integrado lo reemplaza, igual que al IVA.'),
  CH('Trabajás en relación de dependencia y tu sueldo no llega al mínimo de ganancias. ¿Qué pasa?',
     ['No pagás el impuesto a las ganancias.', 'Lo pagás igual, con una tasa más baja.', 'Te lo descuentan en el aguinaldo.'], 0,
     'Solo se paga si tu sueldo supera el mínimo. Si no llegás, no te descuentan nada por ganancias.',
     'Revisá el mínimo de la tarjeta.', 'Ganancias'),
  CH('¿Qué impuestos reemplaza el monotributo?',
     ['El IVA y ganancias.', 'Solo los impuestos de la provincia.', 'Ninguno.'], 0,
     'El impuesto integrado del monotributo reemplaza al IVA y a ganancias. Por eso es un régimen simple.',
     'Pensá en el impuesto integrado.', 'Ganancias'),

  C('Para qué sirven',
    'Los impuestos pagan lo público: escuelas, hospitales, seguridad, rutas y jubilaciones. Hay de tres niveles:\n\n'
    '- **Nacionales**, como el IVA y ganancias.\n'
    '- **Provinciales**, como ingresos brutos o el inmobiliario.\n'
    '- **Municipales**: las tasas, como la de alumbrado, barrido y limpieza.\n\n'
    'Pagarlos a término evita **recargos**. Si una boleta de $50.000 tiene un recargo del 5 % por pagarla tarde, terminás pagando $52.500.',
    facts=[('50000 * 105 // 100', '52500')]),
  CL('Clasificá cada impuesto: ¿es nacional, provincial o municipal?', ['Nacional', 'Provincial', 'Municipal'],
     [('El IVA', 0), ('Ganancias', 0), ('Ingresos brutos', 1), ('El impuesto inmobiliario', 1), ('La tasa de alumbrado, barrido y limpieza', 2)],
     'El IVA y ganancias son nacionales; ingresos brutos y el inmobiliario, provinciales; las tasas, municipales.',
     'Las tasas son del municipio.', 'Para qué sirven'),
  NU('Pagaste tarde una boleta de $45.000 y te cobraron un recargo del 4 %. ¿Cuánto pagaste en total?', 46800,
     'El recargo es $45.000 × 4 ÷ 100 = $1.800, y en total pagaste $46.800.',
     'Sumale el 4 %.', 'Para qué sirven', unit='$', calc='45000 * 1.04'),
  ],
  [
  NU('Pagaste $242.000 por una heladera, con el 21 % de IVA incluido. ¿Cuál es el precio sin IVA?', 200000,
     'Para sacar el IVA, dividís por 1,21: $242.000 ÷ 1,21 = $200.000.',
     'Dividí por 1,21.', 'IVA', unit='$', calc='242000 / 1.21'),
  FI('Completá el IVA que pagaste.', ['$10.500'], ['$110.500', '$5.000'],
     'El IVA es la diferencia: $60.500 − $50.000 = $10.500.',
     'Restá los dos precios.', 'IVA',
     text='Precio final $60.500, precio sin IVA $50.000. IVA: ___', calc='60500 - 50000'),
  CH('¿Dónde podés ver cuánto IVA pagaste en una compra?',
     ['En el ticket.', 'En la vidriera.', 'En ningún lado.'], 0,
     'En muchos tickets ya figura cuánto pagaste de IVA.',
     'Es el papel que te dan al pagar.', 'Impuestos en el precio'),
  CH('Para comparar dos precios, ¿cuál conviene mirar?',
     ['El precio final, con todos los impuestos.', 'El precio sin IVA.', 'Solo el precio de la primera cuota.'], 0,
     'El precio final es lo que de verdad pagás. Un “+ IVA” suma un 21 % más.',
     'Lo que de verdad pagás.', 'Impuestos en el precio'),
  TF('Si sos empleado y pagás ganancias, te lo descuenta tu empleador del recibo de sueldo.', True,
     'Es así: tu empleador te lo descuenta del sueldo y lo paga por vos.',
     'Revisá la tarjeta de ganancias.', 'Ganancias'),
  CH('¿Qué podés informar en el SiRADIG para pagar menos ganancias?',
     ['Deducciones, como el alquiler de tu casa o los hijos.', 'Tus compras del supermercado.', 'Tus vacaciones.'], 0,
     'Las deducciones, como el alquiler, la prepaga o los hijos, bajan lo que pagás de ganancias.',
     'Se llaman deducciones.', 'Ganancias'),
  CH('¿Para qué sirven los impuestos?',
     ['Para pagar lo público, como escuelas, hospitales y rutas.', 'Para que los bancos ganen más.', 'Para nada.'], 0,
     'Con los impuestos se pagan las escuelas, los hospitales, la seguridad, las rutas y las jubilaciones.',
     'Pensá en lo que es de todos.', 'Para qué sirven'),
  NU('La tasa municipal es de $18.000 por bimestre. ¿Cuánto pagás por año?', 108000,
     'Un año tiene 6 bimestres: $18.000 × 6 = $108.000.',
     'Un bimestre son 2 meses.', 'Para qué sirven', unit='$', calc='18000 * 6'),
  ])

LESSONS = [L4, L5, L6]
