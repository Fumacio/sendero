"""Finanzas personales, Avanzado. Unidad 2: Invertir: lo básico.

Los números van como se escriben en la Argentina: $45.000, 12,5 %. Cada cuenta de una tarjeta va en facts,
y cada ejercicio con números lleva calc para que construir.py rehaga la cuenta.
"""
from autor import *

UNIT = 'Invertir: lo básico'

L4 = L('fi3-04', 'Riesgo y rendimiento',
  'Reconocés los tipos de riesgo, calculás el rendimiento de una inversión y elegís según el plazo, sabiendo que no hay ganancia sin riesgo.',
  ['Qué es el riesgo', 'El rendimiento', 'El plazo', 'No hay ganancia sin riesgo'],
  [
  C('Qué es el riesgo',
    'En inversiones, el **riesgo** es la posibilidad de que el resultado sea distinto del que esperabas: que ganes menos, o que pierdas parte de lo que pusiste.\n\n'
    'Hay varios tipos:\n\n'
    '- **De mercado**: el precio sube y baja.\n'
    '- **De crédito**: quien te debe no te paga.\n'
    '- **De liquidez**: no podés vender rápido sin perder.\n'
    '- **De inflación**: lo que ganás no le gana a los precios.'),
  MA('Uní cada tipo de riesgo con lo que significa.',
     [['De mercado', 'El precio sube y baja'], ['De crédito', 'Quien te debe no te paga'], ['De liquidez', 'No podés vender rápido sin perder']],
     'Son tres de los riesgos más comunes. El cuarto es el de inflación: ganar menos que la suba de los precios.',
     'Crédito tiene que ver con una deuda.', 'Riesgo'),
  CH('Compraste un bono y la empresa que lo emitió no te paga. ¿Qué riesgo es?',
     ['El riesgo de crédito.', 'El riesgo de liquidez.', 'El riesgo de inflación.'], 0,
     'Cuando quien te debe no te paga, es riesgo de crédito.',
     'La empresa te debía plata.', 'Riesgo'),

  C('El rendimiento',
    'El **rendimiento** es lo que ganás, en porcentaje de lo que pusiste:\n\n'
    '**rendimiento = (valor final − valor inicial) ÷ valor inicial**\n\n'
    'Si invertís $200.000 y al año tenés $230.000, ganaste $30.000: un rendimiento del 15 %.\n\n'
    'Para saber si de verdad ganaste, compará el rendimiento con la inflación: es la tasa real que viste en la lección de tasas.',
    facts=[('230000 - 200000', '30000'), ('(230000 - 200000) * 100 // 200000', '15')]),
  NU('Invertiste $500.000 y al año tenés $560.000. ¿Cuál fue el rendimiento?', 12,
     'Ganaste $60.000. $60.000 ÷ $500.000 = 0,12: un rendimiento del 12 %.',
     'Dividí lo que ganaste por lo que pusiste.', 'Rendimiento', unit='%', calc='(560000 - 500000) / 500000 * 100'),
  CH('Invertiste $300.000 y al año tu inversión vale $270.000. ¿Qué porcentaje perdiste?',
     ['10 %', '30 %', '90 %'], 0,
     'Perdiste $30.000. $30.000 ÷ $300.000 = 0,10: perdiste un 10 %.',
     'Dividí lo que perdiste por lo que pusiste.', 'Rendimiento', calc='(300000 - 270000) / 300000 * 100'),

  C('El plazo',
    'El **plazo** es cuánto tiempo pensás dejar la plata invertida.\n\n'
    'En plazos cortos, una inversión de más riesgo puede estar en baja justo cuando necesitás vender. En plazos largos, hay más tiempo para recuperarse de las bajas.\n\n'
    'Por eso, la plata que vas a necesitar pronto va a algo de bajo riesgo, y la de largo plazo puede ir a algo con más riesgo.\n\n'
    '> **Idea clave:** antes de invertir, definí para cuándo vas a necesitar la plata.'),
  CL('Clasificá cada plata según su plazo: ¿va a algo de bajo riesgo o puede tomar más riesgo?', ['Bajo riesgo', 'Puede tomar más riesgo'],
     [('El alquiler del mes que viene', 0), ('El fondo de emergencia', 0), ('Las vacaciones de este verano', 0),
      ('Tu retiro, dentro de 30 años', 1), ('Un ahorro para dentro de 15 años', 1)],
     'Lo que vas a usar pronto, o en una emergencia, va a algo de bajo riesgo. Lo de muchos años puede tomar más riesgo.',
     '¿Para cuándo vas a necesitar cada plata?', 'Plazo'),
  CH('Vas a necesitar la plata dentro de dos meses. ¿Dónde conviene tenerla?',
     ['En algo de bajo riesgo que puedas sacar a tiempo.', 'En acciones de una sola empresa.', 'En una inversión que no se puede vender por 5 años.'], 0,
     'Con un plazo tan corto no hay tiempo para recuperarse de una baja, y tenés que poder sacarla a tiempo.',
     'El plazo es muy corto.', 'Plazo'),

  C('No hay ganancia sin riesgo',
    'Más rendimiento esperado viene con **más riesgo**. Si alguien te ofrece ganar mucho sin riesgo, desconfiá: o no entendiste el riesgo, o es una estafa.\n\n'
    'Incluso no invertir tiene un riesgo: con inflación, la plata quieta pierde valor.\n\n'
    'Con una inflación del 20 % en el año, $1.000.000 guardados sin invertir compran lo que hoy compran unos $833.333.',
    facts=[('round(1000000 / 1.2)', '833333')]),
  TF('Una inversión que promete mucho rendimiento sin ningún riesgo es algo normal.', False,
     'No es normal: más rendimiento viene con más riesgo. Una promesa así es una señal de estafa.',
     'Revisá la primera frase de la tarjeta.', 'Sin riesgo no hay ganancia'),
  NU('La inflación del año es del 25 %. Guardás $500.000 sin invertir durante un año. ¿Cuánto valen al final, en pesos de hoy?', 400000,
     '$500.000 ÷ 1,25 = $400.000: perdiste poder de compra sin tocar la plata.',
     'Dividí por 1,25.', 'Sin riesgo no hay ganancia', unit='$', calc='500000 / 1.25'),
  ],
  [
  CH('¿Qué es el riesgo de liquidez?',
     ['No poder vender rápido sin perder.', 'Que el precio suba.', 'Que te paguen antes de tiempo.'], 0,
     'Una inversión es poco líquida cuando venderla rápido te obliga a aceptar un precio peor.',
     'Liquidez es poder convertirlo en plata rápido.', 'Riesgo'),
  CH('Tenés ahorros que no rinden nada y la inflación es alta. ¿Qué riesgo corrés?',
     ['El riesgo de inflación: tu plata pierde valor.', 'El riesgo de crédito.', 'Ningún riesgo.'], 0,
     'Si los precios suben y tu plata no rinde, cada mes podés comprar menos con ella.',
     'Pensá en los precios.', 'Riesgo'),
  NU('Invertiste $250.000 y al año tenés $300.000. ¿Cuál fue el rendimiento?', 20,
     'Ganaste $50.000. $50.000 ÷ $250.000 = 0,20: un rendimiento del 20 %.',
     'Dividí lo que ganaste por lo que pusiste.', 'Rendimiento', unit='%', calc='(300000 - 250000) / 250000 * 100'),
  CH('Ganaste un 30 % en el año y la inflación fue del 30 %. ¿Ganaste poder de compra?',
     ['No: quedaste igual que antes.', 'Sí: ganaste un 30 %.', 'Sí: ganaste un 60 %.'], 0,
     'Tu plata creció lo mismo que los precios, así que podés comprar lo mismo que antes: la tasa real es cero.',
     'Compará con la inflación.', 'Rendimiento'),
  CH('¿Por qué en plazos largos se puede tomar más riesgo?',
     ['Porque hay más tiempo para recuperarse de las bajas.', 'Porque las inversiones nunca bajan.', 'Porque el banco garantiza la ganancia.'], 0,
     'Las inversiones de riesgo suben y bajan. Con muchos años por delante, no tenés que vender en una baja.',
     'Pensá en el tiempo para recuperarse.', 'Plazo'),
  OR('Ordená estas platas desde la que vas a usar antes hasta la que vas a usar después.',
     ['El alquiler del mes que viene.', 'Las vacaciones del verano.', 'El anticipo de una casa dentro de 5 años.', 'Tu retiro, dentro de 30 años.'],
     'Cuanto más lejos está el momento de usarla, más riesgo puede tomar esa plata.',
     'Lo primero es lo del mes que viene.', 'Plazo'),
  TF('Dejar la plata sin invertir también tiene un riesgo.', True,
     'Es así: con inflación, la plata quieta pierde poder de compra.',
     'Revisá la tarjeta.', 'Sin riesgo no hay ganancia'),
  CH('Te ofrecen duplicar tu plata en un mes, sin riesgo. ¿Qué conviene pensar?',
     ['Que es muy probable que sea una estafa.', 'Que es una gran oportunidad.', 'Que es lo normal en una inversión.'], 0,
     'Nadie puede prometer una ganancia tan grande sin riesgo. Es una señal clara de estafa.',
     'No hay ganancia sin riesgo.', 'Sin riesgo no hay ganancia'),
  ])


L5 = L('fi3-05', 'Tu perfil de inversor',
  'Conocés los perfiles conservador, moderado y agresivo, definís el horizonte de cada meta, medís cuánto podés perder y entendés el test de perfil.',
  ['Conservador, moderado y agresivo', 'El horizonte', 'Cuánto podés perder', 'El test de perfil'],
  [
  C('Conservador, moderado y agresivo',
    'Tu **perfil de inversor** dice cuánto riesgo te conviene tomar. Hay tres grandes perfiles:\n\n'
    '- **Conservador**: prioriza no perder. Elige plazos fijos, fondos money market o bonos cortos.\n'
    '- **Moderado**: acepta algunas bajas a cambio de un poco más de rendimiento. Mezcla renta fija con algo de acciones.\n'
    '- **Agresivo**: acepta bajas grandes buscando más rendimiento a largo plazo. Tiene una parte grande en acciones.\n\n'
    'Ningún perfil es mejor que otro: depende de tu situación y de cuánto riesgo aguantás tranquilo.'),
  MA('Uní cada perfil de inversor con lo que busca.',
     [['Conservador', 'Prioriza no perder'], ['Moderado', 'Acepta algunas bajas por más rendimiento'], ['Agresivo', 'Acepta bajas grandes, a largo plazo']],
     'Cada perfil acepta un nivel distinto de riesgo a cambio de un rendimiento esperado distinto.',
     'El conservador quiere cuidar lo que tiene.', 'Perfiles'),
  CH('Lucía no quiere ver bajar nunca sus ahorros, aunque gane menos. ¿Qué perfil tiene?',
     ['Conservador.', 'Agresivo.', 'Moderado.'], 0,
     'Priorizar no perder, aunque sea ganando menos, es el perfil conservador.',
     'Su prioridad es no perder.', 'Perfiles'),

  C('El horizonte',
    'El **horizonte** es el tiempo hasta que vas a necesitar la plata. Cambia tu perfil para cada meta:\n\n'
    '- Menos de 1 año: conservador.\n'
    '- De 1 a 5 años: moderado, con cuidado.\n'
    '- Más de 5 años: se puede tomar más riesgo, si lo aguantás.\n\n'
    'Una misma persona puede ser conservadora con la plata del alquiler y agresiva con la de su retiro.'),
  CH('Vas a usar la plata para el anticipo de una casa dentro de 8 meses. ¿Qué horizonte tiene?',
     ['Corto: menos de un año.', 'Largo: más de cinco años.', 'No tiene horizonte.'], 0,
     'Ocho meses es un horizonte corto: esa plata va a algo conservador.',
     'Contá los meses.', 'Horizonte'),
  CL('Clasificá cada meta según su horizonte.', ['Corto', 'Largo'],
     [('Pagar el viaje de este verano', 0), ('Cambiar el celular este año', 0),
      ('Tu retiro', 1), ('La universidad de tu hija, que hoy tiene 3 años', 1)],
     'Lo que vas a pagar este año es de corto plazo. El retiro y la universidad de una nena de 3 años están a muchos años.',
     '¿Cuánto falta para cada una?', 'Horizonte'),

  C('Cuánto podés perder',
    'Antes de invertir, preguntate cuánto podrías ver bajar tu inversión **sin venderla por miedo**.\n\n'
    'Si una inversión de $1.000.000 cae un 30 %, pasa a valer $700.000. Si eso te haría vender, esa inversión es demasiado riesgosa para vos: vender en la baja convierte una caída pasajera en una pérdida real.\n\n'
    'Y para volver de $700.000 a $1.000.000 hace falta subir un 43 %, no un 30 %.',
    facts=[('1000000 * 70 // 100', '700000'), ('round((1000000 / 700000 - 1) * 100)', '43')]),
  NU('Tu inversión de $800.000 cae un 25 %. ¿Cuánto vale ahora?', 600000,
     'Queda el 75 %: $800.000 × 0,75 = $600.000.',
     'Si cae un 25 %, queda el 75 %.', 'Cuánto podés perder', unit='$', calc='800000 * 75 / 100'),
  CH('Tu inversión cayó un 50 %. ¿Cuánto tiene que subir para volver a lo que valía?',
     ['100 %', '50 %', '25 %'], 0,
     'Si $100 caen a $50, para volver a $100 tienen que duplicarse: subir un 100 %.',
     'Probá con $100 que caen a $50.', 'Cuánto podés perder', calc='(1 / 0.5 - 1) * 100'),

  C('El test de perfil',
    'Antes de que inviertas, la entidad donde abrís tu cuenta de inversión te pide un **test de perfil del inversor**: preguntas sobre tu edad, tus ingresos, tu experiencia, tu horizonte y cómo reaccionarías ante una baja.\n\n'
    'Con tus respuestas te asigna un perfil, y te avisa si querés comprar algo más riesgoso que tu perfil.\n\n'
    'Contestá con sinceridad: el test es para protegerte. Y repetilo cuando cambie tu situación.'),
  CH('¿Para qué sirve el test de perfil del inversor?',
     ['Para saber cuánto riesgo te conviene y avisarte si te pasás.', 'Para que te den un préstamo.', 'Para calcular tus impuestos.'], 0,
     'El test te asigna un perfil y te avisa cuando una inversión es más riesgosa de lo que te conviene.',
     'Es un test de riesgo.', 'Test de perfil'),
  TF('Conviene contestar el test de perfil como si fueras agresivo, para poder comprar de todo.', False,
     'El test es para protegerte. Si exagerás, te pueden quedar inversiones que no aguantás.',
     'Revisá la última frase de la tarjeta.', 'Test de perfil'),
  ],
  [
  CH('Martín acepta que su inversión baje mucho algunos años, buscando más rendimiento a largo plazo. ¿Qué perfil tiene?',
     ['Agresivo.', 'Conservador.', 'Moderado.'], 0,
     'Aceptar bajas grandes a cambio de más rendimiento a largo plazo es el perfil agresivo.',
     'Acepta bajas grandes.', 'Perfiles'),
  CH('¿Qué inversiones elige, en general, un perfil conservador?',
     ['Plazos fijos, fondos money market y bonos cortos.', 'Solo acciones de empresas nuevas.', 'Lo que más subió la semana pasada.'], 0,
     'El conservador busca inversiones estables, que no bajen.',
     'Busca no perder.', 'Perfiles'),
  CH('¿Qué es el horizonte de una inversión?',
     ['El tiempo hasta que vas a necesitar la plata.', 'El rendimiento máximo.', 'La comisión que cobra la entidad.'], 0,
     'El horizonte es el plazo de tu meta. Según cuánto falte, te conviene más o menos riesgo.',
     'Es un tiempo.', 'Horizonte'),
  TF('Una misma persona puede tener un perfil distinto para cada meta.', True,
     'Es así: podés ser conservador con la plata del alquiler y agresivo con la de tu retiro.',
     'Revisá el final de la tarjeta.', 'Horizonte'),
  NU('Tu inversión de $500.000 cae un 20 %. ¿Cuánto vale ahora?', 400000,
     'Queda el 80 %: $500.000 × 0,80 = $400.000.',
     'Si cae un 20 %, queda el 80 %.', 'Cuánto podés perder', unit='$', calc='500000 * 80 / 100'),
  CH('Tu inversión cayó mucho y te dan ganas de venderla por miedo. ¿Qué te está diciendo eso?',
     ['Que quizás era más riesgosa de lo que aguantás.', 'Que tenés que sacar un préstamo para comprar más.', 'Nada: pasa lo mismo con un plazo fijo.'], 0,
     'Si una baja te hace querer vender, esa inversión es más riesgosa que tu perfil.',
     'Revisá la tarjeta de cuánto podés perder.', 'Cuánto podés perder'),
  CH('Tuviste un hijo y tus gastos subieron. ¿Qué conviene hacer con tu test de perfil?',
     ['Repetirlo, porque cambió tu situación.', 'Nada: el test es para siempre.', 'Contestarlo de nuevo como si nada hubiera cambiado.'], 0,
     'Cuando tu situación cambia, también puede cambiar cuánto riesgo te conviene.',
     'Tu situación cambió.', 'Test de perfil'),
  CH('En el test te preguntan qué harías si tu inversión baja un 20 %. ¿Qué conviene contestar?',
     ['Lo que de verdad harías.', 'Lo que suena más valiente.', 'Cualquier cosa: no importa.'], 0,
     'El test solo te protege si es sincero.',
     'El test es para protegerte.', 'Test de perfil'),
  ])


L6 = L('fi3-06', 'Diversificar',
  'Repartís tu plata para que un problema no te haga perder todo: mezclás instrumentos y plazos, y rebalanceás tu cartera.',
  ['No todo en un lugar', 'Mezclar instrumentos', 'Mezclar plazos', 'Rebalancear'],
  [
  C('No todo en un lugar',
    '**Diversificar** es repartir tu plata en varias inversiones, para que un problema en una no te haga perder todo.\n\n'
    'Si ponés $1.000.000 en una sola empresa y quiebra, perdés todo. Si lo repartís en 10 partes de $100.000 y una quiebra, perdés el 10 %.\n\n'
    'Diversificar no elimina el riesgo, pero lo achica, y es una de las formas más simples de cuidar tu plata.',
    facts=[('1000000 // 10', '100000')]),
  NU('Repartiste $2.000.000 en partes iguales en 5 inversiones y una pierde todo su valor. ¿Cuánto perdiste?', 400000,
     'Cada parte es de $2.000.000 ÷ 5 = $400.000. Perdiste solo esa parte.',
     'Calculá cuánto había en cada parte.', 'No todo en un lugar', unit='$', calc='2000000 / 5'),
  CH('Ponés todos tus ahorros en una sola inversión y le va muy mal. ¿Qué pasa?',
     ['Perdés una parte grande de todo lo que tenías.', 'No pasa nada, porque las demás compensan.', 'Ganás igual.'], 0,
     'Sin diversificar, no hay otras inversiones que compensen la pérdida.',
     'No hay otras inversiones.', 'No todo en un lugar'),

  C('Mezclar instrumentos',
    'Diversificar también es mezclar **tipos** de inversión, que no suben y bajan juntos:\n\n'
    '- **Renta fija**, como plazos fijos y bonos: rinde menos, pero es más estable.\n'
    '- **Renta variable**, como las acciones: puede rendir más, pero sube y baja mucho.\n'
    '- **Monedas**: una parte en pesos y otra en dólares.\n\n'
    'Un ejemplo de cartera moderada: 60 % en renta fija y 40 % en renta variable. Con $1.000.000, son $600.000 y $400.000.',
    facts=[('1000000 * 60 // 100', '600000'), ('1000000 * 40 // 100', '400000')]),
  CL('Clasificá cada inversión: ¿es renta fija o renta variable?', ['Renta fija', 'Renta variable'],
     [('Un plazo fijo', 0), ('Un bono', 0), ('Acciones de una empresa', 1), ('Un fondo que invierte en acciones', 1)],
     'Los plazos fijos y los bonos pagan un interés pactado. Las acciones, y los fondos que las compran, suben y bajan con el mercado.',
     '¿Cuáles pagan un interés pactado?', 'Mezclar instrumentos'),
  CH('Tu cartera tiene $1.500.000: un 70 % en renta fija y el resto en acciones. ¿Cuánto tenés en acciones?',
     ['$450.000', '$1.050.000', '$700.000'], 0,
     'El resto es el 30 %: $1.500.000 × 0,30 = $450.000.',
     'Si el 70 % es renta fija, el resto es el 30 %.', 'Mezclar instrumentos', calc='1500000 * 30 / 100'),

  C('Mezclar plazos',
    'También podés repartir en **plazos**. Por ejemplo, en vez de un solo plazo fijo de $1.200.000 a 90 días, armás tres de $400.000 que vencen a 30, 60 y 90 días.\n\n'
    'Así, cada mes vence uno: si necesitás plata, tenés una parte disponible, y si no, lo renovás.\n\n'
    'Esta **escalera de vencimientos** te da plata disponible sin dejar de invertir.',
    facts=[('1200000 // 3', '400000')]),
  NU('Querés armar una escalera de 4 plazos fijos con $2.000.000, en partes iguales. ¿Cuánto va en cada uno?', 500000,
     '$2.000.000 ÷ 4 = $500.000 en cada plazo fijo.',
     'Dividí por 4.', 'Mezclar plazos', unit='$', calc='2000000 / 4'),
  CH('¿Qué ventaja tiene una escalera de plazos fijos que vencen uno por mes?',
     ['Cada mes tenés una parte disponible, sin dejar de invertir el resto.', 'Paga el doble de interés.', 'Te protege de toda la inflación.'], 0,
     'Con vencimientos escalonados, siempre hay una parte que se libera pronto.',
     'Pensá en qué pasa cada mes.', 'Mezclar plazos'),

  C('Rebalancear',
    'Con el tiempo, las partes de tu cartera crecen distinto y se desarma la mezcla que elegiste.\n\n'
    'Si elegiste 60 % en renta fija y 40 % en acciones, y las acciones suben mucho, podés terminar con 50 % y 50 %: más riesgo del que querías.\n\n'
    '**Rebalancear** es volver a la mezcla elegida: vendés un poco de lo que subió y comprás de lo que quedó atrás. Hacelo una vez por año, o cuando la mezcla se aleje mucho.'),
  TF('Rebalancear es vender un poco de lo que más subió para volver a la mezcla que elegiste.', True,
     'Es así: así tu cartera vuelve al riesgo que elegiste.',
     'Revisá la tarjeta.', 'Rebalancear'),
  NU('Tu cartera vale $2.000.000 y querés tener un 60 % en renta fija. Hoy tenés $1.000.000 en renta fija. ¿Cuánto tenés que pasar a renta fija?', 200000,
     'El 60 % de $2.000.000 es $1.200.000. Tenés $1.000.000, así que te faltan $200.000.',
     'Calculá el 60 % y restale lo que ya tenés.', 'Rebalancear', unit='$', calc='2000000 * 60 / 100 - 1000000'),
  ],
  [
  CH('Tenés todos tus ahorros en acciones de la empresa donde trabajás. ¿Qué riesgo corrés?',
     ['Si a la empresa le va mal, podés perder el trabajo y los ahorros a la vez.', 'Ninguno, porque la conocés.', 'Solo el riesgo de inflación.'], 0,
     'Tu sueldo y tus ahorros dependen de lo mismo. Conviene repartir los ahorros en otras inversiones.',
     'Pensá en qué pasa si a la empresa le va mal.', 'No todo en un lugar'),
  NU('Repartiste $3.000.000 en partes iguales en 6 inversiones y una pierde todo su valor. ¿Cuánto perdiste?', 500000,
     'Cada parte es de $3.000.000 ÷ 6 = $500.000. Perdiste solo esa parte.',
     'Calculá cuánto había en cada parte.', 'No todo en un lugar', unit='$', calc='3000000 / 6'),
  CH('¿Por qué conviene mezclar renta fija y renta variable?',
     ['Porque no suben y bajan juntas, y la mezcla es más estable.', 'Porque las dos rinden lo mismo.', 'Porque así no pagás comisiones.'], 0,
     'Cuando una baja, la otra puede sostener la cartera.',
     'No se mueven juntas.', 'Mezclar instrumentos'),
  CH('Tenés $800.000 y querés poner un 25 % en dólares. ¿Cuántos pesos usás para comprar dólares?',
     ['$200.000', '$600.000', '$250.000'], 0,
     '$800.000 × 0,25 = $200.000.',
     'Calculá el 25 %.', 'Mezclar instrumentos', calc='800000 * 25 / 100'),
  CH('Armaste tres plazos fijos que vencen a 30, 60 y 90 días. Vence el primero y no necesitás la plata. ¿Qué podés hacer?',
     ['Renovarlo a 90 días, para mantener la escalera.', 'Dejarlo sin invertir.', 'Cancelar los otros dos.'], 0,
     'Si lo renovás al plazo más largo, cada mes te sigue venciendo uno.',
     'Querés que cada mes venza uno.', 'Mezclar plazos'),
  OR('Ordená los pasos para armar una escalera de plazos fijos.',
     ['Decidís cuánto vas a invertir.', 'Lo dividís en partes iguales.', 'Armás cada parte con un vencimiento distinto.', 'Cuando vence una, la usás o la renovás.'],
     'Primero el total, después las partes, y cada parte con su propio vencimiento.',
     'Lo último es lo que hacés al vencer.', 'Mezclar plazos'),
  CH('Elegiste 60 % en renta fija y 40 % en acciones. Las acciones subieron y ahora son el 55 %. ¿Qué hacés para rebalancear?',
     ['Vendés un poco de acciones y comprás renta fija.', 'Comprás más acciones.', 'Nada, nunca.'], 0,
     'Las acciones pasaron del 40 % elegido. Vendés una parte para volver a tu mezcla.',
     'Volvé a la mezcla elegida.', 'Rebalancear'),
  CH('¿Cada cuánto conviene rebalancear tu cartera?',
     ['Una vez por año, o cuando la mezcla se aleje mucho.', 'Todos los días.', 'Nunca.'], 0,
     'No hace falta hacerlo seguido: una vez por año alcanza, salvo que la mezcla se desarme mucho.',
     'Revisá la última frase de la tarjeta.', 'Rebalancear'),
  ])

LESSONS = [L4, L5, L6]
