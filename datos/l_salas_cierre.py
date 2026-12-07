# -*- coding: utf-8 -*-
"""Salas, plenarias, receso y cierre del taller 2."""
from comunes import B, c1, ico, notas, seccion, ENTREGAS, AULA, GEMINI

# Lo esencial de cada entrega para la misión de la sala (de «Lo que vas a hacer» del aula, resumido)
ESENCIAL = {
    (2, 1): ['Un texto de esta semana, con datos inventados.', 'Para quién es, y dos líneas: tono y registro, y lo que corregiste.'],
    (2, 2): ['Versión 1 con dos técnicas marcadas: ejemplos, restricciones o encadenamiento.','Un solo cambio: versión 2. El texto de cada una.'],
    (2, 3): ['Mensaje clave y audiencia; seis láminas.', 'Nota de depuración: tres arreglos (lo que había y lo que hiciste).'],
    (2, 4): ['Tabla de prueba de 5 a 8 filas y cálculo a mano.', 'La fórmula de la IA, la comprobación y el error corregido.'],
    (3, 1): ['Tu pregunta, convertida en dos específicas.', 'Cuatro fuentes con dos herramientas, con su cita.'],
    (3, 2): ['Tres fuentes con autoría, fecha y respaldo.', 'Síntesis de 5 a 8 líneas, cada afirmación con su fuente.'],
    (3, 3): ['Mensajes clave, hallazgos con cita y dos recomendaciones.', 'Referencias en APA 7. De 1 a 2 páginas.'],
    (3, 4): ['Cinco tipos de información: nivel y si entra a la IA.', 'Una respuesta de IA evaluada y una práctica segura.'],
}
ICONOS = {(2, 1): 'pen-line', (2, 2): 'layers', (2, 3): 'presentation', (2, 4): 'table',
          (3, 1): 'search', (3, 2): 'scale', (3, 3): 'file-text', (3, 4): 'shield-check'}


def _entregas(mod):
    return [e for e in ENTREGAS if e[0] == mod]


def portadilla_salas(mod):
    parte = B['s1'] if mod == 2 else B['s2']
    img = 'salas-2.jpg'
    return seccion(parte, f'M{mod}', 'Manos a la obra · En salas', f'Entregas del módulo {mod}',
                   'Cada persona arma las suyas; la sala ayuda', img,
                   notas(f'Las cuatro entregas del módulo {mod}, una por tema. Nadie entrega en conjunto: cada persona sube las suyas.',
                         'La meta en la sala es dejar las cuatro avanzadas; lo que falte se termina y se sube durante la semana.'))


def roles():
    s = c1(44)
    s = s.replace('data-parte="Salas 1 · Entregas 1 y 2"', f'data-parte="{B["s1"]}"')
    s = s.replace('Cuida el tiempo y que todos avancen. Avisa al pasar a la entrega 2.',
                  'Cuida el tiempo y que todos avancen. Avisa cada 11 minutos para pasar a la siguiente.')
    return s


def mision(mod):
    parte = B['s1'] if mod == 2 else B['s2']
    tarj = []
    for k, (m, t, nombre, practica) in enumerate(_entregas(mod)):
        a, b = ESENCIAL[(m, t)]
        clave = ' clave' if k == 3 else ''
        tarj.append(f'''<article class="card tarjeta-ico mis4{clave} anim" style="--d:{k + 1}"><span class="pipe-ico">{ico(ICONOS[(m, t)])}</span><p class="mis4-n">Tema {t}</p><h3>{practica}</h3><ul><li>{a}</li><li>{b}</li></ul></article>''')
    roles_txt = '' if mod == 2 else '<p class="mis4-roles">Los roles rotan: otras personas facilitan, comparten y revisan.</p>'
    perplexity = '' if mod == 2 else f'<a class="btn sec" href="https://www.perplexity.ai/" target="_blank" rel="noopener">{ico("search")}<span>Abrir Perplexity</span></a>'
    return f'''<section class="slide" data-titulo="Misión: entregas del módulo {mod}" data-parte="{parte}">
  <header class="cab"><p class="kicker">Salas · Módulo {mod} · Cuatro entregas, una por tema</p><h1>Misión: tus cuatro entregas del módulo {mod}</h1></header>
  <div class="grid-4 crece">
    {''.join(tarj)}
  </div>
  <div class="mis4-pie anim" style="--d:5">
    <p>{ico('clock')}<span>Una hora: unos 11 minutos por entrega · los últimos 6, revisión cruzada con la rúbrica</span></p>
    <div class="acciones"><a class="btn" href="{AULA}" target="_blank" rel="noopener">{ico('graduation-cap')}<span>Abrir el aula</span></a><a class="btn sec" href="{GEMINI}" target="_blank" rel="noopener"><img class="btn-logo" src="img/gemini.svg" alt=""><span>Abrir Gemini</span></a>{perplexity}</div>
  </div>
  {roles_txt}
  {notas('Son los pasos del aula, resumidos a lo esencial. El orden sugerido es el de los temas; si alguien ya tiene avanzada una, que siga con la que le falta.',
         'Solo datos de prueba: nada de nombres, RUT ni montos reales.')}
</section>'''


def plantillas(mod):
    parte = B['s1'] if mod == 2 else B['s2']
    botones = ''.join(f'<a class="btn{" sec" if k % 2 else ""}" href="plantillas/entrega-m{m}-{t}.html" target="_blank" rel="noopener">{ico("pen-line")}<span>Tema {t}</span></a>'
                      for k, (m, t, _, _) in enumerate(_entregas(mod)))
    return f'''<section class="slide" data-titulo="Abre tus plantillas: módulo {mod}" data-parte="{parte}">
  <div class="abre">
    <div class="col">
      <p class="kicker anim">Salas · Entregas del módulo {mod}</p>
      <h1 class="titulo-xl anim" style="--d:1">Abre tus plantillas</h1>
      <p class="lead anim" style="--d:2">Traen <b>ejemplos, datos de prueba y el prompt listo</b>. Complétalas en línea y descárgalas en Word o PDF.</p>
      <a class="url-grande anim" style="--d:2" href="plantillas/" target="_blank" rel="noopener">{ico('link')}<span>clase-2-lac.vercel.app/plantillas</span></a>
      <div class="acciones anim" style="--d:3">{botones}</div>
    </div>
    <figure class="card qr anim" style="--d:3"><img src="img/qr-plantillas.png" alt="Código QR que abre la página de plantillas del taller 2"><figcaption>o escanéalo con tu celular</figcaption></figure>
  </div>
  {notas('Cada plantilla trae un ejemplo en gris por campo (y el botón «Cargar ejemplo para editar»), datos de prueba para quien no tenga un caso a mano y, en cada paso, el prompt con «Copiar y abrir Gemini». Se completa en el navegador con las partes exactas de «Lo que entregas» y se descarga en Word o en PDF, lista para subir en «Entrega y revisión docente». Lo que escriben queda solo en su navegador: no se envía a ningún lado. Cada página dice también dónde se sube.',
         'La del tema 4 del módulo 2 descarga una planilla .xlsx de trabajo. La del tema 3 baja un guion de 3 páginas (mensaje clave y audiencia, las 6 láminas, nota de depuración) que se sube a Gamma, Gemini Canvas, ChatGPT o Claude para armar las láminas; al aula va la presentación exportada a PDF, no el guion.' if mod == 2 else
         'Quien prefiera Word o Google Docs tiene la plantilla en blanco en la misma página. Que cada persona abra la suya antes de entrar a la sala.')}
</section>'''


def donde_se_suben(mod):
    parte = B['s1'] if mod == 2 else B['s2']
    rutas = ''.join(f'<div class="ds-ruta anim" style="--d:{k + 2}"><p class="de-t"><span>{t}</span>{practica}</p><p class="ds-camino"><b>Módulo {m}</b><i>→</i><b>Tema {t} · {nombre}</b><i>→</i>«Entrega y revisión docente»</p></div>'
                    for k, (m, t, nombre, practica) in enumerate(_entregas(mod)))
    return f'''<section class="slide" data-titulo="¿Dónde se suben las entregas del módulo {mod}?" data-parte="{parte}">
  <header class="cab"><p class="kicker">Salas · Al terminar</p><h1>¿Dónde se suben las entregas del módulo {mod}?</h1></header>
  <div class="donde-sube ds-4 crece">
    <figure class="ds-captura anim" style="--d:1"><div class="ds-barra"><i></i><i></i><i></i><span>formacion.empoderatech.com</span></div><img src="img/aula-entrega-zoom.jpg" alt="Captura real del aula: «Entrega y revisión docente» de una práctica evaluada, con «Cómo se sube» y el botón «Agregar entrega»"><figcaption>Captura real del aula, vista de estudiante (una entrega del módulo 1): las del módulo {mod} se ven igual</figcaption></figure>
    <div class="ds-rutas">
      {rutas}
      <p class="ds-pasos anim" style="--d:6">Ahí: <b>«Agregar entrega»</b> → adjunta tu archivo → <b>«Guardar cambios»</b>.</p>
    </div>
  </div>
  {notas('Cada entrega se sube en su tema, en «Entrega y revisión docente», justo debajo de su práctica evaluada: «Agregar entrega», adjuntar el archivo y «Guardar cambios».',
         'La nota, la rúbrica y el comentario llegan en la misma tarea, en hasta 3 días hábiles. Sin datos reales: un archivo con datos reales queda en 0 puntos y se reenvía.' +
         (' La de la planilla puede ser el archivo .xlsx o el enlace a la hoja de cálculo, con acceso abierto.' if mod == 2 else ''))}
</section>'''


def a_trabajar(mod):
    parte = B['s1'] if mod == 2 else B['s2']
    items = ''.join(f'<div class="de-ent"><p class="de-t"><span>{t}</span>{practica}</p></div>' for (m, t, _, practica) in _entregas(mod))
    return f'''<section class="slide" data-titulo="A trabajar: módulo {mod}" data-parte="{parte}">
  <div class="dos-col crece" style="--cols:minmax(0,1fr) 470px;--gap:44px;--alinea:center">
    <div class="col">
      <p class="kicker anim">Salas · Entregas del módulo {mod}</p>
      <h1 class="anim" style="--d:1">A trabajar: módulo {mod}</h1>
      <div class="dos-ent cuatro-ent anim" style="--d:2">{items}</div>
      <div class="chat anim" style="--d:3">{ico('message-circle')}<span>Unos 11 minutos por entrega; los últimos 6, revisión cruzada. ¿Te trabaste? Escribe en el chat.</span></div>
    </div>
    <div class="cuenta anim" style="--d:2" data-minutos="50" data-rotulo="Entregas del módulo {mod}" data-sonido></div>
  </div>
  {notas('La hora de sala: unos 10 minutos de demostración en vivo y hacks antes de abrir las salas, y una sola cuenta de 50 minutos para las cuatro entregas. Abre las salas e inicia la cuenta (clic o tecla T). Pasa por las salas.',
         'Avisa por difusión cada 11 minutos para pasar a la siguiente. Cuando falten 6 minutos: revisión cruzada con los tres criterios de la rúbrica.',
         'Lo que no alcancen a terminar se termina y se sube durante la semana.')}
</section>'''


def plenaria(mod):
    parte = B['p1'] if mod == 2 else B['p2']
    if mod == 2:
        qs = [('✍️', '¿Qué cambió en tu texto al pensar en quién lo lee?'), ('🧩', '¿Qué dos técnicas usó tu plantilla?'),
              ('✂️', '¿Qué depuraste de la presentación?'), ('🧮', '¿Encontraste un error en tu fórmula?')]
    else:
        qs = [('🔎', '¿Qué herramienta te dio mejores fuentes?'), ('⚖️', '¿Qué fuente descartaste y por qué?'),
              ('📄', '¿Cuál es tu mensaje clave más fuerte?'), ('🔒', '¿Qué información de tu cargo no entra a la IA?')]
    tarj = ''.join(f'<article class="card tarjeta-q anim" style="--d:{k + 1}"><span class="tq-ico">{e}</span><p>{q}</p></article>' for k, (e, q) in enumerate(qs))
    return f'''<section class="slide" data-titulo="Plenaria: módulo {mod}" data-parte="{parte}">
  <header class="cab"><p class="kicker">Plenaria · Entregas del módulo {mod}</p><h1>¿Qué descubrió tu sala?</h1></header>
  <div class="grid-2 crece">{tarj}</div>
  {notas('Pide dos o tres voluntarios que compartan pantalla. Repite con tus palabras lo que dijo cada uno y conéctalo con la rúbrica.')}
</section>'''


def con_rubrica(mod):
    parte = B['p1'] if mod == 2 else B['p2']
    if mod == 2:
        et, crit = 'Módulo 2 · Tema 3 · Depura una presentación', [
            ('45 %', '¿Son seis láminas, con el mensaje clave y la audiencia al inicio, y cada lámina lo apoya?'),
            ('45 %', '¿La nota muestra tres arreglos y la versión final ya no los tiene?'),
            ('10 %', '¿Está libre de datos reales?')]
    else:
        et, crit = 'Módulo 3 · Tema 3 · Un informe breve', [
            ('45 %', '¿Están las cuatro partes en orden, con un mensaje clave por hallazgo?'),
            ('45 %', '¿Cada dato tiene su cita en APA 7 y hay dos recomendaciones con qué, quién y cuándo?'),
            ('10 %', '¿Está libre de datos reales?')]
    c = ''.join(f'<div class="criterio"><p class="peso">{p}</p><p>{t}</p></div>' for p, t in crit)
    return f'''<section class="slide" data-titulo="Con la rúbrica: módulo {mod}" data-parte="{parte}">
  <header class="cab"><p class="kicker">Plenaria · Con la rúbrica</p><h1>¿Esta entrega llega a «logrado»?</h1></header>
  <div class="dos-col crece" style="--cols:minmax(0,1.15fr) minmax(0,1fr);--gap:26px;--alinea:stretch">
    <article class="card col anim" style="--d:1">
      <p class="mini-et">{et} · Lo que se revisa</p>
      {c}
    </article>
    <article class="card col anim" style="--d:2">
      <p class="mini-et">Cómo lo hacemos</p>
      <ol class="pasos-v">
        <li><p><b>Una persona comparte</b> su entrega en pantalla.</p></li>
        <li><p><b>El grupo vota</b> cada criterio: logrado, parcial o no logrado.</p></li>
        <li><p><b>Decimos qué le falta</b> para llegar a logrado.</p></li>
      </ol>
    </article>
  </div>
  <div class="chat anim" style="--d:3">{ico('message-circle')}<span>Vota en el chat: L, P o N para cada criterio.</span></div>
  {notas('Es la misma rúbrica con que se corrige en el aula: logrado vale 100 %, parcial 60 % y no logrado 0 %. Se aprueba con 60 puntos.')}
</section>'''


def receso():
    s = c1(53)
    s = s.replace('Al volver: parámetros de generación y validación de resultados',
                  'Al volver: investigar, contrastar, informar y cuidar los datos')
    s = s.replace('Inicia la cuenta (clic o tecla T), di que vuelven a las 20:10 y deja esta lámina a la vista.',
                  'Inicia la cuenta (clic o tecla T), di que vuelven a las 20:10 y deja esta lámina a la vista. Si alguien no tiene cuenta en Perplexity, puede crearla ahora (es gratuita); también sirve buscar sin cuenta.')
    s = s.replace('20 minutos', '15 minutos')
    return s


def nos_llevamos():
    return f'''<section class="slide p3" data-titulo="Lo que nos llevamos" data-parte="{B['ci']}">
  <header class="cab"><p class="kicker">Cierre</p><h1>Lo que nos llevamos</h1></header>
  <div class="grid-3 crece">
    <article class="card idea anim" style="--d:1"><span class="idea-ico">✍️</span><p><b>Escribe para quien lee:</b> audiencia, registro y tono van en el pedido.</p></article>
    <article class="card idea anim" style="--d:2"><span class="idea-ico">🧮</span><p><b>La IA propone; tú compruebas:</b> los datos, las fórmulas y las citas.</p></article>
    <article class="card idea anim" style="--d:3"><span class="idea-ico">🔒</span><p><b>Investiga con fuentes que se abren</b> y cuida lo que pegas.</p></article>
  </div>
  <div class="ticket anim" style="--d:4"><span class="ticket-ico">📝</span><div><p class="ticket-et">Encargo para el próximo taller · anótalo</p><p class="ticket-q">Termina y sube tus ocho entregas. El taller 3 parte con esta pregunta: ¿qué cambió esta semana en tu forma de escribir o de buscar?</p></div></div>
  {notas('Di la fecha límite para subir las entregas (por confirmar con la coordinación). El encargo no va al chat: que cada persona lo anote. El próximo taller parte con esa pregunta.')}
</section>'''


def queda_en_aula():
    return f'''<section class="slide" data-titulo="Lo que queda de los módulos 2 y 3" data-parte="{B['ci']}">
  <header class="cab"><p class="kicker">Cierre · Para esta semana</p><h1>Lo que queda de los módulos 2 y 3 en el aula</h1></header>
  <div class="grid-3 crece">
    <article class="card tarjeta-ico anim" style="--d:1"><span class="pipe-ico">{ico('book-open')}</span><h3>Contenidos</h3><p>Los ocho temas, para repasar a tu ritmo.</p></article>
    <article class="card tarjeta-ico anim" style="--d:2"><span class="pipe-ico">{ico('circle-help')}</span><h3>Quiz</h3><p>Uno por tema, para comprobar lo que sabes.</p></article>
    <article class="card tarjeta-ico anim" style="--d:3"><span class="pipe-ico">{ico('clipboard-check')}</span><h3>Prácticas autoevaluadas</h3><p>Una por tema, con su respuesta modelo.</p></article>
    <article class="card tarjeta-ico anim" style="--d:4"><span class="pipe-ico">{ico('briefcase')}</span><h3>Casos</h3><p>Dos por módulo, con su autoevaluación y el foro de casos.</p></article>
    <article class="card tarjeta-ico anim" style="--d:5"><span class="pipe-ico">{ico('upload')}</span><h3>Tus ocho entregas</h3><p>Las que avanzaste hoy, cada una en su tema.</p></article>
    <article class="card tarjeta-ico clave anim" style="--d:6"><span class="pipe-ico">{ico('award')}</span><h3>Dos evaluaciones</h3><p>Una por módulo, con un solo intento: hazlas al final.</p></article>
  </div>
  {notas('Todo esto es parte de los módulos 2 y 3 en el aula. Las evaluaciones de módulo tienen un solo intento: conviene hacerlas después de los contenidos y los quiz.')}
</section>'''


def proxima():
    return f'''<section class="slide" data-titulo="La próxima clase" data-parte="{B['ci']}">
  <header class="cab"><p class="kicker">Cierre · Lo que sigue</p><h1>La próxima clase</h1></header>
  <div class="crece centro">
  <div class="grid-2">
    <article class="card tarjeta-ico anim" style="--d:1"><span class="pipe-ico">{ico('image')}</span><h3>Módulo 4 · Contenido visual, sonoro y audiovisual</h3><p>Imágenes, audio, música y clips breves con IA, cuidando licencias y atribución.</p></article>
    <article class="card tarjeta-ico anim" style="--d:2"><span class="pipe-ico">{ico('workflow')}</span><h3>Módulo 5 · Automatización de tareas repetitivas</h3><p>Qué conviene automatizar y en qué paso tiene que revisar una persona.</p></article>
  </div>
  <div class="banda anim" style="--d:3"><span class="ico-b">📅</span><p><b>Taller 3: lunes 14 de diciembre, 18:00.</b> Llega con tus ocho entregas subidas.</p></div>
  </div>
  {notas('Fecha y módulos según la planilla de masterclass (aprendizajes esperados 13 al 19): confírmalos antes de la clase.')}
</section>'''


def ticket():
    s = c1(91)
    s = s.replace('¿Qué entrega te costó más y por qué?', '¿Qué entrega de hoy te costó más y por qué?')
    return s


def gracias():
    s = c1(92)
    s = s.replace('Agradece y recuerda subir las cuatro entregas al aula.', 'Agradece y recuerda subir las ocho entregas al aula.')
    return s


def demo(mod):
    """Antes de abrir las salas, el relator hace una entrega completa en vivo (3 minutos)."""
    parte = B['s1'] if mod == 2 else B['s2']
    cual = ('la del tema 1: un texto de tu semana', 'el texto de Camila al Sr. Vera') if mod == 2 else \
           ('la del tema 1: una pregunta real de tu cargo', 'la pregunta de Rosa sobre la confirmación de horas')
    return f'''<section class="slide" data-titulo="Demostración en vivo: módulo {mod}" data-parte="{parte}">
  <header class="cab"><p class="kicker">Salas · Módulo {mod} · Antes de empezar · 3 minutos</p><h1>Así se hace una entrega, en vivo</h1><p class="lead">Miren conmigo {cual[0]}, de punta a punta.</p></header>
  <div class="crece centro">
  <div class="pipeline anim" style="--d:1">
    <div class="pipe-paso"><span class="pipe-ico">{ico('pen-line')}</span><p class="pipe-t">1 · Abre la plantilla</p><p class="pipe-d">Elige tu entrega en la página de plantillas</p></div>
    <div class="flecha" aria-hidden="true"><i></i></div>
    <div class="pipe-paso"><span class="pipe-ico">{ico('eye')}</span><p class="pipe-t">2 · Mira el ejemplo</p><p class="pipe-d">Cada campo trae uno; si no tienes caso, usa los datos de prueba</p></div>
    <div class="flecha" style="--d:1" aria-hidden="true"><i></i></div>
    <div class="pipe-paso"><span class="pipe-ico">{ico('copy')}</span><p class="pipe-t">3 · Copia el prompt</p><p class="pipe-d">«Copiar y abrir Gemini», y cambia los [corchetes] por tu caso</p></div>
    <div class="flecha" style="--d:2" aria-hidden="true"><i></i></div>
    <div class="pipe-paso final"><span class="pipe-ico">{ico('upload')}</span><p class="pipe-t">4 · Revisa y sube</p><p class="pipe-d">Con la rúbrica; descarga en Word o PDF y súbela en su tema</p></div>
  </div>
  <div class="banda anim" style="--d:2"><span class="ico-b">🔗</span><p><b>Las entregas se encadenan:</b> {'el texto del tema 1 sirve de partida para la plantilla del tema 2.' if mod == 2 else 'la pregunta y las fuentes del tema 1 pasan solas al tema 2, y la síntesis, al informe del tema 3.'}</p></div>
  </div>
  {notas(f'Comparte pantalla y hazlo de verdad, en 3 minutos: abre plantillas/entrega-m{mod}-1.html, muestra el ejemplo en gris de un campo, abre «Datos de prueba», usa «Copiar y abrir Gemini» con {cual[1]} (datos ficticios), pega la respuesta, revisa con los tres criterios y descarga el Word.',
         'Muestra también el botón «Traer de la entrega anterior» en la plantilla del tema 2: funciona en el mismo navegador.',
         'Después vienen los hacks de este módulo (un minuto cada uno, para usarlos en la sala) y se abren las salas.')}
</section>'''


def salas(mod):
    base = [portadilla_salas(mod)]
    if mod == 2:
        base.append(roles())
    return base + [mision(mod), demo(mod), plantillas(mod), donde_se_suben(mod), a_trabajar(mod)]


def bloque_salas1():
    return salas(2) + [plenaria(2), con_rubrica(2), receso()]


def bloque_salas2():
    return salas(3) + [plenaria(3), con_rubrica(3)]


def cierre():
    return [nos_llevamos(), queda_en_aula(), proxima(), ticket(), gracias()]
