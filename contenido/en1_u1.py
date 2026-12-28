"""Inglés para viajar, Principiante. Unidad 1: Primeros pasos.

Las frases en inglés van en cursiva en tarjetas, consignas, explicaciones y pistas (la app las lee con voz en inglés).
En opciones, pares, renglones y textos para completar van sin formato.
Las traducciones van entre comillas “así”.
"""
from autor import *

UNIT = 'Primeros pasos'

L1 = L('en1-01', 'Saludar y despedirse',
  'Saludás según la hora del día, respondés cuando te preguntan cómo estás y te despedís de forma amable.',
  ['Hello y Hi', 'Saludos según la hora', 'Preguntar y responder cómo estás', 'Despedidas'],
  [
  C('Hola: *Hello* y *Hi*',
    'Para saludar en inglés tenés dos palabras: *Hello* y *Hi*. Las dos significan “hola”. *Hello* sirve en cualquier situación; *Hi* es más informal, como un “hola” entre amigos, aunque también se usa mucho con desconocidos.\n\n'
    'En un viaje también vas a escuchar *Hey*, que es todavía más relajado y conviene dejar para amigos.\n\n'
    '> **Idea clave:** si dudás, usá *Hello*: nunca queda mal.'),
  CH('¿Cuál de estos saludos sirve en cualquier situación, también con alguien que no conocés?',
     ['Hello', 'Hey', 'Bye', 'Thanks'], 0,
     '*Hello* es el saludo que sirve siempre. *Hey* es muy informal, *Bye* es para despedirse y *Thanks* es para agradecer.',
     'Es el primer saludo de la tarjeta.', 'Saludos'),
  LI('Escuchá el saludo y elegí cuál es.', 'Hello.', ['Hello', 'Goodbye', 'Thank you'], 0,
     'Dice *Hello*, “hola”: el saludo que sirve en cualquier situación.',
     'Es un saludo, no una despedida.', 'Saludos'),

  C('Saludos según la hora',
    'Como en castellano, en inglés también se saluda según el momento del día:\n\n'
    '- *Good morning*: “buen día”, hasta el mediodía.\n'
    '- *Good afternoon*: “buenas tardes”, desde el mediodía hasta que oscurece.\n'
    '- *Good evening*: “buenas noches”, al llegar a un lugar de noche.\n\n'
    '> **Ojo:** *Good night* también se traduce “buenas noches”, pero es para despedirse o para irse a dormir, no para saludar.'),
  CH('Llegás al hotel a las 9 de la mañana. ¿Cómo saludás en la recepción?',
     ['Good morning.', 'Good evening.', 'Good night.', 'Good afternoon.'], 0,
     'Hasta el mediodía se saluda con *Good morning*, que equivale a nuestro “buen día”.',
     '¿Qué parte del día es a las 9?', 'Saludos según la hora'),
  MA('Uní cada saludo con el momento en que se usa.',
     [['Good morning', 'A la mañana'], ['Good afternoon', 'A la tarde'], ['Good evening', 'Al llegar de noche'], ['Good night', 'Al ir a dormir']],
     '*Good morning*, *Good afternoon* y *Good evening* son saludos. *Good night* es la despedida de la noche, por ejemplo antes de ir a dormir.',
     'Hay dos que se traducen “buenas noches”: uno saluda y el otro despide.', 'Saludos según la hora'),

  C('¿Cómo estás?',
    'Después del saludo casi siempre viene la pregunta *How are you?* (“¿cómo estás?”). La respuesta más común es *I\'m fine, thank you* o *I\'m good, thanks* (“bien, gracias”). Después podés devolver la pregunta con *And you?* (“¿y vos?”).\n\n'
    'En Estados Unidos, *How are you?* muchas veces es parte del saludo y no una pregunta en serio: se espera una respuesta corta y amable, no un resumen de tu día.'),
  OR('Ordená las palabras para responder “bien, gracias”.',
     ["I'm", 'fine,', 'thank', 'you.'],
     'La respuesta empieza con *I\'m* (“estoy”), sigue con *fine* (“bien”) y termina con *thank you* (“gracias”).',
     'Empezá por “yo estoy”.', '¿Cómo estás?'),
  CH('Alguien te dice *How are you?* ¿Qué le respondés?',
     ["I'm good, thanks. And you?", 'Good night.', 'Yes, please.', 'See you later.'], 0,
     'A *How are you?* se responde cómo estás: *I\'m good, thanks*. Con *And you?* le devolvés la pregunta.',
     'Te preguntan cómo estás.', '¿Cómo estás?'),

  C('Despedirse',
    'Para despedirte, lo más común es *Goodbye* o, más corto e informal, *Bye*. Si vas a volver a ver a esa persona, podés decir *See you later* (“hasta luego”) o *See you tomorrow* (“hasta mañana”).\n\n'
    'Al irte de un negocio o del hotel, una despedida muy amable es *Have a nice day* (“que tengas un buen día”). Si te la dicen a vos, respondés *Thanks, you too* (“gracias, igualmente”).'),
  FI('Completá para decir “hasta mañana”.', ['tomorrow'], ['yesterday', 'morning'],
     '*See you tomorrow* es “hasta mañana”: literalmente, “te veo mañana”. *Tomorrow* es “mañana” como día; *morning* es “la mañana”, la parte del día.',
     '¿Cómo se dice “mañana”, el día que viene?', 'Despedidas',
     text='See you ___.'),
  DI('Completá el diálogo: te vas del hotel.',
     [('Vos', 'Goodbye.'), ('Recepcionista', 'Bye. Have a nice day.'), ('Vos', '___')],
     ['Thanks, you too.', 'Good morning.', 'How are you?'], 0,
     'A *Have a nice day* se responde *Thanks, you too*: “gracias, igualmente”. *Good morning* saluda y *How are you?* pregunta cómo está.',
     '¿Qué contestás cuando te desean un buen día?', 'Despedidas'),
  ],
  [
  CH('¿Cuál de estas palabras significa “hola”?', ['Hi', 'Bye', 'Night', 'Thanks'], 0,
     '*Hi* es “hola”, en un tono informal. *Bye* es “chau”, *night* es “noche” y *thanks* es “gracias”.',
     'Es un saludo corto, de dos letras.', 'Saludos'),
  LI('Escuchá y elegí qué quiere decir.', 'Hi.', ['Hola', 'Adiós', 'Gracias'], 0,
     '*Hi* es “hola”, en un tono informal y amable.',
     'Es la palabra más corta para saludar.', 'Saludos'),
  TF('*Good night* sirve para saludar cuando entrás a un restaurante a la noche.', False,
     'Al llegar a un lugar de noche se dice *Good evening*. *Good night* es para despedirte o para irte a dormir.',
     '¿*Good night* saluda o despide?', 'Saludos según la hora'),
  FI('Son las 8 de la noche y llegás al hotel. Completá el saludo.', ['evening'], ['night', 'morning'],
     'De noche, al llegar, se saluda con *Good evening*. *Good night* despide y *Good morning* es para la mañana.',
     'Es el saludo de la noche, no la despedida.', 'Saludos según la hora',
     text='Good ___.'),
  MA('Uní cada frase con su traducción.',
     [['How are you?', '¿Cómo estás?'], ['And you?', '¿Y vos?'], ["I'm fine, thanks.", 'Bien, gracias.'], ['See you later.', 'Hasta luego.']],
     'Son las frases de todos los días: *How are you?*, la respuesta *I\'m fine, thanks*, la pregunta de vuelta *And you?* y la despedida *See you later*.',
     'Empezá por las que reconozcas más rápido.', '¿Cómo estás?'),
  TY('Escribí en inglés la pregunta “¿cómo estás?”.', ['How are you?', 'How are you doing?'],
     'Se pregunta *How are you?* y casi siempre viene después del saludo.',
     'Son tres palabras y la primera es *How*.', '¿Cómo estás?'),
  OR('Ordená las palabras para desearle un buen día a alguien.',
     ['Have', 'a', 'nice', 'day.'],
     '*Have a nice day* es “que tengas un buen día”. En inglés el adjetivo, *nice*, va antes de la palabra que describe, *day*.',
     'El adjetivo va antes de *day*.', 'Despedidas'),
  CH('Te despedís del recepcionista y te dice *Have a nice day*. ¿Qué respondés?',
     ['Thanks, you too.', 'Good morning.', "I'm fine.", 'Hello.'], 0,
     'A *Have a nice day* se responde *Thanks, you too*: “gracias, igualmente”.',
     'Te desean un buen día. ¿Qué le deseás vos?', 'Despedidas'),
  ])


L2 = L('en1-02', 'Presentarte',
  'Decís tu nombre y de dónde sos, preguntás lo mismo y usás las formas más comunes del verbo to be.',
  ['Decir tu nombre: My name is, I am', 'Preguntar el nombre', 'Decir de dónde sos', 'Nice to meet you'],
  [
  C('Decir tu nombre',
    'Para presentarte podés decir *My name is Ana* (“mi nombre es Ana”) o, más corto, *I\'m Ana* (“soy Ana”). Las dos formas son correctas y muy usadas.\n\n'
    'Para preguntarle el nombre a alguien: *What\'s your name?* (“¿cómo te llamás?”). *What\'s* es la forma corta de *What is*.\n\n'
    '> **Ojo:** el pronombre *I* (“yo”) siempre va en mayúscula, aunque esté en el medio de la frase.'),
  CH('¿Cómo le preguntás el nombre a alguien?',
     ["What's your name?", 'How are you?', 'Where are you from?', 'My name is Ana.'], 0,
     '*What\'s your name?* es “¿cómo te llamás?”, literalmente “¿cuál es tu nombre?”.',
     'Buscá la pregunta que tiene la palabra *name*.', 'Tu nombre'),
  OR('Ordená las palabras para decir “mi nombre es Juan”.',
     ['My', 'name', 'is', 'Juan.'],
     '*My name is Juan* sigue el mismo orden que en castellano: “mi nombre es Juan”.',
     'Empezá por “mi”.', 'Tu nombre', order_ok=True),

  C('*I am*, *you are*: el verbo *to be*',
    'En inglés, *to be* es un solo verbo que cubre “ser” y “estar”. Estas son sus formas más usadas:\n\n'
    '- *I am*, o *I\'m*: “yo soy” o “yo estoy”.\n'
    '- *You are*, o *You\'re*: “vos sos” o “vos estás”.\n'
    '- *He is* y *She is*, o *He\'s* y *She\'s*: “él es” y “ella es”.\n\n'
    'En una conversación casi siempre se usan las formas cortas: *I\'m tired* (“estoy cansado”), *She\'s my friend* (“es mi amiga”).'),
  FI('Completá con la forma correcta del verbo *to be*.', ['am', 'are'], ['is'],
     'Con *I* va *am* y con *you* va *are*: *I am Ana*, *you are Tom*. *Is* es para *he* y *she*.',
     '*I* va con una forma y *you* con otra.', 'El verbo to be',
     text='I ___ Ana and you ___ Tom.'),
  MA('Uní cada forma larga con su forma corta.',
     [['I am', "I'm"], ['You are', "You're"], ['She is', "She's"], ['He is', "He's"]],
     'La forma corta junta las dos palabras y cambia una letra por un apóstrofo: *I am* queda *I\'m* y *you are* queda *you\'re*.',
     'Fijate qué letra desaparece en cada caso.', 'El verbo to be'),

  C('¿De dónde sos?',
    'Para decir de dónde sos usás *I\'m from* y el país o la ciudad: *I\'m from Argentina*, *I\'m from Rosario*.\n\n'
    'Para preguntar: *Where are you from?* (“¿de dónde sos?”). Fijate que *from* queda al final de la pregunta.\n\n'
    'También podés decir tu nacionalidad: *I\'m Argentinian* (“soy argentino” o “soy argentina”). En inglés las nacionalidades se escriben con mayúscula.'),
  OR('Ordená las palabras para preguntar “¿de dónde sos?”.',
     ['Where', 'are', 'you', 'from?'],
     'La pregunta empieza con *Where* (“dónde”), sigue con *are you* y termina con *from*.',
     '*From* va al final.', 'De dónde sos'),
  LI('Escuchá la pregunta y elegí qué significa.', 'Where are you from?', ['¿De dónde sos?', '¿Dónde estás?', '¿Cómo te llamás?'], 0,
     '*Where are you from?* pregunta de dónde sos. Sin *from* al final, *Where are you?* sería “¿dónde estás?”.',
     'Fijate en la última palabra: *from*.', 'De dónde sos'),

  C('Mucho gusto',
    'Cuando conocés a alguien, después de decir los nombres se dice *Nice to meet you* (“mucho gusto”). La otra persona suele responder *Nice to meet you too* (“igualmente”).\n\n'
    'Una presentación completa puede ser así:\n\n'
    '- *Hi, I\'m Ana. I\'m from Argentina.*\n'
    '- *Hi, Ana. I\'m Tom. Nice to meet you.*\n'
    '- *Nice to meet you too.*'),
  FI('Completá la respuesta de Tom.', ['too'], ['to', 'two'],
     '*Too* significa “también”: *Nice to meet you too* es “igualmente”. *To* y *two* (“dos”) suenan igual, pero se escriben distinto y significan otra cosa.',
     'Las tres palabras suenan igual. ¿Cuál quiere decir “también”?', 'Mucho gusto',
     text='Ana: Nice to meet you. Tom: Nice to meet you ___.'),
  DI('Completá la charla con Emma.',
     [('Emma', "Hi, I'm Emma. I'm from the UK."), ('Vos', '___'), ('Emma', 'Nice to meet you too.')],
     ["Hi, Emma. I'm Juan. Nice to meet you.", 'Where are you from?', 'Good night, Emma.'], 0,
     'Emma responde *Nice to meet you too*, así que antes le dijiste *Nice to meet you*. Preguntarle de dónde es no tiene sentido: ya te lo dijo.',
     'Mirá qué contesta Emma después.', 'Mucho gusto'),
  ],
  [
  TF('*What\'s* es la forma corta de *What is*.', True,
     '*What\'s your name?* es lo mismo que *What is your name?*, dicho más corto.',
     'Pensá en *I\'m*, que viene de *I am*.', 'Tu nombre'),
  FI('Completá para preguntarle el nombre a alguien.', ['name'], ['from', 'names'],
     '*What\'s your name?* pregunta por un solo nombre, el de la persona: va *name*, sin la *s*.',
     'Es la palabra que significa “nombre”.', 'Tu nombre',
     text="What's your ___?"),
  TY('Escribí en inglés “estoy cansado”.', ["I'm tired.", 'I am tired.'],
     "El verbo *to be* cubre “ser” y “estar”: “estoy cansado” es *I'm tired*, con la forma corta de *I am*.",
     "Empezá con *I'm*.", 'El verbo to be'),
  FI('Completá con *am* o *is*.', ['am', 'is'], ['are'],
     'Con *I* va *am*, y con una persona de la que hablás, como Emma, va *is*: *Emma is from the UK*.',
     'Emma es ella: *she*.', 'El verbo to be',
     text='I ___ from Peru. Emma ___ from the UK.'),
  CH('¿Qué quiere decir *I\'m from Mendoza* en castellano?',
     ['Soy de Mendoza.', 'Estoy en Mendoza.', 'Voy a Mendoza.', 'Me gusta Mendoza.'], 0,
     '*I\'m from* es “soy de”: la frase dice de dónde sos.',
     '*From* indica el origen.', 'De dónde sos'),
  MA('Uní cada pregunta con su respuesta.',
     [["What's your name?", "I'm Emma."], ['Where are you from?', "I'm from the UK."], ['How are you?', "I'm fine, thanks."]],
     'A *What\'s your name?* respondés con tu nombre, a *Where are you from?* con tu país o ciudad, y a *How are you?* con cómo estás.',
     'Fijate qué pide cada pregunta: un nombre, un lugar o un estado.', 'Presentarte'),
  OR('Ordená las palabras para responder “igualmente” cuando te dicen mucho gusto.',
     ['Nice', 'to', 'meet', 'you', 'too.'],
     'Se repite *Nice to meet you* y se agrega *too*, “también”, al final.',
     '*Too* va al final.', 'Mucho gusto'),
  LI('Escuchá y elegí qué significa.', 'Nice to meet you too.', ['Igualmente.', 'Mucho gusto.', 'De nada.'], 0,
     'Con *too* al final, *Nice to meet you too* es “igualmente”: la respuesta a *Nice to meet you*.',
     'Prestá atención a la última palabra.', 'Mucho gusto'),
  ])


L3 = L('en1-03', 'Por favor, gracias y pedir ayuda',
  'Usás las palabras de cortesía y las frases para cuando no entendés: pedir que repitan, que hablen más despacio o que te ayuden.',
  ['Please y thank you', 'Excuse me y sorry', 'Cuando no entendés', 'Pedir ayuda'],
  [
  C('*Please* y *thank you*',
    '*Please* (“por favor”) y *thank you* (“gracias”) son las palabras que más vas a usar. *Please* suele ir al final del pedido: *A coffee, please* (“un café, por favor”).\n\n'
    'Para agradecer: *Thank you* o, más informal, *Thanks*. Para agradecer mucho: *Thank you very much* o *Thanks a lot*.\n\n'
    'Cuando te agradecen, respondés *You\'re welcome* (“de nada”). También vas a escuchar *No problem* o *Sure*.'),
  MA('Uní cada palabra de cortesía con su significado.',
     [['Please', 'Por favor'], ['Thank you', 'Gracias'], ["You're welcome", 'De nada'], ['Thanks a lot', 'Muchas gracias']],
     'Son las cuatro frases de cortesía básicas: pedir, agradecer, agradecer mucho y responder a un agradecimiento.',
     'Empezá por la que ya conocés seguro.', 'Cortesía'),
  CH('Alguien te dice *Thank you*. ¿Qué respondés?',
     ["You're welcome.", 'Please.', 'Hello.', 'Good morning.'], 0,
     'A *Thank you* se responde *You\'re welcome*, “de nada”.',
     'Te dieron las gracias.', 'Cortesía'),

  C('*Excuse me* y *sorry*',
    '*Excuse me* (“disculpe” o “permiso”) sirve para llamar la atención de alguien antes de preguntar algo, o para pedir permiso para pasar.\n\n'
    '*Sorry* (“perdón”) es para disculparte cuando hiciste algo mal, como chocarte con alguien o llegar tarde.\n\n'
    '> **Ejemplo:** para preguntarle algo a una persona en la calle, empezás con *Excuse me*. Si le pisás el pie sin querer, decís *Sorry*.'),
  CH('Querés preguntarle algo a una persona que no conocés en la calle. ¿Cómo empezás?',
     ['Excuse me.', 'Thank you.', "You're welcome.", 'See you later.'], 0,
     '*Excuse me* llama la atención de alguien de forma amable, antes de la pregunta.',
     'Es como “disculpe” en castellano.', 'Excuse me y sorry'),
  LI('Escuchá y elegí en qué situación se dice.', 'Sorry.',
     ['Cuando te chocás con alguien sin querer', 'Cuando alguien te da las gracias', 'Cuando saludás a la mañana'], 0,
     '*Sorry* es “perdón”: sirve para disculparte, por ejemplo si te chocás con alguien o llegás tarde.',
     '¿Es para saludar, para agradecer o para disculparte?', 'Excuse me y sorry'),

  C('Cuando no entendés',
    'No entender es normal, y hay frases para eso:\n\n'
    '- *Sorry, I don\'t understand* (“perdón, no entiendo”).\n'
    '- *Can you repeat that, please?* (“¿podés repetir, por favor?”).\n'
    '- *Can you speak more slowly, please?* (“¿podés hablar más despacio, por favor?”).\n\n'
    'También podés decir solo *Sorry?* o *Pardon?* con tono de pregunta, para que te repitan lo último.'),
  OR('Ordená las palabras para pedir que te repitan algo.',
     ['Can', 'you', 'repeat', 'that,', 'please?'],
     '*Can you repeat that, please?* es “¿podés repetir eso, por favor?”. La pregunta empieza con *Can you*.',
     'Las preguntas para pedir algo empiezan con *Can you*.', 'Cuando no entendés'),
  FI('Completá para pedir que te hablen más despacio.', ['slowly'], ['quickly', 'fast'],
     '*Slowly* es “despacio”. *Quickly* y *fast* significan “rápido”: justo lo contrario de lo que necesitás.',
     'Buscá la palabra que significa “despacio”.', 'Cuando no entendés',
     text='Can you speak more ___, please?'),

  C('Pedir ayuda',
    'Para pedir ayuda de forma amable: *Can you help me, please?* (“¿me podés ayudar, por favor?”).\n\n'
    'Si preferís hablar en castellano, podés preguntar *Do you speak Spanish?* (“¿hablás castellano?”). Y para avisar que tu inglés es básico: *I speak a little English* (“hablo un poco de inglés”).\n\n'
    '> **Idea clave:** con *Excuse me* al principio y *please* al final, casi cualquier pedido suena amable.'),
  CH('¿Cómo preguntás si alguien habla castellano?',
     ['Do you speak Spanish?', 'Are you Spanish?', 'Do you Spanish?', 'Speak you Spanish?'], 0,
     '*Do you speak Spanish?* pregunta si la persona habla castellano. *Are you Spanish?* pregunta otra cosa: si es de España.',
     'La pregunta necesita el verbo *speak*, “hablar”.', 'Pedir ayuda'),
  DI('Completá el diálogo en la calle.',
     [('Vos', 'Excuse me. Do you speak Spanish?'), ('Señora', 'No, sorry.'), ('Vos', '___'), ('Señora', 'Sure.')],
     ['OK. I speak a little English. Can you help me, please?', "You're welcome.", 'Nice to meet you too.'], 0,
     'Como ella no habla castellano, seguís en inglés: avisás que hablás un poco y pedís ayuda con *please*. Ella responde *Sure*, “claro”.',
     'Ella contesta *Sure*: ¿qué le pediste?', 'Pedir ayuda'),
  ],
  [
  FI('Completá para responder “de nada”.', ['welcome'], ['please', 'sorry'],
     '*You\'re welcome* es “de nada”. Con *please* o *sorry* la frase no tiene sentido como respuesta.',
     'Es la palabra que también se usa para dar la bienvenida.', 'Cortesía',
     text="You're ___."),
  MA('Uní cada situación con lo que decís.',
     [['Pasar entre la gente', 'Excuse me.'], ['Llegar tarde', 'Sorry.'], ['Recibir ayuda', 'Thank you.'], ['Recibir un agradecimiento', "You're welcome."]],
     '*Excuse me* pide permiso, *Sorry* pide perdón, *Thank you* agradece y *You\'re welcome* responde a un agradecimiento.',
     'Pensá qué dirías en castellano en cada caso.', 'Cortesía'),
  TY('Llegás tarde a un tour y el guía te estaba esperando. Escribí en inglés cómo te disculpás.',
     ['Sorry.', "I'm sorry.", "Sorry, I'm late.", "I'm sorry, I'm late."],
     'Para disculparte se usa *Sorry*, “perdón”. *Excuse me* es para pedir permiso o llamar la atención.',
     'Es la palabra para pedir perdón.', 'Excuse me y sorry'),
  TF('*Excuse me* sirve para llamar la atención de alguien antes de hacerle una pregunta.', True,
     'Es la forma amable de empezar una pregunta, como en *Excuse me, can you help me?* (“disculpe, ¿me puede ayudar?”).',
     'Es como “disculpe”.', 'Excuse me y sorry'),
  CH('No entendiste lo que te dijeron. ¿Qué frase usás?',
     ["Sorry, I don't understand.", "You're welcome.", 'Nice to meet you.', 'Have a nice day.'], 0,
     '*Sorry, I don\'t understand* es “perdón, no entiendo”. Después podés pedir que te repitan.',
     'Buscá la frase con *understand*, “entender”.', 'Cuando no entendés'),
  LI('Escuchá y elegí qué te piden.', 'Can you repeat that, please?',
     ['Que repitas lo que dijiste', 'Que hables más despacio', 'Que los ayudes'], 0,
     '*Can you repeat that, please?* es “¿podés repetir, por favor?”. Hablar más despacio sería *speak more slowly*.',
     '*Repeat* se parece a una palabra en castellano.', 'Cuando no entendés'),
  OR('Ordená las palabras para pedir ayuda.',
     ['Can', 'you', 'help', 'me,', 'please?'],
     '*Can you help me, please?* es “¿me podés ayudar, por favor?”. Como otros pedidos, empieza con *Can you*.',
     'Empezá con *Can you*.', 'Pedir ayuda'),
  FI('Completá para decir que hablás un poco de inglés.', ['little'], ['few', 'lot'],
     '*A little* es “un poco”. *A lot* sería “mucho”, y le faltaría *of*: *a lot of English*. *A few* se usa con cosas que se cuentan, como *a few days*.',
     'Es la palabra que también significa “chico” o “pequeño”.', 'Pedir ayuda',
     text='I speak a ___ English.'),
  ])

LESSONS = [L1, L2, L3]
