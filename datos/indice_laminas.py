"""Índice de las láminas del Taller 2: contenido y propósito de cada una (versión 3, 03-12-2026).

    python datos/indice_laminas.py      # deja salida/indice-laminas.html (para el Doc de Drive) y salida/indice-laminas.json

Lo lee el artifact «Revisión de láminas · Taller 2». Los títulos y bloques salen de index.html; el contenido y el
propósito se escriben aquí, a mano.
"""
import html, json, re, pathlib

AQUI = pathlib.Path(__file__).resolve().parent.parent

BLOQUES = {
    'Apertura': '11 min', 'M2 · Tema 1': '9 min', 'M2 · Tema 2': '9 min', 'M2 · Tema 3': '9 min', 'M2 · Tema 4': '8 min',
    'Salas 1': '63 min', 'Plenaria 1': '4 min', 'Receso': '20 min', 'M3 · Tema 1': '9 min', 'M3 · Tema 2': '8 min',
    'M3 · Tema 3': '10 min', 'M3 · Tema 4': '8 min', 'Salas 2': '63 min', 'Plenaria 2': '4 min', 'Cierre': '5 min',
}

ACT = 'Actividad {n} de 8: lo que se entrega, cómo se evalúa y la captura de su plantilla guiada (clic para abrirla); se hace en la sala.'
ACT_P = 'Mostrar la actividad del tema justo después de verlo, para que en la sala sepan qué hacer.'
HACK = 'con el prompt, la captura del resultado real y el botón «Abrir la demostración» (solo con la cuenta del relator).'

# n: (contenido, propósito)
L = {
 1: ('Logo de Empoderatech animado, título del curso, taller 2, fecha y hora.',
     'Lámina de espera y bienvenida mientras entran.'),
 2: ('Portada: Redactar e investigar con IA, curso y relator.',
     'Situar el taller (módulos 2 y 3).'),
 3: ('El equipo con foto, nombre y cargo, entrando de a uno; saludo en el chat.',
     'Presentar a quién recurrir y lograr la primera participación.'),
 4: ('Gancho: respuesta real de Gemini sobre el ascensor del centro médico y votación «¿Qué le dijeron a la IA?».',
     'Despertar la curiosidad por cómo el pedido cambia la respuesta.'),
 5: ('Mapa del curso: 6 módulos; hoy, 2 y 3.',
     'Ubicar al grupo en el curso.'),
 6: ('La ruta de hoy con tiempos: apertura, módulo 2, salas, receso, módulo 3, salas y cierre.',
     'Dar la agenda de las 4 horas.'),
 7: ('Las 8 actividades de hoy, 4 por módulo, y cómo trabajamos: cuatro temas, una sala de 60 minutos y plenaria, dos veces.',
     'Dejar claro el producto de la jornada.'),
 8: ('El método en pasos: abres la plantilla guiada, sigues los pasos con el prompt listo, descargas y subes al aula.',
     'Que sepan cómo se trabaja cada actividad antes de empezar.'),
 9: ('Las herramientas de hoy en tres grupos, con logos que se abren al clic; demostramos con Gemini y Gemini Notebook.',
     'Tener las herramientas a mano y saber cuál usa cada uno (pregunta al chat).'),
 10: ('Portadilla tema 5 con la pregunta «¿Le escribes igual a tu jefatura que a un proveedor?» y logos de Gemini, Documentos y Gmail.',
      'Abrir el tema con una pregunta al chat.'),
 11: ('Siete decisiones antes de escribir, en pestañas con ejemplo: propósito, lector, registro y tono, lo importante primero, acción y plazo, canal y extensión, preguntas del lector.',
      'Entregar el concepto central: decidir antes de pedir el texto.'),
 12: ('Combinador: un mismo hecho (OC 4512) para 4 lectores por 3 canales = 12 versiones ficticias, con el prompt que se arma solo.',
      'Mostrar en vivo cómo cambia el texto según lector y canal; el público elige la combinación.'),
 13: ('Micrófono abierto: «¿Qué truco usas tú para que la IA escriba como tú?», con ideas de ejemplo.',
      'Dar la palabra al grupo y recoger sus prácticas.'),
 14: ('Escribir con IA en cada herramienta: Gemini Canvas, Claude, ChatGPT, Gemini en Documentos y Gmail, con logos que se abren.',
      'Mostrar dónde se escribe con IA en el día a día.'),
 15: ('Hack 1 (Gemini Canvas): de tus notas a la minuta y el correo, ' + HACK,
      'Atajo para la actividad 1.'),
 16: (ACT.format(n=1), ACT_P),
 17: ('Portadilla «Prompting (segunda parte)» con un prompt que se arma pieza por pieza (rol, tarea, contexto, formato, restricciones, ejemplos).',
      'Abrir el tema retomando el prompt del taller 1.'),
 18: ('Ocho técnicas en pestañas, cada una con su prompt: etiquetas, molde de respuesta, plantilla con corchetes, trabajar con tu documento, que te pregunte antes, revisa tu borrador, analiza antes de concluir y dale el porqué.',
      'Enseñar técnicas que hacen el prompt confiable y repetible.'),
 19: ('Restricciones precisas en 5 pestañas, de vago a preciso: extensión y formato, tono, datos y fuentes («si usas internet, dame el enlace»), cuando falta información, menos sesgo.',
      'Dar ejemplos concretos de restricciones que producen salidas útiles.'),
 20: ('Contra el reloj: «¿Qué técnica es?», tres prompts para reconocer la técnica.',
      'Comprobar que se entendieron las técnicas.'),
 21: ('Hack 2 (Habilidades de Gemini): tu plantilla convertida en asistente propio, ' + HACK,
      'Atajo para la actividad 2.'),
 22: (ACT.format(n=2), ACT_P),
 23: ('Portadilla en negro con láminas que se apilan y la pregunta «¿Qué hace que una presentación te aburra?».',
      'Abrir el tema con una pregunta al chat.'),
 24: ('Cinco técnicas para crear una presentación con IA: esquema primero, dale tu documento, pedido completo, imágenes y notas en el mismo pedido, ajusta por lámina; y el pedido completo en una línea.',
      'Enseñar a pedir una presentación que sirva.'),
 25: ('Comparación de herramientas al 03-12-2026: qué trae gratis cada una, qué entrega y a qué exporta.',
      'Elegir herramienta sin pagar.'),
 26: ('Cuatro rutas para automatizar del documento a las láminas con imágenes (Gemini Canvas, Gemini Notebook, Gamma, Claude con Napkin).',
      'Mostrar flujos completos, no solo una herramienta.'),
 27: ('Hack 3 (Gemini Notebook, Studio): tu esquema de seis láminas convertido en presentación, ' + HACK,
      'Atajo para la actividad 3.'),
 28: (ACT.format(n=3), ACT_P),
 29: ('Portadilla con una fórmula que se escribe sobre celdas: «Que la IA lea, cree y explique tu planilla; tú compruebas».',
      'Abrir el tema.'),
 30: ('Las IA que leen tu planilla y algunas que la crean: ChatGPT, Claude, Gemini y las de dentro de la planilla, con límites gratis.',
      'Saber qué herramienta usar con una planilla.'),
 31: ('Cinco formas de darle tu archivo a la IA, en pestañas con ejemplo y cuidado: adjunto, enlace, conector, MCP y extensión.',
      'Entender cómo llega el archivo a la IA y qué riesgo trae cada forma.'),
 32: ('Hack 4 (Gemini, modo Tarea): planilla con fórmulas y una trampa, ' + HACK,
      'Atajo para la actividad 4 y recordatorio de comprobar a mano.'),
 33: (ACT.format(n=4), ACT_P),
 34: ('Misión de la sala 1: las cuatro actividades del módulo 2, cada una en una línea.',
      'Dar la consigna de la sala.'),
 35: ('«Así se hace una entrega, en vivo»: demostración de 3 minutos con la actividad 1.',
      'Modelar una entrega completa antes de que trabajen solos.'),
 36: ('«Abre tus plantillas»: enlace, QR y ruta para subir en el aula.',
      'Dar acceso a las plantillas antes de abrir las salas.'),
 37: ('«A trabajar: módulo 2»: las 4 actividades y cuenta regresiva de 60 minutos.',
      'Lámina a la vista durante la sala.'),
 38: ('Plenaria 1: una pregunta por actividad del módulo 2.',
      'Compartir hallazgos.'),
 39: ('Receso con cuenta regresiva de 20 minutos.',
      'Pausa.'),
 40: ('Portadilla con radar: «¿Dónde buscas primero cuando necesitas averiguar algo?».',
      'Abrir el módulo 3 con una pregunta al chat.'),
 41: ('Un chatbot no es un buscador: cómo trabaja cada uno, y el chatbot que busca y cita (que igual puede leer mal la fuente).',
      'Advertir que el chatbot no consulta la web por defecto.'),
 42: ('Investigación profunda al 03-12-2026: Gemini, ChatGPT, Gemini Notebook, Perplexity, Modo IA de Google y Claude, con su costo.',
      'Conocer las herramientas que leen por ti y sus límites gratis.'),
 43: ('Cuatro tipos de herramientas según cómo usan las fuentes, con su nivel de confianza.',
      'Elegir herramienta según cuánto se puede confiar en sus fuentes.'),
 44: ('Votación: «Te piden lo esencial de la Ley 21.719 para mañana. ¿Qué haces?».',
      'Practicar la decisión de cómo investigar.'),
 45: ('Hack 5 (Gemini Notebook, Web): la IA busca fuentes y dice quién está detrás, ' + HACK,
      'Atajo para la actividad 5.'),
 46: (ACT.format(n=5), ACT_P),
 47: ('Portadilla: «Si tres páginas dicen lo mismo, ¿ya está comprobado?».',
      'Abrir el tema.'),
 48: ('Valida cada fuente: tres preguntas (quién, cuándo, en qué se apoya), lectura lateral (SIFT) y cinco prompts para verificar.',
      'Dar un método y prompts para validar fuentes.'),
 49: ('«¿Cuánto se equivoca la IA con las fuentes?»: adivinar el porcentaje con datos de estudios (Tow Center, EBU y un estudio con documentos propios).',
      'Mostrar con datos por qué se verifica.'),
 50: ('Hack 6 (Gemini Notebook, Chat): radiografía de tus fuentes, ' + HACK,
      'Atajo para la actividad 6.'),
 51: (ACT.format(n=6), ACT_P),
 52: ('Portadilla: «Tu jefatura tiene dos minutos: ¿qué debería leer primero?».',
      'Abrir el tema.'),
 53: ('Seis formatos para ordenar información, en pestañas con cuándo usarlo y su esqueleto: informe ejecutivo, minuta, memo, tabla comparativa, problema y solución, preguntas frecuentes.',
      'Elegir el formato según quién lee.'),
 54: ('Qué herramienta para cada formato y en qué se diferencian.',
      'Unir formato con herramienta.'),
 55: ('Flujo de trabajo para investigar en 6 pasos (panorama, eliges, analizas, redactas, visualizas, revisas) y dos flujos cortos para presentar y para planillas.',
      'Mostrar cómo combinar herramientas en un flujo.'),
 56: ('Visualiza tus datos: Artifacts de Claude, Canvas de Gemini, ChatGPT y Looker Studio, con el prompt y un boceto del tablero (no es resultado de IA).',
      'Mostrar que la IA puede convertir datos en un tablero.'),
 57: ('Hack 7 (Gemini Canvas): tu informe en una infografía, ' + HACK,
      'Atajo para la actividad 7.'),
 58: (ACT.format(n=7), ACT_P),
 59: ('Portadilla: «¿Qué nunca pegarías en un chat de IA?».',
      'Abrir el tema.'),
 60: ('Políticas de privacidad al 03-12-2026: si entrena con tus chats, si los lee una persona y cuánto se guarda, por herramienta.',
      'Conocer qué hace cada herramienta con lo que escribes.'),
 61: ('Contra el reloj: «Privacidad: ¿mito o realidad?».',
      'Derribar creencias comunes sobre privacidad.'),
 62: ('Interactiva «¿Puede entrar a la IA?»: cajas por tipo de información, con votación.',
      'Practicar la clasificación de la información.'),
 63: ('Las reglas en Chile, hoy: Ley 19.628 vigente, Ley 21.719 desde el 15-10-2027 y las reglas de tu empresa.',
      'Dar el marco legal.'),
 64: ('Hack 8 (Gemini, modo Tarea): el semáforo de la información de tu área, ' + HACK,
      'Atajo para la actividad 8.'),
 65: (ACT.format(n=8), ACT_P),
 66: ('Misión de la sala 2: las cuatro actividades del módulo 3.',
      'Dar la consigna de la sala.'),
 67: ('«Así se hace una entrega, en vivo»: demostración de 3 minutos con la actividad 5.',
      'Modelar la entrega.'),
 68: ('«Abre tus plantillas» del módulo 3: enlace, QR y ruta en el aula.',
      'Dar acceso a las plantillas.'),
 69: ('«A trabajar: módulo 3»: las 4 actividades y cuenta regresiva de 60 minutos.',
      'Lámina a la vista durante la sala.'),
 70: ('Plenaria 2: una pregunta por actividad del módulo 3.',
      'Compartir hallazgos.'),
 71: ('Lo que aprendimos hoy: ocho temas en ocho líneas y una pregunta abierta.',
      'Repasar y abrir la conversación final.'),
 72: ('Lo que nos llevamos: tres ideas y el encargo para el próximo taller.',
      'Cerrar con ideas clave y encargo.'),
 73: ('«¡Gracias!» con letras animadas, caras del equipo, logo y fecha del taller 3.',
      'Despedida.'),
 74: ('Referencias en APA 7 (1 de 4).', 'Respaldo de las fuentes.'),
 75: ('Referencias en APA 7 (2 de 4).', 'Respaldo de las fuentes.'),
 76: ('Referencias en APA 7 (3 de 4).', 'Respaldo de las fuentes.'),
 77: ('Referencias en APA 7 (4 de 4).', 'Respaldo de las fuentes.'),
}


def corto(parte):
    """«M2 · Tema 1 · Redacción…» → «M2 · Tema 1»; «Salas 1 · Entregas…» → «Salas 1»."""
    m = re.match(r'(M[23] · Tema \d)', parte)
    if m:
        return m.group(1)
    return parte.split(' · ')[0]


def laminas():
    src = (AQUI / 'index.html').read_text(encoding='utf-8')
    main = src[src.index('<main'):src.index('</main>')]
    out = []
    for i, (attrs, body) in enumerate(re.findall(r'<section\b([^>]*)>(.*?)</section>', main, re.S), 1):
        parte = re.search(r'data-parte="([^"]*)"', attrs)
        parte = html.unescape(parte.group(1)) if parte else ''
        h = re.search(r'<h[12][^>]*>(.*?)</h[12]>', body, re.S)
        titulo = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h.group(1)))).strip() if h else ''
        if re.fullmatch(r'(\S )+\S', titulo):  # título con letras sueltas (p. ej. «¡Gracias!» animado)
            titulo = titulo.replace(' ', '')
        b = corto(parte)
        c, p = L[i]
        out.append({'n': i, 'bloque': b, 'parte': parte, 'min': BLOQUES.get(b, ''), 'titulo': titulo, 'contenido': c, 'proposito': p})
    return out


def doc_html(ls):
    e = html.escape
    filas, actual = [], None
    for l in ls:
        if l['parte'] != actual:
            if actual is not None:
                filas.append('</table>')
            actual = l['parte']
            filas.append(f"<h2>{e(l['parte'])} <span style='font-weight:normal;color:#666'>· {e(l['min'])}</span></h2>")
            filas.append("<table border='1' cellpadding='6' style='border-collapse:collapse;width:100%'>"
                         "<tr style='background:#EEF3FA'><th style='width:7%'>N.º</th><th style='width:23%'>Lámina</th>"
                         "<th style='width:35%'>Contenido</th><th style='width:35%'>Propósito</th></tr>")
        filas.append(f"<tr><td>{l['n']}</td><td><b>{e(l['titulo'])}</b></td><td>{e(l['contenido'])}</td><td>{e(l['proposito'])}</td></tr>")
    filas.append('</table>')
    return ("<html><head><meta charset='utf-8'></head><body style='font-family:Arial'>"
            "<h1>Taller 2 · Índice de láminas</h1>"
            "<p>Redactar e investigar con IA · Módulos 2 y 3 · lunes 7-12-2026, 18:00 a 22:00 · 77 láminas. "
            "Cada fila: número, título, qué muestra y para qué está. Edita aquí lo que quieras cambiar.</p>"
            "<p>Presentación: https://clase-2-lac.vercel.app · Plantillas: https://clase-2-lac.vercel.app/plantillas/</p>"
            + ''.join(filas) + "</body></html>")


if __name__ == '__main__':
    ls = laminas()
    (AQUI / 'salida').mkdir(exist_ok=True)
    (AQUI / 'salida' / 'indice-laminas.html').write_text(doc_html(ls), encoding='utf-8')
    (AQUI / 'salida' / 'indice-laminas.json').write_text(json.dumps(ls, ensure_ascii=False, indent=1), encoding='utf-8')
    for l in ls:
        print(l['n'], l['bloque'], '|', l['parte'][:30], '|', l['titulo'][:50])
