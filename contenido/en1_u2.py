"""Inglés para viajar, Principiante. Unidad 2: En el aeropuerto."""
from autor import *

UNIT = 'En el aeropuerto'

L4 = L('en1-04', 'Números y horarios',
  'Entendés y decís números, la hora y los horarios de un vuelo, para no perderte el embarque.',
  ['Los números del 0 al 20', 'Las decenas hasta el 100', 'Preguntar y decir la hora', 'Horarios de vuelos y puertas'],
  [
  C('Del cero al veinte',
    'Los números que más vas a escuchar en un viaje:\n\n'
    '*one, two, three, four, five, six, seven, eight, nine, ten*.\n\n'
    'Del 11 al 20: *eleven, twelve, thirteen, fourteen, fifteen, sixteen, seventeen, eighteen, nineteen* y *twenty*.\n\n'
    'El cero es *zero*, aunque en números de vuelo, de teléfono o de habitación muchas veces se dice *oh*, como la letra O.\n\n'
    '> **Ojo:** del 13 al 19 terminan en *teen* y la voz carga la fuerza en esa última parte.'),
  MA('Uní cada número con cómo se escribe en inglés.',
     [['3', 'three'], ['8', 'eight'], ['12', 'twelve'], ['15', 'fifteen'], ['20', 'twenty']],
     'Del 13 al 19 terminan en *teen*, como *fifteen*. El 11 y el 12, *eleven* y *twelve*, tienen nombre propio.',
     'Empezá por los números del 1 al 10.', 'Números'),
  LI('Escuchá el número de tu habitación y elegí cuál es.', 'Your room is fourteen.', ['14', '40', '4'], 0,
     'Dice *fourteen*, 14: termina en *teen* y la fuerza va al final. *Forty*, 40, carga la fuerza al principio.',
     '¿Escuchás *teen* al final?', 'Números'),

  C('Las decenas',
    'Las decenas terminan en *ty*: *twenty* (20), *thirty* (30), *forty* (40), *fifty* (50), *sixty* (60), *seventy* (70), *eighty* (80), *ninety* (90). El 100 es *one hundred*.\n\n'
    'Para los números del medio se junta la decena con la unidad, con un guion: *twenty-one* (21), *thirty-five* (35), *ninety-nine* (99).\n\n'
    '> **Ojo:** *fourteen* (14) y *forty* (40) suenan parecido. En *forty* la fuerza va al principio, y se escribe sin *u*.'),
  CH('¿Qué número es *forty-five*?', ['45', '54', '405', '15'], 0,
     '*Forty* es 40 y *five* es 5: *forty-five* es 45. La decena va primero, como en castellano.',
     '*Forty* es la decena.', 'Números'),
  FI('Completá cómo se dice 37 en inglés.', ['thirty', 'seven'], ['thirteen', 'seventy'],
     'Primero va la decena, *thirty* (30), y después la unidad, *seven* (7): *thirty-seven*.',
     'Primero la decena y después la unidad.', 'Números',
     text='___-___'),

  C('¿Qué hora es?',
    'Para preguntar la hora: *What time is it?* (“¿qué hora es?”). La forma más fácil de decirla es leer los números como en un reloj digital:\n\n'
    '- *It\'s seven* (7:00). También se dice *seven o\'clock*.\n'
    '- *It\'s seven fifteen* (7:15).\n'
    '- *It\'s seven thirty* (7:30).\n'
    '- *It\'s seven forty-five* (7:45).\n\n'
    'Para aclarar si es de mañana o de tarde se agrega *a.m.* (antes del mediodía) o *p.m.* (después): *8 p.m.* son las 20.'),
  CH('En la pantalla dice que tu vuelo sale a las 6:30 p.m. ¿A qué hora sale?',
     ['A las 18:30.', 'A las 6:30 de la mañana.', 'A las 16:30.', 'A las 6:13.'], 0,
     '*p.m.* indica que es después del mediodía: las 6:30 p.m. son las 18:30.',
     '¿*p.m.* es antes o después del mediodía?', 'La hora'),
  OR('Ordená las palabras para preguntar la hora.',
     ['What', 'time', 'is', 'it?'],
     '*What time is it?* es “¿qué hora es?”: literalmente, “¿qué hora es eso?”.',
     'Empieza con *What time*.', 'La hora'),

  C('Vuelos y puertas',
    'En el aeropuerto, los números de vuelo y de puerta suelen decirse de a dos cifras: el vuelo 1302 es *thirteen oh two*, y la puerta 21 es *gate twenty-one*.\n\n'
    'Frases que vas a ver y escuchar:\n\n'
    '- *Your flight leaves at ten thirty* (“tu vuelo sale a las diez y media”).\n'
    '- *Boarding starts at ten* (“el embarque empieza a las diez”).\n'
    '- *The flight is delayed* (“el vuelo está demorado”).\n'
    '- *The flight is cancelled* (“el vuelo está cancelado”).'),
  DI('Completá el diálogo en la puerta de embarque.',
     [('Empleada', 'Sorry, the flight is delayed.'), ('Vos', '___'), ('Empleada', 'Boarding starts at eleven thirty.')],
     ['What time is boarding?', 'Thank you very much.', 'Good morning.'], 0,
     'La empleada contesta con una hora, así que le preguntaste a qué hora es el embarque. *Delayed* es “demorado”: el vuelo sale más tarde.',
     'La respuesta de la empleada es una hora.', 'Vuelos'),
  FI('Completá: tu vuelo sale a las diez y media.', ['thirty'], ['thirteen', 'half'],
     'Las 10:30 se dicen *ten thirty*. Con *thirteen* serían las 10:13.',
     'Media hora son 30 minutos.', 'Vuelos',
     text='Your flight leaves at ten ___.'),
  ],
  [
  TY('Escribí con letras, en inglés, el número 18.', ['eighteen'],
     'Del 13 al 19 los números terminan en *teen*: 18 es *eighteen*, con una sola *t* en el medio.',
     'Empieza como *eight*.', 'Números'),
  TF('*Fifteen* y *fifty* son el mismo número.', False,
     '*Fifteen* es 15 y *fifty* es 50. La terminación *teen* marca los números del 13 al 19, y *ty* las decenas.',
     'Fijate en cómo termina cada palabra.', 'Números'),
  CH('¿Cómo se dice 90 en inglés?', ['Ninety', 'Nineteen', 'Nine', 'Nine hundred'], 0,
     'Las decenas terminan en *ty*: 90 es *ninety*. *Nineteen* es 19.',
     'Las decenas terminan en *ty*.', 'Números'),
  LI('Escuchá el número de la puerta y elegí cuál es.', 'Gate thirty.', ['30', '13', '33'], 0,
     'Dice *thirty*, 30: las decenas terminan en *ty* y llevan la fuerza al principio. 13 sería *thirteen*.',
     '¿Termina en *ty* o en *teen*?', 'Números'),
  MA('Uní cada hora con cómo se dice.',
     [['7:15', 'Seven fifteen'], ['7:30', 'Seven thirty'], ['7:45', 'Seven forty-five'], ['7:00', "Seven o'clock"]],
     'La hora se lee como en el reloj: primero la hora y después los minutos. A la hora en punto se le agrega *o\'clock*.',
     'Leé los minutos de cada hora.', 'La hora'),
  OR('Ordená las palabras para decir que son las 20:30.',
     ["It's", 'eight', 'thirty', 'p.m.'],
     'Primero la hora, *eight*, después los minutos, *thirty*, y al final *p.m.*, porque es después del mediodía.',
     'Las 20 son las 8 de la noche.', 'La hora'),
  CH('Te dicen *Boarding starts at nine*. ¿Qué significa?',
     ['El embarque empieza a las nueve.', 'El vuelo llega a las nueve.', 'La puerta es la nueve.', 'El vuelo sale en nueve minutos.'], 0,
     '*Boarding* es el embarque y *starts* es “empieza”: el embarque empieza a las nueve.',
     '*Boarding* viene de *board*, “subir al avión”.', 'Vuelos'),
  CH('En la pantalla dice *cancelled* al lado de tu vuelo. ¿Qué pasa?',
     ['El vuelo no va a salir.', 'El vuelo sale más tarde.', 'El vuelo está embarcando.', 'El vuelo cambió de puerta.'], 0,
     '*Cancelled* es “cancelado”: ese vuelo no sale. Si saliera más tarde, diría *delayed*.',
     'Se parece mucho a la palabra en castellano.', 'Vuelos'),
  ])


L5 = L('en1-05', 'Check-in y migraciones',
  'Hacés el check-in, despachás el equipaje y respondés las preguntas típicas del control migratorio.',
  ['El pasaporte y la tarjeta de embarque', 'Equipaje de mano y despachado', 'Las preguntas de migraciones', 'Cuánto tiempo te quedás'],
  [
  C('En el mostrador',
    'En el mostrador del *check-in* te van a pedir el pasaporte: *Can I see your passport, please?* (“¿me muestra su pasaporte, por favor?”).\n\n'
    'Después te dan la *boarding pass*, la tarjeta de embarque, que dice tu asiento (*seat*), la puerta (*gate*) y la hora de embarque (*boarding time*).\n\n'
    'Si querés elegir dónde sentarte, pedí *Can I have a window seat?* (ventanilla) o *Can I have an aisle seat?* (pasillo).'),
  CH('¿Qué es la *boarding pass*?',
     ['La tarjeta de embarque.', 'El pasaporte.', 'La valija.', 'La puerta de embarque.'], 0,
     'La *boarding pass* es la tarjeta de embarque: la necesitás para subir al avión y dice tu asiento y tu puerta.',
     '*Boarding* es el embarque.', 'Check-in'),
  FI('Completá para pedir un asiento junto a la ventanilla.', ['window'], ['aisle', 'door'],
     '*Window* es “ventana”, y en el avión, “ventanilla”. *An aisle seat* sería el pasillo, y fijate que lleva *an*, no *a*.',
     'Es la palabra que significa “ventana”.', 'Check-in',
     text='Can I have a ___ seat?'),

  C('El equipaje',
    'El equipaje es *luggage* o *baggage*. La valija que despachás es *checked luggage* o *checked bag*; la que llevás con vos en la cabina es *carry-on* o *hand luggage*.\n\n'
    'En el mostrador te pueden preguntar *Do you have any bags to check?* (“¿tiene valijas para despachar?”).\n\n'
    'Para responder alcanza con *Yes, one bag* (“sí, una valija”) o *No, just a carry-on* (“no, solo equipaje de mano”).'),
  MA('Uní cada palabra del aeropuerto con su significado.',
     [['Luggage', 'Equipaje'], ['Carry-on', 'Equipaje de mano'], ['Gate', 'Puerta de embarque'], ['Passport', 'Pasaporte'], ['Boarding pass', 'Tarjeta de embarque']],
     'Son las palabras que vas a ver en todos los carteles del aeropuerto.',
     'Empezá por las que se parecen al castellano.', 'Check-in'),
  TF('La valija que llevás con vos en la cabina del avión es la *checked luggage*.', False,
     'La *checked luggage* es la que despachás en el mostrador. La que va con vos en la cabina es la *carry-on*.',
     '*Check*, en el aeropuerto, es despachar.', 'Equipaje'),

  C('El control migratorio',
    'Al llegar a otro país pasás por migraciones (*immigration*). Las preguntas más comunes son:\n\n'
    '- *What\'s the purpose of your visit?* (“¿cuál es el motivo de su visita?”). Respondés *Tourism* (turismo) o *Business* (trabajo).\n'
    '- *Where are you staying?* (“¿dónde se va a alojar?”). Respondés *At a hotel* o *At a friend\'s house*.\n\n'
    'Respondé corto y claro. Si no entendés, pedí que te repitan: *Sorry, can you repeat that?*'),
  DI('Completá el diálogo en migraciones.',
     [('Oficial', "Good morning. What's the purpose of your visit?"), ('Vos', '___'), ('Oficial', 'Where are you staying?'), ('Vos', 'At a hotel.')],
     ['Tourism.', 'Two weeks.', "I'm from Argentina."], 0,
     'Te preguntan el motivo del viaje: si es de vacaciones, *Tourism*. *Two weeks* respondería cuánto tiempo te quedás.',
     '*Purpose* es “motivo”.', 'Migraciones'),
  OR('Ordená las palabras para decir que te alojás en un hotel.',
     ["I'm", 'staying', 'at', 'a', 'hotel.'],
     '*I\'m staying at a hotel* es “me alojo en un hotel”. Con un lugar como un hotel se usa *at*.',
     'Empezá con *I\'m staying*.', 'Migraciones'),

  C('¿Cuánto tiempo te quedás?',
    'Otra pregunta segura en migraciones es *How long are you staying?* (“¿cuánto tiempo se va a quedar?”). Se responde con la cantidad de días o de semanas:\n\n'
    '- *Ten days* (diez días).\n'
    '- *Two weeks* (dos semanas).\n'
    '- *One month* (un mes).\n\n'
    'También podés responder con una frase completa: *I\'m staying for two weeks* (“me quedo dos semanas”). La duración va con *for*.'),
  FI('Completá para decir que te quedás diez días.', ['for'], ['in', 'at'],
     'La duración va con *for*: *for ten days*. *In ten days* significaría “dentro de diez días”, que es otra cosa.',
     'Es la palabra que viste en la tarjeta para la duración.', 'Cuánto tiempo',
     text="I'm staying ___ ten days."),
  LI('Escuchá la respuesta y elegí qué significa.', "I'm staying for two weeks.",
     ['Me quedo dos semanas.', 'Me voy en dos semanas.', 'Llegué hace dos semanas.'], 0,
     "*I'm staying for two weeks* es “me quedo dos semanas”: la duración va con *for*.",
     '*Staying* viene de *stay*, “quedarse”.', 'Cuánto tiempo'),
  ],
  [
  CH('En el mostrador te dicen *Can I see your passport, please?* ¿Qué te piden?',
     ['Que muestres el pasaporte.', 'Que despaches la valija.', 'Que elijas un asiento.', 'Que vayas a la puerta.'], 0,
     '*Can I see* es “¿puedo ver?”: te piden que muestres el pasaporte.',
     '*Passport* se parece mucho a la palabra en castellano.', 'Check-in'),
  OR('Ordená las palabras para pedir un asiento del lado del pasillo.',
     ['Can', 'I', 'have', 'an', 'aisle', 'seat?'],
     '*Can I have...?* es la forma amable de pedir algo. *Aisle* empieza con vocal, por eso va *an*.',
     'Empezá con *Can I have*.', 'Check-in'),
  FI('Completá la pregunta del mostrador sobre el equipaje.', ['check'], ['checking', 'checks'],
     'Después de *to* va el verbo tal cual: *bags to check*, “valijas para despachar”.',
     'Después de *to* va el verbo sin cambios.', 'Equipaje',
     text='Do you have any bags to ___?'),
  CH('¿Qué quiere decir *carry-on* en castellano?',
     ['Equipaje de mano.', 'Equipaje despachado.', 'Tarjeta de embarque.', 'Cinta de equipaje.'], 0,
     'El *carry-on* es el equipaje de mano, el que llevás con vos en la cabina.',
     '*Carry* es “llevar”.', 'Equipaje'),
  LI('Escuchá la pregunta del oficial y elegí qué significa.', 'Where are you staying?',
     ['¿Dónde se va a alojar?', '¿De dónde es?', '¿Cuánto tiempo se queda?'], 0,
     '*Where are you staying?* pregunta dónde te alojás. Se responde, por ejemplo, *At a hotel*.',
     '*Where* pregunta por un lugar.', 'Migraciones'),
  MA('Uní cada pregunta de migraciones con una respuesta.',
     [["What's the purpose of your visit?", 'Tourism.'], ['Where are you staying?', 'At a hotel.'], ['How long are you staying?', 'Two weeks.'], ['Where are you from?', "I'm from Argentina."]],
     'Cada pregunta pide algo distinto: el motivo, el lugar donde te alojás, la duración del viaje y tu país.',
     'Fijate en la primera palabra de cada pregunta.', 'Migraciones'),
  TY('En migraciones te preguntan cuánto tiempo te quedás. Escribí en inglés que te quedás tres semanas.',
     ['Three weeks.', 'For three weeks.', "I'm staying for three weeks.", 'I am staying three weeks.'],
     "Alcanza con *Three weeks*. Con la frase completa es *I'm staying for three weeks*: la duración va con *for*.",
     'Semanas se dice *weeks*.', 'Cuánto tiempo'),
  FI('Completá la respuesta: te quedás un mes.', ['month'], ['months', 'mouth'],
     'Con *one* va *month*, sin *s*. Ojo con *mouth*, que se escribe parecido y significa “boca”.',
     'Con *one* va una sola cosa.', 'Cuánto tiempo',
     text="I'm staying for one ___."),
  ])


L6 = L('en1-06', 'Dónde está',
  'Preguntás dónde está algo y entendés las respuestas: a la izquierda, a la derecha, al lado o enfrente.',
  ['Where is y where are', 'There is y there are', 'Izquierda, derecha y derecho', 'Al lado, enfrente, arriba y abajo'],
  [
  C('*Where is* y *where are*',
    'Para preguntar dónde está algo: *Where is the restroom?* (“¿dónde está el baño?”). En una conversación suele decirse *Where\'s*.\n\n'
    'Si buscás varias cosas, se usa *are*: *Where are the taxis?* (“¿dónde están los taxis?”).\n\n'
    'En Estados Unidos, el baño de un lugar público es *restroom*; en el Reino Unido, *toilet*. Con *Excuse me* al principio, la pregunta suena más amable.'),
  FI('Completá: buscás los ascensores, que son varios.', ['are'], ['is', 'am'],
     'Para varias cosas va *are*: *Where are the elevators?* En el Reino Unido el ascensor es *lift*.',
     '*Elevators* termina en *s*: son varios.', 'Dónde está',
     text='Where ___ the elevators?'),
  CH('¿Cómo preguntás dónde está el baño en un aeropuerto de Estados Unidos?',
     ['Where is the restroom?', 'Where are the restroom?', 'Where the restroom is?', 'Is where the restroom?'], 0,
     'Es una sola cosa, así que va *is*, y en la pregunta *Where* va primero, antes del verbo.',
     'Una sola cosa va con *is*.', 'Dónde está'),

  C('*There is* y *there are*',
    'Para decir que hay algo se usa *there is* si es una cosa y *there are* si son varias:\n\n'
    '- *There is a pharmacy near here* (“hay una farmacia cerca”).\n'
    '- *There are two cafés on this floor* (“hay dos cafeterías en este piso”).\n\n'
    'Para preguntar si hay algo, se da vuelta el orden: *Is there an ATM near here?* (“¿hay un cajero automático cerca?”).'),
  TF('*There are* se usa cuando hay varias cosas.', True,
     '*There are* es para varias cosas, como *There are two cafés*. Para una sola se usa *there is*.',
     'Pensá en *is* y *are*.', 'Hay'),
  FI('Completá para preguntar si hay un cajero automático cerca.', ['Is'], ['Are', 'Has'],
     'Es una sola cosa, *an ATM*, así que va *is*. En la pregunta, *Is* pasa adelante, antes de *there*.',
     'Un cajero es una sola cosa.', 'Hay',
     text='___ there an ATM near here?'),

  C('Izquierda, derecha y derecho',
    'Las respuestas que vas a escuchar:\n\n'
    '- *On the left* (“a la izquierda”).\n'
    '- *On the right* (“a la derecha”).\n'
    '- *Straight ahead* (“derecho”, “todo recto”).\n\n'
    'Por ejemplo: *The restroom is on the left* (“el baño está a la izquierda”).\n\n'
    '> **Ojo:** *right* también significa “correcto”, así que *That\'s right* es “así es”, no “a la derecha”.'),
  MA('Uní cada indicación con su significado.',
     [['On the left', 'A la izquierda'], ['On the right', 'A la derecha'], ['Straight ahead', 'Derecho'], ["That's right", 'Así es']],
     '*Left* es izquierda, *right* es derecha y *straight ahead* es derecho. *That\'s right* no indica un lugar: significa “así es”.',
     '*Right* tiene dos significados.', 'Izquierda y derecha'),
  LI('Escuchá dónde está el baño y elegí la respuesta.', 'The restroom is on the left.', ['A la izquierda', 'A la derecha', 'Derecho'], 0,
     '*On the left* es “a la izquierda”. A la derecha sería *on the right*, y derecho, *straight ahead*.',
     '¿Escuchás *left* o *right*?', 'Izquierda y derecha'),

  C('Al lado, enfrente, arriba y abajo',
    'Para ubicar algo en relación con otra cosa:\n\n'
    '- *Next to* (“al lado de”): *The café is next to the bank*.\n'
    '- *Across from* (“enfrente de”, del otro lado): *The bank is across from the hotel*. En el Reino Unido se dice *opposite*.\n'
    '- *Upstairs* (“arriba”, en el piso de arriba) y *downstairs* (“abajo”).\n\n'
    'Una respuesta típica: *It\'s upstairs, next to gate five* (“está arriba, al lado de la puerta cinco”).'),
  OR('Ordená las palabras para decir “el café está al lado del banco”.',
     ['The', 'café', 'is', 'next', 'to', 'the', 'bank.'],
     '*Next to* es “al lado de”, y va entre las dos cosas: *The café is next to the bank*.',
     '*Next* y *to* van juntos.', 'Ubicar algo'),
  DI('Completá el diálogo en el aeropuerto.',
     [('Vos', 'Excuse me. Where is the café?'), ('Empleado', '___'), ('Vos', 'Upstairs? OK, thank you.')],
     ["It's upstairs, next to gate five.", "It's downstairs, on the left.", 'There are two cafés.'], 0,
     'Vos repetís *Upstairs?* para confirmar, así que te dijo que está arriba. *Downstairs* sería abajo.',
     '¿Qué palabra repetís después?', 'Ubicar algo'),
  ],
  [
  OR('Ordená las palabras para preguntar dónde están los taxis.',
     ['Where', 'are', 'the', 'taxis?'],
     'Son varios taxis, así que va *are*, no *is*.',
     'Empezá con *Where*.', 'Dónde está'),
  TY('Escribí en inglés la pregunta “¿dónde está el hotel?”.', ['Where is the hotel?', "Where's the hotel?"],
     "Para una sola cosa se pregunta con *Where is*: *Where is the hotel?* En una charla se dice *Where's*.",
     'Empezá con *Where is*.', 'Dónde está'),
  LI('Un turista te pregunta algo. Escuchá y elegí qué busca.', 'Is there a pharmacy near here?',
     ['Una farmacia cerca', 'Un banco cerca', 'El baño', 'Una parada de colectivo'], 0,
     '*Is there a pharmacy near here?* es “¿hay una farmacia cerca?”: para preguntar si hay algo, *is* va primero.',
     '*Pharmacy* se parece a una palabra en castellano.', 'Hay'),
  CH('¿Cuál de estas preguntas está bien armada?',
     ['Is there a bank near here?', 'Are there a bank near here?', 'Is there banks near here?', 'There a bank is near here?'], 0,
     'Un banco es una sola cosa, así que va *is there*, y en la pregunta *Is* va primero.',
     'Una sola cosa va con *is*.', 'Hay'),
  FI('Completá: el baño está a la izquierda.', ['left'], ['right', 'straight'],
     '*On the left* es “a la izquierda”. *On the right* sería a la derecha.',
     'Es lo contrario de *right*.', 'Izquierda y derecha',
     text='The restroom is on the ___.'),
  TF('*That\'s right* significa “está a la derecha”.', False,
     '*That\'s right* significa “así es” o “correcto”. Para decir “a la derecha” se usa *on the right*.',
     '*Right* también significa “correcto”.', 'Izquierda y derecha'),
  MA('Uní cada palabra de lugar con su significado.',
     [['Next to', 'Al lado de'], ['Upstairs', 'Arriba'], ['Downstairs', 'Abajo'], ['Across from', 'Enfrente de']],
     '*Up* es arriba y *down* es abajo; *next to* es al lado y *across from*, enfrente.',
     '*Up* es arriba y *down* es abajo.', 'Ubicar algo'),
  FI('Completá: el café está enfrente del hotel.', ['across from'], ['next to', 'upstairs'],
     '*Across from* es “enfrente de”. *Next to* sería al lado.',
     'Es la frase para “del otro lado”.', 'Ubicar algo',
     text='The café is ___ the hotel.'),
  ])

LESSONS = [L4, L5, L6]
