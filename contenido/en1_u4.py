"""Inglés para viajar, Principiante. Unidad 4: Moverse por la ciudad."""
from autor import *

UNIT = 'Moverse por la ciudad'

L10 = L('en1-10', 'Cómo llegar',
  'Preguntás cómo llegar a un lugar y seguís las indicaciones: doblar, seguir derecho, cruzar y contar cuadras.',
  ['How do I get to', 'Doblar y seguir derecho', 'Cuadras, esquinas y semáforos', 'Lejos o cerca'],
  [
  C('¿Cómo llego?',
    'Para preguntar cómo llegar a un lugar: *Excuse me, how do I get to the museum?* (“disculpe, ¿cómo llego al museo?”).\n\n'
    'También sirve *Where is the train station?* (“¿dónde está la estación de tren?”).\n\n'
    'Si tenés el mapa en el teléfono, podés mostrarlo y preguntar *Can you show me on the map?* (“¿me lo muestra en el mapa?”).'),
  OR('Ordená las palabras para preguntar cómo llegar a la playa.',
     ['How', 'do', 'I', 'get', 'to', 'the', 'beach?'],
     '*How do I get to...?* es “¿cómo llego a...?”. Después de *to* va el lugar: *the beach*, la playa.',
     'Empezá con *How do I*.', 'Cómo llegar'),
  CH('Querés que te marquen el camino en el mapa. ¿Qué pedís?',
     ['Can you show me on the map?', 'How much is the map?', 'Is it far?', 'Where are you from?'], 0,
     '*Show me* es “mostrame”: *Can you show me on the map?* es “¿me lo muestra en el mapa?”.',
     '*Show* es “mostrar”.', 'Cómo llegar'),

  C('Doblar y seguir derecho',
    'Las indicaciones más comunes:\n\n'
    '- *Turn left* (“doblá a la izquierda”) y *turn right* (“doblá a la derecha”).\n'
    '- *Go straight* o *go straight ahead* (“seguí derecho”).\n'
    '- *Cross the street* (“cruzá la calle”).\n\n'
    'Se pueden encadenar: *Go straight and turn left at the bank* (“seguí derecho y doblá a la izquierda en el banco”).'),
  MA('Uní cada indicación con lo que tenés que hacer.',
     [['Turn left', 'Doblar a la izquierda'], ['Turn right', 'Doblar a la derecha'], ['Go straight', 'Seguir derecho'], ['Cross the street', 'Cruzar la calle']],
     '*Turn* es doblar, *go straight* es seguir derecho y *cross* es cruzar.',
     'Empezá por *left* y *right*, que ya conocés.', 'Indicaciones'),
  FI('Completá: seguí derecho y doblá a la derecha.', ['straight', 'right'], ['left'],
     'Primero *go straight*, “seguí derecho”, y después *turn right*, “doblá a la derecha”.',
     'Seguir derecho es *go straight*.', 'Indicaciones',
     text='Go ___ and turn ___.'),

  C('Cuadras, esquinas y semáforos',
    'Para contar cuadras se usa *block*: *It\'s two blocks from here* (“está a dos cuadras de acá”). La esquina es *the corner*: *It\'s on the corner* (“está en la esquina”).\n\n'
    'El semáforo es *traffic light*, y se suele usar en plural: *Turn right at the traffic lights* (“doblá a la derecha en el semáforo”).\n\n'
    'Una indicación completa: *Walk three blocks and turn left at the corner* (“caminá tres cuadras y doblá a la izquierda en la esquina”).'),
  CH('Te dicen *It\'s two blocks from here*. ¿Qué significa?',
     ['Está a dos cuadras de acá.', 'Está a dos minutos de acá.', 'Está en la segunda esquina.', 'Hay dos edificios.'], 0,
     '*Block* es “cuadra”: está a dos cuadras.',
     '*Block* es “cuadra”.', 'Cuadras'),
  LI('Escuchá la indicación y elegí qué te dicen.', 'Walk three blocks and turn left at the corner.',
     ['Caminá tres cuadras y doblá a la izquierda en la esquina.', 'Caminá dos cuadras y doblá a la derecha en la esquina.', 'Doblá a la izquierda y caminá tres cuadras.'], 0,
     'Primero *walk three blocks*, caminar tres cuadras, y después *turn left at the corner*, doblar a la izquierda en la esquina. El orden importa.',
     'Escuchá el número de cuadras y hacia qué lado se dobla.', 'Cuadras'),

  C('¿Está lejos?',
    'Antes de salir caminando conviene preguntar *Is it far?* (“¿está lejos?”). Las respuestas típicas:\n\n'
    '- *It\'s near* o *It\'s close* (“está cerca”).\n'
    '- *It\'s far* (“está lejos”).\n'
    '- *It\'s a five-minute walk* (“está a cinco minutos caminando”).\n\n'
    'Si está lejos, preguntá *Should I take a taxi?* (“¿conviene tomar un taxi?”).'),
  FI('Completá: está a diez minutos caminando.', ['walk'], ['walking', 'minutes'],
     '*A ten-minute walk* es “diez minutos caminando”. *Minute* va en singular porque funciona como un adjetivo.',
     'Es la palabra que significa “caminata”.', 'Lejos o cerca',
     text="It's a ten-minute ___."),
  DI('Completá el diálogo en la calle.',
     [('Vos', 'Excuse me. How do I get to the museum?'), ('Señor', "Go straight and turn right. It's a twenty-minute walk."), ('Vos', '___')],
     ['Twenty minutes? Should I take a taxi?', 'On the left? OK, thanks.', 'Two blocks? OK, thanks.'], 0,
     'Te dijo que son veinte minutos caminando, así que tiene sentido preguntar si conviene un taxi. Las otras respuestas no coinciden con lo que dijo: doblar a la derecha y veinte minutos.',
     'Fijate cuánto tarda y hacia dónde hay que doblar.', 'Lejos o cerca'),
  ],
  [
  FI('Completá para preguntar cómo llegar al museo.', ['get'], ['take', 'arrive'],
     '*How do I get to...?* es la forma de preguntar cómo llegar. *Arrive* va con *at*, no con *to*.',
     'Es el verbo de *How do I ___ to*.', 'Cómo llegar',
     text='How do I ___ to the museum?'),
  LI('Escuchá la pregunta y elegí qué busca la persona.', 'Excuse me, where is the train station?',
     ['La estación de tren', 'El horario del tren', 'El precio del boleto'], 0,
     '*Where is the train station?* es “¿dónde está la estación de tren?”: busca un lugar.',
     '*Where* pregunta por un lugar.', 'Cómo llegar'),
  CH('¿Qué significa *Cross the street*?',
     ['Cruzá la calle.', 'Doblá en la esquina.', 'Seguí por esta calle.', 'Esperá en el semáforo.'], 0,
     '*Cross* es “cruzar” y *street* es “calle”.',
     '*Cross* se parece a “cruzar”.', 'Indicaciones'),
  CH('Te indican *Turn left at the corner*. ¿Qué hacés?',
     ['Doblo a la izquierda en la esquina.', 'Doblo a la derecha en la esquina.', 'Sigo derecho hasta la esquina.', 'Cruzo en la esquina.'], 0,
     '*Turn left* es doblar a la izquierda y *at the corner* es en la esquina.',
     '*Left* es izquierda.', 'Indicaciones'),
  OR('Ordená las palabras para decir que está a dos cuadras.',
     ["It's", 'two', 'blocks', 'from', 'here.'],
     '*It\'s two blocks from here* es “está a dos cuadras de acá”. *From here* es “de acá”.',
     'Empezá con *It\'s*.', 'Cuadras'),
  TY('Escribí en inglés “está en la esquina”.', ["It's on the corner.", 'It is on the corner.'],
     "La esquina es *the corner*, y “en la esquina” se dice *on the corner*: *It's on the corner*.",
     "Empezá con *It's on*.", 'Cuadras'),
  MA('Uní cada respuesta con su significado.',
     [["It's near.", 'Está cerca.'], ["It's far.", 'Está lejos.'], ["It's on the corner.", 'Está en la esquina.'], ["It's a five-minute walk.", 'Está a cinco minutos caminando.']],
     '*Near* es cerca, *far* es lejos y *corner* es esquina. *A five-minute walk* son cinco minutos caminando.',
     'Empezá por *near* y *far*.', 'Lejos o cerca'),
  FI('Completá para preguntar si conviene tomar un taxi.', ['take'], ['make', 'do'],
     'Para los medios de transporte se usa *take*: *take a taxi*, *take the bus*.',
     'Es el verbo que significa “tomar”.', 'Lejos o cerca',
     text='Should I ___ a taxi?'),
  ])


L11 = L('en1-11', 'Colectivo, subte y tren',
  'Usás el transporte público y los taxis: comprás el boleto, preguntás qué línea te sirve y dónde bajarte.',
  ['Los medios de transporte', 'Comprar un boleto de ida o de ida y vuelta', 'Qué colectivo va a cada lugar', 'Subir, bajar y llegar a una dirección'],
  [
  C('Los medios de transporte',
    'Los nombres que vas a necesitar:\n\n'
    '- *Bus* (colectivo) y *bus stop* (parada).\n'
    '- *Subway* (subte) en Estados Unidos; en Londres es *the Underground* o *the Tube*.\n'
    '- *Train* (tren) y *train station* (estación).\n'
    '- *Taxi* o *cab*.\n\n'
    'Para decir cómo vas a un lugar se usa *by*: *by bus*, *by train*, *by taxi*. A pie es *on foot*.'),
  MA('Uní cada medio de transporte con su nombre en castellano.',
     [['Bus', 'Colectivo'], ['Subway', 'Subte'], ['Train', 'Tren'], ['Bus stop', 'Parada de colectivo']],
     '*Bus* es el colectivo y *bus stop*, su parada. El subte de Estados Unidos es el *subway*.',
     'Empezá por *train*, que se parece al castellano.', 'Transporte'),
  LI('Escuchá la pregunta y elegí qué significa.', 'By bus or by train?',
     ['¿En colectivo o en tren?', '¿En taxi o a pie?', '¿Colectivo o subte?'], 0,
     'Con *by* se dice cómo vas: *by bus* es en colectivo y *by train*, en tren.',
     '*Bus* es colectivo.', 'Transporte'),

  C('Comprar un boleto',
    'El boleto o pasaje es *ticket*. Para comprarlo: *Can I have a ticket to Boston, please?* (“¿me da un boleto a Boston, por favor?”).\n\n'
    'Te van a preguntar si es de ida o de ida y vuelta:\n\n'
    '- *One-way* (solo ida). En el Reino Unido, *single*.\n'
    '- *Round-trip* (ida y vuelta). En el Reino Unido, *return*.\n\n'
    'Para saber el precio: *How much is a round-trip ticket?*'),
  CH('Querés un boleto de ida y vuelta en Estados Unidos. ¿Qué pedís?',
     ['A round-trip ticket, please.', 'A one-way ticket, please.', 'A single ticket, please.', 'Two tickets, please.'], 0,
     '*Round-trip* es ida y vuelta. *One-way* y *single* son solo de ida.',
     '*Round* es “vuelta”.', 'Boletos'),
  FI('Completá: pedís un boleto de solo ida a Chicago.', ['one-way'], ['round-trip', 'two-way'],
     '*One-way* es “solo ida”: un solo sentido. *Round-trip* es ida y vuelta.',
     '*One* es “uno”: un solo viaje.', 'Boletos',
     text='A ___ ticket to Chicago, please.'),

  C('¿Qué colectivo me lleva?',
    'Para saber qué línea tomar: *Which bus goes to the airport?* (“¿qué colectivo va al aeropuerto?”).\n\n'
    'Antes de subir podés confirmar: *Does this bus go downtown?* (“¿este colectivo va al centro?”). *Downtown* es el centro de la ciudad.\n\n'
    'Y para saber cada cuánto pasa: *How often does the bus come?* (“¿cada cuánto pasa el colectivo?”).'),
  OR('Ordená las palabras para preguntar qué colectivo va al aeropuerto.',
     ['Which', 'bus', 'goes', 'to', 'the', 'airport?'],
     '*Which bus goes to...?* es “¿qué colectivo va a...?”. *Which* es “cuál” o “qué”, cuando hay varias opciones.',
     'Empezá con *Which bus*.', 'Qué línea'),
  DI('Completá el diálogo en la parada.',
     [('Vos', 'Excuse me. Does this bus go downtown?'), ('Señora', '___'), ('Vos', 'OK. Thank you.')],
     ['No, take the number 12.', 'A round-trip ticket, please.', 'Can you tell me when to get off?'], 0,
     'Preguntaste si ese colectivo va al centro, *downtown*. La respuesta que tiene sentido dice que no y qué línea tomar.',
     'Ella tiene que responder si va al centro o no.', 'Qué línea'),

  C('Subir, bajar y llegar',
    'Al colectivo, al tren o al subte se sube con *get on* y se baja con *get off*.\n\n'
    'Para pedir que te avisen dónde bajar: *Can you tell me when to get off?* (“¿me avisa cuándo tengo que bajar?”). Para confirmar tu parada: *Is this my stop?*\n\n'
    'En un taxi alcanza con mostrar la dirección en el teléfono y decir *To this address, please* (“a esta dirección, por favor”).'),
  FI('Completá: subís al colectivo.', ['on'], ['off', 'up'],
     'Al colectivo se sube con *get on*. *Get off* es bajarse.',
     'Bajarse es *get off*. ¿Y subir?', 'Subir y bajar',
     text='I get ___ the bus.'),
  CH('En un taxi querés ir a la dirección que tenés en el teléfono. ¿Qué decís?',
     ['To this address, please.', 'Is this my stop?', 'Which bus goes downtown?', 'A round-trip ticket, please.'], 0,
     '*To this address, please* es “a esta dirección, por favor”. Mostrar la dirección escrita evita confusiones.',
     '*Address* es “dirección”.', 'Subir y bajar'),
  ],
  [
  TF('En inglés, ir en tren se dice *by train*.', True,
     'Los medios de transporte van con *by*: *by train*, *by bus*, *by taxi*. A pie es *on foot*.',
     'Revisá la primera tarjeta.', 'Transporte'),
  CH('¿Qué es un *cab*?', ['Un taxi.', 'Un colectivo.', 'Un tren.', 'Una parada.'], 0,
     '*Cab* es otra forma de decir *taxi*, muy usada en Estados Unidos.',
     'Es otra palabra para un auto con chofer.', 'Transporte'),
  FI('Completá: en Londres pedís un boleto de ida y vuelta.', ['return'], ['single', 'back'],
     'En el Reino Unido el boleto de ida y vuelta es *return*. En Estados Unidos se dice *round-trip*.',
     'Es la palabra británica para ida y vuelta.', 'Boletos',
     text='A ___ ticket, please.'),
  MA('Uní cada frase del transporte con su significado.',
     [['Get on', 'Subir'], ['Get off', 'Bajar'], ['One-way', 'Solo ida'], ['Round-trip', 'Ida y vuelta']],
     '*On* y *off* marcan subir y bajar. *One-way* y *round-trip* son los dos tipos de boleto.',
     'Empezá por *get on* y *get off*.', 'Boletos'),
  CH('Querés saber cada cuánto pasa el colectivo. ¿Qué preguntás?',
     ['How often does the bus come?', 'How much is the bus?', 'Which bus goes downtown?', 'Is this my stop?'], 0,
     '*How often* es “cada cuánto”: la pregunta completa es *How often does the bus come?*, “¿cada cuánto pasa el colectivo?”.',
     '*Often* tiene que ver con la frecuencia.', 'Qué línea'),
  LI('Escuchá la respuesta y elegí qué significa.', 'The bus comes every ten minutes.',
     ['Pasa cada diez minutos.', 'Llega en diez minutos.', 'Tarda diez minutos en llegar.'], 0,
     '*Every ten minutes* es “cada diez minutos”: es la respuesta a *How often does the bus come?*.',
     '*Every* es “cada”.', 'Qué línea'),
  OR('Ordená las palabras para pedir que te avisen dónde bajar.',
     ['Can', 'you', 'tell', 'me', 'when', 'to', 'get off?'],
     '*Can you tell me when to get off?* es “¿me avisa cuándo tengo que bajar?”.',
     'Empezá con *Can you tell me*.', 'Subir y bajar'),
  TY('Escribí en inglés la pregunta “¿esta es mi parada?”.', ['Is this my stop?'],
     'Para confirmar dónde bajar se pregunta *Is this my stop?*. La parada es *stop* o *bus stop*.',
     'Empezá con *Is this*.', 'Subir y bajar'),
  ])


L12 = L('en1-12', 'Problemas y emergencias',
  'Pedís ayuda si perdés algo, si te sentís mal o si tenés una emergencia, y sabés adónde ir.',
  ['Perdí el pasaporte', 'Me siento mal', 'Una emergencia', 'La farmacia y el seguro de viaje'],
  [
  C('Perdí algo',
    'Si perdés algo: *I lost my passport* (“perdí el pasaporte”). Lo mismo con *my wallet* (la billetera), *my phone* (el teléfono) o *my bag* (la valija o el bolso).\n\n'
    'Si te robaron algo: *Someone stole my wallet* (“me robaron la billetera”).\n\n'
    'Para hacer la denuncia: *Where is the police station?* (“¿dónde está la comisaría?”). Si perdiste el pasaporte, también tenés que ir al consulado argentino, *the Argentine consulate*.'),
  FI('Completá: perdiste el teléfono.', ['lost'], ['lose', 'loss'],
     '*Lost* es “perdí”: el pasado de *lose*. *Loss* es “pérdida”, un sustantivo.',
     'Ya pasó: va en pasado.', 'Perdí algo',
     text='I ___ my phone.'),
  MA('Uní cada palabra con su significado.',
     [['Wallet', 'Billetera'], ['Passport', 'Pasaporte'], ['Phone', 'Teléfono'], ['Police station', 'Comisaría']],
     'Son las palabras para avisar qué perdiste y para buscar dónde hacer la denuncia.',
     'Empezá por las que se parecen al castellano.', 'Perdí algo'),

  C('Me siento mal',
    'Para decir que no te sentís bien: *I don\'t feel well* (“no me siento bien”) o *I feel sick* (“me siento mal”).\n\n'
    'Para decir qué te duele se usa *hurts*: *My stomach hurts* (“me duele el estómago”), *My head hurts* (“me duele la cabeza”). También se dice *I have a headache* (“tengo dolor de cabeza”).\n\n'
    'Si necesitás un médico: *I need a doctor* (“necesito un médico”).'),
  CH('Te duele la cabeza. ¿Qué decís?',
     ['My head hurts.', 'My stomach hurts.', 'I need a taxi.', "I'm fine, thanks."], 0,
     '*Head* es “cabeza” y *hurts* es “duele”: *My head hurts* es “me duele la cabeza”.',
     '*Head* es “cabeza”.', 'Me siento mal'),
  OR('Ordená las palabras para decir que necesitás un médico.',
     ['I', 'need', 'a', 'doctor.'],
     '*I need a doctor* es “necesito un médico”. *Need* es “necesitar”.',
     'Empezá por “yo”.', 'Me siento mal'),

  C('Una emergencia',
    'En una emergencia:\n\n'
    '- *Help* (“ayuda”), en voz bien alta.\n'
    '- *Call an ambulance* (“llamen a una ambulancia”).\n'
    '- *Call the police* (“llamen a la policía”).\n'
    '- *It\'s an emergency* (“es una emergencia”).\n\n'
    'El número de emergencias en Estados Unidos y en Canadá es el 911 (*nine one one*); en el Reino Unido, el 999, y en la Unión Europea, el 112.'),
  LI('Escuchá y elegí qué te dicen.', "It's an emergency. Call nine one one.",
     ['Que es una emergencia y hay que llamar al 911', 'Que es una emergencia y hay que ir al hospital', 'Que no es una emergencia'], 0,
     '*Call nine one one* es “llamá al 911”, el número de emergencias en Estados Unidos y en Canadá.',
     '*Call* es “llamar”.', 'Emergencias'),
  FI('Completá para pedir que llamen a la policía.', ['police'], ['politics', 'polite'],
     '*Police* es “policía”. *Politics* es “política” y *polite* es “amable”: se parecen, pero no tienen nada que ver.',
     'Es la palabra que se parece a “policía”.', 'Emergencias',
     text='Call the ___.'),

  C('La farmacia y el seguro',
    'Para cosas chicas, como un dolor de cabeza o un resfrío, podés ir a la farmacia: *pharmacy*, o *drugstore* en Estados Unidos. En el Reino Unido también se dice *chemist\'s*.\n\n'
    '- *I need something for a headache* (“necesito algo para el dolor de cabeza”).\n'
    '- *Do I need a prescription?* (“¿necesito receta?”).\n\n'
    '> **Idea clave:** antes de viajar, contratá un seguro de viaje (*travel insurance*) y guardá su número en el teléfono. Si te pasa algo, avisá *I have travel insurance*.'),
  CH('En la farmacia te preguntan si tenés *a prescription*. ¿Qué te piden?',
     ['La receta del médico.', 'El pasaporte.', 'El seguro de viaje.', 'Una tarjeta de crédito.'], 0,
     '*Prescription* es la receta del médico, que hace falta para algunos remedios.',
     'Lo escribe un médico.', 'Farmacia'),
  DI('Completá el diálogo en la farmacia.',
     [('Farmacéutica', 'Hello. Can I help you?'), ('Vos', '___'), ('Farmacéutica', 'For a headache? Sure. Take this.')],
     ['I need something for a headache.', 'My stomach hurts.', 'I lost my passport.'], 0,
     'La farmacéutica repite *For a headache?*, así que le pediste algo para el dolor de cabeza.',
     '¿Qué repite ella?', 'Farmacia'),
  ],
  [
  LI('Escuchá y elegí qué te pasó.', 'Someone stole my wallet.',
     ['Me robaron la billetera.', 'Perdí la billetera.', 'Encontré una billetera.'], 0,
     '*Someone stole my wallet* es “me robaron la billetera”. Si la hubieras perdido, dirías *I lost my wallet*.',
     '*Stole* viene de *steal*, “robar”.', 'Perdí algo'),
  TF('Si perdés el pasaporte en el exterior, tenés que ir al consulado argentino.', True,
     'El consulado te puede dar un documento para volver al país. Antes, hacé la denuncia en la comisaría.',
     'Revisá la tarjeta sobre lo que perdiste.', 'Perdí algo'),
  FI('Completá: te duele el estómago.', ['hurts'], ['pain', 'sick'],
     'Para decir qué te duele se usa *hurts*: *My stomach hurts*. *Pain* es “dolor”, un sustantivo.',
     'Es la palabra que significa “duele”.', 'Me siento mal',
     text='My stomach ___.'),
  FI('Completá: tenés dolor de cabeza.', ['headache'], ['head', 'doctor'],
     '*Headache* es “dolor de cabeza”: junta *head*, cabeza, y *ache*, dolor.',
     'Es la palabra que junta cabeza y dolor.', 'Me siento mal',
     text='I have a ___.'),
  OR('Ordená las palabras para pedir que llamen a una ambulancia.',
     ['Please', 'call', 'an', 'ambulance.'],
     '*Please call an ambulance* es “por favor, llamen a una ambulancia”. *Ambulance* empieza con vocal, por eso va *an*.',
     'Empezá con *Please*.', 'Emergencias'),
  MA('Uní cada frase de emergencia con su significado.',
     [['Help', 'Ayuda'], ["It's an emergency.", 'Es una emergencia.'], ['Call the police.', 'Llamen a la policía.'], ['I need a doctor.', 'Necesito un médico.']],
     'Son las cuatro frases que conviene tener a mano para una emergencia.',
     'Empezá por las que se parecen al castellano.', 'Emergencias'),
  CH('¿Cómo se dice farmacia en el Reino Unido, además de *pharmacy*?',
     ["Chemist's", 'Drugstore', 'Doctor', 'Hospital'], 0,
     'En el Reino Unido se dice *pharmacy* o *chemist\'s*. *Drugstore* es de Estados Unidos.',
     'Revisá la tarjeta de la farmacia.', 'Farmacia'),
  TY('En la farmacia querés saber si necesitás receta. Escribí la pregunta en inglés.', ['Do I need a prescription?'],
     'La receta es *prescription*, así que la pregunta es *Do I need a prescription?*, “¿necesito receta?”.',
     'Empezá con *Do I need*.', 'Farmacia'),
  ])

LESSONS = [L10, L11, L12]
