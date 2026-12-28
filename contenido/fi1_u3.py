"""Finanzas personales, Principiante. Unidad 3: Ahorro."""
from autor import *

UNIT = 'Ahorro'

L7 = L('fi1-07', 'Pagate primero',
  'Entendés para qué sirve ahorrar y separás el ahorro apenas cobrás, en vez de esperar a que sobre a fin de mes.',
  ['Para qué ahorrar', 'Pagate primero', 'Ahorro automático', 'Empezar con poco'],
  [
  C('Para qué ahorrar',
    'Ahorrar es guardar hoy una parte de tu ingreso para usarla después. Sirve para tres cosas:\n\n'
    '- **Imprevistos**: un arreglo, un problema de salud, quedarte sin trabajo.\n'
    '- **Metas**: un viaje, una computadora, un curso, una mudanza.\n'
    '- **Tranquilidad**: no depender de la tarjeta ni de un préstamo cuando algo se complica.\n\n'
    'Sin ahorro, cualquier imprevisto se convierte en una deuda.'),
  CH('¿Qué pasa si no tenés ahorro y aparece un imprevisto?',
     ['Probablemente lo pagues con deuda.', 'Se resuelve solo.', 'Lo paga el banco.', 'No pasa nada.'], 0,
     'Si no hay plata guardada, el imprevisto se paga con la tarjeta o con un préstamo: se convierte en deuda.',
     'Revisá la última línea de la tarjeta.', 'Para qué ahorrar'),
  CL('Clasificá cada uso del ahorro: ¿es un imprevisto o una meta?', ['Imprevisto', 'Meta'],
     [('Un arreglo urgente del auto', 0), ('Un problema de salud', 0), ('Quedarte sin trabajo', 0),
      ('Un viaje en vacaciones', 1), ('Una computadora nueva', 1), ('Un curso que querés hacer', 1)],
     'El ahorro sirve para los imprevistos, que no se eligen, y para las metas, que sí se planean. Y en los dos casos te da tranquilidad.',
     '¿Cuáles aparecen sin que los elijas?', 'Para qué ahorrar'),

  C('Pagate primero',
    'La forma más común de ahorrar es esperar a fin de mes y guardar lo que sobra. El problema es que casi nunca sobra.\n\n'
    '**Pagate primero** propone lo contrario: el día que cobrás, antes de gastar en nada más, separás el monto de ahorro. Después vivís con lo que queda.\n\n'
    'Es la misma plata, pero el orden cambia todo: el ahorro deja de depender de lo que sobre.'),
  OR('Ordená lo que hacés con el método pagate primero.',
     ['Cobrás tu ingreso.', 'Separás el ahorro.', 'Gastás lo que queda.'],
     'El ahorro se separa apenas cobrás, antes de empezar a gastar. Por eso se llama pagate primero.',
     'El ahorro no espera a fin de mes.', 'Pagate primero'),
  TF('Con el método pagate primero, ahorrás lo que te sobra a fin de mes.', False,
     'Es al revés: separás el ahorro el día que cobrás, y vivís con lo que queda.',
     'Revisá qué cambia el método.', 'Pagate primero'),

  C('Ahorro automático',
    'La mejor forma de pagarte primero es que no dependa de tu fuerza de voluntad. Muchos bancos y billeteras virtuales permiten **programar una transferencia** automática a otra cuenta el día que cobrás.\n\n'
    'También ayuda tener una cuenta separada solo para el ahorro, para no verlo mezclado con la plata del día a día.\n\n'
    'Lo que no ves, es más difícil de gastar.'),
  CH('¿Por qué conviene que el ahorro sea automático?',
     ['Porque no depende de que te acuerdes ni de tu fuerza de voluntad.', 'Porque el banco te paga más.', 'Porque así no pagás impuestos.', 'Porque es obligatorio.'], 0,
     'Si la transferencia sale sola, el ahorro pasa todos los meses, aunque estés cansado o tentado de gastar.',
     'Pensá en qué cosas fallan cuando hay que hacerlo a mano.', 'Ahorro automático'),
  CH('¿Qué ayuda a no gastar el ahorro sin darte cuenta?',
     ['Tenerlo en una cuenta separada de la del día a día.', 'Tenerlo en la misma cuenta con la que pagás todo.', 'Llevarlo siempre en la billetera.'], 0,
     'Si el ahorro está en otra cuenta, no lo ves mezclado con la plata del día a día. Lo que no ves, es más difícil de gastar.',
     'Pensá en lo que no ves todos los días.', 'Ahorro automático'),

  C('Empezar con poco',
    'No hace falta empezar con un monto grande. Ahorrar el 5 % de tu ingreso ya es un comienzo, y después podés subir de a poco: al 10 %, al 15 %.\n\n'
    'Con un ingreso de $800.000, el 5 % son $40.000 por mes. En un año, sin contar intereses, son $480.000.\n\n'
    'Un truco: cada vez que te aumenten el sueldo, sumá al ahorro una parte del aumento.',
    facts=[('800000 * 5 // 100', '40000'), ('40000 * 12', '480000')]),
  NU('Ahorrás $25.000 por mes. ¿Cuánto juntás en un año, sin contar intereses?', 300000,
     '$25.000 × 12 meses = $300.000.',
     'Un año tiene 12 meses.', 'Empezar con poco', unit='$', calc='25000 * 12'),
  FI('Completá: ahorrás el 5 % de un ingreso de $1.100.000.', ['$55.000'], ['$5.500', '$550.000'],
     '$1.100.000 × 5 ÷ 100 = $55.000.',
     'Multiplicá por 5 y dividí por 100.', 'Empezar con poco',
     text='Cada mes separás ___', calc='1100000 * 5 / 100'),
  ],
  [
  CH('¿Cuándo separás el ahorro con el método pagate primero?',
     ['El mismo día que cobrás, antes de gastar.', 'A fin de mes, con lo que sobra.', 'Cuando aparece un imprevisto.'], 0,
     'Pagate primero cambia el orden: separás el ahorro apenas cobrás y vivís con lo que queda.',
     'El nombre lo dice: primero vos.', 'Pagate primero'),
  CH('¿Cuál es el problema de ahorrar solo lo que sobra a fin de mes?',
     ['Que casi nunca sobra.', 'Que no podés sacarlo después.', 'Que el banco no lo acepta.', 'Que tenés que avisar en el trabajo.'], 0,
     'Los gastos tienden a ocupar toda la plata disponible: si el ahorro queda para el final, casi nunca sobra.',
     'Revisá la tarjeta del método.', 'Pagate primero'),
  FI('Completá cuánto juntás en 6 meses ahorrando $30.000 por mes.', ['$180.000'], ['$36.000', '$360.000'],
     '$30.000 × 6 = $180.000. $360.000 sería un año.',
     'Multiplicá por 6.', 'Empezar con poco',
     text='En 6 meses: ___', calc='30000 * 6'),
  MA('Uní cada porcentaje de ahorro con su monto, para un ingreso de $900.000.',
     [['5 %', '$45.000'], ['10 %', '$90.000'], ['15 %', '$135.000']],
     'El 10 % es la décima parte, $90.000; el 5 % es la mitad de eso y el 15 %, una vez y media.',
     'Empezá por el 10 %.', 'Empezar con poco',
     calc=['900000 * 5 / 100', '900000 * 10 / 100', '900000 * 15 / 100']),
  TF('Para empezar a ahorrar hace falta un ingreso alto.', False,
     'Se puede empezar con un 5 %, o menos. Lo importante es el hábito, y después subir de a poco.',
     'Revisá la última tarjeta.', 'Empezar con poco'),
  CH('Te aumentaron el sueldo. ¿Qué conviene hacer con una parte del aumento?',
     ['Sumarla al ahorro.', 'Gastarla toda en el mes.', 'Pedir un préstamo más grande.', 'No cambiar nada.'], 0,
     'Si sumás una parte del aumento al ahorro, ahorrás más sin sentir que te ajustás.',
     'Revisá el truco de la última tarjeta.', 'Empezar con poco'),
  NU('Ahorrás $50.000 por mes. ¿Cuánto juntás en un año, sin contar intereses?', 600000,
     '$50.000 × 12 meses = $600.000.',
     'Multiplicá por 12.', 'Empezar con poco', unit='$', calc='50000 * 12'),
  OR('Ordená lo que pasa con el ahorro automático.',
     ['Cobrás el sueldo.', 'Sale sola la transferencia a la cuenta de ahorro.', 'Usás el resto para el mes.'],
     'La transferencia sale apenas cobrás, sin que tengas que acordarte. Después usás lo que queda.',
     'La transferencia sale el día que cobrás.', 'Ahorro automático'),
  ])


L8 = L('fi1-08', 'El fondo de emergencia',
  'Armás un fondo para imprevistos: cuánto tiene que tener, dónde guardarlo y cuándo usarlo.',
  ['Qué es un fondo de emergencia', 'Cuánto tiene que tener', 'Dónde guardarlo', 'Cuándo usarlo y cómo reponerlo'],
  [
  C('Qué es',
    'Un **fondo de emergencia** es un ahorro guardado solo para imprevistos: perder el trabajo, un problema de salud, un arreglo urgente de la casa o del auto.\n\n'
    'No es para vacaciones ni para aprovechar una oferta. Su trabajo es estar ahí cuando lo necesites, para que una mala noticia no se convierta en una deuda.'),
  CH('¿Para cuál de estas situaciones es el fondo de emergencia?',
     ['Se rompió la heladera y hay que cambiarla.', 'Hay una oferta de zapatillas.', 'Querés irte de vacaciones.', 'Salió un celular nuevo.'], 0,
     'La heladera rota es urgente, necesaria e inesperada: una emergencia. Las otras son deseos o metas.',
     '¿Cuál no podés postergar?', 'Fondo de emergencia'),
  CL('Clasificá cada gasto: ¿es para el fondo de emergencia o no?', ['Emergencia', 'No es emergencia'],
     [('Te quedaste sin trabajo', 0), ('Se rompió el calefón en invierno', 0), ('Un tratamiento médico urgente', 0),
      ('Una oferta de zapatillas', 1), ('Las vacaciones de verano', 1), ('El celular nuevo que salió', 1)],
     'El fondo es solo para lo urgente, necesario e inesperado. Las ofertas, las vacaciones y el celular nuevo se planean con otras metas.',
     '¿Cuáles no podías prever?', 'Qué es'),

  C('¿Cuánto tiene que tener?',
    'La referencia más usada es juntar entre **3 y 6 meses de tus gastos esenciales**: lo que necesitás para vivir, sin contar los deseos.\n\n'
    'Si tus gastos esenciales son de $600.000 por mes, el fondo tendría que estar entre $1.800.000 y $3.600.000.\n\n'
    'Si tus ingresos son variables o trabajás por tu cuenta, conviene acercarse a los 6 meses.',
    facts=[('600000 * 3', '1800000'), ('600000 * 6', '3600000')]),
  CH('Tus gastos esenciales son de $500.000 por mes. ¿Cuánto tendría que tener tu fondo para cubrir 3 meses?',
     ['$1.500.000', '$3.000.000', '$500.000', '$800.000'], 0,
     '$500.000 × 3 = $1.500.000. $3.000.000 serían 6 meses.',
     'Multiplicá los gastos de un mes por 3.', 'Cuánto juntar', calc='500000 * 3'),
  NU('Tus gastos esenciales son de $700.000 por mes. ¿Cuánto son 6 meses de fondo de emergencia?', 4200000,
     '$700.000 × 6 meses = $4.200.000.',
     'Multiplicá los gastos del mes por 6.', '¿Cuánto?', unit='$', calc='700000 * 6'),

  C('Dónde guardarlo',
    'El lugar donde guardás el fondo tiene que cumplir dos condiciones:\n\n'
    '- **Disponible**: que puedas sacar la plata rápido, en el momento o en un día.\n'
    '- **Seguro**: que no pierda valor de golpe.\n\n'
    'Por eso suele guardarse en una cuenta que pague algún interés y deje retirar la plata cuando quieras, y no en inversiones que pueden bajar justo cuando las necesitás.\n\n'
    'En un país con inflación, conviene que rinda algo: la plata quieta en un cajón pierde poder de compra.'),
  CH('¿Qué es lo más importante del lugar donde guardás el fondo de emergencia?',
     ['Que puedas sacar la plata rápido.', 'Que rinda lo más posible, aunque tenga riesgo.', 'Que sea difícil de retirar.', 'Que esté lejos de tu casa.'], 0,
     'Una emergencia no avisa: el fondo tiene que estar disponible cuando lo necesites, y sin riesgo de que haya bajado.',
     'Pensá en cuándo lo vas a usar.', 'Dónde guardarlo'),
  TF('Conviene guardar el fondo de emergencia en una inversión que puede bajar mucho de un día para otro.', False,
     'El fondo tiene que ser seguro: si baja justo cuando lo necesitás, no cumple su función.',
     'Revisá las dos condiciones de la tarjeta.', 'Dónde guardarlo'),

  C('Usarlo y reponerlo',
    'Antes de usar el fondo, preguntate: ¿es urgente, es necesario y es inesperado? Si las tres respuestas son sí, es una emergencia.\n\n'
    'Después de usarlo, el objetivo es **reponerlo**: volver a llenarlo de a poco, con tu ahorro mensual.\n\n'
    'Si usaste $300.000 y podés ahorrar $50.000 por mes, en 6 meses lo repusiste.',
    facts=[('300000 // 50000', '6')]),
  FI('Completá cuánto tardás en reponer el fondo.', ['6 meses'], ['4 meses', '24 meses'],
     'Dividís lo que usaste por lo que ahorrás por mes: $240.000 ÷ $40.000 = 6 meses.',
     'Dividí lo que usaste por tu ahorro mensual.', 'Usar y reponer',
     text='Usaste $240.000 y ahorrás $40.000 por mes. Lo reponés en ___', calc='240000 / 40000'),
  OR('Ordená lo que pasa con un fondo de emergencia.',
     ['Juntás el fondo de a poco.', 'Aparece un imprevisto y lo usás.', 'Lo volvés a llenar con tu ahorro mensual.'],
     'El fondo se arma, se usa cuando hace falta y se repone para la próxima vez.',
     'Para usarlo, primero tiene que existir.', 'Usar y reponer'),
  ],
  [
  CH('¿Sobre qué gastos se calcula el fondo de emergencia?',
     ['Sobre tus gastos esenciales, sin los deseos.', 'Sobre todo lo que gastaste el mes más caro.', 'Sobre tu sueldo de un año.'], 0,
     'El fondo tiene que cubrir lo que necesitás para vivir. Los deseos se pueden cortar en una emergencia.',
     '¿Qué necesitás sí o sí para vivir?', '¿Cuánto?'),
  CH('Tus gastos esenciales son de $400.000. ¿Cuánto son 6 meses de fondo?',
     ['$2.400.000', '$1.200.000', '$600.000', '$4.000.000'], 0,
     '$400.000 × 6 = $2.400.000.',
     'Multiplicá por 6.', 'Cuánto juntar', calc='400000 * 6'),
  FI('Completá: querés un fondo de $1.200.000 y ahorrás $100.000 por mes.', ['12 meses'], ['10 meses', '120 meses'],
     '$1.200.000 ÷ $100.000 = 12 meses.',
     'Dividí el fondo por tu ahorro mensual.', 'Cuánto juntar',
     text='Lo juntás en ___', calc='1200000 / 100000'),
  MA('Uní cada situación con lo que es.',
     [['Te quedaste sin trabajo', 'Emergencia'], ['Un viaje con amigos', 'Meta de ahorro'], ['Una oferta en ropa', 'Deseo']],
     'Quedarte sin trabajo es una emergencia; el viaje se planea con una meta, y la oferta es un deseo.',
     'Empezá por la que es urgente e inesperada.', 'Fondo de emergencia'),
  TF('Si trabajás por tu cuenta y tus ingresos varían, conviene un fondo más cerca de los 6 meses.', True,
     'Con ingresos variables hay más meses flojos posibles: un fondo más grande te da más margen.',
     'Revisá el final de la tarjeta de cuánto juntar.', 'Cuánto juntar'),
  CH('Usaste parte del fondo para un arreglo urgente. ¿Qué conviene hacer después?',
     ['Reponerlo de a poco con tu ahorro mensual.', 'Dejarlo así, ya cumplió su función.', 'Gastar lo que quedó.', 'Pedir un préstamo para llenarlo.'], 0,
     'El fondo tiene que estar listo para la próxima emergencia: se vuelve a llenar con el ahorro de cada mes.',
     'Revisá la última tarjeta.', 'Usar y reponer'),
  NU('Usaste $300.000 del fondo y ahorrás $60.000 por mes. ¿En cuántos meses lo reponés?', 5,
     '$300.000 ÷ $60.000 = 5 meses.',
     'Dividí lo que usaste por lo que ahorrás por mes.', 'Usarlo y reponerlo', calc='300000 / 60000'),
  CH('¿Qué tres preguntas te hacés antes de usar el fondo?',
     ['¿Es urgente, es necesario y es inesperado?', '¿Es barato, es lindo y está en oferta?', '¿Lo quiero, lo merezco y me alcanza?', '¿Es nuevo, es de marca y lo tiene alguien más?'], 0,
     'Si algo es urgente, necesario e inesperado, es una emergencia. Si falla alguna de las tres, probablemente no lo sea.',
     'Revisá la última tarjeta.', 'Usar y reponer'),
  ])


L9 = L('fi1-09', 'Metas de ahorro',
  'Convertís un deseo en una meta con monto y fecha, calculás cuánto ahorrar por mes y seguís tu avance.',
  ['Metas concretas', 'Cuánto ahorrar por mes', 'Varias metas a la vez', 'Seguir el avance'],
  [
  C('Una meta concreta',
    '“Quiero ahorrar” es un deseo. “Quiero juntar $900.000 para un viaje en diciembre” es una **meta**: tiene un **monto** y una **fecha**.\n\n'
    'Con monto y fecha podés calcular cuánto ahorrar por mes, y saber si vas bien o te estás atrasando.\n\n'
    'Una buena meta también es posible: si para cumplirla tendrías que ahorrar más de lo que te queda, ajustá el monto o la fecha.'),
  CH('¿Cuál de estas es una meta de ahorro concreta?',
     ['Juntar $600.000 para una bici antes de marzo.', 'Ahorrar más.', 'Gastar menos este año.', 'Tener plata algún día.'], 0,
     'Es la única con un monto y una fecha. Las otras son buenas intenciones, pero no se pueden medir.',
     'Buscá la que tiene monto y fecha.', 'Metas'),
  CH('A la frase “quiero juntar $600.000 para una bici” le falta algo para ser una meta. ¿Qué le falta?',
     ['La fecha.', 'El monto.', 'El nombre del banco.'], 0,
     'Una meta tiene monto y fecha. Esta tiene el monto, $600.000, pero no dice para cuándo.',
     'Ya tiene un número.', 'Meta concreta'),

  C('Cuánto ahorrar por mes',
    'La cuenta es simple:\n\n'
    '**ahorro por mes = monto de la meta ÷ meses que faltan**\n\n'
    'Si querés juntar $900.000 en 6 meses, necesitás ahorrar $150.000 por mes.\n\n'
    'Si la inflación es alta, el precio de lo que querés comprar probablemente suba antes de la fecha: conviene sumarle un margen a la meta, o guardar el ahorro en algo que rinda.',
    facts=[('900000 // 6', '150000')]),
  NU('Querés juntar $480.000 en 8 meses. ¿Cuánto tenés que ahorrar por mes?', 60000,
     'Ahorro por mes = monto ÷ meses: $480.000 ÷ 8 = $60.000.',
     'Dividí el monto por los meses.', 'Ahorro por mes', unit='$', calc='480000 / 8'),
  FI('Completá el ahorro mensual para la meta.', ['$120.000'], ['$12.000', '$100.000'],
     '$1.200.000 ÷ 10 = $120.000 por mes.',
     'Dividí el monto por los meses.', 'Ahorro por mes',
     text='Meta: $1.200.000 en 10 meses. Ahorro por mes: ___', calc='1200000 / 10'),

  C('Varias metas a la vez',
    'Es normal tener más de una meta: el fondo de emergencia, un viaje, cambiar el celular. Para no mezclarlas, ordenalas por **prioridad** y por **plazo**:\n\n'
    '- **Corto plazo**: menos de un año.\n'
    '- **Mediano plazo**: de uno a tres años.\n'
    '- **Largo plazo**: más de tres años.\n\n'
    'Una regla útil: primero el fondo de emergencia, después las demás metas.'),
  MA('Uní cada meta con su plazo.',
     [['Un viaje dentro de 5 meses', 'Corto plazo'], ['Cambiar el auto en 2 años', 'Mediano plazo'], ['Juntar para tu jubilación', 'Largo plazo']],
     'Menos de un año es corto plazo, de uno a tres años es mediano y más de tres, largo.',
     'Empezá por la más cercana.', 'Varias metas'),
  TF('Conviene armar el fondo de emergencia antes que las otras metas.', True,
     'Sin fondo, un imprevisto te obliga a usar la plata de tus metas o a endeudarte.',
     'Revisá la regla del final de la tarjeta.', 'Varias metas'),

  C('Seguir el avance',
    'Para no perder la motivación, mirá tu avance como un porcentaje:\n\n'
    '**avance = lo que juntaste ÷ monto de la meta × 100**\n\n'
    'Si tu meta es de $800.000 y ya juntaste $200.000, vas por el 25 %.\n\n'
    'Revisalo una vez por mes. Si vas atrasado, tenés tres opciones: ahorrar más, mover la fecha o achicar la meta.',
    facts=[('200000 * 100 // 800000', '25')]),
  CH('Tu meta es de $600.000 y ya juntaste $150.000. ¿Por qué porcentaje vas?',
     ['25 %', '15 %', '40 %', '75 %'], 0,
     '$150.000 ÷ $600.000 × 100 = 25 %. Te falta el 75 %.',
     'Dividí lo que juntaste por la meta.', 'Avance', calc='150000 / 600000 * 100'),
  OR('Ordená los pasos para cumplir una meta de ahorro.',
     ['Definir el monto y la fecha.', 'Calcular cuánto ahorrar por mes.', 'Separar ese monto cada mes.', 'Revisar el avance y ajustar.'],
     'Sin monto y fecha no podés calcular el ahorro mensual, y sin ahorrar no hay avance para revisar.',
     'Lo primero es que la meta sea concreta.', 'Metas'),
  ],
  [
  CH('¿Cuál de estas metas tiene monto y fecha?',
     ['Juntar $400.000 para un curso en agosto.', 'Juntar plata para un curso.', 'Hacer un curso algún día.'], 0,
     'Solo la primera dice cuánto, $400.000, y para cuándo, agosto. Con eso podés calcular cuánto ahorrar por mes.',
     'Buscá un número y un mes.', 'Meta concreta'),
  CH('¿Qué plazo tiene una meta para dentro de 2 años?',
     ['Mediano plazo.', 'Corto plazo.', 'Largo plazo.', 'No tiene plazo.'], 0,
     'De uno a tres años es mediano plazo.',
     'Revisá la tarjeta de varias metas.', 'Varias metas'),
  FI('Completá tu avance.', ['80 %'], ['40 %', '20 %'],
     '$400.000 ÷ $500.000 × 100 = 80 %. Te falta el 20 %.',
     'Dividí lo que juntaste por la meta.', 'Avance',
     text='Meta: $500.000. Juntaste: $400.000. Avance: ___', calc='400000 / 500000 * 100'),
  CH('Vas atrasado con tu meta. ¿Qué podés hacer?',
     ['Ahorrar más, mover la fecha o achicar la meta.', 'Abandonarla.', 'Pedir un préstamo para cumplirla.', 'Dejar de revisarla.'], 0,
     'Una meta se ajusta: con más ahorro, más tiempo o un monto más chico.',
     'Revisá la última tarjeta.', 'Avance'),
  MA('Uní cada meta con su ahorro por mes.',
     [['$240.000 en 6 meses', '$40.000'], ['$240.000 en 4 meses', '$60.000'], ['$240.000 en 12 meses', '$20.000']],
     'Es la misma meta en distintos plazos: cuantos más meses, menos tenés que ahorrar cada mes.',
     'Dividí $240.000 por los meses de cada caso.', 'Ahorro por mes',
     calc=['240000 / 6', '240000 / 4', '240000 / 12']),
  TF('Si la inflación es alta, conviene sumarle un margen a la meta.', True,
     'Lo que querés comprar probablemente suba antes de la fecha: con un margen, no te quedás corto.',
     'Revisá el final de la tarjeta del ahorro por mes.', 'Ahorro por mes'),
  NU('Querés juntar $900.000 y podés ahorrar $75.000 por mes. ¿Cuántos meses tardás?', 12,
     '$900.000 ÷ $75.000 = 12 meses.',
     'Dividí la meta por lo que ahorrás por mes.', 'Ahorro por mes', calc='900000 / 75000'),
  FI('Completá los dos datos de una meta.', ['monto', 'fecha'], ['banco'],
     'Con un monto y una fecha, una meta se puede calcular y medir.',
     'Uno dice cuánto y el otro dice cuándo.', 'Metas',
     text='Una meta de ahorro tiene un ___ y una ___.'),
  ])

LESSONS = [L7, L8, L9]
