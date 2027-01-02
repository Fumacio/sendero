"""Inglés para el trabajo, Principiante. Unidad 3: Trabajar con otros.

Pedir y ofrecer ayuda, la oficina y sus herramientas, y agendar reuniones.
"""
from autor import *

UNIT = 'Trabajar con otros'

L7 = L('ew1-07', 'Pedir y ofrecer ayuda',
  'Pedís ayuda a un colega de forma amable, ofrecés una mano, aceptás o rechazás con cortesía y agradecés.',
  ['Pedir ayuda', 'Ofrecer ayuda', 'Aceptar y rechazar', 'Agradecer'],
  [
  C('Pedir ayuda',
    'Para pedir ayuda a un colega, lo más amable es preguntar:\n\n'
    '- *Could you help me with this report?*: “¿me podrías ayudar con este informe?”;\n'
    '- *Do you have a minute?*: “¿tenés un minuto?”;\n'
    '- *Can you show me how to do this?*: “¿me mostrás cómo se hace?”.\n\n'
    '*Could you* suena más amable que *Can you*. Con alguien de mucha confianza, *Can you* está bien.'),
  CH('Necesitás que un colega te ayude con una planilla. ¿Qué le decís?', ['Could you help me with this spreadsheet?', 'Help me with this spreadsheet.', 'You help me spreadsheet.', 'I help you with this spreadsheet.'], 0,
     'Un pedido amable va como pregunta y empieza con *Could you*: *Could you help me with this spreadsheet?* es “¿me podrías ayudar con esta planilla?”.',
     'Buscá la que pregunta con *Could you*.', 'Pedir ayuda'),
  LI('Escuchá y elegí qué te pregunta tu colega.', 'Do you have a minute?', ['¿Tenés un minuto?', '¿Qué hora es?', '¿Terminaste?'], 0,
     '*Do you have a minute?* es “¿tenés un minuto?”: así se empieza un pedido sin interrumpir de golpe.',
     '*Minute* es minuto.', 'Pedir ayuda'),

  C('Ofrecer ayuda',
    'Para ofrecer una mano:\n\n'
    '- *Can I help you?* o *Do you need any help?*: “¿te ayudo?”, “¿necesitás ayuda?”;\n'
    '- *Let me help you with that*: “dejame que te ayude con eso”;\n'
    '- *I can do it if you want*: “si querés, lo hago yo”.\n\n'
    'Para ofrecer algo concreto se usa *Would you like...?*: *Would you like a coffee?* (“¿querés un café?”).'),
  FI('Completá para ofrecerle un café a un cliente.', ['Would'], ['Do', 'Are'],
     '*Would you like a coffee?* es la forma amable de ofrecer: “¿querés un café?”.',
     'Es la palabra que va con *like* para ofrecer.', 'Ofrecer ayuda', text='___ you like a coffee?'),
  DI('Completá el diálogo: ves a un colega con muchas cajas.',
     [('Vos', '___'), ('Colega', 'Yes, please. Thank you.')],
     ['Do you need any help?', 'What do you do?', 'Nice to meet you.'], 0,
     'Para ofrecer ayuda: *Do you need any help?* El colega acepta con *Yes, please*.',
     'Le ofrecés una mano.', 'Ofrecer ayuda'),

  C('Aceptar y rechazar',
    'Para aceptar: *Yes, please* (“sí, por favor”) o *That would be great, thanks* (“sería genial, gracias”).\n\n'
    'Para rechazar sin sonar cortante, agradecé primero: *No, thanks. I\'m fine* (“no, gracias, estoy bien”) o *Thanks, but I can manage* (“gracias, pero me las arreglo”).\n\n'
    'Si un pedido no lo podés hacer ahora: *Sorry, I\'m busy right now. Maybe later?* (“perdón, ahora estoy ocupado, ¿más tarde?”).'),
  CL('Clasificá cada respuesta: ¿acepta o rechaza la ayuda?', ['Acepta', 'Rechaza'],
     [('Yes, please.', 0), ("No, thanks. I'm fine.", 1), ('That would be great.', 0), ('Thanks, but I can manage.', 1)],
     '*Yes, please* y *That would be great* aceptan. *No, thanks* y *I can manage* rechazan con cortesía.',
     'Buscá *Yes* o *No* y las palabras que siguen.', 'Aceptar y rechazar'),
  TY('Un colega te pide ayuda, pero estás ocupado. Escribí en inglés: “perdón, ahora estoy ocupado”.',
     ["Sorry, I'm busy right now", "Sorry, I'm busy now", 'Sorry, I am busy right now', 'Sorry, I am busy now', "I'm sorry, I'm busy right now", "I'm sorry, I'm busy now"],
     '*Sorry, I\'m busy right now*: *busy* es ocupado y *right now* es “ahora mismo”.',
     'Ocupado es *busy*.', 'Aceptar y rechazar'),

  C('Agradecer',
    'Para agradecer una ayuda: *Thanks for your help* o *Thank you so much* (“muchísimas gracias”). Más formal: *I really appreciate it* (“te lo agradezco mucho”).\n\n'
    'Cuando te agradecen a vos: *You\'re welcome* (“de nada”), *No problem* o *Anytime* (“cuando quieras”).'),
  OR('Ordená las palabras: “gracias por tu ayuda”.', ['Thanks', 'for', 'your', 'help.'],
     '*Thanks for your help*: *for* es “por” y *help* es ayuda.',
     'Empieza con *Thanks*.', 'Agradecer'),
  MA('Uní cada frase de agradecimiento con su traducción.', [['You\'re welcome.', 'De nada.'], ['I really appreciate it.', 'Te lo agradezco mucho.'], ['Anytime.', 'Cuando quieras.']],
     '*You\'re welcome* y *Anytime* responden a un agradecimiento; *I really appreciate it* agradece.',
     'Empezá por el agradecimiento más formal.', 'Agradecer'),
  ],
  [
  LI('Escuchá y elegí qué quiere decir.', 'Let me help you with that.', ['Dejame que te ayude con eso.', 'Ayudame con eso.', 'No te puedo ayudar.'], 0,
     '*Let me help you* es “dejame que te ayude”: está ofreciendo ayuda.',
     '*Let me* es “dejame”.', 'Ofrecer ayuda'),
  CH('¿Cuál de estas frases pide ayuda de forma amable?', ['Could you show me how to do this?', 'Show me this.', 'Do this for me.', 'I want help now.'], 0,
     'El pedido amable va como pregunta, con *Could you*.',
     'Buscá la pregunta.', 'Pedir ayuda'),
  FI('Completá la respuesta a *Thank you so much*: “de nada”.', ['welcome'], ['thanks', 'nothing'],
     'A un agradecimiento se responde *You\'re welcome*.',
     'No se traduce palabra por palabra.', 'Agradecer', text="You're ___."),
  TF('*Thanks, but I can manage.* es una forma amable de rechazar ayuda.', True,
     'Primero agradecés y después decís que te las arreglás: es un rechazo amable.',
     '*Manage* acá es arreglárselas.', 'Aceptar y rechazar'),
  DI('Completá el diálogo: un colega te ayudó a preparar una presentación.',
     [('Vos', 'Thanks for your help. I really appreciate it.'), ('Colega', '___')],
     ['No problem. Anytime.', 'Yes, please.', 'Could you help me?'], 0,
     'Cuando te agradecen, respondés *No problem* o *Anytime*, “cuando quieras”.',
     'Te están agradeciendo a vos.', 'Agradecer'),
  TY('Escribí en inglés: “¿me podrías ayudar?”.', ['Could you help me', 'Can you help me', 'Could you help me, please', 'Can you help me, please', 'Could you please help me', 'Can you please help me'],
     '*Could you help me?* es la forma amable de pedir ayuda.',
     'Empezá con *Could you*.', 'Pedir ayuda'),
  MA('Uní cada frase con lo que hace.', [['Do you need any help?', 'Ofrece ayuda.'], ['Could you help me?', 'Pide ayuda.'], ['Thanks for your help.', 'Agradece.']],
     'Con *Do you need* ofrecés, con *Could you help me* pedís y con *Thanks* agradecés.',
     'Empezá por la que agradece.', 'Pedir y ofrecer ayuda'),
  OR('Ordená las palabras: “¿tenés un minuto?”.', ['Do', 'you', 'have', 'a', 'minute?'],
     '*Do you have a minute?*: la pregunta se arma con *Do*.',
     'Empieza con *Do you*.', 'Pedir ayuda'),
  ])

L8 = L('ew1-08', 'La oficina y las herramientas',
  'Nombrás los lugares y los objetos de una oficina, las herramientas de la computadora, y contás un problema técnico simple.',
  ['Lugares de la oficina', 'Objetos del escritorio', 'La computadora', 'Contar un problema'],
  [
  C('Lugares de la oficina',
    'Algunos lugares que vas a nombrar seguido:\n\n'
    '- *meeting room*: sala de reuniones;\n'
    '- *reception*: recepción;\n'
    '- *kitchen*: la cocina, donde está el café;\n'
    '- *restroom* o *bathroom*: el baño;\n'
    '- *elevator*: ascensor.\n\n'
    'Para preguntar dónde está algo: *Where is the meeting room?* La respuesta: *It\'s on the second floor* (“está en el segundo piso”).'),
  LI('Escuchá y elegí adónde tenés que ir.', "The meeting is in the meeting room on the third floor.", ['Sala de reuniones, tercer piso', 'Recepción, tercer piso', 'Sala de reuniones, primer piso'], 0,
     '*Meeting room* es sala de reuniones y *third floor* es tercer piso.',
     '*Third* es tercero.', 'Lugares de la oficina'),
  CH('Preguntás dónde está la sala de reuniones. ¿Qué decís?', ['Where is the meeting room?', 'What is the meeting room?', 'Who is the meeting room?', 'When is the meeting room?'], 0,
     'Dónde se dice *where*, así que la pregunta es *Where is the meeting room?*, “¿dónde está la sala de reuniones?”.',
     'Dónde se dice *where*.', 'Lugares de la oficina'),

  C('Objetos del escritorio',
    'En tu escritorio, tu *desk*, hay cosas como:\n\n'
    '- *chair*: silla;\n'
    '- *printer*: impresora;\n'
    '- *stapler*: abrochadora;\n'
    '- *folder*: carpeta;\n'
    '- *notebook*: cuaderno.\n\n'
    'Para pedir algo prestado: *Can I borrow your stapler?* (“¿me prestás tu abrochadora?”).'),
  MA('Uní cada objeto con su traducción.', [['printer', 'impresora'], ['stapler', 'abrochadora'], ['folder', 'carpeta'], ['desk', 'escritorio']],
     '*Print* es imprimir, así que *printer* es impresora; *staple* es el gancho de la abrochadora.',
     'Empezá por *printer*.', 'Objetos del escritorio'),
  FI('Completá para pedir prestada una birome.', ['borrow'], ['lend', 'give'],
     '*Can I borrow your pen?* es “¿me prestás tu birome?”: pedir prestado es *borrow*. *Lend* es prestarle algo a otro.',
     'Es el verbo de pedir prestado.', 'Objetos del escritorio', text='Can I ___ your pen?'),

  C('La computadora',
    'Las palabras de la computadora en inglés muchas veces son las mismas que usamos acá:\n\n'
    '- *laptop*: la computadora portátil, que acá solemos llamar *notebook*;\n'
    '- *password*: contraseña;\n'
    '- *to log in*: entrar a una cuenta;\n'
    '- *file*: archivo;\n'
    '- *to save*: guardar;\n'
    '- *to attach*: adjuntar.\n\n'
    '> **Ojo:** la computadora portátil en inglés es *laptop*, no *notebook*: *notebook* es un cuaderno.'),
  CH('¿Cómo se dice en inglés la computadora portátil?', ['laptop', 'notebook', 'desktop', 'tablet'], 0,
     'En inglés es *laptop*. *Notebook* es un cuaderno, aunque acá le digamos así a la portátil.',
     'Acá le decimos de otra forma, pero en inglés es otra palabra.', 'La computadora'),
  OR('Ordená las palabras: “adjunté el archivo”.', ['I', 'attached', 'the', 'file.'],
     '*I attached the file*: *attach* es adjuntar y *file* es archivo.',
     'Empieza con *I*.', 'La computadora'),

  C('Contar un problema',
    'Para contar un problema técnico:\n\n'
    '- *My computer isn\'t working*: “mi computadora no anda”;\n'
    '- *I can\'t log in*: “no puedo entrar”;\n'
    '- *The printer is out of paper*: “a la impresora se le acabó el papel”;\n'
    '- *I forgot my password*: “me olvidé la contraseña”.\n\n'
    'El área de sistemas suele preguntar: *Have you tried restarting it?* (“¿probaste reiniciarla?”).'),
  DI('Completá el diálogo: llamás a sistemas.',
     [('Sistemas', 'IT support, how can I help you?'), ('Vos', '___')],
     ["Hi, I can't log in. I forgot my password.", 'Hi, I work in IT.', "Hi, it's on the second floor."], 0,
     'Le contás el problema: *I can\'t log in* y *I forgot my password*.',
     'Tenés que contar qué te pasa.', 'Contar un problema'),
  TY('Escribí en inglés: “mi computadora no anda”.',
     ["My computer isn't working", 'My computer is not working', "My computer doesn't work", 'My computer does not work', "My laptop isn't working", "My laptop doesn't work"],
     '*My computer isn\'t working*: *work* también se usa para decir que algo anda o no anda.',
     'Usá el verbo *work*.', 'Contar un problema'),
  ],
  [
  LI('Escuchá y elegí qué problema tiene.', 'The printer is out of paper.', ['A la impresora se le acabó el papel.', 'La impresora está rota.', 'No encuentra la impresora.'], 0,
     '*Out of paper* es sin papel: hay que cargar más.',
     '*Paper* es papel.', 'Contar un problema'),
  CH('¿Qué significa *password*?', ['Contraseña', 'Pasaporte', 'Archivo', 'Usuario'], 0,
     '*Password* es la contraseña: *pass* es pasar y *word* es palabra.',
     'Es lo que escribís para entrar a una cuenta.', 'La computadora'),
  FI('Completá: “me olvidé la contraseña”.', ['forgot'], ['forget', 'lost'],
     'En pasado, olvidar es *forgot*: *I forgot my password*.',
     'Es el pasado de *forget*.', 'Contar un problema', text='I ___ my password.'),
  TF('En inglés, la computadora portátil se llama *notebook*.', False,
     'Se llama *laptop*. *Notebook* es un cuaderno.',
     'Acordate del ojo de la tarjeta.', 'La computadora'),
  DI('Completá el diálogo: un visitante busca el baño.',
     [('Visitante', 'Excuse me, where is the restroom?'), ('Vos', '___')],
     ["It's next to the kitchen.", "It's at three o'clock.", "Yes, it's a restroom."], 0,
     '*Where* pregunta dónde: se responde con un lugar, como *next to the kitchen*, al lado de la cocina.',
     'Te preguntan dónde.', 'Lugares de la oficina'),
  TY('Escribí en inglés: “¿me prestás tu abrochadora?”.', ['Can I borrow your stapler', 'Could I borrow your stapler', 'Can I borrow your stapler, please', 'Could I borrow your stapler, please'],
     '*Can I borrow your stapler?*: *borrow* es pedir prestado.',
     'Pedir prestado es *borrow*.', 'Objetos del escritorio'),
  MA('Uní cada verbo de la computadora con su traducción.', [['save', 'guardar'], ['attach', 'adjuntar'], ['log in', 'entrar a una cuenta']],
     '*Save* es guardar, *attach* es adjuntar y *log in* es entrar a una cuenta.',
     'Empezá por *save*.', 'La computadora'),
  CL('Clasificá cada palabra: ¿es un lugar o un objeto?', ['Lugar', 'Objeto'],
     [('kitchen', 0), ('stapler', 1), ('reception', 0), ('folder', 1), ('meeting room', 0)],
     'Los lugares son adonde vas; los objetos, lo que usás en el escritorio.',
     '¿Podés ir ahí o lo tenés en la mano?', 'La oficina'),
  ])

L9 = L('ew1-09', 'Agendar y cambiar reuniones',
  'Proponés un día y una hora para una reunión, aceptás o proponés otro horario, y avisás si tenés que cambiarla o cancelarla.',
  ['Proponer una reunión', 'Aceptar o proponer otro horario', 'Cambiar y cancelar', 'Confirmar'],
  [
  C('Proponer una reunión',
    'Para proponer una reunión:\n\n'
    '- *Can we meet on Tuesday?*: “¿nos podemos reunir el martes?”;\n'
    '- *Are you free on Thursday afternoon?*: “¿estás libre el jueves a la tarde?”;\n'
    '- *How about Monday at ten?*: “¿qué tal el lunes a las diez?”.\n\n'
    '*Free* acá quiere decir libre, sin compromisos, no gratis.'),
  CH('Tu jefe te pregunta *Are you free on Friday?* ¿Qué quiere saber?', ['Si estás libre el viernes.', 'Si el viernes es gratis.', 'Si trabajás el viernes.', 'Si te vas el viernes.'], 0,
     'En este caso, *free* es libre, sin compromisos.',
     '*Free* tiene dos significados: acá no es gratis.', 'Proponer una reunión'),
  LI('Escuchá y elegí qué propone.', 'How about Wednesday at eleven?', ['El miércoles a las once', 'El martes a las once', 'El miércoles a las siete'], 0,
     '*How about* propone: el miércoles, *Wednesday*, a las once, *eleven*.',
     'Prestá atención al día y a la hora.', 'Proponer una reunión'),

  C('Aceptar o proponer otro horario',
    'Si el horario te sirve: *That works for me* (“me sirve”) o *Sounds good* (“me parece bien”).\n\n'
    'Si no: *Sorry, I can\'t on Monday* (“perdón, el lunes no puedo”). Y enseguida proponés otro: *Would Tuesday work for you?* (“¿te sirve el martes?”).\n\n'
    'Es mejor decir que no y proponer otro horario que solo decir que no.'),
  DI('Completá el diálogo: te proponen reunirse el lunes, pero no podés.',
     [('Colega', 'Can we meet on Monday at nine?'), ('Vos', '___')],
     ["Sorry, I can't on Monday. Would Tuesday work for you?", 'Yes, I am Monday.', 'Sounds good. See you on Monday.'], 0,
     'Decís que no podés y proponés otro día con *Would Tuesday work for you?*, “¿te sirve el martes?”.',
     'No podés: rechazá y proponé otro día.', 'Aceptar o proponer otro horario'),
  MA('Uní cada respuesta a una propuesta con su traducción.', [['That works for me.', 'Me sirve.'], ['Sounds good.', 'Me parece bien.'], ["I can't on Monday.", 'El lunes no puedo.']],
     '*That works for me* y *Sounds good* aceptan; *I can\'t* dice que no podés.',
     'Empezá por la que dice que no.', 'Aceptar o proponer otro horario'),

  C('Cambiar y cancelar',
    'Para mover una reunión a otro horario se dice *reschedule*: *Can we reschedule our meeting?* (“¿podemos pasar la reunión para otro día?”). También *move*: *Can we move it to Friday?*\n\n'
    'Para cancelarla: *I\'m sorry, I have to cancel our meeting* (“perdón, tengo que cancelar la reunión”). Siempre que puedas, avisá con tiempo y pedí disculpas.'),
  FI('Completá: “¿podemos pasarla al viernes?”.', ['move'], ['go', 'change'],
     'Para pasar una reunión a otro día se usa *move* con *to*: *move it to Friday* es “pasarla al viernes”.',
     'Es el verbo de mover.', 'Cambiar y cancelar', text='Can we ___ it to Friday?'),
  CH('Un cliente te escribe *Can we reschedule our meeting?* ¿Qué quiere?', ['Pasar la reunión a otro horario.', 'Cancelar la reunión para siempre.', 'Confirmar la reunión.', 'Sumar a otra persona a la reunión.'], 0,
     '*Reschedule* es volver a agendar: cambiar el horario, no cancelar.',
     '*Schedule* es agenda u horario.', 'Cambiar y cancelar'),

  C('Confirmar',
    'Antes de una reunión conviene confirmar: *Just to confirm, we\'re meeting on Thursday at three* (“para confirmar, nos reunimos el jueves a las tres”).\n\n'
    'La otra persona responde *Yes, see you then* (“sí, nos vemos”) o *Perfect, see you on Thursday*.\n\n'
    'Si la reunión es por videollamada, podés agregar: *I\'ll send you the link* (“te mando el enlace”).'),
  TY('Escribí en inglés: “nos vemos el jueves”.', ['See you on Thursday', 'See you Thursday'],
     '*See you on Thursday*: con los días va *on*.',
     'Empieza con *See you*.', 'Confirmar'),
  OR('Ordená las palabras: “te mando el enlace”.', ["I'll", 'send', 'you', 'the', 'link.'],
     '*I\'ll send you the link*: *I\'ll* anuncia algo que vas a hacer.',
     'Empieza con *I\'ll*.', 'Confirmar'),
  ],
  [
  LI('Escuchá y elegí qué te dicen.', 'That works for me.', ['Me sirve.', 'No puedo.', 'Estoy trabajando.'], 0,
     '*That works for me* es “me sirve”: acepta el horario.',
     'Es una forma de aceptar.', 'Aceptar o proponer otro horario'),
  CH('Querés proponer reunirse el lunes a las diez. ¿Qué decís?', ['How about Monday at ten?', 'How is Monday at ten?', 'What Monday ten?', 'Monday is ten.'], 0,
     'Para proponer se usa *How about*: *How about Monday at ten?* es “¿qué tal el lunes a las diez?”.',
     'Empieza con *How about*.', 'Proponer una reunión'),
  FI('Completá: “perdón, tengo que cancelar la reunión”.', ['cancel'], ['cancelled', 'canceling'],
     'Después de *have to* va el verbo en forma base: *I have to cancel*.',
     'Después de *to*, el verbo sin cambios.', 'Cambiar y cancelar', text="I'm sorry, I have to ___ our meeting."),
  TF('*Reschedule* quiere decir cancelar una reunión para siempre.', False,
     '*Reschedule* es pasar la reunión a otro horario. Cancelar es *cancel*.',
     '*Schedule* es agenda: *re* es volver a.', 'Cambiar y cancelar'),
  DI('Completá el diálogo: confirmás una reunión.',
     [('Vos', "Just to confirm, we're meeting on Thursday at three."), ('Cliente', '___')],
     ['Yes, see you then.', 'No, I work in Sales.', 'Nice to meet you.'], 0,
     'A una confirmación se responde *Yes, see you then*, “sí, nos vemos”.',
     'Te están confirmando la reunión.', 'Confirmar'),
  TY('Escribí en inglés: “¿estás libre el martes?”.', ['Are you free on Tuesday', 'Are you free Tuesday'],
     '*Are you free on Tuesday?*: *free* es libre y con los días va *on*.',
     'Libre es *free*.', 'Proponer una reunión'),
  MA('Uní cada verbo con su traducción.', [['reschedule', 'pasar a otro horario'], ['cancel', 'cancelar'], ['confirm', 'confirmar']],
     '*Reschedule* cambia el horario, *cancel* suspende y *confirm* asegura que sigue en pie.',
     'Empezá por *cancel*.', 'Cambiar y cancelar'),
  OR('Ordená las palabras: “¿te sirve el martes?”.', ['Would', 'Tuesday', 'work', 'for', 'you?'],
     '*Would Tuesday work for you?*: *work for you* es “te sirve”.',
     'Empieza con *Would*.', 'Aceptar o proponer otro horario', order_ok=True),
  ])

LESSONS = [L7, L8, L9]
