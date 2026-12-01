# -*- coding: utf-8 -*-
"""Ocho hacks de IA para el trabajo, uno por aprendizaje esperado, cada uno con su tip (pedido del 01-12-2026:
«tips llamativos que puedan usar en su día a día» y «agrega hack a todos, y tips»). Todos gratuitos, con su fuente.
Van después de la entrega de su tema; al cierre, una lámina los reúne."""
from comunes import B, notas, fuente

TOTAL = 9  # se recalcula al final, con len(HACKS)


def _hack(n, parte, titulo_corto, titulo, lead, pasos, tip, fte, nts):
    etapas = []
    for k, (h3, mono) in enumerate(pasos, 1):
        clave = ' clave' if k == 3 else ''
        etapas.append(f'<article class="card etapa{clave} anim" style="--d:{k}"><p class="etapa-n">{k}</p><h3>{h3}</h3><p class="mono">{mono}</p></article>')
    flecha = '\n    <div class="etapa-flecha no-pptx" aria-hidden="true"></div>\n    '
    return f'''<section class="slide hack" data-titulo="{titulo_corto}" data-parte="{parte}">
  <header class="cab"><p class="kicker"><span class="hack-chip">⚡ Hack de IA</span> {n} de {TOTAL} · para usarlo mañana</p><h1>{titulo}</h1><p class="lead">{lead}</p></header>
  <div class="etapas crece">
    {flecha.join(etapas)}
  </div>
  <div class="banda anim" style="--d:4"><span class="ico-b">💡</span><p><b>Tip:</b> {tip}</p></div>
  {fuente(fte)}
  {nts}
</section>'''


# (n, bloque, título corto, título, lead, pasos, tip, fuente, notas, nombre corto para el resumen, herramienta)
HACKS = [
    (1, 'm2t1', 'Hack 1: dicta y que la IA lo ordene', 'Dicta tus notas y que la IA las ordene',
     'Hablas más rápido de lo que escribes: deja que la IA ponga el orden.',
     [('Abre un documento de Google', 'Herramientas → Escribir por voz, y toca el micrófono'),
      ('Di tus notas tal como salen', '«Reunión con el proveedor… quedamos en que… falta ver…»'),
      ('Pégalas en Gemini', '«Ordénalas como minuta: acuerdos, responsable y fecha.»')],
     'termina el pedido con «Si falta algo, escribe [FALTA]»: así no completa con datos inventados.',
     'Fuente: Google (s. f.), «Escribir y editar con la voz».',
     ['En Google Docs, Herramientas → Escribir por voz (en el navegador del computador, con micrófono). En el celular sirve el micrófono del teclado.',
      'Hazlo en vivo: dicta notas desordenadas de una reunión ficticia, pégalas en Gemini y muestra cómo marca [FALTA]. El borrador lo hace la IA; la revisión, tú.',
      'Pregunta al chat: ¿qué escribirías dictando en tu trabajo?'],
     'Dicta y que la IA ordene', 'Docs + Gemini'),
    (2, 'm2t2', 'Hack 2: tu propio asistente', 'Tu plantilla, convertida en tu propio asistente',
     'Con un Gem, Gemini recuerda tus instrucciones: solo le das los datos de cada vez.',
     [('Crea un Gem', 'En gemini.google.com, en el computador: Gems → nuevo Gem'),
      ('Pega tu plantilla', 'Rol, restricciones y un ejemplo: tu versión 2 de la entrega'),
      ('Úsalo cada vez', 'Le das los datos y responde con tu formato, siempre igual')],
     'antes de usarlo en serio, pruébalo con un caso difícil, como un cliente molesto o un dato que falta.',
     'Fuente: Google (s. f.), «Get started with Gems in Gemini Apps».',
     ['Los Gems son asistentes personalizados de Gemini; se crean en la versión web (gemini.google.com) y se pueden usar también desde el celular. Ya no exigen plan pagado.',
      'Muestra uno preparado antes de la clase: «Correo de seguimiento de pago» con la plantilla del tema. Es la entrega del tema convertida en herramienta de todos los días.',
      'Nada de datos reales en las instrucciones del Gem: lo que va ahí se usa en cada conversación.'],
     'Tu propio asistente', 'Gems de Gemini'),
    (3, 'm2t3', 'Hack 3: una presentación con Canvas', 'Tu presentación, armada por Gemini en Canvas',
     'Canvas es el espacio de trabajo de Gemini: le das tu brief y arma las láminas. Gratis.',
     [('Elige Canvas', 'En Gemini, en la barra del chat: Canvas'),
      ('Pide la presentación', '«Crea una presentación de 6 láminas. Mensaje clave: … Audiencia: …»'),
      ('Llévala a Google Slides', 'Exportar a Presentaciones: ahí la depuras y la terminas')],
     'pídele que escriba [FALTA DATO] cuando le falte algo: así no rellena con cifras inventadas.',
     'Fuente: Google (s. f.), «Create docs, apps & more with Canvas».',
     ['Canvas es el espacio de Gemini para crear documentos, páginas y presentaciones; está en la cuenta gratuita. Se activa en la barra del chat y se le pide «crea una presentación». La presentación se exporta a Google Slides (también a PDF).',
      'Hazlo en vivo con el brief de Andrés (mensaje clave: con 30 cajas de reserva evitamos atrasos; audiencia: su jefatura). Después aplica la depuración del tema: títulos que dicen la conclusión, sin relleno y cada cifra con respaldo.',
      'Es el mismo flujo de la entrega: mensaje y audiencia primero, la IA arma, tú depuras y anotas tres arreglos.'],
     'Presentación en Canvas', 'Canvas de Gemini'),
    (3, 'm2t3', 'Hack 3: de esquema a láminas', 'De tu esquema a seis láminas en un minuto',
     'Gamma diseña las láminas a partir de un texto; tú pones el mensaje y la depuración.',
     [('Ten tu esquema listo', 'Mensaje clave y los seis títulos, ya revisados'),
      ('Pégalo en Gamma', 'Crea desde un texto: cada título, una lámina'),
      ('Depura y exporta', 'Quita el relleno, revisa cada cifra y exporta a PDF')],
     'pégale el esquema ya depurado, no un pedido vago: el plan gratuito trae 400 créditos que no se recargan.',
     'Fuente: Gamma (s. f.), «Planes y precios».',
     ['Gamma Free: 400 créditos al registrarse, que no se recargan; exporta a PDF, PPTX y Google Slides, y las láminas llevan su marca. Datos del curso, revisados de nuevo el 01-12-2026 en la ayuda de Gamma.',
      'Hazlo en vivo con el esquema de Andrés (las 30 cajas de reserva). Después aplica la depuración del tema: lo que no apoya el mensaje, se va.'],
     'Esquema a láminas', 'Gamma'),
    (4, 'm2t4', 'Hack 4: de la foto a la planilla', 'De la foto a la planilla',
     'Una tabla impresa, una boleta o una pizarra: la IA la pasa a columnas.',
     [('Sácale una foto', 'Un listado o una tabla impresa, con datos de prueba'),
      ('Súbela a Gemini', '«Pasa esta tabla a columnas para pegar en Hojas de cálculo. No agregues datos.»'),
      ('Pégala y compruébala', 'Cuenta las filas y suma una columna a mano: ¿coincide?')],
     'la IA lee imágenes, pero puede leer mal un número: compruébalo como en «El error que no avisa».',
     'Fuente: Google (s. f.), «Usa las Apps con Gemini».',
     ['Gemini acepta imágenes: con la foto de una tabla devuelve columnas listas para pegar en una planilla.',
      'Hazlo en vivo con una lista escrita a mano con datos inventados. Si un 8 se leyó como 3, la suma lo delata.',
      'Nunca con boletas, fichas o listados reales con nombres, RUT o montos.'],
     'De la foto a la planilla', 'Gemini'),
    (5, 'm3t1', 'Hack 5: tus documentos en un podcast', 'Tus documentos, convertidos en podcast',
     'Gemini Notebook (antes NotebookLM) crea una conversación en audio sobre tus fuentes, en español.',
     [('Arma un cuaderno', 'Sube dos o tres fuentes públicas: una guía, un PDF, una página'),
      ('Pide el resumen en audio', 'Dos voces conversan sobre tus fuentes; lo puedes descargar'),
      ('Escúchalo y vuelve al texto', 'Camino a la casa; después toca las citas para comprobar')],
     'solo documentos públicos o sin datos personales: nada interno de tu empresa.',
     'Fuentes: Google (s. f.), «Generate Audio Overview in NotebookLM»; Google (s. f.), «Información sobre Gemini Notebook».',
     ['En el cuaderno, la opción de resumen en audio genera una conversación entre dos voces sobre las fuentes (Google la habilitó en español). Tarda unos minutos y se puede descargar.',
      'Muéstralo con un cuaderno preparado antes de la clase (dos guías públicas) y pon 30 segundos de audio. Es el asistente sobre fuentes propias del tema.',
      'Si no aparece con el nombre nuevo, que busquen NotebookLM. Revisa los límites del plan gratuito antes de prometer cuántos al día.'],
     'Tus documentos en podcast', 'Gemini Notebook'),
    (6, 'm3t2', 'Hack 6: ¿quién está detrás de esta página?', '¿Quién está detrás de esta página?',
     'Google te dice quién publica un sitio y desde cuándo, sin salir de la búsqueda.',
     [('Busca en Google', 'El dato o el nombre del sitio que quieres revisar'),
      ('Abre los tres puntos', 'El menú ⋮ junto al resultado muestra quién la publica'),
      ('Juzga la fuente', 'Autoría, fecha y respaldo: ¿alta, media o baja?')],
     'si no sabes quién publica una página, no la cites todavía: búscala por fuera, como en la lectura lateral.',
     'Fuente: Google (s. f.), «Learn more about a web page».',
     ['En los resultados de Google, el menú de tres puntos junto a la dirección muestra información de la fuente: una descripción del sitio, cuándo Google lo vio por primera vez y qué dicen otros de él. Es lectura lateral en un clic.',
      'Hazlo en vivo con un sitio conocido y uno desconocido. Si la información sale en inglés, dilo: depende de lo que Google tenga del sitio.'],
     '¿Quién está detrás?', 'Google'),
    (7, 'm3t3', 'Hack 7: un informe con fuentes en minutos', 'Un informe con fuentes, en minutos',
     'Deep Research de Gemini revisa muchas páginas y te entrega un informe con sus fuentes.',
     [('Actívalo en Gemini', 'Deep Research (investigación a fondo), con tu pregunta específica'),
      ('Revisa el plan', 'Te muestra qué va a buscar: ajústalo antes de empezar'),
      ('Úsalo como mapa', 'Abre las fuentes y cita las originales en tu informe')],
     'no pegues el informe tal cual: revisar muchas páginas no es haberlas leído bien.',
     'Fuente: Google (s. f.), «Use Deep Research in Gemini Apps».',
     ['Deep Research está disponible sin plan pagado, con un límite de uso (gasta más cuota que un chat normal). Sirve al comienzo, cuando no conoces el tema; para una pregunta puntual es mejor un buscador con citas.',
      'Muéstralo con un informe preparado antes (tarda varios minutos). Cada dato del informe se trata igual que cualquier respuesta: se abre la fuente y se comprueba.'],
     'Informe con fuentes', 'Gemini Deep Research'),
    (8, 'm3t4', 'Hack 8: el chat que no queda guardado', 'El chat que no queda guardado',
     'Un chat temporal no queda en tu historial ni se usa para mejorar el servicio.',
     [('Abre un chat temporal', 'En Gemini, inicia una conversación temporal'),
      ('Revisa tu actividad', 'Configuración → «Guardar actividad»: decide si la quieres encendida'),
      ('Y anonimiza igual', 'Nombres por roles: «Paciente A», «Cliente 1»')],
     'aunque el chat sea temporal, lo confidencial no se pega: la regla del tema sigue valiendo.',
     'Fuente: Google (2026), «Centro de privacidad de las Apps con Gemini».',
     ['Con el ajuste de actividad encendido, revisores humanos pueden leer conversaciones para mejorar los servicios; para evitarlo, apagarlo o usar conversaciones temporales. Aun así Google guarda las conversaciones un tiempo corto para responder y por seguridad (curso, tema 4, al 24-10-2026).',
      'Muéstralo en vivo en tu cuenta. Los nombres de los ajustes cambian con las versiones: «Guardar actividad» o «Conservar la actividad», según la traducción.'],
     'El chat que no se guarda', 'Gemini'),
]


# Numeración correlativa (se agregó Canvas el 01-12 como hack 3)
import re as _re  # noqa: E402
HACKS = [(i + 1, h[1], _re.sub(r'^Hack \d+:', f'Hack {i + 1}:', h[2])) + h[3:] for i, h in enumerate(HACKS)]
TOTAL = len(HACKS)
NUMERO = {7: 'siete', 8: 'ocho', 9: 'nueve', 10: 'diez'}


def hack(n):
    h = HACKS[n - 1]
    return _hack(h[0], B[h[1]], h[2], h[3], h[4], h[5], h[6], h[7], notas(*h[8]))


def hacks_de(bloque):
    """Las láminas de hack de un bloque del plan, en orden."""
    return [hack(h[0]) for h in HACKS if B[h[1]] == bloque]


def resumen():
    tarj = ''.join(f'<article class="card hk8 anim" style="--d:{k + 1}"><p class="hk8-n">⚡ {h[0]}</p><p class="hk8-t">{h[9]}</p><p class="hk8-h">{h[10]}</p></article>'
                   for k, h in enumerate(HACKS))
    palabra = NUMERO.get(TOTAL, str(TOTAL))
    return f'''<section class="slide hack" data-titulo="Tus {palabra} hacks" data-parte="{B['ci']}">
  <header class="cab"><p class="kicker"><span class="hack-chip">⚡ Hacks de IA</span> para llevar</p><h1>Tus {palabra} hacks para mañana</h1></header>
  <div class="grid-3 hk8-grid crece">{tarj}</div>
  <div class="chat anim" style="--d:9"><svg class="i"><use href="#i-message-circle"/></svg><span>¿Cuál vas a probar primero? Escribe su número en el chat.</span></div>
  {notas('Repaso rápido de los ocho hacks, uno por tema. Todos son gratuitos; los límites de los planes cambian, así que conviene revisarlos antes de usarlos en serio.',
         'Pide en el chat el número del que van a probar primero y comenta el más votado.')}
</section>'''
