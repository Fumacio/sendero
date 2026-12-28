"""Finanzas personales, Intermedio. Unidad 1: Bancos y pagos.

Los números van como se escriben en la Argentina: $45.000, 12,5 %. Cada cuenta de una tarjeta va en facts,
y cada ejercicio con números lleva calc para que construir.py rehaga la cuenta.
"""
from autor import *

UNIT = 'Bancos y pagos'

L1 = L('fi2-01', 'Cuentas y billeteras',
  'Conocés la caja de ahorro y la cuenta sueldo, distinguís el CBU, el CVU y el alias, y transferís sin errores.',
  ['La caja de ahorro', 'La cuenta sueldo', 'CBU, CVU y alias', 'Transferencias'],
  [
  C('La caja de ahorro',
    'La **caja de ahorro** es la cuenta básica de un banco: guardás plata, recibís transferencias y pagás con la tarjeta de débito.\n\n'
    'La caja de ahorro en pesos es **gratuita**: el banco no te puede cobrar por abrirla ni por mantenerla, y trae una tarjeta de débito sin costo.\n\n'
    'Las **billeteras virtuales**, las apps de pago, también te dan una cuenta. Algunas cuentas, de bancos o de billeteras, pagan un interés por la plata que dejás: son las **cuentas remuneradas**. Por ejemplo, $100.000 al 2 % mensual dan $2.000 en un mes.',
    facts=[('100000 * 2 // 100', '2000')]),
  CH('¿Cuánto te puede cobrar el banco por mantener una caja de ahorro en pesos?',
     ['Nada: es gratuita.', 'Un 10 % del saldo por mes.', 'Un monto por cada transferencia que recibís.'], 0,
     'La caja de ahorro en pesos es gratuita: no te pueden cobrar por abrirla ni por mantenerla, y la tarjeta de débito viene sin costo.',
     'Revisá qué dice la tarjeta sobre el costo.', 'Caja de ahorro'),
  NU('Dejás $300.000 en una cuenta remunerada que paga un 2 % por mes. ¿Cuánto interés cobrás en un mes?', 6000,
     '$300.000 × 2 ÷ 100 = $6.000.',
     'Multiplicá por 2 y dividí por 100.', 'Cuenta remunerada', unit='$', calc='300000 * 2 / 100'),

  C('La cuenta sueldo',
    'La **cuenta sueldo** la abre tu empleador en un banco para depositarte el sueldo todos los meses.\n\n'
    'Para vos es **gratuita**: no paga mantenimiento y trae una tarjeta de débito sin costo. Con esa tarjeta podés sacar efectivo en los cajeros del banco sin pagar comisión.\n\n'
    'En la cuenta sueldo también podés recibir otras transferencias y pagar con débito, como en una caja de ahorro.'),
  TF('La cuenta sueldo te cobra un mantenimiento por mes.', False,
     'La cuenta sueldo es gratuita para el trabajador: no paga mantenimiento y la tarjeta de débito viene sin costo.',
     'Revisá qué dice la tarjeta sobre el costo.', 'Cuenta sueldo'),
  CH('¿Quién abre tu cuenta sueldo?',
     ['Tu empleador, para depositarte el sueldo.', 'Vos, en una billetera virtual.', 'La ANSES, cuando empezás a trabajar.'], 0,
     'La abre tu empleador en un banco, y para vos no tiene costo.',
     'Es la cuenta donde cobrás el sueldo.', 'Cuenta sueldo'),

  C('CBU, CVU y alias',
    'Para recibir una transferencia tenés que pasar uno de estos datos:\n\n'
    '- El **CBU**, la clave bancaria uniforme: identifica una cuenta de un banco y tiene 22 números.\n'
    '- El **CVU**, la clave virtual uniforme: es lo mismo para una cuenta de una billetera virtual. También tiene 22 números.\n'
    '- El **alias**: un nombre fácil de recordar, como sol.mesa.rio, que reemplaza al CBU o al CVU. Tiene entre 6 y 20 caracteres, y lo podés cambiar.\n\n'
    'El alias, el CBU y el CVU se pueden compartir: con ellos solo te pueden mandar plata, no sacártela.'),
  MA('Uní cada dato con lo que identifica.',
     [['CBU', 'Una cuenta de un banco'], ['CVU', 'Una cuenta de una billetera virtual'], ['Alias', 'Un nombre fácil para cualquiera de las dos']],
     'El CBU es de los bancos, el CVU de las billeteras virtuales, y el alias reemplaza a cualquiera de los dos.',
     'La V del CVU es de virtual.', 'CBU, CVU y alias'),
  CL('Clasificá cada dato: ¿lo podés compartir para que te transfieran o es secreto?', ['Se puede compartir', 'Es secreto'],
     [('Tu alias', 0), ('Tu CBU o tu CVU', 0), ('La clave para entrar al banco', 1), ('El código que te llega por mensaje', 1), ('El PIN de la tarjeta', 1)],
     'Con el alias, el CBU o el CVU solo te pueden mandar plata. Las claves, los códigos y el PIN sirven para sacártela: no se comparten.',
     '¿Cuáles sirven solo para recibir plata?', 'CBU, CVU y alias'),

  C('Transferencias',
    'Las **transferencias inmediatas** llegan en el momento, cualquier día y a cualquier hora. Entre cuentas de personas suelen ser gratuitas, aunque cada banco tiene un límite por día.\n\n'
    'Antes de confirmar, revisá siempre el **nombre del titular** que te muestra la app: si te equivocás de alias, la plata va a otra persona y recuperarla no siempre se puede.\n\n'
    'Si te equivocaste, avisá enseguida a tu banco o billetera y guardá el comprobante.'),
  CH('Antes de confirmar una transferencia a un alias, ¿qué conviene revisar?',
     ['Que el nombre del titular sea el de la persona correcta.', 'Que el alias tenga mayúsculas.', 'Que sea de día.'], 0,
     'La app te muestra a nombre de quién está la cuenta. Si no es la persona que esperabas, no confirmes.',
     'La app te muestra un nombre.', 'Transferencias'),
  NU('Tenés $250.000 en la cuenta. Transferís $80.000 para el alquiler y $45.000 a tu hermana. ¿Cuánto te queda?', 125000,
     '$250.000 − $80.000 − $45.000 = $125.000.',
     'Restá las dos transferencias.', 'Transferencias', unit='$', calc='250000 - 80000 - 45000'),
  ],
  [
  CH('¿Qué es una cuenta remunerada?',
     ['Una cuenta que paga un interés por la plata que dejás.', 'Una cuenta que cobra por cada movimiento.', 'Una cuenta solo para pagar impuestos.'], 0,
     'Es una cuenta, de un banco o de una billetera, que te paga un interés por la plata que tenés guardada.',
     'Remunerar es pagar.', 'Cuenta remunerada'),
  NU('Tu billetera paga un 3 % por mes. Si dejás $80.000 todo el mes, ¿cuánto interés cobrás?', 2400,
     '$80.000 × 3 ÷ 100 = $2.400.',
     'Multiplicá por 3 y dividí por 100.', 'Cuenta remunerada', unit='$', calc='80000 * 3 / 100'),
  CH('¿Qué trae la cuenta sueldo, sin costo para vos?',
     ['Una tarjeta de débito.', 'Un préstamo que hay que pagar.', 'Un seguro de vida pago.'], 0,
     'La cuenta sueldo es gratuita y trae una tarjeta de débito, con la que sacás efectivo en los cajeros del banco sin comisión.',
     'Con eso sacás plata del cajero.', 'Cuenta sueldo'),
  TF('La cuenta sueldo la abre tu empleador para depositarte el sueldo.', True,
     'Es así: la abre tu empleador en un banco, y para vos es gratuita.',
     'Pensá en quién te paga el sueldo.', 'Cuenta sueldo'),
  CH('Una billetera virtual te da un número de 22 dígitos para recibir plata. ¿Cómo se llama?',
     ['CVU.', 'CBU.', 'CUIT.'], 0,
     'El CVU es la clave virtual uniforme: identifica una cuenta de una billetera virtual. El CBU es de los bancos.',
     'La V es de virtual.', 'CBU, CVU y alias'),
  FI('Completá qué reemplaza el alias.', ['CVU'], ['PIN', 'CUIT'],
     'El alias es un nombre fácil de recordar que reemplaza al CBU o al CVU. El PIN es secreto y el CUIT es tu número de contribuyente.',
     'Es la clave de las billeteras virtuales.', 'CBU, CVU y alias',
     text='El alias es un nombre fácil de recordar que reemplaza al CBU o al ___.'),
  NU('Tenés $180.000. Transferís $65.000 para la luz y el gas y $40.000 para el gimnasio. ¿Cuánto te queda?', 75000,
     '$180.000 − $65.000 − $40.000 = $75.000.',
     'Restá las dos transferencias.', 'Transferencias', unit='$', calc='180000 - 65000 - 40000'),
  CH('Te equivocaste de alias y transferiste a otra persona. ¿Qué conviene hacer?',
     ['Avisar enseguida a tu banco o billetera y guardar el comprobante.', 'Esperar a que la plata vuelva sola.', 'Hacer otra transferencia al mismo alias.'], 0,
     'Cuanto antes avises, más chances hay de recuperarla. Por eso conviene revisar el nombre del titular antes de confirmar.',
     'Cuanto antes, mejor.', 'Transferencias'),
  ])


L2 = L('fi2-02', 'Medios de pago',
  'Elegís cómo pagar: efectivo, débito, crédito, QR o transferencia, y revisás el resumen para que no se te escape nada.',
  ['Efectivo y débito', 'La tarjeta de crédito', 'QR y transferencias', 'Revisar el resumen'],
  [
  C('Efectivo y débito',
    'Con **efectivo** y con **débito** pagás con plata que ya tenés: no generás deuda.\n\n'
    'El débito saca la plata de tu cuenta en el momento y deja registro de cada pago, así que después podés ver en qué gastaste. El efectivo no deja rastro: si lo usás, anotá lo que gastás.\n\n'
    '> **Idea clave:** si querés controlar tus gastos, los medios que dejan registro te ayudan.'),
  CL('Clasificá cada medio de pago: ¿usa plata que ya tenés o es una deuda?', ['Plata que ya tenés', 'Una deuda'],
     [('El efectivo', 0), ('La tarjeta de débito', 0), ('Un pago con QR desde tu cuenta', 0), ('La tarjeta de crédito', 1), ('Una compra en cuotas con la tarjeta', 1)],
     'El efectivo, el débito y el QR desde tu cuenta usan plata que ya tenés. Con la tarjeta de crédito pagás después: es una deuda hasta que pagás el resumen.',
     '¿Con cuáles pagás después?', 'Efectivo y débito'),
  CH('¿Qué ventaja tiene el débito frente al efectivo?',
     ['Deja registro de cada pago en tu cuenta.', 'Te da más días para pagar.', 'Te paga intereses por cada compra.'], 0,
     'Cada pago con débito queda en los movimientos de tu cuenta, así que podés ver en qué gastaste sin anotar nada.',
     'Pensá en qué queda en tu cuenta después de pagar.', 'Efectivo y débito'),

  C('La tarjeta de crédito',
    'Con la **tarjeta de crédito** pagás después: las compras del mes se juntan en el resumen. Si pagás el total antes del vencimiento, no pagás intereses y ganás unos días.\n\n'
    'El **límite de compra** es cuánto podés gastar en total. Cada compra lo achica, y cuando pagás el resumen vuelve a estar disponible. Si tu límite es de $500.000 y gastaste $320.000, te quedan $180.000.\n\n'
    '> **Ojo:** el límite no es plata tuya. Lo que gastás con la tarjeta lo tenés que pagar con tus ingresos.',
    facts=[('500000 - 320000', '180000')]),
  NU('Este mes pagaste con crédito $45.000 de supermercado, $30.000 de nafta y $12.000 de una suscripción. ¿Cuánto vas a ver en el resumen?', 87000,
     'El resumen junta todas las compras del mes: $45.000 + $30.000 + $12.000 = $87.000.',
     'Sumá las tres compras.', 'Tarjeta de crédito', unit='$', calc='45000 + 30000 + 12000'),
  CH('¿Cuándo la tarjeta de crédito no te cuesta nada extra?',
     ['Cuando pagás el total del resumen antes del vencimiento.', 'Cuando pagás el mínimo.', 'Cuando la usás todos los días.'], 0,
     'Si pagás el total antes del vencimiento, no hay intereses. Si pagás menos, el resto genera intereses altos.',
     'Fijate qué pasa con el pago total.', 'Tarjeta de crédito'),

  C('QR y transferencias',
    'Para pagar con **QR**, abrís la app de tu banco o billetera, escaneás el código del comercio, revisás el monto y confirmás.\n\n'
    'En la Argentina el QR es **interoperable**: la app de tu banco puede leer el QR de un comercio aunque lo haya generado otra billetera.\n\n'
    'También podés pagar con una **transferencia** al alias del comercio. En los dos casos, antes de confirmar, revisá el monto y el nombre de quien cobra.'),
  OR('Ordená los pasos para pagar con QR.',
     ['Abrís la app del banco o de la billetera.', 'Escaneás el código del comercio.', 'Revisás el monto y el nombre del comercio.', 'Confirmás el pago.'],
     'Primero abrís la app, después escaneás, revisás y recién al final confirmás.',
     'Lo último es confirmar.', 'QR y transferencias'),
  TF('Con el QR interoperable, la app de tu banco puede leer el QR de un comercio aunque lo haya generado otra billetera.', True,
     'Es así: en la Argentina el QR es interoperable, así que no hace falta tener la misma app que el comercio.',
     'Revisá qué quiere decir interoperable.', 'QR y transferencias'),

  C('Revisar el resumen',
    'Una vez por mes, revisá el resumen de la tarjeta y los movimientos de tus cuentas. Buscá:\n\n'
    '- Compras que no reconocés.\n'
    '- Suscripciones que ya no usás.\n'
    '- Cuotas de compras viejas que siguen sumando.\n\n'
    'Si en el resumen de la tarjeta aparece algo que no compraste, tenés **30 días** desde que lo recibís para cuestionarlo ante el banco, y mientras lo revisan no te lo pueden cobrar.'),
  CH('En el resumen aparece una compra que no hiciste. ¿Qué conviene hacer?',
     ['Cuestionarla ante el banco cuanto antes.', 'Pagarla igual, para no tener problemas.', 'Esperar al resumen siguiente.'], 0,
     'Tenés 30 días desde que recibís el resumen para cuestionar un consumo, y mientras lo revisan no te lo pueden cobrar.',
     'Hay un plazo para hacerlo.', 'Revisar el resumen'),
  FI('Completá el plazo para cuestionar el resumen.', ['30'], ['3', '365'],
     'Tenés 30 días desde que recibís el resumen para cuestionar un consumo que no reconocés.',
     'Es un mes, más o menos.', 'Revisar el resumen',
     text='Tenés ___ días desde que recibís el resumen para cuestionar una compra.'),
  ],
  [
  CH('¿Con cuál de estos medios de pago gastás plata que todavía no tenés?',
     ['La tarjeta de crédito.', 'La tarjeta de débito.', 'El efectivo.'], 0,
     'Con la tarjeta de crédito pagás después: hasta que pagás el resumen, es una deuda.',
     'Uno de los tres se paga después.', 'Efectivo y débito'),
  CH('Pagaste en efectivo. ¿Qué conviene hacer para no perder el control?',
     ['Anotar el gasto, porque no queda registro.', 'Nada: el efectivo no cuenta.', 'Pedirle un resumen al comercio.'], 0,
     'El efectivo no deja rastro en ninguna cuenta. Si no lo anotás, es fácil olvidarlo.',
     '¿Dónde queda registrado un pago en efectivo?', 'Efectivo y débito'),
  NU('Tu límite de compra es de $600.000 y ya gastaste $420.000. ¿Cuánto te queda disponible?', 180000,
     '$600.000 − $420.000 = $180.000. Y lo que gastaste lo tenés que pagar en el resumen.',
     'Restá lo que gastaste al límite.', 'Tarjeta de crédito', unit='$', calc='600000 - 420000'),
  CH('Pagás con crédito y pagás el total al vencimiento. ¿Qué ganás frente al débito?',
     ['Unos días más para pagar, sin costo.', 'Un descuento obligatorio.', 'Intereses a tu favor.'], 0,
     'Si pagás el total, la tarjeta no te cobra intereses y te da unos días más. Si no lo pagás todo, sale cara.',
     'Pagás después.', 'Tarjeta de crédito'),
  CH('Vas a pagar con QR. ¿Qué revisás antes de confirmar?',
     ['El monto y el nombre del comercio.', 'El color del código.', 'La hora del pago.'], 0,
     'Antes de confirmar, la app te muestra cuánto vas a pagar y a quién. Si algo no coincide, no confirmes.',
     'Cuánto y a quién.', 'QR y transferencias'),
  TF('Para pagar con QR, tu app y la del comercio tienen que ser de la misma empresa.', False,
     'No hace falta: en la Argentina el QR es interoperable, así que cualquier app de pago puede leerlo.',
     'Revisá qué quiere decir interoperable.', 'QR y transferencias'),
  MA('Uní cada cosa del resumen con lo que conviene hacer.',
     [['Una compra que no reconocés', 'Cuestionarla ante el banco'], ['Una suscripción que ya no usás', 'Darla de baja'], ['Una cuota de una compra vieja', 'Tenerla en cuenta en el presupuesto']],
     'Revisar el resumen todos los meses te ayuda a detectar errores, cortar gastos que no usás y saber cuánto debés.',
     'Empezá por la compra que no reconocés.', 'Revisar el resumen'),
  NU('En el resumen ves 3 suscripciones de $8.500 cada una que ya no usás. ¿Cuánto ahorrás por año si las das de baja?', 306000,
     '3 × $8.500 = $25.500 por mes, y × 12 meses = $306.000 por año.',
     'Calculá el mes y multiplicá por 12.', 'Revisar el resumen', unit='$', calc='3 * 8500 * 12'),
  ])


L3 = L('fi2-03', 'Estafas',
  'Reconocés los engaños por mensaje, cuidás tus claves y códigos, detectás las señales de alerta y sabés qué hacer si te pasa.',
  ['El engaño por mensaje', 'Las claves y los códigos', 'Señales de alerta', 'Qué hacer si te pasa'],
  [
  C('El engaño por mensaje',
    'Muchas estafas empiezan con un mensaje por WhatsApp, por SMS, por correo o en redes: “tu cuenta fue bloqueada”, “ganaste un premio”, “te devolvemos un cobro”.\n\n'
    'El mensaje trae un **enlace** a una página que copia la del banco, para que pongas tu usuario y tu clave. También hay perfiles falsos que se hacen pasar por el soporte de un banco o de una billetera.\n\n'
    '> **Idea clave:** no entres desde un enlace que te mandaron. Entrá siempre desde la app oficial o escribiendo vos la dirección.'),
  CH('Te llega un mensaje: “Tu cuenta fue bloqueada. Entrá a este enlace para recuperarla”. ¿Qué hacés?',
     ['No toco el enlace y entro desde la app oficial del banco.', 'Entro al enlace y pongo mis datos.', 'Respondo el mensaje con mi clave.'], 0,
     'Es el engaño más común: el enlace lleva a una página falsa. Si querés ver si pasa algo, entrá desde la app oficial.',
     '¿Quién te asegura que el enlace es del banco?', 'Engaño por mensaje'),
  CL('Clasificá cada mensaje: ¿es sospechoso o normal?', ['Sospechoso', 'Normal'],
     [('Ganaste un premio: pagá el envío para recibirlo', 0), ('Tu cuenta se bloquea hoy si no entrás a este enlace', 0), ('Cambié de número: transferime urgente', 0),
      ('La app del banco te avisa de un pago que hiciste', 1), ('El resumen de la tarjeta, que bajás desde la app', 1)],
     'Los sospechosos te apuran, te piden plata o te mandan a un enlace. Los normales te informan algo que hiciste y no te piden nada.',
     '¿Cuáles te piden algo con urgencia?', 'Engaño por mensaje'),

  C('Las claves y los códigos',
    'Hay datos que no se comparten con nadie:\n\n'
    '- La **clave** para entrar al banco o a la billetera.\n'
    '- El **PIN** de la tarjeta.\n'
    '- El **código de verificación** que te llega por mensaje o que te da la app.\n'
    '- El código de seguridad de la tarjeta, los tres números de atrás.\n\n'
    'El código de verificación sirve para **confirmar una operación**: si se lo das a alguien, le estás dando permiso para operar con tu cuenta.\n\n'
    '> **Ojo:** el banco nunca te va a pedir tus claves ni tus códigos, ni por teléfono, ni por mensaje, ni por correo.'),
  TF('Si te llama alguien del banco, le podés dar el código que te llegó por mensaje.', False,
     'El banco nunca te pide tus códigos. Quien te los pide, aunque diga ser del banco, quiere usarlos para operar con tu cuenta.',
     'Revisá qué dice el aviso de la tarjeta.', 'Claves y códigos'),
  MA('Uní cada dato secreto con lo que protege.',
     [['El PIN', 'Usar la tarjeta en el cajero'], ['La clave del banco', 'Entrar a tu cuenta'], ['El código de verificación', 'Confirmar una operación']],
     'Cada uno abre una puerta distinta de tu cuenta. Por eso ninguno se comparte.',
     'El PIN es de la tarjeta.', 'Claves y códigos'),

  C('Señales de alerta',
    'Sospechá cuando:\n\n'
    '- Te **apuran**: “es ahora o nunca”, “tu cuenta se bloquea hoy”.\n'
    '- Te prometen algo **demasiado bueno**: premios que no pediste o ganancias enormes y seguras.\n'
    '- Te piden ir a un **cajero** para cobrar algo: en el cajero no se cobran premios ni devoluciones.\n'
    '- Te escribe un familiar desde un **número nuevo** y te pide plata urgente.\n'
    '- Te ofrecen un préstamo que no pediste y te piden que lo aceptes.\n\n'
    'Ante la duda, cortá y comunicate vos por un canal oficial.'),
  CH('¿Cuál de estas es una señal de alerta de estafa?',
     ['Te apuran para que hagas algo ya.', 'El aviso llega a la app oficial y no te pide nada.', 'Te dan tiempo para pensarlo.'], 0,
     'El apuro es la señal más común: no quieren que pienses ni que consultes.',
     '¿Qué no quiere que hagas un estafador?', 'Señales de alerta'),
  NU('Te ofrecen invertir $100.000 y te prometen devolverte $150.000 en una semana. ¿Qué ganancia te prometen, en porcentaje?', 50,
     '$150.000 − $100.000 = $50.000, que es el 50 % de $100.000. Ninguna inversión seria garantiza eso en una semana: es una señal de estafa.',
     'Dividí la ganancia por lo que ponés y multiplicá por 100.', 'Señales de alerta', unit='%', calc='(150000 - 100000) / 100000 * 100'),

  C('Qué hacer si te pasa',
    'Si te estafaron o diste un dato que no debías:\n\n'
    '1. **Llamá a tu banco o billetera** por el canal oficial y pedí bloquear la cuenta o la tarjeta.\n'
    '2. **Cambiá tus claves.**\n'
    '3. **Hacé la denuncia** en la policía o en la fiscalía.\n'
    '4. **Reclamá por escrito** al banco y guardá el número de reclamo.\n\n'
    'Si el banco no te responde en 10 días hábiles, o la respuesta no te conforma, podés reclamar en el Banco Central, en su sitio de Usuarios Financieros.\n\n'
    'No te quedes callado por vergüenza: le puede pasar a cualquiera, y cuanto antes actúes, mejor.'),
  OR('Ordená qué hacer si te estafaron.',
     ['Llamás al banco por el canal oficial y bloqueás.', 'Cambiás tus claves.', 'Hacés la denuncia.', 'Reclamás por escrito al banco.'],
     'Lo primero es bloquear, para que no puedan seguir operando. Después cambiás las claves, denunciás y reclamás.',
     'Lo primero es frenar al estafador.', 'Qué hacer'),
  CH('El banco no respondió tu reclamo en 10 días hábiles. ¿Dónde podés seguir?',
     ['En el Banco Central, en Usuarios Financieros.', 'En el perfil del banco en redes, con tu clave.', 'En ningún lado.'], 0,
     'Si el banco no responde en 10 días hábiles o la respuesta no te conforma, podés reclamar en el Banco Central.',
     'Es el organismo que controla a los bancos.', 'Qué hacer'),
  ],
  [
  CH('Un perfil en redes dice ser el soporte de tu banco y te escribe primero. ¿Qué pensás?',
     ['Que puede ser falso: los bancos no piden claves ni datos por redes.', 'Que es seguro porque tiene el logo.', 'Que hay que darle tus datos rápido.'], 0,
     'Cualquiera puede copiar un logo. Si tenés un problema, comunicate vos por los canales oficiales del banco.',
     'Un logo se copia fácil.', 'Engaño por mensaje'),
  FI('Completá cómo conviene entrar al banco.', ['aplicación'], ['enlace', 'publicidad'],
     'Entrá siempre desde la aplicación oficial o escribiendo vos la dirección, nunca desde un enlace que te mandaron.',
     'No es lo que te mandan por mensaje.', 'Engaño por mensaje',
     text='Para entrar al banco, usá la ___ oficial o escribí vos la dirección.'),
  CH('¿Quién te puede pedir el PIN de tu tarjeta?',
     ['Nadie: el PIN es solo tuyo.', 'El banco, por teléfono.', 'El cajero del supermercado.'], 0,
     'El PIN no se le da a nadie, ni siquiera al banco. Lo escribís vos, sin que nadie mire.',
     'Es secreto.', 'Claves y códigos'),
  CH('Alguien te pide el código de verificación que te llegó para “confirmar tu identidad”. ¿Qué está buscando?',
     ['Autorizar una operación con tu cuenta.', 'Mandarte un regalo.', 'Darte de baja de una promoción.'], 0,
     'El código sirve para confirmar operaciones. Si lo das, el estafador puede transferir tu plata o pedir un préstamo a tu nombre.',
     '¿Para qué sirve ese código?', 'Claves y códigos'),
  CH('Te escribe un familiar desde un número nuevo y te pide plata urgente. ¿Qué conviene hacer?',
     ['Llamarlo al número de siempre antes de transferir.', 'Transferir rápido, porque es urgente.', 'Mandarle tu clave para que lo haga él.'], 0,
     'Es un engaño muy común. Con una llamada al número de siempre salís de la duda.',
     'Verificá por otro lado.', 'Señales de alerta'),
  NU('Te prometen duplicar tu plata en un mes. Si ponés $200.000, ¿cuánto te dicen que vas a tener?', 400000,
     'Duplicar es multiplicar por 2: $400.000. Una ganancia del 100 % en un mes, y garantizada, es una señal de estafa.',
     'Duplicar es multiplicar por 2.', 'Señales de alerta', unit='$', calc='200000 * 2'),
  TF('Si te estafaron, lo primero es llamar al banco por un canal oficial para bloquear la cuenta o la tarjeta.', True,
     'Es así: bloquear primero frena al estafador. Después cambiás las claves, denunciás y reclamás.',
     'Lo primero es frenar al estafador.', 'Qué hacer'),
  CH('Te robaron el celular, que tiene la app del banco. ¿Qué hacés primero?',
     ['Llamás al banco para bloquear el acceso y cambiás las claves.', 'Esperás a ver si alguien lo devuelve.', 'Publicás tu número de cuenta en redes.'], 0,
     'Con el celular en otras manos, lo urgente es bloquear el acceso a tus cuentas y cambiar las claves.',
     'Cuidá primero tu plata.', 'Qué hacer'),
  ])

LESSONS = [L1, L2, L3]
