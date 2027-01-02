"""Inglés para el trabajo, Principiante. Unidad 1: Tu lugar en el trabajo.

Las frases en inglés van en cursiva en tarjetas, consignas, explicaciones y pistas (la app las lee con voz en inglés).
En opciones, pares, renglones y textos para completar van sin formato.
Las traducciones van entre comillas “así”.
"""
from autor import *

UNIT = 'Tu lugar en el trabajo'

L1 = L('ew1-01', 'Presentarte en el trabajo',
  'Decís tu nombre, tu puesto y a qué te dedicás, presentás a un colega y respondés cuando te presentan a alguien.',
  ['Tu nombre y tu puesto', 'A qué te dedicás', 'Presentar a un colega', 'Mucho gusto'],
  [
  C('Tu nombre y tu puesto',
    'Para presentarte alcanza con dos frases: *Hi, I\'m Laura. I\'m the new designer.* (“hola, soy Laura, soy la nueva diseñadora”).\n\n'
    'Cuando decís tu puesto, en inglés va *a* o *an* antes: *I\'m an accountant* (“soy contador”), *I\'m a developer* (“soy desarrollador”). Se usa *an* cuando la palabra empieza con sonido de vocal.\n\n'
    '> **Ojo:** en castellano decimos “soy contador”, sin artículo. En inglés, *I\'m accountant* está mal: falta el *an*.'),
  CH('¿Cuál de estas frases está bien para decir tu puesto?', ["I'm an accountant.", "I'm accountant.", 'I am accountant.', 'Me is an accountant.'], 0,
     'Con los puestos va *a* o *an*: *I\'m an accountant*. Lleva *an* porque *accountant* empieza con sonido de vocal.',
     'Falta una palabra chiquita antes del puesto.', 'Tu puesto'),
  LI('Escuchá y elegí qué puesto tiene.', "Hi, I'm Tom. I'm a developer.", ['Desarrollador', 'Diseñador', 'Contador'], 0,
     'Dice *I\'m a developer*: “soy desarrollador”.',
     'Prestá atención a la última palabra.', 'Tu puesto'),

  C('A qué te dedicás',
    'La pregunta *What do you do?* quiere decir “¿a qué te dedicás?”, no “¿qué estás haciendo?”. Se responde con tu trabajo:\n\n'
    '- *I work as a sales assistant*: *as* y el puesto.\n'
    '- *I work in marketing*: *in* y el área.\n'
    '- *I work at a bank*: *at* y el lugar o la empresa.\n\n'
    'También podés decir simplemente *I\'m a nurse* (“soy enfermera”).'),
  FI('Completá para decir que trabajás en el área de ventas.', ['in'], ['as', 'at'],
     'Con el área se usa *in*: *I work in sales*. *As* va con el puesto y *at* con el lugar.',
     'Ventas es un área de la empresa.', 'A qué te dedicás', text='I work ___ sales.'),
  DI('Completá el diálogo: un colega nuevo te hace una pregunta.',
     [('Colega', 'What do you do?'), ('Vos', '___')],
     ['I work in finance.', "I'm fine, thanks.", 'I do it.'], 0,
     '*What do you do?* pregunta a qué te dedicás: *I work in finance*, “trabajo en finanzas”. *I\'m fine* responde a cómo estás.',
     'Te preguntan por tu trabajo.', 'A qué te dedicás'),

  C('Presentar a un colega',
    'Para presentar a alguien se usa *This is*: *This is Martín. He\'s our new project manager.* (“él es Martín, es nuestro nuevo jefe de proyecto”).\n\n'
    'Aunque en castellano digamos “él es”, en inglés para presentar no se dice *He is Martín*: se dice *This is Martín*.\n\n'
    'Si presentás a dos personas, nombrás a cada una: *Ana, this is Martín. Martín, this is Ana, from HR.*'),
  OR('Ordená las palabras para presentar a la nueva diseñadora.', ['This', 'is', 'our', 'new', 'designer.'],
     'Para presentar se empieza con *This is*: *This is our new designer*, “ella es nuestra nueva diseñadora”.',
     'Empezá con la palabra que se usa para presentar.', 'Presentar a un colega'),
  CH('Querés presentarle tu jefa a un cliente. ¿Qué decís?', ['This is Carla, my manager.', 'He is Carla, my manager.', 'Is Carla my manager.', 'Carla is me manager.'], 0,
     'Para presentar se usa *This is*, y “mi” se dice *my*: *This is Carla, my manager*.',
     'Se presenta con dos palabras que empiezan con T e I.', 'Presentar a un colega'),

  C('Mucho gusto',
    'Cuando te presentan a alguien, se dice *Nice to meet you* (“mucho gusto”), y la otra persona responde *Nice to meet you too* (“igualmente”). Más formal es *Pleased to meet you*.\n\n'
    'La próxima vez que veas a esa persona ya no es *meet*, que es conocer: se dice *Nice to see you* (“qué bueno verte”).'),
  TY('Te presentan a alguien y te dice *Nice to meet you*. Escribí en inglés la respuesta: “igualmente”.',
     ['Nice to meet you too', 'Nice to meet you, too', 'You too', 'Pleased to meet you too'],
     'Se responde *Nice to meet you too*: *too* es “también”. También alcanza con *You too*.',
     'Repetí la frase y agregá la palabra que significa “también”.', 'Mucho gusto'),
  MA('Uní cada frase con su traducción.',
     [['Nice to meet you', 'Mucho gusto'], ['Nice to see you', 'Qué bueno verte'], ['What do you do?', '¿A qué te dedicás?']],
     '*Meet* es conocer a alguien por primera vez y *see* es ver a alguien que ya conocés. *What do you do?* pregunta por tu trabajo.',
     'Fijate cuál usa *meet* y cuál *see*.', 'Mucho gusto'),
  ],
  [
  LI('Escuchá y elegí qué significa.', 'What do you do?', ['¿A qué te dedicás?', '¿Qué estás haciendo?', '¿Cómo estás?'], 0,
     '*What do you do?* pregunta por tu trabajo: “¿a qué te dedicás?”.',
     'Es la pregunta de siempre cuando conocés a alguien.', 'A qué te dedicás'),
  CH('¿Cuál es la forma correcta de decir que sos ingeniera?', ["I'm an engineer.", "I'm engineer.", "I'm a engineer.", 'I engineer.'], 0,
     '*Engineer* empieza con sonido de vocal, así que lleva *an*: *I\'m an engineer*.',
     '¿Empieza con sonido de vocal?', 'Tu puesto'),
  FI('Completá para decir que trabajás en un banco.', ['at'], ['as', 'of'],
     'Con el lugar de trabajo se usa *at*: *I work at a bank*. *As* va con el puesto.',
     'Un banco es un lugar.', 'A qué te dedicás', text='I work ___ a bank.'),
  TF('*Nice to meet you* se dice la primera vez que conocés a alguien.', True,
     '*Meet* es conocer: *Nice to meet you* es “mucho gusto”. Después, cuando lo volvés a ver, es *Nice to see you*.',
     '*Meet* quiere decir conocer.', 'Mucho gusto'),
  DI('Completá el diálogo: tu jefe te presenta a un cliente nuevo.',
     [('Jefe', 'This is our new client.'), ('Vos', '___'), ('Cliente', 'Nice to meet you too.')],
     ['Nice to meet you.', 'See you later.', "I'm fine."], 0,
     'Cuando te presentan a alguien, decís *Nice to meet you*, y el otro responde *Nice to meet you too*.',
     'Es la primera vez que lo ves.', 'Mucho gusto'),
  TY('Escribí en inglés: “trabajo en marketing”.', ['I work in marketing'],
     'Con el área se usa *in*: *I work in marketing*.',
     'Marketing es un área: usá *in*.', 'A qué te dedicás'),
  OR('Ordená las palabras para preguntar a qué se dedica.', ['What', 'do', 'you', 'do?'],
     '*What do you do?*: el primer *do* arma la pregunta y el segundo es el verbo “hacer”.',
     'Empieza con la palabra que significa “qué”.', 'A qué te dedicás'),
  CL('Clasificá cada final: ¿va con *I work as* o con *I work in*?', ['I work as', 'I work in'],
     [('a teacher', 0), ('marketing', 1), ('an accountant', 0), ('human resources', 1), ('a designer', 0)],
     '*As* va con un puesto, como *a teacher*. *In* va con un área, como *marketing*.',
     '¿Es una persona o un área?', 'A qué te dedicás'),
  ])

L2 = L('ew1-02', 'Puestos y áreas de una empresa',
  'Nombrás los puestos y las áreas más comunes de una empresa, decís quién hace qué y hablás de tu jefe y tu equipo.',
  ['Puestos comunes', 'Áreas de una empresa', 'Quién hace qué', 'Tu jefe y tu equipo'],
  [
  C('Puestos comunes',
    'Algunos puestos que vas a escuchar mucho:\n\n'
    '- *manager*: gerente o jefe;\n'
    '- *assistant*: asistente;\n'
    '- *accountant*: contador;\n'
    '- *developer*: desarrollador;\n'
    '- *salesperson*: vendedor;\n'
    '- *receptionist*: recepcionista;\n'
    '- *intern*: pasante.\n\n'
    'En inglés casi todos los puestos sirven igual para hombres y mujeres: *She\'s a manager*, *He\'s a manager*.'),
  MA('Uní cada puesto con su traducción.', [['accountant', 'contador'], ['intern', 'pasante'], ['salesperson', 'vendedor'], ['manager', 'gerente']],
     '*Accountant* viene de *account*, “cuenta”. *Intern* es quien hace una pasantía.',
     'Empezá por *manager*.', 'Puestos comunes'),
  LI('Escuchá y elegí qué puesto tiene ella.', "She's an intern.", ['Pasante', 'Gerente', 'Contadora'], 0,
     'Dice *She\'s an intern*: “es pasante”.',
     'Es un puesto de alguien que está aprendiendo.', 'Puestos comunes'),

  C('Áreas de una empresa',
    'Las áreas, o departamentos, tienen nombres que se repiten en casi todas las empresas:\n\n'
    '- *Human Resources*, o *HR*: recursos humanos;\n'
    '- *Finance* o *Accounting*: finanzas o contabilidad;\n'
    '- *Sales*: ventas;\n'
    '- *IT*: sistemas;\n'
    '- *Customer Service*: atención al cliente.\n\n'
    'Para decir dónde trabajás: *I work in IT*, *She\'s in Sales*.'),
  CH('Tenés un problema con tu recibo de sueldo. ¿A qué área vas?', ['Human Resources', 'Marketing', 'IT', 'Sales'], 0,
     'Los sueldos y los temas del personal los ve *Human Resources*, recursos humanos.',
     'Es el área que se ocupa de las personas.', 'Áreas de una empresa'),
  CL('Clasificá cada tarea según el área que la hace.', ['IT', 'Sales', 'Human Resources'],
     [('fix a computer', 0), ('find new clients', 1), ('hire new staff', 2), ('set up email accounts', 0), ('close a deal', 1)],
     '*IT* arregla computadoras y configura el correo; *Sales* consigue clientes y cierra ventas; *Human Resources* contrata personal.',
     '¿Es de computadoras, de clientes o de personal?', 'Áreas de una empresa'),

  C('Quién hace qué',
    'Para contar qué hace alguien se usa el presente simple, y con *he* o *she* el verbo lleva **s** al final: *She manages the team* (“ella maneja el equipo”), *He works in Sales*.\n\n'
    'La pregunta es *What does she do?* (“¿a qué se dedica ella?”), con *does*.\n\n'
    'Y para decir quién está a cargo: *She\'s in charge of marketing* (“está a cargo de marketing”).'),
  FI('Completá: “ella maneja el equipo de ventas”.', ['manages'], ['manage', 'managing'],
     'Con *she*, el verbo del presente simple lleva *s*: *She manages the sales team*.',
     'Con *she* el verbo termina en s.', 'Quién hace qué', text='She ___ the sales team.'),
  DI('Completá el diálogo: un cliente pregunta quién se ocupa del marketing.',
     [('Cliente', 'Who is in charge of marketing?'), ('Vos', '___')],
     ['My manager. She leads the marketing team.', 'Yes, I am in marketing.', 'It is on Monday.'], 0,
     '*Who is in charge of...?* pregunta quién está a cargo, y se responde con una persona.',
     'La pregunta empieza con *Who*: quién.', 'Quién hace qué'),

  C('Tu jefe y tu equipo',
    '*Boss* es “jefe” en un tono informal; en un ambiente más formal se dice *manager* o *supervisor*. Tus compañeros son *colleagues* o *coworkers*, y el grupo con el que trabajás es tu *team*.\n\n'
    'Para decir de quién dependés: *I report to the sales manager* (“dependo del gerente de ventas”).'),
  TY('Escribí en inglés: “mi jefe es muy amable”.',
     ['My boss is very kind', 'My boss is very nice', 'My manager is very kind', 'My manager is very nice', 'My boss is very friendly', 'My manager is very friendly'],
     '*My boss is very nice*: *boss* es jefe y *nice* o *kind* es amable.',
     '“Jefe” es *boss* o *manager*.', 'Tu jefe y tu equipo'),
  CH('¿Qué quiere decir *I report to the sales manager*?', ['Dependo del gerente de ventas.', 'Le mando un informe al gerente de ventas.', 'Soy el gerente de ventas.', 'Llamo al gerente de ventas.'], 0,
     '*Report to* alguien es depender de esa persona: es tu jefe directo.',
     'Habla de quién es tu jefe.', 'Tu jefe y tu equipo'),
  ],
  [
  LI('Escuchá y elegí en qué área trabaja.', 'I work in customer service.', ['Atención al cliente', 'Recursos humanos', 'Sistemas'], 0,
     '*Customer service* es atención al cliente.',
     '*Customer* es cliente.', 'Áreas de una empresa'),
  CH('¿Cómo se dice “compañero de trabajo” en inglés?', ['coworker', 'customer', 'manager', 'owner'], 0,
     '*Coworker* es compañero de trabajo. *Customer* es cliente, *manager* es jefe y *owner* es dueño.',
     'Tiene adentro la palabra *work*.', 'Tu jefe y tu equipo'),
  MA('Uní cada área con su traducción.', [['Human Resources', 'Recursos humanos'], ['Customer Service', 'Atención al cliente'], ['Accounting', 'Contabilidad']],
     '*Human Resources* se abrevia *HR*. *Accounting* viene de *account*, cuenta.',
     'Empezá por la que habla de clientes.', 'Áreas de una empresa'),
  TF('Para decir que sos pasante, decís *I\'m an intern*.', True,
     '*Intern* es pasante, y lleva *an* porque empieza con sonido de vocal.',
     'Pasante se dice *intern*.', 'Puestos comunes'),
  FI('Completá la pregunta que significa “¿a qué se dedica él?”.', ['does'], ['do', 'is'],
     'Con *he* y *she*, la pregunta se arma con *does*: *What does he do?* es “¿a qué se dedica él?”.',
     'Con *he*, no es *do*.', 'Quién hace qué', text='What ___ he do?'),
  DI('Completá el diálogo: en tu primer día, un colega te hace una pregunta.',
     [('Colega', 'Who do you report to?'), ('Vos', '___')],
     ['I report to the IT manager.', 'I report every day.', 'Yes, I do.'], 0,
     '*Who do you report to?* pregunta quién es tu jefe: *I report to the IT manager*.',
     'Te preguntan de quién dependés.', 'Tu jefe y tu equipo'),
  TY('Escribí en inglés: “trabajo en recursos humanos”.', ['I work in human resources', 'I work in HR'],
     'Con el área va *in*: *I work in human resources*, o más corto, *I work in HR*.',
     'Usá *in* y el nombre del área.', 'Áreas de una empresa'),
  OR('Ordená las palabras: “ella está a cargo del equipo”.', ['She', 'is', 'in', 'charge', 'of', 'the', 'team.'],
     '*In charge of* es “a cargo de”: *She is in charge of the team*.',
     'Empieza con *She is*.', 'Quién hace qué'),
  ])

L3 = L('ew1-03', 'Tu rutina laboral',
  'Contás tu día de trabajo con el presente simple: a qué hora empezás y terminás, qué hacés y cada cuánto.',
  ['La rutina con el presente simple', 'Horarios y días', 'Cada cuánto', 'Preguntar por la rutina'],
  [
  C('La rutina con el presente simple',
    'Para contar lo que hacés todos los días se usa el **presente simple**: *I start work at nine* (“empiezo a trabajar a las nueve”), *I check my email* (“reviso mi correo”), *I have lunch at one* (“almuerzo a la una”), *I finish at six* (“termino a las seis”).\n\n'
    'Lo que estás haciendo justo ahora se dice de otra manera: *I\'m checking my email* (“estoy revisando mi correo”).'),
  CH('¿Cuál de estas frases cuenta una rutina?', ['I check my email every morning.', 'I am checking my email now.', 'I checked my email yesterday.', 'I will check my email.'], 0,
     '*Every morning*, “todas las mañanas”, marca algo que se repite: presente simple.',
     'Buscá la que dice cada cuánto.', 'La rutina'),
  LI('Escuchá y elegí a qué hora empieza a trabajar.', 'I start work at eight thirty.', ['A las 8:30', 'A las 8:13', 'A las 3:08'], 0,
     '*Eight thirty* es 8:30. *Thirty* es treinta; trece sería *thirteen*.',
     '*Thirty* y *thirteen* suenan parecido: escuchá el final.', 'La rutina'),

  C('Horarios y días',
    'Con la hora va *at*: *at nine*, *at five thirty*. Con los días va *on*: *on Mondays*, “los lunes”. Con las partes del día va *in*: *in the morning*, *in the afternoon*. La excepción es *at night*.\n\n'
    'Para un horario completo: *I work from nine to six* (“trabajo de nueve a seis”), *from Monday to Friday*.'),
  FI('Completá con la palabra que va: “trabajo los lunes”.', ['on'], ['in', 'at'],
     'Con los días de la semana se usa *on*: *I work on Mondays*.',
     'Es la que va con los días.', 'Horarios y días', text='I work ___ Mondays.'),
  MA('Uní cada expresión con la palabra que va antes.', [['nine o\'clock', 'at'], ['Monday', 'on'], ['the morning', 'in']],
     '*At* va con la hora, *on* con los días e *in* con las partes del día.',
     'Empezá por la hora.', 'Horarios y días'),

  C('Cada cuánto',
    'Para decir cada cuánto hacés algo:\n\n'
    '- *always*: siempre;\n'
    '- *usually*: generalmente;\n'
    '- *often*: seguido;\n'
    '- *sometimes*: a veces;\n'
    '- *never*: nunca.\n\n'
    'Van antes del verbo: *I usually have lunch at my desk*. Pero después de *am*, *is* o *are*: *She is always on time* (“ella siempre llega a horario”).'),
  OR('Ordená las palabras: “a veces trabajo desde casa”.', ['I', 'sometimes', 'work', 'from', 'home.'],
     '*Sometimes* va antes del verbo: *I sometimes work from home*.',
     'La palabra de frecuencia va antes de *work*.', 'Cada cuánto'),
  CH('¿Cuál de estas frases está bien ordenada?', ['She is always on time.', 'She always is on time.', 'Always she is on time.', 'She is on always time.'], 0,
     'Con *is*, la palabra de frecuencia va después: *She is always on time*.',
     'Con *is*, *always* va después.', 'Cada cuánto'),

  C('Preguntar por la rutina',
    'Para preguntar por la rutina de alguien se usa *do*: *What time do you start?* (“¿a qué hora empezás?”), *Do you work on weekends?* (“¿trabajás los fines de semana?”).\n\n'
    'A una pregunta con *do* se responde corto con *Yes, I do* o *No, I don\'t*. Y si te preguntan *How do you get to work?* (“¿cómo vas al trabajo?”), podés decir *By bus* (“en colectivo”) o *I walk* (“camino”).'),
  DI('Completá el diálogo: un colega quiere saber si trabajás los fines de semana.',
     [('Colega', 'Do you work on weekends?'), ('Vos', '___')],
     ["No, I don't.", "No, I'm not.", "No, I doesn't."], 0,
     'A una pregunta con *do* se responde con *do*: *No, I don\'t*.',
     'La pregunta usa *do*.', 'Preguntar por la rutina'),
  TY('Escribí en inglés la respuesta: “empiezo a las nueve”.', ['I start at nine', 'I start at 9', 'I start work at nine', 'I start work at 9'],
     '*I start at nine*: con la hora va *at*.',
     'Empezar es *start*, y con la hora va *at*.', 'Preguntar por la rutina'),
  ],
  [
  LI('Escuchá y elegí qué dice.', 'I usually finish at six.', ['Generalmente termino a las seis.', 'Nunca termino a las seis.', 'Hoy termino a las seis.'], 0,
     '*Usually* es “generalmente” y *finish* es terminar.',
     'Prestá atención a la palabra de frecuencia.', 'Cada cuánto'),
  FI('Completá: “nunca trabajo los domingos”.', ['never'], ['always', 'not'],
     '*Never* es nunca: *I never work on Sundays*.',
     'Es la palabra de frecuencia que significa nunca.', 'Cada cuánto', text='I ___ work on Sundays.'),
  CH('¿Qué significa *I usually have lunch at my desk*?', ['Generalmente almuerzo en mi escritorio.', 'Siempre almuerzo en mi casa.', 'Hoy almuerzo en la oficina.', 'Nunca almuerzo.'], 0,
     '*Usually* es generalmente, *have lunch* es almorzar y *desk* es escritorio.',
     '*Desk* es un mueble de la oficina.', 'La rutina'),
  TF('Para decir la hora se usa *at*, como en *at nine*.', True,
     'Con la hora va *at*. Con los días va *on* y con las partes del día, *in*.',
     'Pensá en *at five thirty*.', 'Horarios y días'),
  DI('Completá el diálogo: hablan de cómo llegan a la oficina.',
     [('Colega', 'How do you get to work?'), ('Vos', '___')],
     ['By bus. It takes forty minutes.', "At nine o'clock.", 'Yes, I do.'], 0,
     '*How do you get to work?* pregunta cómo llegás: *By bus*, en colectivo.',
     'La pregunta empieza con *How*: cómo.', 'Preguntar por la rutina'),
  TY('Escribí en inglés: “trabajo de lunes a viernes”.', ['I work from Monday to Friday', 'I work Monday to Friday', 'I work Monday through Friday'],
     '*I work from Monday to Friday*: *from* es “de” y *to* es “a”.',
     'De es *from* y a es *to*.', 'Horarios y días'),
  MA('Uní cada palabra de frecuencia con su traducción.', [['always', 'siempre'], ['usually', 'generalmente'], ['sometimes', 'a veces'], ['never', 'nunca']],
     'De más a menos: *always*, *usually*, *sometimes* y *never*.',
     'Empezá por *never*.', 'Cada cuánto'),
  OR('Ordená las palabras para preguntar a qué hora empieza.', ['What', 'time', 'do', 'you', 'start?'],
     '*What time do you start?*: *what time* es “a qué hora”.',
     'Empieza con *What time*.', 'Preguntar por la rutina'),
  ])

LESSONS = [L1, L2, L3]
