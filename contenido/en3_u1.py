"""Inglés para viajar, Avanzado. Unidad 1: Comparar y elegir.

Las frases en inglés van en cursiva en tarjetas, consignas, explicaciones y pistas (la app las lee con voz en inglés).
En opciones, pares, renglones y textos para completar van sin formato.
Las traducciones van entre comillas “así”.
"""
from autor import *

UNIT = 'Comparar y elegir'

L1 = L('en3-01', 'Comparar',
  'Comparás hoteles, vuelos y lugares: más barato, más cómodo, el mejor y tan bueno como.',
  ['Más barato y más cómodo', 'Comparar con than', 'El mejor y el más', 'Tan bueno como'],
  [
  C('Más barato y más cómodo',
    'Para comparar dos cosas, el adjetivo cambia según su largo:\n\n'
    '- Los cortos agregan *er*: *cheap* pasa a *cheaper* (“más barato”), *fast* a *faster*. Si terminan en *e*, solo *r*: *nice*, *nicer*.\n'
    '- Los que terminan en consonante y *y* cambian la *y* por *i*: *easy* pasa a *easier*.\n'
    '- Los largos llevan *more* adelante: *more comfortable* (“más cómodo”), *more expensive* (“más caro”).\n\n'
    'Y hay tres irregulares que conviene saber de memoria: *good* pasa a *better*, *bad* a *worse* y *far* a *farther*.'),
  MA('Uní cada adjetivo con su comparativo.',
     [['Cheap', 'Cheaper'], ['Easy', 'Easier'], ['Good', 'Better'], ['Expensive', 'More expensive']],
     'Los cortos agregan *er*, como *cheaper*. *Easy* cambia la *y* por *i*. *Good* es irregular, y los largos como *expensive* llevan *more*.',
     'Uno de ellos es irregular.', 'Comparativos'),
  TY('Escribí en inglés “más cómodo”.', ['more comfortable'],
     '*Comfortable* es un adjetivo largo, así que lleva *more* adelante: *more comfortable*.',
     'Es un adjetivo largo.', 'Comparativos'),

  C('Comparar con *than*',
    'Después del comparativo, lo que comparás va con *than* (“que”):\n\n'
    '- *The train is faster than the bus* (“el tren es más rápido que el colectivo”).\n'
    '- *This hotel is more expensive than that one* (“este hotel es más caro que ese”).\n\n'
    '*That one* (“ese”) evita repetir la palabra. Para decir que la diferencia es grande: *much cheaper* (“mucho más barato”). Y para preguntar: *Which is cheaper, the train or the bus?* (“¿qué es más barato, el tren o el colectivo?”).\n\n'
    '> **Ojo:** no se dice *more cheaper*. Es *cheaper* o *more expensive*, nunca las dos cosas.'),
  FI('Completá: el tren es más rápido que el colectivo.', ['faster', 'than'], ['more', 'that'],
     '*Fast* es corto: su comparativo es *faster*, y lo que comparás va con *than*.',
     '*Than* es “que” cuando comparás.', 'Than',
     text='The train is ___ ___ the bus.'),
  LI('Escuchá y elegí qué conviene según lo que dicen.', 'The bus is much cheaper than the train, but the train is faster.',
     ['El colectivo es mucho más barato y el tren, más rápido', 'El tren es más barato y el colectivo, más rápido', 'Los dos cuestan lo mismo'], 0,
     '*Much cheaper than the train* dice que el colectivo es mucho más barato, y *the train is faster*, que el tren es más rápido.',
     '*But* cambia de tema: del precio a la velocidad.', 'Than'),

  C('El mejor y el más',
    'Para decir que algo es el más de un grupo, se usa *the* con una terminación nueva o con *most*:\n\n'
    '- Cortos: *cheap* pasa a *the cheapest* (“el más barato”) y *big*, a *the biggest* (“el más grande”). Algunos duplican la última letra, como *big*.\n'
    '- Largos: *the most expensive* (“el más caro”), *the most beautiful* (“el más lindo”).\n'
    '- Irregulares: *the best* (“el mejor”) y *the worst* (“el peor”).\n\n'
    'Para decir de dónde: *It is the best restaurant in town* (“es el mejor restaurante de la ciudad”). Se usa *in*, no *of*.'),
  CH('¿Cómo se dice “es el hotel más barato de la ciudad”?',
     ["It's the cheapest hotel in the city.", "It's the most cheap hotel in the city.", "It's the cheaper hotel of the city.", "It's the most cheapest hotel in the city."], 0,
     '*Cheap* es corto, así que el superlativo es *the cheapest*, sin *most*. Y para el lugar se usa *in*.',
     'Fijate cómo queda *the biggest*.', 'Superlativos'),
  DI('Completá la charla con el recepcionista.',
     [('Vos', 'Which is the best restaurant near here?'), ('Recepcionista', '___'), ('Vos', 'Great. Is it expensive?')],
     ["Luigi's. It's the best Italian food in town.", "It's cheaper than the bus.", "It's on time."], 0,
     'Preguntaste cuál es el mejor restaurante, y el recepcionista te nombra uno con *the best*.',
     'Te tiene que nombrar un restaurante.', 'Superlativos'),

  C('Tan bueno como',
    'Para decir que dos cosas son iguales, se usa *as* adelante y atrás del adjetivo, sin cambiarlo:\n\n'
    '- *The new hotel is as good as the old one* (“el hotel nuevo es tan bueno como el viejo”).\n\n'
    'En negativo, marca que una cosa no llega a la otra:\n\n'
    "- *The bus isn't as fast as the train* (“el colectivo no es tan rápido como el tren”).\n\n"
    'Para decir que son parecidos: *similar to*. Para decir que son iguales: *the same as*.'),
  OR('Ordená las palabras para decir “el colectivo no es tan rápido como el tren”.', ['The bus', "isn't", 'as fast', 'as', 'the train.'],
     'La forma es *as* más el adjetivo más *as*: *as fast as*. En negativo, el colectivo no llega a la velocidad del tren.',
     'Empezá por *The bus*.', 'As ... as'),
  TF('*The room is as big as the other one* quiere decir que las dos habitaciones son igual de grandes.', True,
     '*As big as* es “tan grande como”: las dos tienen el mismo tamaño.',
     '*As ... as* compara cosas iguales.', 'As ... as'),
  ],
  [
  CH('¿Cuál es el comparativo de *bad*?', ['Worse', 'Badder', 'More bad', 'Worst'], 0,
     '*Bad* es irregular: *worse* es “peor”. *Worst* es “el peor”, el superlativo.',
     'Es irregular, como *good* y *better*.', 'Comparativos'),
  LI('Escuchá y elegí qué opina.', 'The second hotel is nicer, but it is more expensive.',
     ['El segundo hotel es más lindo, pero más caro', 'El segundo hotel es más barato y más lindo', 'Los dos hoteles son iguales'], 0,
     '*Nicer* es “más lindo” y *more expensive*, “más caro”.',
     '*Nice* es “lindo”.', 'Comparativos'),
  TY('Escribí en inglés “más barato que el taxi”.', ['cheaper than the taxi', 'cheaper than a taxi'],
     '*Cheap* es corto: *cheaper*. Después va *than*: *cheaper than the taxi*.',
     'Usá *than*.', 'Than'),
  CH('¿Cuál de estas comparaciones está bien?', ['This room is bigger than that one.', 'This room is more bigger than that one.', 'This room is bigger that that one.'], 0,
     '*Bigger* ya es el comparativo, así que no lleva *more*, y lo que se compara va con *than*.',
     '*Than* es “que” cuando comparás.', 'Than'),
  MA('Uní cada adjetivo con su superlativo.',
     [['Good', 'The best'], ['Bad', 'The worst'], ['Big', 'The biggest'], ['Beautiful', 'The most beautiful']],
     '*The best* y *the worst* son irregulares. *Big* duplica la *g*, y *beautiful*, que es largo, va con *the most*.',
     'Dos de ellos son irregulares.', 'Superlativos'),
  LI('Escuchá y elegí qué dice del lugar.', 'This is the most beautiful beach in the country.',
     ['Que es la playa más linda del país', 'Que es una playa más linda que otra', 'Que es la playa más grande del país'], 0,
     '*The most beautiful* es “la más linda”, e *in the country*, “del país”.',
     '*Beautiful* es “lindo”.', 'Superlativos'),
  FI('Completá: este café es tan bueno como el otro.', ['as', 'as'], ['than', 'so'],
     'Para decir que son iguales se usa *as good as*: *as* adelante y atrás del adjetivo.',
     'La misma palabra va dos veces.', 'As ... as',
     text='This coffee is ___ good ___ the other one.'),
  DI('Completá la charla en la agencia de viajes.',
     [('Vos', 'Is the morning flight cheaper?'), ('Empleada', "No. It's the same price as the afternoon flight."), ('Vos', '___')],
     ["Then I'll take the morning flight. It's faster.", "Then it's cheaper.", "Then it's the most expensive."], 0,
     '*The same price* dice que cuestan igual. Si el precio no cambia, elegís por otra razón, como la velocidad.',
     '*The same price* es “el mismo precio”.', 'As ... as'),
  ])


L2 = L('en3-02', 'Pedir y dar recomendaciones',
  'Pedís recomendaciones, das consejos con should y respondés con cortesía a lo que te sugieren.',
  ['Qué me recomendás', 'Consejos con should', 'Pedir sugerencias con cortesía', 'Responder a una recomendación'],
  [
  C('Qué me recomendás',
    'Para pedir una recomendación:\n\n'
    '- *What do you recommend?* (“¿qué me recomendás?”).\n'
    '- *Can you recommend a good restaurant?* (“¿me recomendás un buen restaurante?”).\n'
    '- *What should I see in the city?* (“¿qué debería ver en la ciudad?”).\n\n'
    "Para responder: *I recommend the fish* (“te recomiendo el pescado”) o *I'd recommend the museum* (“te recomendaría el museo”).\n\n"
    '> **Ojo:** después de *recommend* va directo la cosa: *I recommend the fish*. No se dice *I recommend you the fish*.'),
  CH('En un restaurante, querés que el mozo te recomiende un plato. ¿Qué preguntás?',
     ['What do you recommend?', 'What do you do?', 'What time is it?', 'Where do you recommend?'], 0,
     '*What do you recommend?* es “¿qué me recomendás?”. *What do you do?* pregunta a qué se dedica.',
     '*Recommend* es “recomendar”.', 'Recomendaciones'),
  LI('Escuchá la recomendación y elegí qué te dicen.', "I'd recommend the fish. It's fresh every day.",
     ['Te recomienda el pescado porque es fresco', 'Dice que el pescado no es fresco', 'Te recomienda otro restaurante'], 0,
     "*I'd recommend the fish* es “te recomendaría el pescado”, y *fresh every day*, “fresco todos los días”.",
     '*Fresh* es “fresco”.', 'Recomendaciones'),

  C('Consejos con *should*',
    '*Should* sirve para dar o pedir un consejo, y va con el verbo en su forma básica:\n\n'
    '- *You should visit the old town* (“tendrías que visitar el casco antiguo”).\n'
    "- *You shouldn't walk there at night* (“no deberías caminar por ahí de noche”).\n"
    '- *Should I book in advance?* (“¿debería reservar con anticipación?”).\n\n'
    'Para un consejo más fuerte se usa *You must* o *You have to*, y para uno muy suave, *You could* (“podrías”).'),
  FI('Completá el consejo: tendrías que probar la comida local.', ['should'], ['would', 'can'],
     '*Should* da un consejo y nunca cambia: *you should*, *she should*. Después va el verbo en su forma básica.',
     'Es la palabra para aconsejar.', 'Should',
     text='You ___ try the local food.'),
  TY("Escribí en inglés la pregunta “¿debería reservar con anticipación?”.", ['Should I book in advance?', 'Should I book ahead?', 'Should I make a reservation in advance?'],
     'Para preguntar, *should* va adelante: *Should I book in advance?*, “¿debería reservar con anticipación?”.',
     'Empezá con *Should I*.', 'Should'),

  C('Pedir sugerencias con cortesía',
    'Con desconocidos conviene preguntar de forma más amable:\n\n'
    '- *Could you suggest a good place to eat?* (“¿podrías sugerirme un buen lugar para comer?”).\n'
    '- *Do you know a good café near here?* (“¿conocés un buen café cerca?”).\n'
    "- *Is there anything you'd recommend?* (“¿hay algo que me recomendarías?”).\n\n"
    'Empezar con *Excuse me* y terminar con *please* hace la pregunta todavía más amable: *Excuse me, could you suggest a good place to eat, please?*'),
  DI('Completá el diálogo en la calle.',
     [('Vos', '___'), ('Señora', "Yes. There's a nice café on the corner. Try the cakes.")],
     ['Excuse me, do you know a good café near here?', 'Excuse me, where is the bank?', 'Excuse me, what time is it?'], 0,
     'La señora te recomienda un café, así que le preguntaste si conocía alguno cerca.',
     'Fijate qué te recomienda.', 'Sugerencias'),
  OR('Ordená las palabras para preguntar con cortesía.', ['Could', 'you', 'suggest', 'a good place', 'to eat?'],
     '*Could you suggest...?* es una forma amable de pedir una sugerencia.',
     'Empezá por *Could*.', 'Sugerencias'),

  C('Responder a una recomendación',
    'Cuando te recomiendan algo:\n\n'
    "- Si te gusta la idea: *That sounds great* (“suena genial”), *Good idea* o *I'll try it* (“lo voy a probar”).\n"
    "- Si no te convence, con cortesía: *Thanks, but I'm not a big fan of fish* (“gracias, pero no me gusta mucho el pescado”) o *Maybe next time* (“quizás la próxima”).\n"
    '- Para agradecer: *Thanks for the tip* (“gracias por el dato”).\n\n'
    "> **Idea clave:** en inglés suena brusco decir solo *No*. Agregá *thanks* y una razón corta."),
  CH('Te recomiendan un tour, pero no te interesa. ¿Qué respondés con cortesía?',
     ["Thanks, but I'm not a big fan of tours.", 'No.', "That sounds great. I'll try it.", 'I recommend the tour.'], 0,
     'Agradecés y das una razón corta: *Thanks, but...*. Un *No* solo suena brusco.',
     'Agradecé y explicá.', 'Responder'),
  MA('Uní cada respuesta a una recomendación con su significado.',
     [['Thanks for the tip.', 'Gracias por el dato.'], ['Maybe next time.', 'Quizás la próxima.'], ["I'll try it.", 'Lo voy a probar.'], ['Good idea.', 'Buena idea.']],
     'Son respuestas para agradecer, aceptar o decir que no con cortesía.',
     '*Tip* es “dato” o “consejo”.', 'Responder'),
  ],
  [
  TY('Escribí en inglés la pregunta “¿qué me recomendás?”.', ['What do you recommend?', 'What would you recommend?'],
     'Se pregunta *What do you recommend?*. Con *would* suena más amable todavía: *What would you recommend?*, “¿qué me recomendarías?”.',
     'Empezá con *What do you*.', 'Recomendaciones'),
  CH('¿Cuál de estas recomendaciones está bien armada?', ['I recommend the museum.', 'I recommend you the museum.', 'I recommend to you the museum.'], 0,
     'Después de *recommend* va directo lo que recomendás: *I recommend the museum*.',
     'No lleva *you* en el medio.', 'Recomendaciones'),
  LI('Escuchá el consejo y elegí qué te dicen.', "You shouldn't take a taxi from the street. Ask the hotel to call one.",
     ['Que no tomes un taxi en la calle y le pidas uno al hotel', 'Que tomes un taxi en la calle', 'Que el hotel no tiene taxis'], 0,
     "*You shouldn't* es “no deberías”: te aconsejan no tomar un taxi en la calle y pedirle al hotel que llame uno.",
     "*Shouldn't* es el consejo negativo.", 'Should'),
  CH('¿Cuál de estos consejos está bien?', ['You should try the local food.', 'You should to try the local food.', 'You should tried the local food.', 'You should trying the local food.'], 0,
     'Después de *should* va el verbo en su forma básica, sin *to*: *should try*.',
     '*Should* no lleva *to* después.', 'Should'),
  DI('Completá la charla en el hotel.',
     [('Vos', 'Could you suggest something to do tonight?'), ('Recepcionista', '___'), ('Vos', 'That sounds great. Thanks.')],
     ['You could go to the night market. It opens at eight.', "I'm sorry, it's sold out.", "Yes, it's on time."], 0,
     'Pediste una sugerencia para la noche, y el recepcionista te propone algo con *You could*, “podrías”.',
     'Tiene que proponerte un plan.', 'Sugerencias'),
  FI('Completá la pregunta amable.', ['Could'], ['Should', 'Must'],
     '*Could you...?* es la forma más amable de pedir algo.',
     'Es el pedido más amable.', 'Sugerencias',
     text='___ you suggest a good restaurant?'),
  LI('Escuchá la respuesta y elegí qué dice.', 'Thanks for the tip. I will try it tomorrow.',
     ['Agradece el dato y lo va a probar mañana', 'Dice que no le interesa', 'Pide otro dato'], 0,
     '*Thanks for the tip* es “gracias por el dato”, y *I will try it tomorrow*, “lo voy a probar mañana”.',
     '*Tip* es “dato”.', 'Responder'),
  TF('Contestar solo *No* a una recomendación es la forma más amable.', False,
     'Suena brusco. Es mejor agradecer y dar una razón corta: *Thanks, but...*.',
     'Pensá en cómo suena.', 'Responder'),
  ])


L3 = L('en3-03', 'La comida con detalle',
  'Avisás alergias y dietas, preguntás cómo está hecho un plato y pedís dividir la cuenta.',
  ['Alergias', 'Vegetariano y sin TACC', 'Cómo está hecho', 'Dividir la cuenta'],
  [
  C('Alergias',
    'Si tenés una alergia, avisalo apenas pedís:\n\n'
    "- *I'm allergic to peanuts* (“soy alérgico al maní”).\n"
    '- *Does this have nuts?* (“¿esto tiene frutos secos?”).\n'
    '- *Is it safe for someone with a nut allergy?* (“¿es seguro para alguien con alergia a los frutos secos?”).\n\n'
    'Alérgenos comunes: *peanuts* (maní), *nuts* (frutos secos), *milk* o *dairy* (lácteos), *eggs* (huevo), *shellfish* (mariscos) y *gluten*.\n\n'
    '> **Ojo:** en Estados Unidos muchas cartas marcan los alérgenos, pero si es grave, preguntá igual.'),
  MA('Uní cada alimento con su nombre en castellano.',
     [['Peanuts', 'Maní'], ['Shellfish', 'Mariscos'], ['Dairy', 'Lácteos'], ['Eggs', 'Huevo']],
     'Son de los alérgenos más comunes en las cartas: maní, mariscos, lácteos y huevo.',
     '*Shell* es “caparazón”.', 'Alergias'),
  TY('Escribí en inglés “soy alérgico al maní”.', ["I'm allergic to peanuts.", 'I am allergic to peanuts.'],
     "Se dice *I'm allergic to peanuts*. Después de *allergic* va *to*.",
     'Maní es *peanuts*.', 'Alergias'),

  C('Vegetariano y sin TACC',
    'Para las dietas:\n\n'
    "- *I'm vegetarian*: no comés carne. *I'm vegan*: no comés nada de origen animal.\n"
    '- *Do you have vegetarian options?* (“¿tienen opciones vegetarianas?”).\n'
    "- Sin TACC se dice *gluten-free*: *I can't eat gluten* (“no puedo comer gluten”).\n"
    '- *Is it gluten-free?* (“¿es sin TACC?”).\n\n'
    'Para pedir un cambio: *Can I have it without cheese?* (“¿me lo pueden hacer sin queso?”).'),
  CH('Sos celíaco. ¿Qué preguntás antes de pedir?', ['Is it gluten-free?', 'Is it vegetarian?', 'Is it spicy?', 'Is it fresh?'], 0,
     'Sin TACC se dice *gluten-free*, así que preguntás *Is it gluten-free?*, “¿es sin TACC?”.',
     'TACC tiene que ver con el gluten.', 'Dietas'),
  LI('Escuchá lo que pide y elegí qué quiere.', "I'm vegetarian. Can I have the burger without meat?",
     ['La hamburguesa sin carne, porque es vegetariano', 'Una hamburguesa con más carne', 'Una ensalada sin queso'], 0,
     "*I'm vegetarian* es “soy vegetariano”, y *without meat*, “sin carne”.",
     '*Without* es “sin”.', 'Dietas'),

  C('Cómo está hecho',
    'Para saber qué vas a comer:\n\n'
    '- *What is in it?* (“¿qué tiene?”).\n'
    '- *How is it cooked?* (“¿cómo está cocinado?”).\n'
    '- *Is it spicy?* (“¿es picante?”).\n\n'
    'Formas de cocción: *grilled* (a la parrilla), *fried* (frito), *baked* (al horno), *boiled* (hervido), *raw* (crudo).\n\n'
    'Para la carne te preguntan *How would you like your steak?*: *rare* (jugoso), *medium* (a punto) o *well done* (bien cocido).'),
  MA('Uní cada forma de cocción con su significado.',
     [['Grilled', 'A la parrilla'], ['Fried', 'Frito'], ['Baked', 'Al horno'], ['Raw', 'Crudo']],
     'Son las palabras que vas a ver en las cartas: a la parrilla, frito, al horno y crudo.',
     '*Raw* es lo que no se cocina.', 'Cocción'),
  DI('Completá el diálogo en el restaurante.',
     [('Mozo', 'How would you like your steak?'), ('Vos', '___'), ('Mozo', 'Well done. No problem.')],
     ['Well done, please.', 'Rare, please.', 'Gluten-free, please.'], 0,
     'El mozo repite *Well done*: pediste la carne bien cocida.',
     'Fijate qué repite el mozo.', 'Cocción'),

  C('Dividir la cuenta',
    'Al final de la comida:\n\n'
    '- *Can we split the bill?* (“¿podemos dividir la cuenta?”). En Estados Unidos se dice *check*.\n'
    '- *Separate checks, please* (“cuentas separadas, por favor”).\n'
    "- *Let's split it* (“dividámosla”). *Let's go halves* es “mitad y mitad”.\n"
    "- *It's on me* (“invito yo”).\n\n"
    "Revisá si la propina ya está incluida: *Is the tip included?* En Estados Unidos lo común es dejar entre el 15 y el 20 %, y en el Reino Unido a veces ya viene como *service charge*."),
  FI('Completá: ¿podemos dividir la cuenta?', ['split'], ['spill', 'share out'],
     '*Split the bill* es “dividir la cuenta”.',
     'Es el verbo de dividir.', 'La cuenta',
     text='Can we ___ the bill?'),
  LI('Escuchá y elegí qué dice tu amigo.', "Put your wallet away. It's on me.",
     ['Que invita él', 'Que paguen mitad y mitad', 'Que pagues vos'], 0,
     "*It's on me* es “invito yo”. *Put your wallet away* es “guardá la billetera”.",
     '*On me* habla de él.', 'La cuenta'),
  ],
  [
  CH('¿Qué preguntás si querés saber si un plato tiene frutos secos?', ['Does this have nuts?', 'Is this nuts?', 'Do you have nuts?', 'Are you nuts?'], 0,
     '*Does this have nuts?* pregunta si el plato tiene frutos secos. *Are you nuts?* quiere decir “¿estás loco?”.',
     'Preguntás por el plato: *this*.', 'Alergias'),
  LI('Escuchá y elegí a qué es alérgica.', "I'm allergic to shellfish, so no shrimp, please.",
     ['A los mariscos, así que nada de camarones', 'Al maní, así que nada de salsa', 'A la leche, así que nada de queso'], 0,
     '*Shellfish* son los mariscos y *shrimp*, los camarones.',
     '*Shell* es “caparazón”.', 'Alergias'),
  TY('Escribí en inglés la pregunta “¿tienen opciones vegetarianas?”.', ['Do you have vegetarian options?', 'Do you have any vegetarian options?', 'Do you have vegetarian dishes?'],
     'Se pregunta *Do you have vegetarian options?*. *Options* es “opciones”.',
     'Empezá con *Do you have*.', 'Dietas'),
  CH('¿Qué significa *gluten-free* en una carta?', ['Sin gluten', 'Sin carne', 'Sin lactosa', 'Gratis'], 0,
     '*Gluten-free* es sin gluten, lo que acá llamamos sin TACC. *Free* acá no es “gratis”, sino “sin”.',
     '*Free* puede querer decir “sin”.', 'Dietas'),
  DI('Completá el diálogo en el restaurante.',
     [('Vos', 'Is the chicken curry spicy?'), ('Moza', '___'), ('Vos', "Then I'll have the grilled chicken.")],
     ["Yes, it's very spicy.", "No, it's not spicy at all.", 'Yes, it is gluten-free.'], 0,
     'Después elegís otro plato, así que el curry era picante: *very spicy*.',
     '¿Por qué cambiás de plato?', 'Cocción'),
  FI('Completá: querés la carne bien cocida.', ['done'], ['rare', 'cooked'],
     'Bien cocida se dice *well done*. *Rare* sería jugosa.',
     'Son dos palabras: *well* y otra.', 'Cocción',
     text='Well ___, please.'),
  MA('Uní cada frase de la cuenta con su significado.',
     [["It's on me.", 'Invito yo.'], ['Separate checks, please.', 'Cuentas separadas, por favor.'], ['Is the tip included?', '¿La propina está incluida?'], ["Let's split it.", 'Dividámosla.']],
     'Son las frases para pagar en grupo: invitar, pagar separado, dividir y preguntar por la propina.',
     '*Split* es “dividir”.', 'La cuenta'),
  TF('En Estados Unidos lo común es dejar una propina de entre el 15 y el 20 %.', True,
     'En Estados Unidos la propina es casi obligatoria: entre el 15 y el 20 % de la cuenta.',
     'Es bastante más que en Argentina.', 'La cuenta'),
  ])

LESSONS = [L1, L2, L3]
