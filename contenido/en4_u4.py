"""Inglés para viajar, Experto. Unidad 4: Listo para viajar solo.

Las frases en inglés van en cursiva en tarjetas, consignas, explicaciones y pistas (la app las lee con voz en inglés).
En opciones, pares, renglones y textos para completar van sin formato.
Las traducciones van entre comillas “así”.
"""
from autor import *

UNIT = 'Listo para viajar solo'

L10 = L('en4-10', 'Llamadas',
  'Hacés y atendés llamadas: te presentás, pedís que hablen más fuerte, dejás un mensaje y dictás nombres y números.',
  ['Presentarte por teléfono', 'Cuando se escucha mal', 'Dejar un mensaje', 'Deletrear y números'],
  [
  C('Presentarte por teléfono',
    'Al llamar a un hotel o a una empresa:\n\n'
    '- *Hello, this is Laura Gómez* (“hola, habla Laura Gómez”). Por teléfono no se dice *I am Laura*, sino *This is Laura*.\n'
    "- *I'm calling about my reservation* (“llamo por mi reserva”).\n"
    '- *Could I speak to someone at reception, please?* (“¿podría hablar con alguien de la recepción?”).\n\n'
    'Cuando atendés vos, decís *Hello?*, y si preguntan por vos, *Speaking* (“soy yo”). Para que esperen: *Hold on, please* o *Please hold* (“espere un momento”).'),
  CH('Llamás a un hotel. ¿Cómo te presentás?', ['Hello, this is Laura Gómez.', 'Hello, I am this Laura Gómez.', 'Hello, here speaks Laura Gómez.'], 0,
     'Por teléfono uno se presenta con *This is*: *Hello, this is Laura Gómez*.',
     'Por teléfono se usa *this*.', 'Presentarse'),
  LI('Escuchá cómo atienden y elegí qué te piden.', 'Good morning, Park Hotel. Please hold.',
     ['Que esperes un momento en línea', 'Que llames más tarde', 'Que el hotel está cerrado'], 0,
     '*Please hold* es “espere un momento”: te van a pasar con alguien.',
     '*Hold* es “sostener”.', 'Presentarse'),

  C('Cuando se escucha mal',
    'Por teléfono cuesta más entender. Frases útiles:\n\n'
    '- *Sorry, the line is bad* (“perdón, se escucha mal”).\n'
    '- *Could you speak up, please?* (“¿podría hablar más fuerte?”).\n'
    "- *You're breaking up* (“se corta”).\n"
    '- *Could you repeat that more slowly?* (“¿lo puede repetir más despacio?”).\n'
    "- *I'll call you back* (“te vuelvo a llamar”)."),
  MA('Uní cada frase con su significado.',
     [['The line is bad.', 'Se escucha mal.'], ['Could you speak up?', '¿Podría hablar más fuerte?'], ["You're breaking up.", 'Se corta.'], ["I'll call you back.", 'Te vuelvo a llamar.']],
     'Son las frases para cuando la llamada anda mal.',
     '*Speak up* es hablar más fuerte.', 'Se escucha mal'),
  DI('Completá la llamada.',
     [('Recepcionista', 'Hello? Can you hear me?'), ('Vos', '___'), ('Recepcionista', 'Is this better? I moved to another room.')],
     ["Sorry, you're breaking up. Could you speak up?", "Yes, I'd love to.", 'Speaking.'], 0,
     'El recepcionista se cambia de lugar para que se escuche mejor, así que le dijiste que se cortaba.',
     '¿Por qué se cambia de lugar?', 'Se escucha mal'),

  C('Dejar un mensaje',
    "Si la persona no está, te van a decir *She's not available right now. Can I take a message?* (“no está disponible, ¿quiere dejarle un mensaje?”).\n\n"
    '- *Could you tell her that I called?* (“¿le podría decir que llamé?”).\n'
    '- *Could you ask him to call me back?* (“¿le podría pedir que me llame?”).\n'
    '- *My number is...* (“mi número es...”).\n\n'
    "En un contestador: *Hi, this is Juan. I'm calling about the apartment. Please call me back*."),
  LI('Escuchá y elegí qué te dicen.', "She's not available right now. Can I take a message?",
     ['Que no está y te preguntan si querés dejarle un mensaje', 'Que está ocupada y te llama ahora', 'Que te pasan con ella'], 0,
     "*She's not available* es “no está disponible”, y *Can I take a message?*, “¿quiere dejarle un mensaje?”.",
     '*Message* es “mensaje”.', 'Mensaje'),
  OR('Ordená las palabras para pedir que te devuelva la llamada.', ['Could you', 'ask him', 'to call me', 'back?'],
     '*Could you ask him to call me back?* es “¿le podría pedir que me llame?”.',
     'Empezá por *Could you*.', 'Mensaje'),

  C('Deletrear y números',
    'Los nombres se deletrean letra por letra, como en la reserva: *G, O, M, E, Z*. Para aclarar una letra se usa una palabra: *B for boy*, *M for Mike*.\n\n'
    'Los teléfonos se dicen de a un número: 456 es *four five six*. El 0 se dice *oh* o *zero*.\n\n'
    'Dos números iguales seguidos se dicen con *double*: 44 es *double four*, sobre todo en el Reino Unido.\n\n'
    'Para confirmar: *Let me read that back* (“le repito para confirmar”).'),
  CH('En el Reino Unido te dictan *double seven*. ¿Qué número es?', ['77', '14', '7', '700'], 0,
     '*Double* repite el número: *double seven* es 77.',
     '*Double* es “doble”.', 'Números'),
  TY('Escribí en inglés “le repito para confirmar”, después de anotar un número.', ['Let me read that back.', 'Let me read it back.'],
     'Se dice *Let me read that back*: lo leés en voz alta para que te confirmen.',
     'Empezá con *Let me*.', 'Números'),
  ],
  [
  TY('Escribí en inglés “llamo por mi reserva”.', ["I'm calling about my reservation.", 'I am calling about my reservation.', "I'm calling about my booking.", 'I am calling about my booking.'],
     "Se dice *I'm calling about my reservation*. *About* es “por” o “sobre”.",
     "Empezá con *I'm calling about*.", 'Presentarse'),
  CH('Atendés el teléfono y preguntan *Can I speak to Juan?*. Sos Juan. ¿Qué respondés?', ['Speaking.', 'Hold on.', "I'll call you back."], 0,
     '*Speaking* es la forma corta de decir “soy yo” por teléfono.',
     'Es una sola palabra.', 'Presentarse'),
  LI('Escuchá y elegí qué pasa.', "Sorry, the line is bad. I'll call you back in five minutes.",
     ['Se escucha mal y te vuelve a llamar en cinco minutos', 'Te llama a las cinco', 'No te va a llamar más'], 0,
     "*The line is bad* es “se escucha mal”, e *I'll call you back in five minutes*, “te vuelvo a llamar en cinco minutos”.",
     '*Call back* es “volver a llamar”.', 'Se escucha mal'),
  FI('Completá: ¿podría hablar más fuerte? No lo escucho.', ['up'], ['out', 'down'],
     '*Speak up* es “hablar más fuerte”.',
     'Es la palabra de “arriba”.', 'Se escucha mal',
     text="Could you speak ___, please? I can't hear you."),
  MA('Uní cada frase del mensaje con su significado.',
     [['Can I take a message?', '¿Quiere dejar un mensaje?'], ['Could you tell her that I called?', '¿Le podría decir que llamé?'],
      ["She's not available.", 'No está disponible.'], ['My number is...', 'Mi número es...']],
     'Son las frases para dejar o tomar un mensaje por teléfono.',
     '*Available* es “disponible”.', 'Mensaje'),
  DI('Completá la llamada.',
     [('Empleado', "Tom isn't here right now. Can I take a message?"), ('Vos', '___'), ('Empleado', 'Sure. What is your number?')],
     ['Yes. Could you ask him to call me back?', 'No, thanks. I am just looking.', 'Yes. The line is bad.'], 0,
     'El empleado te pide el número, así que le pediste que Tom te llame.',
     '¿Para qué te piden el número?', 'Mensaje'),
  LI('Escuchá el número y elegí cuál es.', 'My number is four five six, double two, eight one.',
     ['456 22 81', '456 2 81', '465 22 18'], 0,
     '*Four five six* es 456, *double two* es 22 y *eight one*, 81.',
     '*Double two* son dos números.', 'Números'),
  CH('Te dictan un número y querés confirmarlo. ¿Qué decís?', ['Let me read that back.', 'Let me call you back.', 'Let me take a message.'], 0,
     '*Let me read that back* es “le repito para confirmar”. *Call you back* es volver a llamar.',
     '*Read* es “leer”.', 'Números'),
  ])


L11 = L('en4-11', 'Buenos modales',
  'Sabés cuánta propina dejar, respetás la fila, elegís temas de charla seguros y pedís perdón y agradecés como corresponde.',
  ['Propinas', 'Hacer fila', 'Temas de charla', 'Pedir perdón y agradecer'],
  [
  C('Propinas',
    'Las propinas, *tips*, cambian mucho según el país:\n\n'
    '- Estados Unidos: en restaurantes se deja entre el 15 y el 20 %, y es casi obligatorio. También se les da a taxistas, peluqueros y a quien te lleva las valijas.\n'
    '- Reino Unido: en restaurantes, alrededor del 10 %, si no viene incluido el *service charge*.\n'
    '- En otros países se deja poco, y en algunos, como Japón, no se acostumbra.\n\n'
    'Para preguntar: *Is service included?* (“¿el servicio está incluido?”). Y al pagar: *Keep the change* (“quédese con el vuelto”).'),
  CH('Comés en un restaurante de Estados Unidos y la cuenta es de 50 dólares. ¿Cuánta propina se acostumbra?', ['Entre 7,50 y 10 dólares', 'Nada', 'Un dólar', 'La mitad de la cuenta'], 0,
     'Entre el 15 y el 20 % de 50 dólares son entre 7,50 y 10 dólares.',
     'Es entre el 15 y el 20 %.', 'Propinas'),
  LI('Escuchá y elegí qué le dice al taxista.', 'Here you are. Keep the change.',
     ['Que se quede con el vuelto', 'Que le traiga el vuelto', 'Que le cambie el billete'], 0,
     '*Keep the change* es “quédese con el vuelto”: lo que sobra es la propina.',
     '*Change* acá es “vuelto”.', 'Propinas'),

  C('Hacer fila',
    'En el Reino Unido y en Estados Unidos se respeta mucho la fila, *the queue* o *the line*:\n\n'
    '- *Excuse me, is this the line for tickets?* (“disculpe, ¿esta es la fila para las entradas?”).\n'
    '- *Are you in line?* (“¿está en la fila?”).\n'
    '- *Sorry, I think I was next* (“perdón, creo que me tocaba a mí”).\n'
    '- *After you* (“pase usted”).\n\n'
    '> **Ojo:** colarse se dice *cut in line* o *jump the queue*, y cae muy mal.'),
  MA('Uní cada frase de la fila con su significado.',
     [['Are you in line?', '¿Está en la fila?'], ['After you.', 'Pase usted.'], ['I think I was next.', 'Creo que me tocaba a mí.'], ['Cut in line', 'Colarse en la fila']],
     'Son las frases para moverte en una fila sin problemas.',
     '*Next* es “el siguiente”.', 'Fila'),
  DI('Completá el diálogo en la entrada del museo.',
     [('Vos', 'Excuse me, is this the line for the museum?'), ('Señora', '___'), ('Vos', 'Thank you.')],
     ['Yes, it is. The end of the line is over there.', 'Yes, I would love to.', 'Keep the change.'], 0,
     'Preguntaste si era la fila del museo, y la señora te dice que sí y dónde termina.',
     '*The end of the line* es “el final de la fila”.', 'Fila'),

  C('Temas de charla',
    "Para charlar con desconocidos, los temas seguros son el clima, el viaje, la comida y el deporte: *Lovely weather today, isn't it?* (“lindo día, ¿no?”).\n\n"
    'Con alguien que recién conocés conviene no preguntar cuánto gana, a quién vota, su religión, su edad ni su peso.\n\n'
    'Esa charla liviana con alguien que no conocés se llama *small talk*. Para cambiar de tema: *By the way* (“por cierto”).'),
  CL('Clasificá cada pregunta: ¿sirve para charlar con alguien que recién conocés?', ['Sí, es un tema seguro', 'Mejor evitarla'],
     [("What's the weather like in your city?", 0), ('Have you tried the local food?', 0), ('Where are you traveling next?', 0),
      ('How much money do you make?', 1), ('How old are you?', 1), ('Who did you vote for?', 1)],
     'El clima, la comida y el viaje son temas seguros. La plata, la edad y la política, mejor dejarlos para cuando haya más confianza.',
     'Pensá en qué te incomodaría a vos.', 'Temas'),
  TY('Escribí en inglés “por cierto”, para cambiar de tema.', ['By the way', 'By the way.'],
     '*By the way* es “por cierto”: sirve para pasar a otro tema.',
     'Son tres palabras.', 'Temas'),

  C('Pedir perdón y agradecer',
    '- *Excuse me* va antes de molestar o para pasar. *Sorry*, después de una molestia, como si chocás a alguien.\n'
    "- *I'm so sorry* (“perdón, de verdad”) es para algo más serio.\n"
    '- Para agradecer: *Thanks a lot*, *Thank you so much* e *I really appreciate it* (“te lo agradezco mucho”).\n'
    "- Para responder a un agradecimiento: *You're welcome*, *No problem* o *My pleasure* (“es un placer”).\n\n"
    '> **Ojo:** en inglés se dice *please* y *thank you* mucho más que en castellano. Usalos siempre, también con quien te atiende.'),
  CH('Querés pasar entre la gente en el subte. ¿Qué decís?', ['Excuse me.', "I'm so sorry.", 'My pleasure.', "You're welcome."], 0,
     '*Excuse me* se dice antes de molestar, como para pasar. *Sorry* es para después.',
     'Todavía no molestaste a nadie.', 'Perdón y gracias'),
  LI('Escuchá y elegí qué dice.', 'Thank you so much for your help. I really appreciate it.',
     ['Agradece mucho la ayuda', 'Pide perdón por la molestia', 'Pide ayuda'], 0,
     '*Thank you so much* es “muchísimas gracias”, e *I really appreciate it*, “te lo agradezco mucho”.',
     '*Appreciate* es “agradecer” o “valorar”.', 'Perdón y gracias'),
  ],
  [
  TY('Escribí en inglés la pregunta “¿el servicio está incluido?”.', ['Is service included?', 'Is the service included?', 'Is the service charge included?', 'Is the tip included?'],
     'Se pregunta *Is service included?*. En el Reino Unido el servicio a veces ya viene en la cuenta.',
     '*Included* es “incluido”.', 'Propinas'),
  TF('En Japón se acostumbra dejar una propina alta.', False,
     'En Japón no se acostumbra dejar propina. Cada país tiene su costumbre: en Estados Unidos, en cambio, es casi obligatoria.',
     'Cada país tiene su costumbre.', 'Propinas'),
  LI('Escuchá y elegí qué dice.', 'Sorry, I think I was next.',
     ['Que cree que le tocaba a él', 'Que va a esperar al siguiente', 'Que llegó último'], 0,
     '*I think I was next* es “creo que me tocaba a mí”.',
     '*Next* es “el siguiente”.', 'Fila'),
  CH('Alguien se te cuela en la fila. ¿Qué decís con cortesía?', ['Excuse me, I think I was next.', 'Get out of the line.', 'After you.'], 0,
     'Con *Excuse me, I think I was next* lo decís sin pelear. *After you* sería dejarlo pasar.',
     'Decilo sin pelear.', 'Fila'),
  LI('Escuchá y elegí qué comenta.', "Lovely weather today, isn't it?",
     ['Que hace un lindo día', 'Si va a llover', 'Que hace demasiado calor'], 0,
     "*Lovely weather* es “lindo tiempo”, e *isn't it?* pide que estés de acuerdo: “¿no?”.",
     '*Lovely* es “lindo”.', 'Temas'),
  TF('Con alguien que recién conocés conviene preguntarle cuánto gana.', False,
     'La plata es un tema que conviene evitar con desconocidos. Mejor hablar del clima, la comida o el viaje.',
     'Pensá en qué te incomodaría a vos.', 'Temas'),
  MA('Uní cada frase de cortesía con su significado.',
     [["You're welcome.", 'De nada.'], ['My pleasure.', 'Es un placer.'], ['I really appreciate it.', 'Te lo agradezco mucho.'], ["I'm so sorry.", 'Perdón, de verdad.']],
     'Son frases para agradecer, responder a un agradecimiento y pedir perdón.',
     '*Pleasure* es “placer”.', 'Perdón y gracias'),
  DI('Completá la charla.',
     [('Vos', 'Thank you so much for your help.'), ('Señor', '___')],
     ['My pleasure. Enjoy your trip.', 'Excuse me.', "I'm so sorry."], 0,
     'A un agradecimiento se responde con *My pleasure* o *You\'re welcome*.',
     'Le agradeciste: ¿qué te responde?', 'Perdón y gracias'),
  ])


L12 = L('en4-12', 'Un viaje completo',
  'Repasás un viaje de punta a punta, evitás los errores más comunes, sabés cómo seguir practicando y medís tu nivel con un examen gratuito.',
  ['Repaso del viaje', 'Los errores más comunes', 'Seguir practicando', 'Medir tu nivel gratis'],
  [
  C('Repaso del viaje',
    'Un viaje entero en inglés, de punta a punta:\n\n'
    "- En el aeropuerto: *I'd like a window seat* y *Is the flight on time?*\n"
    "- En migraciones: *I'm here on vacation for two weeks*.\n"
    '- En el hotel: *I have a reservation under Gómez*.\n'
    '- En la ciudad: *How do I get to the museum?* y *Is it worth visiting?*\n'
    '- Si algo sale mal: *There seems to be a problem. Could you help me, please?*\n'
    '- Y al volver: *We had a great time*.'),
  OR('Ordená los momentos del viaje.',
     ["I'd like a window seat, please.", "I'm here on vacation for two weeks.", 'I have a reservation under Gómez.', 'How do I get to the museum?'],
     'Primero el aeropuerto, después migraciones, el hotel y, al final, la ciudad.',
     'Empezá por el aeropuerto.', 'Repaso', order_ok=True),
  LI('Escuchá lo que le dice al agente de migraciones y elegí qué significa.', "I'm here on vacation for two weeks. I'm staying at the Park Hotel.",
     ['Viene de vacaciones dos semanas y se aloja en el Park Hotel', 'Viene a trabajar dos semanas', 'Se va del hotel en dos semanas'], 0,
     "*On vacation* es “de vacaciones”, e *I'm staying at*, “me alojo en”.",
     '*Vacation* es “vacaciones”.', 'Repaso'),

  C('Los errores más comunes',
    'Los errores que más cometemos los que hablamos castellano:\n\n'
    '- *I have 25 years* no: es *I am 25 years old*.\n'
    '- *I am agree* no: es *I agree*.\n'
    '- *People is* no: es *people are*.\n'
    '- *Did you went?* no: es *Did you go?*\n'
    '- Falta el sujeto: no es *Is raining*, sino *It is raining*.\n\n'
    '> **Ojo:** *actually* no es “actualmente”, *assist* no es “asistir” sino “ayudar”, y *carpet* no es “carpeta” sino “alfombra”.'),
  CH('¿Cómo decís en inglés que tenés 25 años?', ['I am 25 years old.', 'I have 25 years.', 'I have 25 years old.', 'I am 25 years.'], 0,
     'En inglés la edad va con *to be*: *I am 25 years old*. Es uno de los errores más comunes.',
     'En inglés no se “tienen” años.', 'Errores'),
  TY('Corregí la frase y escribila bien: *People is very friendly here*.', ['People are very friendly here.'],
     '*People* es plural en inglés, así que va con *are*: *People are very friendly here*.',
     '*People* es plural.', 'Errores'),

  C('Seguir practicando',
    'Para no perder lo que aprendiste:\n\n'
    '- Mirá series y videos con subtítulos en inglés, no en castellano.\n'
    '- Hacé los ejercicios gratis de LearnEnglish, del *British Council*, que están ordenados por nivel.\n'
    '- Cambiá el idioma del celular al inglés.\n'
    '- Practicá con otras personas: en muchas ciudades y en línea hay intercambios de idiomas, *language exchange*.\n'
    '- Volvé a estas lecciones: el repaso de la app te muestra lo que más te cuesta.'),
  CH('¿Qué conviene para practicar la escucha con series?', ['Mirarlas con subtítulos en inglés', 'Mirarlas siempre dobladas al castellano', 'Mirarlas sin sonido'], 0,
     'Con subtítulos en inglés escuchás y leés lo mismo, y aprendés cómo suena cada palabra.',
     'Escuchás y leés a la vez.', 'Seguir practicando'),
  DI('Completá la charla en un intercambio de idiomas.',
     [('Chica', 'Hi. Is this the language exchange?'), ('Vos', '___'), ('Chica', 'Great. I want to practice my Spanish, and you can practice your English.')],
     ["Yes, it is. I'm Juan, from Argentina.", 'No, I am just looking.', 'Keep the change.'], 0,
     'Te pregunta si es el intercambio de idiomas y después propone practicar: le dijiste que sí y te presentaste.',
     'Respondé y presentate.', 'Seguir practicando'),

  C('Medir tu nivel gratis',
    'Al terminar el curso, medí tu nivel con un examen gratuito:\n\n'
    '- El *EF SET*, en efset.org, es un examen de inglés gratis y en línea, de lectura y comprensión auditiva. Te da un certificado con tu nivel según el Marco Común Europeo, del A1 al C2.\n'
    '- La Ciudad de Buenos Aires tiene las Microcredenciales de Inglés: una validación oficial y gratuita del nivel para quienes cumplen los requisitos.\n\n'
    'Y al terminar los cuatro niveles, Sendero te da el certificado del curso. No es un título oficial, pero muestra todo lo que hiciste.\n\n'
    '> **Idea clave:** lo que más mejora tu inglés es usarlo. Animate a hablar aunque te equivoques.'),
  CH('¿Qué te da el examen gratuito *EF SET*?', ['Un certificado con tu nivel según el Marco Común Europeo', 'Un título universitario', 'Una visa de trabajo', 'Un pasaje gratis'], 0,
     'El *EF SET* mide tu lectura y tu comprensión auditiva y te da un certificado con tu nivel, del A1 al C2.',
     'Mide tu nivel.', 'Medir tu nivel'),
  TF('El certificado de Sendero es un título oficial.', False,
     'No es un título oficial: muestra lo que hiciste en la app. Para medir tu nivel con un examen gratuito podés hacer el *EF SET*.',
     'Fijate qué dice la tarjeta.', 'Medir tu nivel'),
  ],
  [
  DI('Completá el diálogo en migraciones.',
     [('Agente', 'What is the purpose of your visit?'), ('Vos', '___'), ('Agente', 'Enjoy your stay.')],
     ["I'm here on vacation for two weeks.", 'I have a reservation under Gómez.', 'Is the flight on time?'], 0,
     '*Purpose of your visit* es “motivo de tu visita”: respondés que venís de vacaciones y por cuánto tiempo.',
     '*Purpose* es “motivo”.', 'Repaso'),
  TY('Escribí en inglés “la pasamos genial”, para contar el viaje al volver.', ['We had a great time.', 'We had a wonderful time.', 'We had an amazing time.'],
     'Se dice *We had a great time*. Es la frase de siempre para contar que un viaje salió bien.',
     'Usá *had a great time*.', 'Repaso'),
  MA('Uní cada palabra engañosa con su significado.',
     [['Assist', 'Ayudar'], ['Carpet', 'Alfombra'], ['Actually', 'En realidad'], ['Attend', 'Asistir']],
     'Se parecen a palabras del castellano, pero significan otra cosa. “Asistir” a una clase se dice *attend*.',
     '*Carpet* va en el piso.', 'Errores'),
  CH('¿Cuál de estas frases sobre el clima está bien?', ['It is raining.', 'Is raining.', 'Raining is.'], 0,
     'En inglés la frase siempre necesita un sujeto. Para el clima se usa *it*: *It is raining*.',
     'Falta el sujeto.', 'Errores'),
  LI('Escuchá y elegí cómo practica.', 'I watch series with English subtitles, and I practice at a language exchange.',
     ['Mira series con subtítulos en inglés y practica en un intercambio de idiomas', 'Mira series dobladas y estudia solo', 'Da clases de inglés'], 0,
     '*English subtitles* son subtítulos en inglés, y *a language exchange*, un intercambio de idiomas.',
     '*Subtitles* son “subtítulos”.', 'Seguir practicando'),
  TF('Cambiar el idioma del celular al inglés ayuda a practicar todos los días.', True,
     'Ves palabras en inglés todo el día sin hacer nada especial: es práctica gratis.',
     'Pensá en cuántas veces por día lo usás.', 'Seguir practicando'),
  CH('¿Dónde se hace el examen gratuito *EF SET*?', ['En línea, en su página', 'Solo en una embajada', 'Solo en un instituto pago'], 0,
     'El *EF SET* se hace gratis y en línea, en efset.org.',
     'Es en línea.', 'Medir tu nivel'),
  CH('Según la tarjeta, ¿qué es lo que más mejora tu inglés?', ['Usarlo, aunque te equivoques', 'Estudiar solo la gramática', 'Esperar a no equivocarte para hablar'], 0,
     'Lo que más mejora tu inglés es usarlo. Equivocarse es parte de aprender.',
     'Animate.', 'Medir tu nivel'),
  ])

LESSONS = [L10, L11, L12]
