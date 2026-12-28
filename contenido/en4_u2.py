"""Inglés para viajar, Experto. Unidad 2: Situaciones complejas.

Las frases en inglés van en cursiva en tarjetas, consignas, explicaciones y pistas (la app las lee con voz en inglés).
En opciones, pares, renglones y textos para completar van sin formato.
Las traducciones van entre comillas “así”.
"""
from autor import *

UNIT = 'Situaciones complejas'

L4 = L('en4-04', 'Trabajar o estudiar afuera',
  'Entendés los trámites de una visa, respondés en una entrevista, contás tu experiencia y hacés tus propias preguntas.',
  ['Visas', 'Una entrevista', 'Tu experiencia', 'Preguntas para hacer'],
  [
  C('Visas',
    'Para trabajar o estudiar afuera casi siempre necesitás una visa, *a visa*. Las palabras de los trámites:\n\n'
    '- *Work visa* (de trabajo), *student visa* (de estudiante) y *working holiday visa* (de vacaciones y trabajo, para jóvenes).\n'
    '- *Application form* (formulario de solicitud), *requirements* (requisitos), *appointment* (turno) y *fee* (arancel).\n'
    '- *How long does it take?* (“¿cuánto tarda?”).\n\n'
    '> **Ojo:** los requisitos cambian seguido. Revisalos siempre en la página oficial de la embajada o del gobierno del país, nunca en una agencia que te cobre por “asegurarte” la visa.'),
  MA('Uní cada palabra del trámite con su significado.',
     [['Work visa', 'Visa de trabajo'], ['Requirements', 'Requisitos'], ['Appointment', 'Turno'], ['Application form', 'Formulario de solicitud']],
     'Son las palabras que vas a leer en cualquier página de visas.',
     '*Apply* es “solicitar”.', 'Visas'),
  LI('Escuchá lo que te explican y elegí qué tenés que hacer.', 'You need to book an appointment and bring all the documents on the list.',
     ['Sacar turno y llevar todos los papeles de la lista', 'Ir sin turno', 'Mandar los papeles por correo'], 0,
     '*Book an appointment* es “sacar turno”, y *bring all the documents*, “llevar todos los papeles”.',
     '*Appointment* es “turno”.', 'Visas'),

  C('Una entrevista',
    'En una entrevista de trabajo o en una universidad te pueden preguntar:\n\n'
    '- *Tell me about yourself* (“contame de vos”).\n'
    '- *Why do you want this job?* (“¿por qué querés este trabajo?”).\n'
    '- *What are your strengths?* (“¿cuáles son tus fortalezas?”).\n'
    '- *Where do you see yourself in five years?* (“¿dónde te ves en cinco años?”).\n\n'
    "Para presentarte: *I'm a nurse with three years of experience* (“soy enfermera, con tres años de experiencia”).\n\n"
    '> **Idea clave:** respondé corto y con un ejemplo concreto. Practicá las respuestas en voz alta antes.'),
  CH('En una entrevista te dicen *Tell me about yourself*. ¿Qué esperan?',
     ['Que te presentes y cuentes tu experiencia, en poco tiempo', 'Que cuentes tu vida desde que naciste', 'Que hables de tu familia', 'Que preguntes por el sueldo'], 0,
     'Esperan una presentación corta: quién sos, qué hacés y qué experiencia tenés.',
     'Pensá en lo que le sirve a quien te entrevista.', 'Entrevista'),
  DI('Completá el diálogo en la entrevista.',
     [('Entrevistadora', 'Why do you want this job?'), ('Vos', '___'), ('Entrevistadora', 'That sounds great. Tell me more about your experience.')],
     ['Because I love working with people, and I want to improve my English.', 'Because I need money, that is all.', 'I dunno.'], 0,
     'Una buena respuesta da razones concretas y positivas. *I dunno* es demasiado informal para una entrevista.',
     'Pensá en lo que le gusta escuchar a quien te entrevista.', 'Entrevista'),

  C('Tu experiencia',
    'Para contar tu experiencia:\n\n'
    '- *I have worked as a waiter for two years* (“trabajo de mozo hace dos años”).\n'
    '- *I worked in a hotel in Mendoza* (“trabajé en un hotel en Mendoza”): para algo que ya terminó va el pasado de siempre.\n'
    "- *I'm good at working in a team* (“soy bueno trabajando en equipo”).\n"
    '- *I can speak Spanish and English* (“hablo castellano e inglés”).\n\n'
    '> **Ojo:** el currículum es *CV* en el Reino Unido y *résumé* en Estados Unidos.'),
  FI('Completá: trabajo de mozo hace dos años.', ['for'], ['since', 'during'],
     'Con una cantidad de tiempo, como *two years*, va *for*. *Since* va con el momento en que empezaste: *since 2023*.',
     '*Two years* es una cantidad de tiempo.', 'Experiencia',
     text='I have worked as a waiter ___ two years.'),
  TY('Escribí en inglés “soy bueno trabajando en equipo”.',
     ["I'm good at working in a team.", 'I am good at working in a team.', "I'm good at teamwork.", 'I am good at teamwork.', "I'm good at working in teams."],
     "Se dice *I'm good at working in a team*. Después de *good at*, el verbo va como en *working*.",
     "Empezá con *I'm good at*.", 'Experiencia'),

  C('Preguntas para hacer',
    'Al final te van a decir *Do you have any questions?* (“¿tenés alguna pregunta?”). Conviene tener alguna preparada:\n\n'
    '- *What would a typical day look like?* (“¿cómo sería un día normal?”).\n'
    '- *What are the working hours?* (“¿cuál es el horario?”).\n'
    '- *Is accommodation included?* (“¿incluye alojamiento?”).\n'
    '- *When can I start?* (“¿cuándo puedo empezar?”).\n'
    '- *What are the next steps?* (“¿cuáles son los próximos pasos?”).\n\n'
    'Y al despedirte: *Thank you for your time* (“gracias por su tiempo”).'),
  LI('Escuchá la pregunta y elegí qué quiere saber.', 'Is accommodation included, or do I need to find a place to stay?',
     ['Si el alojamiento está incluido o tiene que buscar dónde vivir', 'Si la comida está incluida', 'Cuándo puede empezar a trabajar'], 0,
     '*Accommodation* es el alojamiento, y *a place to stay*, un lugar donde quedarse.',
     '*Stay* es “quedarse”.', 'Preguntas'),
  OR('Ordená las palabras para preguntar cuáles son los próximos pasos.', ['What', 'are', 'the next', 'steps?'],
     '*What are the next steps?* es una buena pregunta para el final de cualquier entrevista.',
     'Empezá por *What*.', 'Preguntas'),
  ],
  [
  CH('¿Dónde conviene revisar los requisitos de una visa?', ['En la página oficial de la embajada o del gobierno del país', 'En una agencia que te asegura la visa', 'En un grupo de redes sociales'], 0,
     'Los requisitos cambian seguido y la información oficial es la única segura. Nadie puede asegurarte una visa.',
     'Pensá en quién decide la visa.', 'Visas'),
  TY('Escribí en inglés la pregunta “¿cuánto tarda?”, hablando del trámite.', ['How long does it take?', 'How long will it take?'],
     'Se pregunta *How long does it take?*. *How long* pregunta por el tiempo.',
     'Empezá con *How long*.', 'Visas'),
  LI('Escuchá lo que te pide la entrevistadora y elegí qué quiere.', 'Tell me about yourself and why you want to work here.',
     ['Que te presentes y digas por qué querés trabajar ahí', 'Que cuentes por qué te fuiste de tu país', 'Que digas cuánto querés ganar'], 0,
     '*Tell me about yourself* es “contame de vos”, y *why you want to work here*, “por qué querés trabajar acá”.',
     '*Yourself* es “vos mismo”.', 'Entrevista'),
  MA('Uní cada pregunta de la entrevista con su significado.',
     [['Tell me about yourself.', 'Contame de vos.'], ['What are your strengths?', '¿Cuáles son tus fortalezas?'],
      ['Why do you want this job?', '¿Por qué querés este trabajo?'], ['Where do you see yourself in five years?', '¿Dónde te ves en cinco años?']],
     'Son de las preguntas más comunes en cualquier entrevista. Conviene tener las respuestas pensadas.',
     '*Strengths* son “fortalezas”.', 'Entrevista'),
  CH('¿Qué frase cuenta un trabajo que ya terminó?', ['I worked in a hotel in Mendoza.', 'I have worked here since 2022.', "I'm working in a hotel now."], 0,
     'Para algo terminado va el pasado de siempre: *I worked*. *I have worked here since 2022* dice que todavía trabajás ahí.',
     'Buscá el pasado de siempre.', 'Experiencia'),
  DI('Completá el diálogo en la entrevista.',
     [('Entrevistador', 'Do you speak any other languages?'), ('Vos', '___'), ('Entrevistador', 'Great. That is very useful here.')],
     ['Yes, I speak Spanish and English, and a little Portuguese.', 'Yes, I have worked as a waiter.', 'No, I have no questions.'], 0,
     'Te preguntan qué otros idiomas hablás, así que respondés con los idiomas.',
     '*Languages* son “idiomas”.', 'Experiencia'),
  TF('Cuando te preguntan *Do you have any questions?*, conviene tener alguna pregunta preparada.', True,
     'Hacer una buena pregunta muestra interés. Decir que no tenés ninguna puede parecer desinterés.',
     'Pensá en qué muestra una buena pregunta.', 'Preguntas'),
  FI('Completá la despedida: gracias por su tiempo.', ['time'], ['times', 'job'],
     '*Thank you for your time* es la forma amable de cerrar una entrevista.',
     'Tiempo es *time*.', 'Preguntas',
     text='Thank you for your ___.'),
  ])


L5 = L('en4-05', 'Alquilar un departamento',
  'Alquilás por meses: entendés el contrato y el depósito, preguntás por los servicios, hablás con el dueño y negociás condiciones con if.',
  ['Depósito y contrato', 'Servicios', 'El dueño', 'Condiciones con if'],
  [
  C('Depósito y contrato',
    'Para alquilar por meses:\n\n'
    '- *The rent* es el alquiler mensual: *The rent is 900 dollars a month*.\n'
    '- *The deposit* es el depósito, que te devuelven al irte si no hay daños.\n'
    '- *The lease* o *the contract* es el contrato. *How long is the lease?* (“¿por cuánto tiempo es el contrato?”).\n'
    '- *Is the deposit refundable?* (“¿el depósito se devuelve?”).\n\n'
    '> **Ojo:** nunca transfieras plata antes de ver el departamento y el contrato. Es la estafa más común.'),
  MA('Uní cada palabra del alquiler con su significado.',
     [['Rent', 'Alquiler mensual'], ['Deposit', 'Depósito'], ['Lease', 'Contrato'], ['Refundable', 'Que se devuelve']],
     '*Rent* es lo que pagás cada mes, *deposit* lo que dejás de garantía y *lease*, el contrato.',
     '*Refund* es devolver la plata.', 'Contrato'),
  LI('Escuchá las condiciones y elegí qué dicen.', 'The rent is nine hundred dollars a month, plus one month of deposit.',
     ['900 dólares por mes, más un mes de depósito', '900 dólares por semana, sin depósito', 'Un depósito de 9.000 dólares'], 0,
     '*Nine hundred dollars a month* son 900 dólares por mes, y *plus one month of deposit*, más un mes de depósito.',
     '*A month* es “por mes”.', 'Contrato'),

  C('Servicios',
    'Antes de firmar, preguntá qué incluye el precio:\n\n'
    '- *Are utilities included?* (“¿los servicios están incluidos?”). Los servicios son el agua, la luz y el gas: *water*, *electricity* y *gas*.\n'
    '- *Is internet included?*\n'
    '- *Is it furnished?* (“¿está amueblado?”). *Unfurnished* es sin muebles.\n'
    '- *Bills* son las facturas de los servicios.\n\n'
    '> **Ojo:** acá *gas* es el gas de la casa, no la nafta.'),
  CH('El aviso dice *Furnished, utilities included*. ¿Qué significa?', ['Que tiene muebles y el precio incluye los servicios', 'Que no tiene muebles', 'Que los servicios se pagan aparte'], 0,
     '*Furnished* es amueblado, y *utilities included*, con los servicios incluidos.',
     '*Furniture* son los muebles.', 'Servicios'),
  TY('Escribí en inglés la pregunta “¿los servicios están incluidos?”.', ['Are utilities included?', 'Are the utilities included?', 'Are bills included?', 'Are the bills included?'],
     'Se pregunta *Are utilities included?*. También se dice *Are bills included?*, con *bills*, las facturas.',
     '*Utilities* son los servicios.', 'Servicios'),

  C('El dueño',
    'El dueño es *the landlord*, o *the landlady* si es mujer. Con él vas a hablar de:\n\n'
    "- Arreglos: *The heating isn't working. Could you fix it?* (“no anda la calefacción, ¿la podrías arreglar?”).\n"
    '- Reglas: *Can I have a pet?* (“¿puedo tener una mascota?”).\n'
    '- Pagos: *When is the rent due?* (“¿cuándo vence el alquiler?”).\n'
    "- Mudanzas: *Move in* es mudarte a un lugar, y *move out*, irte. *I'm moving out at the end of the month* (“me voy a fin de mes”).\n\n"
    '> **Idea clave:** pedí todo por escrito, también los arreglos que te prometen.'),
  DI('Completá el mensaje con la dueña.',
     [('Vos', 'Hi. The kitchen sink is leaking.'), ('Dueña', '___'), ('Vos', 'Great. I will be home all day.')],
     ["I'm sorry. I'll send a plumber tomorrow morning.", 'The rent is due on the first.', 'Yes, you can have a pet.'], 0,
     'Avisaste que pierde la pileta de la cocina, y después decís que vas a estar en casa: la dueña te manda un plomero.',
     '*Plumber* es “plomero”.', 'El dueño'),
  FI('Completá: me voy del departamento a fin de mes.', ['out'], ['in', 'off'],
     '*Move out* es irte de un lugar. *Move in* sería mudarte a uno nuevo.',
     'Te vas: salís.', 'El dueño',
     text="I'm moving ___ at the end of the month."),

  C('Condiciones con *if*',
    'Para hablar de condiciones se usa *if* (“si”):\n\n'
    '- *If you pay three months in advance, we can lower the rent* (“si pagás tres meses por adelantado, podemos bajar el alquiler”).\n'
    '- *If something breaks, call me* (“si se rompe algo, llamame”).\n'
    '- *What happens if I leave early?* (“¿qué pasa si me voy antes?”).\n\n'
    'Después de *if* va el presente, y en la otra parte, *will*, *can* o un pedido.\n\n'
    '> **Ojo:** después de *if* no se usa *will*. Se dice *If it rains*, no *If it will rain*.'),
  OR('Ordená las palabras para decir “si se rompe algo, llamame”.', ['If', 'something', 'breaks,', 'call me.'],
     'Después de *if* va el presente, *breaks*, y en la otra parte, el pedido: *call me*.',
     'Empezá por *If*.', 'Condiciones'),
  LI('Escuchá la oferta y elegí qué te proponen.', 'If you stay for six months, we will give you a discount.',
     ['Un descuento si te quedás seis meses', 'Quedarte seis meses sí o sí', 'Un descuento de seis dólares'], 0,
     '*If you stay for six months* es “si te quedás seis meses”, y *we will give you a discount*, “te hacemos un descuento”.',
     '*If* es “si”.', 'Condiciones'),
  ],
  [
  TY('Escribí en inglés la pregunta “¿el depósito se devuelve?”.', ['Is the deposit refundable?', 'Do I get the deposit back?', 'Will I get the deposit back?'],
     'Se pregunta *Is the deposit refundable?*. También se puede decir *Do I get the deposit back?*, “¿me devuelven el depósito?”.',
     'Usá *refundable*.', 'Contrato'),
  TF('Conviene transferir el depósito antes de ver el departamento, para reservarlo.', False,
     'Es la estafa más común. Nunca transfieras plata antes de ver el departamento y el contrato.',
     'Pensá en quién puede estar del otro lado.', 'Contrato'),
  LI('Escuchá y elegí qué te dicen del departamento.', "It's unfurnished, and the bills are not included.",
     ['No tiene muebles y los servicios se pagan aparte', 'Tiene muebles y los servicios están incluidos', 'No tiene luz ni agua'], 0,
     '*Unfurnished* es sin muebles, y *the bills are not included*, que los servicios no están incluidos.',
     'Fijate cómo empieza *unfurnished*.', 'Servicios'),
  CL('Clasificá cada palabra: ¿es un servicio o un mueble?', ['Servicio', 'Mueble'],
     [('Water', 0), ('Electricity', 0), ('Gas', 0), ('Bed', 1), ('Sofa', 1), ('Table', 1)],
     '*Water*, *electricity* y *gas* son servicios, los *utilities*. *Bed*, *sofa* y *table* son muebles: cama, sillón y mesa.',
     '¿Se paga por mes o se usa para sentarse?', 'Servicios'),
  MA('Uní cada expresión del alquiler con su significado.',
     [['Landlord', 'Dueño'], ['Move in', 'Mudarse a un lugar'], ['Move out', 'Irse de un lugar'], ['Rent is due', 'Vence el alquiler']],
     '*Move in* y *move out* son mudarse a un lugar e irse. *Due* es la fecha en que vence un pago.',
     '*Out* es salir.', 'El dueño'),
  CH('Querés tener tu perro en el departamento. ¿Qué le preguntás al dueño?', ['Can I have a pet?', 'Can I have a refund?', 'Can I have the bill?'], 0,
     '*Pet* es “mascota”, así que preguntás *Can I have a pet?*, “¿puedo tener una mascota?”.',
     '*Pet* es “mascota”.', 'El dueño'),
  FI('Completá: si mañana llueve, nos quedamos en casa.', ['rains'], ['rain', 'rained'],
     'Después de *if* va el presente: *If it rains*. Con *it*, el verbo lleva *s*.',
     'Es presente, con *it*.', 'Condiciones',
     text='If it ___ tomorrow, we will stay home.'),
  DI('Completá el diálogo con el dueño.',
     [('Vos', 'What happens if I leave before the end of the lease?'), ('Dueño', '___'), ('Vos', 'OK. Then I need to tell you one month before.')],
     ['If you tell me one month before, you get the deposit back.', 'The rent is nine hundred dollars.', 'Yes, it is furnished.'], 0,
     'Después decís que tenés que avisar un mes antes, así que el dueño te puso esa condición con *if*.',
     '¿De dónde sale lo de avisar un mes antes?', 'Condiciones'),
  ])


L6 = L('en4-06', 'Negociar',
  'Pedís un descuento, hacés una oferta, aceptás o rechazás con cortesía y cerrás el trato.',
  ['Pedir un descuento', 'Ofrecer', 'Aceptar o rechazar', 'Cerrar el trato'],
  [
  C('Pedir un descuento',
    'En mercados, ferias y alquileres a veces se puede negociar:\n\n'
    '- *Is that your best price?* (“¿es su mejor precio?”).\n'
    '- *Can you do it for less?* (“¿me lo deja más barato?”).\n'
    '- *Is there a discount if I pay in cash?* (“¿hay descuento si pago en efectivo?”).\n'
    '- *What if I buy two?* (“¿y si compro dos?”).\n\n'
    '> **Ojo:** en los negocios con precio fijo, como supermercados o cadenas, no se regatea. En mercados y ferias, sí.'),
  CH('En una feria te gusta una campera, pero está cara. ¿Qué preguntás?', ['Is that your best price?', 'Is that your best friend?', 'Is it under warranty?', 'Is it gluten-free?'], 0,
     '*Is that your best price?* es la forma amable de pedir que te lo dejen más barato.',
     '*Price* es “precio”.', 'Descuento'),
  LI('Escuchá la pregunta y elegí qué quiere saber.', 'Is there a discount if I pay in cash?',
     ['Si hay descuento pagando en efectivo', 'Si aceptan tarjeta', 'Si puede pagar en cuotas'], 0,
     '*Discount* es descuento, e *in cash*, en efectivo.',
     '*Cash* es “efectivo”.', 'Descuento'),

  C('Ofrecer',
    'Para hacer una oferta:\n\n'
    '- *I can offer you 40* (“le puedo ofrecer 40”).\n'
    '- *How about 30?* (“¿qué tal 30?”).\n'
    "- *I'll give you 50 for both* (“le doy 50 por los dos”).\n"
    "- *That's a bit too much for me* (“es un poco mucho para mí”).\n\n"
    '> **Idea clave:** empezá un poco por debajo de lo que querés pagar, así hay lugar para acercarse. Y siempre con buena onda.'),
  FI('Completá: ¿qué tal 30 dólares?', ['about'], ['much', 'many'],
     '*How about...?* es “¿qué tal...?”: sirve para proponer un precio.',
     'No es *How much*, que pregunta el precio.', 'Ofrecer',
     text='How ___ thirty dollars?'),
  TY('Escribí en inglés “le doy 50 por los dos”.',
     ["I'll give you 50 for both.", 'I will give you 50 for both.', "I'll give you fifty for both.", "I'll give you 50 for the two.", "I'll give you 50 dollars for both."],
     "Se dice *I'll give you 50 for both*. *Both* es “los dos”.",
     "Empezá con *I'll give you*.", 'Ofrecer'),

  C('Aceptar o rechazar',
    'Si te hacen una contraoferta:\n\n'
    "- Para aceptar: *OK, it's a deal* (“trato hecho”) o *Sounds fair* (“me parece justo”).\n"
    "- Para rechazar con cortesía: *Sorry, that's too much for me* (“perdón, es mucho para mí”) o *I'll think about it* (“lo voy a pensar”).\n"
    '- Para irte sin comprar: *Thanks anyway* (“gracias igual”).\n\n'
    'Muchas veces, cuando te estás yendo, el vendedor baja el precio.'),
  MA('Uní cada respuesta a una oferta con su significado.',
     [["It's a deal.", 'Trato hecho.'], ['Sounds fair.', 'Me parece justo.'], ["I'll think about it.", 'Lo voy a pensar.'], ['Thanks anyway.', 'Gracias igual.']],
     'Las dos primeras aceptan. Las otras dos dicen que no, con cortesía.',
     '*Deal* es “trato”.', 'Aceptar o rechazar'),
  DI('Completá el diálogo en el mercado.',
     [('Vendedor', 'OK, my final price is 45.'), ('Vos', '___'), ('Vendedor', 'Wait, wait. 40, just for you.')],
     ['Sorry, that is too much for me. Thanks anyway.', "OK, it's a deal.", 'Is it under warranty?'], 0,
     'El vendedor baja el precio cuando te vas, así que rechazaste los 45 con cortesía.',
     '¿Por qué el vendedor baja el precio?', 'Aceptar o rechazar'),

  C('Cerrar el trato',
    'Para terminar:\n\n'
    '- *Deal* (“trato hecho”) y, a veces, un apretón de manos: *a handshake*.\n'
    '- *Can you wrap it, please?* (“¿me lo envuelve?”).\n'
    '- *Can I have a receipt?* (“¿me da el ticket?”).\n'
    '- En un alquiler o un servicio, confirmá por escrito: *Can you send me that in writing?* (“¿me lo manda por escrito?”).\n\n'
    'Y para despedirte: *Pleasure doing business with you* (“un gusto hacer negocios con usted”).'),
  LI('Escuchá y elegí qué hace.', 'Deal. Can you send me that in writing, please?',
     ['Acepta y pide que se lo manden por escrito', 'Rechaza la oferta', 'Pide que se lo envuelvan'], 0,
     '*Deal* es “trato hecho”, e *in writing*, “por escrito”.',
     '*Writing* tiene que ver con escribir.', 'Cerrar el trato'),
  OR('Ordená las palabras para pedir que te lo envuelvan.', ['Can', 'you', 'wrap it,', 'please?'],
     '*Can you wrap it, please?*: *wrap* es envolver.',
     'Empezá por *Can*.', 'Cerrar el trato'),
  ],
  [
  TY('Escribí en inglés la pregunta “¿me lo deja más barato?”.', ['Can you do it for less?', 'Could you do it for less?', 'Can you make it cheaper?', 'Can you give me a discount?'],
     'Se pregunta *Can you do it for less?*. *For less* es “por menos”.',
     'Usá *for less*.', 'Descuento'),
  TF('En un supermercado se puede negociar el precio.', False,
     'En los negocios con precio fijo, como supermercados o cadenas, no se regatea. En mercados y ferias, sí.',
     'Pensá en los precios con etiqueta.', 'Descuento'),
  LI('Escuchá y elegí qué propone.', "That's a bit too much for me. How about thirty?",
     ['Le parece caro y ofrece 30', 'Acepta el precio', 'Quiere pagar más de 30'], 0,
     "*That's a bit too much for me* es “es un poco mucho para mí”, y *How about thirty?*, “¿qué tal 30?”.",
     '*How about* propone algo.', 'Ofrecer'),
  CH('Te piden 50 por una campera y querés pagar unos 40. ¿Con cuánto conviene empezar?',
     ['Con un poco menos, como 35', 'Con 50, para no ofender', 'Con 60, para quedar bien', 'Con 5, para ver qué pasa'], 0,
     'Empezar un poco por debajo de lo que querés pagar deja lugar para acercarse. Una oferta muy baja puede cortar la charla.',
     'Dejá lugar para acercarte a 40.', 'Ofrecer'),
  LI('Escuchá y elegí qué responde.', "I'll think about it. Thanks anyway.",
     ['Que lo va a pensar y agradece igual', 'Que acepta el trato', 'Que quiere otro color'], 0,
     "*I'll think about it* es “lo voy a pensar”, y *Thanks anyway*, “gracias igual”.",
     '*Think* es “pensar”.', 'Aceptar o rechazar'),
  FI('Completá: está bien, trato hecho.', ['deal'], ['dear', 'idea'],
     "*It's a deal* es “trato hecho”.",
     'Es “trato”.', 'Aceptar o rechazar',
     text="OK, it's a ___."),
  DI('Completá el diálogo en la feria.',
     [('Vendedora', 'Deal. Do you need anything else?'), ('Vos', '___'), ('Vendedora', 'Sure. Here you are.')],
     ['Can you wrap it, please? It is a gift.', 'How about thirty?', "I'll think about it."], 0,
     'El trato ya está cerrado y la vendedora te da lo que pediste: le pediste que lo envolviera.',
     'El precio ya está arreglado.', 'Cerrar el trato'),
  CH('¿Para qué sirve preguntar *Can you send me that in writing?*?', ['Para tener por escrito lo que acordaron', 'Para que te manden el producto por correo', 'Para pedir un descuento'], 0,
     'Tener lo acordado por escrito evita malentendidos, sobre todo en alquileres y servicios.',
     '*In writing* es “por escrito”.', 'Cerrar el trato'),
  ])

LESSONS = [L4, L5, L6]
