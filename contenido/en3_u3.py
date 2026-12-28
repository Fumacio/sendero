"""Inglés para viajar, Avanzado. Unidad 3: Salud y seguridad.

Las frases en inglés van en cursiva en tarjetas, consignas, explicaciones y pistas (la app las lee con voz en inglés).
En opciones, pares, renglones y textos para completar van sin formato.
Las traducciones van entre comillas “así”.
"""
from autor import *

UNIT = 'Salud y seguridad'

L7 = L('en3-07', 'En el médico',
  'Le contás al médico qué te pasa, desde cuándo y dónde te duele, y entendés lo que te indica.',
  ['Síntomas', 'Desde cuándo', 'El cuerpo', 'La receta'],
  [
  C('Síntomas',
    'Para decir qué te pasa:\n\n'
    '- *I have a fever* (“tengo fiebre”).\n'
    '- *I have a sore throat* (“me duele la garganta”).\n'
    '- *I have a cough* (“tengo tos”).\n'
    '- *I feel dizzy* (“estoy mareado”).\n'
    '- *My stomach hurts* (“me duele el estómago”), o también *I have a stomachache*.\n\n'
    'Para decir cuánto: *It hurts a lot* (“me duele mucho”) o *a little* (“un poco”).\n\n'
    '> **Ojo:** *I feel sick* en Estados Unidos suele ser “me siento mal”, y en el Reino Unido, sobre todo “tengo ganas de vomitar”.'),
  MA('Uní cada síntoma con su significado.',
     [['I have a fever.', 'Tengo fiebre.'], ['I have a sore throat.', 'Me duele la garganta.'], ['I have a cough.', 'Tengo tos.'], ['I feel dizzy.', 'Estoy mareado.']],
     'Son los síntomas más comunes. *Sore* es “dolorido”, y *dizzy*, “mareado”.',
     '*Cough* es “tos”.', 'Síntomas'),
  LI('Escuchá lo que le dice al médico y elegí qué le pasa.', 'I have a sore throat and a fever.',
     ['Le duele la garganta y tiene fiebre', 'Tiene tos y le duele la cabeza', 'Le duele el estómago'], 0,
     '*Sore throat* es dolor de garganta, y *fever*, fiebre.',
     '*Throat* es “garganta”.', 'Síntomas'),

  C('Desde cuándo',
    'El médico te va a preguntar *How long have you had this?* (“¿desde cuándo tenés esto?”) o *When did it start?* (“¿cuándo empezó?”).\n\n'
    'Para responder:\n\n'
    '- *Since yesterday* (“desde ayer”), *since Monday* (“desde el lunes”).\n'
    '- *For three days* (“desde hace tres días”).\n'
    '- *It started this morning* (“empezó esta mañana”).\n\n'
    '> **Idea clave:** *since* va con el momento en que empezó, y *for*, con cuánto tiempo pasó.'),
  FI('Completá: tengo tos desde hace tres días.', ['for'], ['since', 'ago'],
     'Con una cantidad de tiempo, como *three days*, se usa *for*. *Since* va con un momento, como *since Monday*.',
     '*Three days* es una cantidad de tiempo.', 'Desde cuándo',
     text='I have had a cough ___ three days.'),
  DI('Completá el diálogo en el consultorio.',
     [('Médica', 'How long have you had the fever?'), ('Vos', '___'), ('Médica', 'Two days. OK, let me check your temperature.')],
     ['Since Monday. About two days.', 'It hurts a lot.', "I'm allergic to nuts."], 0,
     'La médica preguntó desde cuándo tenés fiebre y repite *Two days*: le dijiste desde cuándo.',
     '*How long* pregunta por el tiempo.', 'Desde cuándo'),

  C('El cuerpo',
    'Las partes que más vas a nombrar: *head* (cabeza), *throat* (garganta), *chest* (pecho), *stomach* (estómago), *back* (espalda), *arm* (brazo), *leg* (pierna), *ankle* (tobillo), *ear* (oído) y *tooth* (diente), que en plural es *teeth*.\n\n'
    'Para decir dónde duele: *My back hurts* (“me duele la espalda”) o *I have a pain in my chest* (“tengo un dolor en el pecho”).\n\n'
    'Si te lastimaste: *I hurt my ankle* (“me lastimé el tobillo”) o *I twisted my ankle* (“me torcí el tobillo”).\n\n'
    '> **Ojo:** un dolor fuerte en el pecho puede ser una emergencia. Llamá al 911 en Estados Unidos o al 999 en el Reino Unido.'),
  CL('Clasificá cada palabra: ¿es una parte del cuerpo o un síntoma?', ['Parte del cuerpo', 'Síntoma'],
     [('Throat', 0), ('Ankle', 0), ('Chest', 0), ('Fever', 1), ('Cough', 1), ('Sore throat', 1)],
     '*Throat*, *ankle* y *chest* son partes del cuerpo. *Fever*, *cough* y *sore throat* son síntomas: *throat* es la garganta, pero *sore throat* es el dolor de garganta.',
     '*Sore* cambia todo.', 'El cuerpo'),
  TY('Escribí en inglés “me duele la espalda”.', ['My back hurts.', 'I have a backache.', 'I have back pain.', 'I have a pain in my back.'],
     'Se dice *My back hurts*: primero lo que duele y después *hurts*. También *I have a backache*.',
     'Espalda es *back*.', 'El cuerpo'),

  C('La receta',
    "Al final de la consulta te pueden decir *I'll give you a prescription* (“le voy a dar una receta”). Con la receta comprás el remedio en la farmacia: *pharmacy* o, en Estados Unidos, *drugstore*.\n\n"
    '- *Take one tablet twice a day* (“tome una pastilla dos veces por día”).\n'
    '- *Do I need to come back?* (“¿tengo que volver?”).\n'
    '- *Can I have a medical certificate?* (“¿me da un certificado médico?”).\n\n'
    '> **Idea clave:** guardá la receta, el certificado y todos los comprobantes de pago. El seguro de viaje los pide para devolverte la plata.'),
  CH('El médico dice *Take one tablet twice a day*. ¿Qué tenés que hacer?',
     ['Tomar una pastilla dos veces por día', 'Tomar dos pastillas juntas una vez por día', 'Tomar una pastilla cada dos días', 'Tomar una pastilla por día durante dos días'], 0,
     '*One tablet* es una pastilla, y *twice a day*, dos veces por día.',
     '*Twice* es “dos veces”.', 'La receta'),
  TF('Para el seguro de viaje conviene pedir un certificado médico y guardar los comprobantes.', True,
     'El seguro de viaje casi siempre pide el certificado y los comprobantes para devolverte lo que pagaste.',
     'Pensá en qué te va a pedir el seguro.', 'La receta'),
  ],
  [
  TY('Escribí en inglés “tengo fiebre”.', ['I have a fever.', "I've got a fever.", 'I have got a fever.'],
     'Se dice *I have a fever*. En el Reino Unido también se oye *I have a temperature*.',
     'Fiebre es *fever*.', 'Síntomas'),
  CH('En el Reino Unido, ¿qué suele querer decir *I feel sick*?', ['Que tenés ganas de vomitar', 'Que tenés fiebre', 'Que te duele la cabeza', 'Que estás cansado'], 0,
     'En el Reino Unido, *I feel sick* suele ser “tengo ganas de vomitar”. En Estados Unidos, más bien “me siento mal”.',
     'Cambia según el país.', 'Síntomas'),
  LI('Escuchá y elegí cuándo empezó el dolor.', 'The pain started two days ago.',
     ['Hace dos días', 'Hace dos horas', 'Dentro de dos días'], 0,
     '*Two days ago* es “hace dos días”.',
     '*Ago* es “hace”.', 'Desde cuándo'),
  CH('Te preguntan *How long have you had this?*. ¿Qué respuesta está bien?', ['Since Monday.', 'Since three days.', 'For Monday.', 'Ago three days.'], 0,
     '*Since* va con el momento en que empezó, como *Monday*. Con una cantidad de tiempo se usa *for*: *for three days*.',
     '*Monday* es un momento, no una cantidad de tiempo.', 'Desde cuándo'),
  MA('Uní cada parte del cuerpo con su nombre en castellano.',
     [['Head', 'Cabeza'], ['Stomach', 'Estómago'], ['Leg', 'Pierna'], ['Ear', 'Oído']],
     'Son partes del cuerpo que vas a nombrar en el médico.',
     '*Leg* es la pierna.', 'El cuerpo'),
  LI('Escuchá y elegí qué le pasó.', 'I twisted my ankle on the stairs.',
     ['Se torció el tobillo en la escalera', 'Se lastimó la mano en la puerta', 'Le duele la espalda desde ayer'], 0,
     '*I twisted my ankle* es “me torcí el tobillo”, y *on the stairs*, “en la escalera”.',
     '*Ankle* es “tobillo”.', 'El cuerpo'),
  DI('Completá el diálogo en el consultorio.',
     [('Médico', "I'll give you a prescription for some antibiotics."), ('Vos', '___'), ('Médico', 'Yes, there is a pharmacy next door.')],
     ['Thank you. Is there a pharmacy near here?', 'Thank you. Can I pay in cash?', 'Thank you. Is it gluten-free?'], 0,
     'El médico te contesta que hay una farmacia al lado, así que preguntaste dónde comprar el remedio.',
     '*Next door* es “al lado”.', 'La receta'),
  FI('Completá: tomá una pastilla dos veces por día.', ['twice'], ['two', 'second'],
     '*Twice a day* es “dos veces por día”. *Once* es una vez, y para tres se dice *three times*.',
     'Es la palabra para “dos veces”.', 'La receta',
     text='Take one tablet ___ a day.'),
  ])


L8 = L('en3-08', 'En la farmacia',
  'Comprás remedios de venta libre, entendés cada cuánto tomarlos y sus efectos, y le pedís consejo al farmacéutico.',
  ['Remedios de venta libre', 'Cada cuánto', 'Efectos', 'Preguntar al farmacéutico'],
  [
  C('Remedios de venta libre',
    'Muchos remedios se venden sin receta: *over the counter*. Para el resto necesitás *a prescription*.\n\n'
    '- *Can I buy this without a prescription?* (“¿lo puedo comprar sin receta?”).\n'
    '- *I need something for a headache* (“necesito algo para el dolor de cabeza”).\n\n'
    'Los analgésicos son *painkillers*, como el *ibuprofen* o el *paracetamol*, que en Estados Unidos se llama *acetaminophen*. Otros: *cough syrup* (jarabe para la tos), *allergy pills* (pastillas para la alergia) y *sunscreen* (protector solar).'),
  CH('¿Qué quiere decir *over the counter* en una farmacia?', ['Que se vende sin receta', 'Que necesita receta', 'Que está agotado', 'Que es muy caro'], 0,
     '*Over the counter* es “de venta libre”: lo pedís en el mostrador sin receta.',
     '*Counter* es el mostrador.', 'Venta libre'),
  LI('Escuchá lo que pide y elegí qué necesita.', 'I need something for a headache, please.',
     ['Algo para el dolor de cabeza', 'Algo para la tos', 'Algo para dormir'], 0,
     '*Headache* es dolor de cabeza: *head* es cabeza y *ache*, dolor.',
     '*Head* es “cabeza”.', 'Venta libre'),

  C('Cada cuánto',
    'En la caja o en el prospecto vas a leer cada cuánto tomarlo:\n\n'
    '- *Once a day* (una vez por día), *twice a day* (dos veces), *three times a day* (tres veces).\n'
    '- *Every 8 hours* (cada 8 horas).\n'
    '- *With food* (con comida) o *on an empty stomach* (en ayunas).\n'
    '- *Do not exceed 4 doses in 24 hours*: no tomar más de 4 dosis en 24 horas.\n\n'
    'Para preguntar: *How often should I take it?* (“¿cada cuánto lo tomo?”).'),
  MA('Uní cada indicación del remedio con su significado.',
     [['Once a day', 'Una vez por día'], ['Every 8 hours', 'Cada 8 horas'], ['With food', 'Con comida'], ['On an empty stomach', 'En ayunas']],
     '*Once* es una vez y *every*, cada. *On an empty stomach* es con el estómago vacío, o sea, en ayunas.',
     '*Empty* es “vacío”.', 'Cada cuánto'),
  TY('Escribí en inglés la pregunta “¿cada cuánto lo tomo?”.', ['How often should I take it?', 'How often do I take it?', 'How often should I take this?', 'How often do I take this?'],
     'Se pregunta *How often should I take it?*. *How often* es “cada cuánto”.',
     'Empezá con *How often*.', 'Cada cuánto'),

  C('Efectos',
    'Antes de tomar algo nuevo, preguntá por los efectos:\n\n'
    '- *Are there any side effects?* (“¿tiene efectos secundarios?”).\n'
    '- *It may cause drowsiness* (“puede dar sueño”). *Drowsy* es “somnoliento”.\n'
    "- *Don't drink alcohol with this medicine* (“no tomes alcohol con este remedio”).\n"
    "- *Don't drive after taking it* (“no manejes después de tomarlo”).\n\n"
    "> **Ojo:** si ya tomás otro remedio, decilo: *I'm already taking something for...* (“ya estoy tomando algo para...”)."),
  LI('Escuchá lo que dice el farmacéutico y elegí qué significa.', 'This medicine may cause drowsiness, so do not drive after taking it.',
     ['Puede dar sueño, así que no manejes después de tomarlo', 'Hay que tomarlo antes de manejar', 'No tiene efectos secundarios'], 0,
     '*May cause drowsiness* es “puede dar sueño”, y *do not drive*, “no manejes”.',
     '*Drowsiness* tiene que ver con el sueño.', 'Efectos'),
  FI('Completá: ¿tiene efectos secundarios?', ['effects'], ['affects', 'defects'],
     '*Side effects* son los efectos secundarios. *Affects* es un verbo, “afecta”, y *defects* son fallas.',
     'Se parece mucho a la palabra en castellano.', 'Efectos',
     text='Are there any side ___?'),

  C('Preguntar al farmacéutico',
    'El farmacéutico, *the pharmacist*, te puede aconsejar sin que vayas al médico:\n\n'
    '- *What do you recommend for a cold?* (“¿qué me recomienda para el resfrío?”).\n'
    '- *Is it safe for children?* (“¿es seguro para chicos?”).\n'
    '- *Is this the same as...?* (“¿esto es lo mismo que...?”): sirve para encontrar el equivalente de un remedio que tomás en Argentina.\n\n'
    'Llevá anotado el nombre de la droga y no solo la marca, porque las marcas cambian de un país a otro.\n\n'
    '> **Ojo:** si los síntomas son fuertes o no mejoran, andá al médico.'),
  DI('Completá el diálogo en la farmacia.',
     [('Farmacéutica', 'Hello. How can I help you?'), ('Vos', '___'), ('Farmacéutica', 'For a cold, I recommend this. Take it twice a day.')],
     ['What do you recommend for a cold?', 'Where is the ATM?', 'Can I have a refund?'], 0,
     'La farmacéutica te recomienda algo para el resfrío, así que le pediste una recomendación.',
     '*Cold* acá es “resfrío”.', 'Farmacéutico'),
  CH('Querés comprar afuera el mismo remedio que tomás en Argentina. ¿Qué llevás anotado?', ['El nombre de la droga', 'Solo el nombre de la marca', 'El precio que pagás acá'], 0,
     'Las marcas cambian de un país a otro. Con el nombre de la droga, el farmacéutico puede buscar un equivalente.',
     'Pensá en qué cambia entre países.', 'Farmacéutico'),
  ],
  [
  TY('Escribí en inglés la pregunta “¿lo puedo comprar sin receta?”.',
     ['Can I buy this without a prescription?', 'Can I buy it without a prescription?', 'Can I get this without a prescription?', 'Can I get it without a prescription?'],
     'Se pregunta *Can I buy this without a prescription?*. *Without* es “sin”.',
     'Receta es *prescription*.', 'Venta libre'),
  MA('Uní cada producto de la farmacia con su significado.',
     [['Painkillers', 'Analgésicos'], ['Cough syrup', 'Jarabe para la tos'], ['Allergy pills', 'Pastillas para la alergia'], ['Sunscreen', 'Protector solar']],
     'Son productos de venta libre que vas a encontrar en casi cualquier farmacia.',
     '*Pain* es “dolor”.', 'Venta libre'),
  LI('Escuchá la indicación y elegí qué te dicen.', 'Take two tablets every eight hours, with food.',
     ['Dos pastillas cada ocho horas, con comida', 'Ocho pastillas cada dos horas', 'Dos pastillas en ayunas'], 0,
     '*Two tablets* son dos pastillas, *every eight hours*, cada ocho horas, y *with food*, con comida.',
     '*Every* es “cada”.', 'Cada cuánto'),
  CH('La caja dice *Do not exceed 4 doses in 24 hours*. ¿Qué significa?',
     ['Que no tomes más de 4 dosis en 24 horas', 'Que tomes 4 dosis por hora', 'Que tomes 24 dosis en total', 'Que el efecto dura 4 horas'], 0,
     '*Do not exceed* es “no superar”: como mucho 4 dosis en un día.',
     '*Exceed* es “pasarse de”.', 'Cada cuánto'),
  CH('¿Qué quiere decir *drowsy*?', ['Somnoliento', 'Mareado', 'Con fiebre', 'Con hambre'], 0,
     '*Drowsy* es “somnoliento”. Mareado se dice *dizzy*.',
     'Tiene que ver con el sueño.', 'Efectos'),
  DI('Completá el diálogo en la farmacia.',
     [('Farmacéutico', 'Are you taking any other medicine?'), ('Vos', '___'), ('Farmacéutico', 'Then you should not take this one. Here is another option.')],
     ["Yes, I'm already taking something for my blood pressure.", "No, I'm just looking.", 'Yes, I would like a bag.'], 0,
     'El farmacéutico te cambia el remedio, así que le contaste que ya tomás otro: *I\'m already taking...*.',
     '¿Por qué te ofrece otra opción?', 'Efectos'),
  LI('Escuchá la pregunta y elegí qué quiere saber.', 'Is it safe for children under six?',
     ['Si es seguro para chicos menores de seis años', 'Si hay que tomarlo seis veces', 'Cuánto cuesta para seis chicos'], 0,
     '*Safe* es seguro, y *children under six*, chicos menores de seis años.',
     '*Under* es “menores de”.', 'Farmacéutico'),
  TF('Conviene llevar anotada solo la marca del remedio, porque es la misma en todos los países.', False,
     'Las marcas cambian de un país a otro. Lo que sirve es el nombre de la droga: con eso, el farmacéutico busca el equivalente.',
     'Pensá en qué cambia entre países.', 'Farmacéutico'),
  ])


L9 = L('en3-09', 'Seguridad',
  'Hacés una denuncia, describís a una persona y un objeto, y sabés qué hacer si perdés el pasaporte.',
  ['Denunciar un robo', 'Describir a alguien', 'Describir un objeto', 'El consulado'],
  [
  C('Denunciar un robo',
    'Si te roban, andá a la comisaría, *the police station*, y decí *I want to report a theft* (“quiero denunciar un robo”).\n\n'
    '- *Someone stole my bag* (“alguien me robó el bolso”).\n'
    '- *My phone was stolen* (“me robaron el teléfono”).\n'
    '- *It happened on the subway, around 3 p.m.* (“pasó en el subte, cerca de las 15”).\n\n'
    '> **Idea clave:** pedí siempre una copia de la denuncia, *a copy of the police report*. El seguro de viaje te la va a pedir.'),
  CH('¿Qué decís en la comisaría para hacer la denuncia?', ['I want to report a theft.', 'I want to make a reservation.', 'I want to exchange this.', 'I want to rent a car.'], 0,
     '*Report a theft* es “denunciar un robo”.',
     '*Theft* es “robo”.', 'Denuncia'),
  TY('Escribí en inglés la pregunta “¿me da una copia de la denuncia?”.',
     ['Can I have a copy of the police report?', 'Could I have a copy of the police report?', 'Can I get a copy of the police report?', 'Could I get a copy of the police report?', 'Can I have a copy of the report?'],
     'Se pide *Can I have a copy of the police report?*. *Police report* es la denuncia.',
     'Denuncia es *police report*.', 'Denuncia'),

  C('Describir a alguien',
    'La policía te puede preguntar *What did he look like?* (“¿cómo era?”). Para describir:\n\n'
    '- Altura: *tall* (alto), *short* (bajo), *medium height* (de altura media).\n'
    '- Cuerpo: *slim* (delgado), *heavy* (corpulento).\n'
    '- Pelo: *short dark hair* (pelo corto y oscuro), *long blond hair* (pelo largo y rubio), *bald* (pelado).\n'
    '- Edad: *in his twenties* (de veintipico), *about 40* (de unos 40).\n'
    '- Ropa: *He was wearing a black jacket* (“tenía puesta una campera negra”).'),
  LI('Escuchá la descripción y elegí cómo era.', 'He was tall, with short dark hair, and he was wearing a black jacket.',
     ['Alto, de pelo corto y oscuro, con campera negra', 'Bajo, de pelo largo, con campera negra', 'Alto, pelado, con campera roja'], 0,
     '*Tall* es alto, *short dark hair* es pelo corto y oscuro, y *a black jacket*, una campera negra.',
     '*Short* acá va con el pelo.', 'Describir personas'),
  OR('Ordená las palabras para decir “tenía pelo largo y rubio”.', ['She', 'had', 'long', 'blond', 'hair.'],
     'Primero el largo, *long*, después el color, *blond*, y al final *hair*.',
     'Empezá por *She*.', 'Describir personas'),

  C('Describir un objeto',
    'Para describir lo que te robaron, se usa el mismo orden que con la valija: tamaño, color, material y qué es.\n\n'
    "- *It's a small black backpack* (“es una mochila chica y negra”).\n"
    "- *It's made of leather* (“es de cuero”). Otros materiales: *plastic*, *metal* y *cotton* (algodón).\n"
    '- *It has a red tag on the front* (“tiene una etiqueta roja adelante”).\n'
    '- *There was about 100 dollars in it* (“había unos 100 dólares adentro”).\n\n'
    'Para el teléfono, ayuda decir la marca y el modelo: *the brand* y *the model*.'),
  MA('Uní cada palabra de los objetos con su significado.',
     [['Leather', 'Cuero'], ['Cotton', 'Algodón'], ['Backpack', 'Mochila'], ['Wallet', 'Billetera']],
     '*Leather* y *cotton* son materiales. *Backpack* es la mochila y *wallet*, la billetera.',
     '*Back* es “espalda”: la mochila va ahí.', 'Describir objetos'),
  DI('Completá el diálogo en la comisaría.',
     [('Policía', 'What does your bag look like?'), ('Vos', '___'), ('Policía', 'OK. A small brown leather bag. Was there money in it?')],
     ["It's a small brown leather bag.", "It's in the hotel.", 'It happened at three.'], 0,
     'El policía repite la descripción del bolso, así que le dijiste cómo era: chico, marrón y de cuero.',
     '*What does it look like?* pregunta cómo es.', 'Describir objetos'),

  C('El consulado',
    'Si te roban el pasaporte, además de la denuncia, contactá al consulado argentino, *the Argentine consulate*. Ahí te dicen qué papeles necesitás para volver.\n\n'
    '- *My passport was stolen* (“me robaron el pasaporte”).\n'
    '- *Where is the Argentine consulate?* (“¿dónde queda el consulado argentino?”).\n'
    '- *What documents do I need?* (“¿qué papeles necesito?”).\n\n'
    '> **Ojo:** antes de viajar, sacale una foto al pasaporte y guardala en tu correo. Anotá también el teléfono de emergencia del consulado, que figura en la página de la Cancillería argentina.'),
  LI('Escuchá y elegí qué le pasó.', 'My passport was stolen. Where is the Argentine consulate?',
     ['Le robaron el pasaporte y pregunta dónde está el consulado', 'Perdió el vuelo y pregunta por la aerolínea', 'Pregunta dónde se saca el pasaporte por primera vez'], 0,
     '*My passport was stolen* es “me robaron el pasaporte”.',
     '*Stolen* viene de *steal*, “robar”.', 'Consulado'),
  TF('Conviene sacarle una foto al pasaporte antes de viajar.', True,
     'Si lo perdés o te lo roban, la foto ayuda a hacer la denuncia y los trámites en el consulado.',
     'Pensá en qué pasa si lo perdés.', 'Consulado'),
  ],
  [
  LI('Escuchá lo que cuenta y elegí qué pasó.', 'Someone stole my bag on the subway, around three p.m.',
     ['Le robaron el bolso en el subte, cerca de las 15', 'Perdió el bolso en el colectivo a las 3 de la mañana', 'Encontró un bolso en el subte'], 0,
     '*Someone stole my bag* es “alguien me robó el bolso”, y *three p.m.*, las 15.',
     '*Stole* es el pasado de *steal*.', 'Denuncia'),
  FI('Completá: me robaron el teléfono.', ['stolen'], ['stole', 'steal'],
     'Se dice *My phone was stolen*: después de *was* va *stolen*. *Stole* se usa con quien roba: *Someone stole my phone*.',
     'Va después de *was*.', 'Denuncia',
     text='My phone was ___.'),
  MA('Uní cada palabra para describir personas con su significado.',
     [['Tall', 'Alto'], ['Bald', 'Pelado'], ['Blond', 'Rubio'], ['Slim', 'Delgado']],
     'Son palabras para describir a una persona: la altura, el pelo y el cuerpo.',
     '*Bald* es sin pelo.', 'Describir personas'),
  TY('Escribí en inglés “tenía puesta una campera negra”, hablando de un hombre.', ['He was wearing a black jacket.', 'He had a black jacket on.', 'He wore a black jacket.'],
     'Para la ropa que alguien tenía puesta se usa *was wearing*: *He was wearing a black jacket*.',
     'Usá *was wearing*.', 'Describir personas'),
  CH('¿Cuál de estas descripciones de tu billetera está bien armada?', ["It's a small brown leather wallet.", "It's a wallet small brown leather.", "It's a leather brown small wallet."], 0,
     'Primero el tamaño, después el color, después el material y al final la cosa: *a small brown leather wallet*.',
     'La cosa, *wallet*, va al final.', 'Describir objetos'),
  LI('Escuchá y elegí qué había en el bolso.', 'There were about one hundred dollars and two credit cards in it.',
     ['Unos 100 dólares y dos tarjetas de crédito', '200 dólares y una tarjeta', 'Nada'], 0,
     '*About one hundred dollars* son unos 100 dólares, y *two credit cards*, dos tarjetas de crédito.',
     '*About* es “más o menos”.', 'Describir objetos'),
  DI('Completá el diálogo en el consulado.',
     [('Empleada', 'Good morning. How can I help you?'), ('Vos', '___'), ('Empleada', 'Do you have the police report and a copy of your passport?')],
     ['My passport was stolen yesterday.', 'I would like to change some dollars.', 'I need something for a headache.'], 0,
     'La empleada te pide la denuncia y la copia del pasaporte, así que le contaste que te lo robaron.',
     '¿Por qué te pide la denuncia?', 'Consulado'),
  CH('Te robaron el pasaporte en Nueva York. Además de ir a la comisaría, ¿adónde vas?', ['Al consulado argentino', 'A la aerolínea', 'A la aduana'], 0,
     'El consulado argentino te dice qué papeles necesitás para volver. La aerolínea y la aduana no te pueden dar un pasaporte.',
     'Es una oficina de tu país.', 'Consulado'),
  ])

LESSONS = [L7, L8, L9]
