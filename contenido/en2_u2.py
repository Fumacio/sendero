"""Inglés para viajar, Intermedio. Unidad 2: En camino.

Las frases en inglés van en cursiva en tarjetas, consignas, explicaciones y pistas (la app las lee con voz en inglés).
En opciones, pares, renglones y textos para completar van sin formato.
Las traducciones van entre comillas “así”.
"""
from autor import *

UNIT = 'En camino'

L4 = L('en2-04', 'Anuncios del aeropuerto',
  'Entendés los anuncios y las pantallas del aeropuerto: embarques, demoras, cambios de puerta y última llamada.',
  ['Embarque y puerta', 'A horario, demorado o cancelado', 'Última llamada y cambios de puerta', 'Los carteles del aeropuerto'],
  [
  C('Embarque y puerta',
    'Los anuncios de embarque siguen casi siempre la misma forma: *Flight thirteen oh two to Miami is now boarding at gate twenty-one* (“el vuelo 1302 a Miami está embarcando por la puerta 21”).\n\n'
    'Muchas aerolíneas embarcan por grupos: *We are now boarding group three* (“estamos embarcando al grupo 3”). Tu grupo figura en la tarjeta de embarque. Primero suele ir el *priority boarding* (“embarque prioritario”), para familias con chicos y personas que necesitan ayuda.\n\n'
    'Y siempre te van a pedir: *Please have your boarding pass and passport ready* (“tengan a mano la tarjeta de embarque y el pasaporte”).'),
  LI('Escuchá el anuncio y elegí por qué puerta se embarca.', 'Flight thirteen oh two to Miami is now boarding at gate twenty-one.',
     ['Por la puerta 21', 'Por la puerta 13', 'Por la puerta 2'], 0,
     'El número del vuelo es *thirteen oh two*, 1302, y la puerta es *gate twenty-one*, la 21.',
     'Prestá atención a lo que viene después de *gate*.', 'Embarque'),
  CH('Escuchás *We are now boarding group three* y tu tarjeta dice *Group 5*. ¿Qué hacés?',
     ['Esperás a que llamen a tu grupo', 'Vas a embarcar', 'Vas a otra puerta', 'Pedís otro asiento'], 0,
     'Están embarcando al grupo 3. El tuyo es el 5, así que esperás a que lo llamen.',
     '¿Qué grupo están llamando?', 'Embarque'),

  C('A horario, demorado o cancelado',
    'En las pantallas, la columna *Status* (“estado”) te dice qué pasa con tu vuelo:\n\n'
    '- *On time*: a horario.\n- *Delayed*: demorado.\n- *Cancelled*: cancelado. En Estados Unidos se escribe *canceled*, con una sola *l*.\n'
    '- *Boarding*: embarcando.\n- *Gate closed*: la puerta ya cerró.\n- *Departed*: ya salió.\n- *Landed*: ya aterrizó.\n\n'
    'Cuando hay demoras vas a escuchar *We apologize for the delay* (“pedimos disculpas por la demora”) y a veces la causa: *due to bad weather* (“por mal tiempo”).'),
  MA('Uní cada estado de la pantalla con su significado.',
     [['On time', 'A horario'], ['Delayed', 'Demorado'], ['Gate closed', 'Puerta cerrada'], ['Departed', 'Ya salió']],
     '*On time* es a horario y *delayed*, demorado. *Gate closed* avisa que ya no se puede embarcar, y *departed*, que el avión ya salió.',
     '*Closed* es “cerrado”.', 'Estados del vuelo'),
  TY('En la pantalla, tu vuelo dice que está a horario. Escribí las dos palabras en inglés que lo dicen.', ['On time'],
     'A horario se dice *on time*: es lo que querés ver al lado de tu vuelo.',
     'Es lo contrario de *delayed*.', 'Estados del vuelo'),

  C('Última llamada y cambios de puerta',
    'Si se hace tarde, vas a escuchar *This is the final call for flight 405 to London* (“última llamada para el vuelo 405 a Londres”). También se dice *last call*.\n\n'
    'A veces llaman a un pasajero por su nombre: *Passenger Gómez, please proceed to gate twelve immediately* (“pasajero Gómez, diríjase de inmediato a la puerta 12”). Si escuchás tu nombre, andá enseguida.\n\n'
    'Y si cambia la puerta: *There has been a gate change. Your flight will now leave from gate eight* (“hubo un cambio de puerta: tu vuelo ahora sale por la puerta 8”).'),
  DI('Completá el diálogo en el aeropuerto.',
     [('Anuncio', 'This is the final call for flight 405 to London.'), ('Vos', '___'), ('Empleada', 'Gate eight. Please hurry.')],
     ['Excuse me, which gate is it?', 'Excuse me, what time does it land?', 'Excuse me, is it delayed?'], 0,
     'La empleada te contesta con una puerta, *gate eight*, así que le preguntaste por cuál se embarca.',
     'Fijate qué te responde la empleada.', 'Última llamada'),
  LI('Escuchá el anuncio y elegí qué cambió.', 'There has been a gate change. Your flight will now leave from gate eight.',
     ['La puerta: ahora es la 8', 'La hora: ahora sale a las 8', 'El destino del vuelo'], 0,
     '*Gate change* es “cambio de puerta”, y *will now leave from gate eight* dice que ahora sale por la puerta 8.',
     '*Gate* es la puerta de embarque.', 'Última llamada'),

  C('Los carteles del aeropuerto',
    'Los carteles que más vas a seguir:\n\n'
    '- *Departures*: partidas. *Arrivals*: llegadas.\n'
    '- *Connections* o *Transfers*: conexiones, para tomar otro vuelo.\n'
    '- *Security*: el control de seguridad.\n'
    '- *Baggage claim*: donde retirás las valijas.\n'
    '- *Customs*: la aduana, donde pueden revisar lo que traés.\n'
    '- *Exit*: salida.\n\n'
    'En las pantallas, las columnas suelen ser *Flight*, *Destination* (destino), *Time*, *Gate* y *Status*.'),
  CH('Acabás de aterrizar y buscás tu valija. ¿Qué cartel seguís?', ['Baggage claim', 'Departures', 'Security', 'Connections'], 0,
     '*Baggage claim* es donde retirás las valijas. *Departures* es para salir de viaje y *Security*, el control antes de embarcar.',
     '*Baggage* es equipaje.', 'Carteles'),
  TF('*Customs* es la aduana, donde pueden revisar lo que traés.', True,
     'Después de retirar las valijas pasás por *customs*, la aduana. Ahí pueden preguntarte qué traés o revisar el equipaje.',
     'Es el último control antes de salir del aeropuerto.', 'Carteles'),
  ],
  [
  CH('¿Qué te piden con *Please have your boarding pass ready*?',
     ['Que tengas a mano la tarjeta de embarque', 'Que despaches la valija', 'Que vayas a la puerta', 'Que esperes tu grupo'], 0,
     '*Ready* es “listo”: te piden que tengas la tarjeta de embarque lista para mostrarla.',
     '*Boarding pass* es la tarjeta de embarque.', 'Embarque'),
  LI('Escuchá el anuncio y elegí qué dice.', 'We are now boarding group three.',
     ['Que están embarcando al grupo 3', 'Que el grupo 3 tiene que esperar', 'Que el vuelo sale en tres minutos'], 0,
     '*Now boarding* es “embarcando ahora”: le toca al grupo 3.',
     '*Boarding* es “embarcando”.', 'Embarque'),
  CH('¿Qué significa *We apologize for the delay*?',
     ['Pedimos disculpas por la demora', 'El vuelo está a horario', 'El vuelo fue cancelado', 'Gracias por volar con nosotros'], 0,
     '*Apologize* es “pedir disculpas” y *delay*, “demora”.',
     '*Delay* aparece en *delayed*.', 'Estados del vuelo'),
  TF('En Estados Unidos, *canceled* con una sola *l* también quiere decir cancelado.', True,
     'En Estados Unidos se escribe *canceled* y en el Reino Unido, *cancelled*. Las dos quieren decir lo mismo.',
     'Es la misma palabra, escrita de dos formas.', 'Estados del vuelo'),
  FI('Completá el anuncio de última llamada.', ['final'], ['first', 'fine'],
     '*Final call* es “última llamada”. También se dice *last call*.',
     'Es la última vez que llaman.', 'Última llamada',
     text='This is the ___ call for flight 405.'),
  LI('Escuchá el anuncio y elegí qué le piden al pasajero.', 'Passenger Gómez, please proceed to gate twelve immediately.',
     ['Que vaya ya a la puerta 12', 'Que espere en la puerta 12', 'Que su vuelo sale a las 12'], 0,
     '*Proceed to gate twelve* es “diríjase a la puerta 12”, e *immediately*, “de inmediato”.',
     '*Immediately* se parece a una palabra en castellano.', 'Última llamada'),
  MA('Uní cada cartel con su significado.',
     [['Departures', 'Partidas'], ['Arrivals', 'Llegadas'], ['Baggage claim', 'Retiro de equipaje'], ['Customs', 'Aduana']],
     '*Departures* y *arrivals* son partidas y llegadas. *Baggage claim* es donde retirás las valijas y *customs*, la aduana.',
     '*Arrive* es “llegar”.', 'Carteles'),
  DI('Completá el diálogo después de aterrizar.',
     [('Vos', 'Excuse me. Where is baggage claim?'), ('Empleado', '___'), ('Vos', 'Downstairs. Thank you.')],
     ["It's downstairs, after customs.", "It's on time.", "It's the final call."], 0,
     'Preguntaste dónde está el retiro de equipaje y repetís *Downstairs*, así que te dijo que está abajo.',
     '¿Qué repetís vos después?', 'Carteles'),
  ])


L5 = L('en2-05', 'Vuelos y valijas con problemas',
  'Resolvés una conexión perdida, avisás que tu valija no llegó, la describís y completás el formulario.',
  ['Perdí la conexión', 'La valija no llegó', 'Describir tu valija', 'El formulario'],
  [
  C('Perdí la conexión',
    'Si un vuelo se demora y perdés el siguiente, andá al mostrador de la aerolínea o al de conexiones, *the transfer desk*, y decí *I missed my connection* (“perdí la conexión”).\n\n'
    'Frases útiles:\n\n'
    '- *My first flight was delayed* (“mi primer vuelo se demoró”).\n'
    '- *Can you put me on the next flight?* (“¿me pueden poner en el próximo vuelo?”).\n'
    '- *Is there a later flight?* (“¿hay un vuelo más tarde?”).\n\n'
    'Si tenés que esperar muchas horas, preguntá *Can I get a meal voucher?* (“¿me dan un vale para comer?”).'),
  CH('Tu primer vuelo llegó tarde y perdiste el siguiente. ¿Qué decís en el mostrador?',
     ['I missed my connection.', 'I lost my wallet.', 'I have a reservation.', "I'm just looking."], 0,
     '*I missed my connection* es “perdí la conexión”. *Miss* se usa para un vuelo, un tren o un colectivo que se te pasó.',
     '*Connection* es la conexión.', 'Conexión'),
  DI('Completá el diálogo en el mostrador.',
     [('Vos', 'I missed my connection to Boston.'), ('Empleada', "Don't worry. There's another flight at nine."), ('Vos', '___')],
     ['Can you put me on that flight, please?', 'Can I have the check, please?', 'Can I try it on?'], 0,
     'La empleada te ofrece otro vuelo a las nueve, así que le pedís que te pongan en ese vuelo.',
     'Te ofrecen otro vuelo.', 'Conexión'),

  C('La valija no llegó',
    'Si tu valija no aparece en la cinta, andá a la oficina de equipaje, *lost baggage* o *baggage services*, y decí:\n\n'
    "- *My suitcase didn't arrive* (“mi valija no llegó”).\n"
    '- *My bag is missing* (“falta mi valija”).\n'
    '- *My suitcase is damaged* (“mi valija llegó dañada”).\n\n'
    'Te van a pedir el *baggage tag*: el ticket que te dieron al despachar la valija, con un código de barras. Guardalo siempre hasta retirar el equipaje.'),
  LI('Escuchá y elegí qué le pasó.', "My suitcase didn't arrive.", ['Su valija no llegó', 'Su valija está rota', 'Perdió el vuelo'], 0,
     "*Didn't arrive* es “no llegó”. Si estuviera rota, diría *damaged*.",
     '*Arrive* es “llegar”.', 'Equipaje perdido'),
  MA('Uní cada palabra del equipaje con su significado.',
     [['Suitcase', 'Valija'], ['Baggage tag', 'Ticket de la valija'], ['Damaged', 'Dañada'], ['Missing', 'Perdida']],
     '*Suitcase* es valija, y el *baggage tag* es el ticket que te dan al despacharla. *Damaged* es dañada y *missing*, que falta.',
     'El ticket es lo que te dan al despachar.', 'Equipaje perdido'),

  C('Describir tu valija',
    'Te van a preguntar *What does it look like?* (“¿cómo es?”). Se describe con el tamaño, el color y lo que es, en ese orden: *a large black suitcase* (“una valija grande y negra”).\n\n'
    '- Tamaño: *small*, *medium*, *large*.\n'
    '- Color: *black*, *blue*, *red*, *green*, *gray*.\n'
    '- Tipo: *a hard suitcase* (rígida), *a soft bag* (blanda), *with wheels* (con ruedas).\n\n'
    'Algo que la distinga ayuda mucho: *It has a red ribbon on the handle* (“tiene una cinta roja en la manija”).'),
  OR('Ordená las palabras para decir “es una valija grande y negra”.', ["It's", 'a', 'large', 'black', 'suitcase.'],
     'En inglés va primero el tamaño, *large*, después el color, *black*, y al final la cosa: *suitcase*.',
     "Empezá por *It's*.", 'Describir la valija'),
  TY('Escribí en inglés “una valija chica y azul”.', ['A small blue suitcase.', 'A small blue bag.'],
     'Primero el tamaño y después el color: *a small blue suitcase*. En inglés los dos van antes de la cosa.',
     'Chica es *small* y azul, *blue*.', 'Describir la valija'),

  C('El formulario',
    'Para reclamar la valija vas a completar un formulario, *a form*. Los datos que te piden:\n\n'
    '- *Full name*: nombre completo. *Last name*: apellido.\n'
    '- *Date of birth*: fecha de nacimiento.\n'
    '- *Flight number*: número de vuelo.\n'
    '- *Delivery address*: la dirección donde te la llevan, por ejemplo la del hotel.\n'
    '- *Phone number* y *Email*.\n'
    '- *Signature*: firma.\n\n'
    "Cuando la encuentren, te van a decir *We'll deliver it to your hotel* (“se la llevamos a su hotel”)."),
  MA('Uní cada dato del formulario con su significado.',
     [['Date of birth', 'Fecha de nacimiento'], ['Signature', 'Firma'], ['Last name', 'Apellido'], ['Flight number', 'Número de vuelo']],
     '*Birth* es nacimiento, *signature* es firma y *last name*, el apellido.',
     '*Last name* es el nombre que va último.', 'Formulario'),
  CH('En el formulario dice *Delivery address*. ¿Qué ponés?',
     ['La dirección donde te alojás', 'Tu número de vuelo', 'Tu fecha de nacimiento', 'Tu firma'], 0,
     '*Delivery address* es la dirección de entrega: donde te van a llevar la valija, como el hotel.',
     '*Deliver* es “entregar”.', 'Formulario'),
  ],
  [
  LI('Escuchá la pregunta y elegí qué quiere saber.', 'Is there a later flight to Chicago?',
     ['Si hay un vuelo más tarde a Chicago', 'Si el vuelo a Chicago está demorado', 'Cuánto cuesta el vuelo a Chicago'], 0,
     '*A later flight* es “un vuelo más tarde”.',
     '*Later* viene de *late*, “tarde”.', 'Conexión'),
  TY('Escribí en inglés “perdí la conexión”.', ['I missed my connection.', 'I missed my connecting flight.'],
     'Se dice *I missed my connection*. Con *miss* se dice que se te pasó un vuelo, un tren o un colectivo.',
     'Usá *missed*.', 'Conexión'),
  CH('Te piden el *baggage tag*. ¿Qué buscás?',
     ['El ticket que te dieron al despachar la valija', 'La tarjeta de embarque', 'La llave de la valija', 'El pasaporte'], 0,
     'El *baggage tag* es el ticket con el código de la valija que te dan al despacharla.',
     '*Tag* es “etiqueta”.', 'Equipaje perdido'),
  FI('Completá: tu valija llegó rota.', ['damaged'], ['missing', 'delayed'],
     '*Damaged* es dañada. *Missing* sería que no llegó, y *delayed*, demorada.',
     'La valija llegó, pero mal.', 'Equipaje perdido',
     text='My suitcase is ___.'),
  LI('Escuchá cómo es la valija y elegí la descripción.', "It's a large red suitcase with wheels.",
     ['Grande, roja y con ruedas', 'Chica, roja y sin ruedas', 'Grande, negra y con ruedas'], 0,
     '*Large* es grande, *red* es rojo y *with wheels*, con ruedas.',
     'Escuchá el tamaño y el color.', 'Describir la valija'),
  CH('¿Cuál de estas descripciones está bien armada?', ['A small green bag.', 'A bag small green.', 'A green bag small.'], 0,
     'En inglés el tamaño y el color van antes de la cosa, y primero el tamaño: *a small green bag*.',
     'La cosa, *bag*, va al final.', 'Describir la valija'),
  DI('Completá el diálogo en la oficina de equipaje.',
     [('Empleado', "What's your address here?"), ('Vos', '___'), ('Empleado', "OK. We'll deliver it to your hotel tomorrow.")],
     ["I'm staying at the Park Hotel, on Main Street.", "I'm from Argentina.", 'My flight number is 405.'], 0,
     'Te preguntan tu dirección en la ciudad, y el empleado después habla de tu hotel: le diste la dirección donde te alojás.',
     '*Address* es “dirección”.', 'Formulario'),
  CH('En el formulario dice *Signature*. ¿Qué tenés que hacer?', ['Firmar', 'Poner tu nombre completo', 'Poner la fecha', 'Poner tu dirección'], 0,
     '*Signature* es la firma. Tu nombre completo sería *full name*.',
     'Se parece a “signatura”, pero es otra cosa.', 'Formulario'),
  ])


L6 = L('en2-06', 'Alquilar un auto',
  'Alquilás un auto, cargás nafta, estacionás y entendés las señales de tránsito.',
  ['La licencia y el seguro', 'La estación de servicio', 'Estacionar', 'Las señales'],
  [
  C('La licencia y el seguro',
    "Para alquilar: *I'd like to rent a car* (“quisiera alquilar un auto”). En el Reino Unido se dice *hire*.\n\n"
    "Te van a pedir *Can I see your driver's license?* (“¿me muestra su licencia de conducir?”). En muchos países piden además el permiso internacional, *International Driving Permit*.\n\n"
    'Lo que conviene preguntar:\n\n'
    '- *Is insurance included?* (“¿el seguro está incluido?”). *Full coverage* es cobertura total.\n'
    '- *Is there a deposit?* (“¿hay un depósito?”): suelen bloquear un monto en la tarjeta.\n\n'
    'Y te van a preguntar *Automatic or manual?*: si querés caja automática o manual.'),
  CH("En el mostrador te dicen *Can I see your driver's license?*. ¿Qué te piden?",
     ['La licencia de conducir', 'El pasaporte', 'La tarjeta de crédito', 'El seguro'], 0,
     "*Driver's license* es la licencia de conducir. *Driver* es el que maneja.",
     '*Driver* es “conductor”.', 'Alquilar'),
  DI('Completá el diálogo en la agencia de autos.',
     [('Empleado', 'Automatic or manual?'), ('Vos', '___'), ('Empleado', 'No problem. We have an automatic car for you.')],
     ['Automatic, please.', 'Full coverage, please.', 'A double room, please.'], 0,
     'Te preguntan qué caja querés y el empleado te ofrece un auto automático: pediste *Automatic, please*.',
     '¿Qué te ofrece el empleado después?', 'Alquilar'),

  C('La estación de servicio',
    'La estación de servicio es *gas station* en Estados Unidos y *petrol station* en el Reino Unido. La nafta es *gas* o *petrol*, y también hay *diesel*.\n\n'
    'En Estados Unidos casi siempre te servís solo y pagás antes, en la caja o en el surtidor, *the pump*: *Forty dollars on pump four, please* (“cuarenta dólares en el surtidor 4”).\n\n'
    'Si te atienden: *Fill it up, please* (“lleno, por favor”).\n\n'
    '> **Ojo:** muchas agencias piden devolver el auto con el tanque lleno, *with a full tank*.'),
  MA('Uní cada palabra de la estación de servicio con su significado.',
     [['Gas station', 'Estación de servicio'], ['Petrol', 'Nafta'], ['Pump', 'Surtidor'], ['Full tank', 'Tanque lleno']],
     '*Gas station* es la estación de servicio de Estados Unidos. *Petrol* es la nafta en el Reino Unido, y *pump*, el surtidor.',
     '*Full* es “lleno”.', 'Estación de servicio'),
  LI('Escuchá lo que pide el cliente y elegí qué significa.', 'Forty dollars on pump four, please.',
     ['Cuarenta dólares en el surtidor 4', 'Cuatro dólares en el surtidor 40', 'Catorce dólares en el surtidor 4'], 0,
     '*Forty dollars* son cuarenta dólares, y *pump four*, el surtidor 4.',
     '*Forty* es 40 y *fourteen*, 14.', 'Estación de servicio'),

  C('Estacionar',
    'El estacionamiento es *parking lot* en Estados Unidos y *car park* en el Reino Unido.\n\n'
    '- *Can I park here?* (“¿puedo estacionar acá?”).\n'
    '- *No parking*: prohibido estacionar.\n'
    '- *Free parking*: estacionamiento gratis.\n'
    '- *How much is parking per hour?* (“¿cuánto cuesta por hora?”).\n'
    '- *Parking meter*: el parquímetro de la calle.\n\n'
    'Los carteles suelen decir también los horarios, como *2 hour parking, 8 a.m. to 6 p.m.*: hasta dos horas, de 8 a 18.'),
  TY('Escribí en inglés la pregunta “¿puedo estacionar acá?”.', ['Can I park here?', 'Can I park my car here?'],
     'Se pregunta *Can I park here?*. *Park* es estacionar.',
     'Empezá con *Can I*.', 'Estacionar'),
  CH('Ves un cartel que dice *No parking*. ¿Qué significa?', ['Prohibido estacionar', 'Estacionamiento gratis', 'No hay lugar', 'Estacionamiento pago'], 0,
     '*No parking* prohíbe estacionar. Si no hubiera lugar, diría *Full*.',
     '*No* adelante prohíbe.', 'Estacionar'),

  C('Las señales',
    'Las señales de tránsito que más vas a ver:\n\n'
    '- *Stop*: pare.\n'
    '- *Yield* en Estados Unidos, *Give way* en el Reino Unido: ceda el paso.\n'
    '- *One way*: mano única.\n'
    '- *Road closed*: camino cerrado. *Detour*: desvío.\n'
    '- *Exit*: salida de la autopista.\n'
    '- *Speed limit 55*: la velocidad máxima, en millas por hora. 55 millas son unos 88 kilómetros.\n\n'
    '> **Ojo:** en el Reino Unido, Irlanda y Australia se maneja por la izquierda.'),
  MA('Uní cada señal con su significado.',
     [['Yield', 'Ceda el paso'], ['One way', 'Mano única'], ['Detour', 'Desvío'], ['Road closed', 'Camino cerrado']],
     '*Yield* es ceda el paso, *one way* es mano única, *detour* es desvío y *road closed*, camino cerrado.',
     '*Closed* es “cerrado”.', 'Señales'),
  TF('En el Reino Unido se maneja por la izquierda.', True,
     'En el Reino Unido, Irlanda y Australia se maneja por la izquierda. En Estados Unidos, por la derecha, como acá.',
     'Es distinto que en Argentina.', 'Señales'),
  ],
  [
  LI('Escuchá la pregunta y elegí qué quiere saber.', 'Is insurance included in the price?',
     ['Si el seguro está incluido en el precio', 'Cuánto cuesta el seguro', 'Si el auto es automático'], 0,
     '*Insurance* es el seguro e *included in the price*, incluido en el precio.',
     '*Included* se parece a una palabra en castellano.', 'Alquilar'),
  TY('Escribí en inglés “quisiera alquilar un auto”.', ["I'd like to rent a car.", 'I would like to rent a car.', "I'd like to hire a car."],
     "Se dice *I'd like to rent a car*. En el Reino Unido también se usa *hire*.",
     "Empezá con *I'd like to*.", 'Alquilar'),
  FI('Completá: pedís que te llenen el tanque.', ['up'], ['on', 'in'],
     '*Fill it up* es “llenalo”: con *up* se dice que se llena del todo.',
     'Es la misma palabra que “arriba”.', 'Estación de servicio',
     text='Fill it ___, please.'),
  CH('Estás en Londres y buscás nafta. ¿Qué palabra buscás?', ['Petrol', 'Oil', 'Pump'], 0,
     'En el Reino Unido la nafta es *petrol*. *Oil* es aceite y *pump*, el surtidor.',
     'En Estados Unidos se dice *gas*, pero en Londres no.', 'Estación de servicio'),
  DI('Completá el diálogo en la calle.',
     [('Vos', 'Excuse me. Can I park here?'), ('Señor', '___'), ('Vos', 'OK. Where is the parking lot?')],
     ["No, sorry. It's a no parking zone.", "Yes, it's on time.", 'Fill it up, please.'], 0,
     'Después preguntás dónde está el estacionamiento, así que te dijeron que ahí no se puede: *no parking zone*.',
     '¿Por qué después buscás un estacionamiento?', 'Estacionar'),
  LI('Escuchá el cartel y elegí qué dice.', 'Parking is free after six p.m.',
     ['Es gratis después de las 18', 'Cuesta seis dólares', 'Cierra a las 18'], 0,
     '*Free* es gratis y *after six p.m.*, después de las 6 de la tarde, o sea las 18.',
     '*After* es “después de”.', 'Estacionar'),
  CH('Ves *Speed limit 55* en una ruta de Estados Unidos. ¿Qué indica?',
     ['Que la velocidad máxima es 55 millas por hora', 'Que faltan 55 kilómetros', 'Que la salida es la 55', 'Que la velocidad mínima es 55 kilómetros por hora'], 0,
     '*Speed limit* es la velocidad máxima, y en Estados Unidos va en millas por hora: 55 son unos 88 kilómetros por hora.',
     '*Limit* es “límite”.', 'Señales'),
  OR('Ordená las palabras para decir “doblá a la izquierda en la señal de pare”.', ['Turn', 'left', 'at the', 'stop sign.'],
     '*Turn left* es doblar a la izquierda, y *at the stop sign*, en la señal de pare.',
     'Empezá por *Turn*.', 'Señales'),
  ])

LESSONS = [L4, L5, L6]
