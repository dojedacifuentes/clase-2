# -*- coding: utf-8 -*-
"""Versión 3 del taller 2 (revisión lámina por lámina del 03-12-2026).

Parte de la versión acotada (acotada.py) y la rehace según la revisión del relator:
- lámina 0 con el logo encendido; equipo con cargos; gancho nuevo («Adivina la instrucción»);
- «Hoy trabajaremos en 8 actividades», cómo funciona cada una (plantilla guiada) y las herramientas de hoy, con
  logos que abren cada herramienta;
- portadillas nuevas (más opacas, animadas, con los logos de las herramientas del tema);
- contenidos nuevos con lo investigado el 03-12-2026 (decisiones de redacción, técnicas y restricciones de prompting,
  presentaciones y planillas con IA, chatbot frente a buscador, investigación profunda, fuentes, errores, formatos,
  flujos de trabajo, tableros, privacidad);
- cada hack en su tema, antes de su actividad, con el enlace a la demostración;
- cada «Tu entrega» pasa a «Actividad n», con la plantilla guiada a la vista (se hace después, en la sala);
- más conversación: «Conversemos» en las láminas de contenido y momentos de micrófono abierto;
- salas de 60 minutos, receso de 20, cierre con «Lo que aprendimos hoy» y un gracias nuevo.
"""
import html as _h
import re

import l_hacks
import l_hacks4
import l_versiones
import noticias
import referencias
from comunes import B, AULA, ico, notas, fuente

# ---------------------------------------------------------------- herramientas (logos de simple-icons, CC0)
# clave: (nombre, enlace, svg en img/logos o None, color, monograma si no hay svg)
H = {
    'gemini': ('Gemini', 'https://gemini.google.com/app', 'googlegemini', '#A98BE0', ''),
    'notebook': ('Gemini Notebook', 'https://notebook.google.com', 'notebooklm', '#2A3550', ''),
    'chatgpt': ('ChatGPT', 'https://chatgpt.com', None, '#10A37F', 'GPT'),
    'claude': ('Claude', 'https://claude.ai', 'claude', '#D97757', ''),
    'copilot': ('Copilot', 'https://copilot.microsoft.com', None, '#2B88D8', 'Co'),
    'perplexity': ('Perplexity', 'https://www.perplexity.ai', 'perplexity', '#1FB8CD', ''),
    'docs': ('Documentos', 'https://docs.google.com', 'googledocs', '#5B9BF8', ''),
    'slides': ('Presentaciones', 'https://slides.google.com', 'googleslides', '#FBBC04', ''),
    'sheets': ('Hojas de cálculo', 'https://sheets.google.com', 'googlesheets', '#34A853', ''),
    'drive': ('Drive', 'https://drive.google.com', 'googledrive', '#5B9BF8', ''),
    'gmail': ('Gmail', 'https://mail.google.com', 'gmail', '#EA4335', ''),
    'google': ('Google', 'https://www.google.com', 'google', '#5B9BF8', ''),
    'gamma': ('Gamma', 'https://gamma.app', None, '#8B6CFF', 'G'),
    'canva': ('Canva', 'https://www.canva.com', None, '#00C4CC', 'C'),
    'napkin': ('Napkin', 'https://www.napkin.ai', None, '#F2B705', 'N'),
    'looker': ('Looker Studio', 'https://lookerstudio.google.com', None, '#4285F4', 'LS'),
    'aula': ('Aula del curso', AULA, 'moodle', '#F98012', ''),
}


def logo(k, nombre=True, extra=''):
    n, url, svg, color, mono = H[k]
    if svg:
        alt = '' if nombre else n
        marca = f'<span class="lg-ic"><img src="img/logos/{svg}.svg" alt="{alt}"></span>'
    else:
        marca = f'<span class="lg-mono" aria-hidden="true">{mono}</span>'
    txt = f'<span class="lg-n">{n}</span>' if nombre else ''
    return (f'<a class="lg{extra}" href="{url}" target="_blank" rel="noopener" style="--c:{color}" '
            f'title="Abrir {n}"' + ('' if nombre else f' aria-label="{n}"') + f'>{marca}{txt}</a>')


def logos(*ks, cls='lg-fila'):
    return f'<div class="{cls}">' + ''.join(logo(k) for k in ks) + '</div>'


# ---------------------------------------------------------------- piezas
def cab(kicker, titulo, sub=''):
    s = f'<p class="lead anim" style="--d:2">{sub}</p>' if sub else ''
    return f'<header class="cab"><p class="kicker anim">{kicker}</p><h1 class="anim" style="--d:1">{titulo}</h1>{s}</header>'


def charla(texto, d=8):
    return (f'<div class="chat charla anim" style="--d:{d}">{ico("mic")}<span><b>Conversemos:</b> {texto}</span></div>')


def slide(titulo, parte, cuerpo, nts, cls='', extra=''):
    c = f'slide {cls}'.strip()
    return f'<section class="{c}" data-titulo="{titulo}" data-parte="{parte}"{extra}>\n  {cuerpo}\n  {nts}\n</section>'


def abrir_conv(*p):
    """Notas con la pauta para abrir la conversación."""
    return notas(*p)


def pestanas(items, cls=''):
    """items: [(etiqueta, html del panel)]. La primera parte abierta."""
    bots = ''.join(f'<button type="button" class="tb{" on" if i == 0 else ""}" data-v3-tab="{i}"><span class="tb-n">{i + 1}</span><span>{e}</span></button>'
                   for i, (e, _) in enumerate(items))
    pans = ''.join(f'<div class="tp" data-v3-panel="{i}"{"" if i == 0 else " hidden"}>{p}</div>' for i, (_, p) in enumerate(items))
    return f'<div class="v3-tabs {cls} crece anim" style="--d:2"><div class="tb-lista">{bots}</div><div class="tb-panel card">{pans}</div></div>'


def prompt(texto):
    t = re.sub(r'\[([^\]]+)\]', r'<span class="hp-hueco">[\1]</span>', texto)
    return f'<p class="v3-prompt">{t}</p>'


# ---------------------------------------------------------------- referencias nuevas (03-12-2026)
NUEVAS_REFS = [
    ('Amazon Web Services (s. f.)', None, 'Amazon Web Services. (s. f.). <i>What is RAG (retrieval-augmented generation)?</i> https://aws.amazon.com/what-is/retrieval-augmented-generation/'),
    ('Anthropic (s. f.)', 'Prompting best practices', 'Anthropic. (s. f.{L}). <i>Prompting best practices</i>. Claude Docs. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices'),
    ('Anthropic (s. f.)', 'Create and edit files with Claude', 'Anthropic. (s. f.{L}). <i>Create and edit files with Claude</i>. Claude Help Center. https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude'),
    ('Anthropic (s. f.)', 'Use research on Claude', 'Anthropic. (s. f.{L}). <i>Use research on Claude</i>. Claude Help Center. https://support.claude.com/en/articles/11088861-use-research-on-claude'),
    ('Anthropic (s. f.)', 'Is my data used for model training?', 'Anthropic. (s. f.{L}). <i>Is my data used for model training?</i> Claude Privacy Center. https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training'),
    ('Anthropic (s. f.)', 'What are artifacts', 'Anthropic. (s. f.{L}). <i>What are artifacts and how do I use them?</i> Claude Help Center. https://support.claude.com/en/articles/9487310-what-are-artifacts-and-how-do-i-use-them'),
    ('Bhundiya (2025)', None, 'Bhundiya, H. (2025, 17 de marzo). <i>How to write effective emails</i>. MIT AeroAstro Communication Lab. https://mitcommlab.mit.edu/aeroastro/2025/03/17/how-to-write-effective-emails/'),
    ('European Broadcasting Union (2025)', None, 'European Broadcasting Union. (2025, 22 de octubre). <i>News integrity in AI assistants: An international PSM study</i>. https://www.ebu.ch/news/2025/10/ai-s-systemic-distortion-of-news-is-consistent-across-languages-and-territories-international-study-by-public-service-broadcaste'),
    ('Gamestorming (s. f.)', None, 'Gamestorming. (s. f.). <i>Empathy map</i>. https://gamestorming.com/empathy-mapping/'),
    ('Google (s. f.)', 'How Search organizes information', 'Google. (s. f.{L}). <i>How Search organizes information</i>. Google Search. https://www.google.com/search/howsearchworks/how-search-works/organizing-information/'),
    ('Google (s. f.)', 'Generate a slide deck', 'Google. (s. f.{L}). <i>Generate a slide deck</i>. Ayuda de Gemini Notebook. https://support.google.com/notebooklm/answer/16757456'),
    ('Google (s. f.)', 'Upload & analyze files in Gemini Apps', 'Google. (s. f.{L}). <i>Upload &amp; analyze files in Gemini Apps</i>. Ayuda de Aplicaciones con Gemini. https://support.google.com/gemini/answer/14903178'),
    ('Google (s. f.)', 'Use AI Mode in Google Search', 'Google. (s. f.{L}). <i>Get AI-powered responses with AI Mode in Google Search</i>. Ayuda de la Búsqueda de Google. https://support.google.com/websearch/answer/16011537'),
    ('Google (s. f.)', 'Write &amp; edit with Gemini in Docs', 'Google. (s. f.{L}). <i>Write &amp; edit with Gemini in Docs</i>. Ayuda de Editores de Documentos de Google. https://support.google.com/docs/answer/13447609'),
    ('Google (s. f.)', 'Collaborate with Gemini in Google Sheets', 'Google. (s. f.{L}). <i>Collaborate with Gemini in Google Sheets</i>. Ayuda de Editores de Documentos de Google. https://support.google.com/docs/answer/14218565'),
    ('Google (s. f.)', 'Collaborate with Gemini in Google Slides', 'Google. (s. f.{L}). <i>Collaborate with Gemini in Google Slides</i>. Ayuda de Editores de Documentos de Google. https://support.google.com/docs/answer/14207419'),
    ('Google (s. f.)', 'Programa acciones en las Apps con Gemini', 'Google. (s. f.{L}). <i>Programa acciones en las Apps con Gemini</i>. Ayuda de Aplicaciones con Gemini. https://support.google.com/gemini/answer/16316416?hl=es-419'),
    ('OpenAI (2026)', 'Scheduled tasks in ChatGPT', 'OpenAI. (2026{L}). <i>Scheduled tasks in ChatGPT</i>. OpenAI Help Center. https://help.openai.com/en/articles/10291617-chatgpt-tasks'),
    ('Google (s. f.)', 'Transición de Gems a habilidades', 'Google. (s. f.{L}). <i>Transición de Gems a habilidades</i>. Ayuda de Aplicaciones con Gemini. https://support.google.com/gemini/answer/18560919?hl=es-419'),
    ('Hagar et al. (2025)', None, 'Hagar, N., Agustianto, K. y Diakopoulos, N. (2025). <i>Not wrong, but untrue: LLM overconfidence in document-based queries</i>. arXiv. https://arxiv.org/abs/2509.25498'),
    ('Jaźwińska y Chandrasekar (2025)', None, 'Jaźwińska, K. y Chandrasekar, A. (2025, 6 de marzo). We compared eight AI search engines. They\'re all bad at citing news. <i>Columbia Journalism Review</i>. https://www.cjr.org/tow_center/we-compared-eight-ai-search-engines-theyre-all-bad-at-citing-news.php'),
    ('Microsoft (s. f.)', 'Privacy FAQ for Microsoft Copilot', 'Microsoft. (s. f.{L}). <i>Privacy FAQ for Microsoft Copilot</i>. Microsoft Support. https://support.microsoft.com/en-us/topic/privacy-faq-for-microsoft-copilot-27b3a435-8dc9-4b55-9a4b-58eeb9647a7f'),
    ('Model Context Protocol (s. f.)', None, 'Model Context Protocol. (s. f.). <i>What is the Model Context Protocol (MCP)?</i> https://modelcontextprotocol.io/docs/getting-started/intro'),
    ('Napkin AI (s. f.)', None, 'Napkin AI. (s. f.). <i>Pricing</i>. https://www.napkin.ai/pricing'),
    ('OpenAI (2025)', None, 'OpenAI. (2025, 5 de septiembre). <i>Why language models hallucinate</i>. https://openai.com/index/why-language-models-hallucinate/'),
    ('OpenAI (2026)', 'How your data is used', 'OpenAI. (2026{L}). <i>How your data is used to improve model performance</i>. OpenAI Help Center. https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance'),
    ('OpenAI (2026)', 'File uploads and data analysis', 'OpenAI. (2026{L}). <i>File uploads and data analysis in ChatGPT</i>. OpenAI Help Center. https://help.openai.com/en/articles/8555545-file-uploads-and-data-analysis-in-chatgpt'),
    ('OpenAI (2026)', 'Deep research FAQ', 'OpenAI. (2026{L}). <i>Deep research FAQ</i>. OpenAI Help Center. https://help.openai.com/en/articles/10500283-deep-research-faq'),
    ('Red de Lenguaje Claro Chile (2021)', None, 'Red de Lenguaje Claro Chile. (2021). <i>Recomendaciones para escribir un documento en lenguaje claro</i>. http://www.lenguajeclarochile.cl/wp-content/uploads/2021/04/Recomendaciones-para-escribir-un-documento-en-Lenguaje-Claro.pdf'),
    ('Writing@CSU (s. f.)', None, 'Writing@CSU. (s. f.). <i>Executive summaries</i>. Colorado State University. https://writing.colostate.edu/guides/guide.cfm?guideid=76'),
    ('Loughborough University (s. f.)', None, 'Loughborough University. (s. f.). <i>Committee minutes: Guidance</i>. https://www.lboro.ac.uk/committees/handbook/19-minutes-guidance/'),
    ('University of South Carolina (s. f.)', None, 'University of South Carolina. (s. f.). <i>Decision matrix</i>. Organizational Excellence. https://www.sc.edu/about/offices_and_divisions/organizational_excellence/resources/facilitation/decision_matrix.php'),
]


def _clave(r):
    import unicodedata
    return unicodedata.normalize('NFKD', r[2]).encode('ascii', 'ignore').decode().lower()


def registrar_refs():
    ya = {(c, t) for c, t, _ in referencias.REFS}
    for r in NUEVAS_REFS:
        if (r[0], r[1]) not in ya:
            referencias.REFS.append(r)
    referencias.REFS.sort(key=_clave)


# ================================================================ APERTURA
P = B['ap']


def intro():
    return f'''<section class="slide v3-intro" data-titulo="Bienvenida" data-parte="{P}" data-pie="no">
  <div class="v3-aurora no-pptx" aria-hidden="true"><i></i><i></i><i></i></div>
  <div class="v3-intro-c">
    <video class="v3-intro-logo solo-web" data-video-lamina autoplay muted loop playsinline preload="auto" aria-hidden="true">
      <source src="video/etech-logo-encendido.webm" type="video/webm">
    </video>
    <img class="v3-intro-fijo" src="img/etech-logo-encendido-blanco.svg" alt="Empoderatech">
    <p class="kicker anim" style="--d:2">Empoderatech presenta</p>
    <h1 class="v3-intro-t anim" style="--d:3">IA generativa para entornos laborales</h1>
    <p class="v3-intro-s anim" style="--d:4">Taller 2 · Redactar e investigar con IA</p>
    <p class="v3-intro-f anim" style="--d:5">{ico('calendar')}<span>Lunes 7 de diciembre · 18:00 a 22:00</span></p>
  </div>
  {noticias.boton()}
  {noticias.ventana()}
  {notas('Lámina de espera: déjala a la vista mientras se conectan (el logo se enciende en loop). El reloj de la clase parte al avanzar.',
         'Saluda a quienes van llegando por su nombre y pide que escriban en el chat desde dónde se conectan.',
         noticias.para_notas())}
</section>'''


EQUIPO = [
    ('natalia', 'Natalia Hernández', 'Coordinación', ''),
    ('liss', 'Liss Falcón', 'Coordinación', ''),
    ('kervy', 'Kervy', 'Facilitadora', 'fac'),
    ('luis', 'Luis', 'Facilitador', 'fac'),
    ('anyeli', 'Anyeli', 'Administrativo', 'adm'),
]


def equipo():
    ps = ''.join(f'<figure class="eq-p v3-eq {c} anim" style="--d:{k + 2}"><span class="eq-foto"><img src="img/equipo-{f}.jpg" alt="{n}"></span>'
                 f'<figcaption><b>{n}</b><span class="eq-rol">{r}</span></figcaption></figure>'
                 for k, (f, n, r, c) in enumerate(EQUIPO))
    return slide('El equipo del taller', P,
                 cab('Apertura · Quiénes te acompañamos hoy', 'El equipo del taller') +
                 f'\n  <div class="eq v3-eq-grid crece">{ps}</div>\n  ' +
                 '<div class="chat anim" style="--d:8">' + ico('message-circle') + '<span>Saluda en el chat: ¿desde dónde te conectas y qué cargo tienes?</span></div>',
                 notas('Presenta al equipo: coordinación (Natalia y Liss), facilitación en salas (Kervy y Luis) y apoyo administrativo (Anyeli). Cada persona saluda en diez segundos.',
                       'Lee en voz alta dos o tres saludos del chat: el cargo de cada uno sirve para los ejemplos del día.'))


def gancho():
    return f'''<section class="slide v3-gancho" data-titulo="Adivina la instrucción" data-parte="{P}">
  {cab('Para partir · Respuesta real de Gemini (03-12-2026, datos ficticios)', '¿Qué le dijeron a la IA para que respondiera esto?')}
  <div class="dos-col crece" style="--cols:minmax(0,.95fr) minmax(0,1.05fr);--gap:28px;--alinea:center">
    <blockquote class="v3-cita anim" style="--d:2"><p class="v3-cita-q">Le preguntaron si el centro médico tiene ascensor. La información no lo decía. Respondió:</p>
      <p class="v3-cita-t">«Consultaré si el centro cuenta con ascensor y si usted puede acompañar a su mamá durante el examen, y le responderé pronto.»</p>
      <p class="v3-cita-f">{logo('gemini')}<span>Habilidad «respuestas-pacientes»</span></p></blockquote>
    <article class="card contra-reloj votacion crece anim" style="--d:3" data-segundos="20">
      <div class="opciones">
        <button type="button" class="opcion"><span class="op-l">A</span><span class="op-t">«Sé amable con los pacientes.»</span></button>
        <button type="button" class="opcion" data-correcta><span class="op-l">B</span><span class="op-t">«Si un dato no está en la información, di que lo consultarás.»</span></button>
        <button type="button" class="opcion"><span class="op-l">C</span><span class="op-t">«Responde como una recepcionista experta.»</span></button>
      </div>
      <div class="respuesta" hidden><p class="veredicto-chip chip-si">La B</p><p class="explica">Una sola restricción precisa evitó que inventara un ascensor. Hoy aprendemos a escribirlas.</p></div>
    </article>
  </div>
  {notas('Gancho de 2 minutos. Lee la respuesta en voz alta y pide que voten A, B o C en el chat. Inicia el reloj (clic o T) y marca la que eligió la mayoría.',
         'Es una respuesta real: una habilidad de Gemini probada el 03-12-2026 con un centro médico ficticio. Las instrucciones decían «si un dato no está abajo, di que lo consultarás». Sin esa línea, la IA tiende a completar con lo que le parece probable.',
         'Pregunta abierta para cerrar: ¿alguna vez una IA te respondió algo que no sabía como si lo supiera? Que una o dos personas lo cuenten.')}
</section>'''


def metodo():
    pasos = [
        ('link', 'Abres su plantilla guiada', 'Una por actividad, en <b>clase-2-lac.vercel.app/plantillas</b>.'),
        ('copy', 'Sigues los pasos', 'Cada paso trae un ejemplo y el prompt listo para copiar en Gemini.'),
        ('download', 'Descargas y subes', 'En Word o PDF, a «Entrega y revisión docente» de su tema en el aula.'),
    ]
    lis = ''.join(f'<li class="anim" style="--d:{k + 2}"><span class="pv-ico">{ico(i)}</span><div><h3>{t}</h3><p>{x}</p></div></li>'
                  for k, (i, t, x) in enumerate(pasos))
    return slide('Cómo funciona cada actividad', P,
                 cab('Apertura · El método', 'Cómo funciona cada actividad') + f'''
  <div class="dos-col crece" style="--cols:minmax(0,.9fr) minmax(0,1.1fr);--gap:30px;--alinea:center">
    <ol class="v3-pasos">{lis}</ol>
    <a class="v3-pantalla anim" style="--d:3" href="plantillas/entrega-m2-1.html" target="_blank" rel="noopener">
      <div class="hk-marco"><div class="hk-barra"><i></i><i></i><i></i><span>clase-2-lac.vercel.app/plantillas</span></div>
      <img src="img/act-m2-1.jpg" alt="La plantilla guiada de la actividad 1: tus datos, el ejemplo de Camila y el botón Siguiente"></div>
      <span class="v3-pantalla-et">{ico('mouse-pointer-click')}Ábrela y pruébala</span></a>
  </div>
  <div class="banda anim" style="--d:6"><span class="ico-b">📌</span><p><b>Las reglas de siempre:</b> solo datos inventados · se aprueba con 60 puntos · tienes un reenvío.</p></div>''',
                 notas('Muestra la plantilla en vivo (clic en la captura): datos, ejemplo en gris, «Cargar ejemplo para editar», los pasos con «Copiar y abrir Gemini», la cuenta de 11 minutos y la descarga en Word o PDF.',
                       'Son las reglas del módulo 1: rúbrica de tres criterios (45, 45 y 10 %), nota y comentario en hasta 3 días hábiles. Con datos reales queda en 0 puntos y se reenvía.',
                       'Las cuatro actividades de cada módulo se explican juntas al final del módulo, en la lámina «Misión», justo antes de la sala donde se hacen.'))


def herramientas():
    grupos = [
        ('Para escribir y crear', ['gemini', 'chatgpt', 'claude', 'copilot']),
        ('Para trabajar con tus archivos', ['notebook', 'docs', 'slides', 'sheets', 'drive']),
        ('Para diseñar e investigar', ['gamma', 'canva', 'napkin', 'perplexity']),
    ]
    g = ''.join(f'<div class="v3-hg anim" style="--d:{k + 2}"><p class="mini-et">{t}</p><div class="lg-grid">{"".join(logo(x, extra=" lg-g") for x in ks)}</div></div>'
                for k, (t, ks) in enumerate(grupos))
    return slide('Las herramientas de hoy', P,
                 cab('Apertura · Clic en un logo para abrirlo', 'Las herramientas de hoy') +
                 f'\n  <div class="v3-hgs crece">{g}</div>\n  ' +
                 f'<div class="banda anim" style="--d:6"><span class="ico-b">✨</span><p>Demostramos con <b>Gemini</b> y <b>Gemini Notebook</b>: gratis con tu cuenta de Google. Las demás, para comparar.</p></div>\n  ' +
                 '<div class="chat anim" style="--d:7">' + ico('message-circle') + '<span>¿Cuál usas más hoy? Escribe su nombre en el chat.</span></div>',
                 notas('Cada logo abre su herramienta en otra pestaña. Pide que dejen abierto Gemini (gemini.google.com) con su cuenta de Google.',
                       'Lee las respuestas del chat: si alguien usa otra (ChatGPT, Copilot, Claude), sirve igual para las actividades; las plantillas traen prompts que funcionan en cualquiera.',
                       'Planes y límites gratuitos cambian seguido: lo que se dice hoy está revisado al 03-12-2026.'))


def actividad_intro(s):
    """«Hoy te llevas ocho entregas» → «Hoy trabajaremos en 8 actividades»."""
    s = s.replace('data-titulo="Hoy te llevas ocho entregas"', 'data-titulo="Hoy trabajaremos en 8 actividades"')
    s = s.replace('<h1>Hoy te llevas ocho entregas</h1>', '<h1>Hoy trabajaremos en 8 actividades</h1>')
    s = re.sub(r'<div class="banda anim" style="--d:9">.*?</div>',
               '<div class="banda anim" style="--d:9"><span class="ico-b">🔁</span><p><b>Cómo trabajamos:</b> veo los cuatro temas de un módulo, hacen sus cuatro actividades en una sala de 60 minutos y las compartimos. Dos veces.</p></div>',
               s, count=1, flags=re.S)
    s = s.replace('Cada tema termina en su entrega.', 'Se explican al final de cada módulo, en la lámina «Misión», antes de la sala.')
    return s


# ================================================================ PORTADILLAS
IMG = {'m2t1': 'tema-redaccion.jpg', 'm2t2': 'tema-prompting.jpg', 'm2t3': 'tema-presentaciones.jpg', 'm2t4': 'tema-planillas.jpg',
       'm3t1': 'tema-herramientas.jpg', 'm3t2': 'tema-contrastar.jpg', 'm3t3': 'tema-informe.jpg', 'm3t4': 'tema-privacidad.jpg'}


def portadilla(clave, num, kicker, titulo, pregunta, herr, variante='', extra='', lead=''):
    parte = B[clave]
    p = ''
    if pregunta:
        p = (f'<p class="lead sec-pregunta anim" style="--d:3">{pregunta}</p>'
             f'<p class="ps-chat sec-chat anim" style="--d:4">{ico("message-circle")}<span>Responde en el chat</span></p>')
    elif lead:
        p = f'<p class="lead anim" style="--d:3">{lead}</p>'
    lg = ''.join(f'<span class="v3-flota" style="--k:{k}">{logo(h)}</span>' for k, h in enumerate(herr))
    nts = (notas('<b>Abre con la pregunta:</b> que respondan en el chat; lee dos o tres respuestas y conversa un par de minutos antes de explicar.',
                 'Los logos de la derecha abren las herramientas del tema.') if pregunta else
           notas('Portadilla: anuncia el tema y las herramientas que vamos a ver (los logos las abren).'))
    return f'''<section class="slide seccion v3-sec {variante}" data-titulo="{titulo}" data-parte="{parte}" data-pie="no">
  <img class="fondo-img v3-sec-img" src="img/{IMG[clave]}" alt="">
  <div class="v3-sec-velo" aria-hidden="true"></div>
  <div class="v3-aurora no-pptx" aria-hidden="true"><i></i><i></i><i></i></div>
  {extra}
  <div class="sec-cont">
    <p class="sec-num v3-num no-pptx anim" aria-hidden="true">{num}</p>
    <div class="sec-txt">
      <p class="kicker anim" style="--d:1">{kicker}</p>
      <h1 class="titulo-xl anim" style="--d:2">{titulo}</h1>
      {p}
    </div>
  </div>
  <div class="v3-flotas">{lg}</div>
  {nts}
</section>'''


ARMA_PROMPT = '''<div class="v3-arma no-pptx" aria-hidden="true">
    <span class="pz" style="--k:0">Rol</span><span class="pz" style="--k:1">Tarea</span><span class="pz" style="--k:2">Contexto</span>
    <span class="pz" style="--k:3">Formato</span><span class="pz" style="--k:4">Restricciones</span><span class="pz" style="--k:5">Ejemplos</span>
    <div class="v3-arma-barra"><span class="v3-arma-txt">Eres asistente de la jefatura. Redacta un correo al proveedor sobre el atraso. De usted, máximo 90 palabras. Si falta un dato, escribe [FALTA].</span><span class="v3-cursor"></span></div>
  </div>'''

DECK = '''<div class="v3-deck no-pptx" aria-hidden="true"><i style="--k:0"></i><i style="--k:1"></i><i style="--k:2"></i><i style="--k:3"></i><i style="--k:4"></i></div>'''

CELDAS = '''<div class="v3-celdas no-pptx" aria-hidden="true">
    <div class="v3-fx"><span>fx</span><b>=SUMAR.SI($F$2:$F$11; "Pendiente"; $E$2:$E$11)</b></div>
    <div class="v3-grilla">''' + ''.join(f'<i style="--k:{k}"></i>' for k in range(24)) + '''</div>
  </div>'''

RADAR = '''<div class="v3-radar no-pptx" aria-hidden="true"><i></i><i></i><i></i><b></b></div>'''


# ================================================================ MÓDULO 2 · TEMA 1
def decisiones():
    D = [
        ('Propósito', '¿Para qué escribo? Con el «para qué» claro, el resto sale mejor.',
         ['Al proveedor: reclamar un despacho incompleto.', 'A la jefatura: pedir autorización de compra.', 'Minuta: dejar constancia de acuerdos.'],
         'El objetivo de este correo es que [acción].'),
        ('Lector', '¿Quién lee y qué sabe ya? Así eliges las palabras.',
         ['Cliente: sin códigos internos de bodega.', 'Jefatura: no repitas lo que ya sabe.', 'Colega nuevo: explica las siglas.'],
         'Lo lee [quién], que no conoce [tema].'),
        ('Registro y tono', 'Se deciden después de saber quién lee.',
         ['Jefatura: formal y directo.', 'Proveedor: cordial y firme, de usted.', 'Equipo: cercano, sin perder la claridad.'],
         'De usted, cordial y firme, sin tecnicismos.'),
        ('Lo importante primero', 'La conclusión arriba; el contexto, después.',
         ['Asunto: «ACCIÓN: aprobar compra de pallets antes del 5-12».', 'Informe: parte por la recomendación.', 'Reclamo: primero el problema, después la historia.'],
         'Empieza por la conclusión, en una frase.'),
        ('Acción y plazo', 'Qué debe hacer quien lee, y para cuándo.',
         ['«Confirme stock antes del jueves 12:00».', '«Apruebe o rechace la OC 4512».', '«Solo informativo: no requiere respuesta».'],
         'Cierra con lo que debe hacer y la fecha.'),
        ('Canal y extensión', 'Lo largo o complejo, mejor en reunión.',
         ['Urgente: llamada y correo de respaldo.', 'Correo: dos párrafos con viñetas.', 'WhatsApp: tres líneas.'],
         'Máximo 2 párrafos y 3 viñetas.'),
        ('Las preguntas del lector', 'Respóndelas antes de que las haga, y que alguien lo lea.',
         ['Al cliente: «¿cuándo llega?».', 'A la jefatura: adjunta el costo.', 'Antes de enviar: un colega lo lee en un minuto.'],
         '¿Qué preguntaría quien lo lee? Respóndelas en el texto.'),
    ]
    items = []
    for t, por, ej, pr in D:
        items.append((t, f'<p class="tp-por">{por}</p><ul class="lista tp-ej">{"".join(f"<li>{e}</li>" for e in ej)}</ul>'
                         f'<p class="mini-et">Dilo en el prompt</p>{prompt(pr)}'))
    return slide('Siete decisiones antes de escribir', B['m2t1'],
                 cab('Módulo 2 · Tema 1 · Clic en cada decisión', 'Siete decisiones antes de escribir') + '\n  ' +
                 pestanas(items, 'tabs-v') + '\n  ' + charla('¿Cuál de las siete se te olvida más seguido?') + '\n  ' +
                 fuente('Fuentes: Senado de Chile (2025); Red de Lenguaje Claro Chile (2021); Bhundiya (2025).'),
                 notas('Antes eran tres decisiones (audiencia, registro y tono); las guías de lenguaje claro parten por el propósito y el lector, y piden la acción y el plazo explícitos. Haz clic en cada una y lee un ejemplo.',
                       'Senado (2025), recomendaciones 1 y 2: el «para qué» y el «para quién». MIT CommLab (Bhundiya, 2025): el punto principal en la primera o segunda frase, qué se necesita del lector y el plazo; correos de no más de dos párrafos. Red de Lenguaje Claro Chile (2021): una idea por párrafo y revisar con otra persona.',
                       '<b>Para conversar:</b> pide que escriban en el chat cuál se les olvida más. Suele ganar «acción y plazo»: pregunta qué pasa cuando falta (te responden con preguntas o no responden).'))


def combinador():
    """«Un mismo hecho, 36 mensajes»: para quién × por dónde × con cuánta cercanía (datos en l_versiones.py)."""
    return slide('Un mismo hecho, 36 mensajes', B['m2t1'], f'''<header class="cab"><p class="kicker anim">Módulo 2 · Tema 1 · Elige y mira cómo cambia</p><h1 class="anim" style="--d:1">Un mismo hecho, 36 mensajes</h1></header>
  {l_versiones.cuerpo()}
  {fuente('Fuente del mapa de empatía: Gamestorming (s. f.). Versión reducida para la clase.')}''',
                 notas('Tres elecciones: para quién, por dónde y con cuánta cercanía. El mensaje del centro cambia, el mapa de empatía de la derecha muestra a quién le escribes y el prompt de abajo se arma solo. Son 36 mensajes escritos para la clase (no son resultados de una IA), con personas y datos ficticios.',
                       'El mapa de empatía (Gamestorming, s. f.) pregunta qué piensa, siente, dice, hace y oye la persona; aquí va reducido a cuatro casillas: qué piensa, qué le preocupa, qué necesita de ti y qué hará al leerte. La última línea del prompt («Le importa…») sale de ese mapa: es lo que más cambia el resultado.',
                       'Fíjate en lo que cambia: al cliente no le decimos «OC 4512»; a la jefatura le pedimos una decisión con hora; al equipo le damos tareas con nombre. Con la cercanía cambian el saludo, el trato (usted o tú), el largo y los emojis; el hecho y la acción pedida no cambian.',
                       '<b>Para conversar:</b> pide combinaciones en el chat y muéstralas. Buena pregunta: ¿qué pasa si le mando a la gerenta nueva el WhatsApp «de confianza»? Después pasa a la lámina de micrófono abierto.'))

def conversemos(parte, titulo, q, pistas, nts):
    pis = ''.join(f'<span class="cv-pista anim" style="--d:{k + 3}">{p}</span>' for k, p in enumerate(pistas))
    return f'''<section class="slide v3-conv" data-titulo="{titulo}" data-parte="{parte}" data-pie="no">
  <div class="v3-aurora no-pptx" aria-hidden="true"><i></i><i></i><i></i></div>
  <div class="cv">
    <p class="cv-mic anim">{ico('mic')}<span>Micrófono abierto · 2 minutos</span></p>
    <h1 class="cv-q anim" style="--d:1">{q}</h1>
    <div class="cv-pistas">{pis}</div>
    <p class="ps-chat anim" style="--d:7">{ico('message-circle')}<span>Habla o escribe en el chat</span></p>
  </div>
  {nts}
</section>'''


def escribir_con_ia():
    T = [
        ('gemini', 'Canvas', 'Borrador y edición lado a lado; exporta a Documentos.'),
        ('claude', 'Revisión', 'Adjunta tu texto y pide que lo revise con tus criterios.'),
        ('chatgpt', 'Proyectos', 'Guarda tu estilo y tus ejemplos para todos tus correos.'),
        ('notebook', 'Desde tus notas', 'Sube actas o notas y pide la minuta con sus citas.'),
    ]
    c = ''.join(f'<article class="card v3-tool anim" style="--d:{k + 2}">{logo(h)}<h3>{t}</h3><p>{x}</p></article>' for k, (h, t, x) in enumerate(T))
    return slide('Escribir con IA, en cada herramienta', B['m2t1'],
                 cab('Módulo 2 · Tema 1 · Ejemplos en las herramientas', 'Escribir con IA, en cada herramienta') +
                 f'\n  <div class="grid-4 crece v3-tools">{c}</div>\n  ' +
                 '<div class="banda anim" style="--d:7"><span class="ico-b">⏭️</span><p><b>Ahora miramos; después lo haces:</b> la actividad de este tema la trabajas en la sala.</p></div>',
                 notas('Cuatro formas de escribir con IA, una por herramienta (clic en el logo para abrirla). En el hack que viene lo vemos en vivo con Gemini Canvas.',
                       'Claude: «Crear y editar archivos» viene en el plan gratis. ChatGPT: los Proyectos guardan instrucciones y archivos. Gemini Notebook responde con citas a tus fuentes.',
                       '<b>Para conversar:</b> ¿alguien ya usa una de estas para escribir? Que cuente en una frase para qué.'),
                 extra='')


# ================================================================ MÓDULO 2 · TEMA 2
TECNICAS = [
    ('Separar con etiquetas', 'Encierra el texto a trabajar para que no se confunda con tus instrucciones.',
     'Resume en 3 viñetas el correo entre &lt;correo&gt; y &lt;/correo&gt;. &lt;correo&gt;[pega el correo]&lt;/correo&gt;', ['gemini', 'chatgpt', 'claude']),
    ('Molde de respuesta', 'Indica la forma exacta del resultado: di qué hacer, no solo qué evitar.',
     'Responde con: Asunto / Saludo / 2 párrafos / Próximo paso con fecha / Firma.', ['gemini', 'chatgpt', 'claude']),
    ('Plantilla con [corchetes]', 'Un prompt que reutilizas cambiando solo los corchetes.',
     'Redacta un correo a [proveedor] por el atraso del pedido [N.°] y pide nueva fecha antes del [día].', ['gemini', 'chatgpt', 'claude']),
    ('Trabajar con tu documento', 'Adjunta el archivo y pide que saque los datos de ahí, con la frase de donde salen.',
     'Del PDF adjunto, extrae en una tabla: producto, cantidad y fecha de entrega. Cita la frase de cada dato.', ['notebook', 'gemini', 'claude']),
    ('Que te pregunte antes', 'Que señale lo que falta antes de escribir la versión final.',
     'Antes de escribir el informe, dime qué datos o decisiones te faltan.', ['gemini', 'chatgpt', 'claude']),
    ('Revisa tu borrador', 'Borrador, revisión con tus criterios y corrección.',
     'Revisa tu correo: ¿queda clara la acción, el plazo y el tono cordial? Corrige lo que falle.', ['gemini', 'chatgpt', 'claude']),
    ('Analiza antes de concluir', 'Pide que razone antes de recomendar.',
     'Primero compara las 3 cotizaciones; después recomienda una y explica por qué.', ['gemini', 'chatgpt', 'claude']),
    ('Dale el porqué', 'Para qué y para quién es el texto.',
     'Es para mi jefa, que lo leerá en el celular entre reuniones: máximo 5 líneas.', ['gemini', 'chatgpt', 'claude']),
]


TRES_TECNICAS = [
    ('Ejemplos', 'Dos o tres respuestas que ya funcionaron, distintas entre sí.',
     'ENTRADA: pedido 312, llega el lunes 18.<br>SALIDA: «Su pedido 312 llegará el lunes 18…»'),
    ('Restricciones', 'Reglas que puedes comprobar: largo, formato, qué no agregar.',
     'Máximo 90 palabras. Usa solo mis datos. Si falta uno, escribe [FALTA].'),
    ('Encadenamiento de pasos', 'La tarea en pasos: revisas cada resultado antes de seguir.',
     '1 · Extrae los hechos<br>2 · Redacta con ellos<br>3 · Revisa contra criterios'),
]


def tres_tecnicas():
    c = ''.join(f'<article class="card etapa{" clave" if k == 2 else ""} anim" style="--d:{k + 2}"><p class="etapa-n">{k + 1}</p>'
                f'<h3>{t}</h3><p class="tec-d">{d}</p><p class="mono">{m}</p></article>'
                for k, (t, d, m) in enumerate(TRES_TECNICAS))
    return slide('Las tres técnicas de tu actividad', B['m2t2'],
                 cab('Módulo 2 · Tema 2 · Para tu actividad 2', 'Ejemplos, restricciones y encadenamiento') +
                 f'\n  <div class="grid-3 tecnicas crece">{c}</div>\n  ' +
                 '<div class="banda anim" style="--d:6"><span class="ico-b">🏷️</span><p><b>En tu plantilla:</b> usa dos y escribe '
                 'su nombre donde la usaste, como «RESTRICCIONES:».</p></div>\n  ' +
                 fuente('Fuentes: Google (2026), «Prompt design strategies»; OpenAI (s. f.).'),
                 notas('Son las tres técnicas que nombra la actividad 2 («Tu plantilla, versión 1 y versión 2»). La rúbrica pide reconocer dos técnicas marcadas y bien aplicadas: sin el nombre, o con ejemplos casi iguales, queda en parcial.',
                       'Ejemplos (en inglés, few-shot): parecidos a los casos reales, variados, con el mismo formato y separados de las instrucciones. Para textos breves, partir con dos o tres.',
                       'Restricciones: las mejores se pueden comprobar. «Que sea breve» no se mide; «máximo 90 palabras» se cuenta. La regla de [FALTA] le da una salida distinta de inventar. La lámina que viene las detalla.',
                       'Encadenamiento: si la lista de hechos del paso 1 trae un error, lo ves antes de que se convierta en un párrafo bien escrito. «Revisa tu borrador», de la lámina siguiente, es un paso encadenado.'))


def tecnicas():
    items = [(t, f'<p class="tp-por">{q}</p><p class="mini-et">Ejemplo</p>{prompt(ej)}<p class="mini-et">Funciona en</p>'
                 f'<div class="lg-fila lg-chica">{"".join(logo(x) for x in hs)}</div>') for t, q, ej, hs in TECNICAS]
    return slide('Técnicas para afinar tus prompts', B['m2t2'],
                 cab('Módulo 2 · Tema 2 · Clic en cada técnica', 'Técnicas para afinar tus prompts') + '\n  ' +
                 pestanas(items, 'tabs-g') + '\n  ' + charla('¿Cuál de estas ya usas sin saber su nombre?') + '\n  ' +
                 fuente('Fuentes: Anthropic (s. f.), «Prompting best practices»; OpenAI (s. f.); Google (2026), «Prompt design strategies».'),
                 notas('Ocho técnicas que funcionan en Gemini, ChatGPT y Claude. Recuerda la estructura del taller 1 (rol, tarea, contexto, formato): esto es lo que se agrega encima.',
                       'Vigencia: en Gemini, los Gems pasaron a «habilidades» (cuentas personales, desde el 17-11-2026); en ChatGPT, las cuentas personales ya no crean GPTs nuevos, pero sí Proyectos. Lo vemos en el hack 2.',
                       '«Analiza antes de concluir»: con los modelos que «piensan», rinde más pedir que analice con detención que escribirle el paso a paso (Anthropic, s. f.).',
                       '<b>Para conversar:</b> que digan en el chat cuál ya usaban. Suele aparecer «dale el porqué» y «plantilla».'))


RESTRICCIONES = [
    ('Extensión y formato', [('«Que sea corto»', 'Máximo 90 palabras y 3 viñetas.'),
                              ('«Ordénalo»', 'Tabla: acuerdo | responsable | fecha (dd-mm).'),
                              ('«Hazlo claro»', 'Primera línea: la acción pedida y la fecha.')]),
    ('Tono', [('«Formal»', 'De usted, sin tecnicismos ni emojis.'),
              ('«Amable»', 'Agradece en una frase; sin disculpas repetidas.'),
              ('«Para mi jefa»', 'Ella decide: dale la recomendación, no la historia.')]),
    ('Datos y fuentes', [('«No inventes»', 'Usa solo los datos de mis notas.'),
                         ('«Busca en internet»', 'Si usas internet, dame el enlace de cada dato.'),
                         ('«Que sea actual»', 'Solo fuentes de 2025 en adelante, con autor y fecha.')]),
    ('Cuando falta información', [('«Complétalo»', 'Si falta un dato, escribe [FALTA]; no lo supongas.'),
                                  ('«Verifícalo»', 'Marca con (?) lo que no pudiste comprobar.'),
                                  ('«Responde todo»', 'Si no sabes, di «no lo sé».')]),
    ('Menos sesgo', [('«Escríbelo»', 'Lenguaje neutro: no asumas género, edad ni origen.'),
                     ('«¿Qué conviene?»', 'Argumentos a favor y en contra, con la misma extensión.'),
                     ('«Recomienda»', 'Antes, di qué supuestos estás haciendo, y evalúa a todos con los mismos criterios.')]),
]


def restricciones():
    items = []
    for cat, pares in RESTRICCIONES:
        filas = ''.join(f'<div class="rs-f"><span class="rs-vago">{v}</span><span class="rs-fl" aria-hidden="true">→</span><span class="rs-ok">«{o}»</span></div>' for v, o in pares)
        items.append((cat, f'<div class="rs-cab"><span>Vago</span><span></span><span>Preciso</span></div>{filas}'))
    return slide('Restricciones precisas: de vago a útil', B['m2t2'],
                 cab('Módulo 2 · Tema 2 · Lo que más cambia el resultado', 'Restricciones precisas: de vago a útil') + '\n  ' +
                 pestanas(items, 'tabs-v rs') + '\n  ' + charla('Dicta una restricción vaga y la convertimos entre todos en una precisa.') + '\n  ' +
                 fuente('Fuentes: Anthropic (s. f.), «Prompting best practices»; Google (2026), «Prompt design strategies».'),
                 notas('Una restricción precisa se puede comprobar: «máximo 90 palabras» se cuenta; «corto» no. Recorre las cinco pestañas.',
                       'Datos y fuentes: «si usas internet, dame el enlace de cada dato» obliga a mostrar de dónde sale; «[FALTA]» evita que complete con algo probable (es lo del gancho del inicio).',
                       'Menos sesgo: en el hack 7, Gemini rotuló a Marcela como «encargado»; pedir lenguaje neutro lo evita. Evaluar a todos con los mismos criterios y en el mismo orden evita favorecer al primero.',
                       '<b>Para conversar:</b> pide una restricción vaga del trabajo real («que quede bonito», «profesional») y que el grupo la vuelva precisa en el chat.'))


def que_tecnica():
    cards = [
        ('«Antes de redactar, dime qué datos te faltan.»', 'Que te pregunte antes', 'Evita que complete lo que no sabe.'),
        ('«Resume lo que está entre &lt;acta&gt; y &lt;/acta&gt;.»', 'Separar con etiquetas', 'Delimita el texto de tus instrucciones.'),
        ('«Revisa tu correo con estos 3 criterios y corrígelo.»', 'Revisa tu borrador', 'Borrador, revisión y mejora.'),
    ]
    c = ''.join(f'''<article class="card contra-reloj anim" style="--d:{k + 2}" data-segundos="15">
      <p class="mini-et">Prompt {k + 1}</p><p class="frase">{q}</p>
      <div class="respuesta" hidden><p class="veredicto-chip chip-si">{r}</p><p class="explica">{x}</p></div>
    </article>''' for k, (q, r, x) in enumerate(cards))
    return slide('¿Qué técnica es?', B['m2t2'],
                 cab('Módulo 2 · Tema 2 · Contra el reloj · 15 segundos', '¿Qué técnica es?') +
                 f'\n  <div class="grid-3 crece">{c}</div>\n  ' +
                 '<div class="chat anim" style="--d:6">' + ico('message-circle') + '<span>Escribe el nombre de la técnica en el chat antes de que se acabe el reloj.</span></div>',
                 notas('Sin opciones: tienen que nombrar la técnica. Inicia cada reloj (clic o T); al terminar aparece la respuesta.',
                       'Si dudan entre dos, vale: «que te pregunte antes» y «trabajar con tu documento» se combinan seguido.'))


# ================================================================ MÓDULO 2 · TEMA 3
def crear_presentacion():
    pasos = [('list-ordered', 'Esquema primero', 'Pide el índice lámina por lámina y revísalo.'),
             ('file-text', 'Dale tu documento', 'Informe, acta o PDF: que parta de ahí.'),
             ('target', 'Pedido completo', 'Público, objetivo, n.° de láminas, tono y marca.'),
             ('image', 'Imágenes y notas', 'En el mismo pedido, con las notas del orador.'),
             ('pencil', 'Ajusta por lámina', 'No regeneres todo: corrige lo que falla.')]
    ps = ''.join(f'<div class="paso-pipe{" final" if k == 4 else ""} anim" style="--d:{k + 2}"><span class="pipe-ico">{ico(i)}</span><h3>{t}</h3><p>{x}</p></div>'
                 + (f'<div class="flecha no-pptx" style="--d:{k}" aria-hidden="true"><i></i></div>' if k < 4 else '')
                 for k, (i, t, x) in enumerate(pasos))
    return slide('Cómo crear una presentación con IA', B['m2t3'],
                 cab('Módulo 2 · Tema 3 · Cinco técnicas', 'Cómo crear una presentación con IA') +
                 f'\n  <div class="pipeline v3-pipe crece">{ps}</div>\n  ' +
                 '<div class="v3-ej anim" style="--d:8"><p class="mini-et">Pedido completo, en una línea</p>' +
                 prompt('Con el informe adjunto, crea [8] láminas para [mi jefatura], que decide [qué]. Primero el esquema; espera mi OK. Títulos con el mensaje, poco texto, una imagen por lámina y notas del orador.') + '</div>\n  ' +
                 charla('¿Qué presentación tienes que hacer este mes?', 9) + '\n  ' +
                 fuente('Fuentes: Google (s. f.), «Generate a slide deck»; Google (s. f.), «Create docs, apps & more with Canvas».'),
                 notas('Cinco técnicas que sirven en cualquier herramienta. La más importante: esquema primero (Gemini Notebook lo permite con «Revisar esquema»; Canvas, pidiéndolo).',
                       'Ajustar por lámina: en Gemini Notebook cada revisión crea una presentación nueva y gasta cuota; conviene juntar los cambios.',
                       '<b>Para conversar:</b> que cuenten qué presentación tienen pendiente; elige una y arma el pedido completo en voz alta con el grupo.'))


BENCH = [
    ('gemini', 'Canvas', 'Sí', 'Láminas con tema e imágenes', 'Presentaciones de Google, PDF'),
    ('notebook', 'Studio', 'Sí, con cuota', 'Láminas fieles a tus fuentes', '.pptx y PDF (marca de agua)'),
    ('claude', 'Crear archivos', 'Sí', 'Un .pptx real, editable', '.pptx'),
    ('chatgpt', '', 'Parcial', 'Imágenes; archivos según plan', 'Según el plan'),
    ('gamma', '', '400 créditos, una vez', 'Diseño rápido, 10 láminas', '.pptx, PDF, Google (con sello)'),
    ('canva', 'IA', 'Pocos usos al mes', 'Plantillas y edición visual', '.pptx, PDF, video'),
    ('copilot', 'en PowerPoint', 'No', 'Nativo en PowerPoint', '.pptx'),
]


def benchmark():
    filas = ''.join(f'<tr class="anim" style="--d:{k + 2}"><td class="bm-h">{logo(h)}<small>{s}</small></td><td><span class="bm-g {"si" if g.startswith("Sí") else ("no" if g == "No" else "pa")}">{g}</span></td><td>{e}</td><td>{x}</td></tr>'
                    for k, (h, s, g, e, x) in enumerate(BENCH))
    return slide('Herramientas para presentaciones: qué trae gratis', B['m2t3'],
                 cab('Módulo 2 · Tema 3 · Comparación al 03-12-2026', 'Herramientas para presentaciones: qué trae gratis') + f'''
  <table class="tabla v3-bench crece anim" style="--d:1"><thead><tr><th>Herramienta</th><th>¿Gratis?</th><th>Qué entrega</th><th>Exporta</th></tr></thead><tbody>{filas}</tbody></table>
  {fuente('Fuentes: Google (s. f.), «Límites de las aplicaciones de Gemini»; Google (s. f.), «Generate a slide deck»; Anthropic (s. f.), «Create and edit files with Claude»; Gamma (s. f.).')}''',
                 notas('Revisado el 03-12-2026 en las páginas de ayuda de cada una; los planes gratis cambian seguido.',
                       'Gemini Canvas: gratis, exporta a Presentaciones de Google (de ahí, a .pptx). Gemini Notebook: gratis con cuota, descarga .pptx y PDF con marca de agua. Claude: «Crear y editar archivos» en el plan gratis, entrega un .pptx real. ChatGPT: no confirmamos que el plan gratis genere .pptx. Gamma: 400 créditos una sola vez, máximo 10 láminas por pedido, con sello «Made by Gamma». Canva: cifras de uso gratis contradictorias en la web. Copilot dentro de PowerPoint: solo con Microsoft 365 pagado.',
                       '<b>Para conversar:</b> ¿alguien ha usado Gamma o Canva? ¿Qué le pareció? La comparación sirve para elegir según lo que necesitas entregar.'))


def automatizar():
    R = [('Ruta rápida', ['gemini', 'slides'], 'Subes el informe a Canvas y pides «8 láminas con imágenes». Exportas a Presentaciones y ajustas.', 'Gratis'),
         ('Ruta fiel a tus fuentes', ['notebook'], 'Subes PDF o actas, revisas el esquema y generas la presentación. Descargas .pptx.', 'Gratis, con marca de agua'),
         ('Ruta de diseño', ['gamma'], 'Pegas el texto: Gamma arma el diseño y las imágenes con IA. Exportas a .pptx.', 'Gasta créditos'),
         ('Ruta a medida', ['claude', 'napkin'], 'Claude arma el .pptx con tu esquema y notas; Napkin convierte un párrafo en diagrama.', 'Gratis, con límites')]
    c = ''.join(f'<article class="card v3-ruta anim" style="--d:{k + 2}"><div class="lg-fila lg-chica">{"".join(logo(x) for x in hs)}</div><h3>{t}</h3><p>{x}</p><p class="v3-costo">{co}</p></article>'
                for k, (t, hs, x, co) in enumerate(R))
    return slide('Automatiza: del documento a las láminas, con imágenes', B['m2t3'],
                 cab('Módulo 2 · Tema 3 · Cuatro rutas', 'Automatiza: del documento a las láminas, con imágenes') +
                 f'\n  <div class="grid-4 crece">{c}</div>\n  ' +
                 '<div class="banda anim" style="--d:7"><span class="ico-b">🖼️</span><p><b>Imágenes:</b> pídelas en el mismo pedido, o aparte en Gemini o ChatGPT. Siempre con datos inventados.</p></div>\n  ' +
                 fuente('Fuentes: Google (s. f.), «Create docs, apps & more with Canvas»; Google (s. f.), «Generate a slide deck»; Napkin AI (s. f.).'),
                 notas('Cuatro rutas para automatizar: la rápida (Canvas → Presentaciones), la fiel a tus fuentes (Gemini Notebook, la del hack 3), la de diseño (Gamma) y la a medida (Claude crea el .pptx; Napkin, diagramas: 500 créditos por semana gratis, descarga PNG y PDF).',
                       'En todas, la versión 1 la arma la IA; lo que vale es lo que depuras: títulos con mensaje, una idea por lámina, datos revisados.',
                       '<b>Para conversar:</b> ¿cuál ruta te sirve para la presentación que dijiste antes?'))


# ================================================================ MÓDULO 2 · TEMA 4
def ias_planilla():
    T = [('chatgpt', 'Adjuntas .xlsx o .csv', 'Analiza y grafica. Gratis: 3 archivos al día.'),
         ('claude', 'Adjuntas o conectas Drive', 'Calcula y crea .xlsx con fórmulas.'),
         ('gemini', 'Adjuntas o «Agregar desde Drive»', 'Hasta 10 archivos. En modo Tarea crea la hoja.'),
         ('sheets', 'Dentro de la planilla', 'Extensión de ChatGPT, gratis con límites. Gemini en Hojas (=AI) es pagado.')]
    c = ''.join(f'<article class="card v3-tool anim" style="--d:{k + 2}">{logo(h)}<h3>{t}</h3><p>{x}</p></article>' for k, (h, t, x) in enumerate(T))
    pide = ''.join(f'<span class="v3-chip anim" style="--d:{k + 6}">{t}</span>' for k, t in enumerate(['Una fórmula para…', 'Encuentra el error en…', 'Recupera los datos de…', 'Crea la planilla desde mis datos…']))
    return slide('Las IA que sí leen tu planilla', B['m2t4'],
                 cab('Módulo 2 · Tema 4 · Y algunas la crean', 'Las IA que sí leen tu planilla') +
                 f'\n  <div class="grid-4 crece v3-tools">{c}</div>\n  <div class="v3-chips"><span class="mini-et">Pídele</span>{pide}</div>\n  ' +
                 charla('¿Qué planilla de tu trabajo te quita más tiempo?', 10) + '\n  ' +
                 fuente('Fuentes: OpenAI (2026), «File uploads and data analysis»; Anthropic (s. f.), «Create and edit files with Claude»; Google (s. f.), «Upload & analyze files in Gemini Apps».'),
                 notas('Antes decíamos «la IA no ve tu planilla: descríbela». Hoy varias la leen si la adjuntas o la conectas, y algunas la crean (lo vemos en el hack 4: Gemini en modo Tarea creó la hoja en Drive).',
                       'Límites del plan gratis al 03-12-2026: ChatGPT, 3 archivos al día; Gemini, hasta 10 archivos por pedido y contexto de 32 mil tokens (una planilla grande no cabe entera). Claude for Excel, Gemini en Hojas (función =AI) y Copilot en Excel son de pago.',
                       'Siempre con una copia con datos inventados: mismas columnas, otros valores.',
                       '<b>Para conversar:</b> que nombren la planilla que más tiempo les quita; usa una como ejemplo para el hack.'))


FORMAS = [
    ('Adjunto', 'upload', 'Subes el .xlsx o .csv al chat.', '«Adjunto ventas.xlsx: ¿qué mes vendió menos?»', 'Cuenta como archivo subido: usa una copia sin datos reales.'),
    ('Enlace', 'link', 'Pegas el enlace del archivo.', 'Solo funciona si es público y la IA puede navegar.', 'Un enlace privado de Drive no lo abre: pide iniciar sesión.'),
    ('Conector', 'workflow', 'Autorizas Drive u OneDrive una vez y la IA busca tus archivos.', 'Claude o Gemini leen una hoja de tu Drive.', 'Solo ve lo que tu cuenta puede abrir: revisa qué autorizas.'),
    ('MCP', 'layers', 'El estándar abierto detrás de los conectores: «como un USB-C para la IA».', 'Claude o ChatGPT conectados a una base de datos o a Drive.', 'Lo configura TI: no conectes datos de la empresa por tu cuenta.'),
    ('Extensión', 'puzzle', 'La IA trabaja dentro de la planilla abierta.', 'ChatGPT para Hojas de cálculo (menú Extensiones).', 'Duplica el archivo antes: puede equivocarse al editar.'),
]


def formas_archivo():
    items = [(t, f'<p class="tp-por">{ico(i)} {q}</p><p class="mini-et">Ejemplo</p><p class="tp-ej1">{e}</p><p class="mini-et">Cuidado</p><p class="tp-ojo">{o}</p>')
             for t, i, q, e, o in FORMAS]
    return slide('Cinco formas de darle tu archivo a la IA', B['m2t4'],
                 cab('Módulo 2 · Tema 4 · Clic en cada una', 'Cinco formas de darle tu archivo a la IA') + '\n  ' +
                 pestanas(items, 'tabs-g tabs-5') + '\n  ' + charla('¿Cuál de estas te permite usar tu empresa?') + '\n  ' +
                 fuente('Fuentes: Google (s. f.), «Upload & analyze files in Gemini Apps»; OpenAI (2026), «File uploads and data analysis»; Model Context Protocol (s. f.).'),
                 notas('De lo más simple a lo más integrado: adjunto, enlace, conector, MCP y extensión.',
                       'Enlace: es una deducción práctica, no un texto oficial: un archivo privado o «solo mi organización» pide iniciar sesión y la IA no lo abre. OpenAI y Anthropic aclaran que solo se accede a lo que la cuenta conectada puede abrir.',
                       'MCP (Model Context Protocol): el estándar abierto detrás de los conectores; su sitio lo compara con un puerto USB-C para la IA.',
                       '<b>Para conversar:</b> ¿tu empresa tiene reglas sobre conectar Drive o OneDrive a una IA? Es el puente al módulo 3, tema 4.'))


# ================================================================ MÓDULO 3 · TEMA 1
def no_es_buscador():
    return slide('Un chatbot no es un buscador', B['m3t1'],
                 cab('Módulo 3 · Tema 1 · Antes de investigar', 'Un chatbot no es un buscador') + f'''
  <div class="sino v3-sino crece">
    <article class="card si anim" style="--d:2"><p class="mini-et">{logo('google')} El buscador</p>
      <ul class="lista"><li>Recorre la web y guarda las páginas en un <b>índice</b>.</li><li>Te devuelve <b>páginas que ya existen</b>, ordenadas.</li><li>Tú lees, comparas y decides.</li></ul></article>
    <article class="card no anim" style="--d:3"><p class="mini-et">{logo('gemini', False)}{logo('chatgpt', False)}{logo('claude', False)} El chatbot</p>
      <ul class="lista"><li><b>Genera texto probable</b> con lo que aprendió.</li><li>Tiene <b>fecha de corte</b>: no sabe lo posterior.</li><li>Puede inventar con total seguridad.</li></ul></article>
    <article class="card v3-rag anim" style="--d:4"><p class="mini-et">{ico('search')} Chatbot que busca</p>
      <ul class="lista"><li>Busca primero y resume <b>con citas</b>.</li><li>Pero puede <b>leer mal</b> la fuente.</li><li>Abre cada enlace.</li></ul></article>
  </div>
  <div class="banda anim" style="--d:6"><span class="ico-b">🚀</span><p>No es un buscador, <b>pero bien usado te ahorra horas</b>: busca, lee, compara y resume por ti.</p></div>
  {charla('¿Para qué cosas confías en un chatbot y para cuáles prefieres Google?', 7)}
  {fuente('Fuentes: Google (s. f.), «How Search organizes information»; Amazon Web Services (s. f.); OpenAI (2025).')}''',
                 notas('El buscador recupera documentos que existen; el modelo de lenguaje genera la respuesta más probable. Por eso un chatbot sin búsqueda puede citar un estudio que no existe (alucinación: una afirmación plausible y falsa, dicha con seguridad; OpenAI, 2025).',
                       'Cuando el chatbot busca en la web o en tus archivos antes de responder (generación aumentada por recuperación, RAG) trae información actual y citas, pero no elimina los errores: puede leer mal la fuente (AWS, s. f.).',
                       '<b>Para conversar:</b> que cuenten para qué usan cada uno. Remata: hoy veremos los modos de la IA que sí investigan.'))


DEEP = [
    ('gemini', 'Deep Research', 'Gratis con límites', 'Plan editable; 5 a 10 min; informe con fuentes que se exporta a Documentos.'),
    ('chatgpt', 'Investigación profunda', 'Gratis, límite semanal', 'Informe con índice y fuentes; se descarga en Word o PDF.'),
    ('notebook', 'Fast y Deep Research', 'Gratis', 'Busca fuentes en la web y las suma a tu cuaderno.'),
    ('perplexity', 'Research', 'Plan pagado', 'Búsqueda con fuentes a la vista; informe descargable.'),
    ('google', 'Modo IA', 'En el buscador', 'Divide tu pregunta y busca cada parte en segundos.'),
    ('claude', 'Research', 'Plan pagado', 'Varias búsquedas desde distintos ángulos y tus conectores.'),
]


def deep_research():
    c = ''.join(f'<article class="card v3-dr anim" style="--d:{k + 2}"><div class="v3-dr-c">{logo(h, False)}<div><h3>{t}</h3><p class="v3-costo">{g}</p></div></div><p>{x}</p></article>'
                for k, (h, t, g, x) in enumerate(DEEP))
    return slide('Investigación profunda: la IA que lee por ti', B['m3t1'],
                 cab('Módulo 3 · Tema 1 · Al 03-12-2026', 'Investigación profunda: la IA que lee por ti') +
                 f'\n  <div class="grid-3 v3-drs crece">{c}</div>\n  ' +
                 charla('¿Alguien ya probó uno de estos? ¿Qué tal salió el informe?', 8) + '\n  ' +
                 fuente('Fuentes: Google (s. f.), «Use Deep Research in Gemini Apps»; OpenAI (2026), «Deep research FAQ»; Anthropic (s. f.), «Use research on Claude»; Google (s. f.), «Use AI Mode in Google Search».'),
                 notas('Seis formas de investigación con IA vigentes al 03-12-2026. Gemini Deep Research: gratis para mayores de 18 con límites diarios (en horas de alta demanda puede no estar disponible). ChatGPT investigación profunda: gratis con límite semanal. Claude Research y Perplexity Research: de pago. Microsoft retiró Deep Research de la app gratuita de Copilot el 18-08-2026.',
                       'Gemini Notebook: «Fast Research» encuentra fuentes rápido; «Deep Research» hace un plan y lee cientos de sitios en segundo plano (lo vemos en el hack 5).',
                       'Modo IA de Google: en español desde 2025; probarlo en vivo para ver si está disponible en tu cuenta.',
                       '<b>Para conversar:</b> si alguien lo usó, que cuente qué pidió y si revisó las fuentes.'))


def tipos_fuentes():
    T = [('Trabajan sobre tus documentos', ['notebook', 'claude'], 'alta', 'La respuesta queda anclada a lo que subiste y cita el pasaje.'),
         ('Investigan la web', ['gemini', 'perplexity'], 'media', 'Citan y enlazan, pero las citas fallan seguido: abre cada una.'),
         ('Recopilan fuentes', ['notebook', 'google'], 'media', 'Te encuentran fuentes; elegir cuáles sirven es tuyo.'),
         ('Chat sin búsqueda', ['chatgpt', 'gemini'], 'baja', 'No sirve para fuentes: inventa referencias con facilidad.')]
    c = ''.join(f'<article class="card v3-tipo {n} anim" style="--d:{k + 2}"><div class="lg-fila lg-chica">{"".join(logo(x, False) for x in hs)}</div><h3>{t}</h3><p>{x}</p>'
                f'<p class="v3-conf"><span class="v3-conf-b"><i></i><i></i><i></i></span>Confianza en sus fuentes: {n}</p></article>'
                for k, (t, hs, n, x) in enumerate(T))
    return slide('Cuatro tipos de herramientas, cuatro niveles de confianza', B['m3t1'],
                 cab('Módulo 3 · Tema 1 · Cómo trabajan con las fuentes', 'Cuatro tipos de herramientas, cuatro niveles de confianza') +
                 f'\n  <div class="grid-4 crece">{c}</div>\n  ' +
                 fuente('Fuentes: Hagar et al. (2025); Jaźwińska y Chandrasekar (2025).'),
                 notas('Clasificación para elegir: lo mejor con fuentes es trabajar sobre tus documentos (Gemini Notebook, Proyectos de ChatGPT y Claude). En un estudio con 300 documentos, ChatGPT y Gemini tuvieron alguna alucinación en el 40 % de las respuestas; NotebookLM, en el 13 % (Hagar et al., 2025). Mejor, no perfecto.',
                       'Las que investigan la web citan, pero en una prueba de 1.600 consultas, ocho buscadores con IA se equivocaron más del 60 % de las veces al identificar la noticia original (Jaźwińska y Chandrasekar, 2025).',
                       '<b>Para conversar:</b> ¿en cuál de los cuatro cae la herramienta que más usas?'))


def que_haces():
    return slide('Te piden lo esencial de una ley para mañana', B['m3t1'],
                 cab('Módulo 3 · Tema 1 · Votación · 20 segundos', 'Te piden lo esencial de la Ley 21.719 para mañana. ¿Qué haces?') + '''
  <article class="card contra-reloj votacion crece anim" style="--d:2" data-segundos="20">
    <div class="opciones">
      <button type="button" class="opcion"><span class="op-l">A</span><span class="op-t">Le pregunto a un chat sin búsqueda y copio la respuesta.</span></button>
      <button type="button" class="opcion"><span class="op-l">B</span><span class="op-t">Lanzo Deep Research y entrego su informe tal cual.</span></button>
      <button type="button" class="opcion" data-correcta><span class="op-l">C</span><span class="op-t">Bajo la ley de bcn.cl, la subo a Gemini Notebook y pregunto con citas.</span></button>
    </div>
    <div class="respuesta" hidden><p class="veredicto-chip chip-si">La C</p><p class="explica">Anclada a la fuente oficial, con citas que abres. La B sirve para un panorama, pero hay que abrir cada fuente.</p></div>
  </article>''',
                 notas('Votación de 20 segundos. La A no tiene fuentes y la ley cambió hace poco (la Ley 21.855 postergó su inicio al 15-10-2027): un chat sin búsqueda puede no saberlo.',
                       'La B no es mala para un panorama, pero entregarla tal cual es el error: las citas fallan seguido. La C trabaja sobre el texto oficial y cada afirmación trae su cita.',
                       '<b>Para conversar:</b> pide a quien votó B que defienda su opción en 30 segundos.'))


# ================================================================ MÓDULO 3 · TEMA 2
def valida():
    pr = ['¿Quién publica esta página y qué interés tiene?', 'Busca una fuente independiente que confirme este dato; si no la encuentras, dilo.',
          'Solo fuentes oficiales de Chile desde 2025 (site:gob.cl).', 'Cita textual la frase que respalda cada dato, con su página.',
          'Separa en dos columnas lo que dice la fuente y lo que tú infieres.']
    li = ''.join(f'<li class="anim" style="--d:{k + 4}">{prompt(p)}</li>' for k, p in enumerate(pr))
    return slide('Valida cada fuente, con ayuda de la IA', B['m3t2'],
                 cab('Módulo 3 · Tema 2 · Tres preguntas y cinco prompts', 'Valida cada fuente, con ayuda de la IA') + f'''
  <div class="dos-col crece" style="--cols:minmax(0,.8fr) minmax(0,1.2fr);--gap:24px;--alinea:stretch">
    <div class="col">
      <article class="card v3-q3 anim" style="--d:2"><p class="mini-et">A cada fuente</p>
        <p><b>{ico('user')} ¿Quién la publica?</b> Y con qué interés.</p><p><b>{ico('calendar')} ¿De cuándo es?</b> Sigue vigente.</p><p><b>{ico('quote')} ¿En qué se apoya?</b> Datos, ley, estudio.</p></article>
      <article class="card v3-sift anim" style="--d:3"><p class="mini-et">Lectura lateral (SIFT)</p><p><b>Detente</b> · <b>investiga</b> quién publica · <b>busca</b> otra cobertura · <b>rastrea</b> el original.</p></article>
    </div>
    <article class="card col anim" style="--d:3"><p class="mini-et">Pídeselo a la IA (con búsqueda web activada)</p><ul class="v3-prs">{li}</ul>
      <p class="tp-ojo">{ico('triangle-alert')} Sin búsqueda web, la IA no verifica: solo recuerda. Y en el plan gratis, la búsqueda profunda tiene límites.</p></article>
  </div>
  {charla('¿Qué haces tú hoy para saber si una página es confiable?', 9)}
  {fuente('Fuentes: Caulfield (2019); Meriam Library (2010).')}''',
                 notas('Las tres preguntas de siempre (autoría, fecha, respaldo) y la lectura lateral de Caulfield (2019): en vez de quedarse en la página, abrir otras pestañas para ver quién la publica.',
                       'Los cinco prompts sirven si la herramienta tiene acceso a internet (Gemini, ChatGPT con búsqueda, Perplexity). Sin acceso, la IA no puede verificar nada: responde de memoria.',
                       '«site:gob.cl» restringe la búsqueda a sitios del gobierno; en ChatGPT también se pueden elegir sitios.',
                       '<b>Para conversar:</b> que cuenten su truco para saber si una página es confiable; anota dos en voz alta.'))


def cuanto_se_equivoca():
    cards = [
        ('Ocho buscadores con IA, 1.600 consultas: ¿cuántas veces fallaron al citar la noticia original?', 'Más del 60 %', 'Y más de la mitad de las respuestas de Gemini y Grok 3 traían enlaces inventados o rotos (Jaźwińska y Chandrasekar, 2025).'),
        ('Más de 3.000 respuestas sobre noticias, en 14 idiomas: ¿cuántas tenían un problema importante?', '45 %', 'El 31 %, con problemas de fuentes (European Broadcasting Union, 2025).'),
        ('Con 300 documentos propios, ChatGPT y Gemini alucinaron en el 40 %. ¿Y NotebookLM?', '13 %', 'Mejor, no perfecto: el error típico es convertir una opinión en un hecho (Hagar et al., 2025).'),
    ]
    c = ''.join(f'''<article class="card contra-reloj anim" style="--d:{k + 2}" data-segundos="15">
      <p class="mini-et">Adivina {k + 1}</p><p class="frase">{q}</p>
      <div class="respuesta" hidden><p class="veredicto-chip chip-no">{r}</p><p class="explica">{x}</p></div>
    </article>''' for k, (q, r, x) in enumerate(cards))
    return slide('¿Cuánto se equivoca la IA con las fuentes?', B['m3t2'],
                 cab('Módulo 3 · Tema 2 · Adivina el porcentaje en el chat', '¿Cuánto se equivoca la IA con las fuentes?') +
                 f'\n  <div class="grid-3 crece">{c}</div>\n  ' +
                 '<div class="banda anim" style="--d:6"><span class="ico-b">🎯</span><p>Anclarla a tus documentos <b>reduce los errores, no los elimina</b>.</p></div>\n  ' +
                 fuente('Fuentes: Jaźwińska y Chandrasekar (2025); European Broadcasting Union (2025); Hagar et al. (2025).'),
                 notas('Que escriban un porcentaje en el chat antes de iniciar cada reloj. Gana quien se acerca más.',
                       'Tow Center (Columbia Journalism Review, 06-03-2025): 8 buscadores con IA, 1.600 consultas; más del 60 % de respuestas incorrectas; Perplexity 37 % de error y Grok 3, 94 %. EBU y BBC (22-10-2025): 22 medios públicos de 18 países; Gemini tuvo problemas significativos en el 76 % de sus respuestas.',
                       'Hagar, Agustianto y Diakopoulos (2025): NotebookLM falla menos porque se ciñe a tus documentos, pero también se equivoca, sobre todo al sobreinterpretar. Por eso, en el hack 6, cada afirmación trae su cita y se abre.',
                       '<b>Para conversar:</b> ¿te ha pasado que la IA te diera un dato falso? ¿Cómo te diste cuenta?'))


# ================================================================ MÓDULO 3 · TEMA 3
FORMATOS = [
    ('Informe ejecutivo', 'Alguien sin tiempo decide sin leer todo.', ['Contexto', 'Qué se revisó', 'Hallazgos', 'Recomendación'],
     'Con el informe adjunto, escribe un resumen ejecutivo de media página: Contexto / Qué se revisó / 3 hallazgos / Recomendación: «Recomiendo que [área] haga [acción] porque…».'),
    ('Minuta', 'Registro de lo acordado; no es una transcripción.', ['Fecha y asistentes', 'Temas', 'Acuerdos', 'Tareas: qué, quién, plazo'],
     'De estas notas, haz una minuta: fecha y asistentes / temas (1 línea c/u) / acuerdos / tabla Qué–Quién–Plazo / próxima reunión. No transcribas.'),
    ('Memo interno', 'Informar o pedir algo a un área.', ['Para · De · Asunto', 'Propósito', 'Contexto', 'Detalle', 'Acción y fecha'],
     'Redacta un memo: Para [área] / De [yo] / Asunto concreto / propósito / contexto / detalles de mayor a menor / qué deben hacer y cuándo.'),
    ('Tabla comparativa', 'Elegir entre opciones con los mismos criterios.', ['Criterios', 'Puntaje 1-5', 'Total', 'Decisión'],
     'Compara estas 3 cotizaciones en una tabla: precio, plazo, garantía y pago (1 a 5). Total y recomendación en 2 líneas. Si falta un dato, «sin dato».'),
    ('Problema y solución', 'Convencer a la jefatura de un cambio.', ['Situación', 'Complicación', 'Pregunta', 'Respuesta + 3 razones'],
     'Ordena esto en Situación / Complicación / Pregunta / Respuesta, y da 3 razones de la más a la menos fuerte.'),
    ('Preguntas frecuentes', 'Las mismas consultas se repiten.', ['Pregunta tal cual', 'Respuesta corta', 'Paso o contacto'],
     'De estos correos, agrupa las 5 preguntas más repetidas y respóndelas en 2 líneas, partiendo por la respuesta.'),
]


def formatos():
    items = []
    for t, cu, est, pr in FORMATOS:
        e = '<span class="fm-fl">→</span>'.join(f'<span class="fm-p">{x}</span>' for x in est)
        items.append((t, f'<p class="tp-por"><b>Cuándo:</b> {cu}</p><p class="mini-et">Estructura</p><div class="fm-est">{e}</div><p class="mini-et">Pídeselo así</p>{prompt(pr)}'))
    return slide('Formatos para ordenar información', B['m3t3'],
                 cab('Módulo 3 · Tema 3 · Clic en cada formato', 'Formatos para ordenar información') + '\n  ' +
                 pestanas(items, 'tabs-v') + '\n  ' + charla('¿Qué formato te piden más en tu trabajo?') + '\n  ' +
                 fuente('Fuentes: Writing@CSU (s. f.); Loughborough University (s. f.); University of South Carolina (s. f.); Carnegie Mellon University (s. f.).'),
                 notas('Seis formatos de uso laboral, cada uno con su estructura y el prompt que la pide. Todos comparten la idea principal arriba y la acción clara al final.',
                       'Informe ejecutivo: se escribe al final y no pasa del 5 al 10 % del documento (Writing@CSU). Minuta: decisiones, acciones y responsables; no es un registro literal (Loughborough). Tabla comparativa: criterios y escala (University of South Carolina). Problema y solución: la pirámide de Minto (Situación, Complicación, Pregunta, Respuesta). Preguntas frecuentes: el gobierno de Gales las desaconseja como documento principal; úsalas como apoyo interno.',
                       '<b>Para conversar:</b> que digan qué formato les piden más; ábrelo y lee su prompt.'))


def herramienta_formato():
    F = [('docs', 'Informe, memo, minuta', 'Escribes donde lo vas a entregar, con Gemini al lado.'),
         ('gemini', 'Una página, infografía', 'Canvas crea y edita; imprime o guarda en PDF (hack 7).'),
         ('notebook', 'Informe desde tus fuentes', 'Se ciñe a tus documentos; trae informes y mapa mental.'),
         ('sheets', 'Tabla comparativa', 'Puntajes con fórmulas que puedes comprobar.'),
         ('napkin', 'Diagrama', 'Convierte un párrafo en esquema; PNG gratis.'),
         ('claude', 'Word o Excel listo', 'Crea el .docx o .xlsx con tu estructura.')]
    c = ''.join(f'<article class="card v3-hf anim" style="--d:{k + 2}">{logo(h)}<h3>{t}</h3><p>{x}</p></article>' for k, (h, t, x) in enumerate(F))
    return slide('Qué herramienta para cada formato', B['m3t3'],
                 cab('Módulo 3 · Tema 3 · Y en qué se diferencian', 'Qué herramienta para cada formato') +
                 f'\n  <div class="grid-3 crece v3-hfs">{c}</div>\n  ' +
                 '<div class="banda anim" style="--d:8"><span class="ico-b">🧭</span><p><b>La diferencia:</b> Canvas crea libremente; Gemini Notebook se ciñe a tus fuentes; Napkin solo dibuja.</p></div>\n  ' +
                 fuente('Fuentes: Google (s. f.), «Create docs, apps & more with Canvas»; Google (s. f.), «Información sobre Gemini Notebook»; Napkin AI (s. f.); Anthropic (s. f.), «Create and edit files with Claude».'),
                 notas('Seis herramientas para seis necesidades. La elección depende de dónde lo vas a entregar y de cuánto debe ceñirse a tus fuentes.',
                       '<b>Para conversar:</b> ¿en qué herramienta entregas hoy tus informes? Si es Word, Claude o Documentos + exportar sirven igual.'))


def flujo_investigar():
    pasos = [('gemini', 'Panorama', 'Deep Research con tu pregunta.'),
             ('search', 'Eliges', 'Abres y validas 3 a 5 fuentes.'),
             ('notebook', 'Analizas', 'Las subes al cuaderno y preguntas con citas.'),
             ('docs', 'Redactas', 'El informe breve, en Documentos.'),
             ('napkin', 'Visualizas', 'Una infografía o un diagrama.'),
             ('circle-check', 'Revisas', 'Cada dato contra su fuente.')]
    def marca(x):
        return logo(x, False) if x in H else f'<span class="v3-wf-i">{ico(x)}</span>'
    ps = ''.join(f'<li class="v3-wf-p anim" style="--d:{k + 2}"><span class="v3-wf-n">{k + 1}</span>{marca(h)}<h3>{t}</h3><p>{x}</p></li>' for k, (h, t, x) in enumerate(pasos))
    mini = [('Para presentar', ['notebook', 'slides'], 'Fuentes → Studio → Presentación → depuras en Presentaciones.'),
            ('Para planillas', ['gemini', 'sheets'], 'Modo Tarea crea la hoja → compruebas la fórmula sumando a mano.')]
    m = ''.join(f'<article class="card v3-mini anim" style="--d:{k + 8}"><p class="mini-et">{t}</p><div class="lg-fila lg-chica">{"".join(logo(x, False) for x in hs)}</div><p>{x}</p></article>'
                for k, (t, hs, x) in enumerate(mini))
    return slide('Combina herramientas: de la pregunta al informe', B['m3t3'],
                 cab('Módulo 3 · Tema 3 · Un flujo de trabajo para investigar', 'Combina herramientas: de la pregunta al informe') +
                 f'\n  <ol class="v3-wf">{ps}</ol>\n  <div class="grid-2 v3-minis crece">{m}</div>\n  ' +
                 charla('¿Qué tarea repetida de tu semana podrías convertir en un flujo así?', 10),
                 notas('Ninguna herramienta hace todo bien: el flujo combina la que encuentra (Deep Research), la que se ciñe a tus fuentes (Gemini Notebook), la que redacta (Documentos) y la que visualiza (Napkin o Canvas). Tú validas y revisas: pasos 2 y 6.',
                       'Los dos flujos cortos son los de los hacks 3 y 4.',
                       '<b>Para conversar:</b> que propongan una tarea repetida; arma su flujo en voz alta con el grupo, herramienta por herramienta.'))


def tablero():
    T = [('claude', 'Artifacts', 'Un tablero interactivo desde tu .csv.'),
         ('gemini', 'Canvas', 'Una página web con gráficos desde tus datos.'),
         ('chatgpt', 'Análisis de datos', 'Gráficos desde tu planilla adjunta.'),
         ('looker', 'Looker Studio', 'Tablero gratis conectado a tu Hoja de cálculo.')]
    c = ''.join(f'<div class="v3-tb-h anim" style="--d:{k + 2}">{logo(h, False)}<div><b>{t}</b><p>{x}</p></div></div>' for k, (h, t, x) in enumerate(T))
    boceto = '''<figure class="v3-dash anim" style="--d:3" aria-label="Boceto del tablero que se pide: tres indicadores, un gráfico de barras y una tabla">
      <div class="dh-kpis"><span><b>186</b>despachos</span><span><b>3</b>atrasados</span><span><b>95</b>cajas/sem.</span></div>
      <div class="dh-barras"><i style="--h:40%"></i><i style="--h:62%"></i><i style="--h:30%"></i><i style="--h:78%"></i><i style="--h:55%"></i><i style="--h:70%"></i></div>
      <div class="dh-tabla"><i></i><i></i><i></i></div>
      <figcaption>Boceto de lo que se pide · no es un resultado de IA</figcaption></figure>'''
    return slide('Visualiza tus datos: un tablero con IA', B['m3t3'],
                 cab('Módulo 3 · Tema 3 · Presentar con datos', 'Visualiza tus datos: un tablero con IA') + f'''
  <div class="dos-col crece" style="--cols:minmax(0,1fr) minmax(0,1fr);--gap:26px;--alinea:center">
    <div class="col">{c}
      <div class="anim" style="--d:6"><p class="mini-et">El prompt</p>{prompt('Con estos datos (CSV adjunto, ficticios), crea un tablero de una página: 3 indicadores arriba, un gráfico de barras por semana y una tabla filtrable por [proveedor]. Usa solo estos datos; si una columna está vacía, avísame.')}</div>
    </div>
    {boceto}
  </div>
  {charla('¿Qué indicador de tu área te gustaría ver así cada lunes?', 8)}
  {fuente('Fuentes: Anthropic (s. f.), «What are artifacts»; Google (s. f.), «Create docs, apps & more with Canvas».')}''',
                 notas('Un tablero muestra en una pantalla lo que importa: indicadores arriba, tendencia al medio, detalle abajo. Claude (artifacts) y Gemini Canvas lo crean como página interactiva desde tus datos; ChatGPT hace gráficos desde la planilla; Looker Studio es la herramienta gratuita de Google para tableros conectados a Hojas de cálculo.',
                       'El boceto de la derecha es el esquema de lo que se pide, con los datos ficticios del informe de bodega del hack 7; no es un resultado generado. Si hay tiempo, pruébalo en vivo en Canvas o Claude con un CSV inventado.',
                       '<b>Para conversar:</b> que digan qué indicador mirarían cada lunes; con eso se arma el prompt.'))


# ================================================================ MÓDULO 3 · TEMA 4
PRIV = [
    ('chatgpt', 'Gratis, Go, Plus y Pro', 'Sí, por defecto', 'Puede haber', 'Chat temporal: 30 días'),
    ('gemini', 'Cuenta personal', 'Sí, con el historial', 'Sí, una muestra', '18 meses; lo revisado, hasta 3 años'),
    ('notebook', 'Cuenta personal', 'No, salvo tus comentarios', 'Solo tus comentarios', 'Los comentarios, hasta 3 años'),
    ('claude', 'Gratis, Pro y Max', 'Tú eliges', 'Lo marcado por seguridad', '5 años si aceptas; si no, 30 días'),
    ('copilot', 'Cuenta personal', 'Sí', 'Sí, no se apaga', '18 meses'),
]


def politicas():
    f = ''.join(f'<tr class="anim" style="--d:{k + 2}"><td class="bm-h">{logo(h)}<small>{p}</small></td><td>{a}</td><td>{b}</td><td>{c}</td></tr>'
                for k, (h, p, a, b, c) in enumerate(PRIV))
    return slide('¿Qué hacen con lo que escribes?', B['m3t4'],
                 cab('Módulo 3 · Tema 4 · Políticas de privacidad al 03-12-2026', '¿Qué hacen con lo que escribes?') + f'''
  <table class="tabla v3-bench v3-priv crece anim" style="--d:1"><thead><tr><th>Herramienta</th><th>¿Entrena con tus chats?</th><th>¿Los lee una persona?</th><th>¿Cuánto se guarda?</th></tr></thead><tbody>{f}</tbody></table>
  <div class="banda anim" style="--d:8"><span class="ico-b">💳</span><p><b>Pagar no te hace dueño:</b> un plan individual sigue reglas de consumidor. Los planes de empresa no entrenan por defecto, pero tu empresa puede ver tus chats.</p></div>
  {fuente('Fuentes: OpenAI (2026), «How your data is used»; Google (2026), «Centro de privacidad de las Apps con Gemini»; Anthropic (s. f.), «Is my data used for model training?»; Microsoft (s. f.), «Privacy FAQ for Microsoft Copilot».')}''',
                 notas('Leído en las páginas oficiales el 03-12-2026. ChatGPT: entrena por defecto; se apaga en Configuración → Controles de datos → «Mejorar el modelo para todos». Ojo: el pulgar arriba o abajo vuelve entrenable esa conversación. Prensa (404 Media, 14-09-2026) reportó contratistas que leen chats reales.',
                       'Gemini: entrena si el historial está activado; un subconjunto de chats lo revisan personas y eso se guarda hasta 3 años aunque lo borres. Gemini Notebook: no entrena salvo que envíes comentarios. Claude: desde el 28-08-2025 lo eliges tú; si aceptas, se guarda 5 años. Copilot personal: entrena (se apaga en Privacidad) y la revisión humana no se puede desactivar.',
                       'La conclusión «pagar no da protección empresarial» sale de comparar los términos: Plus, Pro, Claude Pro y Max se rigen por términos de consumidor. ChatGPT Business o Enterprise, Gemini en Workspace, Claude Team y Copilot con cuenta de trabajo no entrenan por defecto; en ChatGPT Business el administrador puede ver y exportar las conversaciones.',
                       '<b>Para conversar:</b> ¿alguien sabía que el pulgar arriba cambia algo? ¿Quién revisó alguna vez su configuración de privacidad?'))


def mitos_privacidad():
    M = [('«Si pago ChatGPT Plus, no entrenan con mis chats.»', 'Mito', 'Plus sigue reglas de consumidor: entrena por defecto hasta que lo apagas.'),
         ('«Si borro un chat de Gemini, desaparece todo.»', 'Mito', 'Lo que revisó una persona se guarda hasta 3 años.'),
         ('«Dar 👍 a una respuesta no cambia nada.»', 'Mito', 'En ChatGPT, el pulgar vuelve entrenable esa conversación.')]
    c = ''.join(f'''<article class="card contra-reloj anim" style="--d:{k + 2}" data-segundos="15">
      <p class="mini-et">Afirmación {k + 1}</p><p class="frase">{q}</p>
      <div class="respuesta" hidden><p class="veredicto-chip chip-no">{r}</p><p class="explica">{x}</p></div>
    </article>''' for k, (q, r, x) in enumerate(M))
    return slide('Privacidad: ¿mito o realidad?', B['m3t4'],
                 cab('Módulo 3 · Tema 4 · Contra el reloj', 'Privacidad: ¿mito o realidad?') +
                 f'\n  <div class="grid-3 crece">{c}</div>\n  ' +
                 '<div class="banda anim" style="--d:6"><span class="ico-b">🛡️</span><p><b>Antes de usarla:</b> apaga el entrenamiento, usa el chat temporal y no des 👍 en conversaciones sensibles.</p></div>\n  ' +
                 fuente('Fuentes: OpenAI (2026), «How your data is used»; Google (2026), «Centro de privacidad de las Apps con Gemini».'),
                 notas('Tres afirmaciones de 15 segundos: «mito» o «realidad» en el chat. Las tres son mito.',
                       '<b>Para conversar:</b> ¿qué cambiarías hoy en tu configuración? Pide que lo hagan en vivo: en ChatGPT, Controles de datos; en Gemini, «Historial de Gemini».'))


# ================================================================ HACKS Y ACTIVIDADES
DEMOS = {
    1: 'https://gemini.google.com/app/f99a818a2844cc87',
    2: 'https://gemini.google.com/app/22c120c6886a53bf',
    3: 'https://notebook.google.com/notebook/b3fe128a-7068-42e9-b8df-2529612c9b5c',
    4: 'https://gemini.google.com/app/39f08d93fccce2dd',
    5: 'https://notebook.google.com/notebook/02d0b663-b5f5-4b81-b608-da8beaf9ef5a',
    6: 'https://notebook.google.com/notebook/9590c91b-1887-4a73-8b31-de68185f56a8',
    7: 'https://gemini.google.com/app/f6dd69c42aa5fb8a',
    8: 'https://gemini.google.com/app/77c0eb1cabe5679a',
}


def hack_en_tema(n):
    s = l_hacks.hack(n)
    boton = (f'<a class="btn sec hp-demo anim" style="--d:6" href="{DEMOS[n]}" target="_blank" rel="noopener">'
             f'{ico("external-link")}<span>Abrir la demostración</span></a>')
    s = s.replace('</p>\n    </div>\n    <figure', '</p>\n      ' + boton + '\n    </div>\n    <figure', 1)
    return s.replace('<aside class="notas">',
                     '<aside class="notas"><p><b>Demostración en vivo:</b> «Abrir la demostración» abre la conversación real del 03-12-2026; solo se abre con la cuenta de Google del relator que la hizo (con otra cuenta, muestra la captura).</p>', 1)


def _entrega(lista, t):
    for s in lista:
        if f'data-titulo="tu entrega: {t.lower()}"' in s.lower():
            txt = re.search(r'<p class="entrega-txt">(.*?)</p>', s, re.S).group(1)
            crit = re.findall(r'<div class="criterio"><p class="peso">(.*?)</p><p>(.*?)</p></div>', s, re.S)
            return txt, crit
    return '', []


def actividad(n, mod, tema, nombre, lista):
    nombre = nombre[0].upper() + nombre[1:]
    txt, crit = _entrega(lista, nombre)
    txt = re.split(r'(?<=\.)\s+', txt.strip(), 1)[0]  # la primera oración; el resto está en la banda y la rúbrica
    cr = ''.join(f'<span class="act-cr"><b>{p}</b>{re.sub(r"<[^>]+>", "", t)[:70].rsplit(" ", 1)[0]}…</span>' if len(re.sub(r"<[^>]+>", "", t)) > 72
                 else f'<span class="act-cr"><b>{p}</b>{re.sub(r"<[^>]+>", "", t)}</span>' for p, t in crit)
    return slide(f'Actividad {n}: {nombre}', B[f'm{mod}t{tema}'], f'''<header class="cab"><p class="kicker anim"><span class="act-chip">Actividad {n} de 8</span> Módulo {mod} · Tema {tema} · La haces en la sala</p><h1 class="anim" style="--d:1">{nombre}</h1></header>
  <div class="dos-col crece" style="--cols:minmax(0,1fr) minmax(0,1.05fr);--gap:26px;--alinea:center">
    <div class="col">
      <article class="card anim" style="--d:2"><p class="mini-et">Lo que entregas</p><p class="act-txt">{txt}</p></article>
      <div class="act-crs anim" style="--d:3"><p class="mini-et">Cómo se evalúa</p>{cr}</div>
    </div>
    <a class="v3-pantalla anim" style="--d:3" href="plantillas/entrega-m{mod}-{tema}.html" target="_blank" rel="noopener">
      <div class="hk-marco"><div class="hk-barra"><i></i><i></i><i></i><span>Plantilla guiada · actividad {n}</span></div>
      <img src="img/act-m{mod}-{tema}.jpg" alt="La plantilla guiada de la actividad {n}, en el paso 1 con el ejemplo cargado"></div>
      <span class="v3-pantalla-et">{ico('mouse-pointer-click')}Abrir la plantilla</span></a>
  </div>
  <div class="banda anim" style="--d:5"><span class="ico-b">⏳</span><p><b>Ahora solo la miras:</b> la haces en la sala, con su plantilla y el prompt listo. Se sube en el aula: Módulo {mod} → Tema {tema} → «Entrega y revisión docente».</p></div>''',
                 notas(f'Actividad {n}: muéstrala en 30 segundos. Clic en la captura para abrir la plantilla y mostrar el paso 1 (ejemplo y prompt listo).',
                       'No se hace ahora: se trabaja en la sala, después de los cuatro temas del módulo.',
                       f'Texto completo de «Lo que entregas» del aula: {re.sub(r"<[^>]+>", "", txt)}'))


# ---------------------------------------------------------------- misión: las cuatro actividades del módulo, como botones
# Pedido del 07-12-2026: los anuncios de actividad salen del recorrido de cada tema y pasan a la lámina «Misión» del
# módulo, como botones que abren qué hacer → qué entregar → dónde se sube (con el enlace a su tarea en Moodle).
# Tareas «Entrega y revisión docente» del curso 2 (ids leídos en el aula el 04-12-2026).
TAREAS = {(2, 1): 325, (2, 2): 326, (2, 3): 327, (2, 4): 328, (3, 1): 329, (3, 2): 330, (3, 3): 331, (3, 4): 332}
MOODLE = 'https://formacion.empoderatech.com/mod/assign/view.php?id='


def mision4(mod, lista):
    from comunes import ENTREGAS, GEMINI
    from l_salas_cierre import ESENCIAL, ICONOS
    parte = B['s1'] if mod == 2 else B['s2']
    tarj, vent = [], []
    for k, (m, t, tema, practica) in enumerate(e for e in ENTREGAS if e[0] == mod):
        n = k + 1 + (0 if mod == 2 else 4)
        a, b = ESENCIAL[(m, t)]
        txt, crit = _entrega(lista, practica)
        cr = ''.join(f'<span class="act-cr"><b>{p}</b>{re.sub(r"<[^>]+>", "", c)}</span>' for p, c in crit)
        tarj.append(f'''<article class="card tarjeta-ico mis4 v3-mis-b anim" style="--d:{k + 1}" role="button" tabindex="0" data-popup="act-{m}-{t}" aria-label="Actividad {n}: {practica}. Abrir qué hacer, qué entregar y dónde se sube"><span class="pipe-ico">{ico(ICONOS[(m, t)])}</span><p class="mis4-n">Actividad {n}</p><h3>{practica}</h3><ul><li>{a}</li><li>{b}</li></ul><span class="v3-mis-ver">{ico('mouse-pointer-click')}Abrir la actividad</span></article>''')
        vent.append(f'''<template id="pop-act-{m}-{t}"><div class="pop-ancho pa">
    <p class="kicker">Actividad {n} de 8 · Módulo {m} · Tema {t} · {tema}</p>
    <h3>{practica}</h3>
    <ol class="pa-pasos">
      <li><p class="pa-et"><b>1</b>Qué hacer</p><ul><li>{a}</li><li>{b}</li></ul>
        <a class="btn sec" href="plantillas/entrega-m{m}-{t}.html" target="_blank" rel="noopener">{ico('pen-line')}<span>Abrir la plantilla guiada</span></a></li>
      <li><p class="pa-et"><b>2</b>Qué entregar</p><p class="pa-txt">{txt}</p><div class="act-crs"><p class="mini-et">Cómo se evalúa</p>{cr}</div></li>
      <li><p class="pa-et"><b>3</b>Dónde se sube</p><p class="pa-ruta">Módulo {m} → Tema {t} → «Entrega y revisión docente»</p><p class="pa-txt">Ahí: «Agregar entrega» → adjunta tu archivo → «Guardar cambios».</p>
        <a class="btn" href="{MOODLE}{TAREAS[(m, t)]}" target="_blank" rel="noopener">{ico('graduation-cap')}<span>Abrir la tarea en Moodle</span></a></li>
    </ol>
  </div></template>''')
    perplexity = '' if mod == 2 else f'<a class="btn sec" href="https://www.perplexity.ai/" target="_blank" rel="noopener">{ico("search")}<span>Abrir Perplexity</span></a>'
    roles = ('En la sala: una persona facilita, otra comparte su avance y otra revisa con la rúbrica.' if mod == 2
             else 'Los roles rotan: otras personas facilitan, comparten y revisan.')
    return f'''<section class="slide v3-mis" data-titulo="Misión: entregas del módulo {mod}" data-parte="{parte}">
  <header class="cab"><p class="kicker">Salas · Módulo {mod} · Cuatro actividades, una por tema · Clic en cada una</p><h1>Misión: tus cuatro entregas del módulo {mod}</h1></header>
  <div class="grid-4 crece">
    {''.join(tarj)}
  </div>
  <div class="mis4-pie anim" style="--d:5">
    <p>{ico('clock')}<span>Una hora: unos 13 minutos por actividad · los últimos 8, revisión cruzada con la rúbrica</span></p>
    <div class="acciones"><a class="btn" href="{AULA}" target="_blank" rel="noopener">{ico('graduation-cap')}<span>Abrir el aula</span></a><a class="btn sec" href="{GEMINI}" target="_blank" rel="noopener"><img class="btn-logo" src="img/gemini.svg" alt=""><span>Abrir Gemini</span></a>{perplexity}</div>
  </div>
  <p class="mis4-roles">{roles}</p>
  {''.join(vent)}
  {notas(f'Aquí se explican las cuatro actividades del módulo {mod}, una por tema: clic en cada tarjeta y se abre qué hacer, qué entregar y dónde se sube. Un minuto por actividad.',
         'En cada ventana: «Abrir la plantilla guiada» muestra el paso 1 con el ejemplo y el prompt listo; «Abrir la tarea en Moodle» lleva a su «Entrega y revisión docente» (pide iniciar sesión en el aula).',
         'El orden sugerido es el de los temas; si alguien ya tiene avanzada una, que siga con la que le falta. Solo datos de prueba: nada de nombres, RUT ni montos reales.')}
</section>'''


# ================================================================ CIERRE
def aprendimos():
    A = [('✍️', 'Escribir', 'Siete decisiones antes de escribir.'), ('🎯', 'Pedir', 'Técnicas y restricciones precisas.'),
         ('🖥️', 'Presentar', 'Esquema primero; la IA arma, tú depuras.'), ('🧮', 'Calcular', 'La IA lee tu planilla; tú compruebas.'),
         ('🔎', 'Investigar', 'Un chatbot no es un buscador.'), ('✅', 'Validar', 'Cada dato, con su fuente abierta.'),
         ('🧭', 'Organizar', 'Formato, flujo y tablero.'), ('🔒', 'Cuidar', 'Pagar no te hace dueño de tus datos.')]
    c = ''.join(f'<article class="card v3-ap anim" style="--d:{k + 1}"><span class="v3-ap-e">{e}</span><div><h3>{t}</h3><p>{x}</p></div></article>' for k, (e, t, x) in enumerate(A))
    return slide('Lo que aprendimos hoy', B['ci'],
                 cab('Cierre · Ocho temas en ocho líneas', 'Lo que aprendimos hoy') +
                 f'\n  <div class="grid-4 v3-aps crece">{c}</div>\n  ' +
                 '<div class="chat charla anim" style="--d:9">' + ico('mic') + '<span><b>Pregunta abierta:</b> ¿qué de todo esto vas a usar mañana en tu trabajo? Micrófono o chat.</span></div>',
                 notas('Recorre las ocho ideas en un minuto, una por tema.',
                       'Deja la pregunta abierta: dale el micrófono a dos o tres personas. Si nadie parte, pregunta directamente a quien compartió un caso en las salas.'))


def gracias():
    letras = ''.join(f'<span style="--k:{k}">{c}</span>' for k, c in enumerate('¡Gracias!'))
    caras = ''.join(f'<img src="img/equipo-{f}.jpg" alt="{n}" style="--k:{k}">' for k, (f, n, _, _) in enumerate(EQUIPO))
    return f'''<section class="slide v3-gracias" data-titulo="¡Muchas gracias!" data-parte="{B['ci']}" data-pie="no">
  <div class="v3-aurora no-pptx" aria-hidden="true"><i></i><i></i><i></i></div>
  <img class="empo empo-gr" src="img/empo-1.webp" alt="" aria-hidden="true" decoding="async">
  <div class="v3-gr">
    <video class="v3-gr-logo solo-web" data-video-lamina autoplay muted loop playsinline preload="auto" aria-hidden="true"><source src="video/etech-logo-encendido.webm" type="video/webm"></video>
    <img class="v3-intro-fijo v3-gr-fijo" src="img/etech-logo-encendido-blanco.svg" alt="Empoderatech">
    <h1 class="v3-gr-t" aria-label="¡Gracias!">{letras}</h1>
    <p class="v3-gr-s anim" style="--d:4">Hoy escribiste, calculaste e investigaste con IA. <b>Mañana, en tu trabajo.</b></p>
    <div class="v3-gr-eq anim" style="--d:5">{caras}<span>El equipo de Empoderatech</span></div>
    <p class="v3-intro-f anim" style="--d:6">{ico('calendar')}<span>Nos vemos el lunes 14 de diciembre, 18:00 · Taller 3: módulos 4 y 5</span></p>
    <p class="ps-chat anim" style="--d:7">{ico('message-circle')}<span>Despídete con un emoji que diga cómo te vas</span></p>
  </div>
  {notas('Agradece y recuerda subir las ocho actividades al aula. Pide el emoji de despedida y lee algunos en voz alta.')}
</section>'''


# ================================================================ ARMADO
def aplicar(lista):
    """lista: las láminas de la versión acotada (con marcadores <!--EXP:…-->). Devuelve la versión 3."""
    import l_v4
    for r in l_v4.REFS:
        if r not in NUEVAS_REFS:
            NUEVAS_REFS.append(r)
    registrar_refs()
    por = {}
    for s in lista:
        m = re.search(r'data-titulo="([^"]*)"', s)
        por[m.group(1) if m else s.strip()] = s

    def t(x):
        return por[x]

    def sin_hacks(s):
        return s.replace('Después vienen los hacks de este módulo (un minuto cada uno, para usarlos en la sala) y se abren las salas.', 'Después se abren las salas.')
    E = l_hacks  # noqa

    salida = [intro(), t('Portada'), equipo(), gancho(), t('¿Dónde estamos?'), ruta(t('La ruta de hoy')),
              actividad_intro(t('Hoy te llevas ocho entregas')), metodo()]

    # Módulo 2
    salida += [portadilla('m2t1', '05', 'Módulo 2 · Tema 1', 'Redacción y comunicación con IA',
                          '¿Le escribes igual a tu jefatura que a un proveedor?', ['gemini', 'docs', 'gmail']),
               decisiones(), combinador(),
               conversemos(B['m2t1'], 'Conversemos: tus trucos para escribir', '¿Qué truco usas tú para que la IA escriba como tú?',
                           ['Le pego un correo mío de ejemplo', 'Le digo «de usted»', 'Le pido tres versiones', 'Lo dicto con la voz'],
                           notas('Micrófono abierto, 2 minutos: que dos o tres personas cuenten su técnica. Las pistas son ejemplos para destrabar si nadie parte.',
                                 'Anota en voz alta las técnicas que aparezcan: varias son las del tema 2 (ejemplos, restricciones, plantilla).')),
               escribir_con_ia(), l_hacks4.hack1()]
    salida += [portadilla('m2t2', '06', 'Módulo 2 · Tema 2', 'Prompting (segunda parte)', '', ['gemini', 'chatgpt', 'claude'],
                          'v3-sec-prompt', ARMA_PROMPT, lead='Del prompt básico a instrucciones precisas que se reutilizan'),
               tres_tecnicas(), tecnicas(), restricciones(), que_tecnica()]
    salida += [portadilla('m2t3', '07', 'Módulo 2 · Tema 3', 'Presentaciones con IA', '¿Qué hace que una presentación te aburra?',
                          ['gemini', 'notebook', 'slides', 'gamma'], 'v3-sec-negra', DECK),
               l_v4.crear_presentacion(), benchmark()]
    salida += [portadilla('m2t4', '08', 'Módulo 2 · Tema 4', 'Planillas de cálculo con IA', '', ['sheets', 'gemini', 'chatgpt', 'claude'],
                          'v3-sec-celdas', CELDAS, lead='Que la IA lea, cree y explique tu planilla; tú compruebas'),
               ias_planilla(), formas_archivo(), l_hacks4.hack2(logos)]
    # Salas 1
    demo = [s for s in lista if 'data-titulo="Demostración en vivo' in s]
    plen = [s for s in lista if 'data-titulo="Plenaria: módulo' in s]
    salida += [mision4(2, lista), sin_hacks(demo[0]), t('Abre tus plantillas: módulo 2'),
               sala(t('A trabajar: módulo 2')), plen[0], receso(t('Receso'))]
    # Módulo 3
    salida += [portadilla('m3t1', '09', 'Módulo 3 · Tema 1', 'Herramientas de IA para investigar',
                          '¿Dónde buscas primero cuando necesitas averiguar algo?', ['gemini', 'notebook', 'perplexity', 'google'], 'v3-sec-radar', RADAR),
               no_es_buscador(), l_v4.deep_research(), l_hacks4.hack3(), tipos_fuentes(), que_haces()]
    salida += [portadilla('m3t2', '10', 'Módulo 3 · Tema 2', 'Recopilar, validar y sintetizar',
                          'Si tres páginas dicen lo mismo, ¿ya está comprobado?', ['notebook', 'gemini', 'google']),
               valida(), cuanto_se_equivoca()]
    salida += [portadilla('m3t3', '11', 'Módulo 3 · Tema 3', 'Organizar y presentar información',
                          'Tu jefatura tiene dos minutos: ¿qué debería leer primero?', ['docs', 'gemini', 'napkin', 'claude']),
               formatos(), herramienta_formato(), flujo_investigar(), tablero()]
    salida += [portadilla('m3t4', '12', 'Módulo 3 · Tema 4', 'Análisis crítico y privacidad', '¿Qué nunca pegarías en un chat de IA?',
                          ['chatgpt', 'gemini', 'claude', 'copilot']),
               mitos_privacidad(), l_v4.politicas_caso(), '<!--EXP:privacidad-->', t('Las reglas en Chile, hoy'), l_hacks4.hack4()]
    # Salas 2 y cierre
    salida += [mision4(3, lista), sin_hacks(demo[-1]),
               t('Abre tus plantillas: módulo 3'), sala(t('A trabajar: módulo 3')), plen[-1],
               aprendimos(), t('Lo que nos llevamos'), gracias()]
    return [x for x in salida if x]


def ruta(s):
    s = re.sub(r'<aside class="notas">.*?</aside>',
               notas('Recorre la ruta: 11 minutos de apertura; una primera parte con los cuatro temas del módulo 2 (35 minutos), una hora de sala para sus cuatro actividades y una plenaria corta; receso de 20 minutos; una segunda parte igual con el módulo 3, y 5 minutos de cierre. Terminamos a las 22:00.',
                     'En cada tema hay preguntas al chat, votaciones y un momento para conversar: ¡ten el chat y el micrófono a mano!'),
               s, count=1, flags=re.S)
    return s.replace('El encargo y las reglas', 'Equipo y método')


def sala(s):
    s = re.sub(r'data-minutos="\d+"', 'data-minutos="60"', s)
    s = s.replace('Unos 11 minutos por entrega; los últimos 6, revisión cruzada.', 'Unos 13 minutos por actividad; los últimos 8, revisión cruzada.')
    return re.sub(r'<aside class="notas">.*?</aside>',
                  notas('Una hora de sala: abre las salas e inicia la cuenta de 60 minutos (clic o tecla T). Pasa por las salas.',
                        'Avisa por difusión cada 13 minutos para pasar a la siguiente actividad. Cuando falten 8 minutos: revisión cruzada con los tres criterios de la rúbrica.',
                        'Lo que no alcancen a terminar se termina y se sube durante la semana.'),
                  s, count=1, flags=re.S)


def receso(s):
    s = re.sub(r'data-minutos="\d+"', 'data-minutos="20"', s)
    s = re.sub(r'(<section\b[^>]*>)', r'\1<img class="empo empo-rec" src="img/empo-2.webp" alt="" aria-hidden="true" decoding="async">', s, count=1)
    return s.replace('15:00', '20:00').replace('Receso · 15 minutos', 'Receso · 20 minutos')
