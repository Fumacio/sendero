"""Inglés para viajar, Intermedio. Unidad 3: Contar lo que pasó.

Las frases en inglés van en cursiva en tarjetas, consignas, explicaciones y pistas (la app las lee con voz en inglés).
En opciones, pares, renglones y textos para completar van sin formato.
Las traducciones van entre comillas “así”.
"""
from autor import *

UNIT = 'Contar lo que pasó'

L7 = L('en2-07', 'El pasado de los verbos regulares',
  'Contás lo que hiciste con los verbos regulares, usás was y were, preguntás con did y negás con didn’t.',
  ['El pasado de los verbos regulares', 'Was y were', 'Preguntas con did', 'Negaciones con didn’t'],
  [
  C('El pasado de los verbos regulares',
    'La mayoría de los verbos forman el pasado agregando *ed*: *visit* pasa a *visited*, *walk* a *walked* y *book* a *booked*. Si el verbo termina en *e*, se agrega solo la *d*: *arrive*, *arrived*. Y si termina en consonante y *y*, la *y* cambia por *i* antes de *ed*: *try*, *tried*.\n\n'
    'La misma forma sirve para todas las personas: *I visited*, *she visited*, *they visited*.\n\n'
    '> **Ojo:** la terminación suena de tres formas. En *walked* casi no se oye, “uókt”; en *visited* se agrega una sílaba, “vísitid”; y en *arrived* suena como una *d* suave, “arráivd”.'),
  FI('Completá: ayer visitamos el museo.', ['visited'], ['visit', 'visits'],
     '*Yesterday* pide pasado: *visited*. *Visit* y *visits* son presente.',
     'Es algo que ya pasó.', 'Pasado regular',
     text='Yesterday we ___ the museum.'),
  LI('Escuchá y elegí qué hicieron.', 'We walked to the beach.',
     ['Caminaron hasta la playa', 'Caminan en la playa todos los días', 'Van a caminar a la playa'], 0,
     '*Walked* es el pasado de *walk*, “caminar”: ya pasó.',
     'La terminación de *walked* casi no se oye, pero dice que ya pasó.', 'Pasado regular'),

  C('*Was* y *were*',
    'El pasado de *to be* tiene dos formas:\n\n'
    '- *Was* con *I*, *he*, *she* e *it*: *The hotel was great* (“el hotel estuvo genial”).\n'
    '- *Were* con *you*, *we* y *they*: *We were tired* (“estábamos cansados”).\n\n'
    "Para negar: *wasn't* y *weren't*, como en *It wasn't expensive* (“no fue caro”). Para preguntar se da vuelta el orden: *Was it expensive?* (“¿fue caro?”), *Were you there?* (“¿estabas ahí?”).\n\n"
    'Para preguntar cómo estuvo algo: *How was the trip?* (“¿cómo estuvo el viaje?”).'),
  FI('Completá: el vuelo fue muy largo y estábamos cansados.', ['was', 'were'], ['is'],
     'Con *the flight*, que es uno, va *was*. Con *we* va *were*.',
     '*Was* va con una cosa y *were*, con *we*.', 'Was y were',
     text='The flight ___ very long and we ___ tired.'),
  DI('Completá la charla con una amiga.',
     [('Amiga', 'How was the hotel?'), ('Vos', '___'), ('Amiga', 'Great. I want to go there too.')],
     ['It was great, and very clean.', 'It is on the left.', "I'm staying for two weeks."], 0,
     'Te preguntan cómo estuvo el hotel, *How was the hotel?*, y se responde con *was*: *It was great*.',
     '*How was* pregunta cómo estuvo algo.', 'Was y were'),

  C('Preguntas con *did*',
    'Para preguntar en pasado con los demás verbos se usa *did*, y el verbo vuelve a su forma básica, sin *ed*:\n\n'
    '- *Did you visit the museum?* (“¿visitaste el museo?”). No se dice *Did you visited*.\n'
    "- Se responde corto: *Yes, I did* o *No, I didn't*.\n\n"
    'Con palabras de pregunta:\n\n'
    '- *What did you do?* (“¿qué hiciste?”).\n'
    '- *Where did you stay?* (“¿dónde te alojaste?”).\n'
    '- *How long did you stay?* (“¿cuánto tiempo te quedaste?”).'),
  CH('¿Qué pregunta en pasado está bien armada?', ['Did you visit the museum?', 'Did you visited the museum?', 'You did visit the museum?', 'Visited you the museum?'], 0,
     'Con *did*, el verbo queda en su forma básica: *Did you visit*. El pasado ya lo marca *did*.',
     'El pasado se marca una sola vez.', 'Preguntas con did'),
  TY('Escribí en inglés la pregunta “¿dónde te alojaste?”.', ['Where did you stay?'],
     'Se pregunta con *did* y el verbo en su forma básica, *stay*: *Where did you stay?*, “¿dónde te alojaste?”.',
     'Empezá con *Where did*.', 'Preguntas con did'),

  C("Negaciones con *didn't*",
    "Para negar en pasado se usa *didn't*, la forma corta de *did not*, y otra vez el verbo en su forma básica:\n\n"
    "- *I didn't like the food* (“no me gustó la comida”).\n"
    "- *We didn't visit the castle* (“no visitamos el castillo”).\n\n"
    "Con *was* y *were* no hace falta *did*: se niega directo, *It wasn't expensive*, *We weren't late*.\n\n"
    "> **Idea clave:** después de *did* o *didn't*, el verbo va siempre sin *ed*."),
  OR('Ordená las palabras para decir “no reservamos el tour”.', ['We', "didn't", 'book', 'the tour.'],
     "Se niega con *didn't* y el verbo en su forma básica: *We didn't book the tour*.",
     'Empezá por *We*.', 'Negaciones'),
  TF("*I didn't liked the food* está bien escrita.", False,
     "Después de *didn't* el verbo va en su forma básica: *I didn't like the food*. El pasado ya lo marca *didn't*.",
     "¿Cómo queda el verbo después de *didn't*?", 'Negaciones'),
  ],
  [
  TY('Escribí el pasado de *arrive*.', ['arrived'],
     'Como *arrive* termina en *e*, se agrega solo la *d*: *arrived*.',
     'Termina en *e*.', 'Pasado regular'),
  MA('Uní cada verbo con su pasado.',
     [['Walk', 'Walked'], ['Arrive', 'Arrived'], ['Try', 'Tried'], ['Book', 'Booked']],
     'Casi todos agregan *ed*. Los que terminan en *e* agregan solo la *d*, y en los que terminan en consonante y *y*, la *y* cambia por *i*.',
     'Mirá cómo termina cada verbo.', 'Pasado regular'),
  LI('Escuchá y elegí qué cuenta.', 'The weather was terrible, but the people were very nice.',
     ['El clima estuvo horrible, pero la gente fue muy amable', 'El clima estuvo lindo y la gente también', 'La gente fue antipática, pero el clima estuvo lindo'], 0,
     '*The weather was terrible* es “el clima estuvo horrible”, y *the people were very nice*, “la gente fue muy amable”.',
     '*Nice* es “amable” o “lindo”.', 'Was y were'),
  FI('Completá: estábamos en el aeropuerto a las seis.', ['were'], ['was', 'be'],
     'Con *we* va *were*: *We were at the airport*.',
     '¿Qué forma va con *we*?', 'Was y were',
     text='We ___ at the airport at six.'),
  DI('Completá la charla con un amigo.',
     [('Amigo', 'Did you visit the castle?'), ('Vos', '___'), ('Amigo', 'Oh, why not?')],
     ["No, I didn't.", 'Yes, I did.', 'Yes, I was.'], 0,
     "Tu amigo pregunta *why not?*, “¿por qué no?”, así que le dijiste que no: *No, I didn't*.",
     'Mirá qué te pregunta después.', 'Preguntas con did'),
  LI('Escuchá la pregunta y elegí qué significa.', 'What did you do yesterday?',
     ['¿Qué hiciste ayer?', '¿Qué vas a hacer mañana?', '¿Qué estás haciendo?'], 0,
     '*What did you do* es “¿qué hiciste?”, y *yesterday*, ayer.',
     '*Did* marca el pasado.', 'Preguntas con did'),
  TY('Escribí en inglés “no me gustó el hotel”.', ["I didn't like the hotel.", 'I did not like the hotel.'],
     "Se niega con *didn't* y el verbo en su forma básica: *I didn't like the hotel*.",
     "Usá *didn't like*.", 'Negaciones'),
  CH('¿Cuál de estas frases está bien escrita en pasado?', ["It wasn't expensive.", "It didn't expensive.", "It didn't was expensive."], 0,
     "Con *was* no hace falta *did*: se niega directo, *It wasn't expensive*.",
     '*Expensive* no es un verbo.', 'Negaciones'),
  ])


L8 = L('en2-08', 'Verbos irregulares de viaje',
  'Usás los verbos irregulares que más aparecen en un viaje, contás cuando algo salió mal y preguntás con did.',
  ['Went, took y saw', 'Ate, bought y flew', 'Cuando algo sale mal', 'Preguntas y negaciones'],
  [
  C('*Went*, *took* y *saw*',
    'Muchos de los verbos más usados no terminan en *ed* en pasado: cambian de forma, y hay que aprenderlos de memoria.\n\n'
    '- *Go* pasa a *went*: *We went to London* (“fuimos a Londres”).\n'
    '- *Take* pasa a *took*: *I took a lot of photos* (“saqué muchas fotos”).\n'
    '- *See* pasa a *saw*: *We saw the Statue of Liberty* (“vimos la Estatua de la Libertad”).\n'
    '- *Have* pasa a *had*: *We had a great time* (“la pasamos genial”).\n'
    '- *Get* pasa a *got*: *We got to the hotel at ten* (“llegamos al hotel a las diez”).'),
  MA('Uní cada verbo de viaje con su pasado.',
     [['Go', 'Went'], ['Take', 'Took'], ['See', 'Saw'], ['Have', 'Had']],
     'Son irregulares: no agregan *ed*, cambian de forma. *Go* y *went* ni siquiera se parecen.',
     'Ninguno termina en *ed*.', 'Irregulares'),
  LI('Escuchá y elegí qué hicieron.', 'We went to the beach and took a lot of photos.',
     ['Fueron a la playa y sacaron muchas fotos', 'Van a ir a la playa a sacar fotos', 'Fueron a la playa, pero no sacaron fotos'], 0,
     '*Went* es el pasado de *go* y *took*, el de *take*: ya fueron y ya sacaron las fotos.',
     '*Took a lot of photos* es “sacaron muchas fotos”.', 'Irregulares'),

  C('*Ate*, *bought* y *flew*',
    'Más verbos irregulares que vas a usar para contar un viaje:\n\n'
    '- *Eat* pasa a *ate*: *We ate fish by the sea* (“comimos pescado frente al mar”).\n'
    '- *Buy* pasa a *bought*: *I bought a jacket* (“me compré una campera”).\n'
    '- *Fly* pasa a *flew*: *We flew to Miami* (“volamos a Miami”).\n'
    '- *Sleep* pasa a *slept*: *I slept on the plane* (“dormí en el avión”).\n'
    '- *Leave* pasa a *left*: *We left at six* (“salimos a las seis”).\n\n'
    '> **Ojo:** *bought* suena “bot”: la g y la h no se pronuncian.'),
  FI('Completá: me compré una campera y volamos a Londres.', ['bought', 'flew'], ['ate'],
     '*Bought* es el pasado de *buy*, comprar, y *flew* el de *fly*, volar.',
     'Una cosa se compra y a una ciudad se vuela.', 'Irregulares',
     text='I ___ a jacket and we ___ to London.'),
  TY('Escribí en inglés “comimos en un restaurante italiano”.', ['We ate at an Italian restaurant.', 'We ate in an Italian restaurant.'],
     '*Ate* es el pasado de *eat*. Las nacionalidades van con mayúscula: *Italian*.',
     'El pasado de *eat* es *ate*.', 'Irregulares'),

  C('Cuando algo sale mal',
    'Para contar los problemas del viaje:\n\n'
    '- *We got lost* (“nos perdimos”), de *get lost*.\n'
    '- *I lost my phone* (“perdí el teléfono”), de *lose*.\n'
    '- *I left my jacket on the bus* (“me olvidé la campera en el colectivo”), de *leave*.\n'
    '- *We missed the train* (“perdimos el tren”): *miss* es regular.\n'
    '- *The car broke down* (“se rompió el auto”), de *break down*.\n\n'
    '> **Ojo:** perder un objeto es *lose*, y perder un transporte, *miss*.'),
  CH('Querés contar que ayer te perdiste en la ciudad. ¿Qué decís?', ['I got lost yesterday.', 'I lost yesterday.', 'I get lost yesterday.', 'I missed yesterday.'], 0,
     '*Got lost* es “me perdí”. *I lost* necesita algo perdido, como *I lost my phone*.',
     'Perderse es *get lost*, y en pasado...', 'Algo salió mal'),
  DI('Completá el diálogo en la recepción.',
     [('Recepcionista', 'You look tired. Are you OK?'), ('Vos', '___'), ('Recepcionista', 'Oh no. Next time, take a map from the front desk.')],
     ['Yes. We got lost in the old town.', 'Yes. We ate a lot.', 'Yes. The room was great.'], 0,
     'La recepcionista te ofrece un mapa para la próxima vez: le contaste que se perdieron, *We got lost*.',
     '¿Para qué te serviría un mapa?', 'Algo salió mal'),

  C('Preguntas y negaciones',
    'Con los irregulares también se pregunta y se niega con *did*, y el verbo vuelve a su forma básica:\n\n'
    '- *Did you go to the museum?* No se dice *Did you went*.\n'
    '- *What did you see?* (“¿qué viste?”).\n'
    '- *Where did you buy that?* (“¿dónde compraste eso?”).\n'
    "- *We didn't go to the beach* (“no fuimos a la playa”).\n\n"
    "> **Idea clave:** la forma irregular, como *went* o *saw*, se usa solo en frases afirmativas. Con *did* y *didn't* vuelve *go* o *see*."),
  CH('¿Qué pregunta con *did* está bien armada?', ['Did you see the show?', 'Did you saw the show?', 'Did you seen the show?'], 0,
     'Con *did*, el verbo va en su forma básica: *Did you see*. *Saw* se usa solo en frases afirmativas.',
     'El pasado lo marca *did*.', 'Preguntas'),
  LI('Escuchá la pregunta y elegí qué significa.', 'Where did you buy that hat?',
     ['¿Dónde compraste ese sombrero?', '¿Cuánto te costó ese sombrero?', '¿Dónde vas a comprar un sombrero?'], 0,
     '*Where did you buy* es “¿dónde compraste?”. *Hat* es sombrero.',
     '*Where* pregunta por un lugar.', 'Preguntas'),
  ],
  [
  TY('Escribí el pasado de *go*.', ['went'],
     '*Go* es irregular: su pasado es *went*, que no se parece en nada.',
     'No termina en *ed*.', 'Irregulares'),
  CH('¿Qué quiere decir *I took a taxi to the hotel*?', ['Tomé un taxi al hotel.', 'Voy a tomar un taxi al hotel.', 'Tomo un taxi al hotel todos los días.'], 0,
     '*Took* es el pasado de *take*: ya lo hiciste.',
     '*Took* es pasado.', 'Irregulares'),
  MA('Uní cada verbo irregular con su pasado.',
     [['Eat', 'Ate'], ['Buy', 'Bought'], ['Fly', 'Flew'], ['Sleep', 'Slept']],
     'Son irregulares y conviene aprenderlos de memoria: *ate*, *bought*, *flew* y *slept*.',
     '*Bought* suena “bot”.', 'Irregulares'),
  LI('Escuchá y elegí qué le pasó.', 'I slept nine hours. I was very tired.',
     ['Durmió nueve horas porque estaba muy cansado', 'Durmió poco y está cansado', 'Va a dormir nueve horas'], 0,
     '*Slept* es el pasado de *sleep*, y *I was very tired* es “estaba muy cansado”.',
     '*Slept* viene de *sleep*, “dormir”.', 'Irregulares'),
  FI('Completá: te olvidaste la campera en el colectivo.', ['left'], ['leave', 'went'],
     '*Left* es el pasado de *leave*: *I left my jacket on the bus*, “me olvidé la campera en el colectivo”.',
     'Es el pasado de *leave*.', 'Algo salió mal',
     text='I ___ my jacket on the bus.'),
  TF('*We got lost* quiere decir “nos perdimos”.', True,
     '*Get lost* es perderse, y su pasado es *got lost*.',
     '*Got* es el pasado de *get*.', 'Algo salió mal'),
  DI('Completá la charla con una amiga.',
     [('Amiga', 'Did you see the Statue of Liberty?'), ('Vos', '___'), ('Amiga', 'Wow. What else did you see?')],
     ['Yes, we did. It was amazing.', "No, I don't.", 'Yes, I saw.'], 0,
     "A una pregunta con *did* se responde con *did*: *Yes, we did*. *I don't* sería presente.",
     'La respuesta corta repite *did*.', 'Preguntas'),
  OR('Ordená las palabras para preguntar “¿qué compraste en el mercado?”.', ['What', 'did', 'you', 'buy', 'at the market?'],
     'La pregunta lleva *did* y el verbo en su forma básica, *buy*, aunque el pasado sea *bought*.',
     'Empezá por *What*.', 'Preguntas'),
  ])


L9 = L('en2-09', 'Contar tu día',
  'Contás un día de viaje en orden, decís cuándo pasó cada cosa y unís las ideas con because, so y but.',
  ['First, then y finally', 'Ago y last', 'Because, so y but', 'Un relato corto'],
  [
  C('*First*, *then* y *finally*',
    'Para contar las cosas en orden:\n\n'
    '- *First*: primero.\n- *Then* o *after that*: después.\n- *Later*: más tarde.\n- *Finally*: al final.\n\n'
    'Un día completo: *First, we had breakfast. Then we went to the market. After that, we took a boat tour. Finally, we had dinner by the river.*'),
  OR('Ordená las frases para contar el día.',
     ['First, we had breakfast.', 'Then we went to the market.', 'After that, we took a boat tour.', 'Finally, we had dinner.'],
     '*First* va al principio y *finally* al final. *Then* y *after that* van en el medio, en el orden en que pasaron las cosas.',
     'Empezá por la frase con *First*.', 'En orden', order_ok=True),
  LI('Escuchá y elegí en qué orden hicieron las cosas.', 'First we went to the museum, and then we had lunch.',
     ['Primero el museo y después el almuerzo', 'Primero el almuerzo y después el museo', 'Solo fueron al museo'], 0,
     '*First* marca lo primero, el museo, y *then*, lo que vino después: el almuerzo.',
     '*Then* es “después”.', 'En orden'),

  C('*Ago* y *last*',
    'Para decir cuándo pasó algo:\n\n'
    '- *Ago* va después del tiempo: *two days ago* (“hace dos días”), *a week ago* (“hace una semana”).\n'
    '- *Last* va antes: *last night* (“anoche”), *last week* (“la semana pasada”), *last year* (“el año pasado”).\n'
    '- *Yesterday* es ayer, y *yesterday morning*, ayer a la mañana.\n\n'
    '> **Ojo:** “hace dos días” no se dice *before two days*: es *two days ago*.'),
  FI('Completá: llegamos hace tres días.', ['ago'], ['last', 'yesterday'],
     '*Ago* va después del tiempo: *three days ago*, “hace tres días”.',
     'Es la palabra que va después de *three days*.', 'Ago y last',
     text='We arrived three days ___.'),
  CH('¿Cómo se dice “anoche” en inglés?', ['Last night', 'Night last', 'Ago night'], 0,
     '“Anoche” es *last night*. *Last* va antes de la palabra de tiempo.',
     '*Last* va adelante.', 'Ago y last'),

  C('*Because*, *so* y *but*',
    'Para unir ideas:\n\n'
    '- *Because* (“porque”) da la causa: *We took a taxi because it was raining*.\n'
    '- *So* (“así que”) da la consecuencia: *It was raining, so we took a taxi*.\n'
    '- *But* (“pero”) marca un contraste: *The hotel was small but very clean*.\n\n'
    '> **Idea clave:** con *because* primero viene lo que pasó y después la causa. Con *so*, primero la causa y después lo que pasó.'),
  FI('Completá: hacía mucho calor, así que fuimos a la playa.', ['so'], ['because', 'or'],
     '*So* es “así que”: el calor es la causa y la playa, la consecuencia.',
     'Lo que sigue es una consecuencia.', 'Because y so',
     text='It was very hot, ___ we went to the beach.'),
  DI('Completá la charla con un amigo.',
     [('Amigo', 'Why did you take a taxi?'), ('Vos', '___')],
     ['Because it was raining.', 'So it was raining.', 'But it was raining.'], 0,
     'A *Why?*, “¿por qué?”, se responde con *because*, “porque”.',
     '*Why* pregunta por la causa.', 'Because y so'),

  C('Un relato corto',
    'Con el pasado, las palabras de orden y los conectores ya podés contar un día entero:\n\n'
    '> *Last Saturday we went to the mountains. First, we took a bus at seven. Then we walked for three hours. The view was beautiful, but it was very cold, so we had hot chocolate in a small café. Finally, we came back to the hotel at night. We were tired but happy.*\n\n'
    'Fijate que casi todo está en pasado: *went*, *took*, *walked*, *was*, *had*, *came*. *Came* es el pasado de *come*, “volver” o “venir”.'),
  LI('Escuchá el relato y elegí qué pasó.', 'Last Saturday we went to the mountains. It was very cold, so we had hot chocolate.',
     ['Hacía frío, así que tomaron chocolate caliente', 'Hacía calor, así que fueron a la montaña', 'Tomaron chocolate porque estaban cansados'], 0,
     '*It was very cold* es “hacía mucho frío”, y *so we had hot chocolate*, “así que tomamos chocolate caliente”.',
     '*Cold* es frío.', 'Relato'),
  TY('Escribí en inglés “ayer fuimos a la playa”.', ['Yesterday we went to the beach.', 'We went to the beach yesterday.'],
     '*Went* es el pasado de *go*. *Yesterday* puede ir al principio o al final.',
     'El pasado de *go* es *went*.', 'Relato'),
  ],
  [
  CH('¿Qué palabra usás para contar lo último que hiciste en el día?', ['Finally', 'First', 'Then'], 0,
     '*Finally* es “al final”. *First* es para lo primero y *then*, para lo que sigue.',
     'Es lo último.', 'En orden'),
  DI('Completá la charla con una amiga.',
     [('Amiga', 'What did you do in the morning?'), ('Vos', '___'), ('Amiga', 'And after that?'), ('Vos', 'Then we went to a museum.')],
     ['First we had breakfast at the hotel.', 'Finally we went to bed.', 'Last week.'], 0,
     'Te preguntan por la mañana y después dicen *And after that?*: lo primero que hicieron, *First we had breakfast*.',
     'Es lo primero de la mañana.', 'En orden'),
  LI('Escuchá y elegí cuándo llegaron.', 'We arrived in Chicago two days ago.',
     ['Hace dos días', 'Dentro de dos días', 'Hace dos semanas'], 0,
     '*Two days ago* es “hace dos días”.',
     '*Ago* es “hace”.', 'Ago y last'),
  TY('Escribí en inglés “la semana pasada”.', ['last week'],
     '“La semana pasada” es *last week*: *last* va antes.',
     'Semana es *week*.', 'Ago y last'),
  CH('¿Qué frase tiene sentido?', ['We stayed inside because it was raining.', 'We stayed inside so it was raining.', 'It was raining because we stayed inside.'], 0,
     'Se quedaron adentro por la lluvia: la causa, la lluvia, va después de *because*.',
     '¿Qué fue la causa y qué la consecuencia?', 'Because y so'),
  MA('Uní cada conector con su significado.',
     [['Because', 'Porque'], ['So', 'Así que'], ['But', 'Pero'], ['After that', 'Después de eso']],
     '*Because* da la causa, *so* la consecuencia y *but* marca un contraste. *After that* ordena.',
     '*But* es para contrastar.', 'Because y so'),
  OR('Ordená las palabras para decir “el hotel era chico, pero muy limpio”.', ['The hotel', 'was', 'small', 'but', 'very clean.'],
     '*Was* va con el hotel y *but* une las dos ideas que contrastan: chico, pero limpio.',
     'Empezá por *The hotel*.', 'Relato'),
  LI('Escuchá el final del relato y elegí cómo estaban.', 'We were tired but happy.',
     ['Cansados, pero contentos', 'Contentos porque descansaron', 'Ni cansados ni contentos'], 0,
     '*Tired* es cansado y *happy*, contento. *But* une las dos cosas.',
     '*Tired* es “cansado”.', 'Relato'),
  ])

LESSONS = [L7, L8, L9]
