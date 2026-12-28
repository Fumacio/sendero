"""Finanzas personales, Principiante. Unidad 4: Deudas, intereses e inflación."""
from autor import *

UNIT = 'Deudas, intereses e inflación'

L10 = L('fi1-10', 'El interés',
  'Entendés qué es el interés, calculás el interés simple de un préstamo y ves cómo crece el interés compuesto.',
  ['Qué es el interés', 'Calcular el interés simple', 'El interés compuesto', 'El interés a tu favor y en tu contra'],
  [
  C('Qué es el interés',
    'El **interés** es el precio del dinero en el tiempo. Si pedís prestado, pagás interés por usar plata que no es tuya. Si ahorrás o invertís, cobrás interés por prestarle tu plata a otro, por ejemplo a un banco.\n\n'
    'El interés se expresa con una **tasa**: un porcentaje por período, por mes o por año. Una tasa del 3 % mensual significa que por cada $100 se pagan $3 por mes.',
    facts=[('100 * 3 // 100', '3')]),
  CH('Pedís un préstamo. ¿Qué es el interés?',
     ['Lo que pagás por usar plata que no es tuya.', 'La plata que te prestan.', 'Un descuento por pagar antes.'], 0,
     'El interés es el precio del dinero en el tiempo: si pedís prestado, lo pagás; si ahorrás, lo cobrás.',
     'Es un precio.', 'Interés'),
  CH('Con una tasa del 4 % mensual, ¿cuánto interés se paga por mes por cada $100?',
     ['$4', '$40', '$0,40', '$104'], 0,
     'El 4 % de $100 es $4. Por eso la tasa se lee como “tantos pesos por cada cien”.',
     'Por ciento quiere decir “por cada cien”.', 'Interés', calc='100 * 4 / 100'),

  C('Interés simple',
    'En el **interés simple**, el interés se calcula siempre sobre el monto inicial, el **capital**:\n\n'
    '**interés = capital × tasa × tiempo**\n\n'
    'Si pedís $200.000 al 5 % mensual durante 3 meses, el interés es $200.000 × 0,05 × 3 = $30.000. En total devolvés $230.000.',
    facts=[('200000 * 5 * 3 // 100', '30000'), ('200000 + 30000', '230000')]),
  FI('Completá el interés simple.', ['$12.000'], ['$3.000', '$120.000'],
     'Cada mes se paga el 3 % de $100.000, que son $3.000. En 4 meses: $12.000.',
     'Calculá un mes y multiplicá por 4.', 'Interés simple',
     text='$100.000 al 3 % mensual durante 4 meses: interés de ___', calc='100000 * 3 / 100 * 4'),
  NU('Pedís $50.000 al 10 % mensual de interés simple durante 2 meses. ¿Cuánto devolvés en total?', 60000,
     'El interés es $50.000 × 0,10 × 2 = $10.000. En total devolvés $50.000 + $10.000 = $60.000.',
     'Calculá el interés y sumale el capital.', 'Interés simple', unit='$', calc='50000 + 50000 * 0.10 * 2'),

  C('Interés compuesto',
    'En el **interés compuesto**, cada período el interés se suma al capital, y el período siguiente se calcula sobre ese total: es interés sobre interés.\n\n'
    'Con $100.000 al 10 % mensual:\n\n'
    '- Mes 1: $100.000 + $10.000 = $110.000.\n'
    '- Mes 2: $110.000 + $11.000 = $121.000.\n'
    '- Mes 3: $121.000 + $12.100 = $133.100.\n\n'
    'Con interés simple, en 3 meses serían $130.000. La diferencia crece cuanto más tiempo pasa.',
    facts=[('100000 * 11 // 10', '110000'), ('110000 * 11 // 10', '121000'), ('121000 * 11 // 10', '133100'), ('100000 + 100000 * 10 * 3 // 100', '130000')]),
  CH('Depositás $200.000 al 10 % mensual con interés compuesto. ¿Cuánto tenés después de 2 meses?',
     ['$242.000', '$240.000', '$220.000', '$400.000'], 0,
     'Mes 1: $200.000 + $20.000 = $220.000. Mes 2: $220.000 + $22.000 = $242.000. Con interés simple serían $240.000.',
     'El segundo mes, el interés se calcula sobre $220.000.', 'Interés compuesto', calc='200000 * 1.1 * 1.1'),
  CH('¿Qué tiene de especial el interés compuesto?',
     ['Que el interés de cada mes se calcula también sobre los intereses anteriores.', 'Que el interés se calcula siempre sobre el capital inicial.', 'Que nunca cambia el saldo.'], 0,
     'En el compuesto, cada mes el interés se suma al capital: es interés sobre interés. El que se calcula siempre sobre el capital inicial es el simple.',
     'Es interés sobre interés.', 'Interés compuesto'),

  C('A favor o en contra',
    'El interés compuesto juega **a tu favor** cuando ahorrás o invertís: tu plata crece más cuanto antes empezás y cuanto más tiempo la dejás.\n\n'
    'Juega **en tu contra** cuando debés: si no pagás una deuda, los intereses se suman a lo que debés y la deuda crece sola. Por eso las deudas caras, como el saldo impago de la tarjeta, conviene cancelarlas cuanto antes.\n\n'
    '> **Idea clave:** antes de pedir prestado, mirá cuánto vas a devolver en total, no solo la cuota.'),
  CH('¿Cuándo juega en tu contra el interés compuesto?',
     ['Cuando tenés una deuda que no pagás.', 'Cuando ahorrás en una cuenta que paga intereses.', 'Cuando empezás a ahorrar joven.', 'Nunca.'], 0,
     'Si no pagás una deuda, los intereses se suman a lo que debés y la deuda crece sola.',
     'Pensá en qué pasa con una deuda que no se paga.', 'A favor o en contra'),
  TF('Para comparar préstamos alcanza con mirar el valor de la cuota.', False,
     'Una cuota baja puede esconder muchos meses de intereses. Hay que mirar cuánto vas a devolver en total.',
     'Revisá la idea clave de la tarjeta.', 'A favor o en contra'),
  ],
  [
  NU('¿Cuál es el interés simple de $300.000 al 2 % mensual durante 5 meses?', 30000,
     'Interés = capital × tasa × tiempo: $300.000 × 0,02 × 5 = $30.000.',
     'El 2 % es 0,02.', 'Interés simple', unit='$', calc='300000 * 0.02 * 5'),
  CH('¿Qué es el capital en un préstamo?',
     ['El monto que pedís prestado.', 'El interés de cada mes.', 'La cuota que pagás.', 'La tasa anual.'], 0,
     'El capital es el monto inicial: lo que te prestan. El interés se calcula sobre él.',
     'Revisá la tarjeta del interés simple.', 'Interés simple'),
  FI('Completá cuánto devolvés en total.', ['$96.000'], ['$64.000', '$16.000'],
     'Devolvés el capital más el interés: $80.000 + $16.000 = $96.000.',
     'Sumá el interés al capital.', 'Interés simple',
     text='Pedís $80.000 y pagás $16.000 de interés. Total: ___', calc='80000 + 16000'),
  MA('Uní cada caso con su interés simple.',
     [['$100.000 al 5 % por 1 mes', '$5.000'], ['$100.000 al 5 % por 4 meses', '$20.000'], ['$200.000 al 5 % por 4 meses', '$40.000']],
     'Capital × tasa × tiempo: si se duplica el tiempo o el capital, se duplica el interés.',
     'Empezá por el de un mes.', 'Interés simple',
     calc=['100000 * 5 / 100 * 1', '100000 * 5 / 100 * 4', '200000 * 5 / 100 * 4']),
  TF('Con el interés compuesto, cuanto antes empezás a ahorrar, más crece tu plata.', True,
     'Cada mes de más suma interés sobre interés: el tiempo es lo que más hace crecer el ahorro.',
     'Revisá la última tarjeta.', 'A favor o en contra'),
  CH('Tenés $50.000 al 10 % mensual compuesto. ¿Cuánto tenés después de 2 meses?',
     ['$60.500', '$60.000', '$55.000', '$100.000'], 0,
     'Mes 1: $55.000. Mes 2: $55.000 + $5.500 = $60.500. Con interés simple serían $60.000.',
     'El segundo mes, el interés se calcula sobre $55.000.', 'Interés compuesto', calc='50000 * 1.1 * 1.1'),
  CH('Por el interés compuesto, ¿qué deuda conviene cancelar primero?',
     ['El saldo impago de la tarjeta, que tiene una tasa alta.', 'Una deuda sin interés con un familiar.', 'Una compra en cuotas sin interés.'], 0,
     'Una deuda con tasa alta crece sola si no la pagás: los intereses se suman a lo que debés.',
     '¿Cuál tiene la tasa más alta?', 'A favor o en contra'),
  OR('Ordená los pasos para calcular un mes de interés compuesto.',
     ['Tomás el saldo del mes anterior.', 'Calculás el interés sobre ese saldo.', 'Sumás el interés al saldo.'],
     'Cada mes se parte del saldo anterior, que ya incluye los intereses de antes. Por eso crece más rápido.',
     'Lo primero es saber sobre qué monto se calcula.', 'Interés compuesto'),
  ])


L11 = L('fi1-11', 'La tarjeta de crédito',
  'Entendés el resumen de la tarjeta, la diferencia entre pagar el total y el mínimo, las cuotas y el costo financiero total.',
  ['Cómo funciona la tarjeta', 'Pago total y pago mínimo', 'Cuotas con y sin interés', 'El costo financiero total (CFT)'],
  [
  C('Cómo funciona',
    'La tarjeta de crédito te deja comprar hoy y pagar después. Lo que comprás en el mes se junta en el **resumen**, que tiene una fecha de **cierre** (hasta ahí entran las compras) y una de **vencimiento** (hasta ahí podés pagar sin recargo).\n\n'
    'Si pagás el total antes del vencimiento, no pagás intereses: es como pagar en efectivo, pero unos días después.\n\n'
    'El **límite** es cuánto podés gastar como máximo. No es plata tuya: es plata prestada.'),
  TF('El límite de la tarjeta es plata tuya que tenés disponible.', False,
     'El límite es plata prestada: todo lo que uses lo vas a tener que pagar.',
     'Revisá el final de la tarjeta.', 'Tarjeta'),
  CH('¿Hasta cuándo podés pagar el resumen sin recargo?',
     ['Hasta la fecha de vencimiento.', 'Hasta la fecha de cierre.', 'Hasta fin de año.', 'Hasta que llegue el resumen siguiente.'], 0,
     'El cierre marca hasta cuándo entran las compras; el vencimiento, hasta cuándo podés pagar sin recargo.',
     'Son dos fechas distintas: una para comprar y otra para pagar.', 'Tarjeta'),

  C('Pago total y pago mínimo',
    'En el resumen vas a ver dos montos: el **pago total** y el **pago mínimo**.\n\n'
    'Si pagás el mínimo, no te atrasás, pero el resto queda como deuda y genera intereses altos, que se suman al resumen siguiente.\n\n'
    'Ejemplo: tu resumen es de $400.000 y el mínimo, de $40.000. Si pagás solo el mínimo, financiás $360.000. Con una tasa del 6 % mensual, el mes que viene se suman $21.600 de intereses, más impuestos.',
    facts=[('400000 - 40000', '360000'), ('360000 * 6 // 100', '21600')]),
  NU('Tu resumen es de $300.000 y pagás el mínimo de $30.000. ¿Cuánto queda financiado?', 270000,
     '$300.000 − $30.000 = $270.000. Ese saldo genera intereses el mes siguiente.',
     'Restá lo que pagaste al total.', 'Pago mínimo', unit='$', calc='300000 - 30000'),
  CH('Pagás solo el mínimo del resumen. ¿Qué pasa con el resto?',
     ['Queda como deuda y genera intereses altos.', 'Se perdona.', 'Pasa al mes siguiente sin costo.'], 0,
     'Pagando el mínimo no te atrasás, pero el resto queda financiado y los intereses se suman al resumen siguiente.',
     'Nada es gratis en la tarjeta.', 'Pago mínimo'),

  C('Cuotas',
    'Pagar en **cuotas sin interés** reparte un precio en varios meses sin costo extra, aunque compromete tus ingresos futuros: antes de sumar otra, mirá cuántas cuotas ya tenés.\n\n'
    'Las **cuotas con interés** suben el precio final. Para saber cuánto, multiplicá la cuota por la cantidad de cuotas y comparalo con el precio de contado.\n\n'
    'Ejemplo: un producto de $300.000 en 6 cuotas de $62.000 cuesta en total $372.000, es decir, $72.000 más.',
    facts=[('62000 * 6', '372000'), ('372000 - 300000', '72000')]),
  FI('Completá el precio final en cuotas.', ['$300.000'], ['$250.000', '$37.000'],
     'Multiplicás la cuota por la cantidad de cuotas: $25.000 × 12 = $300.000.',
     'Multiplicá la cuota por 12.', 'Cuotas',
     text='12 cuotas de $25.000 = ___', calc='25000 * 12'),
  CH('Una heladera cuesta $900.000 de contado o 10 cuotas de $108.000. ¿Cuánto más pagás en cuotas?',
     ['$180.000', '$108.000', '$1.080.000', '$90.000'], 0,
     'En cuotas pagás $108.000 × 10 = $1.080.000, que son $180.000 más que de contado.',
     'Calculá el total en cuotas y restale el precio de contado.', 'Cuotas', calc='108000 * 10 - 900000'),

  C('El costo financiero total',
    'Cuando financiás algo, la tasa de interés no es el único costo: también hay impuestos, seguros y comisiones. El **costo financiero total (CFT)** los suma a todos y te dice cuánto cuesta de verdad la financiación, como un porcentaje anual.\n\n'
    'En la Argentina, los bancos y los comercios tienen que informarlo de forma bien visible.\n\n'
    'Para comparar dos préstamos o dos planes de cuotas, mirá el CFT: el más bajo es el más barato.'),
  CH('Tenés dos ofertas de préstamo. ¿Qué dato conviene comparar?',
     ['El costo financiero total (CFT).', 'Solo la tasa de interés.', 'Solo el valor de la cuota.', 'Qué banco tiene más sucursales.'], 0,
     'El CFT suma la tasa, los impuestos y los demás cargos: es el costo real. La tasa sola o la cuota sola pueden engañar.',
     'Buscá el dato que suma todos los costos.', 'CFT'),
  CH('¿Qué suma el costo financiero total (CFT)?',
     ['La tasa de interés, los impuestos, los seguros y las comisiones.', 'Solo la tasa de interés.', 'Solo el valor de la cuota.'], 0,
     'El CFT junta todos los costos de financiarte, no solo la tasa. Por eso sirve para comparar.',
     'Es el costo total.', 'CFT'),
  ],
  [
  CH('¿Qué pasa si pagás el total del resumen antes del vencimiento?',
     ['No pagás intereses.', 'Pagás intereses igual.', 'Te bajan el límite.', 'Te cobran una multa.'], 0,
     'Pagando el total a tiempo, la tarjeta no te cobra intereses: es como pagar en efectivo unos días después.',
     'Revisá la primera tarjeta.', 'Tarjeta'),
  NU('Financiás $200.000 de la tarjeta al 6 % mensual. ¿Cuánto interés se suma el mes siguiente, sin contar impuestos?', 12000,
     '$200.000 × 0,06 = $12.000 de intereses, y sobre eso se suman impuestos.',
     'El 6 % es 0,06.', 'Pago mínimo', unit='$', calc='200000 * 0.06'),
  FI('Completá cuánto queda financiado.', ['$450.000'], ['$550.000', '$50.000'],
     'Lo que no pagaste queda financiado: $500.000 − $50.000 = $450.000.',
     'Restá lo que pagaste al total.', 'Pago mínimo',
     text='Resumen $500.000 − pago mínimo $50.000 = ___', calc='500000 - 50000'),
  MA('Uní cada parte del resumen con su significado.',
     [['Cierre', 'Último día en que entran las compras'], ['Vencimiento', 'Último día para pagar sin recargo'], ['Pago mínimo', 'Lo menos que podés pagar sin atrasarte'], ['Límite', 'Lo máximo que podés gastar']],
     'Son los cuatro datos que tenés que mirar en cada resumen.',
     'Empezá por las dos fechas.', 'Tarjeta'),
  CH('6 cuotas de $45.000 contra $240.000 de contado. ¿Cuánto más pagás en cuotas?',
     ['$30.000', '$270.000', '$45.000', '$240.000'], 0,
     'En cuotas pagás $45.000 × 6 = $270.000: $30.000 más que de contado.',
     'Calculá el total en cuotas y restale el contado.', 'Cuotas', calc='45000 * 6 - 240000'),
  TF('Las cuotas sin interés no afectan tus ingresos futuros.', False,
     'No suben el precio, pero cada cuota sale de tus ingresos de los meses que vienen.',
     'Revisá la tarjeta de las cuotas.', 'Cuotas'),
  CH('Entre dos planes de cuotas, ¿cuál conviene?',
     ['El de CFT más bajo.', 'El de cuota más baja.', 'El de más cuotas.', 'El de menos cuotas.'], 0,
     'Una cuota baja puede venir con más meses y más intereses. El CFT más bajo es el más barato.',
     'Buscá el dato que suma todos los costos.', 'CFT'),
  OR('Ordená las etapas del ciclo de la tarjeta.',
     ['Hacés compras durante el mes.', 'Llega la fecha de cierre.', 'Recibís el resumen.', 'Pagás antes del vencimiento.'],
     'Las compras se juntan hasta el cierre, después llega el resumen y tenés hasta el vencimiento para pagarlo.',
     'El cierre es antes que el vencimiento.', 'Tarjeta'),
  ])


L12 = L('fi1-12', 'La inflación',
  'Entendés qué es la inflación, cómo te quita poder de compra y qué podés hacer para que tus ahorros no pierdan valor.',
  ['Qué es la inflación', 'El poder de compra', 'Ganarle o no a la inflación', 'Cuidar tus ahorros'],
  [
  C('Qué es la inflación',
    'La **inflación** es la suba general y sostenida de los precios. No es que algo aumente una vez: es que casi todo sube, mes a mes.\n\n'
    'Se mide con un porcentaje. En la Argentina, el INDEC publica todos los meses el índice de precios al consumidor (IPC). Si la inflación de un mes fue del 3 %, lo que costaba $100.000 pasa a costar, en promedio, $103.000.',
    facts=[('100000 * 103 // 100', '103000')]),
  CH('La inflación del mes fue del 4 %. Algo que costaba $50.000, ¿cuánto pasa a costar?',
     ['$52.000', '$54.000', '$50.400', '$70.000'], 0,
     'El 4 % de $50.000 es $2.000. El nuevo precio es $52.000.',
     'Calculá el 4 % y sumalo.', 'Inflación', calc='50000 * 1.04'),
  TF('Si un solo producto sube de precio, eso ya es inflación.', False,
     'La inflación es una suba general y sostenida: casi todos los precios, mes a mes. Que suba un producto no alcanza.',
     'Revisá la definición de la tarjeta.', 'Inflación'),

  C('El poder de compra',
    'Con inflación, la misma cantidad de plata compra menos cosas: pierde **poder de compra**.\n\n'
    'Si tenés $100.000 guardados y los precios suben un 25 % en un año, al final del año esos $100.000 alcanzan para lo que antes costaba $80.000. Perdiste un 20 % de poder de compra, aunque el billete diga lo mismo.\n\n'
    'Por eso, con inflación, guardar plata sin que rinda nada es perderla de a poco.',
    facts=[('100000 * 100 // 125', '80000'), ('(100000 - 80000) * 100 // 100000', '20')]),
  CH('Tenés plata guardada que no rinde nada y hay inflación. ¿Qué le pasa?',
     ['Pierde poder de compra: alcanza para menos cosas.', 'Gana valor, porque los precios suben.', 'No le pasa nada, porque el billete dice lo mismo.'], 0,
     'Con inflación, la misma plata compra menos. Aunque el billete diga lo mismo, perdés poder de compra.',
     'Pensá en qué podés comprar con esa plata.', 'Poder de compra'),
  CH('Los precios suben un 25 % en un año. ¿Para cuánto alcanzan $200.000 guardados, a precios de antes?',
     ['$160.000', '$150.000', '$250.000', '$175.000'], 0,
     'Dividís por 1,25: $200.000 ÷ 1,25 = $160.000. Restar el 25 % daría $150.000, que no es lo mismo.',
     'Dividí por 1,25.', 'Poder de compra', calc='200000 / 1.25'),

  C('Ganarle o no a la inflación',
    'Cuando tu ahorro rinde un interés, lo que importa es si esa tasa le gana a la inflación. La diferencia se llama **tasa real**.\n\n'
    'Una forma aproximada de verlo: **tasa real ≈ tasa de interés − inflación**.\n\n'
    '- Si tu ahorro rinde 2 % por mes y la inflación es del 3 %, la tasa real es de -1 %: perdés poder de compra.\n'
    '- Si rinde 3 % y la inflación es del 2 %, ganás un 1 %.\n\n'
    'La cuenta exacta da un poco distinto, pero para comparar alcanza.'),
  NU('Tu ahorro rinde un 4 % mensual y la inflación del mes fue del 3 %. ¿Cuál es la tasa real aproximada?', 1,
     'Tasa real ≈ tasa de interés − inflación: 4 % − 3 % = 1 %. Le ganás a la inflación por poco.',
     'Restá la inflación a lo que rinde.', 'Tasa real', unit='%', calc='4 - 3'),
  CH('La inflación es más alta que lo que rinde tu ahorro. ¿Cómo es la tasa real?',
     ['Negativa: perdés poder de compra.', 'Positiva: ganás poder de compra.', 'Cero: quedás igual.'], 0,
     'Si la inflación supera lo que rinde tu ahorro, la tasa real es negativa: tu plata compra cada vez menos.',
     'Restá la inflación a lo que rinde.', 'Tasa real'),

  C('Cuidar tus ahorros',
    'Algunas ideas generales para que la inflación no se coma tus ahorros:\n\n'
    '- Que el ahorro **rinda algo**, en vez de estar quieto.\n'
    '- **Comparar** lo que rinde con la inflación, no con el mes anterior.\n'
    '- **Adelantar compras necesarias** que ya tenías planeadas, sin caer en comprar de más.\n'
    '- **Diversificar**: no tener todo en un solo lugar.\n\n'
    '> **Ojo:** este curso es educación financiera general, no un consejo de inversión. Antes de invertir, informate bien y, si podés, consultá a un profesional.'),
  CH('¿Cuál de estas ideas ayuda a cuidar tus ahorros de la inflación?',
     ['Que rindan algo en vez de estar quietos.', 'Guardarlos todos en efectivo en tu casa.', 'Comprar de más todo lo que esté en oferta.', 'Dejarlos en una cuenta que no paga nada.'], 0,
     'La plata quieta pierde poder de compra. Que rinda algo, aunque sea poco, reduce la pérdida.',
     'Revisá la primera idea de la tarjeta.', 'Cuidar tus ahorros'),
  CH('¿Qué significa diversificar tus ahorros?',
     ['No tener todo en un solo lugar.', 'Poner todo en lo que más rinde.', 'Gastar los ahorros en cosas distintas.'], 0,
     'Diversificar es repartir: si algo sale mal, no te afecta todo tu ahorro.',
     'Es lo contrario de poner todo junto.', 'Cuidar tus ahorros'),
  ],
  [
  NU('La inflación del mes fue del 5 %. Algo que costaba $40.000, ¿cuánto pasa a costar?', 42000,
     'El 5 % de $40.000 es $2.000, así que pasa a costar $42.000.',
     'Sumale el 5 % al precio.', 'Inflación', unit='$', calc='40000 * 1.05'),
  CH('¿Qué mide el IPC?',
     ['Cómo cambian los precios que pagan los consumidores.', 'Cuánto gana cada persona.', 'Cuánto debe el país.', 'El valor del dólar.'], 0,
     'El índice de precios al consumidor sigue los precios de lo que compran los hogares. Con él se mide la inflación.',
     'IPC quiere decir índice de precios al consumidor.', 'Inflación'),
  FI('Completá la tasa real aproximada.', ['-3 %'], ['3 %', '7 %'],
     'Tasa real ≈ 2 % − 5 % = -3 %. Es negativa: tu ahorro pierde poder de compra.',
     'Restá la inflación a la tasa. ¿Qué es más grande?', 'Tasa real',
     text='Rinde 2 % por mes, inflación del 5 %: tasa real de ___', calc='2 - 5'),
  MA('Uní cada caso con su tasa real aproximada.',
     [['Rinde 4 %, inflación 2 %', 'Ganás 2 %'], ['Rinde 3 %, inflación 3 %', 'Quedás igual: 0 %'], ['Rinde 1 %, inflación 4 %', 'Perdés 3 %']],
     'En cada caso, restás la inflación a lo que rinde. Si da negativo, perdés poder de compra.',
     'Restá la inflación a lo que rinde.', 'Tasa real',
     calc=['4 - 2', '3 - 3', '4 - 1']),
  CH('¿Cuál de estas situaciones es inflación?',
     ['Casi todos los precios suben mes a mes.', 'Sube el precio del tomate por una helada.', 'Un comercio aumenta un solo producto.'], 0,
     'La inflación es la suba general y sostenida de los precios. Que suba un solo producto no es inflación.',
     'Fijate en las palabras general y sostenida.', 'Inflación'),
  CH('Tenés $300.000 guardados sin rendir y la inflación del año fue del 50 %. ¿Para cuánto alcanzan, a precios de antes?',
     ['$200.000', '$150.000', '$450.000', '$250.000'], 0,
     'Dividís por 1,5: $300.000 ÷ 1,5 = $200.000. Perdiste un tercio de poder de compra.',
     'Dividí por 1,5.', 'Poder de compra', calc='300000 / 1.5'),
  TF('Este curso te recomienda en qué producto invertir tus ahorros.', False,
     'Es educación financiera general. Antes de invertir, informate bien y, si podés, consultá a un profesional.',
     'Revisá el aviso de la última tarjeta.', 'Cuidar tus ahorros'),
  OR('Ordená estos ahorros de mayor a menor tasa real, con una inflación del 3 % mensual.',
     ['Rinde 5 % por mes', 'Rinde 3 % por mes', 'Rinde 1 % por mes', 'No rinde nada'],
     'Con 3 % de inflación, las tasas reales son 2 %, 0 %, -2 % y -3 %. Cuanto menos rinde, más poder de compra perdés.',
     'Restá 3 % a cada uno.', 'Tasa real'),
  ])

LESSONS = [L10, L11, L12]
