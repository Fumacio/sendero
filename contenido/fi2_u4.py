"""Finanzas personales, Intermedio. Unidad 4: Proteger lo que tenés.

Los números van como se escriben en la Argentina: $45.000, 12,5 %. Cada cuenta de una tarjeta va en facts,
y cada ejercicio con números lleva calc para que construir.py rehaga la cuenta.
"""
from autor import *

UNIT = 'Proteger lo que tenés'

L10 = L('fi2-10', 'Seguros',
  'Entendés cómo funciona un seguro: la prima, la cobertura y la franquicia, y decidís qué conviene asegurar.',
  ['La prima', 'La cobertura', 'La franquicia', 'Cuándo conviene'],
  [
  C('La prima',
    'Un **seguro** es un contrato: vos pagás una **prima**, todos los meses o una vez por año, y la aseguradora se compromete a pagar si pasa algo que cubre el contrato, un **siniestro**.\n\n'
    'Funciona porque muchas personas pagan un poco para cubrir el problema grande de unas pocas: el riesgo se reparte.\n\n'
    'El contrato se llama **póliza**. Una prima de $35.000 por mes son $420.000 por año.',
    facts=[('35000 * 12', '420000')]),
  NU('Pagás una prima de $28.000 por mes. ¿Cuánto pagás por año?', 336000,
     '$28.000 × 12 = $336.000.',
     'Multiplicá por 12.', 'Prima', unit='$', calc='28000 * 12'),
  MA('Uní cada palabra del seguro con su significado.',
     [['Prima', 'Lo que pagás por el seguro'], ['Siniestro', 'Lo que pasó y cubre el seguro'], ['Póliza', 'El contrato del seguro']],
     'Pagás la prima según lo que dice la póliza, y si hay un siniestro, la aseguradora paga.',
     'La póliza es un papel.', 'Prima'),

  C('La cobertura',
    'La **cobertura** dice qué cubre el seguro y hasta cuánto: la **suma asegurada** es lo máximo que paga.\n\n'
    'La póliza también tiene **exclusiones**: lo que no cubre. Por ejemplo, un seguro del hogar puede cubrir incendio y no robo.\n\n'
    'Para tener un auto, el seguro de **responsabilidad civil** es obligatorio: cubre los daños que le causes a otras personas.\n\n'
    '> **Idea clave:** leé la póliza antes de firmar. Lo que no está escrito, no está cubierto.'),
  CH('¿Qué es la suma asegurada?',
     ['Lo máximo que paga el seguro.', 'Lo que pagás por mes.', 'La parte del daño que pagás vos.'], 0,
     'La suma asegurada es el tope: lo máximo que la aseguradora paga por un siniestro.',
     'Es un máximo.', 'Cobertura'),
  TF('Para circular con un auto, el seguro de responsabilidad civil es obligatorio.', True,
     'Es así: cubre los daños que le causes a otras personas, y sin él no podés circular.',
     'Revisá la tarjeta.', 'Cobertura'),

  C('La franquicia',
    'La **franquicia**, también llamada deducible, es la parte del daño que pagás vos.\n\n'
    'Si tu seguro tiene una franquicia de $300.000 y el arreglo cuesta $1.000.000, la aseguradora paga $700.000. Si el daño es menor que la franquicia, lo pagás todo vos.\n\n'
    'A **mayor franquicia**, **menor prima**: pagás menos por mes, pero ponés más cuando pasa algo.',
    facts=[('1000000 - 300000', '700000')]),
  NU('Tu seguro tiene una franquicia de $250.000 y el arreglo cuesta $900.000. ¿Cuánto paga la aseguradora?', 650000,
     'La aseguradora paga el daño menos la franquicia: $900.000 − $250.000 = $650.000.',
     'Restá la franquicia al daño.', 'Franquicia', unit='$', calc='900000 - 250000'),
  CH('Si elegís una franquicia más alta, ¿qué pasa con la prima?',
     ['Baja.', 'Sube.', 'No cambia.'], 0,
     'Con más franquicia ponés más vos cuando pasa algo, y por eso la prima es más barata.',
     'Revisá la última frase de la tarjeta.', 'Franquicia'),

  C('Cuándo conviene',
    'Conviene asegurar lo que **no podrías pagar** si se pierde:\n\n'
    '- Tu casa, por incendio.\n'
    '- El auto, por los daños a otros.\n'
    '- Tu ingreso, con un seguro de vida, si otras personas dependen de vos.\n\n'
    'No suele convenir asegurar lo que podés reemplazar con tu ahorro, como un aparato barato.\n\n'
    'Antes de contratar, compará varias ofertas y verificá que la aseguradora esté autorizada por la **Superintendencia de Seguros de la Nación**.'),
  CL('Clasificá cada caso: ¿conviene asegurarlo?', ['Conviene', 'Lo cubre tu ahorro'],
     [('Tu casa, por incendio', 0), ('El auto, por daños a otros', 0), ('Tu ingreso, si tus hijos dependen de vos', 0), ('Unos auriculares baratos', 1), ('Una tostadora', 1)],
     'Conviene asegurar lo que no podrías pagar si se pierde. Lo barato lo podés reemplazar con tu ahorro.',
     '¿Qué no podrías pagar de tu bolsillo?', 'Cuándo conviene'),
  CH('Antes de contratar un seguro, ¿qué conviene verificar?',
     ['Que la aseguradora esté autorizada por la Superintendencia de Seguros de la Nación.', 'Que tenga una linda publicidad.', 'Que sea la más cara.'], 0,
     'La Superintendencia de Seguros de la Nación controla a las aseguradoras. Si no está autorizada, no la contrates.',
     'Hay un organismo que las controla.', 'Cuándo conviene'),
  ],
  [
  CH('¿Por qué funciona un seguro?',
     ['Porque muchas personas pagan un poco para cubrir el problema grande de unas pocas.', 'Porque el banco te presta plata cuando la necesitás.', 'Porque te devuelven la prima si no pasa nada.'], 0,
     'El riesgo se reparte: con las primas de muchos se pagan los siniestros de unos pocos.',
     'El riesgo se reparte.', 'Prima'),
  NU('El seguro del auto cuesta $45.000 por mes, o $480.000 si lo pagás por año. ¿Cuánto te ahorrás pagándolo por año?', 60000,
     'Por mes pagarías $45.000 × 12 = $540.000. Por año, $480.000: te ahorrás $60.000.',
     'Calculá el año pagando por mes.', 'Prima', unit='$', calc='45000 * 12 - 480000'),
  CH('¿Qué son las exclusiones de una póliza?',
     ['Lo que el seguro no cubre.', 'Los descuentos de la prima.', 'Las personas aseguradas.'], 0,
     'Las exclusiones son lo que no cubre el seguro. Por eso conviene leer la póliza antes de firmar.',
     'Excluir es dejar afuera.', 'Cobertura'),
  CH('Tu seguro del hogar cubre incendio, pero no robo. ¿Qué pasa si te roban?',
     ['El seguro no paga, porque el robo no está cubierto.', 'Paga igual.', 'Paga la mitad.'], 0,
     'Lo que no está en la póliza, no está cubierto. Si querés cubrir el robo, tiene que estar escrito.',
     'Fijate qué cubre.', 'Cobertura'),
  NU('La franquicia es de $400.000 y el daño es de $350.000. ¿Cuánto paga la aseguradora?', 0,
     'El daño es menor que la franquicia, así que lo pagás todo vos: la aseguradora paga $0.',
     '¿El daño llega a la franquicia?', 'Franquicia', unit='$', calc='max(0, 350000 - 400000)'),
  TF('La franquicia es la parte del daño que pagás vos.', True,
     'Es así: lo que pasa de la franquicia lo paga la aseguradora.',
     'Revisá la tarjeta de la franquicia.', 'Franquicia'),
  CH('Tus hijos dependen de tu sueldo. ¿Qué seguro es más importante?',
     ['Un seguro de vida.', 'Una garantía extendida del televisor.', 'Un seguro para el celular.'], 0,
     'Si otras personas dependen de tu ingreso, un seguro de vida las protege si a vos te pasa algo.',
     'Pensá en lo que no podrían reemplazar.', 'Cuándo conviene'),
  CH('Te ofrecen una garantía extendida de $40.000 para una pava eléctrica de $45.000. ¿Qué conviene?',
     ['No contratarla: si se rompe, la podés reemplazar con tu ahorro.', 'Contratarla siempre.', 'Comprar dos pavas.'], 0,
     'La garantía cuesta casi lo mismo que la pava. Si se rompe, la reemplazás con tu ahorro.',
     'Compará los dos precios.', 'Cuándo conviene'),
  ])


L11 = L('fi2-11', 'La salud',
  'Distinguís la obra social de la prepaga, sabés qué cubre el PMO, calculás los costos de un plan y manejás los aumentos.',
  ['Obra social y prepaga', 'El PMO', 'Los costos', 'Los aumentos'],
  [
  C('Obra social y prepaga',
    'Si trabajás en relación de dependencia, tenés **obra social**: se paga con el 3 % de tu sueldo y con lo que aporta tu empleador. Si sos monotributista, la cuota del monotributo también incluye una obra social.\n\n'
    'La **prepaga** es una empresa privada de salud a la que pagás una cuota por mes. Muchas personas derivan sus aportes a una prepaga y pagan la diferencia.\n\n'
    'Y si no tenés ninguna de las dos, podés atenderte gratis en los **hospitales públicos**.'),
  CL('Clasificá cada cosa: ¿es de la obra social o de la prepaga?', ['Obra social', 'Prepaga'],
     [('Se paga con el 3 % de tu sueldo', 0), ('La tenés por tu trabajo en relación de dependencia', 0),
      ('Es una empresa privada a la que pagás una cuota', 1), ('La podés contratar aunque no trabajes', 1)],
     'La obra social viene con tu trabajo y se paga con aportes. La prepaga es privada: la contratás y pagás una cuota.',
     '¿Cuál viene con tu trabajo?', 'Obra social y prepaga'),
  CH('No tenés obra social ni prepaga. ¿Dónde te podés atender?',
     ['En los hospitales públicos, sin pagar.', 'En ningún lado.', 'Solo en una clínica privada.'], 0,
     'Los hospitales públicos atienden a cualquier persona, sin costo.',
     'Es lo público.', 'Obra social y prepaga'),

  C('El PMO',
    'El **Programa Médico Obligatorio**, el **PMO**, es la lista de lo que toda obra social y toda prepaga tienen que cubrir. Entre otras cosas:\n\n'
    '- Consultas, estudios e internación.\n'
    '- Embarazo y parto.\n'
    '- Las vacunas del calendario.\n'
    '- Al menos un 40 % de descuento en muchos remedios ambulatorios.\n\n'
    'Un plan puede cubrir **más** que el PMO, pero **nunca menos**.'),
  CH('¿Qué es el PMO?',
     ['Lo mínimo que toda obra social y prepaga tiene que cubrir.', 'Un plan de salud solo para jubilados.', 'Un impuesto a la salud.'], 0,
     'El PMO es el piso: cualquier plan tiene que cubrir al menos eso.',
     'La O es de obligatorio.', 'PMO'),
  TF('Una prepaga puede ofrecer un plan que cubra menos que el PMO.', False,
     'Ningún plan puede cubrir menos que el PMO: es lo mínimo obligatorio. Sí puede cubrir más.',
     'Revisá la última frase de la tarjeta.', 'PMO'),

  C('Los costos',
    'Además de la cuota, algunos planes tienen **copagos**: un monto extra que pagás en cada consulta o estudio.\n\n'
    'Un plan con copagos tiene una cuota más baja, pero si vas seguido al médico puede salir más caro. Con una cuota de $90.000 y dos consultas con copago de $8.000, en el mes pagás $106.000.\n\n'
    'La cuota también cambia según tu edad y el plan que elijas.\n\n'
    '> **Idea clave:** para comparar planes, calculá cuánto pagarías en un mes típico, con tus consultas.',
    facts=[('90000 + 2 * 8000', '106000')]),
  NU('Tu plan cuesta $95.000 por mes y tiene un copago de $7.000 por consulta. Si este mes vas 3 veces al médico, ¿cuánto pagás en total?', 116000,
     '$95.000 + 3 × $7.000 = $95.000 + $21.000 = $116.000.',
     'Sumá la cuota y los tres copagos.', 'Costos', unit='$', calc='95000 + 3 * 7000'),
  CH('Vas al médico muy seguido. ¿Qué tenés que mirar antes de elegir un plan con copagos?',
     ['Cuánto sumarían los copagos con todas tus consultas.', 'Solo la cuota mensual.', 'El color de la credencial.'], 0,
     'Si vas seguido, los copagos se suman y el plan barato puede terminar saliendo más caro.',
     'Pensá en un mes típico tuyo.', 'Costos'),

  C('Los aumentos',
    'Desde fines de 2023, las prepagas fijan sus precios libremente, y en general aumentan la cuota todos los meses.\n\n'
    'Para que no se te vaya de las manos:\n\n'
    '- **Compará planes** una vez por año.\n'
    '- Fijate si estás pagando por cosas que **no usás**.\n'
    '- Si tenés obra social por tu trabajo, podés **cambiarla** una vez por año.\n\n'
    'Una cuota de $100.000 que sube un 3 % pasa a $103.000.',
    facts=[('100000 * 103 // 100', '103000')]),
  NU('Tu prepaga cuesta $120.000 y aumenta un 3 % este mes. ¿Cuánto pasás a pagar?', 123600,
     '$120.000 × 1,03 = $123.600.',
     'Sumale el 3 %.', 'Aumentos', unit='$', calc='120000 * 1.03'),
  CH('La cuota de tu prepaga sube todos los meses. ¿Qué conviene hacer?',
     ['Comparar planes una vez por año y ver si usás lo que pagás.', 'Dejar de pagarla sin avisar.', 'No mirar los aumentos.'], 0,
     'Comparar te ayuda a encontrar un plan que se ajuste a lo que de verdad usás.',
     'Revisá la tarjeta de los aumentos.', 'Aumentos'),
  ],
  [
  CH('Sos monotributista. ¿Tenés obra social?',
     ['Sí: la cuota del monotributo incluye una obra social.', 'No: los monotributistas no pueden tener.', 'Solo si pagás una prepaga.'], 0,
     'La cuota del monotributo incluye la obra social, junto con el impuesto y el aporte jubilatorio.',
     'Revisá qué incluye la cuota.', 'Obra social y prepaga'),
  NU('Tu sueldo bruto es de $1.000.000. ¿Cuánto es el aporte del 3 % para la obra social?', 30000,
     '$1.000.000 × 3 ÷ 100 = $30.000.',
     'Calculá el 3 %.', 'Obra social y prepaga', unit='$', calc='1000000 * 3 / 100'),
  CH('¿Qué cubre el PMO, entre otras cosas?',
     ['Consultas, internación, embarazo y parto, y vacunas.', 'Solo las consultas de los lunes.', 'Las cirugías estéticas.'], 0,
     'El PMO cubre lo básico de la salud: consultas, estudios, internación, embarazo y parto, y las vacunas del calendario.',
     'Es lo básico de la salud.', 'PMO'),
  TF('En muchos remedios ambulatorios, el PMO te da al menos un 40 % de descuento.', True,
     'Es así: es parte de lo mínimo que tiene que cubrir cualquier plan.',
     'Revisá la lista de la tarjeta.', 'PMO'),
  CH('¿Qué es un copago?',
     ['Un monto extra que pagás en cada consulta o estudio.', 'Una cuota que paga tu empleador.', 'Un descuento por pagar antes.'], 0,
     'El copago se suma a la cuota cada vez que usás el servicio.',
     'Se paga además de la cuota.', 'Costos'),
  NU('El plan B cuesta $85.000 y tiene un copago de $9.000 por consulta. Si vas 4 veces al médico en el mes, ¿cuánto pagás?', 121000,
     '$85.000 + 4 × $9.000 = $121.000. Si otro plan sin copagos cuesta $110.000, con tus consultas el B sale más caro.',
     'Sumá la cuota y los cuatro copagos.', 'Costos', unit='$', calc='85000 + 4 * 9000'),
  CH('¿Cada cuánto podés cambiar de obra social, si la tenés por tu trabajo?',
     ['Una vez por año.', 'Nunca.', 'Todas las semanas.'], 0,
     'Podés cambiar de obra social una vez por año.',
     'Revisá la tarjeta de los aumentos.', 'Aumentos'),
  NU('Tu prepaga cuesta $100.000 y aumenta un 2 % por mes. ¿Cuánto vas a pagar dentro de 2 meses?', 104040,
     'El primer mes pasa a $102.000, y el segundo, a $102.000 × 1,02 = $104.040. Los aumentos se acumulan.',
     'Aplicá el 2 % dos veces.', 'Aumentos', unit='$', calc='100000 * 1.02 * 1.02'),
  ])


L12 = L('fi2-12', 'Grandes compras',
  'Comparás contado y cuotas, entendés cómo pesan las cuotas con inflación, calculás lo que cuesta tener un auto y comparás ofertas.',
  ['Contado o cuotas', 'Cuotas e inflación', 'El costo de tener un auto', 'Comparar ofertas'],
  [
  C('Contado o cuotas',
    'Antes de una compra grande, compará el **precio de contado** con el **total en cuotas**: cuota × cantidad de cuotas.\n\n'
    'Muchas veces el contado tiene descuento. Si una notebook cuesta $1.200.000 de contado o 12 cuotas de $115.000, en cuotas pagás $1.380.000: $180.000 más.\n\n'
    'Y antes de sumar cuotas, mirá cuántas ya tenés: todas salen de tus ingresos de los próximos meses.',
    facts=[('115000 * 12', '1380000'), ('1380000 - 1200000', '180000')]),
  NU('Un lavarropas cuesta $850.000 de contado o 10 cuotas de $98.000. ¿Cuánto más pagás en cuotas?', 130000,
     'En cuotas pagás $98.000 × 10 = $980.000, que son $130.000 más que de contado.',
     'Calculá el total en cuotas y restale el contado.', 'Contado o cuotas', unit='$', calc='98000 * 10 - 850000'),
  CH('¿Cómo sabés cuánto pagás en total en cuotas?',
     ['Multiplicás la cuota por la cantidad de cuotas.', 'Mirás solo la primera cuota.', 'Restás la cuota al precio.'], 0,
     'El total en cuotas es la cuota por la cantidad de cuotas. Ese es el número para comparar con el contado.',
     'Es una multiplicación.', 'Contado o cuotas'),

  C('Cuotas e inflación',
    'Con inflación, una **cuota fija** pesa cada vez menos en tu bolsillo, porque los precios y, con suerte, tu sueldo, suben.\n\n'
    'Con una inflación del 25 % en el año, una cuota de $100.000 que pagás dentro de un año equivale a $80.000 de hoy.\n\n'
    'Por eso, si no hay descuento de contado, las **cuotas sin interés** pueden convenir. Pero solo si la cuota **entra en tu presupuesto**: una deuda que no podés pagar nunca conviene.',
    facts=[('100000 * 100 // 125', '80000')]),
  CH('Con inflación, ¿qué pasa con una cuota fija a lo largo de los meses?',
     ['Pesa cada vez menos en tu bolsillo.', 'Pesa cada vez más.', 'Pesa siempre igual.'], 0,
     'La cuota queda igual mientras los precios suben, así que cada mes esa cuota vale un poco menos.',
     'La cuota no sube, los precios sí.', 'Cuotas e inflación'),
  TF('Las cuotas sin interés convienen aunque la cuota no entre en tu presupuesto.', False,
     'Pueden convenir con inflación, pero solo si podés pagarlas. Si no entran en tu presupuesto, terminás endeudado.',
     'Revisá la última frase de la tarjeta.', 'Cuotas e inflación'),

  C('El costo de tener un auto',
    'Un auto cuesta mucho más que su precio o su cuota. Todos los meses hay:\n\n'
    '- **Fijos**: el seguro, la patente, la cochera.\n'
    '- **Según el uso**: la nafta, los peajes, el mantenimiento.\n'
    '- Y la **pérdida de valor**: cada año vale menos.\n\n'
    'Con un seguro de $60.000, patente de $25.000, nafta por $120.000, mantenimiento de $30.000 y cochera de $50.000, tener el auto cuesta $285.000 por mes.',
    facts=[('60000 + 25000 + 120000 + 30000 + 50000', '285000')]),
  CL('Clasificá cada gasto del auto: ¿es fijo o depende de cuánto lo usás?', ['Fijo', 'Depende del uso'],
     [('El seguro', 0), ('La patente', 0), ('La cochera', 0), ('La nafta', 1), ('Los peajes', 1), ('El cambio de aceite por kilómetros', 1)],
     'El seguro, la patente y la cochera se pagan aunque no lo uses. La nafta, los peajes y el mantenimiento suben cuanto más lo usás.',
     '¿Cuáles pagás aunque el auto no se mueva?', 'Tener un auto'),
  NU('Seguro $55.000, patente $20.000, nafta $100.000 y cochera $45.000 por mes. ¿Cuánto cuesta tener el auto por mes?', 220000,
     '$55.000 + $20.000 + $100.000 + $45.000 = $220.000, sin contar el mantenimiento ni la pérdida de valor.',
     'Sumá los cuatro gastos.', 'Tener un auto', unit='$', calc='55000 + 20000 + 100000 + 45000'),

  C('Comparar ofertas',
    'Para comparar ofertas, mirá el **precio final**: con envío, impuestos e instalación. Y también la garantía y el servicio técnico.\n\n'
    'Además, la ley te protege:\n\n'
    '- Si comprás por internet o por teléfono, tenés **10 días corridos** para arrepentirte y devolverlo.\n'
    '- Los productos nuevos tienen una **garantía legal de 6 meses**, y los usados, de 3.\n\n'
    '> **Idea clave:** el precio más bajo del aviso no siempre es la oferta más barata.'),
  CH('Compraste algo por internet y te arrepentiste. ¿Cuánto tiempo tenés para devolverlo?',
     ['10 días corridos.', '1 día.', '1 año.'], 0,
     'En las compras por internet o por teléfono tenés 10 días corridos para arrepentirte.',
     'Revisá la tarjeta.', 'Comparar ofertas'),
  NU('La oferta A cuesta $400.000 con envío gratis. La B, $370.000 más $45.000 de envío. ¿Cuánto cuesta la B en total?', 415000,
     '$370.000 + $45.000 = $415.000: más que la A, aunque su precio parecía más bajo.',
     'Sumale el envío.', 'Comparar ofertas', unit='$', calc='370000 + 45000'),
  ],
  [
  NU('Un celular cuesta $600.000 y tiene un 10 % de descuento de contado. ¿Cuánto pagás de contado?', 540000,
     'El descuento es $60.000, así que pagás $600.000 − $60.000 = $540.000.',
     'Restale el 10 %.', 'Contado o cuotas', unit='$', calc='600000 * 90 / 100'),
  CH('Una tele cuesta $700.000 de contado o 6 cuotas de $130.000. ¿Cuánto pagás en total en cuotas?',
     ['$780.000', '$700.000', '$130.000'], 0,
     '$130.000 × 6 = $780.000: $80.000 más que de contado.',
     'Multiplicá la cuota por 6.', 'Contado o cuotas', calc='130000 * 6'),
  NU('La inflación del año es del 25 %. ¿Cuánto vale hoy una cuota de $50.000 que pagás dentro de un año?', 40000,
     '$50.000 ÷ 1,25 = $40.000 de hoy.',
     'Dividí por 1,25.', 'Cuotas e inflación', unit='$', calc='50000 / 1.25'),
  CH('¿Cuándo pueden convenir las cuotas sin interés?',
     ['Cuando no hay descuento de contado y la cuota entra en tu presupuesto.', 'Siempre, aunque no te alcance.', 'Nunca.'], 0,
     'Con inflación, la cuota fija pierde valor. Pero si no la podés pagar, ninguna cuota conviene.',
     'Hacen falta dos condiciones.', 'Cuotas e inflación'),
  MA('Uní cada gasto del auto con lo que es.',
     [['La patente', 'Un impuesto por tener el auto'], ['La revisión técnica', 'El control obligatorio del estado del auto'], ['El seguro', 'Te cubre si dañás a otros']],
     'Son gastos que vienen con el auto, aunque lo uses poco.',
     'La patente es un impuesto.', 'Tener un auto'),
  TF('Para saber cuánto cuesta un auto, alcanza con mirar el precio o la cuota.', False,
     'Además del precio, hay seguro, patente, nafta, cochera, mantenimiento y la pérdida de valor.',
     'Revisá la tarjeta del auto.', 'Tener un auto'),
  CH('Compraste una heladera nueva y se rompió a los 4 meses. ¿Qué podés reclamar?',
     ['La garantía legal, que es de 6 meses para los productos nuevos.', 'Nada: la garantía dura un mes.', 'Solo si pagaste una garantía extendida.'], 0,
     'Los productos nuevos tienen una garantía legal de 6 meses: a los 4 meses estás cubierto.',
     'Revisá la tarjeta de comparar ofertas.', 'Comparar ofertas'),
  NU('La oferta A son 3 cuotas de $95.000. La B, $260.000 de contado. ¿Cuánto pagás en total con la A?', 285000,
     '$95.000 × 3 = $285.000: la A sale $25.000 más que la B.',
     'Multiplicá por 3.', 'Comparar ofertas', unit='$', calc='95000 * 3'),
  ])

LESSONS = [L10, L11, L12]
