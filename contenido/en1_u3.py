"""Inglés para viajar, Principiante. Unidad 3: Hotel y comida."""
from autor import *

UNIT = 'Hotel y comida'

L7 = L('en1-07', 'En el hotel',
  'Hacés el check-in con tu reserva, preguntás por el desayuno y el wifi, avisás si algo no funciona y dejás la habitación.',
  ['Tengo una reserva', 'El desayuno, el wifi y la habitación', 'Avisar que algo no funciona', 'El check-out'],
  [
  C('Tengo una reserva',
    'Al llegar al hotel decís *Hi, I have a reservation* (“hola, tengo una reserva”). En el Reino Unido también se dice *booking*.\n\n'
    'Te van a preguntar a nombre de quién está: *What name is it under?* Respondés con tu apellido, por ejemplo *It\'s under Pérez*.\n\n'
    'Después te piden el pasaporte y una tarjeta: *Can I have your passport and a credit card, please?*'),
  OR('Ordená las palabras para decir que tenés una reserva.',
     ['I', 'have', 'a', 'reservation.'],
     '*I have a reservation* es “tengo una reserva”. Empieza con *I*, que siempre va en mayúscula.',
     'Empezá por “yo”.', 'Hotel'),
  DI('Completá el diálogo en la recepción.',
     [('Vos', 'Hi, I have a reservation.'), ('Recepcionista', 'What name is it under?'), ('Vos', '___')],
     ["It's under Pérez.", 'Two nights, please.', "I'd like to check out."], 0,
     "Te preguntan a nombre de quién está la reserva: se responde con el apellido, *It's under Pérez*.",
     '*Name* es “nombre”.', 'Hotel'),

  C('El desayuno, el wifi y la habitación',
    'Tres preguntas que vas a hacer en casi todos los hoteles:\n\n'
    '- *Is breakfast included?* (“¿el desayuno está incluido?”).\n'
    '- *What time is breakfast?* (“¿a qué hora es el desayuno?”).\n'
    '- *What\'s the Wi-Fi password?* (“¿cuál es la contraseña del wifi?”).\n\n'
    'Con la llave (*key*, o *key card* si es una tarjeta) te dicen el número y el piso: *You\'re in room 512, on the fifth floor* (“estás en la habitación 512, en el quinto piso”).'),
  FI('Completá para preguntar si el desayuno está incluido.', ['included'], ['include', 'including'],
     '*Is breakfast included?* es “¿el desayuno está incluido?”. *Included* es “incluido”.',
     'Buscá la palabra que significa “incluido”.', 'Hotel',
     text='Is breakfast ___?'),
  MA('Uní cada palabra del hotel con su significado.',
     [['Breakfast', 'Desayuno'], ['Password', 'Contraseña'], ['Floor', 'Piso'], ['Room', 'Habitación'], ['Key', 'Llave']],
     'Son las palabras básicas para moverte en un hotel: el desayuno, la contraseña del wifi, el piso, la habitación y la llave.',
     'Empezá por las que ya viste en la tarjeta.', 'Hotel'),

  C('Algo no funciona',
    'Si hay un problema en la habitación, avisás en la recepción con *doesn\'t work* (“no funciona”):\n\n'
    '- *The air conditioning doesn\'t work* (“el aire acondicionado no funciona”).\n'
    '- *The shower doesn\'t work* (“la ducha no funciona”).\n\n'
    'Si falta algo: *There are no towels in my room* (“no hay toallas en mi habitación”). Para pedir algo más: *Can I have another towel, please?* (“¿me da otra toalla, por favor?”).'),
  FI('Completá para avisar que la ducha no funciona.', ['work'], ['works', 'working'],
     'Después de *doesn\'t* el verbo va sin cambios: *doesn\'t work*. La *s* ya está en *does*.',
     'Después de *doesn\'t* el verbo no lleva *s*.', 'Problemas en el hotel',
     text="The shower doesn't ___."),
  LI('Escuchá el reclamo y elegí qué pasa.', "The air conditioning doesn't work.",
     ['El aire acondicionado no funciona.', 'No hay aire acondicionado.', 'El aire acondicionado está muy fuerte.'], 0,
     "*Doesn't work* es “no funciona”: el aire está, pero no anda. Si no hubiera, se diría *There is no air conditioning*.",
     '*Work* también significa “funcionar”.', 'Problemas en el hotel'),

  C('El *check-out*',
    'Para saber hasta qué hora podés quedarte el último día: *What time is check-out?* (“¿a qué hora hay que dejar la habitación?”).\n\n'
    'Cuando te vas, decís *I\'d like to check out, please*. *I\'d like* es la forma amable de decir “quisiera”, y la vas a usar muchísimo.\n\n'
    'Si querés dejar la valija un rato después del *check-out*: *Can I leave my bag here?* (“¿puedo dejar mi valija acá?”).'),
  CH('Querés irte del hotel. ¿Qué decís en la recepción?',
     ["I'd like to check out, please.", 'I have a reservation.', 'Is breakfast included?', "The shower doesn't work."], 0,
     '*I\'d like to check out* es “quisiera dejar la habitación”: así avisás que te vas.',
     '*Check out* es lo contrario de *check in*.', 'Check-out'),
  OR('Ordená las palabras para preguntar si podés dejar la valija.',
     ['Can', 'I', 'leave', 'my', 'bag', 'here?'],
     '*Can I leave my bag here?* es “¿puedo dejar mi valija acá?”. Para pedir permiso se empieza con *Can I*.',
     'Empezá con *Can I*.', 'Check-out'),
  ],
  [
  TF('En el Reino Unido, una reserva también se puede llamar *booking*.', True,
     '*Reservation* y *booking* significan lo mismo. *Booking* se usa más en el Reino Unido.',
     'Revisá la primera tarjeta.', 'Hotel'),
  LI('Escuchá lo que te pide el recepcionista y elegí qué es.', 'Can I have your passport and a credit card, please?',
     ['El pasaporte y una tarjeta de crédito', 'El pasaporte y el número de la reserva', 'Una tarjeta de crédito y tu dirección'], 0,
     'Te pide *your passport*, el pasaporte, y *a credit card*, una tarjeta de crédito.',
     '*Card* es “tarjeta”.', 'Hotel'),
  FI('Completá para preguntar la contraseña del wifi.', ['password'], ['passport', 'floor'],
     '*Password* es “contraseña”. Ojo con *passport*, que se parece pero es “pasaporte”.',
     'Es la palabra que significa “contraseña”.', 'Hotel',
     text="What's the Wi-Fi ___?"),
  OR('Ordená las palabras para preguntar a qué hora es el desayuno.',
     ['What', 'time', 'is', 'breakfast?'],
     '*What time is breakfast?* es “¿a qué hora es el desayuno?”. Es la misma forma que *What time is it?*, la pregunta por la hora.',
     'Empezá con *What time*.', 'Hotel'),
  MA('Uní cada frase del hotel con su significado.',
     [["The shower doesn't work.", 'La ducha no funciona.'], ['There are no towels.', 'No hay toallas.'], ['Can I have another towel?', '¿Me da otra toalla?'], ['Is breakfast included?', '¿El desayuno está incluido?']],
     'Con estas cuatro frases resolvés casi cualquier pedido en la recepción.',
     'Buscá las palabras que ya conocés: *shower*, *towel*, *breakfast*.', 'Problemas en el hotel'),
  CH('Te falta una toalla en la habitación. ¿Qué pedís?',
     ['Can I have another towel, please?', 'Can I leave my bag here?', "I'd like to check out, please.", 'What time is check-out?'], 0,
     '*Can I have another towel?* es “¿me da otra toalla?”. *Another* es “otro” u “otra”.',
     'Buscá la palabra *towel*.', 'Problemas en el hotel'),
  TY('Querés saber hasta qué hora podés quedarte el último día. Escribí la pregunta en inglés.',
     ['What time is check-out?', 'What time is checkout?', 'What time is check out?'],
     'Se pregunta *What time is check-out?*: “¿a qué hora hay que dejar la habitación?”.',
     'Empezá con *What time*.', 'Check-out'),
  FI('Completá para avisar que dejás la habitación.', ['check'], ['checked', 'checking'],
     'Después de *to* el verbo va sin cambios: *I\'d like to check out*. *Check out* es dejar la habitación y pagar lo que falte.',
     'Es lo contrario de *check in*.', 'Check-out',
     text="I'd like to ___ out, please."),
  ])


L8 = L('en1-08', 'En el restaurante',
  'Pedís una mesa, preguntás por el menú, pedís la comida y la bebida, y pagás la cuenta con propina.',
  ['Pedir una mesa', 'Pedir con I would like', 'Preguntar por el menú', 'La cuenta y la propina'],
  [
  C('Una mesa para dos',
    'Al entrar te pueden preguntar *How many?* o *For how many people?* (“¿para cuántos?”). Respondés *A table for two, please* (“una mesa para dos, por favor”).\n\n'
    'Si reservaste: *I have a reservation for eight o\'clock* (“tengo una reserva para las ocho”).\n\n'
    'En muchos restaurantes de Estados Unidos esperás en la entrada a que te ubiquen: un cartel dice *Please wait to be seated* (“espere a que lo ubiquen”).'),
  FI('Completá para pedir una mesa para cuatro.', ['for'], ['to', 'in'],
     '*A table for four* es “una mesa para cuatro”: *for* es “para”.',
     'Es la palabra que significa “para”.', 'Restaurante',
     text='A table ___ four, please.'),
  LI('Escuchá el cartel que te leen en la entrada y elegí qué te piden.', 'Please wait to be seated.',
     ['Que esperes a que te ubiquen', 'Que te sientes donde quieras', 'Que pagues antes de sentarte'], 0,
     '*Please wait to be seated* es “espere a que lo ubiquen”: en muchos restaurantes de Estados Unidos te lleva alguien a la mesa.',
     '*Wait* es “esperar”.', 'Restaurante'),

  C('Pedir la comida',
    'Para pedir se usa *I\'d like*, la forma corta de *I would like* (“quisiera”): *I\'d like the chicken, please* (“quisiera el pollo, por favor”).\n\n'
    'Otra forma muy común es *Can I have...?*: *Can I have a glass of water?* (“¿me trae un vaso de agua?”).\n\n'
    'El mozo (*waiter*, o *server*) te va a preguntar *Are you ready to order?* (“¿ya saben qué van a pedir?”) y *Anything to drink?* (“¿algo para tomar?”).'),
  OR('Ordená las palabras para pedir el pescado.',
     ["I'd", 'like', 'the', 'fish,', 'please.'],
     '*I\'d like the fish, please* es “quisiera el pescado, por favor”. *Please* va al final.',
     'Empezá con *I\'d like*.', 'Pedir la comida'),
  CH('El mozo te pregunta *Anything to drink?* ¿Qué quiere saber?',
     ['Si querés algo para tomar.', 'Si querés la cuenta.', 'Si ya terminaste.', 'Si querés postre.'], 0,
     '*Drink* es “tomar” o “bebida”: te pregunta si querés algo para tomar.',
     '*Drink* es “tomar”.', 'Pedir la comida'),

  C('Preguntar por el menú',
    'Preguntas útiles sobre el menú:\n\n'
    '- *What do you recommend?* (“¿qué me recomienda?”).\n'
    '- *Does it have meat?* (“¿tiene carne?”).\n'
    '- *I\'m vegetarian* (“soy vegetariano” o “vegetariana”).\n'
    '- *I\'m allergic to nuts* (“soy alérgico a los frutos secos”).\n\n'
    'En el menú, *starters* o *appetizers* son las entradas, *main course* es el plato principal y *dessert* es el postre.'),
  MA('Uní cada parte del menú con su significado.',
     [['Starters', 'Entradas'], ['Main course', 'Plato principal'], ['Dessert', 'Postre'], ['Drinks', 'Bebidas']],
     'Así se ordena casi cualquier menú: entradas, plato principal, postre y bebidas.',
     'Empezá por *drinks*, que ya viste.', 'El menú'),
  CH('No sabés qué pedir y querés un consejo del mozo. ¿Qué le preguntás?',
     ['What do you recommend?', 'Does it have meat?', 'Anything to drink?', 'Are you ready to order?'], 0,
     '*What do you recommend?* es “¿qué me recomienda?”: el mozo conoce los platos y te puede aconsejar.',
     '*Recommend* se parece a la palabra en castellano.', 'El menú'),

  C('La cuenta, por favor',
    'Para pedir la cuenta: *Can I have the check, please?* En el Reino Unido se dice *the bill*.\n\n'
    'Para pagar: *Can I pay by card?* (“¿puedo pagar con tarjeta?”).\n\n'
    '> **Ojo:** en Estados Unidos la propina (*tip*) es casi obligatoria: se suele dejar entre el 15 y el 20 % de la cuenta. En otros países es más chica o ya viene incluida, y la cuenta lo dice: *service included*.'),
  FI('Completá para pedir la cuenta en Estados Unidos.', ['check'], ['tip', 'table'],
     'En Estados Unidos la cuenta es *the check*. En el Reino Unido se dice *the bill*, y también se entiende.',
     'Es la palabra que viste en la tarjeta.', 'La cuenta',
     text='Can I have the ___, please?'),
  DI('Completá el diálogo para pagar.',
     [('Vos', 'Excuse me. Can I have the check, please?'), ('Mozo', 'Sure.'), ('Vos', '___'), ('Mozo', 'Yes, no problem.')],
     ['Can I pay by card?', 'A table for two, please.', 'What do you recommend?'], 0,
     'Ya pediste la cuenta y el mozo te contesta que sí, así que falta preguntar si podés pagar con tarjeta. Por eso dice *Yes, no problem*.',
     'Es lo que se pregunta después de pedir la cuenta.', 'La cuenta'),
  ],
  [
  CH('Entrás a un restaurante y te preguntan *How many?* ¿Qué respondés si son tres?',
     ['A table for three, please.', "Three o'clock, please.", 'Thirteen, please.', "I'd like the chicken."], 0,
     '*How many?* pregunta para cuántas personas es la mesa: *A table for three, please*.',
     '*How many* es “cuántos”.', 'Restaurante'),
  MA('Uní cada pregunta del restaurante con su traducción.',
     [['Are you ready to order?', '¿Ya saben qué van a pedir?'], ['Anything to drink?', '¿Algo para tomar?'], ['What do you recommend?', '¿Qué me recomienda?'], ['Can I pay by card?', '¿Puedo pagar con tarjeta?']],
     'Dos las hace el mozo, *Are you ready to order?* y *Anything to drink?*, y dos las hacés vos.',
     'Buscá *order*, *drink*, *recommend* y *card*.', 'Restaurante'),
  LI('Escuchá el pedido y elegí qué significa.', "I'd like the chicken, please.",
     ['Quisiera el pollo, por favor.', 'Me gusta el pollo, gracias.', 'No quiero pollo, por favor.'], 0,
     "*I'd like*, la forma corta de *I would like*, es “quisiera”: la forma amable de pedir.",
     "*I'd like* es la forma amable de pedir algo.", 'Pedir la comida'),
  FI('Completá para pedir un vaso de agua.', ['of'], ['for', 'with'],
     '*A glass of water* es “un vaso de agua”: *of* es “de”.',
     'Es la palabra que significa “de”.', 'Pedir la comida',
     text='Can I have a glass ___ water?'),
  OR('Ordená las palabras para preguntar si el plato tiene carne.',
     ['Does', 'it', 'have', 'meat?'],
     '*Does it have meat?* es “¿tiene carne?”. La pregunta empieza con *Does*.',
     'Empezá con *Does*.', 'El menú'),
  CH('¿Qué parte del menú es el *dessert*?',
     ['El postre.', 'La entrada.', 'El plato principal.', 'La bebida.'], 0,
     '*Dessert* es el postre. Las entradas son *starters* y el plato principal, *main course*.',
     'Es lo último que se come.', 'El menú'),
  TY('Escribí la palabra en inglés para “propina”.', ['tip', 'a tip', 'the tip'],
     'La propina es *tip*. En Estados Unidos se suele dejar entre el 15 y el 20 % de la cuenta.',
     'Es una palabra de tres letras.', 'La cuenta'),
  CH('Estás en Londres y querés pagar. ¿Qué pedís?',
     ['Can I have the bill, please?', 'Can I have the menu, please?', 'Can I have the tip, please?', 'Can I have a table, please?'], 0,
     'En el Reino Unido la cuenta es *the bill*. En Estados Unidos se dice *the check*.',
     'En Londres no se dice *check*.', 'La cuenta'),
  ])


L9 = L('en1-09', 'Comprar y pagar',
  'Preguntás precios, entendés cuánto cuesta algo, pagás con tarjeta o en efectivo y te probás ropa.',
  ['How much is y how much are', 'Los precios en dólares y en libras', 'Pagar con tarjeta o en efectivo', 'Talles y probadores'],
  [
  C('¿Cuánto cuesta?',
    'Para preguntar un precio: *How much is this?* (“¿cuánto cuesta esto?”). Si son varias cosas: *How much are these?* (“¿cuánto cuestan estos?”).\n\n'
    'Si señalás algo, también podés preguntar *How much is it?*\n\n'
    'Si solo estás mirando y alguien se acerca a atenderte: *I\'m just looking, thanks* (“solo estoy mirando, gracias”).'),
  CH('Querés saber el precio de unos anteojos de sol. ¿Qué preguntás?',
     ['How much are these?', 'How much is these?', 'How many are these?', 'How much these are?'], 0,
     'Los anteojos se cuentan en plural, *sunglasses*, así que va *are these*. *How many* pregunta una cantidad, no un precio.',
     'Para varias cosas va *are*.', 'Precios'),
  TF('*I\'m just looking* sirve para decir que solo estás mirando.', True,
     'Es la respuesta amable cuando alguien te ofrece ayuda y todavía no querés comprar.',
     '*Look* es “mirar”.', 'Precios'),

  C('Los precios',
    'En Estados Unidos, *$5* es *five dollars*, y *$12.50* se dice *twelve fifty* o *twelve dollars and fifty cents*. En inglés los decimales van con punto: $12.50 son doce dólares con cincuenta centavos.\n\n'
    'En el Reino Unido la moneda es la libra (*pound*): *£20* es *twenty pounds*.\n\n'
    '> **Ojo:** en Estados Unidos el precio de la etiqueta muchas veces no incluye los impuestos (*tax*), que se suman al pagar.'),
  MA('Uní cada precio con cómo se dice.',
     [['$5', 'Five dollars'], ['$15', 'Fifteen dollars'], ['$50', 'Fifty dollars'], ['$12.50', 'Twelve fifty']],
     'Ojo con *fifteen* (15) y *fifty* (50). En los precios con centavos alcanza con decir los dos números: *twelve fifty*.',
     'Fijate cómo termina cada número: *teen* o *ty*.', 'Precios'),
  LI('Escuchá el precio y elegí cuál es.', "It's thirty-four ninety-nine.", ['$34.99', '$43.99', '$34.19'], 0,
     'Dice *thirty-four ninety-nine*: treinta y cuatro dólares con noventa y nueve centavos. Primero van los dólares y después los centavos.',
     'Prestá atención a cada número por separado.', 'Precios'),

  C('Pagar',
    'En la caja te pueden preguntar *Cash or card?* (“¿efectivo o tarjeta?”). Respondés *Card, please* o *Cash*.\n\n'
    'Otras frases útiles:\n\n'
    '- *Can I pay by card?* (“¿puedo pagar con tarjeta?”).\n'
    '- *Do you take credit cards?* (“¿aceptan tarjetas de crédito?”).\n'
    '- *Can I have a receipt, please?* (“¿me da el ticket, por favor?”).\n\n'
    'En *receipt* la *p* no se pronuncia.'),
  FI('Completá para pedir el ticket de la compra.', ['receipt'], ['recipe', 'card'],
     '*Receipt* es el ticket o comprobante. Ojo con *recipe*, que se parece pero es “receta de cocina”.',
     'Es la palabra con una *p* que no se pronuncia.', 'Pagar',
     text='Can I have a ___, please?'),
  OR('Ordená las palabras para preguntar si aceptan tarjeta de crédito.',
     ['Do', 'you', 'take', 'credit', 'cards?'],
     '*Do you take credit cards?* es “¿aceptan tarjetas de crédito?”. Acá *take* significa “aceptar”.',
     'Empezá con *Do you*.', 'Pagar'),

  C('Talles y probadores',
    'En la ropa, el talle es *size*. Los más comunes son S (*small*), M (*medium*) y L (*large*).\n\n'
    '- *Do you have this in a medium?* (“¿lo tiene en talle M?”).\n'
    '- *Can I try it on?* (“¿me lo puedo probar?”). El probador es el *fitting room*.\n'
    '- *It\'s too big* (“me queda grande”) o *It\'s too small* (“me queda chico”).\n\n'
    'Si te lo llevás: *I\'ll take it* (“me lo llevo”).'),
  DI('Completá el diálogo en el probador.',
     [('Vendedora', 'Is it OK?'), ('Vos', '___'), ('Vendedora', 'Sure. Here is a small.')],
     ["It's too big. Do you have this in a small?", "It's too small.", "I'll take it."], 0,
     "La vendedora te trae un talle más chico, así que te quedaba grande: *It's too big*. Con *Do you have this in a small?* pedís el talle S.",
     '¿Qué talle te trae después?', 'Talles'),
  FI('Completá para preguntar si te lo podés probar.', ['on'], ['in', 'off'],
     '*Try on* es “probarse” ropa: *Can I try it on?* La palabra *on* va al final.',
     'Es la misma palabra que en *get on*.', 'Talles',
     text='Can I try it ___?'),
  ],
  [
  FI('Completá para preguntar el precio de una sola cosa.', ['is'], ['are', 'many'],
     'Para una sola cosa va *is*: *How much is this?* Con varias cosas va *are*, como en *How much are these?*, “¿cuánto cuestan estos?”.',
     'Una sola cosa va con *is*.', 'Precios',
     text='How much ___ this?'),
  LI('Se te acerca alguien a atenderte. Escuchá lo que le decís y elegí qué significa.', "I'm just looking, thanks.",
     ['Solo estoy mirando, gracias.', 'Estoy buscando a alguien, gracias.', 'Ya me atendieron, gracias.'], 0,
     "*I'm just looking* es “solo estoy mirando”: sirve para avisar con amabilidad que todavía no necesitás ayuda.",
     '*Look* es “mirar”.', 'Precios'),
  TF('En Estados Unidos, el precio de la etiqueta siempre incluye los impuestos.', False,
     'Muchas veces no los incluye: el impuesto, *tax*, se suma cuando pagás.',
     'Revisá el aviso de la tarjeta de los precios.', 'Precios'),
  FI('Completá: en Londres, algo cuesta veinte libras.', ['pounds'], ['dollars', 'pound'],
     'En el Reino Unido la moneda es la libra, *pound*. Con *twenty* va en plural: *twenty pounds*.',
     'Son veinte: va en plural.', 'Precios',
     text="It's twenty ___."),
  CH('En la caja te preguntan *Cash or card?* ¿Qué quieren saber?',
     ['Si pagás en efectivo o con tarjeta.', 'Si querés una bolsa.', 'Si querés el ticket.', 'Cuánto cuesta.'], 0,
     '*Cash* es efectivo y *card* es tarjeta: te preguntan cómo vas a pagar.',
     '*Cash* es “efectivo”.', 'Pagar'),
  MA('Uní cada palabra de compras con su significado.',
     [['Receipt', 'Ticket'], ['Cash', 'Efectivo'], ['Size', 'Talle'], ['Fitting room', 'Probador']],
     'Son las palabras que necesitás para comprar ropa y pagarla.',
     'Empezá por *cash*.', 'Pagar'),
  OR('Ordená las palabras para preguntar si tienen el mismo modelo en talle M.',
     ['Do', 'you', 'have', 'this', 'in', 'a', 'medium?'],
     '*Do you have this in a medium?* es “¿lo tiene en talle M?”. El talle va al final, con *in a*.',
     'Empezá con *Do you have*.', 'Talles'),
  TY('Encontraste una remera que te queda bien. Escribí en inglés “me la llevo”.',
     ["I'll take it.", 'I will take it.', "I'll take this.", "I'll take it, thanks."],
     "Para decir que comprás algo se usa *I'll take it*, “me lo llevo”.",
     "Empieza con *I'll*.", 'Talles'),
  ])

LESSONS = [L7, L8, L9]
