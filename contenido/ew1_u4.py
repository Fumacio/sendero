"""Inglés para el trabajo, Principiante. Unidad 4: Hablar con soltura.

La charla informal, las videollamadas y un repaso con una entrevista corta.
"""
from autor import *

UNIT = 'Hablar con soltura'

L10 = L('ew1-10', 'Charla informal con colegas',
  'Hacés charla informal con tus colegas: el fin de semana, el tiempo, los planes, y cerrás la conversación sin que quede incómodo.',
  ['Cómo te fue el fin de semana', 'El tiempo y cómo va la semana', 'Planes y gustos', 'Cerrar la charla'],
  [
  C('Cómo te fue el fin de semana',
    'El lunes, la pregunta de siempre es *How was your weekend?* (“¿cómo te fue el fin de semana?”). Se responde corto y se devuelve la pregunta:\n\n'
    '- *It was great, thanks. I went to the beach*: “muy bien, gracias, fui a la playa”;\n'
    '- *It was quiet. I stayed at home*: “tranquilo, me quedé en casa”;\n'
    '- *And you? Did you do anything fun?*: “¿y vos, hiciste algo divertido?”.\n\n'
    'Como habla del pasado, los verbos van en pasado: *went*, *stayed*, *did*.'),
  CH('Un colega te pregunta *How was your weekend?* ¿Qué le respondés?', ['It was great, thanks. And you?', "I'm a developer.", "It's on Monday.", 'Yes, I do.'], 0,
     'Te pregunta cómo te fue: respondés *It was great* y le devolvés la pregunta con *And you?*, “¿y vos?”.',
     'Te preguntan cómo estuvo tu fin de semana.', 'Cómo te fue el fin de semana'),
  LI('Escuchá y elegí qué hizo el fin de semana.', 'It was quiet. I stayed at home.', ['Se quedó en casa.', 'Fue a la playa.', 'Trabajó todo el fin de semana.'], 0,
     '*I stayed at home* es “me quedé en casa”, y *quiet* es tranquilo.',
     '*Home* es casa.', 'Cómo te fue el fin de semana'),

  C('El tiempo y cómo va la semana',
    'Dos temas que nunca fallan:\n\n'
    '- el tiempo: *It\'s so hot today* (“qué calor hace hoy”), *It\'s raining again* (“otra vez llueve”);\n'
    '- cómo va la semana: *How\'s your week going?* (“¿cómo viene tu semana?”), *It\'s been really busy* (“viene muy cargada”).\n\n'
    'Para sumarte a lo que dice el otro: *I know, right?* (“tal cual”) o *Me too* (“yo también”).'),
  FI('Completá: “otra vez llueve”.', ['raining'], ['rain', 'rained'],
     'Para algo que pasa ahora se usa *is* con el verbo terminado en *ing*: *It\'s raining again*.',
     'Está pasando ahora: el verbo termina en *ing*.', 'El tiempo', text="It's ___ again."),
  DI('Completá el diálogo: en la cocina de la oficina.',
     [('Colega', "How's your week going?"), ('Vos', '___')],
     ["It's been really busy. And yours?", 'I work from nine to six.', "It's Tuesday."], 0,
     'Te pregunta cómo viene tu semana: *It\'s been really busy*, y devolvés la pregunta con *And yours?*, “¿y la tuya?”.',
     'Te preguntan cómo viene la semana.', 'Cómo va la semana'),

  C('Planes y gustos',
    'Para hablar de planes se usa *going to*: *What are you going to do this weekend?* (“¿qué vas a hacer este fin de semana?”). Respuesta: *I\'m going to visit my parents* (“voy a visitar a mis viejos”).\n\n'
    'Para gustos: *I love football* (“me encanta el fútbol”), *I\'m into cooking* (“me copa cocinar”). Y para preguntar: *What do you like to do in your free time?*'),
  OR('Ordená las palabras: “voy a visitar a mis padres”.', ["I'm", 'going', 'to', 'visit', 'my', 'parents.'],
     '*I\'m going to visit my parents*: *going to* anuncia un plan.',
     'Empieza con *I\'m going to*.', 'Planes y gustos'),
  CH('Un colega te pregunta *What are you going to do this weekend?* ¿Qué quiere saber?', ['Qué vas a hacer este fin de semana.', 'Qué hiciste el fin de semana pasado.', 'Adónde vas todos los fines de semana.', 'Si trabajás los fines de semana.'], 0,
     '*Going to* habla de planes: quiere saber qué vas a hacer este fin de semana.',
     '*Going to* habla del futuro.', 'Planes y gustos'),

  C('Cerrar la charla',
    'Para volver al trabajo sin cortar en seco:\n\n'
    '- *Well, I should get back to work*: “bueno, tengo que volver al trabajo”;\n'
    '- *Anyway, nice talking to you*: “en fin, un gusto charlar”;\n'
    '- *See you later* o *Catch you later*: “nos vemos”.\n\n'
    '*Well* y *Anyway* avisan que la charla se termina.'),
  TY('Escribí en inglés: “bueno, tengo que volver al trabajo”.',
     ['Well, I should get back to work', 'Well, I have to get back to work', 'Well, I need to get back to work', 'I should get back to work', 'I have to get back to work', 'I need to get back to work', 'Well, I have to go back to work', 'I have to go back to work'],
     '*Well, I should get back to work*: *get back* es volver.',
     'Volver es *get back*.', 'Cerrar la charla'),
  MA('Uní cada frase para cerrar una charla con su traducción.', [['Nice talking to you.', 'Un gusto charlar.'], ['Catch you later.', 'Nos vemos.'], ['I know, right?', 'Tal cual.']],
     '*Nice talking to you* y *Catch you later* cierran la charla; *I know, right?* te suma a lo que dice el otro.',
     'Empezá por la más corta.', 'Cerrar la charla'),
  ],
  [
  LI('Escuchá y elegí qué te preguntan.', 'Did you do anything fun?', ['¿Hiciste algo divertido?', '¿Qué vas a hacer?', '¿Te divertís en el trabajo?'], 0,
     '*Did you do anything fun?* es “¿hiciste algo divertido?”: habla del pasado.',
     '*Did* marca el pasado.', 'Cómo te fue el fin de semana'),
  CH('Un lunes, ¿qué le preguntás a un colega para empezar a charlar?', ['How was your weekend?', 'What do you do?', 'Where is the printer?', 'Can I leave a message?'], 0,
     'El lunes, *How was your weekend?* es la pregunta de siempre.',
     'Pensá en lo que pasó el sábado y el domingo.', 'Cómo te fue el fin de semana'),
  FI('Completá: “fui a la playa”.', ['went'], ['go', 'gone'],
     'El pasado de *go* es *went*: *I went to the beach*. *Gone* se usa con *have*, como en *I have gone*.',
     'Es un pasado irregular.', 'Cómo te fue el fin de semana', text='I ___ to the beach.'),
  TF('*Anyway, nice talking to you.* sirve para cerrar una charla de forma amable.', True,
     '*Anyway* avisa que se termina la charla, y *nice talking to you* es “un gusto charlar”.',
     '*Anyway* es “en fin”.', 'Cerrar la charla'),
  DI('Completá el diálogo: un colega comenta el clima.',
     [('Colega', "It's so hot today."), ('Vos', '___')],
     ['I know, right?', "I'm going to visit my parents.", 'Nice to meet you.'], 0,
     'Para sumarte a lo que dice, *I know, right?* es “tal cual”.',
     'Estás de acuerdo con tu colega.', 'El tiempo'),
  TY('Escribí en inglés: “¿cómo te fue el fin de semana?”.', ['How was your weekend'],
     '*How was your weekend?*: *was* es el pasado de *is*.',
     'Empieza con *How was*.', 'Cómo te fue el fin de semana'),
  MA('Uní cada pregunta con su tema.', [['How was your weekend?', 'Lo que hiciste.'], ["How's your week going?", 'Cómo viene la semana.'], ['What are you going to do?', 'Tus planes.']],
     '*How was* pregunta por el pasado, *How\'s your week going?* por ahora y *going to* por los planes.',
     'Fijate en el tiempo del verbo.', 'Charla informal'),
  OR('Ordená las palabras: “me encanta cocinar”.', ['I', 'love', 'cooking.'],
     '*I love cooking*: después de *love* el verbo suele ir con *ing*.',
     'Empieza con *I*.', 'Planes y gustos'),
  ])

L11 = L('ew1-11', 'Videollamadas sin problemas',
  'Empezás y terminás una videollamada, resolvés los problemas de conexión y de audio, y pedís la palabra de forma amable.',
  ['Empezar la llamada', 'Problemas de audio y conexión', 'Pedir la palabra', 'Terminar la llamada'],
  [
  C('Empezar la llamada',
    'Al entrar a una videollamada:\n\n'
    '- *Can everyone hear me?*: “¿me escuchan todos?”;\n'
    '- *Can you see my screen?*: “¿ven mi pantalla?”;\n'
    '- *Let\'s wait a few minutes for the others*: “esperemos unos minutos a los demás”.\n\n'
    'Para empezar: *OK, let\'s get started* (“bueno, empecemos”).'),
  CH('Entrás a una videollamada y querés saber si te escuchan. ¿Qué decís?', ['Can everyone hear me?', 'Can everyone see me?', 'Is everyone here?', 'Can I hear everyone?'], 0,
     '*Hear* es escuchar: *Can everyone hear me?* pregunta si te escuchan todos.',
     'Escuchar es *hear*.', 'Empezar la llamada'),
  LI('Escuchá y elegí qué te preguntan.', 'Can you see my screen?', ['¿Ves mi pantalla?', '¿Me escuchás?', '¿Me ves?'], 0,
     '*Screen* es pantalla: pregunta si ves lo que está compartiendo.',
     '*Screen* es pantalla.', 'Empezar la llamada'),

  C('Problemas de audio y conexión',
    'Los problemas más comunes, y cómo decirlos:\n\n'
    '- *You\'re on mute*: “tenés el micrófono apagado”;\n'
    '- *You\'re breaking up*: “se te corta”;\n'
    '- *Sorry, my internet is slow*: “perdón, me anda lenta la conexión”;\n'
    '- *Can you turn on your camera?*: “¿podés prender la cámara?”.\n\n'
    'Si no escuchaste: *Sorry, you froze. Could you say that again?* (“perdón, te congelaste, ¿lo podés repetir?”).'),
  DI('Completá el diálogo: un colega habla, pero no se escucha nada.',
     [('Vos', "Sorry, Tom, I think you're on mute."), ('Tom', '___')],
     ['Oh, sorry. Can you hear me now?', "Yes, I'm on mute.", 'Nice to meet you.'], 0,
     'Prende el micrófono y pregunta *Can you hear me now?*, “¿ahora me escuchan?”.',
     'Tom acaba de prender el micrófono.', 'Problemas de audio y conexión'),
  MA('Uní cada problema de la llamada con su traducción.', [["You're on mute.", 'Tenés el micrófono apagado.'], ["You're breaking up.", 'Se te corta.'], ['You froze.', 'Te congelaste.']],
     '*Mute* es silenciado, *breaking up* es cortarse y *froze* es congelarse.',
     'Empezá por la del micrófono.', 'Problemas de audio y conexión'),

  C('Pedir la palabra',
    'En una videollamada conviene pedir la palabra en lugar de interrumpir:\n\n'
    '- *Can I add something?*: “¿puedo agregar algo?”;\n'
    '- *Sorry to interrupt, but...*: “perdón que interrumpa, pero…”;\n'
    '- *Go ahead*: “dale, adelante”, para darle la palabra a otro.\n\n'
    'Si dos hablan a la vez: *Sorry, you go first* (“perdón, hablá vos primero”).'),
  OR('Ordená las palabras: “¿puedo agregar algo?”.', ['Can', 'I', 'add', 'something?'],
     '*Can I add something?*: *add* es agregar.',
     'Empieza con *Can I*.', 'Pedir la palabra'),
  CH('Empezaste a hablar al mismo tiempo que una colega. ¿Qué le decís?', ['Sorry, you go first.', 'Go home.', "I'm on mute.", 'See you later.'], 0,
     '*Sorry, you go first* le da la palabra a ella: “perdón, hablá vos primero”.',
     'Le cedés el turno.', 'Pedir la palabra'),

  C('Terminar la llamada',
    'Para cerrar la reunión:\n\n'
    '- *I think that\'s everything for today*: “creo que eso es todo por hoy”;\n'
    '- *I\'ll send a summary by email*: “mando un resumen por correo”;\n'
    '- *Thanks, everyone. Have a good day*: “gracias a todos, que tengan un buen día”.\n\n'
    'Si te tenés que ir antes: *Sorry, I have to leave early* (“perdón, me tengo que ir antes”).'),
  TY('Escribí en inglés: “gracias a todos”.', ['Thanks, everyone', 'Thank you, everyone', 'Thanks everyone', 'Thank you everyone', 'Thank you all', 'Thanks all', 'Thanks, all'],
     '*Thanks, everyone*: *everyone* es todos.',
     'Todos es *everyone*.', 'Terminar la llamada'),
  FI('Completá: “perdón, me tengo que ir antes”.', ['leave'], ['live', 'left'],
     'Irse es *leave*: *I have to leave early*. *Live* es vivir, y *left* es el pasado.',
     'Irse se dice *leave*.', 'Terminar la llamada', text='Sorry, I have to ___ early.'),
  ],
  [
  LI('Escuchá y elegí qué te dicen.', "You're breaking up.", ['Se te corta.', 'Tenés el micrófono apagado.', 'Ya terminamos.'], 0,
     '*Breaking up* es cortarse: no se te escucha bien.',
     'Es un problema de conexión.', 'Problemas de audio y conexión'),
  CH('¿Cómo le pedís a alguien que prenda la cámara?', ['Can you turn on your camera?', 'Can you turn off your camera?', 'Can you see my camera?', 'Can you mute your camera?'], 0,
     'Prender es *turn on*; *turn off* es apagar.',
     'Prender se dice *turn on*.', 'Problemas de audio y conexión'),
  FI('Completá: “bueno, empecemos”.', ['started'], ['start', 'starting'],
     'La frase hecha es *Let\'s get started*, con *started*.',
     'Es una frase hecha con *get*.', 'Empezar la llamada', text="OK, let's get ___."),
  TF('*Go ahead.* se usa para darle la palabra a otra persona.', True,
     '*Go ahead* es “dale, adelante”: invita al otro a hablar.',
     '*Ahead* es adelante.', 'Pedir la palabra'),
  DI('Completá el diálogo: se congeló la imagen de tu jefa.',
     [('Vos', 'Sorry, you froze. Could you say that again?'), ('Jefa', '___')],
     ['Sure. I said the report is ready.', 'Yes, I froze the report.', 'Go home.'], 0,
     'Le pediste que repita, así que vuelve a decirlo: *Sure. I said...*, “claro, dije…”.',
     'Tiene que repetir lo que dijo.', 'Problemas de audio y conexión'),
  TY('Escribí en inglés: “¿me escuchan?”.', ['Can you hear me', 'Can everyone hear me', 'Can you all hear me'],
     '*Can you hear me?*: *hear* es escuchar.',
     'Escuchar es *hear*.', 'Empezar la llamada'),
  MA('Uní cada frase con el momento de la llamada.', [["Let's get started.", 'Al empezar.'], ['Can I add something?', 'Para pedir la palabra.'], ["That's everything for today.", 'Al terminar.']],
     'La llamada empieza con *Let\'s get started*, en el medio pedís la palabra y termina con *That\'s everything for today*.',
     'Empezá por la que termina.', 'Videollamadas'),
  OR('Ordená las palabras: “perdón, me anda lenta la conexión”.', ['Sorry,', 'my', 'internet', 'is', 'slow.'],
     '*Sorry, my internet is slow*: *slow* es lento.',
     'Empieza con *Sorry*.', 'Problemas de audio y conexión'),
  ])

L12 = L('ew1-12', 'Repaso: una primera entrevista corta',
  'Usás todo lo del nivel en una entrevista corta: te presentás, contás tu experiencia y tus puntos fuertes, y hacés tus preguntas.',
  ['Saludar y presentarte', 'Tu experiencia', 'Tus puntos fuertes', 'Tus preguntas y el cierre'],
  [
  C('Saludar y presentarte',
    'Una entrevista empieza como cualquier presentación: *Nice to meet you*. La primera pregunta suele ser *Tell me about yourself* (“contame sobre vos”).\n\n'
    'Respondé en tres frases: quién sos, qué hacés y qué buscás. Por ejemplo: *I\'m Laura. I work in customer service. I\'m looking for a job in sales.* (“soy Laura, trabajo en atención al cliente y busco trabajo en ventas”).'),
  CH('El entrevistador te dice *Tell me about yourself*. ¿Cómo empezás?', ["I'm Laura. I work in customer service.", "I'm fine, thanks.", 'Yes, I do.', 'Nice to see you again.'], 0,
     '*Tell me about yourself* pide que te presentes: quién sos y qué hacés.',
     'Te piden que hables de vos.', 'Saludar y presentarte'),
  LI('Escuchá y elegí qué busca.', "I'm looking for a job in sales.", ['Trabajo en ventas', 'Trabajo en sistemas', 'Un curso de ventas'], 0,
     '*I\'m looking for a job in sales* es “busco trabajo en ventas”.',
     '*Looking for* es buscar.', 'Saludar y presentarte'),

  C('Tu experiencia',
    'Para contar tu experiencia:\n\n'
    '- *I have two years of experience in sales*: “tengo dos años de experiencia en ventas”;\n'
    '- *I worked at a bank for three years*: “trabajé tres años en un banco”, un trabajo que ya terminó;\n'
    '- *I\'m responsible for the social media accounts*: “estoy a cargo de las redes sociales”.\n\n'
    'Con *for* decís cuánto tiempo: *for two years*.'),
  FI('Completá: “tengo tres años de experiencia”.', ['experience'], ['experiences', 'experiment'],
     'Experiencia laboral es *experience*, sin *s*: *three years of experience*.',
     'Va en singular.', 'Tu experiencia', text='I have three years of ___.'),
  DI('Completá el diálogo de la entrevista.',
     [('Entrevistadora', 'Do you have any experience in customer service?'), ('Vos', '___')],
     ['Yes, I worked at a call center for two years.', 'Yes, I am customer service.', 'No, thanks. I can manage.'], 0,
     'Respondés que sí y contás dónde y cuánto tiempo: *I worked at a call center for two years*.',
     'Contá dónde trabajaste y cuánto tiempo.', 'Tu experiencia'),

  C('Tus puntos fuertes',
    'La pregunta *What are your strengths?* pide tus puntos fuertes. Algunas respuestas:\n\n'
    '- *I\'m organized*: “soy ordenado”;\n'
    '- *I\'m a fast learner*: “aprendo rápido”;\n'
    '- *I work well in a team*: “trabajo bien en equipo”;\n'
    '- *I\'m good with people*: “me llevo bien con la gente”.\n\n'
    'Sumá un ejemplo corto para que te crean: *I\'m organized. I plan my week every Monday.*'),
  CL('Clasificá cada frase: ¿habla de tu experiencia o de tus puntos fuertes?', ['Experiencia', 'Puntos fuertes'],
     [('I worked at a bank for three years.', 0), ("I'm a fast learner.", 1), ('I have two years of experience in sales.', 0), ('I work well in a team.', 1), ("I'm organized.", 1)],
     'La experiencia cuenta dónde y cuánto trabajaste; los puntos fuertes, cómo sos para trabajar.',
     '¿Cuenta un trabajo o cómo sos?', 'Experiencia y puntos fuertes'),
  TY('Escribí en inglés: “trabajo bien en equipo”.', ['I work well in a team', 'I work well in teams', 'I work well with a team', 'I work well with others'],
     '*I work well in a team*: *well* es bien y *team* es equipo.',
     'Bien, para un verbo, es *well*.', 'Tus puntos fuertes'),

  C('Tus preguntas y el cierre',
    'Al final te van a preguntar *Do you have any questions?* (“¿tenés alguna pregunta?”). Siempre conviene tener una:\n\n'
    '- *What does a typical day look like?*: “¿cómo es un día normal?”;\n'
    '- *What are the next steps?*: “¿cuáles son los próximos pasos?”.\n\n'
    'Para cerrar: *Thank you for your time* (“gracias por su tiempo”) y *I look forward to hearing from you*.'),
  OR('Ordená las palabras: “¿cuáles son los próximos pasos?”.', ['What', 'are', 'the', 'next', 'steps?'],
     '*What are the next steps?*: *next* es próximo y *steps* es pasos.',
     'Empieza con *What are*.', 'Tus preguntas y el cierre'),
  MA('Uní cada pregunta de la entrevista con su traducción.', [['Tell me about yourself.', 'Contame sobre vos.'], ['What are your strengths?', '¿Cuáles son tus puntos fuertes?'], ['Do you have any questions?', '¿Tenés alguna pregunta?']],
     'Son tres preguntas que aparecen en casi todas las entrevistas.',
     'Empezá por la que pide que te presentes.', 'La entrevista'),
  ],
  [
  LI('Escuchá y elegí qué te preguntan.', 'What are your strengths?', ['¿Cuáles son tus puntos fuertes?', '¿Cuánto querés ganar?', '¿Dónde trabajás?'], 0,
     '*Strengths* son tus puntos fuertes.',
     '*Strong* es fuerte.', 'Tus puntos fuertes'),
  CH('¿Qué significa *I\'m a fast learner*?', ['Aprendo rápido.', 'Trabajo rápido.', 'Soy profesor.', 'Leo rápido.'], 0,
     '*Learner* es quien aprende, y *fast* es rápido: “aprendo rápido”.',
     '*Learn* es aprender.', 'Tus puntos fuertes'),
  FI('Completá: “trabajé en un banco durante tres años”.', ['for'], ['since', 'during'],
     'Para decir cuánto tiempo se usa *for*: *for three years*.',
     'Es la palabra que va antes de una cantidad de tiempo.', 'Tu experiencia', text='I worked at a bank ___ three years.'),
  TF('Al final de una entrevista conviene tener al menos una pregunta para hacer.', True,
     'Hacer una pregunta muestra interés. Por ejemplo, *What are the next steps?* pregunta cuáles son los próximos pasos.',
     'Pensá qué muestra una buena pregunta.', 'Tus preguntas y el cierre'),
  DI('Completá el cierre de la entrevista.',
     [('Entrevistador', 'Thank you for coming today.'), ('Vos', '___')],
     ['Thank you for your time. I look forward to hearing from you.', 'You are welcome to my house.', 'Could you help me with this report?'], 0,
     'Agradecés el tiempo y decís que esperás su respuesta.',
     'Es el final de la entrevista.', 'Tus preguntas y el cierre'),
  TY('Escribí en inglés: “gracias por su tiempo”.', ['Thank you for your time', 'Thanks for your time'],
     '*Thank you for your time*: así se cierra una entrevista.',
     'Tiempo es *time*.', 'Tus preguntas y el cierre'),
  MA('Uní cada frase sobre vos con su traducción.', [["I'm organized.", 'Soy ordenado.'], ["I'm good with people.", 'Me llevo bien con la gente.'], ["I'm looking for a job.", 'Busco trabajo.']],
     '*Organized* es ordenado, *good with people* es llevarse bien con la gente y *looking for* es buscar.',
     'Empezá por *looking for*.', 'La entrevista'),
  OR('Ordená las palabras: “tengo dos años de experiencia”.', ['I', 'have', 'two', 'years', 'of', 'experience.'],
     '*I have two years of experience*: en inglés la experiencia se tiene, con *have*.',
     'Empieza con *I have*.', 'Tu experiencia'),
  ])

LESSONS = [L10, L11, L12]
