"""Inglés para viajar, Experto. Unidad 1: Entender mejor.

Las frases en inglés van en cursiva en tarjetas, consignas, explicaciones y pistas (la app las lee con voz en inglés).
En opciones, pares, renglones y textos para completar van sin formato.
Las traducciones van entre comillas “así”.
"""
from autor import *

UNIT = 'Entender mejor'

L1 = L('en4-01', 'Británico y americano',
  'Reconocés las palabras, los pisos, la ortografía y la pronunciación que cambian entre el Reino Unido y Estados Unidos.',
  ['Palabras distintas', 'La planta baja', 'La ortografía', 'La pronunciación'],
  [
  C('Palabras distintas',
    'El inglés británico y el americano son el mismo idioma, pero algunas palabras cambian. Primero la británica y después la americana:\n\n'
    '- *Flat* y *apartment*: departamento.\n'
    '- *Lift* y *elevator*: ascensor.\n'
    '- *Queue* y *line*: fila.\n'
    '- *Underground* o *Tube* y *subway*: subte.\n'
    '- *Toilet* y *restroom*: baño.\n'
    '- *Mobile* y *cell phone*: celular.\n\n'
    '> **Ojo:** las papas fritas son *chips* en el Reino Unido y *fries* en Estados Unidos. Y allá, *chips* son las papas de paquete, que los británicos llaman *crisps*.'),
  MA('Uní cada palabra británica con la americana.',
     [['Flat', 'Apartment'], ['Lift', 'Elevator'], ['Queue', 'Line'], ['Mobile', 'Cell phone']],
     'Son pares que significan lo mismo: departamento, ascensor, fila y celular.',
     '*Lift* también es “levantar”.', 'Palabras'),
  LI('Escuchá y elegí qué pregunta.', 'Excuse me, where is the lift? My flat is on the fifth floor.',
     ['Por el ascensor, porque su departamento está en el quinto piso', 'Por la escalera, porque el ascensor no anda', 'Dónde se alquila un departamento'], 0,
     'Es inglés británico: *lift* es ascensor y *flat*, departamento.',
     '*Lift* es la palabra británica para *elevator*.', 'Palabras'),

  C('La planta baja',
    'En el Reino Unido, la planta baja es *the ground floor* y el primer piso es *the first floor*, como en Argentina.\n\n'
    'En Estados Unidos, en cambio, *the first floor* es la planta baja, y nuestro primer piso es *the second floor*. El subsuelo es *the basement* en los dos.\n\n'
    'Por eso, si en un hotel de Nueva York te dicen *Your room is on the third floor*, es nuestro segundo piso.\n\n'
    'En los ascensores, *G* es *ground*, y en Estados Unidos suele aparecer *L*, de *lobby*.'),
  CH('Estás en un hotel de Nueva York y te dicen *Breakfast is on the first floor*. ¿Dónde es?',
     ['En la planta baja', 'En el primer piso, como en Argentina', 'En el subsuelo', 'En el último piso'], 0,
     'En Estados Unidos, *the first floor* es la planta baja.',
     'Estás en Estados Unidos.', 'Pisos'),
  TY('Escribí en inglés británico “planta baja”.', ['ground floor', 'the ground floor'],
     'En el Reino Unido la planta baja es *the ground floor*. *Ground* es el suelo.',
     'En los ascensores aparece como *G*.', 'Pisos'),

  C('La ortografía',
    'Algunas palabras se escriben distinto. Primero la británica y después la americana:\n\n'
    '- *Colour* y *color*, *favourite* y *favorite*: en el Reino Unido llevan una *u* más.\n'
    '- *Centre* y *center*, *theatre* y *theater*.\n'
    '- *Travelled* y *traveled*, *cancelled* y *canceled*: en el Reino Unido se duplica la *l*.\n'
    '- *Organise* y *organize*: *s* o *z*.\n'
    '- *Cheque* y *check*: el cheque. En Estados Unidos, *check* también es la cuenta del restaurante.\n\n'
    'Las dos formas están bien: lo importante es no mezclarlas en un mismo texto.'),
  CL('Clasificá cada palabra: ¿se escribe así en el Reino Unido o en Estados Unidos?', ['Reino Unido', 'Estados Unidos'],
     [('Colour', 0), ('Centre', 0), ('Travelled', 0), ('Color', 1), ('Center', 1), ('Traveled', 1)],
     'Las británicas llevan una *u* más, terminan en *re* y duplican la *l*. Las americanas son más cortas.',
     'Las británicas son las más largas.', 'Ortografía'),
  FI('Completá a la británica: mi color favorito es el azul.', ['colour'], ['color', 'collar'],
     'Como *favourite* está escrito a la británica, *colour* también: no conviene mezclar las dos ortografías.',
     'Fijate cómo está escrito *favourite*.', 'Ortografía',
     text='My favourite ___ is blue.'),

  C('La pronunciación',
    'Las diferencias de pronunciación más notorias:\n\n'
    '- La *r* del final: en Estados Unidos suena, y en buena parte del Reino Unido casi no. *Car* suena “car” o “ca”.\n'
    '- La *t* entre vocales: en Estados Unidos suena casi como una *r* suave. *Water* suena “uárer” en Estados Unidos y “uóta” en el Reino Unido.\n'
    '- *Schedule* se dice “skédyul” en Estados Unidos y “shédiul” en el Reino Unido.\n\n'
    '> **Idea clave:** si no entendés por el acento, pedí que repitan más despacio. Les pasa a todos, también a los nativos.'),
  CH('En Estados Unidos, ¿cómo suena la *t* de *water*?', ['Casi como una r suave: “uárer”', 'Muy marcada: “uóter”', 'No suena: “uóa”'], 0,
     'En Estados Unidos la *t* entre vocales suena casi como una *r* suave.',
     'Pasa con la *t* entre dos vocales.', 'Pronunciación'),
  TF('En buena parte del Reino Unido, la *r* del final de *car* casi no suena.', True,
     'En buena parte del Reino Unido la *r* del final casi no se pronuncia: *car* suena “ca”. En Estados Unidos sí suena.',
     'Es una de las diferencias más notorias.', 'Pronunciación'),
  ],
  [
  CH('En Londres querés tomar el subte. ¿Qué buscás?', ['The Underground', 'The subway', 'The lift', 'The queue'], 0,
     'En Londres el subte es *the Underground* o *the Tube*. *Subway* es la palabra americana, y en el Reino Unido es un paso bajo nivel para peatones.',
     'Es la palabra británica.', 'Palabras'),
  TY('En Estados Unidos querés pedir papas fritas. Escribí la palabra en inglés americano.', ['fries', 'French fries'],
     'En Estados Unidos las papas fritas son *fries*. Si pedís *chips*, te dan papas de paquete.',
     'En el Reino Unido se dice *chips*.', 'Palabras'),
  LI('Escuchá y elegí dónde está cada cosa.', 'The gym is in the basement, and the pool is on the ground floor.',
     ['El gimnasio en el subsuelo y la pileta en la planta baja', 'El gimnasio en el primer piso y la pileta en el subsuelo', 'Los dos en el último piso'], 0,
     '*Basement* es el subsuelo, y *ground floor*, la planta baja.',
     '*Ground* es el suelo.', 'Pisos'),
  MA('Uní cada piso con su significado.',
     [['Ground floor', 'Planta baja en el Reino Unido'], ['First floor', 'Primer piso en el Reino Unido'], ['Basement', 'Subsuelo'], ['Lobby', 'Vestíbulo']],
     'En el Reino Unido los pisos se cuentan como en Argentina. En Estados Unidos, *first floor* es la planta baja.',
     '*Basement* está bajo tierra.', 'Pisos'),
  CH('¿Cuál de estas frases mezcla las dos ortografías?', ['My favourite color is blue.', 'My favourite colour is blue.', 'My favorite color is blue.'], 0,
     '*Favourite* es británica y *color*, americana. Las dos formas están bien, pero conviene no mezclarlas.',
     'Buscá una palabra de cada lado.', 'Ortografía'),
  TF('*Travelled* con dos *l* es la forma británica.', True,
     'En el Reino Unido se duplica la *l*: *travelled*. En Estados Unidos, *traveled*.',
     'Las británicas suelen ser más largas.', 'Ortografía'),
  CH('No entendés lo que te dice alguien por su acento. ¿Qué hacés?', ['Le pedís que lo repita más despacio', 'Hacés como que entendiste', 'Le pedís que hable en castellano'], 0,
     'Pedir que repitan más despacio es lo normal. Hacer como que entendiste puede traerte problemas.',
     'Les pasa también a los nativos.', 'Pronunciación'),
  DI('Completá la charla en la calle.',
     [('Vos', "I'm sorry, I didn't understand. Could you say it more slowly?"), ('Señor', '___'), ('Vos', 'Oh, the bus stop. Thank you.')],
     ['Of course. The bus stop is just around the corner.', 'Of course. The lift is on the left.', 'No, thanks.'], 0,
     'Después decís *Oh, the bus stop*: el señor te repitió más despacio dónde estaba la parada.',
     'Fijate qué repetís vos.', 'Pronunciación'),
  ])


L2 = L('en4-02', 'Frases rápidas',
  'Entendés el inglés hablado rápido: contracciones, formas como gonna y wanna, muletillas, y cómo pedir que repitan.',
  ['Contracciones', 'Gonna y wanna', 'Muletillas', 'Pedir que repitan'],
  [
  C('Contracciones',
    'Al hablar rápido, casi todo se contrae:\n\n'
    "- *I am* pasa a *I'm*, *you are* a *you're* e *it is* a *it's*.\n"
    "- *Do not* pasa a *don't*, *cannot* a *can't* y *will not* a *won't*.\n"
    "- *I would* e *I had* pasan a *I'd*, *I will* a *I'll* e *I have* a *I've*.\n"
    "- *Let us* pasa a *let's*.\n\n"
    "> **Ojo:** *won't* (“no voy a”) y *want* (“quiero”) suenan parecido, “uóunt” y “uánt”. Prestá atención al resto de la frase."),
  MA('Uní cada contracción con su forma larga.',
     [["Won't", 'Will not'], ["Can't", 'Cannot'], ["Let's", 'Let us'], ["You're", 'You are']],
     "*Won't* es la contracción de *will not*, aunque no se parezca. Las demás juntan las dos palabras.",
     "*Won't* es la rara.", 'Contracciones'),
  LI('Escuchá y elegí qué dice.', "I won't be late. I'll call you when I'm there.",
     ['Que no va a llegar tarde y te va a llamar cuando esté ahí', 'Que quiere llegar tarde y no va a llamar', 'Que ya llegó y te está llamando'], 0,
     "*I won't be late* es “no voy a llegar tarde”, y *I'll call you*, “te voy a llamar”.",
     "*Won't* es *will not*.", 'Contracciones'),

  C('*Gonna* y *wanna*',
    'En el inglés hablado vas a escuchar formas que casi no se escriben:\n\n'
    "- *Gonna* es *going to*: *I'm gonna call you* (“te voy a llamar”).\n"
    '- *Wanna* es *want to*: *Do you wanna come?* (“¿querés venir?”).\n'
    '- *Gotta* es *have got to*, “tener que”: *I gotta go* (“me tengo que ir”).\n'
    '- *Dunno* es *I don\'t know*: “no sé”.\n'
    '- *Lemme* es *let me*: *Lemme see* (“a ver”).\n\n'
    '> **Ojo:** conviene entenderlas, pero no escribirlas en un correo formal ni en un examen.'),
  CH('¿Qué quiere decir *I gotta go*?', ['Me tengo que ir', 'Me quiero ir', 'Me voy a ir mañana', 'Ya me fui'], 0,
     '*Gotta* es *have got to*, “tener que”: *I gotta go* es “me tengo que ir”.',
     '*Gotta* es “tener que”.', 'Gonna y wanna'),
  TY('Escribí la forma completa de *I wanna go*.', ['I want to go', 'I want to go.'],
     '*Wanna* es *want to*: *I want to go*, “quiero ir”.',
     '*Wanna* es *want* más otra palabra.', 'Gonna y wanna'),

  C('Muletillas',
    'Para ganar tiempo o suavizar lo que dicen, los hablantes usan muletillas:\n\n'
    '- *Well* (“bueno”), *you know* (“viste”) e *I mean* (“o sea”).\n'
    '- *Actually* (“en realidad”).\n'
    '- *Kind of* (“medio”, “más o menos”).\n'
    '- *Like* (“tipo”), en el habla informal.\n\n'
    'Por ejemplo: *Well, I mean, it was kind of expensive, you know?* (“bueno, o sea, fue medio caro, ¿viste?”).\n\n'
    '> **Ojo:** *actually* no es “actualmente”. Actualmente se dice *currently* o *nowadays*.'),
  CH('¿Qué quiere decir *Actually, I live in Salta*?', ['En realidad, vivo en Salta', 'Actualmente vivo en Salta, pero me mudo', 'Antes vivía en Salta'], 0,
     '*Actually* es “en realidad”: corrige o aclara algo. No es “actualmente”.',
     '*Actually* no es lo que parece.', 'Muletillas'),
  FI('Completá: fue medio caro, pero la comida estaba buenísima.', ['kind'], ['kinds', 'like'],
     '*Kind of* es “medio” o “más o menos”: *kind of expensive* es “medio caro”.',
     'Son dos palabras: la que falta y *of*.', 'Muletillas',
     text='It was ___ of expensive, but the food was great.'),

  C('Pedir que repitan',
    'Si no entendiste, cualquiera de estas frases sirve:\n\n'
    '- *Sorry?* o *Pardon?* (“¿perdón?”).\n'
    "- *Sorry, I didn't catch that* (“perdón, no te entendí”).\n"
    '- *Could you speak more slowly, please?* (“¿podés hablar más despacio?”).\n'
    '- *What does that mean?* (“¿qué quiere decir eso?”).\n'
    '- *Do you mean...?* (“¿querés decir...?”), para confirmar.\n\n'
    '> **Idea clave:** *What?* solo puede sonar brusco. *Sorry?* es igual de corto y mucho más amable.'),
  DI('Completá el diálogo en el bar.',
     [('Mozo', 'Wanna grab a table outside or inside?'), ('Vos', '___'), ('Mozo', 'No problem. Do you want a table outside or inside?')],
     ["Sorry, I didn't catch that.", 'Outside, please.', 'Yes, I did.'], 0,
     'El mozo te repite la pregunta más clara, así que le dijiste que no lo habías entendido.',
     '¿Por qué el mozo repite la pregunta?', 'Pedir que repitan'),
  OR('Ordená las palabras para pedir que hablen más despacio.', ['Could', 'you', 'speak', 'more slowly,', 'please?'],
     '*Could you speak more slowly, please?* es la forma amable de pedirlo.',
     'Empezá por *Could*.', 'Pedir que repitan'),
  ],
  [
  TY('Escribí en inglés “no voy a llegar tarde”.', ["I won't be late.", 'I will not be late.'],
     "Se dice *I won't be late*. *Won't* es la contracción de *will not*.",
     "Usá *won't*.", 'Contracciones'),
  CH("¿Qué es *I'd* en *I'd like a coffee*?", ['I would', 'I had', 'I did'], 0,
     "*I'd* puede ser *I would* o *I had*. Con *like* es *I would*: “quisiera un café”.",
     "Fijate qué viene después de *I'd*.", 'Contracciones'),
  LI('Escuchá y elegí qué te dice.', "I'm gonna grab a coffee. Do you wanna come?",
     ['Que va a tomar un café y te pregunta si querés ir', 'Que quiere que le compres un café', 'Que ya tomó café y se va'], 0,
     "*I'm gonna grab a coffee* es “voy a ir a tomar un café”, y *Do you wanna come?*, “¿querés venir?”.",
     '*Gonna* es *going to*.', 'Gonna y wanna'),
  MA('Uní cada forma del inglés hablado con su forma completa.',
     [['Gonna', 'Going to'], ['Wanna', 'Want to'], ['Gotta', 'Have got to'], ['Lemme', 'Let me']],
     'Son formas que se escuchan mucho al hablar, pero que casi no se escriben.',
     '*Lemme* es para pedir permiso.', 'Gonna y wanna'),
  TF('*Actually* quiere decir “actualmente”.', False,
     '*Actually* es “en realidad”. Actualmente se dice *currently* o *nowadays*.',
     'Es una palabra engañosa.', 'Muletillas'),
  LI('Escuchá y elegí qué opina.', 'Well, I mean, it was kind of expensive, you know?',
     ['Que fue medio caro', 'Que fue muy barato', 'Que no sabe cuánto costó'], 0,
     '*Kind of expensive* es “medio caro”. *Well*, *I mean* y *you know* son muletillas.',
     '*Kind of* es “medio”.', 'Muletillas'),
  TY('Escribí en inglés “perdón, no te entendí”.', ["Sorry, I didn't catch that.", "Sorry, I didn't understand.", "Sorry, I didn't get that.", "Sorry, I don't understand."],
     "Se dice *Sorry, I didn't catch that*. *Catch* es “agarrar”: no agarraste lo que te dijeron.",
     "Usá *I didn't catch that*.", 'Pedir que repitan'),
  CH('Alguien te dice algo muy rápido y no entendiste nada. ¿Qué es lo más amable?', ['Sorry?', 'What?', 'Speak English.', 'No.'], 0,
     '*Sorry?* es corto y amable. *What?* solo puede sonar brusco.',
     'Es la más amable de las cortas.', 'Pedir que repitan'),
  ])


L3 = L('en4-03', 'Phrasal verbs de viaje',
  'Usás los verbos con partícula más comunes en un viaje: check in, pick up, get on, run out of y otros.',
  ['Check in y check out', 'Pick up y drop off', 'Get on y get off', 'Run out of'],
  [
  C('*Check in* y *check out*',
    'Los *phrasal verbs* son verbos con una palabra chica que les cambia el sentido. Son muy usados en los viajes.\n\n'
    '- *Check in*: registrarte al llegar al hotel o al aeropuerto. *We checked in at noon* (“nos registramos al mediodía”).\n'
    '- *Check out*: dejar la habitación y pagar. *We have to check out by eleven* (“tenemos que dejar la habitación antes de las once”).\n'
    '- *Check out* también es “mirar algo con interés”: *Check out this view* (“mirá esta vista”).\n\n'
    'Como sustantivos se escriben con guion: *the check-in desk*, *check-out time*.'),
  CH('Te dicen *We have to check out by eleven*. ¿Qué tienen que hacer?',
     ['Dejar la habitación antes de las once', 'Registrarse a las once', 'Desayunar antes de las once', 'Salir a pasear a las once'], 0,
     '*Check out* es dejar la habitación y pagar, y *by eleven*, “antes de las once”.',
     '*Out* es salir.', 'Check in y out'),
  TY('Escribí en inglés “nos registramos al mediodía”.', ['We checked in at noon.', 'We checked in at midday.', 'We checked in at twelve.'],
     'Se dice *We checked in at noon*. *Noon* es el mediodía.',
     'Usá *checked in*.', 'Check in y out'),

  C('*Pick up* y *drop off*',
    "- *Pick up*: pasar a buscar a alguien o algo. *I'll pick you up at the airport* (“te paso a buscar por el aeropuerto”).\n"
    '- *Drop off*: dejar a alguien o algo en un lugar. *Can you drop me off at the station?* (“¿me dejás en la estación?”).\n\n'
    'Con los autos alquilados, *pick-up* es donde lo retirás y *drop-off*, donde lo devolvés.\n\n'
    '> **Ojo:** palabras como *me*, *you* o *it* van en el medio: *pick me up*, nunca *pick up me*.'),
  LI('Escuchá y elegí qué te dice.', "I'll pick you up at the airport at seven.",
     ['Que te va a pasar a buscar por el aeropuerto a las siete', 'Que te va a dejar en el aeropuerto a las siete', 'Que tu vuelo sale a las siete'], 0,
     "*I'll pick you up* es “te paso a buscar”. Dejarte sería *drop you off*.",
     '*Pick up* es “pasar a buscar”.', 'Pick up y drop off'),
  OR('Ordená las palabras para pedir que te dejen en la estación.', ['Can', 'you', 'drop me', 'off at', 'the station?'],
     '*Me* va en el medio: *drop me off*.',
     'Empezá por *Can*.', 'Pick up y drop off'),

  C('*Get on* y *get off*',
    '- *Get on* y *get off*: subir y bajar de un colectivo, un tren, un avión o un barco. *Get off at the next stop* (“bajate en la próxima parada”).\n'
    '- *Get in* y *get out of*: subir y bajar de un auto o un taxi. *Get in the car* (“subí al auto”).\n'
    "- *Get around*: moverse por un lugar. *It's easy to get around by bike* (“es fácil moverse en bici”).\n\n"
    '> **Idea clave:** si adentro podés estar parado, como en un colectivo, es *on*. Si entrás agachado, como en un auto, es *in*.'),
  CL('Clasificá cada transporte: ¿se usa *get on* o *get in*?', ['Get on', 'Get in'],
     [('Bus', 0), ('Train', 0), ('Plane', 0), ('Car', 1), ('Taxi', 1)],
     'Al colectivo, al tren y al avión se sube con *get on*. Al auto y al taxi, con *get in*.',
     '¿Adentro podés estar parado?', 'Get on y get off'),
  DI('Completá el diálogo en el colectivo.',
     [('Vos', 'Excuse me, does this bus go to the museum?'), ('Chofer', '___'), ('Vos', 'Great, thank you.')],
     ['Yes. Get off at the third stop.', 'Yes. Get in the car.', 'Yes. Check out by eleven.'], 0,
     'Preguntaste si el colectivo va al museo, y el chofer te dice dónde bajarte: *Get off at the third stop*.',
     '*Get off* es “bajarse”.', 'Get on y get off'),

  C('*Run out of*',
    '*Run out of* es quedarse sin algo:\n\n'
    '- *We ran out of gas* (“nos quedamos sin nafta”).\n'
    '- *My phone is running out of battery* (“me estoy quedando sin batería”).\n'
    "- *They've run out of tickets* (“se quedaron sin entradas”).\n\n"
    'Otros que vas a escuchar: *set off* (salir de viaje), *look around* (recorrer, mirar) y *come back* (volver).'),
  FI('Completá: me estoy quedando sin batería.', ['out'], ['off', 'up'],
     '*Run out of* es “quedarse sin”: *running out of battery*.',
     'Son tres palabras: *running*, la que falta y *of*.', 'Run out of',
     text='My phone is running ___ of battery.'),
  LI('Escuchá lo que te dicen en la boletería y elegí qué significa.', "Sorry, we've run out of tickets for today.",
     ['Que se quedaron sin entradas para hoy', 'Que las entradas son gratis hoy', 'Que la boletería abre hoy'], 0,
     "*We've run out of tickets* es “nos quedamos sin entradas”.",
     '*Run out of* es “quedarse sin”.', 'Run out of'),
  ],
  [
  MA('Uní cada expresión con *check* con su significado.',
     [['Check in', 'Registrarse al llegar'], ['Check out', 'Dejar la habitación'], ['Check-out time', 'Hora de salida'], ['Check-in desk', 'Mostrador de registro']],
     '*Check in* es al llegar y *check out*, al irte. Con guion son sustantivos: la hora de salida y el mostrador.',
     '*In* es al entrar y *out*, al salir.', 'Check in y out'),
  LI('Escuchá y elegí qué te dice.', 'Check out this view. It is amazing.',
     ['Que mires la vista porque es increíble', 'Que dejes la habitación', 'Que la vista no vale la pena'], 0,
     'Acá *check out* es “mirar con interés”: *Check out this view* es “mirá esta vista”.',
     '*View* es “vista”.', 'Check in y out'),
  CH('¿Cuál de estos pedidos con *pick up* está bien armado?', ['Can you pick me up at nine?', 'Can you pick up me at nine?', 'Can you me pick up at nine?'], 0,
     '*Me* va en el medio de *pick up*: *pick me up*.',
     '*Me* va entre las dos palabras.', 'Pick up y drop off'),
  DI('Completá el diálogo en la agencia de autos.',
     [('Vos', 'Where can I drop off the car?'), ('Empleado', '___'), ('Vos', 'Perfect. And do I need a full tank?')],
     ['At the airport. The drop-off area is next to parking lot B.', 'At the airport. Your flight is on time.', 'At the hotel. Check out by eleven.'], 0,
     'Preguntaste dónde devolver el auto, y el empleado te dice dónde está el *drop-off*.',
     '*Drop off* es “dejar”.', 'Pick up y drop off'),
  TY('Escribí en inglés “bajate en la próxima parada”.', ['Get off at the next stop.'],
     'Se dice *Get off at the next stop*. *Get off* es bajarse del colectivo o del tren.',
     'Usá *get off*.', 'Get on y get off'),
  CH('Llegó el taxi. ¿Qué te dice tu amigo?', ['Get in.', 'Get on.', 'Get off.', 'Check in.'], 0,
     'A un taxi o un auto se sube con *get in*. *Get on* es para el colectivo, el tren o el avión.',
     'En un taxi entrás agachado.', 'Get on y get off'),
  TF('*We ran out of gas* quiere decir que se quedaron sin nafta.', True,
     '*Ran out of* es el pasado de *run out of*, “quedarse sin”, y *gas* es nafta en Estados Unidos.',
     '*Gas* es “nafta”.', 'Run out of'),
  MA('Uní cada verbo de viaje con su significado.',
     [['Set off', 'Salir de viaje'], ['Look around', 'Recorrer'], ['Come back', 'Volver'], ['Run out of', 'Quedarse sin']],
     'Son *phrasal verbs* que vas a escuchar todo el tiempo en un viaje.',
     '*Back* es “de vuelta”.', 'Run out of'),
  ])

LESSONS = [L1, L2, L3]
