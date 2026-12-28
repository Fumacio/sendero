"""Inglés para viajar, Experto. Unidad 3: Conversaciones.

Las frases en inglés van en cursiva en tarjetas, consignas, explicaciones y pistas (la app las lee con voz en inglés).
En opciones, pares, renglones y textos para completar van sin formato.
Las traducciones van entre comillas “así”.
"""
from autor import *

UNIT = 'Conversaciones'

L7 = L('en4-07', 'Opinar',
  'Das tu opinión, estás de acuerdo o no con cortesía y explicás tus razones.',
  ['Dar tu opinión', 'Estar de acuerdo', 'No estar de acuerdo con cortesía', 'Dar razones'],
  [
  C('Dar tu opinión',
    'Para dar tu opinión:\n\n'
    '- *I think the museum is better* (“creo que el museo es mejor”).\n'
    '- *In my opinion* (“en mi opinión”), más formal.\n'
    '- *If you ask me* (“si me preguntás”), más informal.\n\n'
    'Para preguntar: *What do you think?* (“¿qué pensás?”) o *How do you feel about the plan?* (“¿qué te parece el plan?”).\n\n'
    "> **Ojo:** *I think so* es “creo que sí”, e *I don't think so*, “creo que no”."),
  MA('Uní cada frase para opinar con su significado.',
     [['I think so.', 'Creo que sí.'], ["I don't think so.", 'Creo que no.'], ['In my opinion', 'En mi opinión'], ['What do you think?', '¿Qué pensás?']],
     'Son las frases de siempre para dar tu opinión o preguntar la del otro.',
     '*Think* es “pensar” o “creer”.', 'Opinar'),
  LI('Escuchá y elegí qué opina.', 'In my opinion, the train is better than the bus. What do you think?',
     ['Que el tren es mejor, y te pregunta qué pensás', 'Que el colectivo es mejor', 'Cuánto cuesta el tren'], 0,
     '*In my opinion* es “en mi opinión”, y *What do you think?*, “¿qué pensás?”.',
     '*Better than* compara.', 'Opinar'),

  C('Estar de acuerdo',
    'Para decir que estás de acuerdo:\n\n'
    '- *I agree* (“estoy de acuerdo”).\n'
    '- *Exactly* o *Absolutely* (“exacto”, “totalmente”).\n'
    "- *That's true* (“es verdad”) y *You're right* (“tenés razón”).\n"
    '- *Me too* (“yo también”), para una frase afirmativa, y *Me neither* (“yo tampoco”), para una negativa.\n\n'
    '> **Ojo:** no se dice *I am agree*. *Agree* ya es un verbo: *I agree*.'),
  CH('¿Cómo se dice bien “estoy de acuerdo”?', ['I agree.', 'I am agree.', 'I have agree.'], 0,
     '*Agree* es un verbo, “estar de acuerdo”, así que va solo: *I agree*.',
     'No lleva *am*.', 'De acuerdo'),
  DI('Completá la charla con una amiga.',
     [('Amiga', "I don't like crowded places."), ('Vos', '___'), ('Amiga', "Great. Then let's go early in the morning.")],
     ['Me neither.', 'Me too.', 'Yes, I do.'], 0,
     'Ella dijo algo negativo, *I don\'t like*, y a vos te pasa lo mismo: se responde *Me neither*, “yo tampoco”. *Me too* es para las afirmativas.',
     '¿La frase de ella es afirmativa o negativa?', 'De acuerdo'),

  C('No estar de acuerdo con cortesía',
    "Decir *No* o *You're wrong* (“estás equivocado”) suena brusco. Es mejor:\n\n"
    "- *I'm not sure about that* (“no estoy seguro de eso”).\n"
    '- *I see your point, but...* (“entiendo lo que decís, pero...”).\n'
    "- *I don't really agree* (“no estoy muy de acuerdo”).\n"
    "- *That's a good point, but I think...* (“es un buen punto, pero creo que...”).\n\n"
    '> **Idea clave:** primero reconocé algo de lo que dijo el otro y después decí lo que pensás.'),
  CH('Tu amigo propone ir a la playa, pero vos preferís el museo. ¿Qué decís con cortesía?',
     ['I see your point, but I think the museum is better today.', "You're wrong. The beach is boring.", 'No.', 'I agree, the beach is boring.'], 0,
     'Primero reconocés lo que dijo, *I see your point*, y después das tu opinión con *but*.',
     'Reconocé su idea antes de dar la tuya.', 'No estar de acuerdo'),
  TY('Escribí en inglés “no estoy seguro de eso”.', ["I'm not sure about that.", 'I am not sure about that.', "I'm not so sure about that.", 'I am not so sure about that.'],
     "Se dice *I'm not sure about that*. Es una forma suave de no estar de acuerdo.",
     "Empezá con *I'm not sure*.", 'No estar de acuerdo'),

  C('Dar razones',
    'Para explicar por qué pensás algo:\n\n'
    "- *Because* (“porque”): *I prefer the train because it's faster*.\n"
    '- *The main reason is...* (“la razón principal es...”).\n'
    '- *For example* (“por ejemplo”).\n'
    '- *On the one hand... on the other hand...* (“por un lado... por otro lado...”).\n'
    "- *That's why* (“por eso”): *It's cheaper. That's why I prefer it*."),
  FI('Completá: por un lado es barato; por otro lado, queda lejos.', ['hand'], ['side', 'way'],
     '*On the one hand... on the other hand* es “por un lado... por otro lado”. *Hand* es “mano”.',
     'Es la misma palabra que en *on the one hand*.', 'Razones',
     text="On the one hand, it's cheap. On the other ___, it's far."),
  LI('Escuchá y elegí por qué elige el albergue.', "The main reason is the price. That's why I prefer the hostel.",
     ['Por el precio', 'Por la ubicación', 'Por la comida'], 0,
     "*The main reason is the price* es “la razón principal es el precio”, y *That's why*, “por eso”.",
     '*Price* es “precio”.', 'Razones'),
  ],
  [
  TY('Escribí en inglés “creo que no”.', ["I don't think so.", 'I do not think so.'],
     "Se dice *I don't think so*. Para “creo que sí”, *I think so*.",
     'Usá *think so*.', 'Opinar'),
  CH('Querés saber qué opina tu amiga del hotel. ¿Qué le preguntás?', ['What do you think about the hotel?', 'What do you do at the hotel?', 'Where is the hotel?'], 0,
     '*What do you think about...?* pregunta la opinión del otro.',
     '*Think* es “pensar”.', 'Opinar'),
  LI('Escuchá y elegí qué responde.', "You're right. It's much cheaper by bus.",
     ['Te da la razón: en colectivo es mucho más barato', 'No está de acuerdo', 'Dice que el colectivo es más caro'], 0,
     "*You're right* es “tenés razón”, y *much cheaper by bus*, “mucho más barato en colectivo”.",
     '*Right* acá es “razón”.', 'De acuerdo'),
  TF('*I am agree* es la forma correcta de decir “estoy de acuerdo”.', False,
     'Se dice *I agree*, sin *am*: *agree* ya es un verbo.',
     '*Agree* es un verbo.', 'De acuerdo'),
  MA('Uní cada frase para no estar de acuerdo con su significado.',
     [["I'm not sure about that.", 'No estoy seguro de eso.'], ['I see your point, but...', 'Entiendo lo que decís, pero...'],
      ["I don't really agree.", 'No estoy muy de acuerdo.'], ["That's a good point.", 'Es un buen punto.']],
     'Son formas suaves de no estar de acuerdo sin discutir.',
     '*Point* acá es “punto de vista”.', 'No estar de acuerdo'),
  DI('Completá la charla con un amigo.',
     [('Amigo', "Let's take a taxi. It's faster."), ('Vos', '___'), ('Amigo', "OK, fair enough. Let's take the subway.")],
     ['I see your point, but the subway is much cheaper.', "You're right. Let's take a taxi.", 'Me neither.'], 0,
     'Tu amigo termina eligiendo el subte, así que no estuviste de acuerdo y le diste una razón: el precio.',
     '*Fair enough* es “está bien, me convenciste”.', 'No estar de acuerdo'),
  OR('Ordená las palabras para decir “prefiero el tren porque es más rápido”.', ['I', 'prefer', 'the train', 'because', "it's faster."],
     '*Because* va antes de la razón: *because it\'s faster*.',
     'Empezá por *I*.', 'Razones'),
  CH("¿Qué quiere decir *That's why I prefer the beach*?", ['Por eso prefiero la playa', 'Por qué prefiero la playa', 'Aunque prefiero la playa'], 0,
     "*That's why* es “por eso”: viene después de la razón.",
     "*That's why* no es una pregunta.", 'Razones'),
  ])


L8 = L('en4-08', 'Contar anécdotas',
  'Contás una anécdota de viaje: armás la escena, decís qué pasó, reaccionás a las historias de otros y cerrás la tuya.',
  ['Lo que estaba pasando', 'When y while', 'Reaccionar', 'Terminar una historia'],
  [
  C('Lo que estaba pasando',
    'Para describir lo que estaba pasando en un momento del pasado se usa *was* o *were* y el verbo como en *walking*:\n\n'
    '- *I was walking to the hotel* (“estaba caminando al hotel”).\n'
    '- *It was raining* (“estaba lloviendo”).\n'
    '- *We were having dinner* (“estábamos cenando”).\n\n'
    'Sirve para armar la escena de una historia: lo que pasaba de fondo cuando ocurrió algo.'),
  FI('Completá: estaba lloviendo cuando llegamos.', ['was'], ['were', 'is'],
     'Con *it* va *was*: *It was raining*. *Were* va con *we*, *you* y *they*.',
     '¿Qué forma va con *it*?', 'Pasado continuo',
     text='It ___ raining when we arrived.'),
  LI('Escuchá y elegí qué pasó.', 'We were having dinner by the river when the lights went out.',
     ['Estaban cenando junto al río cuando se cortó la luz', 'Cenaron junto al río y después prendieron las luces', 'Iban a cenar junto al río'], 0,
     '*We were having dinner* es “estábamos cenando”, y *the lights went out*, “se cortó la luz”.',
     '*Went out* acá es “se apagaron”.', 'Pasado continuo'),

  C('*When* y *while*',
    'Para juntar lo que estaba pasando con lo que lo interrumpió:\n\n'
    '- *I was taking a photo when a man stole my bag* (“estaba sacando una foto cuando un hombre me robó el bolso”). Lo largo va con *was*, y lo corto que interrumpe, con el pasado de siempre.\n'
    '- *While we were waiting, it started to rain* (“mientras esperábamos, empezó a llover”).\n\n'
    '> **Idea clave:** *when* suele ir antes de la acción corta, y *while* (“mientras”), antes de la larga.'),
  CH('¿Qué frase con *when* está bien armada?', ['I was sleeping when the phone rang.', 'I was sleeping when the phone was ring.', 'I sleeping when the phone rang.'], 0,
     'Lo largo va con *was* y el verbo como en *sleeping*. Lo que interrumpe, con el pasado de siempre: *rang*.',
     '*Rang* es el pasado de *ring*.', 'When y while'),
  OR('Ordená las palabras para decir “mientras esperábamos, empezó a llover”.', ['While', 'we were', 'waiting,', 'it started', 'to rain.'],
     '*While* va con lo largo, *we were waiting*, y después viene lo que pasó: *it started to rain*.',
     'Empezá por *While*.', 'When y while'),

  C('Reaccionar',
    'Cuando alguien te cuenta algo, mostrá que estás escuchando:\n\n'
    '- Sorpresa: *Really?*, *Seriously?* (“¿en serio?”) o *No way* (“no te puedo creer”).\n'
    "- Algo malo: *Oh no*, *That's terrible* (“qué horrible”) o *I'm sorry to hear that* (“qué pena”).\n"
    "- Algo bueno: *That's amazing* (“qué increíble”) o *Lucky you* (“qué suerte”).\n"
    '- Para que siga: *And then what happened?* (“¿y qué pasó después?”).'),
  MA('Uní cada reacción a una historia con su significado.',
     [['No way.', 'No te puedo creer.'], ["I'm sorry to hear that.", 'Qué pena.'], ['Lucky you.', 'Qué suerte.'], ['And then what happened?', '¿Y qué pasó después?']],
     'Son reacciones para mostrar que escuchás: sorpresa, pena, alegría y ganas de saber más.',
     '*Lucky* es “con suerte”.', 'Reaccionar'),
  DI('Completá la charla con un amigo.',
     [('Amigo', 'Someone stole my phone on the train yesterday.'), ('Vos', '___'), ('Amigo', 'Thanks. I bought a new one this morning.')],
     ["Oh no, I'm sorry to hear that.", "That's amazing.", 'Lucky you.'], 0,
     "A una mala noticia se reacciona con *I'm sorry to hear that*. *That's amazing* y *Lucky you* son para las buenas.",
     '¿Es una buena o una mala noticia?', 'Reaccionar'),

  C('Terminar una historia',
    'Para cerrar una anécdota:\n\n'
    '- *In the end* (“al final”): *In the end, we found the hotel*.\n'
    '- *Luckily* (“por suerte”) y *unfortunately* (“lamentablemente”).\n'
    '- *It turned out that...* (“resultó que...”).\n'
    '- *Now we laugh about it* (“ahora nos reímos de eso”).\n\n'
    '> **Ojo:** *at the end* es “al final” de un lugar o de un momento, como *at the end of the street*. Para el final de una historia se usa *in the end*.'),
  LI('Escuchá el final de la historia y elegí qué pasó.', 'Luckily, a woman found my bag. It turned out that I had left it on the bus.',
     ['Una mujer encontró el bolso: lo había dejado en el colectivo', 'Nunca encontró el bolso', 'Le robaron el bolso en el colectivo'], 0,
     '*Luckily* es “por suerte”, e *It turned out that I had left it on the bus*, “resultó que lo había dejado en el colectivo”.',
     '*Found* es el pasado de *find*.', 'Terminar'),
  TY('Escribí en inglés “al final, encontramos el hotel”.',
     ['In the end, we found the hotel.', 'In the end we found the hotel.', 'We found the hotel in the end.', 'Finally, we found the hotel.', 'Finally we found the hotel.'],
     'Se dice *In the end, we found the hotel*. *Found* es el pasado de *find*.',
     'Empezá con *In the end*.', 'Terminar'),
  ],
  [
  TY('Escribí en inglés “estaba caminando al hotel”.', ['I was walking to the hotel.', 'I was walking to my hotel.'],
     'Se dice *I was walking to the hotel*: *was* y el verbo como en *walking*.',
     'Empezá con *I was*.', 'Pasado continuo'),
  CH('¿Para qué se usa *I was walking*?', ['Para lo que estaba pasando en un momento del pasado', 'Para algo que vas a hacer', 'Para algo que hacés todos los días'], 0,
     '*I was walking* es “estaba caminando”: algo que pasaba en un momento del pasado.',
     '*Was* es pasado.', 'Pasado continuo'),
  LI('Escuchá y elegí qué pasó.', 'I was taking a photo when a man stole my bag.',
     ['Estaba sacando una foto cuando un hombre le robó el bolso', 'Un hombre le sacó una foto mientras dormía', 'Sacó una foto del hombre que le robó'], 0,
     '*I was taking a photo* es lo que pasaba de fondo, y *a man stole my bag*, lo que lo interrumpió.',
     '*Stole* es el pasado de *steal*.', 'When y while'),
  FI('Completá: mientras esperábamos el colectivo, empezó a llover.', ['While'], ['During', 'Then'],
     '*While* es “mientras” y va con lo largo: *While we were waiting*. *During* va con un sustantivo, como *during the trip*.',
     'Es “mientras”.', 'When y while',
     text='___ we were waiting for the bus, it started to rain.'),
  CH('Tu amiga te cuenta que ganó un viaje gratis a Europa. ¿Qué le decís?', ['Lucky you. That is amazing.', "I'm sorry to hear that.", 'Oh no.'], 0,
     'Es una buena noticia: *Lucky you* es “qué suerte”.',
     'Es una buena noticia.', 'Reaccionar'),
  LI('Escuchá y elegí qué quiere.', 'No way. And then what happened?',
     ['No lo puede creer y quiere saber qué pasó después', 'No quiere escuchar más', 'Ya sabía lo que pasó'], 0,
     '*No way* es “no te puedo creer”, y *And then what happened?*, “¿y qué pasó después?”.',
     '*Then* es “después”.', 'Reaccionar'),
  MA('Uní cada palabra para cerrar una historia con su significado.',
     [['In the end', 'Al final'], ['Luckily', 'Por suerte'], ['Unfortunately', 'Lamentablemente'], ['It turned out that', 'Resultó que']],
     'Son las palabras que se usan para cerrar una anécdota.',
     '*Luck* es “suerte”.', 'Terminar'),
  DI('Completá la charla con una amiga.',
     [('Amiga', 'So, did you find the hotel?'), ('Vos', '___'), ('Amiga', 'At two in the morning? What a night.')],
     ['Yes. In the end, we found it at two in the morning.', 'Unfortunately, I was walking.', 'Lucky you.'], 0,
     'Tu amiga repite la hora, así que le contaste cómo terminó: encontraron el hotel a las dos de la mañana.',
     'Fijate qué repite tu amiga.', 'Terminar'),
  ])


L9 = L('en4-09', 'Invitar y responder',
  'Invitás con cortesía, aceptás, decís que no sin quedar mal y proponés otro día.',
  ['Te gustaría', 'Aceptar', 'Decir que no con cortesía', 'Proponer otro día'],
  [
  C('Te gustaría',
    'Para invitar:\n\n'
    '- *Would you like to have dinner with us?* (“¿te gustaría cenar con nosotros?”).\n'
    '- *Do you want to come?* (“¿querés venir?”), más directo.\n'
    '- *How about going to the market?* (“¿qué tal si vamos al mercado?”).\n'
    '- *Are you free on Saturday?* (“¿estás libre el sábado?”).\n'
    "- *Let's go for a drink* (“vamos a tomar algo”).\n\n"
    '> **Ojo:** *Would you like* va con *to* y el verbo. *How about* va con el verbo como en *going*.'),
  CH('¿Cuál de estas invitaciones está bien armada?', ['Would you like to have dinner with us?', 'Would you like have dinner with us?', 'Would you like having dinner with us?'], 0,
     'Después de *Would you like* va *to* y el verbo: *to have dinner*.',
     'Falta una palabra chica en las otras.', 'Invitar'),
  LI('Escuchá la invitación y elegí qué te preguntan.', 'Are you free on Saturday? We are going to a concert.',
     ['Si estás libre el sábado, porque van a un recital', 'Si el recital es gratis', 'Si querés trabajar el sábado'], 0,
     '*Are you free on Saturday?* es “¿estás libre el sábado?”.',
     '*Free* acá es “libre”.', 'Invitar'),

  C('Aceptar',
    'Para aceptar una invitación:\n\n'
    "- *I'd love to* (“me encantaría”).\n"
    '- *Sounds great* (“suena genial”).\n'
    '- *Sure, why not?* (“dale, ¿por qué no?”).\n'
    '- *Count me in* (“contá conmigo”).\n\n'
    'Y para coordinar: *What time?* (“¿a qué hora?”) y *Where should we meet?* (“¿dónde nos encontramos?”).'),
  MA('Uní cada respuesta a una invitación con su significado.',
     [["I'd love to.", 'Me encantaría.'], ['Count me in.', 'Contá conmigo.'], ['Sure, why not?', 'Dale, ¿por qué no?'], ['Where should we meet?', '¿Dónde nos encontramos?']],
     'Las tres primeras aceptan una invitación. La última sirve para coordinar.',
     '*Count* es “contar”.', 'Aceptar'),
  TY('Escribí en inglés “me encantaría”, para aceptar una invitación.', ["I'd love to.", 'I would love to.'],
     "Se dice *I'd love to*. Es la forma más amable de aceptar.",
     "Empezá con *I'd love*.", 'Aceptar'),

  C('Decir que no con cortesía',
    'Para decir que no sin quedar mal:\n\n'
    "- *I'd love to, but I can't* (“me encantaría, pero no puedo”).\n"
    '- *Thanks for asking, but I already have plans* (“gracias por invitarme, pero ya tengo planes”).\n'
    "- *I'm afraid I'm busy tonight* (“me temo que esta noche estoy ocupado”).\n"
    '- *Maybe another time* (“quizás otro día”).\n\n'
    '> **Idea clave:** agradecé, explicá en pocas palabras por qué no y, si querés, proponé otra cosa.'),
  DI('Completá la charla con un compañero.',
     [('Compañero', 'Would you like to come to the party tonight?'), ('Vos', '___'), ('Compañero', 'No problem. Maybe next time.')],
     ['Thanks for asking, but I already have plans.', "I'd love to. What time?", 'Count me in.'], 0,
     'Tu compañero dice *Maybe next time*, así que le dijiste que no, con cortesía.',
     '*Next time* es “la próxima”.', 'Decir que no'),
  CH('¿Cuál es la forma más amable de decir que no?', ["I'd love to, but I can't tonight.", 'No.', "I don't want to.", 'No, thanks, never.'], 0,
     "*I'd love to, but I can't* agradece el interés y dice que no sin cortar la charla.",
     'Empieza diciendo que te gustaría.', 'Decir que no'),

  C('Proponer otro día',
    'Si no podés, proponé otra opción:\n\n'
    '- *How about tomorrow instead?* (“¿y si mejor mañana?”).\n'
    '- *Can we make it Sunday?* (“¿lo podemos pasar al domingo?”).\n'
    "- *I'm free after six* (“estoy libre después de las seis”).\n"
    '- *Does Friday work for you?* (“¿te queda bien el viernes?”).\n'
    "- *Let's keep in touch* (“sigamos en contacto”)."),
  LI('Escuchá y elegí qué propone.', "I can't on Saturday. Does Sunday work for you?",
     ['No puede el sábado y propone el domingo', 'Puede el sábado y el domingo', 'No puede ningún día'], 0,
     "*I can't on Saturday* es “el sábado no puedo”, y *Does Sunday work for you?*, “¿te queda bien el domingo?”.",
     '*Work for you* es “te queda bien”.', 'Otro día'),
  FI('Completá: ¿y si mejor mañana?', ['instead'], ['inside', 'install'],
     '*Instead* es “en lugar de eso”: *How about tomorrow instead?* propone otro día.',
     'Es “en cambio”.', 'Otro día',
     text='How about tomorrow ___?'),
  ],
  [
  TY('Escribí en inglés la pregunta “¿estás libre el sábado?”.', ['Are you free on Saturday?', 'Are you free Saturday?', 'Are you free this Saturday?'],
     'Se pregunta *Are you free on Saturday?*. Con los días va *on*.',
     '*Free* es “libre”.', 'Invitar'),
  FI('Completá: ¿qué tal si vamos al mercado?', ['going'], ['go', 'went'],
     'Después de *How about* el verbo va como en *going*: *How about going to the market?*, “¿qué tal si vamos al mercado?”.',
     'Es la forma como en *walking*.', 'Invitar',
     text='How about ___ to the market?'),
  LI('Escuchá y elegí qué responde.', 'Sounds great. Where should we meet?',
     ['Acepta y pregunta dónde se encuentran', 'Dice que no puede', 'Pregunta a qué hora termina'], 0,
     '*Sounds great* es “suena genial”, y *Where should we meet?*, “¿dónde nos encontramos?”.',
     '*Meet* es “encontrarse”.', 'Aceptar'),
  CH('Te invitan a un tour y querés ir. ¿Qué respondés?', ['Count me in.', 'Maybe another time.', "I'm afraid I'm busy."], 0,
     '*Count me in* es “contá conmigo”. Las otras dicen que no.',
     '*In* es “adentro”.', 'Aceptar'),
  LI('Escuchá y elegí qué responde.', "I'm afraid I'm busy tonight. Maybe another time?",
     ['Que esta noche está ocupado y propone otro día', 'Que tiene miedo de salir de noche', 'Que acepta la invitación'], 0,
     "*I'm afraid* suaviza el no: “me temo que esta noche estoy ocupado”. No habla de miedo.",
     '*Busy* es “ocupado”.', 'Decir que no'),
  TF('*Thanks for asking, but I already have plans* es una forma amable de decir que no.', True,
     'Agradece la invitación y da una razón corta: es la forma amable de decir que no.',
     'Agradece y explica.', 'Decir que no'),
  DI('Completá la charla con una amiga.',
     [('Amiga', "Let's have lunch on Friday."), ('Vos', '___'), ('Amiga', 'Saturday is perfect. See you then.')],
     ["I can't on Friday. Can we make it Saturday?", 'Sure, Friday is perfect.', "I'm free after six on Friday."], 0,
     'Tu amiga dice que el sábado le viene perfecto, así que le propusiste pasarlo al sábado.',
     '¿Qué día terminan eligiendo?', 'Otro día'),
  MA('Uní cada frase para proponer otro día con su significado.',
     [['How about tomorrow instead?', '¿Y si mejor mañana?'], ['Does Friday work for you?', '¿Te queda bien el viernes?'],
      ["I'm free after six.", 'Estoy libre después de las seis.'], ["Let's keep in touch.", 'Sigamos en contacto.']],
     'Son frases para no cortar el plan aunque ese día no puedas.',
     '*Instead* es “en lugar de eso”.', 'Otro día'),
  ])

LESSONS = [L7, L8, L9]
