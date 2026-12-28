"""Inglés para viajar, Intermedio. Unidad 1: Planear el viaje.

Las frases en inglés van en cursiva en tarjetas, consignas, explicaciones y pistas (la app las lee con voz en inglés).
En opciones, pares, renglones y textos para completar van sin formato.
Las traducciones van entre comillas “así”.
"""
from autor import *

UNIT = 'Planear el viaje'

L1 = L('en2-01', 'Días, meses y fechas',
  'Decís los días y los meses, leés fechas como en Estados Unidos y en el Reino Unido, y usás on, in y at para decir cuándo.',
  ['Los días de la semana', 'Los meses y los años', 'Fechas y números ordinales', 'On, in y at para decir cuándo'],
  [
  C('Los días de la semana',
    'En inglés, los días de la semana se escriben siempre con mayúscula:\n\n'
    '- *Monday*: lunes.\n- *Tuesday*: martes.\n- *Wednesday*: miércoles.\n- *Thursday*: jueves.\n- *Friday*: viernes.\n- *Saturday*: sábado.\n- *Sunday*: domingo.\n\n'
    'El fin de semana es *the weekend*, y un día de semana, *a weekday*.\n\n'
    '> **Ojo:** en *Wednesday* la primera *d* no se pronuncia: suena parecido a “uénsdei”.'),
  MA('Uní cada día con su nombre en castellano.',
     [['Monday', 'Lunes'], ['Wednesday', 'Miércoles'], ['Thursday', 'Jueves'], ['Saturday', 'Sábado']],
     'Los días en inglés no se parecen al castellano, así que conviene aprenderlos de memoria. *Tuesday* y *Thursday* son los que más se confunden.',
     '*Monday* es el primer día de la semana.', 'Los días'),
  LI('Escuchá y elegí qué día es la excursión.', 'The tour is on Friday.', ['El viernes', 'El jueves', 'El sábado'], 0,
     '*Friday* es viernes. Jueves es *Thursday* y sábado, *Saturday*.',
     'Es el último día de la semana de trabajo.', 'Los días'),

  C('Los meses y los años',
    'Los meses también van con mayúscula: *January*, *February*, *March*, *April*, *May*, *June*, *July*, *August*, *September*, *October*, *November* y *December*.\n\n'
    'Casi todos se parecen al castellano. Los que más se confunden son *June*, junio, que suena “yun”, y *July*, julio, que suena “yulái”.\n\n'
    'Los años hasta 1999 se leen de a dos cifras: 1995 es *nineteen ninety-five*. Desde el 2000 se dicen como un número entero, *two thousand twenty-seven*, aunque también vas a escuchar *twenty twenty-seven*.'),
  CH('¿Qué mes es *August*?', ['Agosto', 'Abril', 'Julio', 'Octubre'], 0,
     '*August* es agosto. Abril es *April*, julio es *July* y octubre, *October*.',
     'Empieza con la misma letra que en castellano.', 'Los meses'),
  FI('Completá: tu viaje es en julio.', ['July'], ['June', 'January'],
     '*July* es julio. *June* es junio, el mes anterior, y *January*, enero.',
     'Es el séptimo mes del año.', 'Los meses',
     text='My trip is in ___.'),

  C('Fechas y números ordinales',
    'Para las fechas se usan los números ordinales. Los tres primeros son especiales: *first* (primero), *second* (segundo) y *third* (tercero). Los demás se forman parecido a *fourth*, *fifth*, *sixth*, *tenth* o *twentieth*, y se combinan: el 21 es *twenty-first*.\n\n'
    'En Estados Unidos se escribe primero el mes: 3/10 es el 10 de marzo, que se dice *March tenth*. En el Reino Unido, como acá, va primero el día, y se dice *the tenth of March*.\n\n'
    '> **Ojo:** en un pasaje o una reserva de Estados Unidos, leé las fechas con el mes adelante.'),
  CH('En un pasaje de Estados Unidos dice 3/10. ¿Qué fecha es?', ['El 10 de marzo', 'El 3 de octubre', 'El 3 de marzo', 'El 10 de octubre'], 0,
     'En Estados Unidos va primero el mes: 3/10 es *March tenth*, el 10 de marzo.',
     '¿Qué va primero en Estados Unidos, el día o el mes?', 'Fechas'),
  TY('Escribí en inglés, con letras, el ordinal “tercero”.', ['third'],
     'Los tres primeros ordinales son especiales: *first*, *second* y *third*. Desde el cuarto se forman parecido a *fourth*.',
     'Se parece a *three*.', 'Fechas'),

  C('*On*, *in* y *at*',
    'Para decir cuándo pasa algo se usan tres palabras:\n\n'
    '- *On* con los días y las fechas: *on Monday*, *on May fifth*.\n'
    '- *In* con los meses, los años y las partes del día: *in July*, *in 2027*, *in the morning*, *in the afternoon*.\n'
    '- *At* con las horas: *at seven thirty*, *at noon* (“al mediodía”). También *at night* (“a la noche”).\n\n'
    'Una llegada completa: *We arrive on Friday, July third, at ten in the morning.*'),
  FI('Completá: el tour es el lunes a las diez.', ['on', 'at'], ['in'],
     '*On* va con los días, *on Monday*, y *at* con las horas, *at ten*.',
     'Una palabra va con el día y otra con la hora.', 'On, in y at',
     text='The tour is ___ Monday ___ ten.'),
  DI('Completá el diálogo con el hotel.',
     [('Recepcionista', 'When are you arriving?'), ('Vos', '___'), ('Recepcionista', 'Perfect. See you then.')],
     ['On July third, at night.', 'In July third, on night.', 'At July third, in night.'], 0,
     'Con la fecha va *on*, *on July third*, y la noche va con *at*: *at night*.',
     '¿Qué palabra va con las fechas?', 'On, in y at'),
  ],
  [
  TY('Escribí en inglés el día que viene después de *Friday*.', ['Saturday'],
     'Después de *Friday*, viernes, viene *Saturday*, sábado. Y después, *Sunday*.',
     'Es el primer día del fin de semana.', 'Los días'),
  CH('¿Qué quiere decir *weekend*?', ['El fin de semana', 'Un día de semana', 'La semana que viene', 'Todos los días'], 0,
     '*Weekend* es “fin de semana”: *week* es semana y *end*, fin.',
     '*End* es “fin”.', 'Los días'),
  LI('Escuchá y elegí en qué mes es el vuelo.', 'My flight is in June.', ['En junio', 'En julio', 'En enero'], 0,
     '*June* es junio y suena “yun”. Julio es *July*, que suena “yulái”.',
     'Junio y julio se confunden: prestá atención a cómo termina.', 'Los meses'),
  MA('Uní cada mes con su nombre en castellano.',
     [['March', 'Marzo'], ['May', 'Mayo'], ['September', 'Septiembre'], ['December', 'Diciembre']],
     'Los meses en inglés se parecen mucho al castellano y siempre van con mayúscula.',
     'Buscá la palabra más parecida.', 'Los meses'),
  MA('Uní cada ordinal con su número.',
     [['First', '1'], ['Third', '3'], ['Fifth', '5'], ['Twentieth', '20']],
     'Los tres primeros son especiales: *first*, *second* y *third*. Los demás se parecen al número: *fifth* viene de *five* y *twentieth*, de *twenty*.',
     'Buscá el número escondido en cada palabra.', 'Fechas'),
  TF('En Estados Unidos, la fecha 7/4 es el 7 de abril.', False,
     'En Estados Unidos va primero el mes: 7/4 es *July fourth*, el 4 de julio.',
     '¿Qué va primero en Estados Unidos?', 'Fechas'),
  CH('¿Cuál de estas frases está bien dicha?', ['I arrive on Saturday.', 'I arrive in Saturday.', 'I arrive at Saturday.'], 0,
     'Con los días va *on*: *on Saturday*. *In* es para los meses y *at*, para las horas.',
     '¿Qué palabra va con los días?', 'On, in y at'),
  OR('Ordená las palabras para decir “el desayuno es a las ocho de la mañana”.',
     ['Breakfast', 'is', 'at', 'eight', 'in the morning.'],
     'La hora va con *at*, *at eight*, y la parte del día con *in*: *in the morning*.',
     'Empezá por *Breakfast*.', 'On, in y at'),
  ])


L2 = L('en2-02', 'Reservar',
  'Reservás una habitación, decís cuántas noches y cuántas personas, deletreás tu nombre y confirmás la reserva.',
  ['Pedir una habitación', 'Noches, personas y precio', 'Deletrear tu nombre', 'Confirmar y cancelar'],
  [
  C("*I'd like to book*",
    "Para reservar se usa *I'd like to book* (“quisiera reservar”): *I'd like to book a room, please*.\n\n"
    'Las habitaciones más comunes:\n\n'
    '- *A single room*: para una persona.\n'
    '- *A double room*: para dos, con una cama grande.\n'
    '- *A twin room*: para dos, con dos camas.\n\n'
    "Para saber si hay lugar: *Do you have any rooms available?* (“¿tienen habitaciones disponibles?”). Si está todo ocupado, te van a decir *Sorry, we're fully booked* (“perdón, está completo”)."),
  CH('Viajás en pareja y quieren una cama grande. ¿Qué habitación piden?', ['A double room.', 'A single room.', 'A twin room.'], 0,
     '*Double room* es para dos con una cama grande. *Twin room* también es para dos, pero con dos camas.',
     '¿Una cama o dos?', 'Reservar'),
  LI('Escuchá la pregunta y elegí qué quiere saber.', 'Do you have any rooms available for tonight?',
     ['Si hay habitaciones libres para esta noche', 'Cuánto cuesta una habitación', 'A qué hora es el desayuno'], 0,
     '*Rooms available* son habitaciones disponibles, y *tonight* es “esta noche”.',
     '*Tonight* es “esta noche”.', 'Reservar'),

  C('Noches, personas y precio',
    'Cuando reservás te van a preguntar cuántas noches y cuántas personas:\n\n'
    '- *How many nights?* Respondés, por ejemplo, *For three nights* (“por tres noches”).\n'
    '- *How many guests?* (“¿cuántos huéspedes?”). Respondés *Two adults* o *Two adults and a child*.\n\n'
    'También podés dar las fechas: *from May second to May fifth* (“del 2 al 5 de mayo”).\n\n'
    'Para el precio: *How much is it per night?* (“¿cuánto cuesta por noche?”). A veces el precio no incluye los impuestos y lo aclaran: *taxes not included*.'),
  FI('Completá para reservar por dos noches.', ['for'], ['by', 'in'],
     'La cantidad de noches va con *for*: *for two nights*, “por dos noches”.',
     'Es la misma palabra que usás para decir cuánto tiempo te quedás.', 'Noches y personas',
     text="I'd like to book a room ___ two nights."),
  DI('Completá la reserva por teléfono.',
     [('Recepcionista', 'How many guests?'), ('Vos', '___'), ('Recepcionista', 'OK, a double room for two adults.')],
     ['Two adults.', 'Two nights.', "At two o'clock."], 0,
     '*Guests* son los huéspedes: te preguntan cuántas personas van. El recepcionista lo confirma con *for two adults*.',
     '*Guests* es “huéspedes”.', 'Noches y personas'),

  C('Deletrear tu nombre',
    'Por teléfono o en la recepción te van a pedir *Can you spell that, please?* (“¿me lo deletrea, por favor?”). Algunas letras suenan muy distinto que en castellano:\n\n'
    '- *A* suena “ei”, *E* suena “i” e *I* suena “ái”.\n'
    '- *G* suena “yi” y *J*, “yei”: son fáciles de confundir.\n'
    '- *H* suena “eich”, *R* suena “ar” e *Y*, “uai”.\n'
    '- *W* se dice *double u*, “dabliu”.\n\n'
    'Para una letra repetida se dice *double*: el apellido *Hall* se deletrea *H, A, double L*.'),
  LI('Escuchá cómo deletrean la palabra y elegí cuál es.', 'P, E, N.', ['pen', 'pin', 'pan'], 0,
     'La *E* en inglés suena “i”: *P, E, N* es *pen*, “lapicera”. *Pin* se deletrea con *I*, que suena “ái”.',
     'La *E* y la *I* suenan al revés que en castellano.', 'Deletrear'),
  TY('Escribí en inglés la pregunta para pedir que te deletreen algo.',
     ['Can you spell that, please?', 'Can you spell that?', 'Could you spell that, please?', 'Can you spell it, please?'],
     'Se pregunta *Can you spell that, please?*. *Spell* es deletrear.',
     'Empezá con *Can you spell*.', 'Deletrear'),

  C('Confirmar y cancelar',
    "Antes de viajar conviene confirmar: *I'd like to confirm my reservation* (“quisiera confirmar mi reserva”). Te van a pedir el número de reserva: *What's your confirmation number?*\n\n"
    'Palabras que vas a ver en las páginas de reservas:\n\n'
    '- *Free cancellation*: podés cancelar sin pagar, hasta cierta fecha.\n'
    '- *Non-refundable*: si cancelás, no te devuelven la plata.\n'
    '- *Your booking is confirmed*: tu reserva está confirmada.\n\n'
    'Si querés cambiar algo: *Can I change the dates?* (“¿puedo cambiar las fechas?”).'),
  CH('En la página del hotel dice *Free cancellation*. ¿Qué significa?',
     ['Que podés cancelar sin pagar', 'Que la habitación es gratis', 'Que no se puede cancelar', 'Que el desayuno es gratis'], 0,
     '*Free cancellation* es “cancelación gratis”: podés cancelar sin pagar, en general hasta cierta fecha.',
     '*Free* es “gratis”.', 'Confirmar'),
  OR('Ordená las palabras para decir “quisiera confirmar mi reserva”.',
     ["I'd", 'like', 'to', 'confirm', 'my reservation.'],
     "Se empieza con *I'd like to*, “quisiera”, y sigue el verbo: *confirm my reservation*.",
     "Empezá por *I'd*.", 'Confirmar'),
  ],
  [
  TY('Escribí en inglés “quisiera reservar una habitación”.',
     ["I'd like to book a room.", 'I would like to book a room.', "I'd like to book a room, please.", "I'd like to reserve a room."],
     "Para reservar se dice *I'd like to book a room*. *Book* es reservar.",
     "Empezá con *I'd like to*.", 'Reservar'),
  MA('Uní cada habitación con lo que es.',
     [['Single room', 'Para una persona'], ['Double room', 'Para dos, con una cama grande'], ['Twin room', 'Para dos, con dos camas']],
     '*Single* es para uno. *Double* y *twin* son para dos: la diferencia está en las camas.',
     '*Twin* quiere decir “mellizo”: dos iguales.', 'Reservar'),
  LI('Escuchá la pregunta y elegí qué significa.', 'How much is it per night?',
     ['¿Cuánto cuesta por noche?', '¿Cuántas noches se queda?', '¿Cuántas personas son?'], 0,
     '*How much* pregunta por el precio y *per night* es “por noche”.',
     '*How much* es para precios.', 'Noches y personas'),
  CH('Llegás el 2 de mayo y te vas el 5. ¿Cuántas noches reservás?', ['Three nights.', 'Five nights.', 'Two nights.', 'Four nights.'], 0,
     'Dormís la noche del 2, la del 3 y la del 4: son *three nights*. El 5 te vas.',
     'Contá las noches, no los días.', 'Noches y personas'),
  LI('Escuchá cómo deletrean la palabra y elegí cuál es.', 'J, E, T.', ['jet', 'get', 'yet'], 0,
     'La *J* suena “yei”: *J, E, T* es *jet*. *Get* empieza con *G*, que suena “yi”, y *yet* con *Y*, que suena “uai”.',
     'La *J* y la *G* se confunden.', 'Deletrear'),
  DI('Completá el diálogo: te piden el apellido.',
     [('Recepcionista', "What's your last name?"), ('Vos', 'Gómez.'), ('Recepcionista', '___'), ('Vos', 'G, O, M, E, Z.')],
     ['Can you spell that, please?', 'How many nights?', 'Is breakfast included?'], 0,
     'Después de la pregunta deletreás el apellido, así que te pidieron que lo deletrees: *Can you spell that, please?*.',
     'Fijate qué contestás vos al final.', 'Deletrear'),
  TF('*Non-refundable* quiere decir que, si cancelás, no te devuelven la plata.', True,
     '*Refund* es “reembolso”, y *non-refundable*, “sin reembolso”. Suele ser más barata, pero no se puede cancelar sin perder la plata.',
     '*Non* niega lo que sigue.', 'Confirmar'),
  FI('Completá para preguntar el número de reserva.', ['number'], ['name', 'numbers'],
     '*Confirmation number* es el número de reserva. Es uno solo, así que va sin *s*.',
     'Es un número, no un nombre.', 'Confirmar',
     text="What's my confirmation ___?"),
  ])


L3 = L('en2-03', 'Planes',
  'Contás lo que vas a hacer con going to y will, hablás de lo que ya arreglaste y preguntás por los planes de otros.',
  ['Going to para lo que pensás hacer', 'Will para decidir en el momento', 'Lo que ya está arreglado', 'Preguntar por planes'],
  [
  C('*Going to*: lo que pensás hacer',
    'Para hablar de planes que ya decidiste se usa *going to* y el verbo:\n\n'
    "- *I'm going to visit the museum* (“voy a visitar el museo”).\n"
    "- *We're going to rent a car* (“vamos a alquilar un auto”).\n"
    "- *She's going to take the train* (“ella va a tomar el tren”).\n\n"
    "La forma es *am*, *is* o *are*, más *going to* y el verbo. Para negar se agrega *not*: *I'm not going to drive*. Para preguntar se da vuelta el orden: *Are you going to rent a car?*"),
  FI('Completá: vamos a visitar Londres.', ['are'], ['is', 'am'],
     'Con *we* va *are*: *we are going to*, o *we\'re going to*.',
     '¿Qué forma de *to be* va con *we*?', 'Going to',
     text='We ___ going to visit London.'),
  LI('Escuchá el plan y elegí qué va a hacer.', "I'm going to take the train to Boston.",
     ['Va a tomar el tren a Boston.', 'Tomó el tren a Boston.', 'Está en el tren a Boston.'], 0,
     "*I'm going to take* es “voy a tomar”: un plan para después, no algo que ya pasó.",
     '*Going to* habla del futuro.', 'Going to'),

  C('*Will*: lo que decidís en el momento',
    '*Will* también habla del futuro, pero se usa para lo que decidís en el momento, para ofrecer algo o para prometer:\n\n'
    "- *It's raining. I'll take a taxi* (“está lloviendo, me tomo un taxi”).\n"
    "- *I'll have the soup, please* (“voy a pedir la sopa”), en el restaurante.\n"
    "- *I'll call you tomorrow* (“te llamo mañana”).\n\n"
    "Casi siempre se dice corto: *I'll*, *you'll*, *we'll*. La negación es *won't*: *I won't be late* (“no voy a llegar tarde”)."),
  CH('Empieza a llover y decidís en el momento tomar un taxi. ¿Qué decís?', ["OK, I'll take a taxi.", 'OK, I took a taxi.', 'OK, I take a taxi yesterday.'], 0,
     "Para una decisión del momento se usa *will*: *I'll take a taxi*. *I took* es pasado.",
     'Es una decisión que tomás ahora.', 'Will'),
  DI('Completá el diálogo en el restaurante.',
     [('Mozo', 'Are you ready to order?'), ('Vos', '___'), ('Mozo', 'Good choice.')],
     ["Yes. I'll have the chicken, please.", "Yes. I'll call you tomorrow.", "No, thanks. I'm just looking."], 0,
     "Para pedir en el momento se usa *I'll have*: *I'll have the chicken*. El mozo contesta *Good choice*, “buena elección”.",
     'El mozo te pregunta qué vas a pedir.', 'Will'),

  C('Lo que ya está arreglado',
    'Para algo del futuro que ya está arreglado, con pasaje, reserva o cita, se usa la misma forma que para lo que pasa ahora: *am*, *is* o *are* y el verbo como en *flying* o *meeting*.\n\n'
    "- *I'm flying to Miami on Friday* (“el viernes vuelo a Miami”): ya tenés el pasaje.\n"
    "- *We're meeting Tom at six* (“nos encontramos con Tom a las seis”): ya quedaron.\n\n"
    'Lo que dice que es futuro es la palabra de tiempo: *on Friday*, *tomorrow*, *next week* (“la semana que viene”).'),
  CH('¿Cuál de estas frases habla de algo ya arreglado para el futuro?', ["We're meeting Tom at six tomorrow.", 'We meet Tom.', 'We met Tom yesterday.'], 0,
     "*We're meeting Tom at six tomorrow* habla de un encuentro ya arreglado, y lo marca *tomorrow*. *We met* es pasado.",
     'Buscá la palabra que dice cuándo.', 'Lo arreglado'),
  TY('Ya tenés el pasaje. Escribí en inglés “mañana vuelo a Chicago”.',
     ["I'm flying to Chicago tomorrow.", 'I am flying to Chicago tomorrow.', "Tomorrow I'm flying to Chicago."],
     "Como ya tenés el pasaje, se dice como en *I'm flying*: *I'm flying to Chicago tomorrow*.",
     "Empezá con *I'm flying*.", 'Lo arreglado'),

  C('Preguntar por planes',
    'Para charlar sobre planes:\n\n'
    '- *What are you doing this weekend?* (“¿qué hacés este fin de semana?”).\n'
    '- *What are you going to do tomorrow?* (“¿qué vas a hacer mañana?”).\n'
    '- *Are you doing anything tonight?* (“¿hacés algo esta noche?”).\n\n'
    "Respuestas comunes: *Nothing special* (“nada especial”), *I'm going to the beach* (“voy a la playa”) o *I'm not sure yet* (“todavía no sé”)."),
  MA('Uní cada pregunta sobre planes con su respuesta.',
     [['Are you going to rent a car?', 'No, we are going to take the bus.'], ['What are you doing this weekend?', 'Nothing special.'], ['When are you leaving?', 'On Sunday morning.']],
     'Cada respuesta contesta lo que pide la pregunta: si van a alquilar, qué hacés y cuándo te vas.',
     '*When* pregunta cuándo.', 'Preguntar por planes'),
  OR('Ordená las palabras para preguntar “¿qué hacés este fin de semana?”.',
     ['What', 'are', 'you', 'doing', 'this weekend?'],
     'La pregunta empieza con *What* y sigue con *are you* y el verbo, como en *What are you doing this weekend?*, “¿qué hacés este fin de semana?”.',
     'Empezá por *What*.', 'Preguntar por planes'),
  ],
  [
  TY('Escribí en inglés “vamos a alquilar un auto”.', ["We're going to rent a car.", 'We are going to rent a car.'],
     "Con *we* va *are*: *We're going to rent a car*. *Rent* es alquilar.",
     "Empezá con *We're going to*.", 'Going to'),
  CH('¿Cuál de estas frases está bien armada?', ["She's going to visit Salta.", 'She going to visit Salta.', "She's going visit Salta.", "She's go to visit Salta."], 0,
     "Hacen falta las tres partes: *she's*, *going to* y el verbo, *visit*.",
     'Fijate que no falte ninguna palabra.', 'Going to'),
  LI('Escuchá y elegí qué te promete.', "Don't worry. I'll call you tomorrow.",
     ['Que te va a llamar mañana', 'Que te llamó ayer', 'Que no te va a llamar'], 0,
     "*I'll call you* es “te llamo” o “te voy a llamar”: una promesa con *will*. *Don't worry* es “no te preocupes”.",
     '*Tomorrow* es “mañana”.', 'Will'),
  FI('Completá: es tarde, así que decidís tomar un taxi.', ['will'], ['am', 'going'],
     "Para una decisión del momento se usa *will*: *I will take a taxi*, o *I'll take a taxi*.",
     'Es una decisión que tomás ahora.', 'Will',
     text="It's late. I ___ take a taxi."),
  TF("*We're meeting Tom at six* habla de algo que ya está arreglado.", True,
     'Es un encuentro que ya quedaron: por eso se usa *are meeting*. La hora marca que es futuro.',
     '¿Ya quedaron o lo están pensando?', 'Lo arreglado'),
  FI('Completá: el viernes volás a Miami y ya tenés el pasaje.', ['flying'], ['fly', 'flew'],
     "Para algo arreglado va *I'm* y el verbo como en *flying*. *Flew* es pasado.",
     "Después de *I'm* va la forma que termina igual que *meeting*.", 'Lo arreglado',
     text="I'm ___ to Miami on Friday."),
  DI('Completá la charla con Tom.',
     [('Tom', 'Are you doing anything tonight?'), ('Vos', '___'), ('Tom', 'Great. Do you want to have dinner with us?')],
     ['No, nothing special.', 'Yes, I did.', 'I was at the hotel.'], 0,
     'Tom pregunta si hacés algo esta noche y después te invita a cenar: tiene sentido que no tengas planes, *Nothing special*.',
     'Tom te invita después: ¿estás libre o no?', 'Preguntar por planes'),
  LI('Escuchá la pregunta y elegí qué significa.', 'What are you going to do tomorrow?',
     ['¿Qué vas a hacer mañana?', '¿Qué hiciste ayer?', '¿Qué estás haciendo ahora?'], 0,
     '*What are you going to do* pregunta por un plan, y *tomorrow* es mañana.',
     '*Going to* habla del futuro.', 'Preguntar por planes'),
  ])

LESSONS = [L1, L2, L3]
