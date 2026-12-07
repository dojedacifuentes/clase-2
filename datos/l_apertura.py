# -*- coding: utf-8 -*-
"""Apertura del taller 2 (15 min): portada, equipo, encargo, gancho, curso, objetivos, aprendizajes, ruta y reglas."""
from comunes import B, c1, ico, notas, ENTREGAS

P = B['ap']


def portada():
    s = c1(1)
    s = s.replace('<p class="kicker anim">Taller 1 · Módulo 1</p>', '<p class="kicker anim">Taller 2 · Módulos 2 y 3</p>')
    s = s.replace('>IA generativa y prompt básico</h1>', '>Redactar e investigar con IA</h1>')
    s = s.replace('Cómo pedirle bien a la IA, ajustar lo que entrega y revisarlo antes de usarlo',
                  'Textos, presentaciones, planillas e informes con IA, revisados antes de usarlos')
    nueva = notas(
        'Bienvenida. Avisa que la sesión se graba y para qué se usa la grabación.',
        'Hoy son 4 horas: los ocho temas de los módulos 2 y 3, y sus ocho entregas en el aula. Pide que tengan el chat a mano.',
        '<b>Logo:</b> al llegar a la portada se enciende solo. Para dar la bienvenida, haz clic en el logo de arriba o en el del video (o presiona E).')
    i = s.index('<aside class="notas">')
    j = s.index('</aside>', i) + len('</aside>')
    return s[:i] + nueva + s[j:]


def encargo():
    return f'''<section class="slide" data-titulo="El encargo del taller 1" data-parte="{P}">
  <header class="cab"><p class="kicker">Para partir · Lo que quedó del taller 1</p><h1>¿Qué entrega te costó más y cómo la resolviste?</h1></header>
  <div class="crece centro">
    <div class="ticket anim" style="--d:1"><span class="ticket-ico">📝</span><div><p class="ticket-et">El encargo del taller 1</p><p class="ticket-q">Terminar y subir al aula las cuatro entregas del módulo 1.</p></div></div>
    <div class="chat anim" style="--d:2">{ico('message-circle')}<span>Escribe en el chat cuál te costó más. Dos o tres personas nos cuentan cómo la resolvieron.</span></div>
  </div>
  {notas('Así cerró el taller 1: «El próximo taller parte con esta pregunta». Pide respuestas en el chat y escoge dos o tres personas al azar.',
         'Conecta con hoy: en los módulos 2 y 3 vuelve todo lo del módulo 1 (pedir bien, ajustar y validar), ahora para escribir, presentar, calcular e investigar.',
         'Si alguien no ha subido sus entregas del módulo 1, recuérdale que siguen abiertas en el aula.')}
</section>'''


def gancho():
    return f'''<section class="slide" data-titulo="¿Lo enviarías?" data-parte="{P}" data-pie="no">
  <div class="split">
    <figure class="media alta hud anim"><img src="img/gancho-camila.jpg" alt="Camila, asistente administrativa, escribe sus notas junto al notebook"></figure>
    <div class="col">
      <p class="kicker anim">Para partir · Vota en el chat</p>
      <h1 class="anim" style="--d:1">¿Lo enviarías?</h1>
      <div class="borrador anim" style="--d:2">
        <p class="bo-cab"><span>{ico('mail')}Para: Sr. Vera, proveedor de fierro</span><span class="bo-tag">Primer borrador</span></p>
        <p class="bo-txt">Hola Sr. Vera, gracias por la reunión del jueves. Como conversamos, a partir del lunes ustedes despacharán a las 8:00 y nos enviarán el calendario de noviembre esta semana. A fin de mes revisaremos si los atrasos se repiten…</p>
      </div>
      <div class="chat anim" style="--d:3">{ico('message-circle')}<span>👍 lo envío tal cual · 👎 lo corrijo. ¿Qué le cambiarías?</span></div>
      <button class="btn anim" style="--d:4" type="button" data-popup="gancho">{ico('eye')}<span>Ver lo que hay que corregir</span></button>
      <p class="credito">Borrador de ejemplo del curso, con datos ficticios.</p>
    </div>
  </div>
  {notas('Camila (ficticia) tomó notas de una reunión con el Sr. Vera, proveedor de fierro de la constructora: dos entregas llegaron un día tarde y él se comprometió a despachar a las 8:00 y a mandar el calendario de noviembre.',
         'Lee el borrador en voz alta. Pide 👍 o 👎 en el chat y que digan qué le cambiarían. Después abre la ventana.',
         'La idea que deja: un texto bien escrito no es un texto listo. Hoy escribimos con IA pensando en quién lee, y revisamos antes de enviar. El borrador es el «primer borrador» de la práctica autoevaluada «Una reunión, tres textos» del curso.')}
</section>'''


POP_GANCHO = '''<template id="pop-gancho"><p class="kicker">Lo que hay que corregir</p><h3 id="popupTitulo">Bien escrito, pero todavía no se envía</h3><p><b>Inventa datos:</b> «a partir del lunes» y «esta semana» no estaban en las notas de Camila.</p><p><b>Registro:</b> «Hola» para alguien a quien trata de usted. Mejor: «Estimado Sr. Vera:».</p><p><b>Tono:</b> «si los atrasos se repiten» suena a reclamo, justo cuando quiere cuidar la relación.</p><p>Hoy aprendemos a pedir el texto para quien lo lee y a revisarlo antes de enviarlo.</p></template>'''


def donde():
    s = c1(4)
    s = s.replace('<li class="activo"><span class="mod-n">1</span><p>Introducción a la IA generativa y prompt básico</p><span class="aqui">Estás aquí</span></li>',
                  '<li><span class="mod-n">1</span><p>Introducción a la IA generativa y prompt básico</p></li>')
    s = s.replace('<li><span class="mod-n">2</span><p>Comunicación y redacción profesional</p></li>',
                  '<li class="activo"><span class="mod-n">2</span><p>Comunicación y redacción profesional</p><span class="aqui">Hoy</span></li>')
    s = s.replace('<li><span class="mod-n">3</span><p>Investigación y análisis de información</p></li>',
                  '<li class="activo"><span class="mod-n">3</span><p>Investigación y análisis de información</p><span class="aqui">Hoy</span></li>')
    i = s.index('<article class="card modulo')
    j = s.index('</article>', i) + len('</article>')
    temas = ''.join(f'<li class="hoy"><span class="tema-n">{m}.{t}</span><p>{n}</p></li>' for m, t, n, _ in ENTREGAS)
    tarjeta = f'''<article class="card modulo anim" style="--d:2">
        <p class="mini-et">Hoy · Módulos 2 y 3</p>
        <h2>Comunicar e investigar con IA</h2>
        <p class="pregunta">¿Puede la IA ayudarte a escribir mejor, y no solo más rápido? ¿Y cómo sabes qué fuente creerle?</p>
        <ul class="temas temas-8">{temas}</ul>
      </article>'''
    s = s[:i] + tarjeta + s[j:]
    nueva = notas(
        '<b>El curso en un vistazo:</b> haz clic en un módulo (o presiona 1 a 6; Enter pasa al siguiente) y aparecen sus aprendizajes esperados, cada uno unido a su entrega en el aula. En los módulos 2 y 3 (hoy), cada tema trae su imagen, qué se hace en él, sus herramientas y su entrega: un clic en la imagen o en el título lleva a la portadilla del tema en esta presentación, y cada logo abre su herramienta en otra pestaña. En los demás módulos, un clic en un aprendizaje esperado muestra su enunciado completo.',
        'Dilo en simple: seis módulos y 22 aprendizajes esperados; por cada uno hay una entrega en el aula, en su tema («Entrega y revisión docente»). El taller 1 vio el módulo 1; hoy vemos los módulos 2 y 3: ocho temas y ocho entregas.',
        'Las preguntas de los módulos 2 y 3 son las de sus retos en el aula (Andrés y Rosa), y las fotos son sus banners.',
        'Competencias: el módulo 2 apunta a comunicar por escrito y en presentaciones con apoyo de IA, cuidando la audiencia y la exactitud; el módulo 3, a investigar y analizar información con IA, validando fuentes y cuidando la privacidad.')
    i = s.index('<aside class="notas">')
    j = s.index('</aside>', i) + len('</aside>')
    return s[:i] + nueva + s[j:]


def objetivos():
    return f'''<section class="slide" data-titulo="Objetivos de la clase" data-parte="{P}">
  <header class="cab"><p class="kicker">Lo que vamos a lograr hoy</p><h1>Objetivos de la clase</h1></header>
  <div class="grid-3 crece">
    <article class="card obj anim" style="--d:1"><span class="ico">{ico('pen-line')}</span><p class="num no-pptx" aria-hidden="true">01</p><p class="txt">Redactar textos, presentaciones y fórmulas con IA, a la medida de quien los recibe.</p></article>
    <article class="card obj anim" style="--d:2"><span class="ico fra">{ico('search')}</span><p class="num no-pptx" aria-hidden="true">02</p><p class="txt">Investigar con fuentes que se pueden abrir, contrastarlas y presentar lo que se encontró.</p></article>
    <article class="card obj anim" style="--d:3"><span class="ico fu">{ico('shield-check')}</span><p class="num no-pptx" aria-hidden="true">03</p><p class="txt">Cuidar los datos y salir con tus ocho entregas del aula avanzadas.</p></article>
  </div>
  {notas('Destaca el tercero: todo lo de hoy apunta a las ocho entregas del aula, cuatro por módulo.')}
</section>'''


AE = {
    5: ('pen-line', 'Redactar correos, minutas o informes con apoyo de IA, ajustando tono, registro y audiencia.'),
    6: ('layers', 'Aplicar técnicas de prompting avanzado (ejemplos, restricciones, encadenamiento) para mejorar la calidad y consistencia de textos profesionales.'),
    7: ('presentation', 'Estructurar presentaciones con apoyo de IA a partir de un mensaje clave y una audiencia definida.'),
    8: ('table', 'Resolver análisis en planillas de cálculo con fórmulas generadas por IA, verificando su exactitud.'),
    9: ('search', 'Utilizar herramientas de IA para investigar (buscadores con citas, asistentes sobre fuentes propias) y levantar información sobre un problema de su sector.'),
    10: ('scale', 'Contrastar y sintetizar información de múltiples fuentes aplicando criterios de confiabilidad.'),
    11: ('file-text', 'Organizar y presentar hallazgos en un informe breve con fuentes citadas y mensajes clave.'),
    12: ('shield-check', 'Evaluar críticamente los resultados de la IA y los riesgos de privacidad al usar información laboral, proponiendo prácticas de uso seguro.'),
}


def aprendizajes(mod):
    aes = [e for e in ENTREGAS if e[0] == mod]
    tarj = []
    for k, (m, t, nombre, _) in enumerate(aes):
        n = (4 if mod == 2 else 8) + t
        icono, txt = AE[n]
        c = ' c-fra' if k % 2 else ''
        f = ' fra' if k % 2 else ''
        tarj.append(f'''<article class="card ae ae-c{c} anim" style="--d:{k + 1}">
      <div class="ae-top"><span class="ico{f}">{ico(icono)}</span><p class="mini-et">Aprendizaje esperado {n} · Tema {t}</p></div>
      <h2>{nombre}</h2>
      <p class="txt">{txt}</p>
    </article>''')
    titulo = 'Comunicación y redacción profesional' if mod == 2 else 'Investigación y análisis de información'
    chat = '' if mod == 2 else f'<div class="chat anim" style="--d:5">{ico("message-circle")}<span>¿Cuál de estos ocho temas usas más en tu trabajo? Escribe su número en el chat.</span></div>'
    return f'''<section class="slide" data-titulo="Aprendizajes esperados del módulo {mod}" data-parte="{P}">
  <header class="cab"><p class="kicker">Módulo {mod} · {titulo}</p><h1>Los aprendizajes esperados de hoy</h1></header>
  <div class="grid-2 ae-4 crece">
    {''.join(tarj)}
  </div>
  {chat}
  {notas(f'Los cuatro aprendizajes esperados del módulo {mod}, tal como están en el aula. Cada uno tiene su tema y su entrega.')}
</section>'''


def ruta():
    m2 = ' + '.join([B['m2t1'], B['m2t2'], B['m2t3'], B['m2t4'], B['s1'], B['p1']])
    m3 = ' + '.join([B['m3t1'], B['m3t2'], B['m3t3'], B['m3t4'], B['s2'], B['p2']])
    return f'''<section class="slide" data-titulo="La ruta de hoy" data-parte="{P}">
  <header class="cab"><p class="kicker">Índice · Los puntos que vamos a abordar</p><h1>La ruta de hoy</h1></header>
  <div class="ruta ruta-6 crece" style="--n:5">
    <div class="ruta-linea no-pptx" aria-hidden="true"></div>
    <article class="estacion c1 anim" style="--d:1">
      <span class="punto" aria-hidden="true"></span>
      <p class="est-parte">Apertura</p>
      <h3>Bienvenida</h3>
      <p class="est-min">{ico('clock')}<span data-min="Apertura">10 min</span></p>
      <ol class="est-lista"><li>El encargo y las reglas</li></ol>
    </article>
    <article class="estacion c2 anim" style="--d:2">
      <span class="punto" aria-hidden="true"></span>
      <p class="est-parte">Primera parte</p>
      <h3>Módulo 2</h3>
      <p class="est-min">{ico('clock')}<span data-min="{m2}">105 min</span></p>
      <ol class="est-lista" style="--ini:1">
        <li>Redacción y comunicación</li>
        <li>Prompting avanzado</li>
        <li>Presentaciones</li>
        <li>Planillas de cálculo</li>
        <li>Una hora de sala y plenaria</li>
      </ol>
    </article>
    <article class="estacion pausa anim" style="--d:3">
      <span class="punto" aria-hidden="true"></span>
      <p class="est-parte">Receso</p>
      <h3>Pausa</h3>
      <p class="est-min">{ico('coffee')}<span data-min="Receso">15 min</span></p>
    </article>
    <article class="estacion c3 anim" style="--d:4">
      <span class="punto" aria-hidden="true"></span>
      <p class="est-parte">Segunda parte</p>
      <h3>Módulo 3</h3>
      <p class="est-min">{ico('clock')}<span data-min="{m3}">105 min</span></p>
      <ol class="est-lista" style="--ini:6">
        <li>Herramientas para investigar</li>
        <li>Validar y sintetizar</li>
        <li>Informe breve</li>
        <li>Análisis crítico y privacidad</li>
        <li>Una hora de sala y plenaria</li>
      </ol>
    </article>
    <article class="estacion c4 anim" style="--d:5">
      <span class="punto" aria-hidden="true"></span>
      <p class="est-parte">Cierre</p>
      <h3>Lo que sigue</h3>
      <p class="est-min">{ico('clock')}<span data-min="Cierre">5 min</span></p>
      <ol class="est-lista" style="--ini:11"><li>Encargo y ticket de salida</li></ol>
    </article>
  </div>
  <div class="banda anim" style="--d:6"><span class="ico-b">🎈</span><p>Entremedio: preguntas al chat, votaciones contra el reloj y dos rondas de salas. ¡Ten el chat a mano!</p></div>
  {notas('Recorre la ruta: 10 minutos de apertura; una primera parte de 105 (40 de temas del módulo 2, una hora de sala para sus cuatro entregas y 5 de plenaria); receso a las 19:55; una segunda parte igual con el módulo 3, y 5 de cierre. Terminamos a las 22:00. Cada sala dura una hora porque son cuatro entregas.')}
</section>'''


def ocho():
    def tarjeta(k, e):
        m, t, nombre, practica = e
        icono = AE[(4 if m == 2 else 8) + t][0]
        f = ' fra' if k % 2 else ''
        return (f'<article class="card obj ent8 anim" style="--d:{k + 1}"><span class="ico{f}">{ico(icono)}</span>'
                f'<p class="num no-pptx" aria-hidden="true">{t}</p><p class="txt">{practica}</p><p class="tema-de">Tema {t}</p></article>')
    m2 = ''.join(tarjeta(k, e) for k, e in enumerate(ENTREGAS[:4]))
    m3 = ''.join(tarjeta(k + 4, e) for k, e in enumerate(ENTREGAS[4:]))
    return f'''<section class="slide" data-titulo="Hoy te llevas ocho entregas" data-parte="{P}">
  <header class="cab"><p class="kicker">Apertura · La dinámica de hoy</p><h1>Hoy te llevas ocho entregas</h1></header>
  <div class="ocho crece">
    <p class="ocho-mod anim">Módulo 2</p>
    <div class="grid-4">{m2}</div>
    <p class="ocho-mod m3 anim" style="--d:5">Módulo 3</p>
    <div class="grid-4">{m3}</div>
  </div>
  <div class="banda anim" style="--d:9"><span class="ico-b">🔁</span><p><b>Cómo trabajamos:</b> explico un módulo, avanzas sus cuatro entregas en una sala y las compartimos. Dos veces.</p></div>
  <div class="chat anim" style="--d:10">{ico('message-circle')}<span>¿Cuál crees que te va a costar más? Escríbela en el chat.</span></div>
  {notas('Son las ocho prácticas evaluadas de los módulos 2 y 3, con su nombre en el aula. Cada tema termina en su entrega.',
         'En la sala se avanzan las cuatro de cada módulo; lo que falte se termina y se sube durante la semana.')}
</section>'''


def reglas():
    return f'''<section class="slide" data-titulo="Reglas de las entregas" data-parte="{P}">
  <header class="cab"><p class="kicker">Apertura · Lo mismo que en el módulo 1</p><h1>Reglas de las entregas</h1></header>
  <div class="grid-3 crece">
    <article class="card tarjeta-ico anim" style="--d:1"><span class="pipe-ico">{ico('file-text')}</span><h3>En PDF o Word</h3><p>De una o dos páginas. La planilla, en .xlsx o con su enlace.</p></article>
    <article class="card tarjeta-ico clave anim" style="--d:2"><span class="pipe-ico">{ico('lock')}</span><h3>Solo datos inventados</h3><p>Con nombres, RUT o montos reales queda en 0 puntos y se reenvía.</p></article>
    <article class="card tarjeta-ico anim" style="--d:3"><span class="pipe-ico">{ico('list-checks')}</span><h3>Rúbrica de tres criterios</h3><p>Dos de 45 % sobre lo que pide el tema y uno de 10 % sobre los datos.</p></article>
    <article class="card tarjeta-ico anim" style="--d:4"><span class="pipe-ico">{ico('badge-check')}</span><h3>Se aprueba con 60 puntos</h3><p>Y tienes un reenvío si no llegas.</p></article>
    <article class="card tarjeta-ico anim" style="--d:5"><span class="pipe-ico">{ico('upload')}</span><h3>En su tema</h3><p>Cada entrega va en «Entrega y revisión docente» de su tema.</p></article>
    <article class="card tarjeta-ico anim" style="--d:6"><span class="pipe-ico">{ico('message-square-text')}</span><h3>Nota y comentario</h3><p>El facilitador revisa en hasta 3 días hábiles.</p></article>
  </div>
  {notas('Son las mismas reglas del módulo 1. La que más pesa: con datos reales, la entrega no se evalúa y queda en 0 puntos hasta que se reenvía sin ellos.',
         'Largos: la mayoría es de una página; la plantilla (módulo 2, tema 2) y el informe breve (módulo 3, tema 3) pueden tener dos. La presentación se sube como un solo PDF y la fórmula, como planilla o enlace.')}
</section>'''


def laminas():
    s_equipo = c1(2)
    s_acuerdos = c1(12)
    s_gemini = c1(13)
    return [portada(), s_equipo, encargo(), gancho(), donde(), objetivos(), aprendizajes(2), aprendizajes(3),
            ruta(), ocho(), reglas(), s_acuerdos, s_gemini]
