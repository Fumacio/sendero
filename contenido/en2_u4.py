"""Inglés para viajar, Intermedio. Unidad 4: Charlas y tiempo libre.

Las frases en inglés van en cursiva en tarjetas, consignas, explicaciones y pistas (la app las lee con voz en inglés).
En opciones, pares, renglones y textos para completar van sin formato.
Las traducciones van entre comillas “así”.
"""
from autor import *

UNIT = 'Charlas y tiempo libre'

L10 = L('en2-10', 'Charlar con desconocidos',
  'Charlás con gente que conocés en el viaje: de dónde son, a qué se dedican, cómo seguir la charla y cómo despedirte.',
  ['De dónde sos y a qué te dedicás', 'Tu primera vez', 'Preguntas para seguir la charla', 'Despedirte bien'],
  [
  C('De dónde sos y a qué te dedicás',
    'Las charlas con desconocidos casi siempre empiezan igual:\n\n'
    "- *Where are you from?* Respondés, por ejemplo, *I'm from Córdoba, in Argentina*.\n"
    '- *What do you do?* (“¿a qué te dedicás?”). No pregunta qué estás haciendo ahora, sino tu trabajo.\n\n'
    "Para responder: *I'm a teacher* (“soy docente”), *I work in a bank* (“trabajo en un banco”) o *I'm a student* (“soy estudiante”).\n\n"
    "> **Ojo:** en inglés la profesión lleva *a* o *an* adelante: *I'm an engineer*, nunca *I'm engineer*. *An* va antes de un sonido de vocal."),
  CH('¿Qué te preguntan con *What do you do?*?', ['A qué te dedicás', 'Qué estás haciendo ahora', 'Qué vas a hacer hoy', 'Cómo estás'], 0,
     '*What do you do?* pregunta por tu trabajo o lo que hacés en la vida. Para saber qué estás haciendo ahora, se pregunta *What are you doing?*, con el verbo en presente continuo.',
     'Es una pregunta sobre tu trabajo.', 'Presentarse'),
  FI('Completá: soy ingeniero.', ['an'], ['a', 'one'],
     '*Engineer* empieza con sonido de vocal, así que va *an*: *I\'m an engineer*.',
     '¿Con qué sonido empieza *engineer*?', 'Presentarse',
     text="I'm ___ engineer."),

  C('Tu primera vez',
    'Otra pregunta muy común: *Is this your first time in New York?* (“¿es tu primera vez en Nueva York?”).\n\n'
    "- *Yes, it's my first time* (“sí, es mi primera vez”).\n"
    '- *No, I was here two years ago* (“no, estuve hace dos años”).\n\n'
    "También te pueden preguntar *Do you like it here?* (“¿te gusta?”). Respuestas amables: *Yes, I love it*, *It's amazing* (“es increíble”) o *The food is great* (“la comida es buenísima”)."),
  LI('Escuchá la pregunta y elegí qué quiere saber.', 'Is this your first time in New York?',
     ['Si es tu primera vez en Nueva York', 'Cuántas veces fuiste a Nueva York', 'Cuándo llegaste a Nueva York'], 0,
     '*Your first time* es “tu primera vez”: te preguntan si ya habías ido.',
     '*First* es “primera”.', 'Primera vez'),
  DI('Completá la charla en el parque.',
     [('Señora', 'Do you like it here?'), ('Vos', '___'), ('Señora', "I'm happy to hear that.")],
     ['Yes, I love it. The city is beautiful.', "No, I'm not from here.", 'Yes, I was.'], 0,
     'Te preguntan si te gusta, y ella se alegra con lo que contestás: dijiste que sí, *I love it*.',
     '*Happy to hear that* es “me alegra escuchar eso”.', 'Primera vez'),

  C('Preguntas para seguir la charla',
    'Para que la charla no se corte, devolvé la pregunta o mostrá interés:\n\n'
    '- *How about you?* o *And you?* (“¿y vos?”).\n'
    '- *Do you live here?* (“¿vivís acá?”).\n'
    "- *What's your favorite place in the city?* (“¿cuál es tu lugar favorito de la ciudad?”).\n\n"
    'Para reaccionar a lo que te cuentan: *Really?* (“¿en serio?”), *That sounds great* (“suena genial”) u *Oh, nice* (“qué lindo”).'),
  MA('Uní cada reacción con su significado.',
     [['That sounds great.', 'Suena genial.'], ['Really?', '¿En serio?'], ['How about you?', '¿Y vos?'], ['Oh, nice.', 'Qué lindo.']],
     'Son frases cortas para mostrar interés y devolver la pregunta. Con ellas la charla sigue sola.',
     '*Sounds* es “suena”.', 'Seguir la charla'),
  TY('Te contaron de dónde son y querés devolver la pregunta. Escribí en inglés “¿y vos?” con tres palabras.', ['How about you?', 'What about you?'],
     'Con *How about you?* devolvés la pregunta. Más corto, también podés decir *And you?*, con dos palabras.',
     'Empieza con *How*.', 'Seguir la charla'),

  C('Despedirte bien',
    'Al terminar una charla:\n\n'
    '- *It was nice talking to you* (“fue un gusto charlar con vos”).\n'
    '- *Nice meeting you* (“un gusto conocerte”): se dice al despedirte, en cambio *Nice to meet you* se dice al conocerse.\n'
    '- *Enjoy your trip* (“disfrutá el viaje”).\n'
    '- *Take care* (“cuidate”).\n\n'
    "Si querés seguir en contacto: *Let's keep in touch* (“sigamos en contacto”)."),
  CH('Charlaste un rato con alguien en el tren y te bajás. ¿Qué decís?', ['It was nice talking to you.', 'Where are you from?', 'Is this your first time here?'], 0,
     '*It was nice talking to you* cierra bien una charla. Las otras son preguntas para empezarla.',
     'Es una despedida.', 'Despedirse'),
  LI('Escuchá y elegí qué te desean.', 'Enjoy your trip, and take care.',
     ['Que disfrutes el viaje y te cuides', 'Que tengas cuidado porque el viaje es largo', 'Que el viaje termina pronto'], 0,
     '*Enjoy your trip* es “disfrutá el viaje” y *take care*, “cuidate”.',
     '*Enjoy* es “disfrutar”.', 'Despedirse'),
  ],
  [
  LI('Escuchá y elegí a qué se dedica.', "I'm a teacher. I work at a school in Rosario.",
     ['Trabaja de docente en una escuela', 'Estudia en una escuela', 'Busca una escuela en Rosario'], 0,
     "*I'm a teacher* es “soy docente”, y *I work at a school*, “trabajo en una escuela”.",
     '*Teacher* es quien enseña.', 'Presentarse'),
  TY('Escribí en inglés “soy estudiante”.', ["I'm a student.", 'I am a student.'],
     "En inglés la profesión lleva *a* adelante: *I'm a student*.",
     'No te olvides la *a*.', 'Presentarse'),
  CH('Te preguntan *Is this your first time here?* y ya estuviste hace dos años. ¿Qué respondés?',
     ['No, I was here two years ago.', "Yes, it's my first time.", "No, I'm here for two years."], 0,
     'No es tu primera vez: *No, I was here two years ago*, “no, estuve hace dos años”.',
     '*Ago* es “hace”.', 'Primera vez'),
  FI('Completá: es tu primera vez acá.', ['first'], ['one', 'once'],
     '*First time* es “primera vez”.',
     '*First* es primero.', 'Primera vez',
     text="Yes, it's my ___ time here."),
  DI('Completá la charla en el albergue.',
     [('Chico', "I'm from Toronto. And you?"), ('Vos', '___'), ('Chico', 'Oh, nice. I want to go to Argentina.')],
     ["I'm from Argentina, from Mendoza.", "I'm a teacher.", "Yes, it's my first time."], 0,
     'Te devuelve la pregunta de dónde sos, *And you?*, y después habla de Argentina: le dijiste que sos de ahí.',
     'Él dijo de dónde es y te pregunta lo mismo.', 'Seguir la charla'),
  LI('Escuchá la pregunta y elegí qué significa.', "What's your favorite place in the city?",
     ['¿Cuál es tu lugar favorito de la ciudad?', '¿Dónde queda la ciudad?', '¿Te gusta la ciudad?'], 0,
     '*Favorite place* es “lugar favorito”.',
     '*Place* es “lugar”.', 'Seguir la charla'),
  TF('*Nice meeting you* se dice al despedirte de alguien que acabás de conocer.', True,
     'Al conocerse se dice *Nice to meet you*, y al despedirse, *Nice meeting you*.',
     'Una es para el principio y otra para el final.', 'Despedirse'),
  OR('Ordená las palabras para decir “fue un gusto charlar con vos”.', ['It', 'was', 'nice', 'talking', 'to you.'],
     '*It was nice talking to you*: “fue lindo charlar con vos”.',
     'Empezá por *It*.', 'Despedirse'),
  ])


L11 = L('en2-11', 'El clima y la ropa',
  'Hablás del clima, pasás grados Fahrenheit a Celsius, elegís qué ropa llevar y entendés el pronóstico.',
  ['El clima', 'Fahrenheit y Celsius', 'Qué ropa llevar', 'El pronóstico'],
  [
  C('El clima',
    "Para preguntar: *What's the weather like?* (“¿cómo está el clima?”). Para responder se usa *It's*:\n\n"
    "- *It's sunny*: está soleado.\n- *It's cloudy*: está nublado.\n- *It's raining* o *It's rainy*: llueve.\n- *It's windy*: hay viento.\n- *It's foggy*: hay niebla.\n- *It's snowing*: nieva.\n\n"
    "Para la temperatura: *hot* (calor), *warm* (templado), *cool* (fresco) y *cold* (frío). *It's cold* es “hace frío”.\n\n"
    "> **Ojo:** *I'm cold* es “tengo frío”: habla de vos, no del clima."),
  MA('Uní cada palabra del clima con su significado.',
     [['Sunny', 'Soleado'], ['Cloudy', 'Nublado'], ['Windy', 'Con viento'], ['Foggy', 'Con niebla']],
     'Salen de *sun* (sol), *cloud* (nube), *wind* (viento) y *fog* (niebla).',
     '*Sun* es “sol”.', 'El clima'),
  LI('Escuchá y elegí cómo está el clima.', "It's cloudy and windy today.",
     ['Está nublado y hay viento', 'Está soleado y hace calor', 'Llueve y hace frío'], 0,
     '*Cloudy* es nublado y *windy*, con viento.',
     '*Wind* es “viento”.', 'El clima'),

  C('*Fahrenheit* y *Celsius*',
    'En Estados Unidos la temperatura se da en grados *Fahrenheit*. En el Reino Unido y en casi todo el mundo, en *Celsius*, como acá.\n\n'
    'Algunas referencias:\n\n'
    '- 32 °F son 0 °C: el agua se congela.\n- 50 °F son 10 °C: fresco.\n- 68 °F son 20 °C: agradable.\n- 86 °F son 30 °C: calor.\n- 100 °F son casi 38 °C: mucho calor.\n\n'
    '> **Idea clave:** para una cuenta rápida, restá 30 y dividí por 2. 70 °F dan unos 20 °C.'),
  CH('En Nueva York dicen que mañana va a hacer 86 °F. ¿Cuánto es en Celsius?',
     ['Unos 30 grados: hace calor', 'Unos 86 grados: un calor extremo', 'Unos 10 grados: hace fresco', 'Bajo cero'], 0,
     '86 menos 30 da 56, y la mitad son 28: unos 30 °C. Hace calor.',
     'Restá 30 y dividí por 2.', 'Grados'),
  TY('Escribí cuántos grados *Fahrenheit* son 0 °C, cuando se congela el agua.', ['32', 'thirty-two', 'thirty two'],
     'El agua se congela a 0 °C, que son 32 °F. Por eso en Estados Unidos 32 grados es hacer frío.',
     'Está en la primera referencia de la tarjeta.', 'Grados'),

  C('Qué ropa llevar',
    'La ropa que más vas a nombrar:\n\n'
    '- Para el frío: *a coat* (abrigo), *a jacket* (campera), *a sweater* (pulóver), *a scarf* (bufanda), *gloves* (guantes), *boots* (botas).\n'
    '- Para el calor: *a T-shirt* (remera), *shorts* (pantalón corto), *sunglasses* (anteojos de sol), *a hat* (sombrero).\n'
    '- Para la lluvia: *an umbrella* (paraguas) y *a raincoat* (piloto).\n\n'
    "Las zapatillas son *sneakers* en Estados Unidos y *trainers* en el Reino Unido. Consejos típicos: *Bring a warm coat* (“llevá un abrigo”) y *Don't forget your umbrella* (“no te olvides el paraguas”)."),
  CH('El pronóstico dice *rain all day*. ¿Qué llevás?', ['An umbrella', 'Sunglasses', 'Shorts'], 0,
     '*Rain all day* es “lluvia todo el día”: hace falta un paraguas, *an umbrella*.',
     '*Rain* es lluvia.', 'Ropa'),
  DI('Completá la charla con una amiga.',
     [('Amiga', "What's the weather like in London?"), ('Vos', "It's cold and rainy."), ('Amiga', '___')],
     ["Then don't forget your umbrella and a warm coat.", 'Then take your sunglasses and shorts.', "Then it's a sunny day."], 0,
     'Con frío y lluvia, el consejo que tiene sentido es llevar paraguas y abrigo.',
     '*Cold and rainy* es frío y lluvioso.', 'Ropa'),

  C('El pronóstico',
    "El pronóstico es *the forecast*: *The forecast says it's going to rain tomorrow* (“el pronóstico dice que mañana va a llover”).\n\n"
    'Lo que vas a leer o escuchar:\n\n'
    '- *High of 75, low of 60*: máxima de 75 y mínima de 60, en *Fahrenheit*.\n'
    '- *A 40% chance of rain*: 40 % de probabilidad de lluvia.\n'
    '- *Storm*: tormenta. *Heat wave*: ola de calor.\n'
    "- *It's going to clear up*: va a despejar."),
  LI('Escuchá el pronóstico y elegí qué dice.', 'Tomorrow there is a seventy percent chance of rain.',
     ['Mañana hay 70 % de probabilidad de lluvia', 'Mañana van a hacer 70 grados', 'Mañana llueve a las siete'], 0,
     '*Chance of rain* es “probabilidad de lluvia”, y *seventy percent*, 70 %.',
     '*Percent* es “por ciento”.', 'Pronóstico'),
  FI('Completá: el pronóstico dice que mañana va a llover.', ['going'], ['go', 'gone'],
     "Para lo que se espera que pase se usa *going to*: *it's going to rain*.",
     'Es la misma forma que para los planes.', 'Pronóstico',
     text="The forecast says it's ___ to rain tomorrow."),
  ],
  [
  TY('Escribí en inglés “hace frío”, hablando del clima.', ["It's cold.", 'It is cold.'],
     "Para el clima se usa *It's*: *It's cold*, “hace frío”.",
     "Empezá con *It's*.", 'El clima'),
  CH("Para el clima se dice *It's hot*. ¿Qué querés decir con *I'm hot*?", ['Que vos tenés calor', 'Que hace calor en la ciudad', 'Que está soleado'], 0,
     "*I'm hot* habla de vos: “tengo calor”. Para el clima es *It's hot*.",
     "*I'm* habla de vos.", 'El clima'),
  LI('Estás en Estados Unidos. Escuchá cómo está el clima y elegí qué significa.', "It's fifty degrees outside.",
     ['Hace fresco: unos 10 °C', 'Hace mucho calor: 50 °C', 'Está bajo cero'], 0,
     'En Estados Unidos los grados son *Fahrenheit*: 50 °F son 10 °C, así que hace fresco.',
     '50 menos 30 es 20, y la mitad...', 'Grados'),
  TF('En Estados Unidos, 100 grados *Fahrenheit* es mucho calor.', True,
     '100 °F son casi 38 °C: un calor fuerte.',
     'Restá 30 y dividí por 2.', 'Grados'),
  MA('Uní cada prenda con su nombre en castellano.',
     [['Coat', 'Abrigo'], ['Sweater', 'Pulóver'], ['Gloves', 'Guantes'], ['Scarf', 'Bufanda']],
     'Son prendas para el frío: abrigo, pulóver, guantes y bufanda.',
     '*Gloves* van en las manos.', 'Ropa'),
  TY('Escribí en inglés “anteojos de sol”.', ['sunglasses', 'sun glasses'],
     'Son *sunglasses*: *sun* es sol y *glasses*, anteojos.',
     'Sol es *sun*.', 'Ropa'),
  CH('En el pronóstico dice *High of 75, low of 60*. ¿Qué significa?',
     ['Máxima de 75 y mínima de 60 grados', 'Viento de 60 a 75 kilómetros', 'Lluvia entre las 6 y las 7'], 0,
     '*High* es la máxima y *low*, la mínima: en *Fahrenheit*, unos 24 y 16 °C.',
     '*High* es “alto” y *low*, “bajo”.', 'Pronóstico'),
  DI('Completá el diálogo en el hotel.',
     [('Recepcionista', 'The forecast says there is a storm tonight.'), ('Vos', '___'), ('Recepcionista', 'Good idea. The museum is open until eight.')],
     ["Then we'll go to the museum, not the beach.", "Then we'll go to the beach.", 'Then I need my sunglasses.'], 0,
     'Con tormenta conviene un plan bajo techo, y el recepcionista habla del museo: decidiste ir al museo.',
     '*Storm* es tormenta.', 'Pronóstico'),
  ])


L12 = L('en2-12', 'Visitas y entradas',
  'Averiguás horarios, comprás entradas, pedís descuentos y te sumás a visitas guiadas.',
  ['Horarios', 'Comprar entradas', 'Descuentos', 'Tours y guías'],
  [
  C('Horarios',
    'Para saber cuándo ir:\n\n'
    '- *What time does the museum open?* (“¿a qué hora abre el museo?”).\n'
    '- *What time does it close?* (“¿a qué hora cierra?”).\n'
    '- *Is it open on Sundays?* (“¿abre los domingos?”).\n\n'
    'En los carteles vas a leer *Opening hours* (horario), *Open daily from 9 to 5* (abierto todos los días de 9 a 17), *Closed on Mondays* (cerrado los lunes) y *Last entry at 4:30* (última entrada a las 16:30).'),
  CH('El cartel dice *Open daily from 9 to 5. Last entry at 4:30*. Llegás a las 16:45. ¿Qué pasa?',
     ['No podés entrar: la última entrada fue a las 16:30', 'Podés entrar, porque cierra a las 17', 'Está cerrado ese día'], 0,
     'Aunque cierra a las 17, *last entry at 4:30* dice que después de las 16:30 ya no dejan entrar.',
     '*Last entry* es “última entrada”.', 'Horarios'),
  LI('Escuchá y elegí qué dicen del museo.', 'The museum is closed on Mondays.',
     ['Que los lunes está cerrado', 'Que los lunes es gratis', 'Que abre solo los lunes'], 0,
     '*Closed on Mondays* es “cerrado los lunes”.',
     '*Closed* es cerrado.', 'Horarios'),

  C('Comprar entradas',
    'Las entradas se compran en la boletería, *the ticket office* o *box office*, o por internet: *Can I buy tickets online?*\n\n'
    '- *Two tickets, please* (“dos entradas, por favor”).\n'
    '- *How much are the tickets?* (“¿cuánto cuestan las entradas?”).\n'
    '- *Do I need to book in advance?* (“¿hay que reservar con anticipación?”).\n\n'
    'Si no quedan, te dicen *Sorry, it\'s sold out* (“perdón, está agotado”). La fila es *line* en Estados Unidos y *queue* en el Reino Unido.'),
  MA('Uní cada palabra de las entradas con su significado.',
     [['Box office', 'Boletería'], ['Sold out', 'Agotado'], ['Line', 'Fila'], ['In advance', 'Con anticipación']],
     'En la *box office* se compran las entradas. Si están *sold out*, se agotaron, y conviene comprarlas *in advance*.',
     '*Sold* es “vendido”.', 'Entradas'),
  DI('Completá el diálogo en la boletería.',
     [('Vos', "Two tickets for the five o'clock show, please."), ('Empleado', "Sorry, it's sold out."), ('Vos', '___')],
     ['Oh. Are there tickets for the next show?', 'Great. How much is it?', 'OK. Two tickets, please.'], 0,
     'La función de las cinco está agotada, así que tiene sentido preguntar por la siguiente.',
     '*Sold out* es “agotado”.', 'Entradas'),

  C('Descuentos',
    'Antes de pagar, preguntá *Are there any discounts?* (“¿hay descuentos?”). Los más comunes:\n\n'
    '- *Student discount*: para estudiantes, con la credencial, *student ID*.\n'
    '- *Seniors*: jubilados o mayores, en general desde los 65.\n'
    '- *Children under 12 free*: los menores de 12 no pagan.\n'
    '- *Family ticket*: entrada familiar.\n\n'
    'Muchos museos tienen un día gratis: *Free admission on Sundays* (“entrada gratis los domingos”). Sin descuento, pagás *full price*, el precio completo.'),
  LI('Escuchá y elegí quién entra gratis.', 'Children under twelve get in free.',
     ['Los menores de 12', 'Los mayores de 12', 'Los chicos que pagan 12 dólares'], 0,
     '*Under twelve* es “menores de 12”, y *get in free*, “entran gratis”.',
     '*Under* es “debajo de”.', 'Descuentos'),
  TY('Escribí en inglés la pregunta “¿hay descuentos?”.', ['Are there any discounts?', 'Are there discounts?', 'Is there a discount?', 'Do you have any discounts?'],
     'Se pregunta *Are there any discounts?*. Para varias cosas se usa *are there*.',
     'Empezá con *Are there*.', 'Descuentos'),

  C('Tours y guías',
    'Para conocer un lugar con alguien que lo explique:\n\n'
    '- *Guided tour*: visita guiada. *Audio guide*: audioguía.\n'
    '- *Is there a tour in Spanish?* (“¿hay visitas en castellano?”).\n'
    '- *How long is the tour?* (“¿cuánto dura?”).\n'
    '- *Where does the tour start?* (“¿dónde empieza?”). El lugar de salida es el *meeting point*, el punto de encuentro.\n\n'
    '> **Ojo:** los *free walking tours* no cobran entrada, pero se acostumbra dejarle una propina al guía al final.'),
  CH('Querés hacer una visita guiada en tu idioma. ¿Qué preguntás?', ['Is there a tour in Spanish?', 'Is there a Spanish restaurant?', 'Do you speak a little English?'], 0,
     '*Is there a tour in Spanish?* pregunta si hay visitas en castellano.',
     '*Tour* es la visita.', 'Tours'),
  FI('Completá para preguntar cuánto dura el tour.', ['long'], ['much', 'many'],
     '*How long* pregunta cuánto dura algo. *How much* preguntaría el precio.',
     'Es la pregunta por el tiempo.', 'Tours',
     text='How ___ is the tour?'),
  ],
  [
  TY('Escribí en inglés la pregunta “¿a qué hora abre el museo?”.', ['What time does the museum open?', 'When does the museum open?'],
     'Se pregunta *What time does the museum open?*. *Open* es abrir.',
     'Empezá con *What time does*.', 'Horarios'),
  FI('Completá: el castillo cierra los lunes.', ['on'], ['in', 'at'],
     'Con los días va *on*: *closed on Mondays*.',
     '¿Qué palabra va con los días?', 'Horarios',
     text='The castle is closed ___ Mondays.'),
  LI('Escuchá la pregunta y elegí qué quiere saber.', 'Can I buy tickets online?',
     ['Si puede comprar las entradas por internet', 'Dónde está la boletería', 'Cuánto cuestan las entradas'], 0,
     '*Online* es por internet, y *buy tickets*, comprar entradas.',
     '*Online* es “en línea”.', 'Entradas'),
  CH('En la boletería ves un cartel que dice *Sold out*. ¿Qué significa?', ['Que no quedan entradas', 'Que las entradas están en oferta', 'Que la boletería está cerrada'], 0,
     '*Sold out* es “agotado”: ya se vendieron todas.',
     '*Sold* viene de *sell*, “vender”.', 'Entradas'),
  MA('Uní cada palabra de los descuentos con su significado.',
     [['Student discount', 'Descuento para estudiantes'], ['Seniors', 'Jubilados'], ['Full price', 'Precio completo'], ['Free admission', 'Entrada gratis']],
     '*Discount* es descuento, *seniors* son los mayores, *full price* es sin descuento y *free admission*, entrar gratis.',
     '*Free* es gratis.', 'Descuentos'),
  DI('Completá el diálogo en la boletería.',
     [('Empleada', "That's twenty dollars."), ('Vos', '___'), ('Empleada', 'Yes. With a student ID, it is ten dollars.')],
     ['Is there a student discount?', 'Is there a tour in Spanish?', 'What time does it close?'], 0,
     'La empleada te habla de la credencial de estudiante y de un precio menor: preguntaste por el descuento.',
     '¿Por qué baja el precio?', 'Descuentos'),
  LI('Escuchá y elegí dónde empieza el tour.', 'The tour starts at the meeting point, in front of the church.',
     ['En el punto de encuentro, frente a la iglesia', 'Adentro de la iglesia', 'En la boletería del museo'], 0,
     '*Meeting point* es el punto de encuentro, e *in front of the church*, frente a la iglesia.',
     '*In front of* es “frente a”.', 'Tours'),
  TF('En los *free walking tours* se acostumbra dejarle una propina al guía.', True,
     'No cobran entrada, pero el guía vive de las propinas: se deja lo que te parezca justo al final.',
     '*Free* quiere decir que no cobran entrada.', 'Tours'),
  ])

LESSONS = [L10, L11, L12]
