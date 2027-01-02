"""Inglés para el trabajo, Principiante. Unidad 2: Comunicarte en el día a día.

El teléfono, los números, horarios y fechas, y el primer email de trabajo.
"""
from autor import *

UNIT = 'Comunicarte en el día a día'

L4 = L('ew1-04', 'Atender el teléfono',
  'Atendés una llamada de trabajo, preguntás por alguien, dejás y tomás un mensaje, y pedís que te deletreen o repitan algo.',
  ['Atender y decir quién sos', 'Preguntar por alguien', 'Dejar un mensaje', 'Deletrear y pedir que repitan'],
  [
  C('Atender y decir quién sos',
    'En el trabajo se atiende con el saludo, el área o la empresa, y tu nombre con *speaking*: *Good morning, Sales department, Tom speaking.* (“buen día, ventas, habla Tom”). Después: *How can I help you?* (“¿en qué lo puedo ayudar?”).\n\n'
    'Por teléfono, para decir quién sos se usa *This is*: *Hi, this is Ana from the bank* (“hola, habla Ana, del banco”).'),
  CH('Atendés el teléfono en el trabajo. ¿Qué decís?', ['Good morning, Sales department, Tom speaking.', 'Hello, who are you?', 'Yes?', 'Tom is me.'], 0,
     'Se atiende con el saludo, el área y tu nombre con *speaking*.',
     'Buscá la que dice *speaking*.', 'Atender el teléfono'),
  LI('Escuchá y elegí quién llama.', 'Hi, this is Emma from the bank.', ['Emma, del banco', 'Ben, del banco', 'Emma, de sistemas'], 0,
     'Dice *this is Emma from the bank*: habla Emma, del banco.',
     'Prestá atención al nombre y al lugar.', 'Atender el teléfono'),

  C('Preguntar por alguien',
    'Para pedir hablar con alguien: *Could I speak to the sales manager, please?* (“¿podría hablar con el gerente de ventas?”).\n\n'
    'Las respuestas más comunes:\n\n'
    '- *Hold on, please* o *Just a moment, please*: “un momento, por favor”;\n'
    '- *I\'ll put you through*: “le paso la llamada”;\n'
    '- *I\'m sorry, she\'s in a meeting*: “perdón, está en una reunión”.'),
  DI('Completá el diálogo: llamás a una empresa.',
     [('Vos', 'Could I speak to the sales manager, please?'), ('Recepcionista', '___')],
     ["Just a moment, please. I'll put you through.", 'Yes, you could.', 'I speak English.'], 0,
     'La recepcionista te pide un momento y te pasa la llamada: *I\'ll put you through*.',
     'Te van a pasar con esa persona.', 'Preguntar por alguien'),
  MA('Uní cada frase telefónica con su traducción.',
     [['Hold on, please.', 'Espere un momento, por favor.'], ["I'll put you through.", 'Le paso la llamada.'], ["She's in a meeting.", 'Está en una reunión.']],
     '*Hold on* es esperar en la línea, *put through* es pasar la llamada y *meeting* es reunión.',
     'Empezá por la que tiene *meeting*.', 'Preguntar por alguien'),

  C('Dejar un mensaje',
    'Si la persona no está, podés decir *Can I leave a message?* (“¿puedo dejar un mensaje?”), o te van a preguntar *Would you like to leave a message?*\n\n'
    'Lo más común es pedir que te llamen: *Could you ask him to call me back?* (“¿le puede pedir que me devuelva la llamada?”).\n\n'
    'Si sos vos quien toma el mensaje: *Can I have your name and number, please?*'),
  OR('Ordená las palabras para preguntar si podés dejar un mensaje.', ['Can', 'I', 'leave', 'a', 'message?'],
     '*Can I leave a message?*: *leave* es dejar.',
     'Empieza con *Can I*.', 'Dejar un mensaje'),
  CH('Alguien te dice *Could you ask him to call me back?* ¿Qué te pide?',
     ['Que le pidas a él que le devuelva la llamada.', 'Que lo llames ahora.', 'Que le pases la llamada.', 'Que le digas cuándo vuelve.'], 0,
     '*Call back* es devolver la llamada: te pide que le avises a esa persona que lo llame.',
     '*Call back* es llamar de vuelta.', 'Dejar un mensaje'),

  C('Deletrear y pedir que repitan',
    'Por teléfono es muy común tener que deletrear nombres y correos. Pedí *Could you spell that, please?* (“¿me lo deletrea?”), o si no entendiste, *Sorry, could you repeat that?* y *Could you speak more slowly, please?*\n\n'
    'En un correo, la arroba se dice *at* y el punto, *dot*: *ana.lopez@mail.com* se dice *ana dot lopez at mail dot com*.\n\n'
    '> **Ojo:** algunas letras suenan distinto que en castellano. La E suena como nuestra “i”, la I como “ay” y la G como “yi”.'),
  TY('No escuchaste bien un apellido. Escribí en inglés cómo pedís que te lo deletreen.',
     ['Could you spell that, please', 'Could you spell that', 'Can you spell that, please', 'Can you spell that', 'Could you spell it, please', 'Can you spell it, please', 'Could you spell it', 'Can you spell it'],
     '*Could you spell that, please?*: *spell* es deletrear.',
     'Deletrear es *spell*.', 'Deletrear y pedir que repitan'),
  LI('Escuchá el correo y elegí cuál es.', "It's tom dot brown at mail dot com.", ['tom.brown@mail.com', 'tom-brown@mail.com', 'tom@brown.mail.com'], 0,
     'Se dice *tom dot brown at mail dot com*: *dot* es el punto y *at* es la arroba.',
     'Fijate dónde dice *at*.', 'Deletrear y pedir que repitan'),
  ],
  [
  LI('Escuchá y elegí qué te piden.', 'Hold on, please.', ['Que esperes un momento', 'Que cortes', 'Que llames más tarde'], 0,
     '*Hold on, please* es “espere un momento, por favor”: no cortes.',
     '*Hold* es sostener: seguí en la línea.', 'Preguntar por alguien'),
  CH('Llamás a una empresa y querés hablar con alguien de ventas. ¿Qué decís?', ['Could I speak to someone in Sales, please?', 'Give me Sales.', 'Are you Sales?', 'I want a sales.'], 0,
     '*Could I speak to...?* es la forma amable de pedir hablar con alguien.',
     'Buscá la que empieza con *Could I*.', 'Preguntar por alguien'),
  FI('Completá para decir “habla Ben” al atender el teléfono.', ['speaking'], ['talking', 'speak'],
     'Al atender se dice el nombre y *speaking*: *Good morning, Ben speaking*.',
     'Es una forma del verbo *speak*.', 'Atender el teléfono', text='Good morning, Ben ___.'),
  TF('Por teléfono, para decir quién sos, se usa *This is*, como en *This is Tom*.', True,
     'En el teléfono no se dice *I am Tom*: se dice *This is Tom*.',
     'Es la misma frase que para presentar a alguien.', 'Atender el teléfono'),
  DI('Completá el diálogo: la persona que buscás no está.',
     [('Recepcionista', "I'm sorry, she's in a meeting."), ('Vos', '___')],
     ['Can I leave a message?', 'Nice to meet you.', 'Yes, I am.'], 0,
     'Si la persona no puede atender, pedís dejar un mensaje con *Can I leave a message?*, “¿puedo dejar un mensaje?”.',
     'No puede atenderte ahora.', 'Dejar un mensaje'),
  TY('Escribí en inglés: “¿podría repetirlo, por favor?”.',
     ['Could you repeat that, please', 'Could you repeat that', 'Can you repeat that, please', 'Can you repeat that', 'Could you repeat it, please', 'Could you repeat, please', 'Can you repeat, please'],
     '*Could you repeat that, please?* es la forma amable de pedir que repitan.',
     'Repetir es *repeat*.', 'Deletrear y pedir que repitan'),
  MA('Uní cada signo de un correo con cómo se dice en inglés.', [['@', 'at'], ['.', 'dot'], ['-', 'dash']],
     'La arroba es *at*, el punto es *dot* y el guion es *dash*.',
     'Empezá por la arroba.', 'Deletrear y pedir que repitan'),
  OR('Ordená las palabras: “¿le puede pedir que me llame?”.', ['Could', 'you', 'ask', 'him', 'to call', 'me back?'],
     '*Could you ask him to call me back?*: *call back* es devolver la llamada.',
     'Empieza con *Could you*.', 'Dejar un mensaje'),
  ])

L5 = L('ew1-05', 'Números, horarios y fechas',
  'Decís y entendés números grandes, precios, horarios, fechas y plazos, y evitás las confusiones más comunes entre el inglés y el castellano.',
  ['Números grandes y precios', 'La hora', 'Fechas', 'Plazos'],
  [
  C('Números grandes y precios',
    'Algunos números clave: *one hundred* (100), *one thousand* (1.000), *one million* (1.000.000). 2.500 se dice *two thousand five hundred*.\n\n'
    '> **Ojo:** en inglés, los miles se separan con coma y los decimales con punto, al revés que acá. *2,500.50* es nuestro 2.500,50.\n\n'
    'Con los precios, el signo va adelante y se lee al final: *$1,200* es *one thousand two hundred dollars*.'),
  CH('En un informe en inglés dice 3,500. ¿Qué número es?', ['Tres mil quinientos', 'Tres coma cinco', 'Treinta y cinco', 'Trescientos cincuenta'], 0,
     'En inglés la coma separa los miles: 3,500 es nuestro 3.500, tres mil quinientos.',
     'En inglés, la coma separa los miles.', 'Números grandes'),
  LI('Escuchá y elegí el total.', 'The total is four thousand two hundred dollars.', ['4.200 dólares', '4.020 dólares', '420 dólares'], 0,
     '*Four thousand two hundred* es 4.200.',
     'Prestá atención a *thousand* y a *hundred*.', 'Números grandes'),

  C('La hora',
    'Para decir la hora: *It\'s nine o\'clock* (9 en punto), *nine fifteen* o *a quarter past nine* (9:15), *nine thirty* o *half past nine* (9:30), *a quarter to ten* (9:45).\n\n'
    'En inglés no se suele usar el reloj de 24 horas: se dice *a.m.* para la mañana y *p.m.* para la tarde y la noche. *The meeting is at 3 p.m.* es a las 15.'),
  MA('Uní cada hora con cómo se dice en inglés.', [['9:15', 'a quarter past nine'], ['9:30', 'half past nine'], ['9:45', 'a quarter to ten']],
     '*Quarter* es un cuarto de hora: *past* es “y” y *to* es “menos”. *Half* es media.',
     'Empezá por la media hora.', 'La hora'),
  CH('La reunión es *at 3 p.m.* ¿A qué hora es?', ['A las 15', 'A las 3 de la mañana', 'A las 13', 'A las 23'], 0,
     '*P.m.* es después del mediodía: las 3 de la tarde, o sea las 15.',
     '*P.m.* es a la tarde.', 'La hora'),

  C('Fechas',
    'Los meses y los días se escriben con mayúscula en inglés: *January*, *Monday*. Las fechas se dicen con números ordinales: *May fifth* (“5 de mayo”) o *the fifth of May*.\n\n'
    '> **Ojo:** en Estados Unidos se escribe primero el mes: *04/05/2027* es el 5 de abril, no el 4 de mayo. En Gran Bretaña, como acá, va primero el día.\n\n'
    'Para no confundirte, escribí el mes con letras: *May 5, 2027*.'),
  FI('Completá la fecha: la reunión es el 5 de mayo.', ['fifth'], ['five', 'fifty'],
     'En las fechas se usan los ordinales: *May fifth*, “5 de mayo”.',
     'Es el número ordinal, como quinto.', 'Fechas', text='The meeting is on May ___.'),
  DI('Completá el diálogo: una colega pregunta por la fecha límite.',
     [('Colega', 'When is the deadline?'), ('Vos', '___')],
     ["It's on Friday, June tenth.", "It's at the office.", "It's a big deadline."], 0,
     '*When* pregunta cuándo: se responde con una fecha.',
     'La pregunta empieza con *When*: cuándo.', 'Fechas'),

  C('Plazos',
    'Tres palabras para los plazos:\n\n'
    '- *by Friday*: “para el viernes”, como tarde ese día;\n'
    '- *until Friday*: “hasta el viernes”, algo que dura hasta ese día;\n'
    '- *before noon*: “antes del mediodía”.\n\n'
    'La fecha límite es la *deadline*. Y *ASAP*, de *as soon as possible*, quiere decir “lo antes posible”.'),
  CH('Tu jefe te dice *Please send the report by Friday*. ¿Qué te pide?',
     ['Que lo mandes el viernes como tarde.', 'Que lo mandes justo el viernes, ni antes ni después.', 'Que lo mandes después del viernes.', 'Que trabajes en el informe hasta el viernes.'], 0,
     '*By Friday* es “para el viernes”: podés mandarlo antes, pero no después.',
     '*By* marca el último día.', 'Plazos'),
  TY('Escribí en inglés: “la reunión es a las diez”.', ['The meeting is at ten', 'The meeting is at 10', "The meeting is at ten o'clock", "The meeting's at ten", "The meeting's at 10"],
     '*The meeting is at ten*: reunión es *meeting* y con la hora va *at*.',
     'Reunión es *meeting*.', 'La hora'),
  ],
  [
  LI('Escuchá y elegí la hora de la llamada.', 'The call is at half past two.', ['A las 2:30', 'A las 2:15', 'A las 12:30'], 0,
     '*Half past two* es las dos y media.',
     '*Half* es media.', 'La hora'),
  CH('¿Cómo se escribe en inglés el número que acá escribimos 1.250,75?', ['1,250.75', '1.250,75', '1 250 75', '1250,75'], 0,
     'En inglés, coma para los miles y punto para los decimales: 1,250.75.',
     'Es al revés que acá.', 'Números grandes'),
  FI('Completá: la oficina está abierta hasta las seis.', ['until'], ['by', 'since'],
     'Algo que dura hasta un momento va con *until*: *open until six*.',
     'Es la palabra que significa hasta.', 'Plazos', text='The office is open ___ six.'),
  TF('En Estados Unidos, la fecha 04/05/2027 es el 5 de abril.', True,
     'En Estados Unidos va primero el mes: 04 es abril y 05 es el día.',
     'Allá, el primer número es el mes.', 'Fechas'),
  DI('Completá el diálogo: tu jefa te consulta por un plazo.',
     [('Jefa', 'Can you finish it by Thursday?'), ('Vos', '___')],
     ["Yes, I'll send it by Thursday.", "Yes, it's Thursday.", 'No, I am Thursday.'], 0,
     'Te pregunta si podés terminarlo para el jueves: *I\'ll send it by Thursday*.',
     '*By Thursday* es para el jueves.', 'Plazos'),
  TY('Escribí con palabras, en inglés, el número 350.', ['three hundred fifty', 'three hundred and fifty'],
     '350 es *three hundred fifty*. En Gran Bretaña se agrega *and*: *three hundred and fifty*.',
     'Trescientos es *three hundred*.', 'Números grandes'),
  MA('Uní cada palabra de plazos con su traducción.', [['deadline', 'fecha límite'], ['until', 'hasta'], ['before', 'antes de']],
     '*Deadline* es la fecha límite, *until* es hasta y *before* es antes de.',
     'Empezá por *before*.', 'Plazos'),
  OR('Ordená las palabras: “la fecha límite es el viernes”.', ['The', 'deadline', 'is', 'on', 'Friday.'],
     '*The deadline is on Friday*: con los días se usa *on*.',
     'Empieza con *The deadline*.', 'Plazos', order_ok=True),
  ])

L6 = L('ew1-06', 'Tu primer email de trabajo',
  'Escribís un correo de trabajo corto y correcto: el saludo, para qué escribís, un pedido amable y el cierre.',
  ['El saludo', 'Para qué escribís', 'Pedir con cortesía', 'El cierre'],
  [
  C('El saludo',
    'El saludo depende de cuánta confianza tengas:\n\n'
    '- *Dear Mr. Brown,* o *Dear Ms. Smith,*: formal, con el apellido;\n'
    '- *Hi Emma,*: informal, muy común entre colegas;\n'
    '- *Dear Sir or Madam,*: cuando no sabés el nombre.\n\n'
    'Después del nombre va una coma, y el texto empieza en la línea siguiente.'),
  CH('Le escribís por primera vez a un cliente que no conocés, el señor Tom Brown. ¿Cómo empezás?', ['Dear Mr. Brown,', 'Hey Tom,', 'Yo Tom,', 'Brown,'], 0,
     'Con alguien que no conocés, lo formal es *Dear* con el apellido: *Dear Mr. Brown,*.',
     'Buscá la forma formal.', 'El saludo'),
  LI('Escuchá y elegí qué quiere decir.', 'I look forward to hearing from you.', ['Espero su respuesta.', 'Lo escucho ahora.', 'Le reenvío el mensaje.'], 0,
     '*I look forward to hearing from you* es un cierre amable: “espero su respuesta”.',
     '*Look forward to* es esperar algo con ganas.', 'El cierre'),

  C('Para qué escribís',
    'La primera frase dice para qué escribís:\n\n'
    '- *I\'m writing to ask about your prices*: “le escribo para consultar sus precios”;\n'
    '- *I\'m writing to confirm our meeting*: “le escribo para confirmar la reunión”;\n'
    '- *Thank you for your email*: “gracias por su correo”, si estás respondiendo.\n\n'
    'Después de una llamada: *Following our call, I\'m sending you the file* (“después de nuestra llamada, le mando el archivo”).'),
  FI('Completá la primera frase del correo: “le escribo para confirmar la reunión”.', ['confirm'], ['confirming', 'confirmed'],
     'Después de *I\'m writing to* va el verbo en su forma base: *I\'m writing to confirm the meeting*.',
     'Después de *to* va el verbo sin cambios.', 'Para qué escribís', text="I'm writing to ___ the meeting."),
  OR('Ordená las palabras: “gracias por su correo”.', ['Thank', 'you', 'for', 'your', 'email.'],
     '*Thank you for your email*: *for* es “por”.',
     'Empieza con *Thank you*.', 'Para qué escribís'),

  C('Pedir con cortesía',
    'En un correo de trabajo, los pedidos se hacen como pregunta: *Could you send me the file, please?* (“¿me podría mandar el archivo?”). Más formal: *Would it be possible to meet on Monday?*\n\n'
    'La orden directa, *Send me the file*, en inglés suena brusca, aunque agregues *please*.'),
  CH('¿Cuál de estas frases es la forma más amable de pedir un archivo?', ['Could you send me the file, please?', 'Send me the file.', 'I want the file now.', 'The file.'], 0,
     'Un pedido amable va como pregunta, con *Could you* y *please*.',
     'Buscá la que pregunta.', 'Pedir con cortesía'),
  TY('Escribí en inglés: “¿me podría mandar el informe, por favor?”.',
     ['Could you send me the report, please', 'Could you send me the report', 'Can you send me the report, please', 'Could you please send me the report', 'Can you please send me the report', 'Can you send me the report'],
     '*Could you send me the report, please?*: informe es *report*.',
     'Empezá con *Could you*.', 'Pedir con cortesía'),

  C('El cierre',
    'Antes de despedirte, una frase amable: *Let me know if you have any questions* (“cualquier duda, avisame”) o *I look forward to hearing from you* (“espero su respuesta”).\n\n'
    'Después, el saludo final con coma y tu nombre en la línea siguiente: *Best regards,* o *Kind regards,* (“saludos cordiales”). Entre colegas alcanza con *Best,* o *Thanks,*.'),
  DI('Completá el intercambio: un cliente te agradece por un correo.',
     [('Cliente', 'Thank you for the information.'), ('Vos', '___')],
     ["You're welcome. Let me know if you have any questions.", 'Dear Sir or Madam.', 'I look forward to meeting you yesterday.'], 0,
     'A un agradecimiento se responde *You\'re welcome*, y podés sumar *Let me know if you have any questions*.',
     'Te están agradeciendo.', 'El cierre'),
  MA('Uní cada parte del correo con un ejemplo.', [['El saludo', 'Dear Ms. Smith,'], ['Para qué escribís', "I'm writing to confirm our meeting."], ['El cierre', 'Best regards,']],
     'El correo empieza con el saludo, sigue con para qué escribís y termina con el cierre.',
     'Empezá por el que tiene *Dear*.', 'Las partes del email'),
  ],
  [
  LI('Escuchá y elegí cuándo se usa esta frase.', 'Kind regards.', ['Para cerrar un email', 'Para saludar al empezar', 'Para pedir disculpas'], 0,
     '*Kind regards* es “saludos cordiales”: va al final, antes de tu nombre.',
     '*Regards* son saludos de despedida.', 'El cierre'),
  CH('Le contestás un correo a una colega con la que tenés confianza. ¿Cómo la saludás?', ['Hi Emma,', 'Dear Sir or Madam,', 'To whom it may concern,', 'Dear Ms. Smith and colleagues,'], 0,
     'Entre colegas con confianza, *Hi* y el nombre es lo más común.',
     'Es la opción más informal.', 'El saludo'),
  FI('Completá el cierre: “saludos cordiales”.', ['regards'], ['regard', 'regarding'],
     'El cierre es *Kind regards*, con *regards* en plural.',
     'Va en plural.', 'El cierre', text='Kind ___,'),
  TF('En un correo de trabajo, la orden *Send me the file* suena más amable que un pedido con *Could you*.', False,
     'La orden directa suena brusca. La pregunta con *Could you* es la forma amable.',
     'Pensá cuál es una pregunta.', 'Pedir con cortesía'),
  DI('Completá el diálogo: una colega te pregunta por un correo.',
     [('Colega', 'Hi, did you get my email?'), ('Vos', '___')],
     ["Yes, thanks. I'll reply this afternoon.", 'Dear colleague.', 'Best regards.'], 0,
     'Te pregunta si recibiste su correo: *Yes, thanks*, y decís cuándo vas a responder.',
     'Te hacen una pregunta de sí o no.', 'Para qué escribís'),
  TY('Escribí en inglés: “gracias por su correo”.', ['Thank you for your email', 'Thanks for your email', 'Thank you for your message', 'Thanks for your message'],
     '*Thank you for your email*: así empieza casi cualquier respuesta.',
     'Gracias por es *Thank you for*.', 'Para qué escribís'),
  OR('Ordená las palabras: “cualquier duda, avisame”.', ['Let', 'me', 'know', 'if', 'you have', 'any questions.'],
     '*Let me know if you have any questions*: literalmente, “haceme saber si tenés preguntas”.',
     'Empieza con *Let me know*.', 'El cierre'),
  CL('Clasificá cada frase: ¿va al principio o al final del correo?', ['Al principio', 'Al final'],
     [("I'm writing to ask about the order.", 0), ('Best regards,', 1), ('Thank you for your email.', 0), ('I look forward to hearing from you.', 1), ('Dear Mr. Brown,', 0)],
     'Al principio van el saludo y para qué escribís; al final, la frase amable y el cierre.',
     '¿Abre o cierra el correo?', 'Las partes del email'),
  ])

LESSONS = [L4, L5, L6]
