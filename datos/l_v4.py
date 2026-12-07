# -*- coding: utf-8 -*-
"""Cambios del 07-12-2026 (madrugada), pedidos por el relator:

· «Cómo crear una presentación con IA»: cada paso es un enlace a su herramienta y abajo va la demostración en vivo
  (Documentos, Gemini Canvas y Gemini Notebook). Absorbe la lámina «Automatiza…», que sale del recorrido.
· «Investigación profunda»: pestañas con datos leídos el 07-12-2026 (Gemini, ChatGPT, Claude y Gemini Notebook,
  con Fast Research).
· «¿Subirías esta planilla?»: caso ficticio progresivo sobre entrenamiento, retención y cuentas personales o de
  trabajo, con el pasaje que respalda cada dato, lo no verificado y la conclusión en tres líneas. Reemplaza a la
  tabla «¿Qué hacen con lo que escribes?».

Se importa desde v3.aplicar (v3 ya está cargado a esa altura).
"""
from comunes import B, ico, notas, fuente
from v3 import H, slide, cab, charla, logo, pestanas, prompt

REFS = [
    ('OpenAI (2026)', 'Chat and file retention in ChatGPT', 'OpenAI. (2026{L}). <i>Chat and file retention in ChatGPT</i>. OpenAI Help Center. https://help.openai.com/en/articles/8983778-chat-and-file-retention-policies-in-chatgpt'),
    ('OpenAI (2026)', 'Enterprise privacy at OpenAI', 'OpenAI. (2026{L}, 8 de enero). <i>Enterprise privacy at OpenAI</i>. https://openai.com/enterprise-privacy/'),
    ('Anthropic (2026)', 'How long do you store my data?', 'Anthropic. (2026{L}, 1 de julio). <i>How long do you store my data?</i> Anthropic Privacy Center. https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data'),
    ('Anthropic (2025)', 'Commercial Terms of Service', 'Anthropic. (2025{L}, 17 de junio). <i>Commercial Terms of Service</i>. https://www.anthropic.com/legal/commercial-terms'),
    ('Google (2026)', 'Generative AI in Google Workspace Privacy Hub', 'Google. (2026{L}, 6 de octubre). <i>Generative AI in Google Workspace Privacy Hub</i>. Google Workspace Help. https://knowledge.workspace.google.com/admin/gemini/generative-ai-in-google-workspace-privacy-hub?hl=en'),
    ('Google (s. f.)', 'Add or discover new sources for your notebook', 'Google. (s. f.{L}). <i>Add or discover new sources for your notebook</i>. Gemini Notebook Help. https://support.google.com/gemininotebook/answer/16215270?hl=es-419'),
    ('Agrawal y Wang (2025)', None, 'Agrawal, A. y Wang, S. (2025, 13 de noviembre). <i>NotebookLM adds Deep Research and support for more source types</i>. The Keyword. https://blog.google/technology/google-labs/notebooklm-deep-research-file-types/'),
]


def _a(texto, url, cls=''):
    return f'<a class="{cls}" href="{url}" target="_blank" rel="noopener">{texto}</a>'


def _ic(k):
    """Ícono de la herramienta sin enlace (para usarlo dentro de otro enlace)."""
    n, _, svg, color, mono = H[k]
    if svg:
        return f'<span class="dm-ic"><img src="img/logos/{svg}.svg" alt=""></span>'
    return f'<span class="dm-ic dm-mono" style="--c:{color}">{mono}</span>'


# ================================================================ M2 · T3 · Cómo crear una presentación con IA
def crear_presentacion():
    pasos = [('list-ordered', 'Esquema primero', 'Pide el índice lámina por lámina y revísalo.', 'gemini', 'Gemini Canvas'),
             ('file-text', 'Dale tu documento', 'Informe, acta o PDF: que parta de ahí.', 'notebook', 'Gemini Notebook'),
             ('target', 'Pedido completo', 'Público, objetivo, n.° de láminas, tono y marca.', 'docs', 'Documentos'),
             ('image', 'Imágenes y notas', 'En el mismo pedido, con las notas del orador.', 'gemini', 'Gemini Canvas'),
             ('pencil', 'Ajusta por lámina', 'No regeneres todo: corrige lo que falla.', 'slides', 'Presentaciones')]
    ps = ''.join(f'<a class="paso-pipe v3-plink{" final" if k == 4 else ""} anim" style="--d:{k + 2}" href="{H[h][1]}" target="_blank" rel="noopener" title="Abrir {n}">'
                 f'<span class="pipe-ico">{ico(i)}</span><h3>{t}</h3><p>{x}</p><span class="v3-pchip">{n} ↗</span></a>'
                 + (f'<div class="flecha no-pptx" style="--d:{k}" aria-hidden="true"><i></i></div>' if k < 4 else '')
                 for k, (i, t, x, h, n) in enumerate(pasos))
    demos = [('docs', 'Documentos', 'Gemini dentro del documento: redacta y reescribe el informe que vas a presentar.'),
             ('gemini', 'Gemini Canvas', 'Subes el informe y pides «8 láminas con imágenes»; exportas a Presentaciones.'),
             ('notebook', 'Gemini Notebook', 'Láminas fieles a tus fuentes: revisas el esquema y bajas el .pptx.')]
    dm = ''.join(f'<a class="card v3-dm" href="{H[k][1]}" target="_blank" rel="noopener">{_ic(k)}<b>{n} ↗</b><p>{x}</p></a>' for k, n, x in demos)
    return slide('Cómo crear una presentación con IA', B['m2t3'],
                 cab('Módulo 2 · Tema 3 · Clic en cada paso para abrir su herramienta', 'Cómo crear una presentación con IA') +
                 f'\n  <div class="pipeline v3-pipe crece">{ps}</div>\n  '
                 f'<div class="v3-demos anim" style="--d:7"><p class="mini-et">{ico("monitor")} Demostración en vivo · el mismo informe en tres herramientas</p><div class="v3-dm-g">{dm}</div></div>\n  '
                 '<div class="v3-ej anim" style="--d:8"><p class="mini-et">Pedido completo, en una línea</p>' +
                 prompt('Con el informe adjunto, crea [8] láminas para [mi jefatura], que decide [qué]. Primero el esquema; espera mi OK. Títulos con el mensaje, poco texto, una imagen por lámina y notas del orador.') + '</div>\n  ' +
                 fuente('Fuentes: Google (s. f.), «Generate a slide deck»; Google (s. f.), «Create docs, apps & more with Canvas»; Google (s. f.), «Write &amp; edit with Gemini in Docs».'),
                 notas('Cada paso es un enlace: abre la herramienta donde se hace mejor. Las cinco técnicas sirven en cualquier herramienta; la más importante es el esquema primero (Gemini Notebook lo permite con «Revisar esquema»; en Canvas, pidiéndolo).',
                       '<b>Demostración en vivo (6 a 8 minutos), con un informe ficticio:</b> 1) Documentos: pídele a Gemini que ordene el informe en mensajes para la jefatura. 2) Gemini Canvas: sube el informe y pide «8 láminas con imágenes»; exporta a Presentaciones y ajusta una lámina. 3) Gemini Notebook: súbelo como fuente, revisa el esquema y genera la presentación (sale con marca de agua; cada revisión crea una presentación nueva y gasta cuota).',
                       'Otras rutas (de la lámina que salió): Gamma arma diseño e imágenes y exporta a .pptx (gasta créditos); Claude crea un .pptx editable con tu esquema; Napkin convierte un párrafo en diagrama.',
                       '<b>Para conversar:</b> ¿qué presentación tienes que hacer este mes? Elige una del chat y úsala en la demostración.'))


# ================================================================ M3 · T1 · Investigación profunda
DR = [
    ('gemini', 'Gemini', 'Deep Research', [
        ('Cómo se activa', 'Cuadro de texto › «Agregar archivos» › «Deep Research». Revisas el plan y pulsas «Iniciar investigación».'),
        ('Plan y límites', 'Todos los planes, mayores de 18. Límite diario sin cifra publicada; AI Pro y Ultra, más.'),
        ('Cuánto demora', 'Normalmente de 5 a 10 minutos; los temas complejos, más.'),
        ('Qué entrega', 'Informe en el chat; se exporta a Documentos, se escucha como resumen de audio o se ve en Canvas.'),
        ('De dónde lee', 'Búsqueda de Google; además Gmail, Drive, tus archivos y tus cuadernos.')],
     'El plan se edita antes de empezar y el informe pasa directo a Documentos.'),
    ('chatgpt', 'ChatGPT', 'Investigación profunda', [
        ('Cómo se activa', 'Menú «+» › «Investigación profunda», o escribe /Deepresearch.'),
        ('Plan y límites', 'Gratis y Go: limitada · Plus: ampliada · Pro: máxima. Un contador te dice cuántas te quedan.'),
        ('Cuánto demora', 'La ayuda actual no lo dice (el anuncio de 2025 hablaba de 5 a 30 minutos).'),
        ('Qué entrega', 'Informe con índice y citas; se descarga en Word, PDF o Markdown.'),
        ('De dónde lee', 'La web, tus archivos, apps conectadas (Drive, SharePoint) y los sitios que tú elijas.')],
     'Puedes limitar la búsqueda a una lista de sitios de confianza.'),
    ('claude', 'Claude', 'Investigación', [
        ('Cómo se activa', 'Activa la búsqueda web; luego «+» › «Investigación».'),
        ('Plan y límites', 'Solo planes pagados (Pro, Max, Team, Enterprise). Usa el mismo límite del chat, pero lo gasta más rápido.'),
        ('Cuánto demora', 'De 1 a 3 minutos según la ayuda; de 5 a 15 (hasta 45) según Claude Academy.'),
        ('Qué entrega', 'Informe extenso con citas para comprobar cada hallazgo.'),
        ('De dónde lee', 'La web y tus conectores (Gmail, Calendar, Docs). En el celular, solo la web.')],
     'Investiga siempre con Claude Opus 5.5, elijas el modelo que elijas en el chat.'),
    ('notebook', 'Gemini Notebook', 'Fast Research y Deep Research', [
        ('Cómo se activa', 'Panel Fuentes › escribe tu búsqueda › «Web» o «Drive» (Fast), o activa «Deep Research».'),
        ('Plan y límites', 'Sin plan: hasta 50 fuentes por cuaderno. El uso se mide cada 5 horas y por semana.'),
        ('Cuánto demora', 'Deep: un par de minutos, y sigues trabajando. Fast: una búsqueda rápida.'),
        ('Qué entrega', 'Fast: una lista de fuentes con su descripción, para importar. Deep: un informe y sus fuentes.'),
        ('De dónde lee', 'Fast: la web o tu Google Drive. Deep: la web (hasta cientos de sitios).')],
     'Fast Research te arma las fuentes del cuaderno: eliges cuáles entran y después preguntas solo sobre ellas.'),
]


def deep_research():
    items = []
    for k, n, f, filas, dif in DR:
        dl = ''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in filas)
        et = f'{n}{" <em>nuevo</em>" if k == "notebook" else ""}'
        items.append((et, f'<div class="dr-cab">{logo(k)}<h3>{f}</h3></div><dl class="dr-t">{dl}</dl>'
                          f'<p class="dr-dif">{ico("sparkles")}<span><b>Lo distinto:</b> {dif}</span></p>'))
    return slide('Investigación profunda: cuatro herramientas, datos reales', B['m3t1'],
                 cab('Módulo 3 · Tema 1 · Leído el 07-12-2026 · Clic en cada una', 'Investigación profunda, comparada') + '\n  ' +
                 pestanas(items, 'tabs-g v3-dr4') + '\n  ' +
                 fuente('Fuentes: Google (s. f.), «Use Deep Research in Gemini Apps»; OpenAI (2026), «Deep research FAQ»; Anthropic (s. f.), «Use research on Claude»; Google (s. f.), «Add or discover new sources for your notebook»; Agrawal y Wang (2025).'),
                 notas('Datos leídos el 07-12-2026 en las ayudas oficiales. Las cuatro hacen lo mismo en lo grueso: varias búsquedas, muchas fuentes y un informe; ninguna publica cuántas investigaciones permite cada plan personal.',
                       'Claude: la ayuda dice que la investigación corre en Claude Opus 5.5 (con respaldo en Opus 4.8) aunque en el chat tengas elegido otro modelo, como Fable 5.2. Hay dos cifras oficiales de duración: 1 a 3 minutos (ayuda) y 5 a 15, hasta 45 (Claude Academy).',
                       'Gemini Notebook es el nombre actual de NotebookLM en la ayuda en inglés. Fast Research y Deep Research dentro del cuaderno se anunciaron el 13-11-2025 (Agrawal y Wang, 2025); Fast busca en la web o en tu Drive y devuelve una lista para importar.',
                       'Perplexity y el Modo IA de Google, que antes estaban en esta lámina, siguen siendo opciones; hoy no se compararon con sus fuentes.',
                       '<b>Para conversar:</b> ¿cuál de las cuatro puedes usar con tu cuenta del trabajo?',
                       '<b>Demostración:</b> abre Gemini Notebook, escribe una búsqueda en Fuentes con «Web» y muestra cómo se eligen e importan los resultados.'))


# ================================================================ M3 · T4 · ¿Subirías esta planilla?
U = {
    'oa_train': 'https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance#:~:text=we%20may%20use%20your%20content%20to%20train%20our%20models',
    'oa_temp': 'https://help.openai.com/en/articles/8914046-temporary-chat-faq#:~:text=for%20up%20to%2030%20days%20for%20safety%20purposes',
    'oa_ret': 'https://help.openai.com/en/articles/8983778-chat-and-file-retention-policies-in-chatgpt#:~:text=remain%20saved%20to%20your%20account%20until%20you%20delete%20them',
    'oa_file': 'https://help.openai.com/en/articles/8555545-file-uploads-faq#:~:text=are%20separate%20actions',
    'oa_ent': 'https://openai.com/enterprise-privacy/#:~:text=control%20how%20long%20your%20data%20is%20retained',
    'oa_dpa': 'https://openai.com/policies/data-processing-addendum/#:~:text=OpenAI%20acts%20as%20a%20Data%20Processor',
    'an_train': 'https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training#:~:text=You%20choose%20to%20allow%20us',
    'an_ret': 'https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data#:~:text=Deleted%20from%20our%20back-end%20storage%20systems%20within%2030%20days',
    'an_inc': 'https://support.claude.com/en/articles/12260368-using-incognito-chats#:~:text=Incognito%20chats%20are%20not%20used%20for%20training',
    'an_com': 'https://www.anthropic.com/legal/commercial-terms#:~:text=Anthropic%20may%20not%20train%20models',
    'an_entret': 'https://support.claude.com/en/articles/10440198-custom-data-retention-controls-for-claude-enterprise#:~:text=The%20minimum%20retention%20period%20is%2030%20days',
    'an_us': 'https://privacy.claude.com/en/articles/7996890-where-are-your-servers-located-do-you-host-your-models-on-eu-servers#:~:text=data%20is%20stored%20in%20the%20US',
    'go_hist': 'https://support.google.com/gemini/answer/13278892?hl=en#:~:text=History%20is%20on%20by%20default',
    'go_hub': 'https://support.google.com/gemini/answer/13594961?hl=en#:~:text=to%20train%20generative%20AI%20models',
    'go_rev': 'https://support.google.com/gemini/answer/13594961?hl=en#:~:text=Reviewed%20chats%20are%20retained%20for%20up%20to%20three%20years',
    'go_temp': 'https://support.google.com/gemini/answer/13594961?hl=en#:~:text=Temporary%20chats%20are%20not%20used%20to%20train',
    'go_two': 'https://support.google.com/gemini/answer/13278892?hl=en#:~:text=for%20around%20two%20months',
    'go_ws': 'https://knowledge.workspace.google.com/admin/gemini/generative-ai-in-google-workspace-privacy-hub?hl=en#:~:text=won%27t%20be%20reviewed%20by%20human%20reviewers',
    'go_wsret': 'https://knowledge.workspace.google.com/admin/gemini/generative-ai-in-google-workspace-privacy-hub?hl=en#:~:text=3%2C%2018%2C%20or%2036%20months',
    'go_onoff': 'https://knowledge.workspace.google.com/admin/gemini/turn-the-gemini-app-on-or-off?hl=en#:~:text=may%20be%20reviewed%20by%20human%20reviewers',
    'go_cdpa': 'https://cloud.google.com/terms/data-processing-addendum#:~:text=within%20a%20maximum%20period%20of%20180%20days',
}


def _col(k, plan, filas, links, nv=''):
    lis = ''.join(f'<li>{f}</li>' for f in filas)
    ls = ''.join(_a(f'{t} ↗', U[u], 'pc-link') for t, u in links)
    nvh = f'<p class="pc-nv"><span>No verificado</span>{nv}</p>' if nv else ''
    return (f'<article class="pc-col"><div class="pc-cab">{logo(k)}<span class="pc-plan">{plan}</span></div>'
            f'<ul class="pc-l">{lis}</ul>{nvh}<p class="pc-links"><small>Ver el pasaje:</small>{ls}</p></article>')


def _preg(q, r):
    return (f'<div class="pc-q"><p>{ico("circle-help")}<span><b>Pregunta:</b> {q}</span></p>'
            f'<details><summary>Ver respuesta</summary><p>{r}</p></details></div>')


def politicas_caso():
    hoja = '''<div class="pc-hoja" aria-label="Planilla ficticia con datos personales">
        <p class="pc-hoja-bar">''' + ico('table') + ''' dotacion_diciembre.xlsx · 240 filas</p>
        <table><thead><tr><th>Nombre</th><th>RUT</th><th>Sueldo</th><th>Licencia</th></tr></thead><tbody>
          <tr><td>Ana Pérez Soto</td><td>11.111.111-1</td><td>$1.250.000</td><td class="sens">Sí · 12 días</td></tr>
          <tr><td>Luis Mora Díaz</td><td>22.222.222-2</td><td>$980.000</td><td>No</td></tr>
          <tr><td>Carla Rojas Vega</td><td>33.333.333-3</td><td>$1.430.000</td><td class="sens">Sí · 5 días</td></tr>
          <tr class="pc-mas"><td colspan="4">… 237 filas más</td></tr></tbody></table>
        <p class="pc-hoja-pie">Planilla ficticia · RUT de ejemplo</p>
      </div>'''
    caso = f'''<div class="pc-caso">{hoja}
      <div><p class="pc-txt"><b>Rocío</b>, analista de personas (ficticia), quiere que la IA le resuma esta planilla para su jefatura: nombres, RUT, sueldos y licencias médicas de 240 personas.</p>
        <p class="mini-et">¿Con qué cuenta la subirías? Vota en el chat</p>
        <div class="pc-ops"><span><b>A</b> Mi cuenta personal gratis</span><span><b>B</b> Mi cuenta personal pagada</span><span><b>C</b> La cuenta de trabajo que contrató la empresa</span><span><b>D</b> Así, no la subo</span></div>
        <p class="pc-sig">Las pestañas siguientes responden, de a una {ico("arrow-right")}</p></div>
    </div>'''
    entrena = '<div class="pc-3">' + ''.join([
        _col('chatgpt', 'Free, Plus y Pro', ['<b>Sí, por defecto.</b>', 'Se apaga en Configuración › Controles de datos › «Mejorar el modelo para todos».', 'Chat temporal: no entrena.'],
             [('entrena', 'oa_train'), ('chat temporal', 'oa_temp')]),
        _col('claude', 'Free, Pro y Max', ['<b>Solo si lo permitiste</b> (se pregunta al registrarte).', 'Se cambia en Ajustes › Privacidad.', 'Un 👍 o 👎 guarda esa conversación hasta 5 años.'],
             [('tu elección', 'an_train'), ('incógnito', 'an_inc')], 'si el interruptor parte encendido o apagado.'),
        _col('gemini', 'Cuenta personal (18+)', ['<b>Sí, por defecto:</b> «Historial de Gemini» viene activado.', 'Una parte de los chats la leen personas.', 'Chat temporal: no entrena.'],
             [('historial', 'go_hist'), ('entrena', 'go_hub'), ('temporal', 'go_temp')]),
    ]) + '</div>' + _preg('¿Pagar Plus o Pro cambia la regla?', 'No en ChatGPT ni en Claude: un plan personal pagado sigue las reglas de consumidor. En Gemini no encontramos evidencia de que cambie.')
    guarda = '<div class="pc-3">' + ''.join([
        _col('chatgpt', 'Cuenta personal', ['Hasta que borres el chat; después, hasta 30 días.', 'Chat temporal: una copia hasta 30 días.', 'Borrar el chat <b>no borra</b> el archivo guardado.'],
             [('retención', 'oa_ret'), ('archivos', 'oa_file')], 'el plazo propio de un archivo subido a un chat normal.'),
        _col('claude', 'Cuenta personal', ['Chat borrado: sale del sistema en 30 días.', 'Si permites entrenar: <b>hasta 5 años</b>, desidentificado.', 'Incógnito: 30 días.'],
             [('retención', 'an_ret'), ('incógnito', 'an_inc')], 'cuánto dura un chat que nunca borras.'),
        _col('gemini', 'Cuenta personal', ['Se borra a los 18 meses (eliges 3, 36 o nunca).', 'Historial apagado o chat temporal: unos 2 meses.', 'Lo que leyó una persona: <b>hasta 3 años</b>, aunque borres.'],
             [('dos meses', 'go_two'), ('revisados', 'go_rev')], 'el plazo del archivo subido.'),
    ]) + '</div>' + _preg('Si borras el chat hoy, ¿cuándo deja de existir?', 'Depende: en ChatGPT y Claude, dentro de 30 días. En Gemini, lo que revisó una persona puede quedar hasta 3 años.')
    trabajo = '<div class="pc-3">' + ''.join([
        _col('chatgpt', 'Business, Enterprise, Edu', ['<b>No entrena</b> por defecto: lo fija el contrato.', 'El administrador decide cuánto se guarda y puede ver los chats.', 'OpenAI firma un contrato de tratamiento (DPA).'],
             [('empresa', 'oa_ent'), ('DPA', 'oa_dpa')]),
        _col('claude', 'Team y Enterprise', ['<b>No puede entrenar</b> con tu contenido.', 'Plazo a medida solo en Enterprise: mínimo 30 días; si no se fija, indefinido.', 'Los datos se guardan en EE. UU.'],
             [('contrato', 'an_com'), ('plazo', 'an_entret'), ('EE. UU.', 'an_us')]),
        _col('gemini', 'Google Workspace', ['Edición que califica: <b>sin revisión humana ni entrenamiento</b>.', 'El administrador fija 3, 18 o 36 meses.', 'En ediciones que no califican rigen las reglas personales.'],
             [('Workspace', 'go_ws'), ('plazos', 'go_wsret'), ('ediciones', 'go_onoff')]),
    ]) + '</div>' + _preg('¿Basta con que el correo sea de la empresa?', 'No: depende del plan que la empresa contrató y de cómo lo configuró quien administra.')
    autoriza = f'''<div class="pc-2">
      <article class="pc-col pc-prov"><p class="mini-et">{ico("shield-check")} Lo que promete el proveedor <small>(con fuente)</small></p>
        <ul class="pc-l"><li>No entrenar con los datos de los planes de trabajo.</li><li>Actuar como <b>encargado</b>, bajo un contrato de tratamiento de datos (DPA).</li><li>Borrar en plazo: 30 días (OpenAI, Anthropic); máximo 180 (Google).</li><li>Cifrar los datos guardados y en tránsito.</li></ul>
        <p class="pc-links"><small>Ver el pasaje:</small>{_a("OpenAI ↗", U["oa_dpa"], "pc-link")}{_a("Anthropic ↗", U["an_com"], "pc-link")}{_a("Google ↗", U["go_cdpa"], "pc-link")}</p></article>
      <article class="pc-col pc-emp"><p class="mini-et">{ico("building-2")} Lo que tiene que autorizar la empresa</p>
        <ul class="pc-l"><li>Contratar el plan de trabajo: <b>la cuenta personal no trae estas garantías</b>.</li><li>Responder por tener derecho a subir esos datos (lo dicen los tres contratos).</li><li>Configurar plazos y quién accede a los chats.</li><li><span class="pc-crit">Criterio, no fuente</span> Una política de qué datos entran y con qué cuenta, y quitar o seudonimizar columnas antes.</li></ul></article>
    </div>''' + _preg('Si el proveedor promete no entrenar, ¿quién responde por los datos de la planilla?', 'La empresa: en los tres contratos el cliente es el responsable y garantiza tener derecho a subirlos; el proveedor es encargado.')
    concl = f'''<div class="pc-concl">
      <p><b>{ico("circle-check")} Qué sabemos</b><span>Con cuenta personal, ChatGPT y Gemini entrenan por defecto y Claude si lo permitiste; con cuenta de trabajo, ninguno entrena por defecto.</span></p>
      <p><b>{ico("circle-help")} Qué no sabemos</b><span>Cuánto vive el archivo subido, dónde queda en Gemini y valores por defecto que las páginas no dicen; además, cambian seguido.</span></p>
      <p><b>{ico("shield-check")} Qué haría antes</b><span>Usar la cuenta de trabajo autorizada, confirmar plazos con quien administra y quitar o seudonimizar lo que el resumen no necesita.</span></p>
    </div>'''
    items = [('El caso', caso), ('¿Entrena con ella?', entrena), ('¿Cuánto se guarda?', guarda),
             ('¿Personal o de trabajo?', trabajo), ('¿Quién autoriza?', autoriza), ('Conclusión', concl)]
    return slide('¿Subirías esta planilla?', B['m3t4'],
                 cab('Módulo 3 · Tema 4 · Caso ficticio · ChatGPT, Claude y Gemini, paso a paso', '¿Subirías esta planilla?') + '\n  ' +
                 pestanas(items, 'tabs-g tabs-6 v3-pc') + '\n  ' +
                 fuente('Fuentes, leídas el 07-12-2026: OpenAI (2026), «How your data is used»; Anthropic (s. f.), «Is my data used for model training?»; Google (2026), «Centro de privacidad de las Apps con Gemini»; y otras páginas oficiales enlazadas en cada columna.') +
                 '<p class="fuente" hidden>OpenAI (2026), «Chat and file retention in ChatGPT»; OpenAI (2026), «Enterprise privacy at OpenAI»; Anthropic (2026), «How long do you store my data?»; Anthropic (2025), «Commercial Terms of Service»; Google (2026), «Generative AI in Google Workspace Privacy Hub».</p>',
                 notas('Lámina progresiva: abre las pestañas en orden. 1) El caso y la votación (A, B, C o D en el chat). 2 a 4) Qué dice cada proveedor, con el plan y el ajuste al que se refiere; «Ver el pasaje» abre la página oficial en la frase que lo respalda. 5) Qué promete el proveedor y qué tiene que autorizar la empresa. 6) Conclusión en tres líneas.',
                       'Respuesta al caso: la mejor es C si la empresa lo autorizó, y aun así conviene quitar columnas (RUT, nombre) que el resumen no necesita; las licencias médicas son datos de salud. Con A o B, la empresa no tiene contrato ni control sobre esa copia.',
                       'Lo marcado «No verificado» se buscó y no apareció en las páginas oficiales. Lo marcado «Criterio, no fuente» es recomendación nuestra. Los nombres actuales: ChatGPT Team se llama Business desde el 29-08-2025; en Gemini, el ajuste es «Historial de Gemini».',
                       'Antes de proyectar, abre dos o tres enlaces para confirmar que el pasaje se resalta: si la página cambió, abre igual pero sin resaltar.',
                       '<b>Para conversar:</b> ¿quién en tu empresa decide qué cuenta de IA se usa? ¿Existe una política escrita?'))
