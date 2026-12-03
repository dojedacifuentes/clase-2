# -*- coding: utf-8 -*-
"""Ocho hacks de IA, uno por aprendizaje esperado: cada uno es el atajo a la entrega de su tema.

Pedidos del 02 y 03-12-2026: hacks menos aburridos, con herramientas variadas (Canvas, habilidades, Gemini Notebook,
modo Tarea), «donde pongamos el prompt y el resultado en la presentación», con datos inventados y que el resultado
sea un producto profesional que se pueda usar en el trabajo. El semáforo de privacidad pasó de quiz a planilla
(«la idea es que no sea un quizz sino algo útil en el trabajo», 03-12).

Cada lámina: para qué entrega sirve, el prompt (abreviado; el completo va en las notas) y el resultado real que dio la
herramienta el 03-12-2026 en la cuenta del relator, recortado sin datos personales. El registro de cada prueba está en
datos/capturas-hacks/resultados.md. Se muestran al abrir la sala de su módulo; al cierre, una lámina los reúne."""
from comunes import B, notas, fuente

FECHA = '03-12-2026'


def _prompt(texto):
    """El prompt en la lámina: los [corchetes] son lo que cada persona cambia."""
    import re
    return re.sub(r'\[([^\]]+)\]', r'<span class="hp-hueco">[\1]</span>', texto)


def _hack(n, total, parte, h):
    (_, _, corto, titulo, herramienta, ruta, entrega, prompt, ojo, fte, nts, _, _, visual) = h
    archivo, barra, alt = visual
    return f'''<section class="slide hack hp" data-titulo="Hack {n}: {corto}" data-parte="{parte}">
  <div class="hp-grid">
    <div class="hp-col">
      <p class="kicker anim"><span class="hack-chip">⚡ Hack {n} de {total}</span> {herramienta}</p>
      <h1 class="anim" style="--d:1">{titulo}</h1>
      <p class="hp-entrega anim" style="--d:2"><b>Para tu entrega:</b> {entrega}</p>
      <div class="hp-prompt anim" style="--d:3">
        <p class="hp-et"><span>El prompt</span><small>{ruta}</small></p>
        <p class="hp-txt">{_prompt(prompt)}</p>
      </div>
      <p class="hk-tip anim" style="--d:5"><span aria-hidden="true">👀</span><span><b>Ojo:</b> {ojo}</span></p>
    </div>
    <figure class="hk-visual hk-cap hp-res anim" style="--d:4"><div class="hk-marco">
      <div class="hk-barra"><i></i><i></i><i></i><span>{barra}</span></div>
      <img src="img/{archivo}" alt="{alt}"></div>
      <figcaption><span class="hk-real">Resultado real</span> {FECHA} · datos ficticios</figcaption></figure>
  </div>
  {fuente(fte)}
  {nts}
</section>'''


# (bloque, título corto, título, herramienta, ruta, para tu entrega, prompt, ojo, fuente, notas, nombre corto,
#  herramienta corta, visual)
HACKS = [
    ('m2t1', 'notas a minuta y correo', 'De tus notas a la minuta y el correo, en un solo paso',
     'Gemini · Canvas', '+ → Más herramientas → Canvas',
     'la IA arma el borrador de tu texto; tú lo revisas antes de enviarlo.',
     'Con mis notas de una reunión, crea un documento listo para enviar: 1) MINUTA con asistentes, temas, tabla de '
     'acuerdos (acuerdo, responsable, fecha) y próxima revisión; 2) CORREO a [destinatario], de usted, máximo 120 '
     'palabras, solo con sus acuerdos. Usa solo los datos de mis notas. MIS NOTAS: [pega tus notas]',
     'armó la tabla con los 5 acuerdos, y el correo solo con los 3 del proveedor. Igual se revisa cada fecha y nombre.',
     'Fuente: Google (s. f.), «Create docs, apps & more with Canvas».',
     ['Prueba real del 03-12-2026 (Gemini, modelo Neon, Canvas «Minuta de Reunión y Correo al Sr. Vera»). Notas ficticias: '
      'reunión del jueves 19-11-2026 en la obra Edificio Mirador con Patricia Rojas, Hernán Vera (Aceros del Sur) y Camila Soto; '
      'OC 4512 y 4530 atrasadas; despacho a las 8:00 desde el 23-11; calendario de diciembre hasta el 27-11; aviso con 48 h; '
      'planilla antes del 24-11; Patricia informa a Luis Muñoz el 20-11; próxima revisión el 17-12.',
      'Prompt completo: «Con mis notas de una reunión, crea un documento listo para enviar con dos partes. PARTE 1, MINUTA: '
      'encabezado con empresa, fecha, hora, lugar y asistentes; temas tratados en 3 a 5 viñetas; una tabla de acuerdos '
      '(acuerdo, responsable, fecha límite); y la próxima revisión. PARTE 2, CORREO al Sr. Vera: de usted, cordial, máximo '
      '120 palabras, con asunto; agradece la reunión y confirma solo los acuerdos que le tocan a él o a su empresa. Firma: '
      'Camila Soto, Asistente administrativa, Constructora Los Andes. Usa solo los datos de las notas, sin agregar nada. MIS NOTAS: …»',
      'Muéstralo en vivo: Exportar lo deja en Documentos de Google. «Usa solo los datos de mis notas» es lo que evita que complete con inventos.'],
     'Notas a minuta y correo', 'Gemini Canvas',
     ('hk-minuta.jpg', 'gemini.google.com · Canvas', 'Resultado real en Gemini Canvas: la tabla de acuerdos de la minuta, con acuerdo, responsable y fecha límite')),

    ('m2t2', 'tu plantilla como asistente', 'Tu plantilla, convertida en tu propio asistente',
     'Gemini · Habilidades', 'Habilidades → Crear · se usa con @',
     'tu plantilla versión 2 pasa a ser una habilidad que usas todos los días.',
     'ROL: redactas respuestas para la recepción de [tu empresa]. TAREA: entrega solo el texto del correo, con asunto. '
     'RESTRICCIONES: máximo 90 palabras; responde cada pregunta; si un dato no está abajo, di que lo consultarás. '
     'EJEMPLOS: [2 respuestas buenas]. INFORMACIÓN: [horarios, teléfono, requisitos]',
     'se usa en modo Tarea, no en Chat. Cuando le preguntaron por un ascensor, dato que no tenía, respondió «Consultaré…» en vez de inventar.',
     'Fuente: Google (s. f.), «Get started with Gems in Gemini Apps».',
     ['Prueba real del 03-12-2026: habilidad «respuestas-pacientes» del Centro Médico Los Aromos (centro ficticio). En modo Chat '
      'la habilidad no funciona (Gemini responde que solo es un modelo de lenguaje); en modo Tarea aparece «Using skill: '
      'respuestas-pacientes». Se invoca escribiendo @ y eligiendo la habilidad.',
      'Consulta de prueba: Verónica Pizarro pregunta si hay ascensor para su mamá en silla de ruedas y si puede acompañarla al '
      'examen del sábado. La información no decía nada del ascensor: la habilidad respondió que lo consultará y entregó solo lo '
      'que sí estaba (horario de 8:00 a 10:30, ayuno, cédula y orden, dirección). Firma: Rosa, Recepción.',
      'Es la entrega del tema 2 convertida en herramienta. Nada de datos reales en las instrucciones: se usan en cada conversación.'],
     'Tu plantilla como asistente', 'Habilidades de Gemini',
     ('hk-habilidad.jpg', 'gemini.google.com · modo Tarea', 'Resultado real de la habilidad respuestas-pacientes: la consulta de Verónica Pizarro y la respuesta con asunto, que dice que consultará lo del ascensor')),

    ('m2t3', 'tu esquema a presentación', 'Tu esquema de seis láminas, convertido en presentación',
     'Gemini Notebook · Studio', 'Fuente: tu esquema → Studio → Presentación',
     'la IA arma la versión 1 desde tu esquema; tú la depuras y anotas los arreglos.',
     'Exactamente 6 diapositivas, una por lámina del esquema, en el mismo orden. Usa como título la frase de cada lámina tal '
     'cual: son mensajes, no temas. Audiencia: [quién decide]; sobrio, poco texto. No agregues datos que no estén en la fuente.',
     'la lámina 5 salió con rótulos en inglés («Immediate Action»). Eso es justo lo que se depura, con el botón «Revisar».',
     'Fuente: Google (s. f.), «Información sobre Gemini Notebook».',
     ['Prueba real del 03-12-2026: cuaderno con el esquema de Camila como «Texto copiado» (7 de 25 facturas de noviembre '
      'llegaron sin guía de despacho; 20 minutos por llamada; propuesta de recepción unificada para 12 proveedores; aprobar '
      'antes del 15-12 y aplicar desde el 4-01-2027). Studio → Presentación → «Diapositivas del presentador», en español. Tardó unos 3 minutos.',
      'Resultado: «Recepción Unificada de Facturas y Guías», 6 láminas con los títulos tal cual, íconos, un anillo de 25 con '
      '7 marcadas y una línea de tiempo. La lámina 5 trae rótulos en inglés: muéstralo como el primer arreglo de la entrega.',
      'Para la entrega: la versión 1 la arma la IA; la nota la da lo que depuran y explican.'],
     'Esquema a presentación', 'Gemini Notebook',
     ('hk-notebook-presentacion.jpg', 'notebook.google.com · Presentación', 'Resultado real en Gemini Notebook: presentación Recepción Unificada de Facturas y Guías, con la primera lámina y las miniaturas de las demás')),

    ('m2t4', 'planilla con fórmulas lista', 'Una planilla con fórmulas, lista para usar y con una trampa',
     'Gemini · modo Tarea', 'Tarea → crea la hoja en tu Drive',
     'la IA arma la planilla; tú compruebas la fórmula sumando a mano.',
     'Crea una hoja de cálculo de Google «Control de facturas (datos ficticios)»: 10 facturas (N°, fecha, proveedor, monto, '
     'estado, vence); un resumen por estado con SUMAR.SI y rangos fijos ($), y el total. Incluye un caso trampa: un estado '
     '«Pendiente » con un espacio al final. Dame el enlace.',
     'los tres totales suman $13.610.000, pero el total general dice $14.560.000. La diferencia es la factura con el espacio: SUMAR.SI no la cuenta.',
     'Fuente: prueba del relator en Gemini, modo Tarea, 03-12-2026.',
     ['Prueba real del 03-12-2026: en modo Chat, Gemini se negó; en modo Tarea creó la hoja en Drive en unos 6 minutos. Facturas '
      'F-1041 a F-1050; la trampa es la F-1047 (Áridos San Antonio Ltda., $950.000, «Pendiente » con espacio).',
      'Prompt completo: «Crea una hoja de cálculo de Google llamada «Taller 2 · Control de facturas (datos ficticios)», lista para '
      'usar, para una constructora. 1) Una tabla con 10 facturas ficticias desde la fila 2 (columnas: N° factura, Fecha, Proveedor, '
      'Tipo, Monto, Estado, Vence). Estados: Pagada, Pendiente, Vencida. Incluye a propósito un caso trampa: una factura cuyo estado '
      'diga «Pendiente » con un espacio al final. 2) Al lado, un resumen con el total por estado usando SUMAR.SI con rangos fijos ($) '
      'y el total general. 3) Una nota en la hoja que diga qué total sale mal por el caso trampa, cómo descubrirlo sumando a mano y '
      'cómo corregirlo. Montos en pesos chilenos sin decimales, con formato de moneda. Dame el enlace.»',
      'Pregunta al chat antes de mostrar la nota: ¿por qué no cuadra? Es la entrega del tema: la fórmula se comprueba, no se cree.'],
     'Planilla con fórmulas', 'Gemini, modo Tarea',
     ('hk-planilla-facturas.jpg', 'docs.google.com/spreadsheets', 'Resultado real: la hoja Control de facturas con el resumen por estado y la nota sobre el caso trampa')),

    ('m3t1', 'fuentes en un clic', 'Que la IA busque las fuentes y te diga quién está detrás',
     'Gemini Notebook · Web','Buscar nuevas fuentes → Fast Research → Importar',
     'tu pregunta real: la IA encuentra fuentes; tú miras quién las publica.',
     'Según las fuentes de este cuaderno, ¿qué prácticas recomiendan para [tu pregunta]? Arma una tabla con: práctica, fuente '
     'y quién la publica. Al final, di qué parte de la pregunta no responden estas fuentes.',
     'las 10 fuentes eran de empresas que venden software de calendario. Y lo dijo: las fuentes no abordan lo de la jefatura y los proveedores.',
     'Fuente: Google (s. f.), «Información sobre Gemini Notebook».',
     ['Prueba real del 03-12-2026: búsqueda «buenas prácticas para organizar una agenda o calendario compartido en oficinas '
      'pequeñas y evitar reuniones cruzadas» con Fast Research: 10 fuentes (OneCal, ClickUp, Bookly, Deskbird, Morgen y otras), todas importadas.',
      'Pregunta completa: «Según las fuentes de este cuaderno, ¿qué prácticas recomiendan para que en una oficina pequeña no se crucen '
      'en la agenda compartida las reuniones de la jefatura con proveedores? Arma una tabla con: práctica, fuente que la recomienda y '
      'quién publica esa fuente. Al final, di qué parte de la pregunta no responden estas fuentes.»',
      'La lección: la IA encuentra rápido, pero casi todo lo que encontró vende algo. Falta una fuente institucional: eso es lo que '
      'piden en la entrega. Con «Mapa mental» del Studio se ve el tema de un vistazo.'],
     'Fuentes en un clic', 'Gemini Notebook',
     ('hk-notebook-buscar.jpg', 'notebook.google.com · Chat', 'Resultado real en Gemini Notebook: respuesta a qué parte de la pregunta no responden las fuentes')),

    ('m3t2', 'radiografía de 3 fuentes', 'Radiografía de tus fuentes: quién, cuándo y con qué interés',
     'Gemini Notebook · Chat', 'Añadir fuentes → Sitios web (pega 3 enlaces)',
     'contrastas lo que levantaste: cada dato de la tabla lleva su cita.',
     'Haz una radiografía de las 3 fuentes: 1) tabla con quién la publica y con qué interés, fecha, a quién va dirigida y qué '
     'recomienda; 2) en qué coinciden; 3) en qué difieren y por qué; 4) síntesis de 5 a 8 líneas con la fuente de cada '
     'afirmación. No agregues nada que no esté en las fuentes.',
     'cada número es una cita: haz clic y se abre el párrafo original destacado. Así se comprueba en segundos.',
     'Fuente: Google (s. f.), «Información sobre Gemini Notebook».',
     ['Prueba real del 03-12-2026 con las 3 fuentes del tema: Oficio Circular 711 (MinCiencia), NIST AI 600-1 y el Centro de '
      'privacidad de las Apps con Gemini, agregadas como «Sitios web».',
      'Resultado: Google traslada la precaución al usuario («no ingresar información confidencial…»); el Gobierno restringe a '
      'herramientas contratadas; NIST propone salvaguardas en la organización. Coinciden en proteger la información sensible y en la '
      'supervisión humana. Difieren por el papel de cada institución.',
      'Muéstralo en vivo: haz clic en una cita y se abre el párrafo de la fuente. Es la evaluación de fuentes de la entrega, hecha en minutos y comprobable.'],
     'Radiografía de fuentes', 'Gemini Notebook',
     ('hk-notebook-radiografia.jpg', 'notebook.google.com · Chat', 'Resultado real en Gemini Notebook: tabla de la radiografía de las tres fuentes, con quién la publica, fecha, a quién va dirigida y qué recomienda')),

    ('m3t3', 'informe a infografía', 'Tu informe, en una infografía que se lee en 30 segundos',
     'Gemini · Canvas', '+ → Más herramientas → Canvas',
     'tu informe para la jefatura, con el mensaje clave en una página.',
     'Convierte mi informe en una infografía de una página para [quién decide], que se entienda en 30 segundos: título con el '
     'mensaje clave, 3 cifras grandes, un gráfico simple, las 2 recomendaciones con responsable y plazo, y la fuente al pie. '
     'Usa solo estos datos: [pega tu informe]',
     'trae un botón «Imprimir / Guardar PDF». Revísala igual: a Marcela Ruiz la rotuló «encargado de turno».',
     'Fuente: Google (s. f.), «Create docs, apps & more with Canvas».',
     ['Prueba real del 03-12-2026 con el informe ficticio de Andrés Vidal (Distribuidora Andes Sur, octubre 2026): 186 despachos, '
      '3 atrasados (9, 15 y 16 de octubre) con 14, 9 y 12 cajas medianas; el resto del mes, entre 25 y 60; consumo de 95 cajas por '
      'semana; reserva mínima de 40 cajas (Andrés Vidal, antes del 30-11) y revisión cada lunes a las 9:00 (Marcela Ruiz, desde el 7-12).',
      'Resultado: título «Los 3 despachos atrasados de octubre ocurrieron en días con menos de 20 cajas medianas en bodega», tres '
      'cifras grandes, barras contra el umbral de 20 y la reserva de 40, plan de acción con responsable y plazo, y la fuente al pie.',
      'Pregunta al chat: ¿cuál es el mensaje clave? Si se entiende en 30 segundos, la infografía cumple.'],
     'Informe a infografía', 'Gemini Canvas',
     ('hk-infografia.jpg', 'gemini.google.com · Canvas', 'Resultado real en Gemini Canvas: infografía con el mensaje clave de los despachos atrasados y tres cifras grandes')),

    ('m3t4', 'semáforo de la información', 'El semáforo de la información de tu área, en una planilla',
     'Gemini · modo Tarea', 'Tarea → crea la hoja en tu Drive',
     'tu mapa de la información: marcas cada tipo y la hoja te dice si puede entrar a una IA.',
     'Crea una hoja de Google «Semáforo de la información del área»: tipo de información, nivel (Público, Interno, '
     'Confidencial), ¿datos personales?, ¿datos de salud?, y una fórmula que diga Rojo, Amarillo o Verde con la regla que '
     'aplica, pintada por color. Llena 8 ejemplos y deja filas vacías.',
     'el color lo pone la fórmula, pero el nivel lo eliges tú. Si dudas, anonimiza o no lo subas.',
     'Fuentes: Google (2026), «Centro de privacidad de las Apps con Gemini»; Ley 21.719 (2024).',
     ['Prueba real del 03-12-2026, en modo Tarea (unos 7 minutos). La hoja trae la pestaña «Semáforo» con listas desplegables '
      '(Nivel; Sí/No), una fórmula SI que da Rojo, Amarillo o Verde y otra que escribe la regla, formato condicional por color, '
      '8 ejemplos y 10 filas vacías listas, y una pestaña «Cómo usar».',
      'Resultado de los ejemplos: licencia médica, planilla de sueldos y cotización con precios negociados, rojo; orden de compra '
      'con RUT, correo del proveedor y notas con nombres de clientes, amarillo; minuta en blanco y manual público, verde. Se probó '
      'una fila nueva, «Planilla de despachos de bodega» (Interno, No, No), y se pintó amarilla sola.',
      'Prompt completo: «Crea una hoja de cálculo de Google llamada «Taller 2 · Semáforo de la información del área (datos '
      'ficticios)»… 1) Una pestaña «Semáforo» con columnas: Tipo de información (su nombre, no su contenido) · Nivel (Público, '
      'Interno, Confidencial) · ¿Tiene datos personales? · ¿Tiene datos de salud? · ¿Puede entrar a una IA gratuita? (fórmula) · '
      'Regla que aplica (fórmula). 2) Si tiene datos de salud o es Confidencial, «Rojo: no entra»; si tiene datos personales o es '
      'Interno, «Amarillo: solo anonimizada»; si es Público y sin datos personales, «Verde: puede entrar». La regla, basada solo en '
      'esto: en Gemini con cuenta personal, revisores humanos pueden leer los chats; la Ley 21.719 trata los datos de salud como '
      'sensibles. 3) Formato condicional. 4) 8 ejemplos y 10 filas vacías. 5) Pestaña «Cómo usar». No inventes leyes, multas ni '
      'artículos. Dame el enlace.»',
      'Es la tabla de la entrega «El mapa de la información de tu cargo», convertida en herramienta del área. Antes, Gemini se '
      'negó dos veces a hacer un «limpiador de datos» en Canvas: también se cuenta.'],
     'Semáforo de la información', 'Gemini, modo Tarea',
     ('hk-semaforo.jpg', 'docs.google.com/spreadsheets', 'Resultado real: la hoja Semáforo de la información del área con cada tipo de información pintado en rojo, amarillo o verde')),
]

HACKS = [(i + 1,) + h for i, h in enumerate(HACKS)]
TOTAL = len(HACKS)
NUMERO = {7: 'siete', 8: 'ocho', 9: 'nueve', 10: 'diez'}


def hack(n, parte=None):
    """El hack n. parte: el bloque del plan donde se muestra (por defecto, el de su tema)."""
    h = HACKS[n - 1]
    extra = ('Se muestra al abrir la sala, en un minuto: es el atajo a la entrega de su tema.',) if parte else ()
    nts = notas(*h[10], *extra)
    return _hack(h[0], TOTAL, parte or B[h[1]], h[:10] + (nts,) + h[11:])


def hacks_de(bloque):
    """Las láminas de hack de un bloque del plan, en orden."""
    return [hack(h[0]) for h in HACKS if B[h[1]] == bloque]


def resumen():
    tarj = ''.join(f'<article class="card hk8 anim" style="--d:{k + 1}"><p class="hk8-n">{h[0]}</p><div class="hk8-txt"><p class="hk8-t">{h[11]}</p><p class="hk8-h">{h[12]}</p></div></article>'
                   for k, h in enumerate(HACKS))
    palabra = NUMERO.get(TOTAL, str(TOTAL))
    return f'''<section class="slide hack" data-titulo="Tus {palabra} hacks" data-parte="{B['ci']}">
  <header class="cab"><p class="kicker"><span class="hack-chip">⚡ Hacks de IA</span> para llevar</p><h1>Tus {palabra} hacks para mañana</h1></header>
  <div class="grid-3 hk8-grid crece">{tarj}</div>
  <div class="chat anim" style="--d:9"><svg class="i"><use href="#i-message-circle"/></svg><span>¿Cuál vas a probar primero? Escribe su número en el chat.</span></div>
  {notas('Repaso de los ocho hacks, uno por tema: cada uno es el atajo a su entrega. Todos se probaron el 03-12-2026 con datos ficticios: Canvas, habilidades y modo Tarea en Gemini, y Gemini Notebook para presentaciones y fuentes.',
         'Recuerda los dos aprendizajes de la prueba: las habilidades y las planillas piden el modo Tarea, y todo resultado se revisa (rótulos en inglés, un «encargado» que era Marcela, una suma que no cuadra).',
         'Pide en el chat el número del que van a probar primero y comenta el más votado.')}
</section>'''
