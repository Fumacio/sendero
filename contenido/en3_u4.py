"""Inglés para viajar, Avanzado. Unidad 4: Experiencias.

Las frases en inglés van en cursiva en tarjetas, consignas, explicaciones y pistas (la app las lee con voz en inglés).
En opciones, pares, renglones y textos para completar van sin formato.
Las traducciones van entre comillas “así”.
"""
from autor import *

UNIT = 'Experiencias'

L10 = L('en3-10', 'Experiencias',
  'Contás lo que hiciste alguna vez en la vida, dónde estuviste y lo que ya hiciste o todavía no.',
  ['Alguna vez', 'Estuve en', 'Nunca y ya', 'Todavía no'],
  [
  C('Alguna vez',
    'Para preguntar por experiencias de la vida, sin decir cuándo, se usa *Have you ever* y el participio: *Have you ever eaten Thai food?* (“¿alguna vez comiste comida tailandesa?”).\n\n'
    'En los verbos regulares, el participio es igual al pasado: *visited*, *tried*. Los irregulares tienen su propia forma: *eat* y *eaten*, *see* y *seen*, *fly* y *flown*, *do* y *done*.\n\n'
    "Para responder: *Yes, I have* o *No, I haven't*.\n\n"
    '> **Idea clave:** si decís cuándo, va el pasado de siempre: *I ate Thai food last year*.'),
  MA('Uní cada verbo con su participio.',
     [['Eat', 'Eaten'], ['See', 'Seen'], ['Fly', 'Flown'], ['Do', 'Done']],
     'Son irregulares: el participio no termina en *ed*. Conviene aprenderlos de memoria.',
     'El de *eat* es *eaten*.', 'Have you ever'),
  LI('Escuchá la pregunta y elegí qué quiere saber.', 'Have you ever tried Argentine food?',
     ['Si alguna vez probaste comida argentina', 'Si te gusta la comida argentina', 'Si vas a probar comida argentina mañana'], 0,
     '*Have you ever tried...?* es “¿alguna vez probaste...?”.',
     '*Ever* es “alguna vez”.', 'Have you ever'),

  C('Estuve en',
    'Para decir que estuviste en un lugar y volviste, se usa *been to*:\n\n'
    '- *I have been to Brazil* (“estuve en Brasil”).\n'
    '- *Have you ever been to London?* (“¿alguna vez estuviste en Londres?”).\n\n'
    '*He has gone to London*, en cambio, quiere decir que se fue y todavía está allá.\n\n'
    "Para decir cuántas veces: *once* (una vez), *twice* (dos veces), *three times* (tres veces). Por ejemplo, *I've been to Chile twice*."),
  CH('Tu amigo ya volvió a Tucumán después de un viaje a Londres. ¿Qué frase está bien?', ['He has been to London.', 'He has gone to London.', 'He has went to London.'], 0,
     '*Has been to* dice que estuvo y volvió. *Has gone to* diría que todavía está allá.',
     'Ya volvió.', 'Been to'),
  TY('Escribí en inglés “estuve en Chile dos veces”.', ["I've been to Chile twice.", 'I have been to Chile twice.'],
     "Se dice *I've been to Chile twice*. *Twice* es “dos veces”.",
     'Usá *been to*.', 'Been to'),

  C('Nunca y ya',
    '*Never* (“nunca”) va entre *have* y el participio: *I have never been to Europe* (“nunca estuve en Europa”).\n\n'
    '*Already* (“ya”) dice que algo pasó antes de lo esperado: *I have already booked the hotel* (“ya reservé el hotel”).\n\n'
    'Con *he*, *she* e *it* se usa *has*: *She has never flown* (“ella nunca viajó en avión”).\n\n'
    "Las formas cortas son *I've*, *you've*, *we've*, *they've*, *she's* y *he's*."),
  OR('Ordená las palabras para decir “nunca estuve en Europa”.', ["I've", 'never', 'been', 'to Europe.'],
     '*Never* va entre *have* y el participio: *I have never been*.',
     "Empezá por *I've*.", 'Never y already'),
  DI('Completá la charla con un amigo.',
     [('Amigo', 'Do you need help with the hotel?'), ('Vos', '___'), ('Amigo', 'Great. Then we only need the flights.')],
     ["No, thanks. I've already booked it.", "Yes, I've never been there.", "I haven't seen it."], 0,
     "Tu amigo dice que solo faltan los vuelos, así que el hotel ya estaba: *I've already booked it*.",
     '¿Qué falta según tu amigo?', 'Never y already'),

  C('Todavía no',
    '*Yet* va al final, en preguntas y negaciones:\n\n'
    '- *Have you packed yet?* (“¿ya armaste la valija?”).\n'
    "- *I haven't packed yet* (“todavía no armé la valija”).\n\n"
    'En las afirmativas se usa *already*, y en preguntas y negaciones, *yet*.\n\n'
    '> **Ojo:** en Estados Unidos muchas veces se usa el pasado de siempre con *already* y *yet*: *Did you eat yet?* Las dos formas se entienden.'),
  FI('Completá: todavía no compré las entradas.', ['yet'], ['already', 'never'],
     '*Yet* va al final de las negaciones: *I haven\'t bought the tickets yet*.',
     'Va al final de la frase.', 'Yet',
     text="I haven't bought the tickets ___."),
  LI('Escuchá y elegí qué te preguntan.', 'Have you packed your bag yet? The taxi is coming at six.',
     ['Si ya armaste la valija, porque el taxi viene a las seis', 'Si necesitás una valija nueva', 'Si ya llegó el taxi'], 0,
     '*Have you packed your bag yet?* es “¿ya armaste la valija?”.',
     '*Pack* es “armar la valija”.', 'Yet'),
  ],
  [
  TY('Escribí en inglés la pregunta “¿alguna vez viste la nieve?”.', ['Have you ever seen snow?', 'Have you ever seen the snow?'],
     'Se pregunta *Have you ever seen snow?*. El participio de *see* es *seen*.',
     'Empezá con *Have you ever*.', 'Have you ever'),
  CH('¿Cuál de estas preguntas con *ever* está bien?', ['Have you ever eaten Thai food?', 'Have you ever ate Thai food?', 'Did you ever eaten Thai food?', 'Have you ever eat Thai food?'], 0,
     'Con *have* va el participio: *eaten*. *Ate* es el pasado de siempre, que no va con *have*.',
     'Después de *have* va el participio.', 'Have you ever'),
  LI('Escuchá y elegí qué cuenta.', "I've been to Brazil three times, but I've never been to Chile.",
     ['Fue tres veces a Brasil y nunca a Chile', 'Fue tres veces a Chile y nunca a Brasil', 'Vive en Brasil hace tres años'], 0,
     '*Three times* es “tres veces”, y *never been to Chile*, “nunca estuvo en Chile”.',
     '*Never* es “nunca”.', 'Been to'),
  TF('*She has gone to Paris* quiere decir que fue a París y ya volvió.', False,
     '*Has gone* dice que se fue y todavía está allá. Si ya volvió, se dice *She has been to Paris*.',
     'Pensá en dónde está ahora.', 'Been to'),
  FI('Completá: ella nunca viajó en avión, es su primera vez.', ['never'], ['already', 'yet'],
     '*Never* va entre *has* y el participio: *She has never flown*.',
     'Es “nunca”.', 'Never y already',
     text='She has ___ flown before. This is her first time.'),
  MA('Uní cada forma corta con su forma larga.',
     [["I've already", 'I have already'], ["She's never", 'She has never'], ["We've been", 'We have been'], ["They haven't", 'They have not']],
     "Con el participio, *I've* es *I have* y *she's* es *she has*: son las formas cortas de *have* y *has*.",
     "*She's* acá es *she has*.", 'Never y already'),
  DI('Completá la charla con tu mamá.',
     [('Mamá', 'Have you called the hotel yet?'), ('Vos', '___'), ('Mamá', 'OK, but call them today, please.')],
     ["No, not yet. I'll do it later.", "Yes, I've already called them.", "I've never been there."], 0,
     'Tu mamá te pide que llames hoy, así que todavía no habías llamado: *not yet*.',
     '¿Por qué te pide que llames?', 'Yet'),
  CH('¿Dónde va *yet* en una pregunta?', ['Al final de la pregunta', 'Al principio de la pregunta', 'Antes del participio'], 0,
     '*Yet* va al final de la pregunta, como en *Have you finished yet?*, “¿ya terminaste?”.',
     'Pensá en la pregunta de la valija.', 'Yet'),
  ])


L11 = L('en3-11', 'Describir lugares',
  'Describís lugares con más precisión, decís qué vale la pena, hablás de cantidades y recomendás un destino.',
  ['Adjetivos para lugares', 'Vale la pena', 'Mucho y poco', 'Recomendar un lugar'],
  [
  C('Adjetivos para lugares',
    'Para describir un lugar, más allá de *nice*:\n\n'
    '- *Crowded* (lleno de gente) y *quiet* (tranquilo).\n'
    '- *Lively* (animado) y *peaceful* (sereno).\n'
    '- *Breathtaking* (impresionante) y *charming* (encantador).\n'
    '- *Touristy* (muy turístico) y *overrated* (que no es para tanto).\n'
    '- *Ancient* (antiguo) y *modern* (moderno).\n\n'
    "Para matizar: *very*, *really*, *quite* (bastante) y *a bit* (un poco). Por ejemplo, *It's a bit touristy*."),
  MA('Uní cada adjetivo con su significado.',
     [['Crowded', 'Lleno de gente'], ['Quiet', 'Tranquilo'], ['Lively', 'Animado'], ['Overrated', 'Que no es para tanto']],
     '*Crowded* y *quiet* son opuestos. *Lively* es con mucha vida, y *overrated*, que tiene más fama de la que merece.',
     '*Crowd* es “multitud”.', 'Adjetivos'),
  LI('Escuchá y elegí cómo es el lugar.', "The old town is charming, but it's a bit crowded in summer.",
     ['Encantador, pero en verano hay mucha gente', 'Tranquilo todo el año', 'Feo y vacío en verano'], 0,
     '*Charming* es encantador, y *a bit crowded in summer*, un poco lleno de gente en verano.',
     '*Crowded* tiene que ver con la gente.', 'Adjetivos'),

  C('Vale la pena',
    "- *It's worth visiting* (“vale la pena visitarlo”). Después de *worth*, el verbo va como en *visiting* o *seeing*.\n"
    "- *It's worth it* (“vale la pena”) y *It's not worth it* (“no vale la pena”).\n"
    "- *It's worth the money* (“vale lo que cuesta”).\n"
    '- *Is it worth going to the castle?* (“¿vale la pena ir al castillo?”).\n'
    "- *It's a must* (“es imperdible”)."),
  CH('¿Qué quiere decir *The museum is worth visiting*?', ['Que vale la pena visitar el museo', 'Que el museo es caro', 'Que el museo está cerrado', 'Que hay que pagar para visitarlo'], 0,
     '*Worth visiting* es “vale la pena visitarlo”.',
     '*Worth* es “que vale”.', 'Worth'),
  TY('Escribí en inglés “no vale la pena”.', ["It's not worth it.", 'It is not worth it.', "It isn't worth it."],
     "Se dice *It's not worth it*. Al final va *it*.",
     'Usá *worth it*.', 'Worth'),

  C('Mucho y poco',
    'Para las cantidades:\n\n'
    '- *A lot of* (mucho o muchos): *There are a lot of museums* (“hay muchos museos”).\n'
    '- *Many* va con lo que se cuenta, como *many restaurants*, y *much*, con lo que no se cuenta, como *much traffic*. En las afirmativas se usa más *a lot of*.\n'
    '- *A few* (unos pocos) va con lo que se cuenta, y *a little* (un poco), con lo que no: *a few shops*, *a little time*.\n\n'
    "Para lo que falta: *There isn't much to do* (“no hay mucho para hacer”)."),
  CL('Clasificá cada palabra: ¿va con *many* o con *much*?', ['Con many', 'Con much'],
     [('Museums', 0), ('Restaurants', 0), ('Tourists', 0), ('Traffic', 1), ('Noise', 1), ('Money', 1)],
     '*Museums*, *restaurants* y *tourists* se cuentan, así que van con *many*. *Traffic*, *noise* y *money* no se cuentan: van con *much*.',
     '¿Se pueden contar de a uno?', 'A lot of'),
  DI('Completá la charla en el pueblo.',
     [('Vos', 'Is there much to do in the town?'), ('Señor', '___'), ('Vos', 'Then one day is enough.')],
     ['Not really. There are only a few shops and a church.', 'Yes, there are a lot of museums and theaters.', "It's worth the money."], 0,
     'Si alcanza con un día, es porque no hay mucho para hacer: *only a few shops*.',
     '¿Por qué alcanza con un día?', 'A lot of'),

  C('Recomendar un lugar',
    'Para recomendarle un lugar a otro viajero:\n\n'
    '- *You should definitely go to the lake* (“no dejes de ir al lago”).\n'
    "- *If you like nature, you'll love it* (“si te gusta la naturaleza, te va a encantar”).\n"
    '- *The best time to go is in spring* (“la mejor época para ir es la primavera”).\n'
    '- *Try to avoid the weekends* (“tratá de evitar los fines de semana”).\n'
    "- *Don't miss the view from the top* (“no te pierdas la vista desde arriba”)."),
  LI('Escuchá la recomendación y elegí qué te dicen.', "You should definitely go to the lake. Don't miss the sunset.",
     ['Que no dejes de ir al lago y no te pierdas el atardecer', 'Que el lago está cerrado al atardecer', 'Que el atardecer no vale la pena'], 0,
     "*You should definitely go* es “no dejes de ir”, y *Don't miss the sunset*, “no te pierdas el atardecer”.",
     '*Sunset* es “atardecer”.', 'Recomendar'),
  OR('Ordená las palabras para decir “la mejor época para ir es la primavera”.', ['The best', 'time', 'to go', 'is', 'in spring.'],
     '*The best time to go* es “la mejor época para ir”, y *in spring*, “en primavera”.',
     'Empezá por *The best*.', 'Recomendar'),
  ],
  [
  CH('Un lugar está *crowded*. ¿Cómo es?', ['Lleno de gente', 'Tranquilo', 'Sucio', 'Caro'], 0,
     '*Crowded* es lleno de gente. Lo contrario es *quiet*.',
     '*Crowd* es “multitud”.', 'Adjetivos'),
  TY('Escribí en inglés “es un poco turístico”.', ["It's a bit touristy.", 'It is a bit touristy.', "It's a little touristy.", 'It is a little touristy.'],
     "Se dice *It's a bit touristy*. *A bit* es “un poco”.",
     'Usá *a bit*.', 'Adjetivos'),
  LI('Escuchá la pregunta y elegí qué quiere saber.', 'Is it worth going to the castle? It is far from here.',
     ['Si vale la pena ir al castillo, que queda lejos', 'Dónde queda el castillo', 'Cuánto cuesta ir al castillo'], 0,
     '*Is it worth going?* es “¿vale la pena ir?”, y *far from here*, “lejos de acá”.',
     '*Worth* es “que vale”.', 'Worth'),
  FI('Completá: es caro, pero vale lo que cuesta.', ['worth'], ['worthy', 'with'],
     "*It's worth the money* es “vale lo que cuesta”.",
     'Es la palabra de “vale la pena”.', 'Worth',
     text="It's expensive, but it's ___ the money."),
  CH('¿Cuál de estas frases con *a few* y *a little* está bien?',
     ['We have a little time to see a few shops.', 'We have a few time to see a little shops.', 'We have a little times to see a few shop.'], 0,
     '*A few* va con lo que se cuenta, como *shops*, y *a little*, con lo que no, como *time*.',
     '¿Se puede contar el tiempo de a uno?', 'A lot of'),
  MA('Uní cada cantidad con su significado.',
     [['A lot of', 'Mucho o muchos'], ['A few', 'Unos pocos'], ['A little', 'Un poco'], ['Not much', 'No mucho']],
     '*A lot of* es mucho, *a few* y *a little* son poco, y *not much*, no mucho.',
     '*Few* es “pocos”.', 'A lot of'),
  DI('Completá la charla en el albergue.',
     [('Viajera', "I'm going to the south next month. Any tips?"), ('Vos', '___'), ('Viajera', 'Thanks. I love nature, so it sounds perfect.')],
     ["You should definitely see the glaciers. If you like nature, you'll love it.", "It's not worth it. There isn't much to do.", "I've never been to Europe."], 0,
     'Ella dice que le encanta la naturaleza y que suena perfecto: le recomendaste los glaciares.',
     '*Tips* son “consejos”.', 'Recomendar'),
  TF('*Try to avoid the weekends* es un consejo para ir los fines de semana.', False,
     '*Avoid* es “evitar”: te aconsejan no ir los fines de semana, seguramente porque hay mucha gente.',
     '*Avoid* es “evitar”.', 'Recomendar'),
  ])


L12 = L('en3-12', 'Mensajes y reseñas',
  'Le escribís al anfitrión, mandás un correo formal, escribís una reseña y elegís el tono justo.',
  ['Mensajes al anfitrión', 'Un correo formal', 'Una reseña', 'Formal o informal'],
  [
  C('Mensajes al anfitrión',
    'Para escribirle al dueño de un alquiler temporario, *the host*:\n\n'
    "- *Hi Emma, we've just landed* (“hola Emma, recién aterrizamos”).\n"
    '- *What time can we check in?* (“¿a qué hora podemos entrar?”).\n'
    '- *Could we leave our bags before check-in?* (“¿podemos dejar las valijas antes de la hora de entrada?”).\n'
    '- *Where can we find the keys?* (“¿dónde están las llaves?”).\n'
    '- *Thanks for everything. We had a great stay* (“gracias por todo, la pasamos muy bien”).'),
  CH('Llegás temprano y querés dejar las valijas antes de entrar. ¿Qué le escribís al anfitrión?',
     ['Could we leave our bags before check-in?', 'Could we have the bill, please?', 'Could you send someone to fix it?', 'Could you recommend a restaurant?'], 0,
     '*Leave our bags* es “dejar las valijas”, y *before check-in*, antes de la hora de entrada.',
     '*Leave* es “dejar”.', 'Anfitrión'),
  LI('Escuchá el mensaje y elegí qué dice.', "Hi Emma, we've just landed. What time can we check in?",
     ['Que recién aterrizaron y pregunta a qué hora pueden entrar', 'Que perdieron el vuelo', 'Que ya se fueron del departamento'], 0,
     "*We've just landed* es “recién aterrizamos”, y *What time can we check in?*, “¿a qué hora podemos entrar?”.",
     '*Just* acá es “recién”.', 'Anfitrión'),

  C('Un correo formal',
    'Para escribirle a un hotel o a una empresa, el correo es más formal:\n\n'
    '- Empieza con *Dear Sir or Madam* si no sabés el nombre.\n'
    '- Va al grano: *I am writing to ask about...* (“le escribo para consultar por...”).\n'
    '- Pide con cortesía: *Could you please...?* o *I would be grateful if you could...* (“le agradecería si pudiera...”).\n'
    '- Cierra con *Kind regards* y tu nombre.\n\n'
    "> **Ojo:** en un correo formal van las formas largas: *I am* y *I would*, no *I'm* ni *I'd*."),
  OR('Ordená el correo formal.',
     ['Dear Sir or Madam,', 'I am writing to ask about your rooms for May.', 'Could you please send me your prices?', 'Kind regards, Laura'],
     'Primero el saludo, después para qué escribís, después el pedido y al final el cierre con tu nombre.',
     'Empieza con *Dear*.', 'Correo formal', order_ok=True),
  MA('Uní cada parte del correo con su significado.',
     [['Dear Sir or Madam,', 'Estimados señores:'], ['I am writing to ask about...', 'Le escribo para consultar por...'],
      ['I would be grateful if...', 'Le agradecería si...'], ['Kind regards,', 'Saludos cordiales,']],
     'Son las frases fijas de un correo formal: el saludo, para qué escribís, el pedido y el cierre.',
     '*Grateful* es “agradecido”.', 'Correo formal'),

  C('Una reseña',
    'Una buena reseña, *a review*, dice qué estuvo bien, qué no y para quién es:\n\n'
    '- *The location was perfect* (“la ubicación era perfecta”).\n'
    '- *The staff were very friendly* (“el personal fue muy amable”).\n'
    '- *The only problem was the noise at night* (“el único problema fue el ruido de noche”).\n'
    '- *I would recommend it to families* (“lo recomendaría para familias”).\n\n'
    'La puntuación va con estrellas: *five stars* es lo máximo.'),
  LI('Escuchá la reseña y elegí qué opina.', 'The location was perfect and the staff were very friendly. The only problem was the noise at night.',
     ['Buena ubicación y personal amable, pero ruido de noche', 'Mala ubicación, pero silencioso', 'Personal antipático y mucho ruido de día'], 0,
     '*The location was perfect* y *the staff were very friendly* son lo bueno. *The noise at night* fue el problema.',
     '*Noise* es “ruido”.', 'Reseña'),
  TY('Escribí en inglés “lo recomendaría para familias”.', ['I would recommend it to families.', "I'd recommend it to families.", 'I would recommend it for families.', "I'd recommend it for families."],
     'Se dice *I would recommend it to families*. *Would* es el condicional: “recomendaría”.',
     'Empezá con *I would*.', 'Reseña'),

  C('Formal o informal',
    'Lo que cambia entre un correo formal y un mensaje informal:\n\n'
    '- Saludo: *Dear Sir or Madam* o *Hi*.\n'
    '- Pedido: *Could you please...?* o *Can you...?*\n'
    "- Formas: *I am* o *I'm*.\n"
    '- Cierre: *Kind regards* o *Thanks, see you soon*.\n\n'
    'Con el anfitrión de un alquiler temporario alcanza con un tono amable e informal. Con un hotel, una empresa o un consulado, conviene el formal.'),
  CL('Clasificá cada frase: ¿es formal o informal?', ['Formal', 'Informal'],
     [('Dear Sir or Madam,', 0), ('Kind regards,', 0), ('I am writing to confirm my booking.', 0), ('Hi Emma,', 1), ('See you soon.', 1), ("Thanks a lot, I'm so happy.", 1)],
     'Las formales usan frases fijas y formas largas. Las informales son cortas y usan formas como *I\'m*.',
     'Fijate en *I am* y *I\'m*.', 'Formal o informal'),
  DI('Completá el mensaje con el anfitrión.',
     [('Anfitrión', 'Hi. Welcome to London. Did you find the keys?'), ('Vos', '___')],
     ['Yes, thanks. The flat is lovely.', 'Dear Sir or Madam, I am writing to confirm the keys.', 'Kind regards, the keys.'], 0,
     'El anfitrión te escribe en tono informal, así que respondés igual. *Flat* es departamento en el Reino Unido.',
     'Respondé en el mismo tono.', 'Formal o informal'),
  ],
  [
  TY('Escribí en inglés la pregunta para el anfitrión: “¿dónde están las llaves?”.', ['Where can we find the keys?', 'Where are the keys?', 'Where can I find the keys?'],
     'Se pregunta *Where can we find the keys?*, o más corto, *Where are the keys?*, “¿dónde están las llaves?”.',
     'Llaves es *keys*.', 'Anfitrión'),
  FI('Completá el mensaje de despedida: gracias por todo, la pasamos muy bien.', ['stay'], ['star', 'stage'],
     '*We had a great stay* es “la pasamos muy bien” en un alojamiento: *stay* es la estadía.',
     'Es la estadía.', 'Anfitrión',
     text='Thanks for everything. We had a great ___.'),
  CH('¿Cómo empezás un correo formal a un hotel si no sabés el nombre de quien lo va a leer?', ['Dear Sir or Madam,', 'Hi there,', 'Hey,', 'See you soon,'], 0,
     '*Dear Sir or Madam* es el saludo formal cuando no sabés el nombre.',
     'Es el saludo formal.', 'Correo formal'),
  LI('Escuchá el correo y elegí para qué escribe.', 'I am writing to confirm my booking for the fifth of May.',
     ['Para confirmar su reserva del 5 de mayo', 'Para cancelar su reserva', 'Para pedir un descuento en mayo'], 0,
     '*I am writing to confirm my booking* es “le escribo para confirmar mi reserva”.',
     '*Confirm* es “confirmar”.', 'Correo formal'),
  MA('Uní cada palabra de una reseña con su significado.',
     [['Location', 'Ubicación'], ['Staff', 'Personal'], ['Noise', 'Ruido'], ['Review', 'Reseña']],
     'Son las palabras que más aparecen en las reseñas de hoteles.',
     '*Staff* son los que trabajan ahí.', 'Reseña'),
  CH('En una reseña querés decir que el personal fue muy amable. ¿Qué escribís?', ['The staff were very friendly.', 'The staff were very crowded.', 'The staff were worth visiting.'], 0,
     '*Friendly* es “amable”. *Crowded* y *worth visiting* son para lugares.',
     '*Friendly* es “amable”.', 'Reseña'),
  TF("En un correo formal conviene escribir *I would* en lugar de *I'd*.", True,
     'En los correos formales van las formas largas: *I would*, *I am*.',
     'Las formas cortas son informales.', 'Formal o informal'),
  CH('¿A quién le escribirías con un tono formal?', ['Al hotel, para pedir una factura', 'A un amigo que conociste en el viaje', 'Al anfitrión, para avisar que llegaste'], 0,
     'A un hotel o una empresa se le escribe formal. A un amigo o al anfitrión, alcanza con un tono amable e informal.',
     'Pensá en una empresa.', 'Formal o informal'),
  ])

LESSONS = [L10, L11, L12]
