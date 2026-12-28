"""Finanzas personales, Experto. Unidad 1: Metas grandes.

Los números van como se escriben en la Argentina: $45.000, 12,5 %. Cada cuenta de una tarjeta va en facts,
y cada ejercicio con números lleva calc para que construir.py rehaga la cuenta.
"""
from autor import *

UNIT = 'Metas grandes'

L1 = L('fi4-01', 'Tu patrimonio y tu plan',
  'Separás activos y pasivos, calculás tu patrimonio neto, escribís metas medibles y armás un plan a 1, 5 y 10 años.',
  ['Activos y pasivos', 'El patrimonio neto', 'Metas medibles', 'Un plan a 1, 5 y 10 años'],
  [
  C('Activos y pasivos',
    'Para saber dónde estás parado, hacé una lista de todo lo que tenés y de todo lo que debés:\n\n'
    '- **Activos**: lo que tenés. Tus ahorros, tus inversiones, tu auto, tu casa.\n'
    '- **Pasivos**: lo que debés. Préstamos, el saldo de la tarjeta, deudas con otras personas.\n\n'
    'Algunos activos te generan ingresos, como una inversión o un departamento alquilado. Otros te generan gastos, como un auto.'),
  CL('Clasificá cada cosa: ¿es un activo o un pasivo?', ['Activo', 'Pasivo'],
     [('Tus ahorros en el banco', 0), ('Un fondo común de inversión', 0), ('Tu auto', 0), ('El saldo de la tarjeta', 1), ('Un préstamo personal', 1)],
     'Los activos son lo que tenés, y los pasivos, lo que debés.',
     '¿Qué tenés y qué debés?', 'Activos y pasivos'),
  CH('¿Qué es un pasivo?',
     ['Algo que debés, como un préstamo.', 'Algo que tenés, como tus ahorros.', 'Un ingreso que cobrás todos los meses.'], 0,
     'Los pasivos son tus deudas: préstamos, el saldo de la tarjeta y lo que le debés a otras personas.',
     'Es lo contrario de un activo.', 'Activos y pasivos'),

  C('El patrimonio neto',
    'Tu **patrimonio neto** es lo que tenés menos lo que debés:\n\n'
    '**patrimonio neto = activos − pasivos**\n\n'
    'Si tenés $1.500.000 de ahorros y un auto que vale $3.500.000, tus activos suman $5.000.000. Si debés un préstamo de $1.000.000 y $200.000 de tarjeta, tus pasivos son $1.200.000. Tu patrimonio neto es de $3.800.000.\n\n'
    'Calculalo una vez por año: lo importante es que crezca.',
    facts=[('1500000 + 3500000', '5000000'), ('1000000 + 200000', '1200000'), ('5000000 - 1200000', '3800000')]),
  NU('Tus activos suman $2.400.000 y tus pasivos, $900.000. ¿Cuál es tu patrimonio neto?', 1500000,
     '$2.400.000 − $900.000 = $1.500.000.',
     'Restá los pasivos a los activos.', 'Patrimonio neto', unit='$', calc='2400000 - 900000'),
  CH('¿Qué significa que tu patrimonio neto sea negativo?',
     ['Que debés más de lo que tenés.', 'Que tenés muchos ahorros.', 'Que no tenés deudas.'], 0,
     'Si los pasivos son más que los activos, la resta da negativa: debés más de lo que tenés.',
     'Pensá en la resta.', 'Patrimonio neto'),

  C('Metas medibles',
    'Una meta sirve si es **medible**: dice qué querés, cuánto cuesta y para cuándo.\n\n'
    '"Quiero viajar" no es una meta medible. "Quiero juntar $1.800.000 para viajar en 12 meses" sí: sabés que tenés que ahorrar $150.000 por mes.\n\n'
    'Con la meta escrita, podés medir si vas bien y ajustar a tiempo.',
    facts=[('1800000 // 12', '150000')]),
  NU('Querés juntar $2.400.000 para un auto en 20 meses. ¿Cuánto tenés que ahorrar por mes?', 120000,
     '$2.400.000 ÷ 20 = $120.000 por mes.',
     'Dividí el total por los meses.', 'Metas medibles', unit='$', calc='2400000 / 20'),
  CH('¿Cuál de estas metas es medible?',
     ['Juntar $600.000 para un curso en 6 meses.', 'Ahorrar más.', 'Tener una vida mejor.'], 0,
     'Dice qué querés, cuánto cuesta y para cuándo. Las otras no se pueden medir.',
     '¿Cuál dice cuánto y para cuándo?', 'Metas medibles'),

  C('Un plan a 1, 5 y 10 años',
    'Con tus metas, armá un plan en tres plazos:\n\n'
    '- **1 año**: el fondo de emergencia, salir de las deudas caras, ordenar el presupuesto.\n'
    '- **5 años**: metas como el anticipo de una casa, un auto o tus estudios.\n'
    '- **10 años o más**: la casa, el retiro, más libertad para elegir.\n\n'
    'Cada plazo usa inversiones distintas, según el horizonte. Y revisá el plan una vez por año.'),
  MA('Uní cada meta con el plazo que suele tener.',
     [['El fondo de emergencia', 'El primer año'], ['El anticipo de una casa', 'Unos cinco años'], ['El retiro', 'Diez años o más']],
     'Lo urgente va en el primer año. Las metas grandes, a cinco o diez años.',
     'El retiro es lo más lejano.', 'Plan'),
  TF('Conviene revisar tu plan financiero una vez por año.', True,
     'Es así: tu situación y tus metas cambian, y el plan tiene que acompañar esos cambios.',
     'Revisá la última frase de la tarjeta.', 'Plan'),
  ],
  [
  CH('¿Cuál de estas cosas es un activo?',
     ['Tus ahorros en un fondo común de inversión.', 'El saldo de la tarjeta.', 'Un préstamo personal.'], 0,
     'Los ahorros son algo que tenés. La tarjeta y el préstamo son deudas.',
     'Un activo es algo que tenés.', 'Activos y pasivos'),
  CH('¿Qué activo te genera ingresos?',
     ['Un departamento que alquilás.', 'Un auto que usás para pasear.', 'Un televisor.'], 0,
     'El departamento alquilado te deja plata todos los meses. El auto y el televisor te generan gastos.',
     '¿Cuál te deja plata?', 'Activos y pasivos'),
  NU('Tenés $800.000 ahorrados y una moto que vale $1.200.000, y debés $500.000. ¿Cuál es tu patrimonio neto?', 1500000,
     'Tus activos suman $2.000.000. Menos $500.000 de deudas, tu patrimonio neto es de $1.500.000.',
     'Sumá los activos y restá lo que debés.', 'Patrimonio neto', unit='$', calc='800000 + 1200000 - 500000'),
  CH('¿Cada cuánto conviene calcular tu patrimonio neto?',
     ['Una vez por año, para ver si crece.', 'Nunca.', 'Cada hora.'], 0,
     'Calcularlo una vez por año te muestra si vas en la dirección que querés.',
     'Revisá la tarjeta.', 'Patrimonio neto'),
  CH('¿Qué tiene que decir una meta medible?',
     ['Qué querés, cuánto cuesta y para cuándo.', 'Solo lo que querés.', 'Lo que tiene otra persona.'], 0,
     'Con esos tres datos sabés cuánto ahorrar por mes y podés medir si vas bien.',
     'Son tres datos.', 'Metas medibles'),
  NU('Querés juntar $900.000 en 6 meses. ¿Cuánto tenés que ahorrar por mes?', 150000,
     '$900.000 ÷ 6 = $150.000 por mes.',
     'Dividí el total por los meses.', 'Metas medibles', unit='$', calc='900000 / 6'),
  CH('Querés juntar el anticipo de una casa en 5 años. ¿Qué inversiones conviene mirar?',
     ['Unas de riesgo moderado, según tu perfil.', 'Ninguna: mejor dejar la plata sin invertir.', 'Las de mayor riesgo, con un préstamo.'], 0,
     'Cinco años es un plazo medio: permite algo de riesgo, pero no todo.',
     'Pensá en el horizonte.', 'Plan'),
  CH('¿Qué va, en general, en el plan del primer año?',
     ['El fondo de emergencia y salir de las deudas caras.', 'Comprar la casa.', 'Jubilarte.'], 0,
     'El primer año es para la base: sin ella, las metas grandes no se sostienen.',
     'Es lo más urgente.', 'Plan'),
  ])


L2 = L('fi4-02', 'La vivienda',
  'Comparás alquilar y comprar, leés un contrato de alquiler, entendés el crédito hipotecario y calculás el anticipo y los gastos.',
  ['Alquilar o comprar', 'El contrato de alquiler', 'El crédito hipotecario', 'El anticipo y los gastos'],
  [
  C('Alquilar o comprar',
    'Comprar una casa no siempre conviene más que alquilar. Para compararlo, hacé la cuenta:\n\n'
    '- Alquilando, pagás el alquiler y podés invertir lo que no pusiste en la casa.\n'
    '- Comprando, no pagás alquiler, pero ponés el anticipo y pagás la cuota del crédito, los impuestos y el mantenimiento.\n\n'
    'Por ejemplo, si un departamento vale US$100.000 y se alquila por US$400 por mes, el alquiler del año es de US$4.800: el 4,8 % de su precio.\n\n'
    'Además de la plata, pesan otras cosas: comprar te da estabilidad, y alquilar te deja mudarte más fácil.',
    facts=[('400 * 12', '4800'), ('4800 * 100 / 100000', '4.8')]),
  CL('Clasificá cada cosa: ¿es una ventaja de alquilar o de comprar?', ['Alquilar', 'Comprar'],
     [('Te podés mudar más fácil', 0), ('No ponés un anticipo grande', 0), ('No pagás alquiler', 1), ('Tenés más estabilidad', 1)],
     'Alquilar te da flexibilidad y no te pide un anticipo. Comprar te da estabilidad y te ahorra el alquiler.',
     '¿Qué te da cada opción?', 'Alquilar o comprar'),
  NU('Un departamento se alquila por US$500 por mes. ¿Cuánto es el alquiler de un año, en dólares?', 6000,
     'US$500 × 12 = US$6.000 por año.',
     'Multiplicá por 12.', 'Alquilar o comprar', unit='US$', calc='500 * 12'),

  C('El contrato de alquiler',
    'Desde fines de 2023, en los contratos de alquiler las partes acuerdan libremente el **plazo**, la **moneda** y **cómo se actualiza** el precio.\n\n'
    'Por eso, antes de firmar, leé con atención:\n\n'
    '- Cada cuánto aumenta y con qué índice.\n'
    '- Cuánto dura y qué pasa si te vas antes.\n'
    '- El depósito, las expensas y quién paga los arreglos.\n\n'
    'Un alquiler de $500.000 que aumenta un 10 % pasa a $550.000.',
    facts=[('500000 * 110 // 100', '550000')]),
  CH('Desde fines de 2023, ¿cómo se definen el plazo, la moneda y la actualización de un alquiler?',
     ['Los acuerdan libremente las partes.', 'Los fija el Banco Central.', 'Son iguales para todos los contratos.'], 0,
     'Como cada contrato puede ser distinto, es clave leerlo antes de firmar.',
     'Revisá la primera frase de la tarjeta.', 'Contrato de alquiler'),
  NU('Pagás un alquiler de $450.000 y el contrato dice que aumenta un 12 % cada cuatro meses. ¿Cuánto vas a pagar después del primer aumento?', 504000,
     '$450.000 × 1,12 = $504.000.',
     'Sumale el 12 %.', 'Contrato de alquiler', unit='$', calc='450000 * 112 / 100'),

  C('El crédito hipotecario',
    'Un **crédito hipotecario** es un préstamo para comprar una vivienda, que queda como garantía: si no pagás, el banco puede rematarla.\n\n'
    'En la Argentina, los más comunes son los **créditos UVA**: la deuda se ajusta por inflación, y la cuota también. Se pagan en 20 o 30 años, y los bancos piden que la cuota no pase de una parte de los ingresos del hogar, en general entre el 25 % y el 30 %. Con ingresos de $2.000.000 por mes y un tope del 25 %, la cuota no puede pasar de $500.000.\n\n'
    '> **Ojo:** si tu sueldo sube menos que la inflación, la cuota pesa cada vez más.',
    facts=[('2000000 * 25 // 100', '500000')]),
  NU('Los ingresos de tu hogar son de $1.600.000 por mes y el banco acepta una cuota de hasta el 25 %. ¿Cuál es la cuota máxima?', 400000,
     '$1.600.000 × 25 ÷ 100 = $400.000.',
     'Calculá el 25 %.', 'Crédito hipotecario', unit='$', calc='1600000 * 25 / 100'),
  TF('En un crédito UVA, la cuota se ajusta por la inflación.', True,
     'Es así: la deuda está en UVA, que sigue a la inflación, así que la cuota en pesos también sube.',
     'Revisá la tarjeta.', 'Crédito hipotecario'),

  C('El anticipo y los gastos',
    'Los bancos suelen prestar hasta el 75 % o el 80 % del valor de la vivienda. El resto, el **anticipo**, lo ponés vos.\n\n'
    'Y hay **gastos**: la escritura, los impuestos, la comisión inmobiliaria y la tasación. Pueden sumar entre el 6 % y el 10 % del precio.\n\n'
    'Para una casa de US$80.000 con un anticipo del 25 %, necesitás US$20.000, más unos US$6.400 de gastos si son del 8 %: US$26.400 en total.',
    facts=[('80000 * 25 // 100', '20000'), ('80000 * 8 // 100', '6400'), ('20000 + 6400', '26400')]),
  CH('Una casa vale US$60.000 y el banco presta el 75 %. ¿Cuánto es el anticipo?',
     ['US$15.000', 'US$45.000', 'US$60.000'], 0,
     'El anticipo es el 25 % que no presta el banco: US$60.000 × 0,25 = US$15.000.',
     'Si el banco presta el 75 %, vos ponés el 25 %.', 'Anticipo y gastos', calc='60000 * 25 / 100'),
  CH('Además del anticipo, ¿qué más tenés que juntar para comprar una casa con un crédito?',
     ['Los gastos: escritura, impuestos, comisión y tasación.', 'Nada más.', 'El valor completo de la casa.'], 0,
     'Los gastos pueden sumar entre el 6 % y el 10 % del precio, y se pagan aparte.',
     'Revisá la tarjeta.', 'Anticipo y gastos'),
  ],
  [
  CH('¿Qué podés hacer con la plata del anticipo si alquilás en lugar de comprar?',
     ['Invertirla.', 'Nada: la plata desaparece.', 'Pagar el alquiler de toda la vida.'], 0,
     'Si no la ponés en la casa, esa plata puede rendir. Es parte de la cuenta para comparar.',
     'Revisá la tarjeta.', 'Alquilar o comprar'),
  NU('Un departamento vale US$90.000 y se alquila por US$450 por mes. ¿Qué porcentaje de su precio es el alquiler de un año?', 6,
     'El alquiler del año es de US$5.400. US$5.400 ÷ US$90.000 = 0,06: el 6 %.',
     'Calculá el alquiler del año y dividilo por el precio.', 'Alquilar o comprar', unit='%', calc='450 * 12 / 90000 * 100'),
  CH('Antes de firmar un contrato de alquiler, ¿qué conviene leer con atención?',
     ['Cada cuánto aumenta, cuánto dura y quién paga los arreglos.', 'Solo el precio del primer mes.', 'Nada: todos los contratos son iguales.'], 0,
     'Como las condiciones se acuerdan libremente, cada contrato puede ser muy distinto.',
     'Revisá la lista de la tarjeta.', 'Contrato de alquiler'),
  CH('Dos alquileres usan el mismo índice: uno aumenta todos los meses y el otro cada seis meses. ¿Qué cambia para vos?',
     ['Con el de cada seis meses, el precio queda fijo más tiempo, pero los saltos son más grandes.', 'Nada.', 'El de todos los meses nunca aumenta.'], 0,
     'Los dos siguen al mismo índice, pero el de cada seis meses junta los aumentos en un solo salto.',
     'Pensá en cuándo llega cada aumento.', 'Contrato de alquiler'),
  CH('¿Qué pasa si dejás de pagar un crédito hipotecario?',
     ['El banco puede rematar la vivienda.', 'Nada.', 'La deuda se borra.'], 0,
     'La vivienda es la garantía del crédito.',
     'Revisá la primera frase de la tarjeta.', 'Crédito hipotecario'),
  NU('Tu cuota UVA es de $400.000 y la inflación del mes es del 2 %. ¿Cuánto pasa a ser la cuota?', 408000,
     '$400.000 × 1,02 = $408.000.',
     'Sumale el 2 %.', 'Crédito hipotecario', unit='$', calc='400000 * 102 / 100'),
  TF('Para comprar una casa con un crédito, alcanza con juntar el anticipo.', False,
     'Además del anticipo hay gastos de escritura, impuestos, comisión y tasación.',
     'Revisá la tarjeta del anticipo.', 'Anticipo y gastos'),
  CH('Una casa vale US$100.000 y los gastos son del 7 %. ¿Cuánto suman los gastos?',
     ['US$7.000', 'US$93.000', 'US$70.000'], 0,
     'US$100.000 × 7 ÷ 100 = US$7.000.',
     'Calculá el 7 %.', 'Anticipo y gastos', calc='100000 * 7 / 100'),
  ])


L3 = L('fi4-03', 'Tu carrera',
  'Invertís en vos, calculás cuánto vale tu hora, preparás un pedido de aumento y comparás bien antes de cambiar de trabajo.',
  ['Invertir en vos', 'Cuánto vale tu hora', 'Pedir un aumento', 'Cambiar de trabajo'],
  [
  C('Invertir en vos',
    'Tu capacidad de ganar plata suele ser tu activo más grande. **Invertir en vos**, aprendiendo cosas que el mercado valora, puede rendir más que cualquier inversión.\n\n'
    'No siempre cuesta plata: hay cursos gratis y con certificado, como los de este camino. Cuesta tiempo y constancia.\n\n'
    'Si un curso de $300.000 te permite ganar $50.000 más por mes, lo recuperás en 6 meses.',
    facts=[('300000 // 50000', '6')]),
  NU('Un curso cuesta $480.000 y te permite ganar $60.000 más por mes. ¿En cuántos meses lo recuperás?', 8,
     '$480.000 ÷ $60.000 = 8 meses. Desde ahí, todo lo que ganás de más es ganancia.',
     'Dividí lo que cuesta por lo que ganás de más por mes.', 'Invertir en vos', calc='480000 / 60000'),
  CH('¿Por qué tu capacidad de ganar plata suele ser tu activo más grande?',
     ['Porque te genera ingresos durante muchos años.', 'Porque se puede vender en la bolsa.', 'Porque nunca cambia.'], 0,
     'Sumá lo que vas a cobrar en toda tu vida de trabajo: suele ser más que cualquier otro activo.',
     'Pensá en todos los años que vas a trabajar.', 'Invertir en vos'),

  C('Cuánto vale tu hora',
    'Para saber cuánto vale tu hora, dividí lo que cobrás por las horas que le dedicás al trabajo, **contando el viaje**.\n\n'
    'Si cobrás $900.000 netos por mes, trabajás 160 horas y viajás 40, son 200 horas: tu hora vale $4.500.\n\n'
    'Sirve para decidir: una compra de $45.000 te cuesta 10 horas de trabajo.',
    facts=[('160 + 40', '200'), ('900000 // 200', '4500'), ('45000 // 4500', '10')]),
  NU('Cobrás $1.200.000 netos por mes y le dedicás 240 horas al trabajo, con el viaje. ¿Cuánto vale tu hora?', 5000,
     '$1.200.000 ÷ 240 = $5.000 por hora.',
     'Dividí lo que cobrás por las horas.', 'Cuánto vale tu hora', unit='$', calc='1200000 / 240'),
  CH('Tu hora vale $5.000. ¿Cuántas horas de trabajo te cuestan unas zapatillas de $100.000?',
     ['20 horas.', '5 horas.', '100 horas.'], 0,
     '$100.000 ÷ $5.000 = 20 horas de trabajo.',
     'Dividí el precio por lo que vale tu hora.', 'Cuánto vale tu hora', calc='100000 / 5000'),

  C('Pedir un aumento',
    'Para pedir un aumento, preparate:\n\n'
    '- Anotá tus **logros** y lo que sumaste al trabajo.\n'
    '- Averiguá cuánto se paga por un puesto como el tuyo.\n'
    '- Pedí un **monto concreto**, en un buen momento.\n\n'
    'Con inflación, compará tu aumento con la suba de los precios. Si tu sueldo subió un 20 % y los precios un 30 %, tu sueldo compra un 8 % menos que antes.',
    facts=[('round((1 - 1.2 / 1.3) * 100)', '8')]),
  OR('Ordená los pasos para pedir un aumento.',
     ['Anotás tus logros.', 'Averiguás cuánto se paga por tu puesto.', 'Elegís un buen momento.', 'Pedís un monto concreto.'],
     'Primero juntás los argumentos, después elegís el momento y pedís algo concreto.',
     'Lo último es pedir.', 'Pedir un aumento'),
  TF('Si tu sueldo sube menos que la inflación, compra menos que antes.', True,
     'Es así: aunque cobres más pesos, los precios subieron más.',
     'Revisá el ejemplo de la tarjeta.', 'Pedir un aumento'),

  C('Cambiar de trabajo',
    'Antes de cambiar de trabajo, compará todo, no solo el sueldo: el **neto**, la obra social, el viaje, el horario y lo que vas a aprender.\n\n'
    'No renuncies antes de tener el nuevo trabajo confirmado, y tené tu fondo de emergencia armado.\n\n'
    'Si renunciás, no cobrás indemnización, pero sí la **liquidación final**: los días trabajados, las vacaciones no tomadas y la parte del aguinaldo.'),
  CH('Te ofrecen un sueldo un poco más alto, pero con dos horas más de viaje por día. ¿Qué conviene hacer?',
     ['Calcular cuánto vale tu hora, con el viaje, en los dos trabajos.', 'Aceptarlo sin pensar.', 'Rechazarlo sin pensar.'], 0,
     'Con más horas de viaje, tu hora puede valer menos aunque el sueldo sea más alto.',
     'Revisá la tarjeta de cuánto vale tu hora.', 'Cambiar de trabajo'),
  CH('Renunciás a tu trabajo. ¿Qué cobrás?',
     ['La liquidación final: días trabajados, vacaciones no tomadas y la parte del aguinaldo.', 'Una indemnización por despido.', 'Nada.'], 0,
     'La indemnización es para un despido. Si renunciás, cobrás la liquidación final.',
     'Revisá la última frase de la tarjeta.', 'Cambiar de trabajo'),
  ],
  [
  CH('¿Qué conviene aprender para invertir en vos?',
     ['Cosas que el mercado valora y que te sirvan en tu trabajo.', 'Cualquier cosa, mientras sea cara.', 'Nada: después de cierta edad, aprender no sirve.'], 0,
     'Lo que aprendés rinde cuando alguien lo valora y te paga por eso.',
     'Pensá en lo que te pagan.', 'Invertir en vos'),
  NU('Un curso cuesta $200.000 y te permite ganar $40.000 más por mes. ¿En cuántos meses lo recuperás?', 5,
     '$200.000 ÷ $40.000 = 5 meses.',
     'Dividí lo que cuesta por lo que ganás de más por mes.', 'Invertir en vos', calc='200000 / 40000'),
  CH('¿Por qué conviene contar el viaje al calcular cuánto vale tu hora?',
     ['Porque es tiempo que le dedicás al trabajo.', 'Porque te lo pagan aparte.', 'Porque no cambia nada.'], 0,
     'El viaje es tiempo que no podés usar en otra cosa por ir a trabajar.',
     'Es tiempo tuyo.', 'Cuánto vale tu hora'),
  NU('Cobrás $800.000 netos, trabajás 160 horas y viajás 40 por mes. ¿Cuánto vale tu hora?', 4000,
     'Son 200 horas: $800.000 ÷ 200 = $4.000 por hora.',
     'Sumá las horas de trabajo y de viaje.', 'Cuánto vale tu hora', unit='$', calc='800000 / (160 + 40)'),
  CH('¿Qué conviene llevar cuando pedís un aumento?',
     ['Tus logros y cuánto se paga por un puesto como el tuyo.', 'Una queja contra tus compañeros.', 'Nada: se pide sin preparar.'], 0,
     'Los logros y los datos del mercado hacen que tu pedido sea concreto y difícil de rechazar.',
     'Revisá la lista de la tarjeta.', 'Pedir un aumento'),
  CH('Tu sueldo subió un 25 % y los precios también un 25 %. ¿Qué pasó con tu sueldo?',
     ['Compra lo mismo que antes.', 'Compra un 25 % más.', 'Compra un 50 % más.'], 0,
     'Si el sueldo y los precios suben lo mismo, podés comprar lo mismo que antes.',
     'Compará las dos subas.', 'Pedir un aumento'),
  TF('Si renunciás, cobrás la misma indemnización que si te despiden.', False,
     'No: si renunciás no hay indemnización. Cobrás la liquidación final.',
     'Revisá la tarjeta.', 'Cambiar de trabajo'),
  CH('¿Qué conviene tener antes de renunciar a tu trabajo?',
     ['El nuevo trabajo confirmado y el fondo de emergencia armado.', 'Solo ganas de cambiar.', 'Una deuda nueva.'], 0,
     'Así no te quedás sin ingresos en el medio.',
     'Pensá en qué pasa si el cambio tarda.', 'Cambiar de trabajo'),
  ])

LESSONS = [L1, L2, L3]
