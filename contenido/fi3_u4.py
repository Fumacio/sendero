"""Finanzas personales, Avanzado. Unidad 4: Invertir con criterio.

Los números van como se escriben en la Argentina: $45.000, 12,5 %. Cada cuenta de una tarjeta va en facts,
y cada ejercicio con números lleva calc para que construir.py rehaga la cuenta.
"""
from autor import *

UNIT = 'Invertir con criterio'

L10 = L('fi3-10', 'Cómo empezar a invertir',
  'Elegís un ALyC registrado, abrís tu cuenta comitente, calculás las comisiones y empezás de a poco.',
  ['La ALyC', 'La cuenta comitente', 'Las comisiones', 'Empezar de a poco'],
  [
  C('La ALyC',
    'Para comprar bonos, acciones o CEDEARs necesitás un intermediario: un **ALyC**, un agente de liquidación y compensación. Algunos bancos también lo son.\n\n'
    'El ALyC recibe tus órdenes de compra y venta y las lleva al mercado.\n\n'
    'Antes de abrir una cuenta, verificá que esté **registrado en la CNV**: en cnv.gob.ar está la lista de agentes registrados.'),
  CH('¿Qué hace un ALyC?',
     ['Recibe tus órdenes de compra y venta y las lleva al mercado.', 'Te presta plata para tus gastos.', 'Cobra tus impuestos.'], 0,
     'El ALyC es el intermediario entre vos y el mercado.',
     'Es un intermediario.', 'ALyC'),
  CH('Antes de abrir una cuenta en un ALyC, ¿qué conviene verificar?',
     ['Que esté registrado en la CNV.', 'Que tenga muchos seguidores en redes.', 'Que te prometa la ganancia más alta.'], 0,
     'La CNV publica la lista de agentes registrados. Si no está ahí, no le confíes tu plata.',
     'Revisá la última frase de la tarjeta.', 'ALyC'),

  C('La cuenta comitente',
    'En el ALyC abrís una **cuenta comitente**: ahí quedan tus bonos, acciones, CEDEARs y cuotapartes, a tu nombre.\n\n'
    'Se abre en línea, con tu DNI y tu CUIT o CUIL. Para mover plata, la vinculás a una cuenta bancaria **a tu nombre**: la plata solo puede ir y venir entre cuentas tuyas.\n\n'
    'Muchas veces abrirla es gratis, pero revisá si cobran por mantenerla.'),
  OR('Ordená los pasos para empezar a invertir en un ALyC.',
     ['Verificás que el ALyC esté registrado en la CNV.', 'Abrís la cuenta comitente con tu DNI y tu CUIT o CUIL.', 'Hacés el test de perfil del inversor.', 'Transferís plata desde tu cuenta bancaria.', 'Comprás tu primera inversión.'],
     'Primero verificás, después abrís la cuenta y hacés el test, y recién ahí pasás plata e invertís.',
     'Lo primero es verificar.', 'Cuenta comitente'),
  TF('Podés transferir la plata de tu cuenta comitente a la cuenta de otra persona.', False,
     'No: la plata solo puede ir y venir entre la cuenta comitente y cuentas bancarias a tu nombre.',
     'Revisá la tarjeta.', 'Cuenta comitente'),

  C('Las comisiones',
    'Cada vez que comprás o vendés, el ALyC cobra una **comisión**, en general un porcentaje de la operación, más los derechos del mercado y el IVA.\n\n'
    'Con una comisión del 0,5 %, comprar $200.000 te cuesta $1.000 de comisión. Y si después vendés, pagás de nuevo.\n\n'
    'Por eso, comprar y vender todo el tiempo sale caro. Compará las comisiones de varios ALyC antes de elegir.',
    facts=[('200000 * 5 // 1000', '1000')]),
  NU('Comprás $400.000 en acciones y el ALyC cobra una comisión del 0,5 %. ¿Cuánto pagás de comisión?', 2000,
     '$400.000 × 0,5 ÷ 100 = $2.000, más los derechos del mercado y el IVA.',
     'Calculá el 0,5 %.', 'Comisiones', unit='$', calc='400000 * 0.5 / 100'),
  CH('Comprás y vendés acciones todas las semanas. ¿Qué pasa con las comisiones?',
     ['Se acumulan y se comen parte de lo que ganás.', 'No pagás nada si ganás.', 'Te las devuelven a fin de año.'], 0,
     'Cada operación paga comisión. Muchas operaciones, muchas comisiones.',
     'Se paga en cada operación.', 'Comisiones'),

  C('Empezar de a poco',
    'Para empezar a invertir:\n\n'
    '- Primero, tené tu **fondo de emergencia** y tus deudas caras bajo control.\n'
    '- Empezá con un **monto chico** y con instrumentos que entiendas, como un fondo money market.\n'
    '- Invertí **todos los meses** una parte fija: si ponés $30.000 por mes, en un año invertiste $360.000.\n\n'
    '> **Idea clave:** no inviertas en algo que no podrías explicarle a otra persona.',
    facts=[('30000 * 12', '360000')]),
  CL('Clasificá cada paso: ¿va antes o después de empezar a invertir?', ['Antes', 'Después'],
     [('Armar tu fondo de emergencia', 0), ('Pagar las deudas caras', 0),
      ('Invertir una parte fija todos los meses', 1), ('Sumar instrumentos nuevos a medida que aprendés', 1)],
     'Primero, la base: el fondo de emergencia y las deudas caras. Después, invertir de a poco y aprender.',
     '¿Qué tiene que estar listo antes?', 'Empezar de a poco'),
  NU('Invertís $25.000 todos los meses. ¿Cuánto invertiste en un año?', 300000,
     '$25.000 × 12 = $300.000, sin contar lo que rindió.',
     'Multiplicá por 12.', 'Empezar de a poco', unit='$', calc='25000 * 12'),
  ],
  [
  CH('¿Dónde podés ver si un ALyC está registrado?',
     ['En la página de la CNV.', 'En la publicidad del mismo ALyC.', 'En un grupo de mensajes.'], 0,
     'La CNV publica en cnv.gob.ar la lista de agentes registrados.',
     'Es el organismo que los controla.', 'ALyC'),
  CH('¿Para qué necesitás un ALyC?',
     ['Para comprar y vender bonos, acciones y CEDEARs.', 'Para pagar la luz.', 'Para sacar el DNI.'], 0,
     'Sin un intermediario no podés llegar al mercado.',
     'Revisá la primera tarjeta.', 'ALyC'),
  CH('¿Qué queda en tu cuenta comitente?',
     ['Tus bonos, acciones, CEDEARs y cuotapartes, a tu nombre.', 'Los ahorros de otras personas.', 'Tu sueldo.'], 0,
     'La cuenta comitente guarda tus inversiones, a tu nombre.',
     'Revisá la tarjeta de la cuenta comitente.', 'Cuenta comitente'),
  CH('¿Qué necesitás, en general, para abrir una cuenta comitente?',
     ['Tu DNI, tu CUIT o CUIL y una cuenta bancaria a tu nombre.', 'Un garante.', 'Un título universitario.'], 0,
     'Se abre en línea con tus datos y una cuenta bancaria tuya para mover la plata.',
     'Revisá la tarjeta.', 'Cuenta comitente'),
  NU('Vendés acciones por $600.000 y la comisión es del 0,6 %. ¿Cuánto pagás de comisión?', 3600,
     '$600.000 × 0,6 ÷ 100 = $3.600, más los derechos del mercado y el IVA.',
     'Calculá el 0,6 %.', 'Comisiones', unit='$', calc='600000 * 0.6 / 100'),
  CH('¿Por qué conviene comparar las comisiones de varios ALyC?',
     ['Porque se pagan en cada operación y cambian mucho de uno a otro.', 'Porque todos cobran lo mismo.', 'Porque las comisiones te hacen ganar más.'], 0,
     'Una comisión más baja deja más plata invertida en cada operación.',
     'Se pagan siempre.', 'Comisiones'),
  TF('Antes de invertir, conviene tener el fondo de emergencia armado.', True,
     'Es así: si surge una emergencia, no vas a tener que vender tus inversiones en un mal momento.',
     'Revisá la tarjeta de empezar de a poco.', 'Empezar de a poco'),
  CH('Te recomiendan un instrumento que no entendés. ¿Qué conviene hacer?',
     ['No invertir hasta entenderlo.', 'Invertir todos tus ahorros.', 'Pedir un préstamo para invertir más.'], 0,
     'Si no podrías explicarlo, todavía no es para vos.',
     'Revisá la idea clave.', 'Empezar de a poco'),
  ])


L11 = L('fi3-11', 'Estafas de inversión',
  'Reconocés las señales de una estafa de inversión: la ganancia garantizada, el esquema Ponzi y la presión para decidir, y sabés verificar en la CNV.',
  ['Ganancia garantizada', 'El esquema Ponzi', 'Presión para decidir', 'Verificar en la CNV'],
  [
  C('Ganancia garantizada',
    'La señal más clara de una estafa de inversión es una **ganancia alta y garantizada**: "duplicá tu plata en un mes", "ganá un 10 % por semana, sin riesgo".\n\n'
    'Ninguna inversión real puede asegurar ganancias altas. Si rinde mucho, tiene riesgo.\n\n'
    'Un 10 % por semana, reinvertido, convertiría $100.000 en unos $14 millones en un año. Ningún negocio real paga eso.',
    facts=[('round(100000 * 1.1 ** 52 / 1000000)', '14')]),
  CH('Te ofrecen una inversión que garantiza un 5 % por semana, sin riesgo. ¿Qué es lo más probable?',
     ['Que sea una estafa.', 'Que sea una buena inversión.', 'Que sea un plazo fijo.'], 0,
     'Una ganancia alta y garantizada es la señal más clara de una estafa.',
     'No hay ganancia sin riesgo.', 'Ganancia garantizada'),
  NU('Te prometen un 10 % por semana. Si ponés $100.000, ¿cuánto dicen que vas a tener después de 2 semanas, reinvirtiendo?', 121000,
     'Semana 1: $110.000. Semana 2: $110.000 × 1,10 = $121.000. Sigue así hasta que la promesa se cae.',
     'Aplicá el 10 % dos veces.', 'Ganancia garantizada', unit='$', calc='100000 * 1.1 ** 2'),

  C('El esquema Ponzi',
    'En un **esquema Ponzi** no hay ningún negocio detrás: a los primeros inversores se les paga con la plata de los que entran después.\n\n'
    'Al principio paga, y eso le da confianza a la gente, que trae a más personas. Pero cuando deja de entrar plata nueva, se cae, y la mayoría pierde todo.\n\n'
    'Una variante es el **esquema piramidal**: ganás por sumar a otras personas, no por vender algo real.'),
  CH('¿Con qué plata paga un esquema Ponzi a los primeros inversores?',
     ['Con la plata de los que entran después.', 'Con las ganancias de un negocio real.', 'Con los intereses de un plazo fijo.'], 0,
     'No hay negocio: solo pasa plata de los nuevos a los viejos, hasta que se corta.',
     'No hay ningún negocio detrás.', 'Esquema Ponzi'),
  CH('Una inversión te pagó bien los primeros meses, pero nadie sabe explicar de dónde sale la ganancia. ¿Qué puede ser?',
     ['Un esquema Ponzi, que paga con plata nueva hasta que se cae.', 'Un negocio seguro.', 'Una señal para poner más plata.'], 0,
     'Los esquemas Ponzi pagan al principio para ganar confianza. Que pague no prueba que sea real.',
     'Revisá la tarjeta.', 'Esquema Ponzi'),

  C('Presión para decidir',
    'Los estafadores te apuran: "quedan pocos cupos", "es solo por hoy", "no se lo cuentes a nadie".\n\n'
    'También suelen contactarte por redes o por mensajes, usar fotos o videos de famosos que nunca recomendaron nada, y pedirte que transfieras a la cuenta de una persona o en criptomonedas.\n\n'
    '> **Idea clave:** una inversión seria te deja tiempo para pensar y consultar.'),
  CL('Clasificá cada caso: ¿es una señal de alerta o algo normal?', ['Señal de alerta', 'Algo normal'],
     [('Te dicen que es solo por hoy', 0), ('Te piden transferir a la cuenta de una persona', 0), ('Un famoso lo recomienda en un video', 0),
      ('Te dan tiempo para leer el reglamento', 1), ('La entidad está registrada en la CNV', 1)],
     'El apuro, las cuentas de personas y los famosos son señales de estafa. Una entidad seria está registrada y te deja pensar.',
     '¿Qué te presiona o te pide algo raro?', 'Presión para decidir'),
  TF('Si una oferta de inversión dice que quedan pocos cupos, conviene decidir rápido.', False,
     'El apuro es una técnica de los estafadores. Una inversión seria te deja tiempo para pensar.',
     'Revisá la idea clave.', 'Presión para decidir'),

  C('Verificar en la CNV',
    'Antes de invertir, verificá en **cnv.gob.ar** que la entidad esté registrada. La CNV también publica alertas sobre entidades que ofrecen inversiones sin estar autorizadas.\n\n'
    'Si te estafaron:\n\n'
    '- Dejá de mandar plata y juntá las pruebas: mensajes, comprobantes y nombres.\n'
    '- Hacé la denuncia en la policía o en la fiscalía.\n'
    '- Avisale a la CNV.\n\n'
    'Y desconfiá de quien te ofrece recuperar tu plata a cambio de un pago: suele ser otra estafa.'),
  OR('Ordená qué hacer si te estafaron con una inversión.',
     ['Dejás de mandar plata.', 'Juntás las pruebas: mensajes y comprobantes.', 'Hacés la denuncia en la policía o en la fiscalía.', 'Le avisás a la CNV.'],
     'Primero cortás las pérdidas, después juntás las pruebas y con ellas hacés la denuncia.',
     'Lo primero es no perder más.', 'Verificar en la CNV'),
  CH('Alguien te ofrece recuperar la plata que perdiste en una estafa, a cambio de un pago. ¿Qué conviene pensar?',
     ['Que puede ser otra estafa.', 'Que es un servicio oficial.', 'Que es la única salida.'], 0,
     'Es común que las víctimas reciban una segunda estafa con la promesa de recuperar la plata.',
     'Revisá la última frase de la tarjeta.', 'Verificar en la CNV'),
  ],
  [
  CH('¿Por qué una ganancia alta y garantizada es una señal de estafa?',
     ['Porque ninguna inversión real puede asegurar ganancias altas.', 'Porque está prohibido ganar plata.', 'Porque los bancos no pagan intereses.'], 0,
     'Más rendimiento viene con más riesgo, así que nadie puede garantizarlo.',
     'Pensá en el riesgo.', 'Ganancia garantizada'),
  NU('Te prometen un 20 % por mes. Si ponés $50.000, ¿cuánto dicen que vas a tener después de 2 meses, reinvirtiendo?', 72000,
     'Mes 1: $60.000. Mes 2: $60.000 × 1,20 = $72.000. Una promesa así es una señal de estafa.',
     'Aplicá el 20 % dos veces.', 'Ganancia garantizada', unit='$', calc='50000 * 1.2 ** 2'),
  CH('¿Qué pasa con un esquema Ponzi cuando deja de entrar plata nueva?',
     ['Se cae, y la mayoría pierde todo.', 'Sigue pagando igual.', 'Devuelve la plata a todos.'], 0,
     'Sin plata nueva no hay con qué pagar, porque no hay ningún negocio detrás.',
     'Revisá la tarjeta.', 'Esquema Ponzi'),
  CH('Te ofrecen ganar por cada persona que sumes, sin vender nada real. ¿Qué es?',
     ['Un esquema piramidal.', 'Un fondo común de inversión.', 'Un plazo fijo.'], 0,
     'Si ganás por sumar gente y no por vender algo real, es un esquema piramidal.',
     'Revisá la variante de la tarjeta.', 'Esquema Ponzi'),
  CH('Te escriben por redes con una inversión y te piden que no se lo cuentes a nadie. ¿Qué hacés?',
     ['Desconfío: el secreto es una señal de estafa.', 'Invierto rápido antes de que se termine.', 'Les paso mis claves.'], 0,
     'Te piden secreto para que nadie te advierta. Una inversión seria no lo necesita.',
     'Revisá las frases de la tarjeta.', 'Presión para decidir'),
  CH('Ves un video de un famoso que recomienda una inversión con ganancias aseguradas. ¿Qué conviene pensar?',
     ['Que puede ser falso: usan fotos y videos de famosos sin permiso.', 'Que es seguro porque lo dice un famoso.', 'Que hay que invertir ya.'], 0,
     'Los estafadores usan imágenes de famosos, incluso videos falsos. Y nadie puede asegurar ganancias.',
     'Los videos se pueden falsificar.', 'Presión para decidir'),
  TF('La CNV publica alertas sobre entidades que ofrecen inversiones sin estar autorizadas.', True,
     'Es así: antes de invertir, podés revisar esas alertas y la lista de entidades registradas.',
     'Revisá la tarjeta.', 'Verificar en la CNV'),
  CH('Perdiste plata en una estafa de inversión. ¿Qué conviene hacer primero?',
     ['Dejar de mandar plata y juntar las pruebas.', 'Mandar más plata para recuperarla.', 'Borrar todos los mensajes.'], 0,
     'Primero cortás las pérdidas. Las pruebas te sirven para la denuncia.',
     'No pierdas más.', 'Verificar en la CNV'),
  ])


L12 = L('fi3-12', 'El dólar y otras monedas',
  'Entendés el tipo de cambio y la brecha, medís el riesgo cambiario y repartís tus ahorros en monedas.',
  ['El tipo de cambio', 'La brecha', 'El riesgo cambiario', 'Repartir en monedas'],
  [
  C('El tipo de cambio',
    'El **tipo de cambio** dice cuántos pesos cuesta un dólar. Tiene dos precios: el **comprador**, al que el banco te compra dólares, y el **vendedor**, al que te los vende, que es más alto.\n\n'
    'Con un dólar vendedor de $1.250, para comprar US$100 necesitás $125.000.\n\n'
    'Los números de esta lección son de ejemplo: el tipo de cambio cambia todos los días.',
    facts=[('1250 * 100', '125000')]),
  NU('El dólar vendedor está a $1.300. ¿Cuántos pesos necesitás para comprar US$200?', 260000,
     '$1.300 × 200 = $260.000.',
     'Multiplicá el precio por los dólares.', 'Tipo de cambio', unit='$', calc='1300 * 200'),
  CH('¿Qué es el dólar vendedor?',
     ['El precio al que el banco te vende dólares.', 'El precio al que vos le vendés dólares al banco.', 'El precio del dólar en otro país.'], 0,
     'Vendedor es desde el lado del banco: es lo que pagás vos para comprar dólares.',
     'Pensá desde el lado del banco.', 'Tipo de cambio'),

  C('La brecha',
    'En la Argentina hubo épocas con varios tipos de cambio a la vez: el **oficial**, el **MEP**, que se compra en forma legal con bonos, y el **blue**, del mercado informal.\n\n'
    'La **brecha** es la diferencia, en porcentaje, entre dos tipos de cambio. Si el oficial está a $1.000 y otro a $1.200, la brecha es del 20 %.\n\n'
    'El blue no está regulado y tiene riesgos, como billetes falsos o robos.',
    facts=[('(1200 - 1000) * 100 // 1000', '20')]),
  NU('El dólar oficial está a $1.000 y el MEP a $1.150. ¿Cuál es la brecha?', 15,
     'La diferencia es de $150. $150 ÷ $1.000 = 0,15: una brecha del 15 %.',
     'Dividí la diferencia por el oficial.', 'Brecha', unit='%', calc='(1150 - 1000) / 1000 * 100'),
  CH('¿Qué riesgos tiene comprar dólares en el mercado informal?',
     ['Billetes falsos o robos, porque no está regulado.', 'Ninguno.', 'Que te cobren el IVA.'], 0,
     'Al no estar regulado, nadie te protege si algo sale mal.',
     'Revisá la última frase de la tarjeta.', 'Brecha'),

  C('El riesgo cambiario',
    'El **riesgo cambiario** aparece cuando ganás en una moneda y tenés gastos, deudas o ahorros en otra.\n\n'
    'Si debés US$1.000 y el dólar está a $1.000, tu deuda equivale a $1.000.000. Si el dólar sube a $1.300, la misma deuda pasa a $1.300.000, aunque tu sueldo en pesos no cambie.\n\n'
    'Y al revés: si ahorrás en dólares y tus gastos son en pesos, cuando los precios suben más que el dólar, tus ahorros compran menos.',
    facts=[('1000 * 1000', '1000000'), ('1000 * 1300', '1300000')]),
  NU('Debés US$2.000 y el dólar sube de $1.000 a $1.200. ¿Cuántos pesos más necesitás para pagar la deuda?', 400000,
     'Antes eran $2.000.000 y ahora $2.400.000: necesitás $400.000 más.',
     'Calculá cuánto subió cada dólar de la deuda.', 'Riesgo cambiario', unit='$', calc='2000 * (1200 - 1000)'),
  TF('Si ganás en pesos y tenés una deuda en dólares, una suba del dólar hace más pesada tu deuda.', True,
     'Es así: necesitás más pesos para pagar los mismos dólares.',
     'Revisá el ejemplo de la tarjeta.', 'Riesgo cambiario'),

  C('Repartir en monedas',
    'Como con cualquier inversión, conviene no poner todo en una sola moneda:\n\n'
    '- Los **pesos** sirven para tus gastos y tu fondo de emergencia, en algo que rinda.\n'
    '- Los **dólares** pueden proteger una parte de tus ahorros de largo plazo.\n\n'
    'Si tenés $2.000.000 y decidís poner un 30 % en dólares, son $600.000 en dólares y $1.400.000 en pesos.\n\n'
    'Y si ahorrás en dólares, es más seguro tenerlos en una cuenta a tu nombre que en efectivo en tu casa.',
    facts=[('2000000 * 30 // 100', '600000'), ('2000000 - 600000', '1400000')]),
  CH('Tenés $1.000.000 y querés un 40 % en dólares. ¿Cuánto te queda en pesos?',
     ['$600.000', '$400.000', '$1.000.000'], 0,
     'Si el 40 % va a dólares, en pesos queda el 60 %: $600.000.',
     'Calculá el 60 %.', 'Repartir en monedas', calc='1000000 * 60 / 100'),
  CL('Clasificá cada plata: ¿conviene tenerla en pesos o puede ir a dólares?', ['En pesos', 'Puede ir a dólares'],
     [('El alquiler del mes', 0), ('El fondo de emergencia', 0), ('Las compras del supermercado', 0),
      ('Un ahorro de largo plazo', 1), ('Un viaje al exterior dentro de un año', 1)],
     'Lo que gastás en pesos conviene tenerlo en pesos. Los ahorros de largo plazo y los gastos en dólares pueden ir a dólares.',
     '¿En qué moneda vas a gastar cada plata?', 'Repartir en monedas'),
  ],
  [
  CH('¿Qué es el dólar comprador?',
     ['El precio al que el banco te compra dólares.', 'El precio al que el banco te vende dólares.', 'El precio del dólar en el exterior.'], 0,
     'Comprador es desde el lado del banco: es lo que recibís vos cuando vendés tus dólares.',
     'Pensá desde el lado del banco.', 'Tipo de cambio'),
  NU('Tenés US$300 y el dólar comprador está a $1.200. ¿Cuántos pesos recibís si los vendés?', 360000,
     '300 × $1.200 = $360.000.',
     'Multiplicá los dólares por el precio.', 'Tipo de cambio', unit='$', calc='300 * 1200'),
  CH('¿Qué es la brecha cambiaria?',
     ['La diferencia, en porcentaje, entre dos tipos de cambio.', 'El precio del dólar oficial.', 'Una comisión del banco.'], 0,
     'La brecha compara dos tipos de cambio, por ejemplo el oficial y el MEP.',
     'Es una diferencia.', 'Brecha'),
  CH('¿Cómo se compra el dólar MEP?',
     ['En forma legal, a través de un banco o un ALyC, con bonos.', 'En la calle, en efectivo.', 'Solo en el exterior.'], 0,
     'El MEP se compra comprando un bono en pesos y vendiéndolo en dólares, por un banco o un ALyC.',
     'Revisá la tarjeta de la brecha.', 'Brecha'),
  CH('Ganás en pesos y sacaste un préstamo en dólares. ¿Qué riesgo corrés?',
     ['Que el dólar suba y la deuda pese más en pesos.', 'Ninguno.', 'Que te cobren la deuda en euros.'], 0,
     'Tu ingreso queda igual en pesos, pero la deuda sube con el dólar.',
     'Revisá el ejemplo de la tarjeta.', 'Riesgo cambiario'),
  TF('Ahorrar en dólares te protege siempre, aunque tus gastos sean en pesos.', False,
     'No siempre: si los precios en pesos suben más que el dólar, tus ahorros compran menos.',
     'Revisá la última frase de la tarjeta.', 'Riesgo cambiario'),
  CH('¿Por qué conviene repartir tus ahorros en pesos y dólares?',
     ['Para no depender de una sola moneda.', 'Porque los dólares nunca bajan.', 'Porque los pesos no sirven para nada.'], 0,
     'Repartir en monedas también es diversificar.',
     'Es diversificar.', 'Repartir en monedas'),
  CH('Ahorrás en dólares. ¿Dónde es más seguro tenerlos?',
     ['En una cuenta a tu nombre.', 'En efectivo, escondidos en tu casa.', 'Prestados a un desconocido.'], 0,
     'En efectivo corrés el riesgo de robo o de perderlos.',
     'Revisá la última frase de la tarjeta.', 'Repartir en monedas'),
  ])

LESSONS = [L10, L11, L12]
