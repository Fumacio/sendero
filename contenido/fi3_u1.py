"""Finanzas personales, Avanzado. Unidad 1: Tasas e inflación.

Los números van como se escriben en la Argentina: $45.000, 12,5 %. Cada cuenta de una tarjeta va en facts,
y cada ejercicio con números lleva calc para que construir.py rehaga la cuenta.
"""
from autor import *

UNIT = 'Tasas e inflación'

L1 = L('fi3-01', 'Tasas',
  'Pasás de una tasa nominal anual a una mensual y a una efectiva anual, y calculás la tasa real con la cuenta exacta.',
  ['La tasa nominal anual', 'La tasa mensual', 'La tasa efectiva anual', 'La tasa real'],
  [
  C('La tasa nominal anual',
    'La **TNA**, la tasa nominal anual, es la tasa que se anuncia en un plazo fijo, una cuenta o un préstamo.\n\n'
    'Si los intereses no se suman al capital, la cuenta es directa: una TNA del 36 % sobre $1.000.000 da $360.000 de interés en un año.\n\n'
    'Pero la TNA no cuenta que los intereses se pueden **reinvertir** y generar más intereses. Por eso, para comparar, hacen falta otras dos tasas: la mensual y la efectiva.',
    facts=[('1000000 * 36 // 100', '360000')]),
  NU('Depositás $500.000 a una TNA del 30 % durante un año, sin sumar los intereses al capital. ¿Cuánto interés cobrás?', 150000,
     '$500.000 × 30 ÷ 100 = $150.000.',
     'Calculá el 30 %.', 'TNA', unit='$', calc='500000 * 30 / 100'),
  CH('¿Qué indica la TNA?',
     ['La tasa anual que se anuncia, sin contar que los intereses se reinvierten.', 'Lo que crece tu plata si reinvertís todo.', 'La inflación del año.'], 0,
     'La TNA es la tasa del aviso. Lo que crece tu plata reinvirtiendo lo muestra la TEA.',
     'La N es de nominal.', 'TNA'),

  C('La tasa mensual',
    'Para una inversión o un préstamo mensual, la **tasa mensual** es la TNA dividida por 12. Con una TNA del 30 %, la tasa mensual es del 2,5 %.\n\n'
    'Al revés, si conocés la tasa mensual, la TNA es la mensual por 12: un 3 % por mes es una TNA del 36 %.\n\n'
    'Con la tasa mensual podés calcular cuánto ganás o pagás cada mes.',
    facts=[('30 / 12', '2.5'), ('3 * 12', '36')]),
  NU('Una inversión tiene una TNA del 42 %. ¿Cuál es la tasa mensual?', 3.5,
     '42 % ÷ 12 = 3,5 % por mes.',
     'Dividí por 12.', 'Tasa mensual', unit='%', calc='42 / 12'),
  MA('Uní cada TNA con su tasa mensual.',
     [['TNA del 24 %', '2 % por mes'], ['TNA del 36 %', '3 % por mes'], ['TNA del 60 %', '5 % por mes']],
     'En cada caso, la TNA dividida por 12.',
     'Dividí cada una por 12.', 'Tasa mensual', calc=['24 / 12', '36 / 12', '60 / 12']),

  C('La tasa efectiva anual',
    'Si reinvertís los intereses cada mes, tu plata crece más que la TNA. Eso lo mide la **TEA**, la tasa efectiva anual:\n\n'
    '**TEA = (1 + tasa mensual) elevado a 12 − 1**\n\n'
    'Con un 2,5 % mensual reinvertido, la TEA es del 34,5 %: más que la TNA del 30 %.\n\n'
    '> **Idea clave:** para comparar inversiones o préstamos con distintos plazos, usá tasas efectivas.',
    facts=[('round((1.025 ** 12 - 1) * 100, 1)', '34.5')]),
  CH('Reinvertís los intereses todos los meses. ¿Qué tasa muestra cuánto crece tu plata en un año?',
     ['La TEA.', 'La TNA.', 'La tasa mensual.'], 0,
     'La TEA tiene en cuenta que los intereses reinvertidos generan más intereses.',
     'La E es de efectiva.', 'TEA'),
  TF('Con un 2,5 % mensual reinvertido, en un año tu plata crece más del 30 %.', True,
     'Es así: la TEA da un 34,5 %. Reinvertir suma intereses sobre intereses.',
     'Revisá el ejemplo de la tarjeta.', 'TEA'),

  C('La tasa real',
    'La **tasa real** dice cuánto gana tu plata después de la inflación. En el Principiante viste la cuenta aproximada: tasa menos inflación. La cuenta exacta es:\n\n'
    '**tasa real = (1 + tasa) ÷ (1 + inflación) − 1**\n\n'
    'Si tu plata rinde un 40 % en el año y la inflación es del 25 %, la tasa real es del 12 %, no del 15 %: 1,40 ÷ 1,25 = 1,12.\n\n'
    'Cuanto más altas son las tasas, más se aleja la cuenta aproximada de la exacta.',
    facts=[('round((1.40 / 1.25 - 1) * 100)', '12'), ('40 - 25', '15')]),
  CH('Tu plata rinde un 40 % en el año y la inflación fue del 25 %. ¿Cuál es la tasa real, con la cuenta exacta?',
     ['12 %', '15 %', '65 %'], 0,
     '1,40 ÷ 1,25 = 1,12: la tasa real es del 12 %. El 15 % es la cuenta aproximada.',
     'Dividí 1,40 por 1,25.', 'Tasa real', calc='(1.40 / 1.25 - 1) * 100'),
  CL('Clasificá cada caso: ¿le ganás a la inflación o perdés?', ['Le ganás', 'Perdés'],
     [('Rinde 30 %, inflación 20 %', 0), ('Rinde 50 %, inflación 45 %', 0), ('Rinde 20 %, inflación 30 %', 1), ('No rinde nada, inflación 10 %', 1)],
     'Le ganás cuando lo que rinde tu plata es más que la inflación. Si es menos, la tasa real es negativa.',
     'Compará los dos números de cada caso.', 'Tasa real'),
  ],
  [
  CH('¿Por qué la TNA no te dice todo lo que podés ganar?',
     ['Porque no cuenta que los intereses reinvertidos generan más intereses.', 'Porque es una tasa mensual.', 'Porque ya descuenta la inflación.'], 0,
     'La TNA es nominal: no tiene en cuenta el interés compuesto. Para eso está la TEA.',
     'Pensá en el interés compuesto.', 'TNA'),
  NU('Ponés $800.000 a una TNA del 25 % por un año, sin reinvertir. ¿Cuánto interés cobrás?', 200000,
     '$800.000 × 25 ÷ 100 = $200.000.',
     'Calculá el 25 %.', 'TNA', unit='$', calc='800000 * 25 / 100'),
  NU('Una tasa es del 3 % mensual. ¿Cuál es la TNA?', 36,
     'La TNA es la tasa mensual por 12: 3 % × 12 = 36 %.',
     'Multiplicá por 12.', 'Tasa mensual', unit='%', calc='3 * 12'),
  CH('Una TNA del 48 %, ¿qué tasa mensual da?',
     ['4 %', '48 %', '12 %'], 0,
     '48 % ÷ 12 = 4 % por mes.',
     'Dividí por 12.', 'Tasa mensual', calc='48 / 12'),
  NU('Tu plata rinde un 3 % por mes y reinvertís los intereses. Si ponés $100.000, ¿cuánto tenés después de 2 meses?', 106090,
     'Mes 1: $100.000 × 1,03 = $103.000. Mes 2: $103.000 × 1,03 = $106.090.',
     'Aplicá el 3 % dos veces.', 'TEA', unit='$', calc='100000 * 1.03 ** 2'),
  CH('Con la misma TNA, ¿qué hace crecer más tu plata?',
     ['Reinvertir los intereses cada mes.', 'Retirar los intereses cada mes.', 'Dejar la plata sin invertir.'], 0,
     'Si reinvertís, los intereses también ganan intereses: es el interés compuesto.',
     'Pensá en la TEA.', 'TEA'),
  NU('Tu plata rinde un 60 % en el año y la inflación es del 50 %. ¿Cuál es la tasa real exacta, con un decimal?', 6.7,
     '1,60 ÷ 1,50 = 1,0667: la tasa real es de alrededor del 6,7 %. La cuenta aproximada daría 10 %.',
     'Dividí 1,60 por 1,50.', 'Tasa real', unit='%', tol=0.05, calc='(1.60 / 1.50 - 1) * 100'),
  TF('Con la cuenta exacta, la tasa real da un poco menos que la resta entre la tasa y la inflación.', True,
     'Es así: con un 40 % de tasa y un 25 % de inflación, la resta da 15 % y la cuenta exacta, 12 %.',
     'Revisá el ejemplo de la tarjeta.', 'Tasa real'),
  ])


L2 = L('fi3-02', 'Plazo fijo',
  'Sabés cómo funciona un plazo fijo, calculás su interés por días, conocés el plazo fijo UVA y qué cubre la garantía de los depósitos.',
  ['Cómo funciona', 'Calcular el interés', 'El plazo fijo UVA', 'La garantía de los depósitos'],
  [
  C('Cómo funciona',
    'En un **plazo fijo** le prestás tu plata al banco por un tiempo y el banco te paga un interés acordado. El plazo mínimo es de **30 días**.\n\n'
    'En el tradicional, la tasa queda fija desde el principio y, en general, no podés sacar la plata antes de que venza.\n\n'
    'Al vencer, cobrás el capital más los intereses, o lo renovás. Lo podés hacer desde la app o el home banking.'),
  CH('¿Qué pasa si necesitás la plata de un plazo fijo tradicional antes de que venza?',
     ['En general no la podés sacar hasta el vencimiento.', 'La sacás cuando quieras, sin costo.', 'El banco te la devuelve con el doble de interés.'], 0,
     'El plazo fijo tradicional inmoviliza la plata hasta que vence. Por eso no es para el dinero que podés necesitar antes.',
     'Se llama plazo fijo por algo.', 'Cómo funciona'),
  OR('Ordená cómo funciona un plazo fijo.',
     ['Elegís el monto y el plazo.', 'El banco te dice la tasa.', 'Esperás hasta el vencimiento.', 'Cobrás el capital más los intereses.'],
     'Primero armás el plazo fijo, después esperás y, al vencer, cobrás todo junto.',
     'Lo último es cobrar.', 'Cómo funciona'),

  C('Calcular el interés',
    'El interés de un plazo fijo se calcula por días:\n\n'
    '**interés = capital × TNA × días ÷ 365**\n\n'
    'Con $1.000.000 a una TNA del 36 % durante 30 días, el interés es de $29.589.\n\n'
    'Si al vencer renovás el capital **y** los intereses, el plazo fijo siguiente gana intereses sobre esos intereses: el interés compuesto trabaja a tu favor.',
    facts=[('round(1000000 * 36 * 30 / 36500)', '29589')]),
  NU('Ponés $2.000.000 en un plazo fijo a 30 días con una TNA del 30 %. ¿Cuánto interés cobrás? Redondeá a pesos.', 49315,
     '$2.000.000 × 0,30 × 30 ÷ 365 = $49.315, redondeado.',
     'Capital por TNA por días, dividido por 365.', 'Calcular el interés', unit='$', calc='2000000 * 30 / 100 * 30 / 365'),
  CH('En la cuenta del plazo fijo, ¿por qué se divide por 365?',
     ['Porque la tasa es anual y el plazo está en días.', 'Porque el banco cobra un día de comisión.', 'Porque es la inflación del año.'], 0,
     'La TNA es por año, así que para un plazo en días se toma la parte proporcional: días ÷ 365.',
     'Un año tiene 365 días.', 'Calcular el interés'),

  C('El plazo fijo UVA',
    'En el **plazo fijo UVA**, tu capital se ajusta por la **inflación** y, además, gana una tasa. La UVA es una unidad que se actualiza todos los días según la inflación.\n\n'
    'Sirve para proteger tus ahorros cuando la inflación es alta. Tiene un plazo mínimo más largo que el tradicional.\n\n'
    '> **Ojo:** si la inflación baja mucho, un plazo fijo UVA puede rendir menos que uno tradicional. No sabés de antemano cuánto vas a cobrar en pesos.'),
  CH('¿Qué tiene de distinto el plazo fijo UVA?',
     ['El capital se ajusta por la inflación y, además, gana una tasa.', 'Paga siempre el doble que el tradicional.', 'No tiene plazo.'], 0,
     'El UVA sigue a la inflación, así que te protege si los precios suben mucho.',
     'Pensá en la inflación.', 'Plazo fijo UVA'),
  TF('Si la inflación baja mucho, un plazo fijo UVA puede rendir menos que uno tradicional.', True,
     'Es así: el UVA sigue a la inflación. Si la inflación baja, el ajuste es chico y el tradicional puede rendir más.',
     'Revisá el aviso de la tarjeta.', 'Plazo fijo UVA'),

  C('La garantía de los depósitos',
    'Los depósitos en los bancos, como las cajas de ahorro y los plazos fijos, tienen una **garantía**: si el banco quiebra, se devuelve hasta un monto máximo por persona en cada banco. Ese monto lo fija el Banco Central, y el vigente está en sedesa.com.ar.\n\n'
    'No todo tiene esa garantía:\n\n'
    '- La plata en una **billetera virtual** no es un depósito en un banco.\n'
    '- Los **fondos comunes de inversión**, los bonos y las acciones tampoco son depósitos.'),
  CL('Clasificá cada lugar: ¿tiene la garantía de los depósitos?', ['Tiene la garantía', 'No la tiene'],
     [('Un plazo fijo en un banco', 0), ('Tu caja de ahorro en un banco', 0), ('La plata en una billetera virtual', 1), ('Un fondo común de inversión', 1)],
     'La garantía cubre los depósitos en los bancos. La billetera virtual y los fondos comunes no son depósitos.',
     '¿Cuáles son depósitos en un banco?', 'Garantía'),
  CH('¿Dónde ves el monto vigente que cubre la garantía de los depósitos?',
     ['En la página de SEDESA.', 'En el ticket del supermercado.', 'En el perfil de un desconocido en redes.'], 0,
     'El monto lo fija el Banco Central y se publica en la página de SEDESA, la empresa que administra la garantía.',
     'Revisá la tarjeta.', 'Garantía'),
  ],
  [
  CH('¿Cuál es el plazo mínimo de un plazo fijo tradicional?',
     ['30 días.', '1 día.', '5 años.'], 0,
     'El plazo mínimo es de 30 días.',
     'Es un mes, más o menos.', 'Cómo funciona'),
  CH('Venció tu plazo fijo. ¿Qué podés hacer?',
     ['Cobrar el capital y los intereses, o renovarlo.', 'Nada: la plata queda en el banco para siempre.', 'Pagar una multa para retirarla.'], 0,
     'Al vencer, elegís: cobrás todo o lo renovás por otro plazo.',
     'Ya venció.', 'Cómo funciona'),
  NU('Ponés $1.500.000 a 60 días con una TNA del 36 %. ¿Cuánto interés cobrás? Redondeá a pesos.', 88767,
     '$1.500.000 × 0,36 × 60 ÷ 365 = $88.767, redondeado.',
     'Capital por TNA por días, dividido por 365.', 'Calcular el interés', unit='$', calc='1500000 * 36 / 100 * 60 / 365'),
  NU('Cada mes cobrás un 2,5 % y renovás todo, capital e intereses. Si empezás con $1.000.000, ¿cuánto tenés después de 2 meses?', 1050625,
     'Mes 1: $1.000.000 × 1,025 = $1.025.000. Mes 2: $1.025.000 × 1,025 = $1.050.625.',
     'Aplicá el 2,5 % dos veces.', 'Calcular el interés', unit='$', calc='1000000 * 1.025 ** 2'),
  CH('¿Qué es la UVA?',
     ['Una unidad que se actualiza todos los días según la inflación.', 'Una moneda extranjera.', 'Un impuesto a los ahorros.'], 0,
     'La UVA sigue a la inflación. Por eso un plazo fijo UVA protege tus ahorros cuando los precios suben.',
     'Revisá la tarjeta del UVA.', 'Plazo fijo UVA'),
  CH('Esperás que la inflación suba mucho. ¿Qué plazo fijo te protege mejor?',
     ['El UVA.', 'El tradicional.', 'Los dos por igual.'], 0,
     'El UVA ajusta tu capital por la inflación. El tradicional tiene una tasa fija que puede quedar por debajo.',
     '¿Cuál sigue a la inflación?', 'Plazo fijo UVA'),
  TF('La plata que dejás en una billetera virtual tiene la misma garantía que un depósito en un banco.', False,
     'La plata en una billetera virtual no es un depósito en un banco, así que no tiene esa garantía.',
     'Revisá la lista de la tarjeta.', 'Garantía'),
  CH('¿Quién fija el monto máximo de la garantía de los depósitos?',
     ['El Banco Central.', 'Cada persona.', 'La billetera virtual.'], 0,
     'Lo fija el Banco Central, y el monto vigente está en la página de SEDESA.',
     'Es el que controla a los bancos.', 'Garantía'),
  ])


L3 = L('fi3-03', 'El tiempo a tu favor',
  'Usás la regla del 72, ves cómo crecen los aportes de cada mes, comparás empezar antes o después y calculás el costo de esperar.',
  ['La regla del 72', 'Aportes de cada mes', 'Empezar antes', 'El costo de esperar'],
  [
  C('La regla del 72',
    'La **regla del 72** estima en cuántos años se duplica tu plata con interés compuesto:\n\n'
    '**años para duplicar ≈ 72 ÷ tasa anual**\n\n'
    'Con una tasa del 8 % anual, tu plata se duplica en unos 9 años. Con un 12 %, en 6.\n\n'
    'Usala con tasas **reales**, después de la inflación: así sabés cuándo se duplica lo que podés comprar.',
    facts=[('72 // 8', '9'), ('72 // 12', '6')]),
  NU('Según la regla del 72, ¿en cuántos años se duplica tu plata con una tasa del 9 % anual?', 8,
     '72 ÷ 9 = 8 años.',
     'Dividí 72 por la tasa.', 'Regla del 72', calc='72 / 9'),
  CH('¿Para qué sirve la regla del 72?',
     ['Para estimar en cuántos años se duplica tu plata.', 'Para calcular el IVA.', 'Para saber la inflación del mes.'], 0,
     'Dividís 72 por la tasa anual y tenés una idea rápida de cuánto tarda tu plata en duplicarse.',
     'Revisá la tarjeta.', 'Regla del 72'),

  C('Aportes de cada mes',
    'Si ahorrás todos los meses en algo que rinde, juntás más que la suma de lo que pusiste: cada aporte gana intereses, y esos intereses generan más intereses.\n\n'
    'Con $50.000 a fin de cada mes durante un año, al 1 % mensual, juntás $634.125, aunque pusiste $600.000.\n\n'
    'Cuantos más años sumás aportes, más pesa el interés compuesto frente a lo que pusiste.',
    facts=[('round(50000 * (1.01 ** 12 - 1) / 0.01)', '634125'), ('50000 * 12', '600000')]),
  CH('Ahorrás $50.000 por mes durante un año en algo que rinde. ¿Cuánto vas a tener?',
     ['Más de $600.000, por los intereses.', 'Exactamente $600.000.', 'Menos de $600.000.'], 0,
     'Pusiste $600.000, pero cada aporte ganó intereses. Con un 1 % mensual, serían $634.125.',
     'Cada aporte gana intereses.', 'Aportes de cada mes'),
  NU('Depositás $100.000 a fin de cada mes en una cuenta que paga un 1 % mensual. ¿Cuánto tenés justo después del segundo depósito?', 201000,
     'El primer depósito ganó un mes de interés: $101.000. Más el segundo, $201.000.',
     'El primer depósito ya ganó un mes.', 'Aportes de cada mes', unit='$', calc='100000 * 1.01 + 100000'),

  C('Empezar antes',
    'Con una tasa real del 6 %, por la regla del 72 tu plata se duplica cada 12 años.\n\n'
    'Si Ana invierte $1.000.000 a los 25 años, a los 61 tiene $8.000.000: se duplicó tres veces. Si Beto invierte lo mismo a los 37, a los 61 tiene $4.000.000: una vez menos.\n\n'
    '> **Idea clave:** el tiempo es lo que más hace crecer tu plata. Empezar con poco, pero temprano, suele ganarle a empezar con más, pero tarde.',
    facts=[('72 // 6', '12'), ('1000000 * 2 ** 3', '8000000'), ('1000000 * 2 ** 2', '4000000')]),
  TF('Con la regla del 72 y una tasa del 6 %, la plata se duplica cada 12 años.', True,
     'Es así: 72 ÷ 6 = 12 años.',
     'Dividí 72 por 6.', 'Empezar antes', calc=('72 / 6', 12)),
  CH('Ana empieza a invertir a los 25 y Beto a los 37, con la misma tasa del 6 %. ¿Qué le pasa a Beto a los 61?',
     ['Su plata se duplicó una vez menos que la de Ana.', 'Llega a lo mismo que Ana.', 'Tiene más, porque empezó con más experiencia.'], 0,
     'Beto empezó 12 años después, que es justo lo que tarda en duplicarse la plata al 6 %. Tiene la mitad que Ana.',
     'Cada 12 años la plata se duplica.', 'Empezar antes'),

  C('El costo de esperar',
    'Esperar para empezar tiene un costo: cada año que pasa es un año menos de crecimiento.\n\n'
    'Si tenés $1.000.000 y lo podés invertir al 8 % anual, esperar un año te cuesta $80.000 de interés que no ganaste.\n\n'
    'Y con una tasa real del 6 %, si esperás 12 años para empezar, tenés que ahorrar el **doble** por mes para llegar a lo mismo.\n\n'
    '> **Ojo:** estas cuentas usan tasas de ejemplo. Ninguna inversión tiene una tasa real asegurada.',
    facts=[('1000000 * 8 // 100', '80000')]),
  NU('Tenés $1.500.000 y podés invertirlo al 8 % anual. ¿Cuánto interés dejás de ganar si esperás un año para empezar?', 120000,
     '$1.500.000 × 8 ÷ 100 = $120.000 de interés que no ganaste.',
     'Calculá el 8 %.', 'Costo de esperar', unit='$', calc='1500000 * 8 / 100'),
  OR('Ordená de mayor a menor lo que juntás a los 65, si ahorrás lo mismo por mes desde distintas edades.',
     ['Desde los 25 años.', 'Desde los 35 años.', 'Desde los 45 años.', 'Desde los 55 años.'],
     'Cuanto antes empezás, más años crece tu plata con el interés compuesto.',
     'El que empieza antes, junta más.', 'Costo de esperar'),
  ],
  [
  NU('Según la regla del 72, ¿en cuántos años se duplica tu plata con una tasa del 4 % anual?', 18,
     '72 ÷ 4 = 18 años.',
     'Dividí 72 por la tasa.', 'Regla del 72', calc='72 / 4'),
  CH('Con la regla del 72, ¿qué tasa duplica tu plata en 6 años?',
     ['12 %', '6 %', '72 %'], 0,
     'Si 72 ÷ tasa = 6, la tasa es 72 ÷ 6 = 12 %.',
     'Dividí 72 por 6.', 'Regla del 72', calc='72 / 6'),
  CH('¿Por qué ahorrar todos los meses en algo que rinde junta más que la suma de lo que pusiste?',
     ['Porque cada aporte gana intereses, y los intereses generan más intereses.', 'Porque el banco te regala plata.', 'Porque los precios bajan.'], 0,
     'Es el interés compuesto: cada aporte empieza a ganar desde que lo depositás.',
     'Pensá en el interés compuesto.', 'Aportes de cada mes'),
  NU('Depositás $50.000 a fin de cada mes en una cuenta que paga un 2 % mensual. ¿Cuánto tenés justo después del segundo depósito?', 101000,
     'El primer depósito ganó un mes: $51.000. Más el segundo, $101.000.',
     'El primer depósito ya ganó un mes.', 'Aportes de cada mes', unit='$', calc='50000 * 1.02 + 50000'),
  CH('Con una tasa del 6 %, $1.000.000 se duplica cada 12 años. ¿Cuánto tenés después de 24 años?',
     ['$4.000.000', '$2.000.000', '$3.000.000'], 0,
     'En 24 años se duplica dos veces: $1.000.000 → $2.000.000 → $4.000.000.',
     '24 años son dos veces 12.', 'Empezar antes', calc='1000000 * 2 ** 2'),
  TF('Empezar a ahorrar 10 años antes, con la misma tasa, casi no cambia el resultado.', False,
     'Cambia mucho: esos 10 años de interés compuesto pueden ser casi duplicar tu plata una vez más.',
     'Revisá el ejemplo de Ana y Beto.', 'Empezar antes'),
  CH('¿Qué es el costo de esperar?',
     ['Los años de crecimiento que perdés por empezar más tarde.', 'Una comisión del banco por esperar.', 'El tiempo que tarda una transferencia.'], 0,
     'Cada año que esperás es un año menos de interés compuesto.',
     'Revisá la tarjeta.', 'Costo de esperar'),
  NU('Si esperás 12 años para empezar, con una tasa real del 6 %, tenés que ahorrar el doble para llegar a lo mismo. Si ibas a ahorrar $30.000 por mes, ¿cuánto vas a necesitar?', 60000,
     'El doble de $30.000 son $60.000 por mes.',
     'Es el doble.', 'Costo de esperar', unit='$', calc='30000 * 2'),
  ])

LESSONS = [L1, L2, L3]
