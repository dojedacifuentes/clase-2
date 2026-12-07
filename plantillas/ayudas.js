/* =====================================================================
   Ayudas en línea de cada entrega (no van al archivo que se descarga):
   - ejemplo: una respuesta ficticia por campo, de un personaje del curso,
     coherente con la respuesta modelo de su tema. Se ve en gris en cada
     campo y se puede cargar para editarla.
   - pasos:   los pasos de «Lo que vas a hacer» del aula; los que usan IA
     traen su prompt, con [corchetes] para tu caso.
   - kit:     datos ficticios para practicar si no tienes un caso a mano.
   - traer:   copia lo guardado en este navegador de la entrega anterior.
   ===================================================================== */
(function () {
  'use strict';

  var KIT = 'Datos ficticios para practicar: en tu entrega, usa tu propio caso con datos inventados.';
  function limpio(v) { return String(v == null ? '' : v).replace(/^\s+|\s+$/g, ''); }

  window.AYUDAS = {
    /* ---------------- Módulo 2 · Tema 1 ---------------- */
    'm2-1': {
      quien: 'Camila, asistente administrativa en una constructora',
      ejemplo: {
        'para-quien': 'Correo para el Sr. Vera, ejecutivo del proveedor de fierro. Lo trato de usted y quiero cuidar la relación.',
        'texto': 'Asunto: Confirmación del nuevo horario de despacho\n\nEstimado Sr. Vera:\n\nLe agradezco la reunión del ' +
          'jueves 21. Le confirmo lo acordado: los despachos a nuestra obra se harán a las 8:00. Quedamos atentos al ' +
          'calendario de entregas de noviembre que nos enviará.\n\nSaludos cordiales,\nCamila Soto\nAdministración',
        'tono': 'Formal, de usted, y cordial: cambié «Hola Sr. Vera» por «Estimado Sr. Vera:» y saqué la frase de los atrasos para que no sonara a reclamo.',
        'corregiste': 'Quité «a partir del lunes» y «esta semana», que agregó la IA y no estaban en mis notas.'
      },
      pasos: [
        { texto: 'Elige un texto que tengas que escribir esta semana (un correo, una minuta o un informe) y define para quién es. ' +
          'Copia tus apuntes y cambia nombres, RUT, montos y documentos por datos inventados.' },
        { texto: 'Pide a Gemini un borrador con el objetivo, la audiencia, el registro, el tono, los datos y el largo máximo.',
          prompt: 'Actúa como [tu cargo] de [tipo de empresa]. Redacta [un correo / una minuta / un informe] para [quién lo lee ' +
            'y qué relación tienes con esa persona]. Objetivo: [qué quieres lograr]. Registro [formal, de usted / cercano, de tú], ' +
            'tono [cordial / directo]. Datos: [tus apuntes, con datos inventados]. Máximo [90] palabras. No agregues datos que no te di.' },
        { texto: 'Ajusta el borrador de a un cambio, hasta que el tono, el registro y el detalle calcen con quien lo va a leer.',
          prompt: 'Ajusta el borrador con un solo cambio: [por ejemplo, «cambia el tono a uno neutro: describe el problema y pide ' +
            'una solución»]. No cambies los datos.' },
        { texto: 'Revísalo tú: el objetivo en las primeras líneas, oraciones breves, cada dato igual a tus apuntes y nada agregado ' +
          'por la IA. Anota lo que corregiste.' }
      ],
      kit: {
        bloques: [
          { titulo: 'Notas de una reunión (de Camila)', texto: 'reunión jueves 21. estaban: gerenta de administración, Sr. Vera ' +
            '(proveedor fierro), Camila. 2 entregas atrasadas un día en octubre. proveedor cambia horario de despacho a las 8:00. ' +
            'Sr. Vera manda calendario de entregas de noviembre. Camila actualiza planilla de pedidos. revisar de nuevo a fin de mes' },
          { titulo: 'Un texto que puedes escribir con ellas', texto: 'Un correo al Sr. Vera, a quien tratas de usted, para ' +
            'agradecer la reunión y confirmar el nuevo horario de despacho. Máximo 90 palabras, con asunto y saludo con dos puntos.' }
        ]
      }
    },

    /* ---------------- Módulo 2 · Tema 2 ---------------- */
    'm2-2': {
      quien: 'Rosa, secretaria de un centro médico',
      ejemplo: {
        'texto-base': 'Respuesta por correo a la consulta «Necesito cambiar mi hora, ¿pueden llamarme?», que me llega varias veces por semana.',
        'version-1': 'ROL: Eres secretaria de un centro médico y respondes por correo las consultas de pacientes.\n' +
          'TAREA: Responde la CONSULTA usando solo la INFORMACIÓN DISPONIBLE.\n' +
          'RESTRICCIONES (técnica 1): máximo 70 palabras; registro formal, de usted; tono cordial; si la respuesta no está ' +
          'en la información, di que lo consultarás y responderás pronto.\n' +
          'EJEMPLOS (técnica 2):\n<ejemplo>Consulta: ¿Hasta qué hora atienden los viernes? Respuesta: Estimado(a) paciente: ' +
          'los viernes atendemos de 8:00 a 19:00. Saludos cordiales, [nombre], Recepción.</ejemplo>\n' +
          '<ejemplo>Consulta: ¿Qué llevo para un examen de orina? Respuesta: Estimado(a) paciente: debe traer su cédula de ' +
          'identidad y la orden médica. Saludos cordiales, [nombre], Recepción.</ejemplo>\n' +
          'INFORMACIÓN DISPONIBLE: las horas se cambian llamando a la recepción o respondiendo el correo de confirmación.\n' +
          'CONSULTA: [texto de la consulta]',
        'texto-1': 'Estimado(a) paciente: con gusto la llamaremos hoy para cambiar su hora del jueves. Saludos cordiales, Rosa, Recepción.',
        'version-2': 'Igual a la versión 1, con un solo cambio: agregué a las RESTRICCIONES (técnica 1) la regla «No prometas ' +
          'horas, llamadas ni plazos que no estén en la información».',
        'texto-2': 'Estimado(a) paciente: puede cambiar su hora llamando a la recepción o respondiendo el correo de confirmación. ' +
          'Sobre su solicitud de llamada, lo consultaré y le responderé pronto. Saludos cordiales, Rosa, Recepción.'
      },
      pasos: [
        { texto: 'Elige un texto que repites en tu trabajo: la respuesta a una consulta frecuente, el aviso semanal, la ' +
          'confirmación de un pedido o el seguimiento de un pago.' },
        { texto: 'Escribe la versión 1 de tu plantilla, con secciones separadas, corchetes en lo que cambia y el nombre de cada ' +
          'técnica junto a la parte donde la usaste. Esta es una base para completar:',
          prompt: 'ROL: Eres [tu cargo] y respondes por correo a [quién].\nTAREA: Responde la CONSULTA usando solo la ' +
            'INFORMACIÓN DISPONIBLE.\nRESTRICCIONES (técnica 1):\n- Máximo [70] palabras.\n- Registro [formal, de usted]; tono ' +
            '[cordial].\n- Si la respuesta no está en la INFORMACIÓN DISPONIBLE, di que lo consultarás y responderás pronto.\n' +
            'EJEMPLOS (técnica 2):\n<ejemplo>\nConsulta: [una consulta]\nRespuesta: [una respuesta que te guste]\n</ejemplo>\n' +
            '<ejemplo>\nConsulta: [otra consulta, distinta]\nRespuesta: [otra respuesta, con el mismo formato]\n</ejemplo>\n' +
            'INFORMACIÓN DISPONIBLE: [los datos fijos, inventados]\nCONSULTA: [texto de la consulta]' },
        { texto: 'Genera un texto con la versión 1 en un chat nuevo, con datos inventados: pega tu plantilla con los corchetes ' +
          'llenos. Revisa el resultado y cambia una sola cosa en la plantilla: esa es tu versión 2.' },
        { texto: 'Genera un texto con la versión 2, en un chat nuevo y con los mismos datos. Compara los dos: si cambian la ' +
          'estructura o el tono, o falta un dato pedido, ajusta la versión 2 y vuelve a generar su texto.' }
      ],
      kit: {
        bloques: [
          { titulo: 'El texto que se repite', texto: 'Respuestas por correo a consultas de pacientes de un centro médico.' },
          { titulo: 'Información disponible (fija)', texto: 'Atención de lunes a viernes de 8:00 a 19:00 y sábado de 9:00 a 13:00. ' +
            'Para cualquier atención se trae la cédula de identidad y, para exámenes, la orden médica. Las horas se cambian ' +
            'llamando a la recepción o respondiendo el correo de confirmación.' },
          { titulo: 'Caso 1 de datos', texto: 'Consulta: «¿Qué tengo que llevar para un examen de sangre?»' },
          { titulo: 'Caso 2 de datos', texto: 'Consulta: «Necesito cambiar mi hora del jueves, ¿pueden llamarme?»' }
        ]
      },
      traer: {
        desde: 'm2-1', texto: 'Traer de la entrega del tema 1',
        armar: function (o) { return o.texto ? { 'texto-base': o.texto } : null; },
        falta: 'el texto de tu semana'
      }
    },

    /* ---------------- Módulo 2 · Tema 3 ---------------- */
    'm2-3': {
      quien: 'Camila, asistente administrativa en una constructora',
      ejemplo: {
        'audiencia': 'La gerenta de administración: conoce el registro de facturas y le importa que se haga sin atrasos.',
        'mensaje': 'Si pedimos a los proveedores enviar cada factura con su guía de despacho, evitamos llamadas y registramos las facturas sin atraso.',
        'esquema.0.1': 'Si pedimos factura y guía juntas, registramos sin llamadas ni atrasos',
        'esquema.0.2': 'Hoy: facturas sin guía y llamadas para pedirla\nPropuesta: factura y guía en un mismo envío',
        'esquema.1.1': '7 de las 25 facturas del último mes llegaron sin guía de despacho',
        'esquema.1.2': 'Lo revisé en el registro de facturas del último mes\nSin guía, la factura queda sin registrar',
        'esquema.2.1': 'Cada guía faltante nos obliga a llamar al proveedor',
        'esquema.2.2': 'Una llamada por cada guía que falta\nLa factura queda pendiente hasta recibirla',
        'esquema.3.1': 'Propongo pedir a todos los proveedores la factura junto con su guía',
        'esquema.3.2': 'Un solo envío: factura y guía de despacho\nVale para todos los proveedores',
        'esquema.4.1': 'El cambio requiere solo un correo y una línea en las órdenes de compra',
        'esquema.4.2': 'Un correo a los proveedores con la nueva regla\nUna línea nueva en cada orden de compra',
        'esquema.5.1': 'Le pido aprobar el cambio para avisar a los proveedores',
        'esquema.5.2': 'Con su visto bueno, aviso a los proveedores esta semana\nRevisamos el resultado al cierre del mes',
        'depuracion.0.1': 'La lámina 2 se titulaba «Contexto».',
        'depuracion.0.2': 'La cambié por «7 de las 25 facturas del último mes llegaron sin guía de despacho».',
        'depuracion.1.1': 'La lámina 5 decía «Ahorro estimado de 10 horas al mes», un dato que no tengo.',
        'depuracion.1.2': 'Lo borré y puse lo que sí sé: basta un correo y una línea nueva en las órdenes de compra.',
        'depuracion.2.1': 'Un párrafo de cinco líneas en la lámina 3.',
        'depuracion.2.2': 'Lo pasé a dos viñetas de una línea.'
      },
      pasos: [
        { texto: 'Elige algo que tengas que presentar en tu trabajo y escribe tu audiencia y tu mensaje clave en una oración ' +
          'con verbo. Trabaja con una copia con datos inventados.' },
        { texto: 'Pide a Gemini el esquema y un primer borrador de las 6 láminas. Guarda esa versión sin tocarla.',
          prompt: 'Actúa como [tu cargo] que prepara [una propuesta / un avance] para [tu audiencia].\nOBJETIVO: esquema y ' +
            'primer borrador de una presentación de 6 láminas.\nAUDIENCIA: [quién es y qué le importa].\nMENSAJE CLAVE: [tu ' +
            'oración con verbo].\nDATOS: [tus datos, inventados].\nFORMATO: para cada lámina, un título que sea una oración con ' +
            'su conclusión y un máximo de 3 viñetas de una línea. La lámina 6 debe decir qué le pido a [tu audiencia].\nUsa solo ' +
            'estos datos. Si necesitas un dato que no te di, escribe [FALTA DATO] en vez de inventarlo.' },
        { texto: 'Depura lo que generó la IA: marca cada lámina genérica, cada viñeta que no apoya el mensaje y cada cifra que no ' +
          'viene de tus datos. Corrige o borra, resuelve cada [FALTA DATO] preguntando, sin inventar, y anota cada arreglo.' },
        { texto: 'Descarga tu guion en PDF y súbelo a Gamma, Gemini Canvas, ChatGPT o Claude para que arme las láminas (o ármalas en ' +
          'Presentaciones de Google). Revisa que no tengan párrafos y que la letra sea de 18 puntos o más, y exporta la presentación a PDF.' }
      ],
      kit: {
        bloques: [
          { titulo: 'Brief (de Andrés, asistente de bodega)', texto: 'Audiencia: su jefatura; conoce la bodega y le preocupan ' +
            'los costos y los reclamos.\nMensaje clave: si mantenemos 30 cajas de reserva, evitamos atrasos en los despachos.\n' +
            'Datos: este mes hubo 40 despachos y 3 se atrasaron por falta de cajas; un pedido extra al mes alcanza para la reserva.' },
          { titulo: 'Esquema de 6 títulos de partida', texto: '1. Si mantenemos 30 cajas de reserva, evitamos atrasos\n' +
            '2. Este mes se atrasaron 3 de 40 despachos por falta de cajas\n3. Sin cajas medianas, el despacho espera\n' +
            '4. Propongo mantener una reserva de 30 cajas\n5. La reserva cuesta un pedido extra al mes\n' +
            '6. Le pido aprobar la reserva este mes' }
        ]
      }
    },

    /* ---------------- Módulo 2 · Tema 4 ---------------- */
    'm2-4': {
      quien: 'Camila, asistente administrativa en una constructora',
      ejemplo: {
        'pregunta': '¿Cuánto suman las facturas que todavía están pendientes de pago?',
        'a-mano': '2830000: sumé a mano las facturas pendientes, 120000 + 2300000 + 410000.',
        'formula': '=SUMAR.SI(E13:E18;G13;D13:D18)',
        'error.0.1': 'Al copiar la fórmula a la celda de abajo, los rangos bajaron una fila (E14:E19 y D14:D19) y el total de Pagada dio 159000 en vez de 1009000.',
        'error.1.1': 'Comparé con mi cálculo a mano y leí la fórmula de la celda copiada en la barra de fórmulas.',
        'error.2.1': 'Fijé los rangos con $ y dejé el estado relativo: =SUMAR.SI($E$13:$E$18;G13;$D$13:$D$18).'
      },
      pasos: [
        { texto: 'Elige una pregunta que hoy respondes a mano en tu planilla. Arma en la planilla de trabajo una tabla de prueba ' +
          'de 5 a 8 filas, con tus columnas y datos inventados (encabezados en la fila 12, datos de la 13 a la 20).' },
        { texto: 'Calcula a mano el resultado y anótalo antes de pedir la fórmula.' },
        { texto: 'Pide la fórmula a Gemini. Con los encabezados y la descripción de las columnas basta: no pegues datos reales.',
          prompt: 'Uso [Excel / Hojas de cálculo de Google] en español, con [punto y coma / coma] como separador. Mis datos ' +
            'están en [A13:F20]: [qué hay en cada columna]. Necesito una fórmula para [el resultado que buscas], que va en ' +
            '[B29] y que voy a copiar a [celdas, si la vas a copiar]. Entrega la fórmula y explica cada argumento.' },
        { texto: 'Aplica la fórmula y compárala con tu cálculo. Busca un error: cambia un dato y mira si el resultado cambia como ' +
          'esperabas, o lee la fórmula de una celda copiada. Si no encuentras ninguno, quita los signos $, copia la fórmula y corrige lo que cambió.' }
      ],
      kit: {
        bloques: [
          { titulo: 'Pregunta', texto: '¿Cuánto suman las facturas que todavía están pendientes de pago? (A mano: 2830000.)' }
        ],
        tabla: {
          encabezados: ['Factura', 'Proveedor', 'Tipo', 'Monto', 'Estado'],
          filas: [
            ['1101', 'Áridos del Sur', 'Materiales', '850000', 'Pagada'],
            ['1102', 'Ferretería Central', 'Materiales', '120000', 'Pendiente'],
            ['1103', 'Hormigones Norte', 'Materiales', '2300000', 'Pendiente'],
            ['1104', 'Aseo Total', 'Servicios', '95000', 'Pagada'],
            ['1105', 'Transportes Lira', 'Servicios', '410000', 'Pendiente'],
            ['1106', 'Ferretería Central', 'Materiales', '64000', 'Pagada']
          ]
        },
        planilla: { pregunta: '¿Cuánto suman las facturas que todavía están pendientes de pago?',
          archivo: 'Planilla-de-practica-M2-T4.xlsx' }
      }
    },

    /* ---------------- Módulo 3 · Tema 1 ---------------- */
    'm3-1': {
      quien: 'Camila, asistente administrativa en una constructora',
      ejemplo: {
        'pregunta': '¿Cómo organizan otras oficinas una agenda compartida para que no se crucen las reuniones de la jefatura con proveedores?',
        'especificas.0.1': '¿Qué recomiendan las guías para oficinas pequeñas sobre cómo coordinar en un calendario compartido las reuniones de una jefatura con proveedores?',
        'especificas.1.1': '¿Qué prácticas usan las oficinas pequeñas para evitar que se crucen las reuniones en una agenda compartida?',
        'fuentes.0.0': 'Guía para organizar reuniones de trabajo', 'fuentes.0.1': 'Centro de Formación X', 'fuentes.0.2': '2024',
        'fuentes.0.3': 'https://ejemplo.cl/guia-reuniones (dirección ficticia)', 'fuentes.0.4': 'Perplexity',
        'fuentes.1.0': 'Cómo compartir un calendario', 'fuentes.1.1': 'Centro de ayuda de una herramienta de calendario',
        'fuentes.1.2': 's. f.', 'fuentes.1.3': 'https://ejemplo.cl/ayuda-calendario (dirección ficticia)', 'fuentes.1.4': 'Perplexity',
        'fuentes.2.0': 'Buenas prácticas de coordinación en pymes', 'fuentes.2.1': 'Organismo Público Y', 'fuentes.2.2': '2023',
        'fuentes.2.3': 'https://ejemplo.cl/coordinacion-pymes (dirección ficticia)', 'fuentes.2.4': 'Gemini Notebook',
        'fuentes.3.0': 'Agenda compartida en equipos pequeños', 'fuentes.3.1': 'Universidad Z', 'fuentes.3.2': '2025',
        'fuentes.3.3': 'https://ejemplo.cl/agenda-equipos (dirección ficticia)', 'fuentes.3.4': 'Gemini Notebook'
      },
      pasos: [
        { texto: 'Escribe una pregunta real de tu cargo sobre un problema de tu sector, algo que te convenga averiguar para tu trabajo.' },
        { texto: 'Conviértela en dos preguntas de investigación específicas, que acoten el tema, el lugar o el período y que se ' +
          'respondan buscando información.' },
        { texto: 'Haz tu primera pregunta en Perplexity, el buscador que cita sus fuentes. Abre cada cita y descarta las que no ' +
          'abren o no dicen lo que afirma la respuesta.', abrir: 'perplexity',
          prompt: '[Tu pregunta específica 1]. Usa solo fuentes públicas [en español / de Chile] publicadas desde [año].' },
        { texto: 'Crea un cuaderno en Gemini Notebook con fuentes públicas que abriste y hazle tu segunda pregunta.', abrir: 'notebook',
          prompt: 'Según las fuentes de este cuaderno, [tu pregunta específica 2]. Dime también qué parte de la pregunta no responden estas fuentes.' },
        { texto: 'Arma tu tabla con 4 fuentes: título, quién la publica, fecha, enlace y la herramienta con que la hallaste. ' +
          'Anota la página de origen, no el nombre de la herramienta.' }
      ],
      kit: {
        bloques: [
          { titulo: 'Asistente administrativa en una constructora', texto: 'Tema general: organizar la agenda de la jefatura. ' +
            'Para acotarlo: oficinas pequeñas, reuniones con proveedores, agenda compartida.' },
          { titulo: 'Asistente administrativo de bodega', texto: 'Tema general: los insumos de embalaje. Para acotarlo: ' +
            'bodegas pequeñas, reserva mínima de cajas, consumo semanal.' },
          { titulo: 'Secretaria de un centro médico', texto: 'Tema general: la inasistencia a las horas agendadas. Para ' +
            'acotarlo: centros de atención ambulatoria, recordatorios, últimos tres años.' }
        ]
      }
    },

    /* ---------------- Módulo 3 · Tema 2 ---------------- */
    'm3-2': {
      quien: 'Rosa, secretaria de un centro médico',
      ejemplo: {
        'pregunta': '¿Qué ayuda a bajar la inasistencia de pacientes a sus horas agendadas?',
        'fuentes.0.0': 'Guía de un organismo público de salud\nhttps://ejemplo.cl/guia-a (dirección ficticia)',
        'fuentes.0.1': 'Organismo público, con autoría identificada', 'fuentes.0.2': '2024: reciente',
        'fuentes.0.3': 'Cita los estudios en que se basa', 'fuentes.0.4': 'Alta',
        'fuentes.1.0': 'Blog de una empresa de software de agenda\nhttps://ejemplo.cl/blog-b (dirección ficticia)',
        'fuentes.1.1': 'Sin autor; empresa que vende el software', 'fuentes.1.2': 'Sin fecha',
        'fuentes.1.3': 'Ninguno: interés comercial', 'fuentes.1.4': 'Baja',
        'fuentes.2.0': 'Estudio de una universidad\nhttps://ejemplo.cl/estudio-e (dirección ficticia)',
        'fuentes.2.1': 'Universidad, con autores', 'fuentes.2.2': '2016: antiguo',
        'fuentes.2.3': 'Estudio en centros parecidos al nuestro', 'fuentes.2.4': 'Media',
        'sintesis': 'Para bajar la inasistencia, la guía de salud pública recomienda confirmar la hora dos días antes y ofrecer ' +
          'la opción de cancelar, y se apoya en estudios (fuente 1). Un estudio universitario en centros parecidos al nuestro ' +
          'encontró un efecto pequeño de los recordatorios por mensaje de texto (fuente 3). No se contradicen: el estudio es de ' +
          '2016 y midió solo el recordatorio, no la confirmación con opción de cancelar (fuentes 1 y 3). Queda sin respaldo la ' +
          'promesa de reducir la inasistencia a la mitad, porque solo la dice un blog sin autor ni fecha (fuente 2).'
      },
      pasos: [
        { texto: 'Elige una pregunta sobre un tema o problema de tu trabajo y reúne 3 fuentes públicas que la traten. Si ya ' +
          'tienes fuentes del tema 1, tráelas con el botón de arriba.' },
        { texto: 'Arma la tabla: una fila por fuente, con su título y su enlace. Anota tu juicio sobre su autoría, su fecha y su ' +
          'respaldo, y marca su confiabilidad como alta, media o baja.' },
        { texto: 'Compara las fuentes y anota en qué coinciden, en qué difieren y por qué. Deja fuera lo que no tiene respaldo.' },
        { texto: 'Escribe la síntesis de 5 a 8 líneas, organizada por ideas, con la fuente de cada afirmación entre paréntesis. ' +
          'Si pides un borrador a la IA, compáralo con tu tabla: lo que no tiene respaldo, sale.',
          prompt: 'Te paso 3 fuentes que evalué sobre esta pregunta: [tu pregunta].\nFuente 1 (confiabilidad [alta]): [lo que dice].\n' +
            'Fuente 2 (confiabilidad [baja]): [lo que dice].\nFuente 3 (confiabilidad [media]): [lo que dice].\n' +
            'Escribe una síntesis de 5 a 8 líneas, organizada por ideas y no fuente por fuente. Pon entre paréntesis la fuente de ' +
            'cada afirmación, di en qué coinciden y en qué difieren, y deja fuera lo que solo dice una fuente de confiabilidad baja. ' +
            'No agregues información que no esté en las fuentes.' }
      ],
      kit: {
        intro: 'Pregunta de partida: ¿qué cuidados recomiendan las fuentes oficiales al usar IA generativa con información del ' +
          'trabajo? Estas fuentes son públicas y están en las referencias del curso: ábrelas y evalúalas tú.',
        bloques: [
          { titulo: 'Fuente 1', texto: 'Oficio Circular 711 (2023). Lineamientos para el uso de herramientas de inteligencia ' +
            'artificial en el sector público. Ministerio de Ciencia, Tecnología, Conocimiento e Innovación.',
            enlace: 'https://minciencia.gob.cl/uploads/filer_public/ae/9a/ae9a7ce7-807b-4781-9ac3-9b253bfbe735/of_n711_2023_dis_lin_ia_minciencia.pdf' },
          { titulo: 'Fuente 2', texto: 'National Institute of Standards and Technology (2024). Artificial intelligence risk ' +
            'management framework: Generative artificial intelligence profile (NIST AI 600-1).',
            enlace: 'https://doi.org/10.6028/NIST.AI.600-1' },
          { titulo: 'Fuente 3', texto: 'Google (2026, 23 de octubre). Centro de privacidad de Apps con Gemini.',
            enlace: 'https://support.google.com/gemini/answer/13594961?hl=es-419' }
        ]
      },
      traer: {
        desde: 'm3-1', texto: 'Traer de la entrega del tema 1',
        falta: 'tu pregunta y tus fuentes',
        armar: function (o) {
          var r = {}, algo = false;
          if (limpio(o.pregunta)) { r.pregunta = limpio(o.pregunta); algo = true; }
          for (var i = 0; i < 3; i++) {
            var titulo = limpio(o['fuentes.' + i + '.0']), enlace = limpio(o['fuentes.' + i + '.3']);
            if (!titulo && !enlace) continue;
            r['fuentes.' + i + '.0'] = titulo + (titulo && enlace ? '\n' : '') + enlace;
            r['fuentes.' + i + '.1'] = limpio(o['fuentes.' + i + '.1']);
            r['fuentes.' + i + '.2'] = limpio(o['fuentes.' + i + '.2']);
            algo = true;
          }
          return algo ? r : null;
        }
      }
    },

    /* ---------------- Módulo 3 · Tema 3 ---------------- */
    'm3-3': {
      quien: 'Andrés, asistente administrativo de bodega',
      ejemplo: {
        'mensajes.0.1': 'Los tres despachos atrasados del mes coincidieron con días en que quedaban menos de 20 cajas medianas.',
        'mensajes.1.1': 'Las fuentes recomiendan fijar una reserva mínima de embalaje, calculada según el consumo semanal.',
        'hallazgos.0.1': 'Los tres atrasos ocurrieron en días con menos de 20 cajas medianas: uno en la segunda semana y dos en ' +
          'la tercera (Google, 2026). Limitación: es un solo mes y son tres casos.',
        'hallazgos.1.1': 'Una guía y un video coinciden en definir una reserva mínima de embalaje calculada según el consumo ' +
          'semanal (Instituto de Logística X, 2024; Canal Bodega Práctica, 2023).',
        'recomendaciones.0.0': 'Fijar una reserva mínima de cajas medianas calculada según el consumo semanal.',
        'recomendaciones.0.1': 'Andrés', 'recomendaciones.0.2': 'Antes de fin de mes', 'recomendaciones.0.3': '2',
        'recomendaciones.1.0': 'Revisar el stock de cajas cada lunes y hacer el pedido si baja del mínimo.',
        'recomendaciones.1.1': 'Encargado de turno', 'recomendaciones.1.2': 'Cada lunes', 'recomendaciones.1.3': '1 y 2',
        'referencias': 'Canal Bodega Práctica. (2023). Cómo calculo mi reserva de cajas [Video]. ejemplo.cl/video-reserva-cajas ' +
          '(dirección ficticia)\nGoogle. (2026, 30 de octubre). Causas de los despachos atrasados [Chat de IA generativa]. ' +
          'Gemini. ejemplo.cl/chat-compartido (dirección ficticia)\nInstituto de Logística X. (2024). Guía de logística para ' +
          'bodegas pequeñas [PDF]. ejemplo.cl/guia-bodegas (dirección ficticia)'
      },
      pasos: [
        { texto: 'Elige un tema o problema de tu trabajo y piensa en quién tiene que decidir sobre él. Si ya tienes la síntesis ' +
          'del tema 2, tráela con el botón de arriba; si no, reúne al menos 3 fuentes públicas.' },
        { texto: 'Escribe tus hallazgos, cada uno con su cita en el texto. Al inicio del informe, un mensaje clave por hallazgo: ' +
          'una frase completa que diga el resultado, no solo el tema.',
          prompt: 'Estos son mis hallazgos para un informe breve que leerá [quién decide]:\n[pega tus hallazgos, con su cita]\n' +
            'Para cada hallazgo, escribe un mensaje clave: una sola frase completa que diga el resultado, no solo el tema, y que ' +
            'se entienda sin leer el resto. No agregues datos ni conclusiones que no estén en los hallazgos.' },
        { texto: 'Después de los hallazgos, agrega al menos 2 recomendaciones que digan qué hacer, quién y cuándo, y que salgan ' +
          'de tus hallazgos.' },
        { texto: 'Cierra con las referencias en APA 7 de todas las fuentes que citaste. Si usaste un texto generado por IA, ' +
          'también se cita, como chat de IA generativa.' }
      ],
      kit: {
        intro: 'Tema de partida: qué información de la oficina puede entrar a una herramienta de IA gratuita. Estas fuentes son ' +
          'públicas y están en las referencias del curso: ábrelas antes de citarlas.',
        bloques: [
          { titulo: 'Fuente 1', texto: 'Instituto Nacional de Ciberseguridad. (2018, 7 de diciembre). Para proteger la ' +
            'información de tu empresa, primero clasifícala. INCIBE.',
            enlace: 'https://www.incibe.es/empresas/blog/proteger-informacion-tu-empresa-primero-clasificala' },
          { titulo: 'Fuente 2', texto: 'Ley 21.719. (2024, 13 de diciembre). Regula la protección y el tratamiento de los datos ' +
            'personales y crea la Agencia de Protección de Datos Personales. Biblioteca del Congreso Nacional de Chile.',
            enlace: 'https://www.bcn.cl/leychile/navegar?idNorma=1209272' },
          { titulo: 'Fuente 3', texto: 'Google. (2026, 23 de octubre). Centro de privacidad de Apps con Gemini.',
            enlace: 'https://support.google.com/gemini/answer/13594961?hl=es-419' }
        ]
      },
      traer: {
        desde: 'm3-2', texto: 'Traer de la entrega del tema 2',
        falta: 'tus fuentes y tu síntesis',
        armar: function (o) {
          var r = {}, refs = [];
          if (limpio(o.sintesis)) r['hallazgos.0.1'] = limpio(o.sintesis);
          for (var i = 0; i < 3; i++) {
            var fuente = limpio(o['fuentes.' + i + '.0']).replace(/\s*\n\s*/g, '. ');
            if (!fuente) continue;
            var autoria = limpio(o['fuentes.' + i + '.1']), fecha = limpio(o['fuentes.' + i + '.2']);
            refs.push(fuente + (autoria ? ' — ' + autoria : '') + (fecha ? ' (' + fecha + ')' : ''));
          }
          if (refs.length) r.referencias = refs.join('\n');
          return Object.keys(r).length ? r : null;
        },
        despues: 'Es solo una base: separa la síntesis en hallazgos con su cita y pasa las fuentes a APA 7.'
      }
    },

    /* ---------------- Módulo 3 · Tema 4 ---------------- */
    'm3-4': {
      quien: 'Camila, asistente administrativa en una constructora',
      ejemplo: {
        'tipos.0.0': 'Aviso del nuevo horario de atención', 'tipos.0.1': 'Público', 'tipos.0.2': 'Ninguno', 'tipos.0.3': 'Sí',
        'tipos.0.4': 'Es público: ya está en la puerta y en el sitio web.',
        'tipos.1.0': 'Instructivo de rendición de gastos', 'tipos.1.1': 'Interno', 'tipos.1.2': 'Ninguno',
        'tipos.1.3': 'Solo sin detalles de la empresa', 'tipos.1.4': 'Lo interno entra solo sin lo que identifique a la empresa o a las personas.',
        'tipos.2.0': 'Planilla de órdenes de compra', 'tipos.2.1': 'Confidencial', 'tipos.2.2': 'Personales: nombre y RUT de proveedores que son personas',
        'tipos.2.3': 'No', 'tipos.2.4': 'Es confidencial por los precios negociados.',
        'tipos.3.0': 'Correo de reclamo de un cliente', 'tipos.3.1': 'Interno', 'tipos.3.2': 'Personales: nombre, teléfono y dirección',
        'tipos.3.3': 'Solo el reclamo, sin sus datos', 'tipos.3.4': 'Ley 21.719: son datos de una persona identificada.',
        'tipos.4.0': 'Licencia médica de un trabajador', 'tipos.4.1': 'Confidencial', 'tipos.4.2': 'Sensibles: salud',
        'tipos.4.3': 'No', 'tipos.4.4': 'Ley 21.719: la salud es un dato sensible.',
        'respuesta.0.1': 'A Gemini: la fórmula para sumar los montos por proveedor en otra hoja, con una tabla de ejemplo de cinco proveedores inventados.',
        'respuesta.1.1': 'Me dio una fórmula SUMAR.SI con los rangos de la tabla de ejemplo y la explicación de cada argumento.',
        'respuesta.2.1': 'Probé la fórmula con los cinco proveedores inventados: suma bien por proveedor.',
        'respuesta.3.1': 'Riesgo: me sugirió pegar la planilla completa «para ajustar la fórmula». No lo hice.',
        'practica': 'Pedir solo la fórmula o una plantilla con datos inventados, y aplicarla yo en la planilla real, sin pegarla en Gemini.'
      },
      pasos: [
        { texto: 'Anota 5 tipos de información que manejas en tu cargo, con nombres concretos y sin copiar su contenido. ' +
          'Clasifícalos como público, interno o confidencial, y marca si tienen datos personales o sensibles.' },
        { texto: 'Decide para cada uno si puede entrar a una herramienta de IA gratuita y escribe por qué, con la regla que ' +
          'aplicas: la clasificación, la ley o la política de tu empresa. Si tu empresa tiene reglas propias, esas mandan.' },
        { texto: 'Pide a una herramienta de IA gratuita, como Gemini, una respuesta breve sobre una tarea de tu cargo, sin datos ' +
          'reales. Evalúala: un dato que comprobaste en una fuente confiable y un error, sesgo o riesgo.',
          prompt: 'Redacta [una respuesta cordial a un cliente que reclama porque su entrega se atrasó]. [Discúlpate, explica ' +
            'que estamos revisando el nuevo plazo y ofrece llamarlo]. Tono [cercano y formal], máximo [120] palabras. No ' +
            'uses nombres ni datos de personas.' },
        { texto: 'Propón una práctica de uso seguro que puedas hacer en tu cargo, como reemplazar nombres por roles, pedir solo ' +
          'una plantilla o apagar el uso de tus chats para entrenar.' }
      ],
      kit: {
        bloques: [
          { titulo: 'Asistente administrativa en una constructora', texto: 'Aviso del horario de atención · instructivo de ' +
            'rendición de gastos · planilla de órdenes de compra · correo de reclamo de un cliente · licencia médica de un ' +
            'trabajador · minuta de gerencia sobre una obra que no se anuncia' },
          { titulo: 'Asistente administrativo de bodega', texto: 'Horario de recepción de proveedores · planilla de stock de ' +
            'insumos · guías de despacho con la dirección de clientes · registro de turnos del personal · contrato con el ' +
            'transportista' },
          { titulo: 'Secretaria de un centro médico', texto: 'Horario de atención publicado · instructivo para confirmar ' +
            'horas · agenda de horas con nombre y teléfono de pacientes · órdenes médicas · fichas clínicas' }
        ]
      }
    }
  };

  window.AYUDAS.KIT = KIT;
})();
