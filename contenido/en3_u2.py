"""Inglés para viajar, Avanzado. Unidad 2: Quejas y soluciones.

Las frases en inglés van en cursiva en tarjetas, consignas, explicaciones y pistas (la app las lee con voz en inglés).
En opciones, pares, renglones y textos para completar van sin formato.
Las traducciones van entre comillas “así”.
"""
from autor import *

UNIT = 'Quejas y soluciones'

L4 = L('en3-04', 'Quejarse con cortesía',
  'Avisás que algo anda mal sin sonar brusco, pedís con could y would y decís qué solución querés.',
  ['Me temo que', 'Parece que hay un problema', 'Could y would', 'Pedir una solución'],
  [
  C('Me temo que',
    "Una queja en inglés suele empezar suave. *I'm afraid* acá no es “tengo miedo”: es “me temo que” o “lamentablemente”.\n\n"
    "- *I'm afraid there's a problem with my room* (“me temo que hay un problema con mi habitación”).\n"
    '- *Sorry to bother you, but...* (“perdón por molestar, pero...”).\n'
    '- *Excuse me, I have a problem with the shower* (“disculpe, tengo un problema con la ducha”).\n\n'
    '> **Idea clave:** subir el tono casi nunca ayuda. Una queja amable suele resolverse más rápido.'),
  CH("¿Qué quiere decir *I'm afraid* en *I'm afraid the shower doesn't work*?", ['Me temo que', 'Tengo miedo de que', 'Estoy enojado porque', 'Ojalá que'], 0,
     "En una queja, *I'm afraid* suaviza la noticia: “me temo que la ducha no funciona”.",
     'No habla de miedo.', 'Quejas'),
  LI('Escuchá la queja y elegí qué problema tiene.', "Sorry to bother you, but the air conditioning isn't working.",
     ['El aire acondicionado no funciona', 'Hace mucho calor afuera', 'Quiere una habitación más grande'], 0,
     "*Sorry to bother you* es “perdón por molestar”, y *isn't working*, “no funciona”.",
     '*Working* acá es “funcionando”.', 'Quejas'),

  C('Parece que hay un problema',
    'Para no sonar a acusación, se usa *seems* (“parece”) o *I think* (“creo”):\n\n'
    '- *There seems to be a mistake on the bill* (“parece que hay un error en la cuenta”).\n'
    '- *There seems to be a problem with the heating* (“parece que hay un problema con la calefacción”).\n'
    "- *I think there's been a mistake* (“creo que hubo un error”).\n\n"
    '> **Idea clave:** *You made a mistake* (“usted se equivocó”) suena a acusación. *There seems to be a mistake* deja que lo arreglen sin discutir.'),
  FI('Completá: parece que hay un error en la cuenta.', ['seems'], ['seem', 'see'],
     'Se dice *There seems to be*: con *there*, el verbo va con *s*.',
     'Es “parece”, en tercera persona.', 'Parece que',
     text='There ___ to be a mistake on the bill.'),
  TY('Escribí en inglés “creo que hubo un error”.', ["I think there's been a mistake.", 'I think there has been a mistake.', 'I think there was a mistake.'],
     "Se dice *I think there's been a mistake*. *I think* suaviza la queja.",
     'Empezá con *I think*.', 'Parece que'),

  C('*Could* y *would*',
    '*Could* y *would* hacen que un pedido suene más amable:\n\n'
    '- *Could you send someone to fix it?* (“¿podrían mandar a alguien a arreglarlo?”).\n'
    '- *Would it be possible to change rooms?* (“¿sería posible cambiar de habitación?”).\n'
    '- *I would like to speak to the manager* (“quisiera hablar con el encargado”).\n\n'
    '> **Ojo:** *Can you...?* no es grosero, pero *Could you...?* suena más amable, sobre todo con desconocidos.'),
  OR('Ordená las palabras para preguntar si podés cambiar de habitación.', ['Would', 'it be', 'possible', 'to change', 'rooms?'],
     '*Would it be possible...?* es una de las formas más amables de pedir algo.',
     'Empezá por *Would*.', 'Could y would'),
  DI('Completá el diálogo en la recepción.',
     [('Vos', 'Excuse me. The heating in my room is not working.'), ('Recepcionista', "I'm sorry about that."), ('Vos', '___')],
     ['Could you send someone to fix it, please?', 'Could you recommend a restaurant?', 'Could I have the bill, please?'], 0,
     'Avisaste que no anda la calefacción, así que pedís que manden a alguien a arreglarla.',
     '*Fix* es “arreglar”.', 'Could y would'),

  C('Pedir una solución',
    'Al final, decí qué querés que hagan:\n\n'
    '- *Could I have a refund?* (“¿me pueden devolver la plata?”).\n'
    '- *Could you give me another room?* (“¿me pueden dar otra habitación?”).\n'
    '- *What can you do about it?* (“¿qué pueden hacer al respecto?”).\n\n'
    "Si no lo resuelven: *I'd like to make a complaint* (“quisiera hacer un reclamo”) o *Can I speak to the manager?* (“¿puedo hablar con el encargado?”).\n\n"
    'Y cuando lo arreglan: *Thank you for your help* (“gracias por la ayuda”).'),
  MA('Uní cada pedido con su significado.',
     [['Could I have a refund?', '¿Me pueden devolver la plata?'], ['Can I speak to the manager?', '¿Puedo hablar con el encargado?'],
      ["I'd like to make a complaint.", 'Quisiera hacer un reclamo.'], ['What can you do about it?', '¿Qué pueden hacer al respecto?']],
     'Son las frases para pedir una solución o, si no la dan, para reclamar.',
     '*Complaint* es “reclamo”.', 'Solución'),
  TF('*I would like to speak to the manager* es una forma amable de pedir hablar con el encargado.', True,
     '*I would like* es “quisiera”: pide sin exigir.',
     '*Would* suaviza.', 'Solución'),
  ],
  [
  TY('Escribí en inglés “perdón por molestar”.', ['Sorry to bother you.', "I'm sorry to bother you."],
     'Se dice *Sorry to bother you*. Es una buena forma de empezar una queja.',
     '*Bother* es “molestar”.', 'Quejas'),
  CH('Querés avisar en la recepción que la ducha no funciona. ¿Cómo empezás con cortesía?',
     ["I'm afraid the shower isn't working.", 'The shower is terrible. Fix it.', "I'm afraid of the shower.", 'Your shower is broken, you know.'], 0,
     "*I'm afraid* suaviza la queja. *I'm afraid of the shower* quiere decir que le tenés miedo a la ducha.",
     "*I'm afraid* va antes de la noticia.", 'Quejas'),
  LI('Escuchá la queja y elegí qué pasó.', "There seems to be a mistake on the bill. We didn't order wine.",
     ['Hay un error en la cuenta: no pidieron vino', 'Quieren pedir vino', 'La cuenta está bien'], 0,
     "*There seems to be a mistake* es “parece que hay un error”, y *We didn't order wine*, “no pedimos vino”.",
     '*Order* es “pedir”.', 'Parece que'),
  CH('¿Por qué conviene decir *There seems to be a mistake* en lugar de *You made a mistake*?',
     ['Porque no suena a acusación', 'Porque es más corto', 'Porque es más formal en un mail', 'Porque así cobran menos'], 0,
     '*You made a mistake* señala a la persona. Con *seems*, el problema queda como algo que hay que arreglar entre todos.',
     '*Seems* es “parece”.', 'Parece que'),
  FI('Completá el pedido: ¿podrían mandar a alguien a arreglarlo?', ['Could'], ['Should', 'Did'],
     '*Could you...?* es la forma amable de pedir algo.',
     'Es el pedido más amable.', 'Could y would',
     text='___ you send someone to fix it?'),
  DI('Completá el diálogo en la recepción.',
     [('Recepcionista', 'How can I help you?'), ('Vos', '___'), ('Recepcionista', 'Of course. I can give you a quieter room on the fifth floor.')],
     ['My room is very noisy. Would it be possible to change rooms?', 'Could you recommend a good restaurant?', 'What time is breakfast?'], 0,
     'El recepcionista te ofrece una habitación más tranquila, así que te quejaste del ruido y pediste cambiar.',
     '*Quieter* es “más tranquila”.', 'Could y would'),
  LI('Escuchá y elegí qué va a hacer si no lo arreglan.', "I'm sorry, but if you can't fix it, I'd like to speak to the manager.",
     ['Va a pedir hablar con el encargado', 'Se va a ir del hotel', 'Va a arreglarlo él'], 0,
     "*I'd like to speak to the manager* es “quisiera hablar con el encargado”.",
     '*Manager* es el encargado.', 'Solución'),
  OR('Ordená las palabras para decir “quisiera hacer un reclamo”.', ["I'd", 'like to', 'make', 'a complaint.'],
     "*I'd like to make a complaint*: *complaint* es “reclamo”.",
     "Empezá por *I'd*.", 'Solución'),
  ])


L5 = L('en3-05', 'Cambios y devoluciones',
  'Cambiás o devolvés algo que compraste: pedís la plata o un cambio, mostrás el ticket, explicás qué pasa y preguntás por la garantía.',
  ['Devolución o cambio', 'El ticket', 'No me queda', 'La garantía'],
  [
  C('Devolución o cambio',
    'Si algo que compraste no te sirve, podés pedir:\n\n'
    '- *A refund*: que te devuelvan la plata. *Can I get a refund?* (“¿me pueden devolver la plata?”).\n'
    '- *An exchange*: cambiarlo por otra cosa. *Can I exchange this for a smaller size?* (“¿lo puedo cambiar por un talle más chico?”).\n'
    '- *Store credit*: un vale para usar en la misma tienda.\n\n'
    'Muchas tiendas tienen un plazo: *You can return it within 30 days* (“podés devolverlo dentro de los 30 días”).'),
  MA('Uní cada palabra de las devoluciones con su significado.',
     [['Refund', 'Devolución de la plata'], ['Exchange', 'Cambio por otra cosa'], ['Store credit', 'Vale para la tienda'], ['Within 30 days', 'Dentro de los 30 días']],
     'Con un *refund* te devuelven la plata, con un *exchange* te llevás otra cosa y con *store credit* te dan un vale.',
     '*Within* es “dentro de”.', 'Devolución'),
  LI('Escuchá la política de la tienda y elegí qué dice.', 'You can return it within thirty days for a full refund.',
     ['Podés devolverlo dentro de los 30 días y te devuelven todo', 'No aceptan devoluciones', 'Solo te dan un vale'], 0,
     '*Within thirty days* es “dentro de los 30 días”, y *a full refund*, “la devolución completa”.',
     '*Full* es “completo”.', 'Devolución'),

  C('El ticket',
    'Para cambiar o devolver algo, casi siempre te piden el ticket, *the receipt*:\n\n'
    '- *Do you have the receipt?* (“¿tiene el ticket?”).\n'
    '- *I lost the receipt. Can I still exchange it?* (“perdí el ticket, ¿lo puedo cambiar igual?”).\n'
    '- *Can I have a gift receipt?* (“¿me da un ticket de regalo?”): sirve para que quien recibe el regalo lo cambie sin ver el precio.\n\n'
    '> **Ojo:** *receipt* se pronuncia “risít”: la p no suena. Y no lo confundas con *recipe*, que es una receta de cocina.'),
  CH('En la caja te preguntan *Do you have the receipt?*. ¿Qué te piden?', ['El ticket de compra', 'La tarjeta', 'El documento', 'La bolsa'], 0,
     '*Receipt* es el ticket de compra, el que te dan al pagar.',
     'Es lo que te dan al pagar.', 'El ticket'),
  TY('Escribí en inglés la pregunta “¿me da un ticket de regalo?”.', ['Can I have a gift receipt?', 'Could I have a gift receipt?', 'Can I get a gift receipt?', 'Could I get a gift receipt?'],
     'Se pide *Can I have a gift receipt?*. *Gift* es “regalo”.',
     'Regalo es *gift*.', 'El ticket'),

  C('No me queda',
    'Para explicar por qué lo devolvés:\n\n'
    "- *It doesn't fit* (“no me queda”), *It's too small* (“es muy chico”), *It's too big* (“es muy grande”).\n"
    "- *It's broken* (“está roto”) o *It doesn't work* (“no funciona”).\n"
    '- *It has a stain* (“tiene una mancha”).\n'
    '- *I changed my mind* (“cambié de idea”).\n\n'
    'Para pedir otro talle: *Do you have this in a larger size?* (“¿lo tienen en un talle más grande?”). Los talles suelen ser *small*, *medium* y *large*.'),
  FI('Completá: el pantalón no me queda, es muy chico.', ['fit'], ['feet', 'fix'],
     "*It doesn't fit* es “no me queda”. *Fit* es quedar bien de talle.",
     'Es el verbo de “quedar” con la ropa.', 'No me queda',
     text="These pants don't ___. They're too small."),
  DI('Completá el diálogo en la tienda.',
     [('Empleada', "What's the problem with it?"), ('Vos', '___'), ('Empleada', 'No problem. Do you want a larger size?')],
     ["It's too small. It doesn't fit.", "It's too big for me.", 'I lost the receipt.'], 0,
     'La empleada te ofrece un talle más grande, así que te quedaba chico.',
     '*Larger* es “más grande”.', 'No me queda'),

  C('La garantía',
    'Para aparatos y electrónica:\n\n'
    '- *Does it have a warranty?* (“¿tiene garantía?”). También se dice *guarantee*.\n'
    "- *It's under warranty* (“está en garantía”).\n"
    '- *How long is the warranty?* (“¿cuánto dura la garantía?”).\n'
    '- *Can you repair it?* (“¿lo pueden reparar?”).\n\n'
    '> **Ojo:** muchas garantías valen solo en el país donde compraste. Preguntá *Is it valid in Argentina?* (“¿vale en Argentina?”).'),
  CH('Compraste una cámara que dejó de funcionar a la semana. ¿Qué preguntás?', ['Is it under warranty?', 'Do you have this in a medium?', 'Can I have a gift receipt?'], 0,
     '*Is it under warranty?* pregunta si está en garantía, para que la reparen o te la cambien.',
     '*Warranty* es “garantía”.', 'Garantía'),
  TF('*Warranty* y *guarantee* se usan para hablar de la garantía.', True,
     'Las dos se usan. *Warranty* es más común para aparatos.',
     'Son dos palabras para lo mismo.', 'Garantía'),
  ],
  [
  TY('Escribí en inglés la pregunta “¿me pueden devolver la plata?”.', ['Can I get a refund?', 'Can I have a refund?', 'Could I get a refund?', 'Could I have a refund?'],
     'Se pregunta *Can I get a refund?*. *Refund* es la devolución de la plata.',
     'Usá *refund*.', 'Devolución'),
  CH('Querés cambiar una remera por otro color, no que te devuelvan la plata. ¿Qué pedís?', ['An exchange', 'A refund', 'A receipt', 'A warranty'], 0,
     'Cambiar por otra cosa es *an exchange*. *A refund* sería que te devuelvan la plata.',
     'Querés otra remera.', 'Devolución'),
  LI('Escuchá lo que te dicen en la caja y elegí qué significa.', "Sorry, we can't give you a refund without the receipt.",
     ['Sin el ticket no te devuelven la plata', 'Te devuelven la plata aunque no tengas el ticket', 'Perdieron tu ticket'], 0,
     "*We can't give you a refund* es “no le podemos devolver la plata”, y *without the receipt*, “sin el ticket”.",
     '*Without* es “sin”.', 'El ticket'),
  FI('Completá: ¿tiene el ticket?', ['receipt'], ['recipe', 'refund'],
     '*Receipt* es el ticket. *Recipe* es una receta de cocina y *refund*, la devolución.',
     'Se pronuncia “risít”.', 'El ticket',
     text='Do you have the ___?'),
  MA('Uní cada problema con su significado.',
     [["It doesn't fit.", 'No me queda.'], ["It's broken.", 'Está roto.'], ['It has a stain.', 'Tiene una mancha.'], ['I changed my mind.', 'Cambié de idea.']],
     'Son las razones más comunes para cambiar o devolver algo.',
     '*Stain* es “mancha”.', 'No me queda'),
  LI('Escuchá la pregunta y elegí qué quiere saber.', 'Do you have this jacket in a smaller size?',
     ['Si tienen la campera en un talle más chico', 'Si tienen la campera en otro color', 'Cuánto cuesta la campera'], 0,
     '*A smaller size* es “un talle más chico”.',
     '*Smaller* es “más chico”.', 'No me queda'),
  DI('Completá el diálogo en la tienda de electrónica.',
     [('Vos', 'My camera stopped working. Is it under warranty?'), ('Empleado', '___'), ('Vos', 'Great. Can you change it today?')],
     ['Yes. The warranty is for one year.', 'No, we only have it in black.', 'Sorry, we are closed on Sundays.'], 0,
     'Preguntaste por la garantía y después pedís que te la cambien: te dijeron que sí, que tiene un año.',
     '¿Por qué después pedís que te la cambien?', 'Garantía'),
  CH('¿Qué quiere decir *It is under warranty*?', ['Que está en garantía', 'Que la garantía se venció', 'Que está debajo de la caja'], 0,
     '*Under warranty* es “en garantía”. Acá *under* no es “debajo”.',
     '*Under* no siempre es “debajo”.', 'Garantía'),
  ])


L6 = L('en3-06', 'Banco y cambio',
  'Sacás plata del cajero, cambiás moneda, preguntás por comisiones y resolvés una tarjeta rechazada.',
  ['El cajero', 'El tipo de cambio', 'Comisiones', 'Tarjeta rechazada'],
  [
  C('El cajero',
    'El cajero automático es *ATM* en Estados Unidos y *cash machine* en el Reino Unido. Para preguntar: *Is there an ATM near here?* (“¿hay un cajero cerca?”).\n\n'
    'En la pantalla vas a ver:\n\n'
    '- *Enter your PIN*: ingresá tu clave.\n'
    '- *Withdraw cash*: extraer efectivo.\n'
    '- *Select amount*: elegí el monto.\n'
    '- *Take your card*: retirá la tarjeta.\n\n'
    '> **Ojo:** tapá el teclado al poner la clave y usá cajeros que estén dentro de bancos o centros comerciales.'),
  MA('Uní cada mensaje del cajero con su significado.',
     [['Enter your PIN', 'Ingresá tu clave'], ['Withdraw cash', 'Extraer efectivo'], ['Select amount', 'Elegí el monto'], ['Take your card', 'Retirá la tarjeta']],
     'Son los pasos de siempre: la clave, la extracción, el monto y retirar la tarjeta.',
     '*Cash* es “efectivo”.', 'Cajero'),
  LI('Escuchá la pregunta y elegí qué busca.', 'Is there an ATM near here?',
     ['Un cajero automático cerca', 'Un banco abierto', 'Una casa de cambio'], 0,
     '*ATM* es el cajero automático, y *near here*, “cerca de acá”.',
     '*ATM* es una sigla.', 'Cajero'),

  C('El tipo de cambio',
    'Para cambiar plata, buscá *currency exchange* (“casa de cambio”).\n\n'
    "- *What's the exchange rate?* (“¿a cuánto está el cambio?”).\n"
    "- *I'd like to change 200 dollars into euros* (“quisiera cambiar 200 dólares a euros”).\n\n"
    'En los carteles: *We buy* es lo que te pagan por tu moneda y *We sell*, lo que te cobran por la de ellos.\n\n'
    '> **Idea clave:** los aeropuertos suelen tener el peor cambio. Si podés, cambiá poco ahí y el resto en la ciudad.'),
  CH('Querés saber a cuánto está el cambio. ¿Qué preguntás?', ["What's the exchange rate?", "What's the time?", 'How much is the ticket?', 'Where is the exchange?'], 0,
     "*Exchange rate* es “tipo de cambio”, así que preguntás *What's the exchange rate?*, “¿a cuánto está el cambio?”.",
     '*Rate* es “tasa”.', 'Tipo de cambio'),
  TY('Escribí en inglés “quisiera cambiar 100 dólares a euros”.',
     ["I'd like to change 100 dollars into euros.", "I'd like to change 100 dollars to euros.", 'I would like to change 100 dollars into euros.', 'I would like to change 100 dollars to euros.',
      "I'd like to exchange 100 dollars for euros.", "I'd like to change one hundred dollars into euros."],
     "Se dice *I'd like to change 100 dollars into euros*. También se usa *to* en lugar de *into*.",
     "Empezá con *I'd like to change*.", 'Tipo de cambio'),

  C('Comisiones',
    'Antes de cambiar o sacar plata, preguntá cuánto te cobran:\n\n'
    '- *Is there a fee?* (“¿hay comisión?”). También se dice *commission*.\n'
    '- *How much is the fee?* (“¿cuánto es la comisión?”).\n'
    '- *No commission*: sin comisión. Ojo, que a veces lo compensan con un cambio peor.\n\n'
    'En el cajero puede aparecer *This ATM charges a fee of 5 dollars* (“este cajero cobra 5 dólares”). Si no te conviene, elegí *Cancel*.'),
  FI('Completá: ¿hay comisión por usar este cajero?', ['fee'], ['free', 'fine'],
     '*Fee* es la comisión. *Free* es gratis y *fine*, una multa.',
     'Se parecen mucho: fijate bien.', 'Comisiones',
     text='Is there a ___ for using this ATM?'),
  DI('Completá el diálogo en la casa de cambio.',
     [('Vos', "I'd like to change 300 dollars, please."), ('Empleado', 'Sure. The rate is 0.92 euros per dollar.'), ('Vos', '___'), ('Empleado', 'No, there is no commission.')],
     ['Is there a fee?', 'Is there a warranty?', 'Where is the ATM?'], 0,
     'El empleado te contesta que no hay comisión, así que preguntaste si había una.',
     'Fijate qué te responde.', 'Comisiones'),

  C('Tarjeta rechazada',
    "Si la tarjeta no pasa, vas a escuchar *I'm sorry, your card was declined* (“perdón, su tarjeta fue rechazada”).\n\n"
    '- *Can you try again?* (“¿puede probar de nuevo?”).\n'
    '- *Can I pay in cash?* (“¿puedo pagar en efectivo?”).\n'
    '- *Do you accept credit cards?* (“¿aceptan tarjeta de crédito?”).\n\n'
    'Si te preguntan *Debit or credit?*, quieren saber si es de débito o de crédito.\n\n'
    '> **Ojo:** antes de viajar, avisale a tu banco y habilitá la tarjeta para usarla en el exterior.'),
  LI('Escuchá lo que te dicen en la caja y elegí qué pasó.', "I'm sorry, your card was declined. Do you have another one?",
     ['Rechazaron tu tarjeta y te preguntan si tenés otra', 'La tarjeta pasó bien', 'No aceptan efectivo'], 0,
     '*Declined* es “rechazada”, y *Do you have another one?*, “¿tiene otra?”.',
     '*Another one* es “otra”.', 'Tarjeta'),
  OR('Ordená las palabras para preguntar si podés pagar en efectivo.', ['Can', 'I', 'pay', 'in cash?'],
     '*Can I pay in cash?*: *cash* es “efectivo”.',
     'Empezá por *Can*.', 'Tarjeta'),
  ],
  [
  CH('En Londres buscás un cajero automático. ¿Qué cartel te sirve?', ['Cash machine', 'Currency exchange', 'Customs', 'Cashier'], 0,
     'En el Reino Unido el cajero automático es *cash machine*. *Currency exchange* es la casa de cambio y *cashier*, la persona que cobra en la caja.',
     'En Estados Unidos se dice *ATM*.', 'Cajero'),
  TY('Escribí en inglés la pregunta “¿hay un cajero automático cerca?”.',
     ['Is there an ATM near here?', 'Is there an ATM nearby?', 'Is there an ATM around here?', 'Is there a cash machine near here?', 'Is there a cash machine nearby?'],
     'Se pregunta *Is there an ATM near here?*. En el Reino Unido, *cash machine*.',
     'Empezá con *Is there*.', 'Cajero'),
  LI('Escuchá y elegí a cuánto está el cambio.', 'The exchange rate today is zero point nine two euros per dollar.',
     ['Hoy el dólar está a 0,92 euros', 'Hoy el euro está a 92 dólares', 'Hoy no cambian dólares'], 0,
     '*Zero point nine two* es 0,92: en inglés los decimales van con punto. *Per dollar* es “por dólar”.',
     '*Point* es la coma de los decimales.', 'Tipo de cambio'),
  TF('Los aeropuertos suelen tener el mejor tipo de cambio.', False,
     'Suelen tener el peor. Conviene cambiar poco en el aeropuerto y el resto en la ciudad.',
     'Pensá en dónde hay menos competencia.', 'Tipo de cambio'),
  CH('En el cajero aparece *This ATM charges a fee of 5 dollars*. ¿Qué significa?',
     ['Que el cajero cobra 5 dólares por usarlo', 'Que podés sacar hasta 5 dólares', 'Que te regalan 5 dólares', 'Que te quedan 5 dólares'], 0,
     '*Charges a fee* es “cobra una comisión”: usar ese cajero te cuesta 5 dólares.',
     '*Fee* es “comisión”.', 'Comisiones'),
  MA('Uní cada palabra del banco con su significado.',
     [['Fee', 'Comisión'], ['Exchange rate', 'Tipo de cambio'], ['No commission', 'Sin comisión'], ['Cash', 'Efectivo']],
     'Son las palabras que vas a ver al cambiar o sacar plata.',
     '*Cash* es la plata en billetes.', 'Comisiones'),
  DI('Completá el diálogo en la caja.',
     [('Cajera', "I'm sorry, your card was declined."), ('Vos', '___'), ('Cajera', 'Sure. That is forty dollars in cash, then.')],
     ['Can I pay in cash?', 'Can I have a refund?', 'Is there a warranty?'], 0,
     'La cajera te dice cuánto es en efectivo, así que preguntaste si podías pagar así.',
     '*In cash* es “en efectivo”.', 'Tarjeta'),
  FI('Completá: ¿aceptan tarjeta de crédito?', ['accept'], ['except', 'expect'],
     '*Accept* es “aceptar”. *Except* es “excepto” y *expect*, “esperar”.',
     'Se parecen: fijate la primera letra.', 'Tarjeta',
     text='Do you ___ credit cards?'),
  ])

LESSONS = [L4, L5, L6]
