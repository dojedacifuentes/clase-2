"""Índice de las láminas del Taller 2: contenido y propósito de cada una (03-12-2026).

    python datos/indice_laminas.py      # deja salida/indice-laminas.html (para el Doc de Drive) y salida/indice-laminas.json

Lo lee el artifact «Revisión de láminas · Taller 2». Los títulos y bloques salen de index.html; el contenido y el
propósito se escriben aquí, a mano.
"""
import html, json, re, pathlib

AQUI = pathlib.Path(__file__).resolve().parent.parent

BLOQUES = {
    'Apertura': '10 min', 'M2 · Tema 1': '10 min', 'M2 · Tema 2': '10 min', 'M2 · Tema 3': '10 min', 'M2 · Tema 4': '10 min',
    'Salas 1': '60 min', 'Plenaria 1': '5 min', 'Receso': '15 min', 'M3 · Tema 1': '10 min', 'M3 · Tema 2': '10 min',
    'M3 · Tema 3': '10 min', 'M3 · Tema 4': '10 min', 'Salas 2': '60 min', 'Plenaria 2': '5 min', 'Cierre': '5 min',
}

# n: (contenido, propósito)
L = {
 1: ('Título del taller, curso, relator y aviso «Esta sesión se graba».',
     'Abrir la sesión, situar el taller (módulos 2 y 3) y avisar la grabación.'),
 2: ('Fotos y roles del equipo: Natalia y Liss (coordinación), Kervy y Luis (facilitación), Anyeli (administrativo).',
     'Presentar a quién recurrir y lograr la primera participación: saludar en el chat con nombre y cargo.'),
 3: ('Pregunta «¿Qué entrega te costó más y cómo la resolviste?» y el encargo del taller 1.',
     'Retomar el encargo del taller 1 y conectar lo aprendido (pedir, ajustar, validar) con lo de hoy.'),
 4: ('Borrador de correo de Camila al Sr. Vera, con votación en el chat «¿Lo enviarías?».',
     'Gancho: mostrar que un texto de IA que «suena bien» puede traer errores; despierta la necesidad de revisar.'),
 5: ('Mapa interactivo del curso: 6 módulos con sus aprendizajes esperados y sus entregas; hoy, módulos 2 y 3.',
     'Ubicar al grupo en el curso: qué ya hicieron, qué toca hoy y qué viene.'),
 6: ('Ruta de hoy con tiempos: apertura, módulo 2 (temas, salas, plenaria), receso, módulo 3, cierre.',
     'Dar la agenda de las 4 horas para que cada uno se organice.'),
 7: ('Las 8 entregas de hoy (4 por módulo) y las reglas: rúbrica, dónde se suben, plazo de revisión, datos ficticios.',
     'Dejar claro el producto de la jornada: salir con las 8 entregas listas para subir.'),
 8: ('«Abre Gemini» con enlace y QR; vale ChatGPT o Claude; 👍 en el chat.',
     'Asegurar que todos tengan la herramienta abierta antes de empezar los temas.'),
 9: ('Portadilla AE 5 con la pregunta «¿Le escribes igual a tu jefatura que a un proveedor?».',
     'Abrir el tema 1 con una pregunta al chat antes de explicar.'),
 10: ('Tres decisiones antes de escribir: audiencia, registro y tono; y los tres géneros (correo, minuta, informe).',
      'Entregar el concepto central del tema: decidir para quién y cómo antes de pedir el texto.'),
 11: ('Interactiva: las mismas notas de Camila reescritas para tres audiencias (clic en quién lee).',
      'Mostrar en vivo cómo cambia un texto según la audiencia; ejemplo del curso, ficticio.'),
 12: ('Entrega M2-T1 «Un texto de tu semana, revisado antes de enviarlo»: qué se entrega, rúbrica y dónde se sube.',
      'Conectar el tema con su práctica evaluada en el aula.'),
 13: ('Portadilla AE 6 con la pregunta «Si le pides lo mismo dos veces, ¿te responde lo mismo?».',
      'Abrir el tema 2 con una pregunta al chat.'),
 14: ('Tres técnicas: ejemplos, restricciones y encadenamiento de pasos, cada una con un ejemplo.',
      'Enseñar las técnicas que hacen un prompt confiable y repetible.'),
 15: ('Tarjetas que giran: «¿Qué técnica es?», con votación en el chat antes de girar.',
      'Practicar el reconocimiento de las técnicas y comprobar que se entendieron.'),
 16: ('Entrega M2-T2 «Tu plantilla, versión 1 y versión 2».',
      'Conectar el tema con su práctica evaluada.'),
 17: ('Portadilla AE 7 con la pregunta «¿Qué hace que una presentación te aburra?».',
      'Abrir el tema 3 con una pregunta al chat.'),
 18: ('«El tema no es el mensaje»: ejemplos de tema contra mensaje clave (una oración con verbo).',
      'Enseñar a definir el mensaje y la audiencia antes de abrir una herramienta.'),
 19: ('Interactiva «Depura la lámina»: un primer borrador de Camila y su versión depurada.',
      'Practicar la depuración: sacar lo que no apoya el mensaje y lo que no tiene respaldo.'),
 20: ('Entrega M2-T3 «Depura una presentación de tu trabajo».',
      'Conectar el tema con su práctica evaluada.'),
 21: ('Portadilla AE 8 con la pregunta «¿Cómo sabes que una suma de tu planilla está bien?».',
      'Abrir el tema 4 con una pregunta al chat.'),
 22: ('«La IA no ve tu planilla: descríbela»: programa, separador, columnas y filas, dónde va, datos sucios.',
      'Enseñar qué datos darle a la IA para que proponga la fórmula correcta.'),
 23: ('Interactiva «El error que no avisa»: SUMAR.SI en la bodega de Andrés con un dato sucio.',
      'Mostrar que una fórmula puede dar un resultado errado sin avisar, y que se comprueba a mano.'),
 24: ('Entrega M2-T4 «Una fórmula para tu planilla, comprobada».',
      'Conectar el tema con su práctica evaluada.'),
 25: ('Misión de la sala 1: las cuatro entregas del módulo 2, cada una en una línea.',
      'Dar la consigna de la hora de sala.'),
 26: ('«Así se hace una entrega, en vivo»: los pasos para completar una plantilla, con demostración de 3 minutos.',
      'Modelar una entrega completa antes de que trabajen solos.'),
 27: ('Hack 1 (Gemini Canvas): de notas a minuta y correo; prompt y captura real del resultado.',
      'Atajo para la entrega del tema 1.'),
 28: ('Hack 2 (Habilidades de Gemini): la plantilla convertida en asistente propio; prompt y resultado real.',
      'Atajo para la entrega del tema 2.'),
 29: ('Hack 3 (Gemini Notebook, Studio): esquema de 6 láminas convertido en presentación.',
      'Atajo para la entrega del tema 3.'),
 30: ('Hack 4 (Gemini modo Tarea): planilla de facturas con fórmulas y una trampa (espacio en «Pendiente»).',
      'Atajo para la entrega del tema 4 y recordatorio de comprobar a mano.'),
 31: ('«Abre tus plantillas»: enlace y QR a las plantillas, y la ruta para subir en el aula.',
      'Dar acceso a las plantillas guiadas antes de abrir las salas.'),
 32: ('«A trabajar: módulo 2»: las 4 entregas, cuenta regresiva de 50 minutos y cómo pedir ayuda.',
      'Lámina que queda a la vista durante la sala, con el tiempo.'),
 33: ('Plenaria 1: cuatro preguntas, una por entrega.',
      'Compartir hallazgos de las salas y conectarlos con la rúbrica.'),
 34: ('Receso de 15 minutos con cuenta regresiva y lo que viene al volver.',
      'Pausa con hora de regreso visible.'),
 35: ('Portadilla AE 9 con la pregunta «¿Dónde buscas primero cuando necesitas averiguar algo?».',
      'Abrir el módulo 3 con una pregunta al chat.'),
 36: ('Tres tipos de herramientas: buscador con citas, asistente sobre tus fuentes, asistente general.',
      'Enseñar a elegir la herramienta según el punto de la investigación.'),
 37: ('Votación A, B o C: «¿Qué le sirve más a Rosa?».',
      'Aplicar la clasificación a un caso y comprobar comprensión.'),
 38: ('Entrega M3-T1 «Una pregunta real de tu cargo».',
      'Conectar el tema con su práctica evaluada.'),
 39: ('Portadilla AE 10 con la pregunta «Si tres páginas dicen lo mismo, ¿ya está comprobado?».',
      'Abrir el tema 2 del módulo 3 con una pregunta al chat.'),
 40: ('Tres preguntas a cada fuente: autoría, fecha y respaldo.',
      'Entregar los criterios de confiabilidad que se usan en la entrega.'),
 41: ('Votación contra el reloj: «¿Qué tan confiable es esta fuente?» (alta, media o baja), tres fuentes.',
      'Practicar los criterios con casos rápidos.'),
 42: ('Entrega M3-T2 «Contrasta lo que levantaste en tu trabajo».',
      'Conectar el tema con su práctica evaluada.'),
 43: ('Portadilla AE 11 con la pregunta «Tu jefatura tiene dos minutos: ¿qué debería leer primero?».',
      'Abrir el tema 3 del módulo 3 con una pregunta al chat.'),
 44: ('Estructura del informe breve: mensajes clave, hallazgos, recomendaciones y referencias.',
      'Dar el esqueleto del informe que piden en la entrega.'),
 45: ('Citar en APA 7: una página web, una ley chilena y un chat de IA, con cita en el texto.',
      'Resolver cómo citar los tres tipos de fuente más usados en la entrega.'),
 46: ('Entrega M3-T3 «Un informe breve para tu jefatura».',
      'Conectar el tema con su práctica evaluada.'),
 47: ('Portadilla AE 12 con la pregunta «¿Qué nunca pegarías en un chat de IA?».',
      'Abrir el tema de privacidad con una pregunta al chat.'),
 48: ('Interactiva «¿Puede entrar a la IA?»: tarjetas de información para clasificar en público, interno o confidencial.',
      'Practicar la clasificación de la información antes de usar una IA.'),
 49: ('Las reglas en Chile: Ley 19.628 vigente, Ley 21.719 desde el 15-10-2027, y las políticas de la empresa.',
      'Dar el marco legal y laboral que respalda la clasificación.'),
 50: ('Entrega M3-T4 «El mapa de la información de tu cargo».',
      'Conectar el tema con su práctica evaluada.'),
 51: ('Misión de la sala 2: las cuatro entregas del módulo 3.',
      'Dar la consigna de la segunda hora de sala.'),
 52: ('«Así se hace una entrega, en vivo» del módulo 3 (pregunta real de tu cargo).',
      'Modelar una entrega antes de abrir las salas.'),
 53: ('Hack 5 (Gemini Notebook, Fast Research): la IA busca fuentes y muestra quién está detrás.',
      'Atajo para la entrega M3-T1.'),
 54: ('Hack 6 (Gemini Notebook, chat): radiografía de 3 fuentes con autoría, fecha e interés.',
      'Atajo para la entrega M3-T2.'),
 55: ('Hack 7 (Gemini Canvas): el informe convertido en una infografía de una página.',
      'Atajo para la entrega M3-T3.'),
 56: ('Hack 8 (Gemini modo Tarea): planilla semáforo de la información del área.',
      'Atajo para la entrega M3-T4.'),
 57: ('«Abre tus plantillas» del módulo 3: enlace, QR y ruta en el aula.',
      'Dar acceso a las plantillas antes de abrir las salas.'),
 58: ('«A trabajar: módulo 3»: las 4 entregas y cuenta regresiva de 50 minutos.',
      'Lámina que queda a la vista durante la sala.'),
 59: ('Plenaria 2: cuatro preguntas, una por entrega del módulo 3.',
      'Compartir hallazgos y conectarlos con la rúbrica.'),
 60: ('Lo que nos llevamos: tres ideas y el encargo para el próximo taller.',
      'Cerrar con las ideas clave y dejar el encargo que abre el taller 3.'),
 61: ('Los ocho hacks en una lámina, con su herramienta.',
      'Repaso para llevar: un atajo por entrega.'),
 62: ('Ticket de salida: dos preguntas para responder en el chat.',
      'Recoger qué costó y qué usarán mañana; insumo para ajustar el próximo taller.'),
 63: ('Agradecimiento con cita de Kranzberg (1986).',
      'Despedida.'),
 64: ('Referencias en APA 7 (1 de 3).', 'Respaldo de las fuentes citadas en la clase.'),
 65: ('Referencias en APA 7 (2 de 3).', 'Respaldo de las fuentes citadas en la clase.'),
 66: ('Referencias en APA 7 (3 de 3).', 'Respaldo de las fuentes citadas en la clase.'),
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
            "<p>Redactar e investigar con IA · Módulos 2 y 3 · lunes 7-12-2026, 18:00 a 22:00 · 66 láminas. "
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
