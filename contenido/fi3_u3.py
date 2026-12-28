"""Finanzas personales, Avanzado. Unidad 3: Instrumentos.

Los números van como se escriben en la Argentina: $45.000, 12,5 %. Cada cuenta de una tarjeta va en facts,
y cada ejercicio con números lleva calc para que construir.py rehaga la cuenta.
"""
from autor import *

UNIT = 'Instrumentos'

L7 = L('fi3-07', 'Fondos comunes de inversión',
  'Entendés qué son las cuotapartes, distinguís los fondos money market, de renta fija y de renta variable, y sabés cómo rescatar.',
  ['Las cuotapartes', 'Money market', 'Renta fija y variable', 'Rescatar'],
  [
  C('Las cuotapartes',
    'Un **fondo común de inversión** (FCI) junta la plata de muchas personas y la invierte una sociedad que se dedica a eso. Vos comprás **cuotapartes**: partes del fondo.\n\n'
    'El valor de la cuotaparte cambia todos los días, según lo que pasa con lo que tiene el fondo. Si comprás 1.000 cuotapartes a $150 y después valen $165, tu inversión pasa de $150.000 a $165.000.\n\n'
    'Los FCI los controla la **CNV**, la Comisión Nacional de Valores. No son depósitos, así que no tienen la garantía de los depósitos.',
    facts=[('1000 * 150', '150000'), ('1000 * 165', '165000')]),
  NU('Tenés 2.000 cuotapartes y cada una vale $120. ¿Cuánto vale tu inversión?', 240000,
     '2.000 × $120 = $240.000.',
     'Multiplicá las cuotapartes por su valor.', 'Cuotapartes', unit='$', calc='2000 * 120'),
  CH('¿Qué comprás cuando invertís en un fondo común de inversión?',
     ['Cuotapartes: partes del fondo.', 'Un plazo fijo a tu nombre.', 'Acciones del banco.'], 0,
     'Con tu plata comprás cuotapartes, y el fondo invierte la plata de todos.',
     'Es una parte del fondo.', 'Cuotapartes'),

  C('Money market',
    'Los fondos **money market** invierten en cosas de muy corto plazo, como cuentas remuneradas y plazos fijos. Son los de menor riesgo.\n\n'
    'Suelen rendir parecido a una cuenta remunerada y, en general, podés sacar la plata en el día. Por eso sirven para el fondo de emergencia o para la plata que vas a usar pronto.\n\n'
    '> **Ojo:** el rendimiento no está asegurado. Es variable y puede bajar.'),
  CH('¿Para qué plata sirve un fondo money market?',
     ['Para la que podés necesitar pronto, como el fondo de emergencia.', 'Para la que querés invertir 30 años en acciones.', 'Para la que nunca vas a usar.'], 0,
     'Es de bajo riesgo y, en general, podés sacar la plata en el día.',
     'Pensá en el riesgo y en cuándo podés sacarla.', 'Money market'),
  TF('Un fondo money market tiene el rendimiento asegurado.', False,
     'No: el rendimiento de un fondo es variable, aunque en un money market se mueva poco.',
     'Revisá el aviso de la tarjeta.', 'Money market'),

  C('Renta fija y variable',
    'Hay fondos para cada perfil:\n\n'
    '- **Renta fija**: invierten en bonos. Tienen más riesgo que un money market y conviene dejarlos meses o años.\n'
    '- **Renta variable**: invierten en acciones. Son los de más riesgo y los que pueden rendir más a largo plazo.\n'
    '- **Mixtos**: combinan los dos.\n\n'
    'Antes de elegir, leé el **reglamento** del fondo: dice en qué invierte, qué comisiones cobra y en cuánto tiempo te devuelve la plata.'),
  MA('Uní cada tipo de fondo con lo que tiene adentro.',
     [['Money market', 'Inversiones de muy corto plazo'], ['Renta fija', 'Bonos'], ['Renta variable', 'Acciones']],
     'Lo que tiene adentro cada fondo define su riesgo: de menos a más, money market, renta fija y renta variable.',
     'La renta variable sube y baja más.', 'Tipos de fondos'),
  CH('Tenés un perfil agresivo y un horizonte de 15 años. ¿Qué fondo se ajusta más?',
     ['Uno de renta variable.', 'Uno money market.', 'Ninguno: los fondos no son para eso.'], 0,
     'Con mucho tiempo y tolerancia a las bajas, un fondo de acciones puede rendir más a largo plazo.',
     'Mucho tiempo y mucho riesgo.', 'Tipos de fondos'),

  C('Rescatar',
    '**Rescatar** es vender tus cuotapartes y recibir la plata. El plazo depende del fondo: en un money market suele ser en el día, y en otros puede tardar algunos días hábiles.\n\n'
    'Cobrás según el valor de la cuotaparte del día del rescate. Y algunos fondos cobran una comisión al rescatar.\n\n'
    'Si rescatás 500 cuotapartes que valen $210 cada una, cobrás $105.000, menos las comisiones.',
    facts=[('500 * 210', '105000')]),
  NU('Rescatás 800 cuotapartes que valen $250 cada una, y el fondo cobra una comisión de rescate del 1 %. ¿Cuánto cobrás?', 198000,
     '800 × $250 = $200.000. La comisión es de $2.000, así que cobrás $198.000.',
     'Calculá el total y restale el 1 %.', 'Rescatar', unit='$', calc='800 * 250 * 99 / 100'),
  CH('¿Qué significa rescatar un fondo común de inversión?',
     ['Vender tus cuotapartes y recibir la plata.', 'Comprar más cuotapartes.', 'Cambiar de banco.'], 0,
     'Al rescatar, el fondo te devuelve la plata según el valor de tus cuotapartes.',
     'Es salir del fondo.', 'Rescatar'),
  ],
  [
  CH('¿Quién controla a los fondos comunes de inversión?',
     ['La CNV, la Comisión Nacional de Valores.', 'Nadie.', 'Cada inversor.'], 0,
     'La CNV controla a los fondos y a las sociedades que los manejan.',
     'Es una comisión nacional.', 'Cuotapartes'),
  NU('Compraste 1.500 cuotapartes a $100 y hoy valen $112. ¿Cuánto ganaste?', 18000,
     'Cada cuotaparte ganó $12: 1.500 × $12 = $18.000.',
     'Calculá cuánto ganó cada cuotaparte.', 'Cuotapartes', unit='$', calc='1500 * (112 - 100)'),
  CH('¿En qué invierte un fondo money market?',
     ['En cosas de muy corto plazo, como cuentas remuneradas y plazos fijos.', 'En acciones de empresas nuevas.', 'En casas y terrenos.'], 0,
     'Por eso es el fondo de menor riesgo.',
     'Es de muy corto plazo.', 'Money market'),
  CH('Tu fondo de emergencia está en un money market. ¿Por qué tiene sentido?',
     ['Porque es de bajo riesgo y, en general, podés sacar la plata en el día.', 'Porque rinde más que las acciones.', 'Porque tiene la garantía de los depósitos.'], 0,
     'Una emergencia no avisa: necesitás plata segura y disponible rápido.',
     'Pensá en lo que necesita una emergencia.', 'Money market'),
  CL('Clasificá cada fondo según su riesgo.', ['Menos riesgo', 'Más riesgo'],
     [('Money market', 0), ('Renta fija de corto plazo', 0), ('Renta variable', 1), ('Un fondo de acciones de pocas empresas', 1)],
     'Los fondos de corto plazo son más estables. Los de acciones suben y bajan más, sobre todo si tienen pocas empresas.',
     '¿Cuáles invierten en acciones?', 'Tipos de fondos'),
  CH('¿Qué dice el reglamento de un fondo?',
     ['En qué invierte, qué comisiones cobra y en cuánto tiempo te devuelve la plata.', 'Cuánto vas a ganar seguro.', 'El nombre de los otros inversores.'], 0,
     'Leer el reglamento te dice qué estás comprando y cuánto te cuesta.',
     'Revisá la tarjeta de los tipos de fondos.', 'Tipos de fondos'),
  TF('Cuando rescatás un fondo, cobrás según el valor de la cuotaparte del día del rescate.', True,
     'Es así: el valor de la cuotaparte cambia todos los días, y cobrás el del día del rescate.',
     'Revisá la tarjeta.', 'Rescatar'),
  CH('Vas a necesitar la plata mañana. ¿Qué tenés que mirar antes de invertir en un fondo?',
     ['En cuánto tiempo te devuelve la plata al rescatar.', 'El color del logo.', 'Cuántas personas invierten en el fondo.'], 0,
     'Si el rescate tarda varios días, no vas a tener la plata a tiempo.',
     'Pensá en el plazo de rescate.', 'Rescatar'),
  ])


L8 = L('fi3-08', 'Bonos',
  'Entendés qué es un bono, calculás el cupón, sabés qué pasa al vencimiento y cómo pesa el riesgo de que no paguen.',
  ['Qué es un bono', 'El cupón', 'El vencimiento', 'El riesgo de que no paguen'],
  [
  C('Qué es un bono',
    'Un **bono** es un préstamo que le hacés a un gobierno o a una empresa. A cambio, te promete pagarte intereses y devolverte el capital en fechas fijas.\n\n'
    'Los bonos de las empresas se llaman **obligaciones negociables**. Los del Estado nacional, las provincias y algunas ciudades se llaman **títulos públicos**.\n\n'
    'Se compran y se venden en el mercado, así que podés vender un bono antes de que venza, al precio de ese día.'),
  CH('¿Qué es un bono?',
     ['Un préstamo que le hacés a un gobierno o a una empresa.', 'Una parte de una empresa.', 'Un descuento para comprar.'], 0,
     'Con un bono prestás plata, y a cambio cobrás intereses y te devuelven el capital.',
     'Vos sos quien presta.', 'Qué es un bono'),
  MA('Uní cada palabra de los bonos con su significado.',
     [['Obligación negociable', 'Un bono de una empresa'], ['Título público', 'Un bono del Estado'], ['Capital', 'La plata que prestaste']],
     'Los bonos de empresas son obligaciones negociables, y los del Estado, títulos públicos. En los dos casos te devuelven el capital.',
     'Negociable suena a empresa.', 'Qué es un bono'),

  C('El cupón',
    'El **cupón** es el interés que paga el bono, en fechas fijas: por ejemplo, cada seis meses.\n\n'
    'Se calcula sobre el **valor nominal**, el monto del préstamo que figura en el bono. Un bono de valor nominal $100.000 con un cupón del 10 % anual paga $10.000 por año: $5.000 cada seis meses.\n\n'
    'Algunos bonos también devuelven el capital en partes, junto con los cupones: eso se llama **amortización**.',
    facts=[('100000 * 10 // 100', '10000'), ('10000 // 2', '5000')]),
  NU('Tenés bonos por un valor nominal de $200.000 con un cupón del 8 % anual. ¿Cuánto cobrás de intereses por año?', 16000,
     '$200.000 × 8 ÷ 100 = $16.000 por año.',
     'Calculá el 8 % del valor nominal.', 'Cupón', unit='$', calc='200000 * 8 / 100'),
  CH('¿Sobre qué se calcula el cupón de un bono?',
     ['Sobre el valor nominal.', 'Sobre el precio de ese día.', 'Sobre tu sueldo.'], 0,
     'El cupón es un porcentaje del valor nominal, el monto que figura en el bono.',
     'Revisá la tarjeta del cupón.', 'Cupón'),

  C('El vencimiento',
    'El **vencimiento** es la fecha en que el bono termina y te devuelven lo que queda del capital.\n\n'
    'Si lo tenés hasta el final y el emisor paga, cobrás todos los cupones y el capital. Si lo vendés antes, cobrás el **precio de mercado**, que puede ser más o menos de lo que pagaste.\n\n'
    'Cuanto más lejos está el vencimiento, más se mueve el precio del bono.'),
  CH('Vendés un bono antes de su vencimiento. ¿A qué precio lo vendés?',
     ['Al precio de mercado de ese día.', 'Siempre al valor nominal.', 'Al doble de lo que pagaste.'], 0,
     'Antes del vencimiento, el bono vale lo que el mercado paga por él ese día.',
     'Lo vendés en el mercado.', 'Vencimiento'),
  TF('Si tenés el bono hasta el vencimiento y el emisor paga, cobrás los cupones y el capital.', True,
     'Es así: si el emisor cumple, al final cobraste todos los intereses y te devolvieron lo que prestaste.',
     'Revisá la tarjeta.', 'Vencimiento'),

  C('El riesgo de que no paguen',
    'Los gobiernos y las empresas a veces no pagan, o pagan tarde o menos de lo prometido. Es el riesgo de crédito, y cuando pasa se habla de **default**.\n\n'
    'Por eso, quien tiene más riesgo de no pagar tiene que ofrecer **más interés** para que le presten.\n\n'
    'Para cuidarte, no pongas todo en un solo emisor, y desconfiá de los bonos que pagan muchísimo más que otros parecidos.'),
  CL('Clasificá cada caso: ¿muestra más o menos riesgo de que no paguen?', ['Más riesgo', 'Menos riesgo'],
     [('El emisor ya dejó de pagar otras deudas', 0), ('Paga muchísimo más que bonos parecidos', 0),
      ('El emisor siempre pagó a tiempo', 1), ('Vence pronto y el emisor tiene la plata para pagar', 1)],
     'No haber pagado antes y pagar un interés muy alto son señales de riesgo. Un emisor cumplidor y con fondos es más seguro.',
     '¿Qué te daría confianza para prestarle?', 'Riesgo de que no paguen'),
  CH('Una empresa paga un 30 % por sus bonos, y otras parecidas pagan un 10 %. ¿Qué te dice eso?',
     ['Que el mercado ve más riesgo de que no pague.', 'Que es una ganga sin riesgo.', 'Que el 10 % es un error.'], 0,
     'Quien tiene más riesgo de no pagar tiene que ofrecer más interés.',
     'Más interés, más riesgo.', 'Riesgo de que no paguen'),
  ],
  [
  CH('¿Cómo se llaman los bonos que emiten las empresas?',
     ['Obligaciones negociables.', 'Títulos públicos.', 'Cuotapartes.'], 0,
     'Los títulos públicos son del Estado, y las cuotapartes, de los fondos.',
     'Revisá la primera tarjeta.', 'Qué es un bono'),
  CH('Compraste un bono y necesitás la plata antes de que venza. ¿Qué podés hacer?',
     ['Venderlo en el mercado, al precio de ese día.', 'Nada: tenés que esperar sí o sí.', 'Pedirle la plata al emisor cuando quieras.'], 0,
     'Los bonos se compran y se venden en el mercado, así que lo podés vender antes.',
     'Se puede vender.', 'Qué es un bono'),
  NU('Un bono de valor nominal $500.000 paga un cupón del 6 % anual, en dos pagos iguales. ¿Cuánto cobrás en cada pago?', 15000,
     'Por año son $500.000 × 6 ÷ 100 = $30.000. En dos pagos, $15.000 cada uno.',
     'Calculá el cupón del año y dividilo por 2.', 'Cupón', unit='$', calc='500000 * 6 / 100 / 2'),
  CH('¿Qué es la amortización de un bono?',
     ['La devolución del capital, en partes o al final.', 'Una comisión del banco.', 'El impuesto del bono.'], 0,
     'Amortizar es devolver el capital. Algunos bonos lo hacen en partes, junto con los cupones.',
     'Tiene que ver con el capital.', 'Cupón'),
  CH('¿Qué bono tiene un precio que se mueve más?',
     ['El que vence en 10 años.', 'El que vence en 3 meses.', 'Los dos se mueven igual.'], 0,
     'Cuanto más lejos está el vencimiento, más se mueve el precio del bono.',
     'Revisá la última frase de la tarjeta.', 'Vencimiento'),
  CH('Compraste un bono a $95.000 y lo vendés antes del vencimiento a $90.000. ¿Cuánto perdiste?',
     ['$5.000', '$90.000', '$95.000'], 0,
     '$95.000 − $90.000 = $5.000, sin contar los cupones que cobraste.',
     'Restá el precio de venta al de compra.', 'Vencimiento', calc='95000 - 90000'),
  TF('Un emisor con más riesgo de no pagar suele ofrecer más interés.', True,
     'Es así: tiene que pagar más para que alguien le preste.',
     'Revisá la tarjeta del riesgo.', 'Riesgo de que no paguen'),
  CH('¿Cómo te cuidás del riesgo de que no paguen un bono?',
     ['Repartiendo entre varios emisores y desconfiando de los intereses demasiado altos.', 'Comprando todo de un solo emisor.', 'Eligiendo siempre el que más paga.'], 0,
     'Diversificar te protege si un emisor no paga, y un interés muy alto es una señal de riesgo.',
     'Pensá en diversificar.', 'Riesgo de que no paguen'),
  ])


L9 = L('fi3-09', 'Acciones y CEDEARs',
  'Entendés qué significa ser socio de una empresa, calculás dividendos, ves por qué cambia el precio y conocés los CEDEARs.',
  ['Ser socio', 'Dividendos', 'El precio cambia', 'CEDEARs'],
  [
  C('Ser socio',
    'Una **acción** es una parte de una empresa. Si comprás acciones, sos socio: te toca una parte de lo que la empresa gana, y también de lo que pierde.\n\n'
    'Las acciones de las empresas grandes se compran y se venden en la bolsa. En la Argentina, en **BYMA**, Bolsas y Mercados Argentinos.\n\n'
    'Si una empresa tiene 1.000.000 de acciones y vos tenés 1.000, sos dueño del 0,1 % de la empresa.',
    facts=[('1000 * 100 / 1000000', '0.1')]),
  CH('¿Qué sos si comprás acciones de una empresa?',
     ['Socio: dueño de una parte de la empresa.', 'Acreedor: le prestaste plata.', 'Empleado de la empresa.'], 0,
     'Con un bono le prestás plata. Con una acción sos dueño de una parte.',
     'Una acción es una parte de la empresa.', 'Ser socio'),
  NU('Una empresa tiene 2.000.000 de acciones y vos tenés 10.000. ¿Qué porcentaje de la empresa es tuyo?', 0.5,
     '10.000 ÷ 2.000.000 = 0,005: sos dueño del 0,5 %.',
     'Dividí tus acciones por el total y multiplicá por 100.', 'Ser socio', unit='%', calc='10000 * 100 / 2000000'),

  C('Dividendos',
    'Cuando una empresa gana plata, puede repartir una parte entre sus socios: son los **dividendos**. Se pagan por acción.\n\n'
    'Si una empresa paga un dividendo de $50 por acción y tenés 400 acciones, cobrás $20.000.\n\n'
    'No todas las empresas pagan dividendos: muchas reinvierten sus ganancias para crecer. Y una empresa que paga hoy puede dejar de pagar.',
    facts=[('50 * 400', '20000')]),
  NU('Tenés 300 acciones y la empresa paga un dividendo de $80 por acción. ¿Cuánto cobrás?', 24000,
     '300 × $80 = $24.000.',
     'Multiplicá tus acciones por el dividendo.', 'Dividendos', unit='$', calc='300 * 80'),
  CH('¿Qué son los dividendos?',
     ['La parte de las ganancias que la empresa reparte entre sus socios.', 'El interés de un plazo fijo.', 'Una comisión por comprar acciones.'], 0,
     'Los dividendos salen de las ganancias de la empresa y se reparten por acción.',
     'Revisá la tarjeta.', 'Dividendos'),

  C('El precio cambia',
    'El precio de una acción cambia todos los días, según cómo le va a la empresa y lo que esperan quienes compran y venden.\n\n'
    'Si comprás 100 acciones a $2.000 y suben a $2.300, tu inversión pasa de $200.000 a $230.000: ganaste un 15 %. Pero también pueden bajar, y mucho.\n\n'
    'Solo ganás o perdés de verdad cuando vendés. Por eso las acciones son para la plata que no vas a necesitar por varios años.',
    facts=[('100 * 2000', '200000'), ('100 * 2300', '230000'), ('(2300 - 2000) * 100 // 2000', '15')]),
  NU('Compraste 50 acciones a $4.000 y hoy valen $3.600 cada una. ¿Cuánto vale tu inversión ahora?', 180000,
     '50 × $3.600 = $180.000. Pagaste $200.000, así que hoy vale $20.000 menos.',
     'Multiplicá las acciones por el precio de hoy.', 'El precio cambia', unit='$', calc='50 * 3600'),
  TF('Las acciones son una buena opción para la plata que vas a necesitar el mes que viene.', False,
     'Su precio puede bajar justo cuando necesitás vender. Son para plata que no vas a usar por varios años.',
     'Revisá la última frase de la tarjeta.', 'El precio cambia'),

  C('CEDEARs',
    'Los **CEDEARs** te permiten invertir desde la Argentina, en pesos, en acciones de empresas de otros países.\n\n'
    'Cada CEDEAR representa una parte de una acción del exterior. Su precio en pesos sigue al precio de esa acción y también al **dólar**: si el dólar sube, el CEDEAR sube en pesos, aunque la acción no se mueva.\n\n'
    'Así, con un CEDEAR invertís en una empresa y, a la vez, en dólares. Tiene los dos riesgos: el de la acción y el del tipo de cambio.'),
  CH('¿Qué es un CEDEAR?',
     ['Un certificado que te permite invertir en pesos en acciones de empresas del exterior.', 'Un plazo fijo en dólares.', 'Un bono de una provincia.'], 0,
     'Con un CEDEAR invertís, en pesos y desde la Argentina, en una acción de otro país.',
     'Revisá la tarjeta.', 'CEDEARs'),
  CH('La acción de una empresa del exterior no cambia de precio, pero el dólar sube. ¿Qué pasa con su CEDEAR en pesos?',
     ['Sube, aunque la acción no se movió.', 'Baja.', 'No cambia.'], 0,
     'El precio del CEDEAR en pesos sigue a la acción y también al dólar.',
     'El CEDEAR sigue al dólar.', 'CEDEARs'),
  ],
  [
  CH('¿Dónde se compran y se venden las acciones de las empresas grandes en la Argentina?',
     ['En BYMA, Bolsas y Mercados Argentinos.', 'En el supermercado.', 'En la oficina de la empresa.'], 0,
     'Las acciones se compran y se venden en la bolsa, que en la Argentina es BYMA.',
     'Es la bolsa.', 'Ser socio'),
  CH('A la empresa de la que sos socio le va mal y tiene pérdidas. ¿Qué te pasa a vos?',
     ['Te toca una parte: lo más probable es que tus acciones bajen.', 'Nada: solo te tocan las ganancias.', 'La empresa te devuelve lo que pusiste.'], 0,
     'Como socio, te toca una parte de las ganancias y también de las pérdidas.',
     'Sos socio en las buenas y en las malas.', 'Ser socio'),
  NU('Tenés 250 acciones y la empresa paga un dividendo de $120 por acción. ¿Cuánto cobrás?', 30000,
     '250 × $120 = $30.000.',
     'Multiplicá tus acciones por el dividendo.', 'Dividendos', unit='$', calc='250 * 120'),
  CH('Una empresa que gana plata no paga dividendos. ¿Por qué puede ser?',
     ['Porque reinvierte sus ganancias para crecer.', 'Porque está prohibido pagar dividendos.', 'Porque sus acciones no tienen dueños.'], 0,
     'Muchas empresas usan sus ganancias para crecer en lugar de repartirlas.',
     'Pensá en crecer.', 'Dividendos'),
  CH('Compraste acciones a $1.000 y hoy valen $800, pero no las vendiste. ¿Ya perdiste esa plata?',
     ['Todavía no: la pérdida se concreta cuando vendés.', 'Sí, para siempre.', 'No: las acciones siempre vuelven a subir.'], 0,
     'Mientras no vendas, el precio puede volver a subir o seguir bajando. Nada está asegurado.',
     'Revisá la última frase de la tarjeta.', 'El precio cambia'),
  CH('Compraste 200 acciones a $1.500 y subieron a $1.800. ¿Cuánto ganaste?',
     ['$60.000', '$300.000', '$360.000'], 0,
     'Cada acción ganó $300: 200 × $300 = $60.000.',
     'Calculá cuánto ganó cada acción.', 'El precio cambia', calc='200 * (1800 - 1500)'),
  TF('El precio de un CEDEAR en pesos depende también del dólar.', True,
     'Es así: sigue a la acción del exterior y al tipo de cambio.',
     'Revisá la tarjeta.', 'CEDEARs'),
  CH('¿Qué dos riesgos tiene un CEDEAR?',
     ['El de la acción del exterior y el del tipo de cambio.', 'Ninguno.', 'Solo el de la inflación.'], 0,
     'Su precio en pesos depende de la acción y del dólar.',
     'Pensá en lo que mueve su precio.', 'CEDEARs'),
  ])

LESSONS = [L7, L8, L9]
