"""Finanzas personales, Experto. Unidad 4: Decidir mejor.

Los números van como se escriben en la Argentina: $45.000, 12,5 %. Cada cuenta de una tarjeta va en facts,
y cada ejercicio con números lleva calc para que construir.py rehaga la cuenta.
"""
from autor import *

UNIT = 'Decidir mejor'

L10 = L('fi4-10', 'Los sesgos',
  'Reconocés los sesgos que más te hacen perder plata: el presente que pesa más, el miedo a perder, seguir a la manada y el anclaje.',
  ['El presente pesa más', 'Miedo a perder', 'Seguir a la manada', 'El anclaje'],
  [
  C('El presente pesa más',
    'Nuestro cerebro valora más lo de hoy que lo de mañana. Por eso cuesta ahorrar: el gusto de gastar es ahora, y el beneficio de ahorrar llega después.\n\n'
    'Algunas formas de ganarle:\n\n'
    '- **Ahorrá primero**, apenas cobrás, con una transferencia automática.\n'
    '- Ponele nombre y fecha a tus metas: es más fácil esperar por algo concreto.\n'
    '- Antes de una compra que no tenías pensada, esperá 48 horas.'),
  CH('Cobrás el sueldo. ¿Qué te ayuda a ahorrar aunque el presente pese más?',
     ['Una transferencia automática al ahorro, apenas cobrás.', 'Ahorrar lo que sobre a fin de mes.', 'Esperar a tener ganas.'], 0,
     'Si el ahorro sale primero y solo, no depende de tu fuerza de voluntad.',
     'Revisá la lista de la tarjeta.', 'El presente pesa más'),
  NU('Esperar 48 horas antes de comprar te evita 3 compras no pensadas de $25.000 por mes. ¿Cuánto ahorrás en un año?', 900000,
     '3 × $25.000 = $75.000 por mes. En un año, $75.000 × 12 = $900.000.',
     'Calculá el mes y multiplicalo por 12.', 'El presente pesa más', unit='$', calc='3 * 25000 * 12'),

  C('Miedo a perder',
    'Perder duele más de lo que alegra ganar lo mismo. Ese **miedo a perder** nos hace tomar malas decisiones:\n\n'
    '- Vender una inversión en plena baja, por miedo, y perder de verdad.\n'
    '- No vender algo que ya sabemos que es malo, para no aceptar la pérdida.\n\n'
    'Para decidir mejor, preguntate: si hoy no lo tuviera, ¿lo compraría? Y seguí el plan que armaste con calma, no el que te dicta el miedo.'),
  TF('El miedo a perder puede llevarte a vender una inversión en plena baja.', True,
     'Es así: vender por miedo convierte una baja pasajera en una pérdida real.',
     'Revisá la lista de la tarjeta.', 'Miedo a perder'),
  CH('Tenés una inversión que ya sabés que es mala, pero no la vendés para no aceptar la pérdida. ¿Qué pregunta te ayuda?',
     ['Si hoy no la tuviera, ¿la compraría?', '¿Cuánto pagué por ella?', '¿Qué hacen mis amigos?'], 0,
     'Lo que pagaste ya pasó. Lo que importa es si hoy elegirías tenerla.',
     'Revisá la pregunta de la tarjeta.', 'Miedo a perder'),

  C('Seguir a la manada',
    'Cuando todos compran algo, dan ganas de comprar también: es **seguir a la manada**. Pero cuando algo está en todas las conversaciones, muchas veces ya subió mucho, y quienes llegan último son los que más pierden.\n\n'
    'Antes de seguir a los demás, preguntate si encaja con tu perfil, tu horizonte y tu plan.'),
  CH('Todos en tu trabajo compran la misma inversión porque subió mucho. ¿Qué conviene hacer?',
     ['Revisar si encaja con tu perfil y tu plan antes de decidir.', 'Comprar ya, con todos tus ahorros.', 'Pedir un préstamo para comprar más.'], 0,
     'Que otros compren no dice nada de si te conviene a vos.',
     'Revisá la última frase de la tarjeta.', 'Seguir a la manada'),
  NU('Una inversión pasó de $1.000 a $2.500 en un año, y recién ahí la comprás. Si vuelve a $1.500, ¿qué porcentaje perdiste?', 40,
     'Perdiste $1.000 sobre $2.500: $1.000 ÷ $2.500 = 0,40, un 40 %.',
     'Dividí lo que perdiste por lo que pagaste.', 'Seguir a la manada', unit='%', calc='(2500 - 1500) / 2500 * 100'),

  C('El anclaje',
    'El **anclaje** es quedarte pegado al primer número que ves. Si una campera "antes costaba $200.000" y ahora cuesta $120.000, parece barata, aunque quizás nunca valió $200.000.\n\n'
    'Pasa también con las inversiones: el precio al que compraste no dice nada de lo que va a pasar.\n\n'
    '> **Idea clave:** compará con otras opciones reales, no con el primer número que te mostraron.'),
  CL('Clasificá cada caso: ¿es un sesgo o una decisión con criterio?', ['Sesgo', 'Con criterio'],
     [('Comprar porque todos compran', 0), ('Comprar porque "antes costaba el doble"', 0), ('Vender todo en una baja por miedo', 0),
      ('Comparar precios en varios lugares', 1), ('Seguir el plan que armaste con calma', 1)],
     'La manada, el anclaje y el miedo son sesgos. Comparar y seguir tu plan son decisiones con criterio.',
     '¿Qué decisiones usan datos y un plan?', 'El anclaje'),
  CH('Una oferta dice "antes $90.000, ahora $60.000". ¿Qué conviene hacer?',
     ['Comparar con el precio en otros lugares.', 'Comprar ya, porque es un 33 % menos.', 'Comprar dos.'], 0,
     'El "antes" es un ancla. El precio que importa es el que cobran otros hoy.',
     'Revisá la idea clave.', 'El anclaje'),
  ],
  [
  CH('¿Por qué cuesta tanto ahorrar?',
     ['Porque el gusto de gastar es ahora y el beneficio de ahorrar llega después.', 'Porque ahorrar está mal visto.', 'Porque los bancos no aceptan ahorros.'], 0,
     'Valoramos más lo de hoy que lo de mañana. Por eso conviene automatizar el ahorro.',
     'Revisá la primera frase de la tarjeta.', 'El presente pesa más'),
  CH('Viste algo que no tenías pensado comprar. ¿Qué te ayuda a decidir mejor?',
     ['Esperar 48 horas antes de comprarlo.', 'Comprarlo antes de que se termine.', 'Comprarlo en cuotas para no pensarlo.'], 0,
     'Con un poco de tiempo, muchas ganas de comprar se pasan solas.',
     'Revisá la lista de la tarjeta.', 'El presente pesa más'),
  CH('¿Qué dice el miedo a perder?',
     ['Que perder duele más de lo que alegra ganar lo mismo.', 'Que ganar siempre alegra más.', 'Que nadie tiene miedo a perder plata.'], 0,
     'Por eso, ante una pérdida, a veces reaccionamos peor de lo que nos conviene.',
     'Revisá la primera frase de la tarjeta.', 'Miedo a perder'),
  NU('Tu inversión de $1.000.000 cae a $800.000 y la vendés por miedo. Después vuelve a $1.000.000. ¿Cuánto perdiste por vender?', 200000,
     'Vendiste a $800.000 algo que después volvió a valer $1.000.000: perdiste $200.000.',
     'Restá el precio de venta al valor de antes.', 'Miedo a perder', unit='$', calc='1000000 - 800000'),
  CH('¿Quiénes suelen perder más cuando todos compran lo mismo?',
     ['Los que llegan último, cuando ya subió mucho.', 'Los que compraron primero.', 'Nadie.'], 0,
     'Cuando algo ya subió mucho, también puede bajar mucho.',
     'Revisá la tarjeta.', 'Seguir a la manada'),
  TF('Si una inversión está en todas las conversaciones, seguro va a seguir subiendo.', False,
     'No hay nada seguro: muchas veces, cuando todos hablan de algo, ya subió mucho.',
     'Revisá la tarjeta.', 'Seguir a la manada'),
  CH('Compraste una acción a $5.000 y hoy vale $3.000. ¿Qué te dice el precio al que la compraste sobre lo que va a pasar?',
     ['Nada: lo que pagaste no cambia lo que va a pasar.', 'Que va a volver a $5.000.', 'Que va a bajar a cero.'], 0,
     'El precio de compra es un ancla. Decidí según lo que vale hoy y tu plan.',
     'Revisá la tarjeta del anclaje.', 'El anclaje'),
  CH('¿Qué es el anclaje?',
     ['Quedarte pegado al primer número que ves.', 'Ahorrar una parte fija por mes.', 'Un tipo de plazo fijo.'], 0,
     'El primer número que ves te influye aunque no tenga nada que ver con el valor real.',
     'Revisá la tarjeta.', 'El anclaje'),
  ])


L11 = L('fi4-11', 'Crisis y recuperación',
  'Sabés qué hacer si perdés el ingreso, armás un presupuesto de emergencia, negociás tus deudas y volvés al orden.',
  ['Perder el ingreso', 'El presupuesto de emergencia', 'Negociar deudas', 'Volver al orden'],
  [
  C('Perder el ingreso',
    'Si perdés tu trabajo o tu ingreso baja de golpe, lo primero es no entrar en pánico y ordenar:\n\n'
    '- Calculá cuánta plata tenés y **cuántos meses te alcanza**.\n'
    '- Si te despidieron, revisá que te paguen la liquidación final y la **indemnización** que corresponda.\n'
    '- Averiguá en la ANSES si te corresponde la **prestación por desempleo**.\n\n'
    'Con $1.200.000 de ahorros y gastos de $400.000 por mes, te alcanza para 3 meses.',
    facts=[('1200000 // 400000', '3')]),
  NU('Tenés $1.800.000 ahorrados y gastos de $450.000 por mes. ¿Para cuántos meses te alcanza?', 4,
     '$1.800.000 ÷ $450.000 = 4 meses.',
     'Dividí lo que tenés por lo que gastás por mes.', 'Perder el ingreso', calc='1800000 / 450000'),
  CH('Te despidieron sin causa. ¿Qué tenés que revisar que te paguen?',
     ['La liquidación final y la indemnización que corresponda.', 'Nada.', 'Solo el sueldo del mes que viene.'], 0,
     'Si el despido es sin causa, además de la liquidación final te corresponde una indemnización.',
     'Revisá la lista de la tarjeta.', 'Perder el ingreso'),

  C('El presupuesto de emergencia',
    'En una crisis, armá un **presupuesto de emergencia**: dejá solo lo esencial y pausá lo demás.\n\n'
    '- **Esencial**: vivienda, comida, servicios, salud y el transporte para buscar trabajo.\n'
    '- **Se puede pausar**: salidas, suscripciones, compras grandes.\n\n'
    'Si tus gastos eran de $600.000 y lo esencial suma $420.000, bajás un 30 % y tu ahorro dura más.',
    facts=[('(600000 - 420000) * 100 // 600000', '30')]),
  CL('Clasificá cada gasto en un presupuesto de emergencia.', ['Esencial', 'Se puede pausar'],
     [('El alquiler', 0), ('La comida', 0), ('Los remedios', 0), ('Las suscripciones', 1), ('Las salidas a comer', 1)],
     'Lo esencial te mantiene con techo, comida y salud. Lo demás puede esperar a que pase la crisis.',
     '¿Sin qué no podés estar?', 'Presupuesto de emergencia'),
  NU('Tus gastos eran de $800.000 y lo esencial suma $560.000. ¿Cuánto te ahorrás por mes con el presupuesto de emergencia?', 240000,
     '$800.000 − $560.000 = $240.000 por mes.',
     'Restá lo esencial a lo que gastabas.', 'Presupuesto de emergencia', unit='$', calc='800000 - 560000'),

  C('Negociar deudas',
    'Si no vas a poder pagar una deuda, **hablá antes de atrasarte**: los bancos y las empresas suelen ofrecer refinanciar, dar más plazo o bajar la cuota.\n\n'
    '- Pedí la propuesta por escrito y mirá el **costo total**, no solo la cuota.\n'
    '- Priorizá lo esencial, como la vivienda y los servicios, y después las deudas más caras.\n'
    '- Desconfiá de quien te promete borrar tus deudas a cambio de un pago por adelantado.\n\n'
    'Un atraso queda registrado en la Central de Deudores, así que llegar antes te protege.'),
  OR('Ordená qué hacer si no vas a poder pagar una deuda.',
     ['Hablás con el banco antes de atrasarte.', 'Pedís la propuesta por escrito.', 'Comparás el costo total.', 'Aceptás solo lo que vas a poder pagar.'],
     'Llegar antes del atraso te da más opciones y cuida tu historial.',
     'Lo primero es hablar a tiempo.', 'Negociar deudas'),
  TF('Conviene esperar a atrasarte varios meses antes de hablar con el banco.', False,
     'Conviene hablar antes: el atraso queda en la Central de Deudores y te quita opciones.',
     'Revisá la primera frase de la tarjeta.', 'Negociar deudas'),

  C('Volver al orden',
    'Cuando la crisis pasa, volvé al orden de a poco:\n\n'
    '- Retomá los gastos de a uno, sin volver de golpe al nivel de antes.\n'
    '- Reconstruí tu **fondo de emergencia**.\n'
    '- Terminá de pagar las deudas que se acumularon.\n'
    '- Retomá tus metas y tus inversiones.\n\n'
    'Si ponés $150.000 por mes para reconstruir un fondo de $900.000, lo tenés de nuevo en 6 meses.',
    facts=[('900000 // 150000', '6')]),
  NU('Querés reconstruir un fondo de emergencia de $1.000.000 y podés poner $125.000 por mes. ¿En cuántos meses lo tenés?', 8,
     '$1.000.000 ÷ $125.000 = 8 meses.',
     'Dividí la meta por lo que ponés por mes.', 'Volver al orden', calc='1000000 / 125000'),
  CH('Pasó la crisis y volviste a cobrar. ¿Qué conviene hacer primero?',
     ['Retomar los gastos de a poco y reconstruir el fondo de emergencia.', 'Volver de golpe a gastar como antes.', 'Pedir un préstamo para darte un gusto.'], 0,
     'Reconstruir la base te prepara para la próxima vez.',
     'Revisá la lista de la tarjeta.', 'Volver al orden'),
  ],
  [
  CH('Perdiste tu ingreso. ¿Qué es lo primero que conviene calcular?',
     ['Cuántos meses te alcanza la plata que tenés.', 'Cuánto cuesta un viaje.', 'Nada: mejor no mirar.'], 0,
     'Saber cuánto tiempo tenés te ayuda a decidir con calma.',
     'Revisá la lista de la tarjeta.', 'Perder el ingreso'),
  CH('¿Dónde averiguás si te corresponde la prestación por desempleo?',
     ['En la ANSES.', 'En la CNV.', 'En tu banco.'], 0,
     'La prestación por desempleo la paga la ANSES.',
     'Revisá la tarjeta.', 'Perder el ingreso'),
  NU('Tus gastos eran de $700.000 y los bajás un 20 % con el presupuesto de emergencia. ¿Cuánto gastás ahora por mes?', 560000,
     'Queda el 80 %: $700.000 × 0,80 = $560.000.',
     'Si bajás un 20 %, queda el 80 %.', 'Presupuesto de emergencia', unit='$', calc='700000 * 80 / 100'),
  CH('¿Qué gasto se puede pausar en una crisis?',
     ['Las suscripciones que no son esenciales.', 'La comida.', 'Los remedios.'], 0,
     'Las suscripciones se pueden retomar cuando la crisis pase.',
     '¿Cuál no es esencial?', 'Presupuesto de emergencia'),
  CH('El banco te ofrece bajar la cuota alargando el plazo. ¿Qué conviene mirar?',
     ['El costo total de la deuda con el nuevo plazo.', 'Solo la cuota nueva.', 'El color del formulario.'], 0,
     'Una cuota más baja con más plazo puede terminar costando mucho más en total.',
     'Revisá la lista de la tarjeta.', 'Negociar deudas'),
  CH('Alguien te promete borrar tus deudas si le pagás por adelantado. ¿Qué conviene pensar?',
     ['Que puede ser una estafa.', 'Que es un trámite oficial.', 'Que es gratis.'], 0,
     'Nadie puede borrar tus deudas a cambio de un pago. Hablá directo con quien te prestó.',
     'Revisá la lista de la tarjeta.', 'Negociar deudas'),
  TF('Cuando pasa la crisis, conviene reconstruir el fondo de emergencia.', True,
     'Es así: es lo que te va a sostener en la próxima crisis.',
     'Revisá la tarjeta.', 'Volver al orden'),
  CH('¿Por qué conviene retomar los gastos de a poco después de una crisis?',
     ['Para reconstruir el ahorro y no volver a quedarte sin margen.', 'Porque está prohibido gastar.', 'Porque los precios bajan.'], 0,
     'Si volvés de golpe a gastar como antes, no te queda plata para reconstruir el fondo.',
     'Revisá la primera frase de la tarjeta.', 'Volver al orden'),
  ])


L12 = L('fi4-12', 'Tu plan completo',
  'Repasás todo el curso, armás tu plan en una página, lo revisás cada año y sabés dónde seguir aprendiendo gratis.',
  ['Repaso', 'Tu plan en una página', 'Revisar cada año', 'Seguir aprendiendo gratis'],
  [
  C('Repaso',
    'En estos cuatro niveles recorriste todo el camino:\n\n'
    '- **Principiante**: ingresos, gastos, presupuesto y ahorro.\n'
    '- **Intermedio**: bancos, sueldo, crédito y seguros.\n'
    '- **Avanzado**: tasas, inflación e inversiones.\n'
    '- **Experto**: metas grandes, retiro, emprender y decidir mejor.\n\n'
    'Todo se apoya en una idea: gastar menos de lo que ganás y hacer que la diferencia trabaje para vos.'),
  MA('Uní cada nivel del curso con lo que viste.',
     [['Principiante', 'Presupuesto y ahorro'], ['Intermedio', 'Bancos, sueldo y crédito'], ['Avanzado', 'Tasas e inversiones'], ['Experto', 'Retiro y emprender']],
     'Cada nivel se apoya en el anterior: sin presupuesto no hay ahorro, y sin ahorro no hay inversión.',
     'Empezaste por el presupuesto.', 'Repaso'),
  NU('Ganás $1.000.000 por mes y gastás $850.000. ¿Qué porcentaje de tu ingreso ahorrás?', 15,
     'Ahorrás $150.000. $150.000 ÷ $1.000.000 = 0,15: el 15 %.',
     'Calculá lo que ahorrás y dividilo por lo que ganás.', 'Repaso', unit='%', calc='(1000000 - 850000) / 1000000 * 100'),

  C('Tu plan en una página',
    'Tu plan entra en una página. Anotá:\n\n'
    '- Tu **presupuesto** del mes y cuánto ahorrás.\n'
    '- Tu **fondo de emergencia**: cuánto tenés y cuánto te falta.\n'
    '- Tus **deudas** y cómo las vas a pagar.\n'
    '- Tus **metas** a 1, 5 y 10 años, con monto y fecha.\n'
    '- Tus **inversiones**, según tu perfil y el horizonte de cada meta.\n\n'
    'Si tu fondo de emergencia tiene que cubrir 6 meses de gastos de $500.000, la meta es de $3.000.000.',
    facts=[('6 * 500000', '3000000')]),
  CH('¿Qué va en tu plan en una página?',
     ['Presupuesto, fondo de emergencia, deudas, metas e inversiones.', 'Solo tus deudas.', 'Solo lo que querés comprar.'], 0,
     'Con esas cinco partes tenés tu situación y tu camino a la vista.',
     'Revisá la lista de la tarjeta.', 'Tu plan'),
  NU('Tus gastos son de $650.000 por mes y querés un fondo de emergencia de 6 meses. ¿De cuánto es la meta?', 3900000,
     '$650.000 × 6 = $3.900.000.',
     'Multiplicá los gastos por 6.', 'Tu plan', unit='$', calc='650000 * 6'),

  C('Revisar cada año',
    'Una vez por año, sentate con tu plan:\n\n'
    '- Calculá tu **patrimonio neto** y fijate si creció.\n'
    '- Revisá tu presupuesto, tus seguros y tu perfil de inversor.\n'
    '- **Rebalanceá** tus inversiones y ajustá las metas.\n\n'
    'Si tu patrimonio neto pasó de $5.000.000 a $6.000.000, creció un 20 %. Compará con la inflación del año para ver si creció de verdad.',
    facts=[('(6000000 - 5000000) * 100 // 5000000', '20')]),
  NU('Tu patrimonio neto pasó de $4.000.000 a $5.000.000 en un año. ¿Cuánto creció, en porcentaje?', 25,
     'Creció $1.000.000. $1.000.000 ÷ $4.000.000 = 0,25: un 25 %.',
     'Dividí lo que creció por lo que tenías.', 'Revisar cada año', unit='%', calc='(5000000 - 4000000) / 4000000 * 100'),
  TF('En la revisión de cada año conviene rebalancear tus inversiones.', True,
     'Es así: así tu cartera vuelve a la mezcla que elegiste.',
     'Revisá la lista de la tarjeta.', 'Revisar cada año'),

  C('Seguir aprendiendo gratis',
    'Para seguir aprendiendo sin pagar:\n\n'
    '- El **Banco Central** tiene programas de educación financiera, en bcra.gob.ar, con cursos gratuitos. Algunos dan certificado.\n'
    '- La **CNV** tiene contenido gratis para invertir informado, conocer tu perfil y protegerte de estafas.\n'
    '- **Capacítate para el Empleo**, de la Fundación Carlos Slim, tiene un curso gratuito de finanzas personales que da una constancia al aprobar.\n\n'
    'Y al terminar los cuatro niveles, Sendero te da el certificado del curso. No es un título oficial, pero muestra todo lo que hiciste.'),
  CH('¿Dónde encontrás los programas gratuitos de educación financiera del Banco Central?',
     ['En bcra.gob.ar.', 'Solo en cursos pagos.', 'En ningún lado.'], 0,
     'El Banco Central tiene cursos gratuitos, y algunos dan certificado.',
     'Revisá la tarjeta.', 'Seguir aprendiendo'),
  CH('¿Qué es el certificado de Sendero?',
     ['Un certificado que muestra lo que hiciste en el curso, pero no es un título oficial.', 'Un título universitario.', 'Una matrícula profesional.'], 0,
     'Muestra todo lo que hiciste. Para sumar otro, están los cursos gratuitos del Banco Central y de Capacítate para el Empleo.',
     'Revisá la última frase de la tarjeta.', 'Seguir aprendiendo'),
  ],
  [
  CH('¿En qué idea se apoya todo el curso?',
     ['Gastar menos de lo que ganás y hacer que la diferencia trabaje para vos.', 'Gastar todo lo que ganás.', 'Pedir prestado para invertir.'], 0,
     'El presupuesto, el ahorro y las inversiones salen de esa diferencia.',
     'Revisá la última frase de la tarjeta.', 'Repaso'),
  NU('Ganás $1.200.000 y ahorrás el 10 %. ¿Cuánto ahorrás por mes?', 120000,
     '$1.200.000 × 10 ÷ 100 = $120.000 por mes.',
     'Calculá el 10 %.', 'Repaso', unit='$', calc='1200000 * 10 / 100'),
  CH('¿Qué tienen que tener tus metas en el plan?',
     ['Un monto y una fecha.', 'Solo un nombre.', 'Nada: con pensarlas alcanza.'], 0,
     'Con monto y fecha sabés cuánto ahorrar por mes y podés medir si vas bien.',
     'Una meta medible.', 'Tu plan'),
  CH('¿Cómo conviene elegir las inversiones de tu plan?',
     ['Según tu perfil y el horizonte de cada meta.', 'Según lo que compran todos.', 'Siempre las de más riesgo.'], 0,
     'Cada meta tiene su plazo, y cada plazo admite un riesgo distinto.',
     'Revisá la lista de la tarjeta.', 'Tu plan'),
  CH('Tu patrimonio neto creció un 20 % y la inflación del año fue del 30 %. ¿Creció de verdad?',
     ['No: en poder de compra, bajó.', 'Sí, un 20 %.', 'Sí, un 50 %.'], 0,
     'Creció menos que los precios, así que con tu patrimonio podés comprar menos que antes.',
     'Compará con la inflación.', 'Revisar cada año'),
  TF('Una vez que armaste tu plan, no hace falta revisarlo nunca más.', False,
     'Conviene revisarlo una vez por año: tu situación y tus metas cambian.',
     'Revisá la tarjeta.', 'Revisar cada año'),
  CH('¿Qué tiene gratis la CNV para seguir aprendiendo?',
     ['Contenido para invertir informado y protegerte de estafas.', 'Préstamos sin interés.', 'Acciones de regalo.'], 0,
     'La CNV también te ayuda a conocer tu perfil de inversor.',
     'Revisá la tarjeta.', 'Seguir aprendiendo'),
  CH('¿Qué curso gratuito de finanzas personales da una constancia al aprobar?',
     ['El de Capacítate para el Empleo, de la Fundación Carlos Slim.', 'Ninguno: siempre se paga.', 'Solo los que duran cinco años.'], 0,
     'Es gratuito y en línea. También están los cursos del Banco Central.',
     'Revisá la tarjeta.', 'Seguir aprendiendo'),
  ])

LESSONS = [L10, L11, L12]
