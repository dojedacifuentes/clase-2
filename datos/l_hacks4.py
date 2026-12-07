# -*- coding: utf-8 -*-
"""Los cuatro hacks del taller 2, dos por bloque (decisión del relator, 07-12-2026).

Reemplazan a los ocho de l_hacks.py (que queda como archivo). Son láminas de concepto: el relator hace la
demostración en vivo, con su pantalla. Por eso no llevan «resultado real» ni capturas: el esquema de la derecha
explica la idea y los datos de ejemplo son ficticios.

1 · M2, tema 1: la IA aprende cómo escribes y redacta como tú (demostración: la skill «contestar correo»).
2 · M2, tema 4: la IA dentro del documento, la planilla y la presentación.
3 · M3, tema 1: una investigación programada que actualiza tu informe y deja trazabilidad.
4 · M3, tema 4: cómo se anonimiza sin una IA (demostración: el anonimizador del relator).
"""
import re

from comunes import B, ico, notas, fuente

TOTAL = 4


def empo(n, cls='empo-h'):
    """EMPO, la mascota de Empoderatech, acompaña cada hack (una pose por hack; recortes de su imagen oficial)."""
    return f'<img class="empo {cls}" src="img/empo-{n}.webp" alt="" aria-hidden="true" decoding="async">'


def _prompt(texto):
    return re.sub(r'\[([^\]]+)\]', r'<span class="hp-hueco">[\1]</span>', texto)


def _hack(n, corto, parte, herramienta, titulo, para, ruta, prompt, ojo, visual, pie, fte, nts):
    f = fuente(fte) if fte else ''
    return f'''<section class="slide hack hp h4" data-titulo="Hack {n}: {corto}" data-parte="{parte}">
  <div class="hp-grid">
    <div class="hp-col">
      {empo(n)}
      <p class="kicker anim"><span class="hack-chip">⚡ Hack {n} de {TOTAL}</span> {herramienta}</p>
      <h1 class="anim" style="--d:1">{titulo}</h1>
      <p class="hp-entrega anim" style="--d:2"><b>Para qué sirve:</b> {para}</p>
      <div class="hp-prompt anim" style="--d:3">
        <p class="hp-et"><span>El prompt</span><small>{ruta}</small></p>
        <p class="hp-txt">{_prompt(prompt)}</p>
      </div>
      <p class="hk-tip anim" style="--d:5"><span aria-hidden="true">👀</span><span><b>Ojo:</b> {ojo}</span></p>
    </div>
    <figure class="h4-vis anim" style="--d:4">
      {visual}
      <figcaption><span class="hk-real h4-vivo">{ico('monitor')}Demostración en vivo</span> {pie}</figcaption>
    </figure>
  </div>
  {f}
  {nts}
</section>'''


def _paso(n, icono, titulo, detalle, cls=''):
    return (f'<li class="h4-paso {cls}"><span class="h4-n">{n}</span><span class="h4-ico">{ico(icono)}</span>'
            f'<div><p class="h4-t">{titulo}</p><p class="h4-d">{detalle}</p></div></li>')


# ---------------------------------------------------------------- 1 · escribe como tú
def hack1():
    visual = ('<ol class="h4-flujo">'
              + _paso(1, 'mails', 'Tus correos enviados', 'De 5 a 10, del mismo tipo.')
              + _paso(2, 'scan-eye', 'Tu perfil de estilo',
                      '<span class="h4-chips"><i>Saludo</i><i>Largo</i><i>Tono</i><i>Frases que repites</i><i>Cierre</i><i>Firma</i></span>')
              + _paso(3, 'message-square-text', '«Contestar correo» + tus datos', 'Tú dices qué responder; la IA lo redacta.')
              + _paso(4, 'user-check', 'Lees y apruebas', 'Solo entonces se envía.', 'fin')
              + '</ol>')
    return _hack(
        1, 'la IA escribe como tú', B['m2t1'], 'ChatGPT · Gemini · Claude',
        'Que la IA aprenda cómo escribes y redacte como tú',
        'respuestas que suenan a ti. Tú das los datos y apruebas; la IA pone la redacción.',
        'Se hace una vez y se guarda',
        'Analiza estos correos míos y describe mi estilo: saludo, largo, tono, frases que repito, cierre y firma. '
        '[pega 5 a 10 correos tuyos] · Después: Con mi estilo, responde este correo: [correo]. '
        'Quiero decir: [tus datos]. Muéstrame el borrador antes de enviar.',
        'tus correos traen datos de otras personas: cámbialos antes de pegarlos. Nada se envía sin que lo leas.',
        visual, 'el relator contesta un correo ficticio con su propio estilo', '',
        notas('<b>Demostración en vivo (3 minutos):</b> muestra tu pantalla. Primero pide la respuesta a un chat sin tu estilo (sale larga y genérica). '
              'Después invoca tu habilidad «contestar correo» con los mismos datos: sale corta, con tu saludo, tu cierre y tu firma. Compara las dos.',
              'Correo ficticio para la prueba: la Coordinación de Extensión de un instituto avisa que el taller del jueves se cambia a la sala 305 y parte a las 15:30; pide confirmar y decir cuántas personas van. '
              'Tú dices: «Contestar correo: sí me acomoda, son 28 personas, y pregunta si la sala tiene proyector con HDMI». Termina con «déjalo en borradores»: así se ve la aprobación y no se envía nada.',
              'Cómo se arma: la IA lee tus correos enviados, saca el patrón (saludo, largo, verbos que repites, cierre, firma) y lo guarda como instrucciones. En Gemini se guarda como habilidad; en ChatGPT, como GPT o instrucciones personalizadas; en Claude, como skill o proyecto.',
              'Es el truco que salió en «Conversemos» («le pego un correo mío de ejemplo»), convertido en algo que se usa todos los días. Sirve para la actividad del tema 1: un texto de tu semana, revisado antes de enviarlo.'))


# ---------------------------------------------------------------- 2 · la IA dentro de tus programas
def hack2(logos):
    """logos: función de v3 que pinta los logos de las herramientas."""
    T = [
        ('pen-line', 'Redacción', ['docs'], 'En tu documento',
         'Resume este documento en 5 puntos para mi jefatura.', 'Resume, reescribe y cambia el tono sin copiar ni pegar.'),
        ('table', 'Hoja de cálculo', ['sheets'], 'En tu planilla',
         '¿Qué proveedor concentra más monto pendiente? Dime qué fórmula usaste.', 'Lee tus datos, propone la fórmula y la explica.'),
        ('presentation', 'Presentaciones', ['slides'], 'En tu presentación',
         'Crea una lámina con el mensaje clave de este texto: […]', 'Arma láminas desde tu texto; tú las depuras.'),
    ]
    tarj = ''.join(
        f'<article class="card h4-app anim" style="--d:{k + 2}"><div class="h4-app-c"><span class="pipe-ico">{ico(i)}</span>{logos(*ls, cls="lg-fila h4-lg")}</div>'
        f'<p class="mini-et">{donde}</p><h3>{t}</h3><p class="h4-app-d">{d}</p><p class="v3-prompt">{_prompt(p)}</p></article>'
        for k, (i, t, ls, donde, p, d) in enumerate(T))
    return f'''<section class="slide hack h4" data-titulo="Hack 2: la IA dentro de tus programas" data-parte="{B['m2t4']}">
  {empo(2, 'empo-h2')}
  <header class="cab"><p class="kicker anim"><span class="hack-chip">⚡ Hack 2 de {TOTAL}</span> Documentos · Hojas de cálculo · Presentaciones</p><h1 class="anim" style="--d:1">La IA ya está dentro de tu documento, tu planilla y tu presentación</h1></header>
  <div class="grid-3 crece">{tarj}</div>
  <div class="banda anim" style="--d:6"><span class="ico-b">✨</span><p><b>Dónde está:</b> el botón de Gemini, dentro de Documentos, Hojas de cálculo y Presentaciones de Google. Pide un plan de Google Workspace o Google AI que lo incluya.</p></div>
  {fuente('Fuentes: Google (s. f.), «Write &amp; edit with Gemini in Docs»; Google (s. f.), «Collaborate with Gemini in Google Sheets»; Google (s. f.), «Collaborate with Gemini in Google Slides».')}
  {notas('Leído en la ayuda de Google el 07-12-2026: en Documentos, Gemini redacta y edita con una instrucción (reformular, acortar, resumir, más formal); en Hojas de cálculo crea tablas, fórmulas, análisis y gráficos, y funciona mejor con archivos nativos (un .xlsx se guarda antes como hoja de Google); en Presentaciones crea láminas, resume y reescribe. En Microsoft 365 el equivalente es Copilot en Word, Excel y PowerPoint: no se revisó para esta clase.','<b>Demostración en vivo (3 minutos):</b> muestra tu pantalla. Abre un documento, una planilla y una presentación con datos ficticios y pide una cosa en cada uno, desde el panel de la IA: no hay que copiar el contenido a un chat.',
         'La ventaja: la IA ya tiene el archivo abierto, así que no hay que explicarle el contexto. La regla no cambia: se revisa cada dato, y la fórmula se comprueba a mano (actividad del tema 4).',
         'Si alguien no ve el botón: depende del plan (cuenta personal de pago o cuenta de la empresa). Con la versión gratuita se hace lo mismo subiendo el archivo al chat, como en «¿Cómo le das tu archivo a la IA?».',
         'Por ahora son estos tres: redacción, hoja de cálculo y presentaciones. Cierra el módulo 2: después viene la misión con las cuatro actividades.')}
</section>'''


# ---------------------------------------------------------------- 3 · investigación programada
def hack3():
    visual = '''<div class="h4-informe">
        <div class="h4-inf-cab"><p class="h4-inf-t">Informe: novedades de [tu tema]</p><span class="h4-inf-v">versión 3</span></div>
        <p class="h4-inf-prog">''' + ico('alarm-clock') + '''<span>Se actualiza solo: <b>cada lunes, 8:00</b></span><span class="h4-inf-btn">''' + ico('refresh-cw') + '''Actualiza informe</span></p>
        <p class="mini-et">Registro de cambios (trazabilidad)</p>
        <table class="h4-reg"><thead><tr><th>Fecha</th><th>Versión</th><th>Qué cambió</th><th>Fuentes</th></tr></thead><tbody>
          <tr class="on"><td>Lun 7-12</td><td>v3</td><td>Se agregó 1 novedad; se corrigió un plazo</td><td>+2</td></tr>
          <tr><td>Lun 30-11</td><td>v2</td><td>Se agregaron 2 novedades</td><td>+3</td></tr>
          <tr><td>Lun 23-11</td><td>v1</td><td>Primera versión del informe</td><td>6</td></tr>
        </tbody></table>
      </div>'''
    return _hack(
        3, 'investigación programada', B['m3t1'], 'ChatGPT · Gemini · Claude',
        'Mantente al día sin buscar: una investigación programada',
        'la IA investiga sola cada semana, actualiza tu informe y anota qué cambió.',
        'Tareas programadas + investigación profunda',
        'Cada lunes a las 8:00, investiga lo nuevo sobre [tema de tu cargo] de los últimos 7 días, solo en fuentes oficiales o con autor. '
        'Actualiza el informe: agrega lo nuevo con fecha, fuente y enlace; marca qué cambió respecto de la versión anterior; '
        'y anótalo al final en un registro de cambios. Si no hay nada nuevo, dilo.',
        'programado no es comprobado. Antes de usar un dato nuevo, abre su fuente: el registro te dice cuál es.',
        visual, 'esquema del concepto, con datos ficticios',
        'Fuentes: OpenAI (2026), «Scheduled tasks in ChatGPT»; Google (s. f.), «Programa acciones en las Apps con Gemini».',
        notas('<b>Demostración en vivo (3 minutos):</b> muestra tu pantalla con una tarea programada ya creada y su informe. Di «actualiza informe» y muestra el registro: fecha, versión, qué cambió y con qué fuentes.',
              'El concepto: en vez de acordarte de buscar, dejas la investigación agendada. La trazabilidad es lo que la hace útil en el trabajo: cada versión dice qué cambió y de dónde salió.',
              'Dónde se programa (leído en la ayuda oficial el 07-12-2026): en ChatGPT, «Scheduled» en la barra lateral → «New task», o pidiéndolo en la conversación; hay en todos los planes, con tope de tareas activas (3 en el gratuito, 5 en Plus). En Gemini, se pide en el chat con la frecuencia y la hora, y se administra en «Programado»; hasta 10 a la vez, y está llegando de a poco a las cuentas personales. Claude también tiene tareas programadas: no se revisó para esta clase.',
              'El registro de la lámina es un ejemplo ficticio para explicar la idea. Conecta con el tema: es la investigación profunda de la lámina anterior, pero repetida sola y con historial.'))


# ---------------------------------------------------------------- 4 · anonimizar sin una IA
def hack4():
    visual = '''<div class="h4-anon">
        <div class="h4-doc"><p class="mini-et">Tu documento (queda en tu computador)</p>
          <p class="h4-doc-t"><mark>Marta Soto Pérez</mark>, RUT <mark>11.111.111-1</mark>, presentó una licencia médica el <mark>3 de noviembre</mark>. Su correo es <mark>marta.soto@ejemplo.cl</mark>.</p></div>
        <p class="h4-flecha">''' + ico('arrow-down') + '''<span>Buscar y reemplazar, o un tachador que corre sin internet</span></p>
        <div class="h4-doc ok"><p class="mini-et">Lo que pegas en la IA</p>
          <p class="h4-doc-t"><mark>[PERSONA 1]</mark>, RUT <mark>[RUT 1]</mark>, presentó una licencia médica el <mark>[FECHA 1]</mark>. Su correo es <mark>[CORREO 1]</mark>.</p></div>
        <p class="h4-clave">''' + ico('key') + '''<span>La tabla de equivalencias la guardas tú: con ella devuelves los datos a la respuesta.</span></p>
      </div>'''
    return _hack(
        4, 'anonimizar sin una IA', B['m3t4'], 'En tu computador, sin IA',
        '¿Cómo se anonimiza sin una IA?',
        'pedir ayuda con un documento sensible sin que sus datos salgan de tu computador.',
        'Con el texto ya anonimizado',
        'Este texto está anonimizado: mantén las etiquetas entre corchetes tal como están, sin intentar adivinarlas. '
        'Tarea: [lo que necesitas]. Texto: [pega el texto con etiquetas]',
        'cambiar datos por etiquetas es seudonimizar: con la tabla se vuelve atrás. Cargo, fecha y lugar juntos también identifican.',
        visual, 'el tachador del relator, sin internet · datos ficticios',
        'Fuente: Ley 21.719 (2024).',
        notas('<b>Demostración en vivo (3 minutos):</b> muestra tu pantalla y tu Tachador. Arrastra un documento ficticio con nombre, RUT, correo y fecha; muestra el antes y el después, la lista de lo tachado y el modo «Trabajar con IA»: etiquetas para pegar en la IA y, al pegar la respuesta, los datos reales de vuelta.',
              '<b>Cómo lo construí:</b> partí de un programa de código abierto para tachar documentos (arcane-tl/anonymizer, licencia MIT) y le agregué el español, un «paquete Chile» (RUT con dígito verificador, roles de causa, direcciones, teléfonos, empresas, nombres y apellidos usados en Chile) y una ventana propia. Todo corre en el computador (127.0.0.1): reconoce nombres con un modelo de lenguaje de español (spaCy) instalado localmente, no con una IA en la nube. Tacha dentro del PDF o Word y conserva el diseño.',
              'Medido con 6 documentos ficticios: tachó 61 de 61 datos que identifican directamente y no tachó por error ninguno de 21 términos jurídicos; el programa original tachaba cerca del 69 %. Es una prueba pequeña: la revisión humana sigue siendo obligatoria, y los datos de salud todavía quedan a la vista. El repositorio es privado: no se comparte el enlace.',
              'Por qué sin IA: si le pides a un chat que anonimice, ya le entregaste los datos. El reemplazo se hace antes, en tu equipo: con «Buscar y reemplazar» del procesador de texto o con una herramienta local.',
              'El ciclo completo: 1) reemplazas datos por etiquetas; 2) guardas la tabla de equivalencias; 3) pegas en la IA solo el texto con etiquetas; 4) en tu computador, devuelves los datos reales a la respuesta.',
              'Es el último hack y cierra el tema de privacidad: sirve para la actividad «El mapa de la información de tu cargo» (lo amarillo entra solo anonimizado; lo rojo no entra). La Ley 21.719 trata los datos de salud como sensibles.',
              'Los datos de la lámina son ficticios (RUT y correo de ejemplo).'))
