# -*- coding: utf-8 -*-
"""Nueve hacks de IA para el trabajo, uno por aprendizaje esperado (dos en presentaciones), cada uno con su tip.
Pedidos del 01-12-2026: «tips llamativos que puedan usar en su día a día», «agrega hack a todos, y tips», «agregar
otro … función Canvas de Gemini» y «diseño más creativo, con imágenes no genéricas, screenshots reales».

Cada hack lleva un pantallazo real (cuenta del relator, 01-12-2026, recortado sin datos personales) o una foto de los
clips de Flow del curso, en un marco inclinado. Van después de la entrega de su tema; al cierre, una lámina los reúne."""
from comunes import B, notas, fuente

TOTAL = 9

# Ilustraciones hechas en HTML para la clase (datos ficticios), en vez de fotos de archivo
_ONDA = ''.join(f'<span style="height:{h}px"></span>' for h in
                [18, 34, 52, 70, 44, 26, 60, 84, 58, 36, 22, 48, 76, 90, 64, 40, 28, 54, 72, 46])
ILUS = {
    'foto-planilla': '''<div class="il">
  <div class="il-papel" aria-hidden="true"><p class="il-t"><span>Producto</span><span>Cant.</span></p><p><span>Guantes</span><span>40</span></p><p><span>Casco</span><span>12</span></p><p><span>Cloro</span><span>24</span></p><p><span>Escobillón</span><span>10</span></p></div>
  <div class="il-flecha" aria-hidden="true"><b>→</b>Gemini</div>
  <div class="il-hoja" aria-hidden="true"><table><tr><th></th><th>A</th><th>B</th></tr><tr><th>1</th><td><b>Producto</b></td><td class="n"><b>Cant.</b></td></tr><tr><th>2</th><td>Guantes</td><td class="n">40</td></tr><tr><th>3</th><td>Casco</td><td class="n">12</td></tr><tr><th>4</th><td>Cloro</td><td class="n">24</td></tr><tr><th>5</th><td>Escobillón</td><td class="n">10</td></tr><tr class="tot"><th>6</th><td>A mano: 86 ✓</td><td class="n">86</td></tr></table></div>
</div>''',
    'documentos-audio': f'''<div class="il">
  <div class="il-docs" aria-hidden="true"><p class="il-doc"><i></i><span>Guía de atención<small>PDF público</small></span></p><p class="il-doc"><i></i><span>Recomendaciones<small>Página web</small></span></p><p class="il-doc"><i></i><span>Instructivo<small>Documento de Google</small></span></p></div>
  <div class="il-flecha" aria-hidden="true"><b>→</b>Cuaderno</div>
  <div class="il-audio" aria-hidden="true"><div class="il-onda">{_ONDA}</div><div class="il-voces"><span>Voz 1</span><span>Voz 2</span></div><p class="il-play"><b>▶</b>Resumen en audio · en español</p></div>
</div>''',
}


def _visual(v):
    """v = (tipo, archivo, dirección o pie, alt). tipo «cap» = pantallazo en marco de navegador; «foto» = foto."""
    tipo, archivo, texto, alt = v
    if tipo == 'ilus':
        return f'<figure class="hk-visual hk-ilus anim" style="--d:2" role="img" aria-label="{alt}">{ILUS[archivo]}<figcaption>{texto}</figcaption></figure>'
    if tipo == 'cap':
        return (f'<figure class="hk-visual hk-cap anim" style="--d:2"><div class="hk-marco">'
                f'<div class="hk-barra"><i></i><i></i><i></i><span>{texto}</span></div>'
                f'<img src="img/{archivo}" alt="{alt}"></div>'
                f'<figcaption><span class="hk-real">Pantallazo real</span> 01-12-2026 · datos de prueba</figcaption></figure>')
    return (f'<figure class="hk-visual hk-foto anim" style="--d:2"><div class="hk-marco"><img src="img/{archivo}" alt="{alt}"></div>'
            f'<figcaption>{texto}</figcaption></figure>')


def _hack(n, parte, titulo_corto, titulo, lead, pasos, tip, fte, nts, visual):
    lis = ''.join(f'<li class="anim" style="--d:{k + 2}"><span class="hk-n">{k}</span><p><b>{h3}</b><span>{mono}</span></p></li>'
                  for k, (h3, mono) in enumerate(pasos, 1))
    return f'''<section class="slide hack hk-l" data-titulo="{titulo_corto}" data-parte="{parte}">
  <div class="hk-grid">
    <div class="hk-col">
      <p class="kicker anim"><span class="hack-chip">⚡ Hack {n} de {TOTAL}</span> para usarlo mañana</p>
      <h1 class="anim" style="--d:1">{titulo}</h1>
      <p class="hk-lead anim" style="--d:1">{lead}</p>
      <ol class="hk-pasos">{lis}</ol>
      <p class="hk-tip anim" style="--d:6"><span aria-hidden="true">💡</span><span><b>Tip:</b> {tip}</span></p>
    </div>
    {_visual(visual)}
  </div>
  {fuente(fte)}
  {nts}
</section>'''


# (bloque, título corto, título, lead, pasos, tip, fuente, notas, nombre corto, herramienta, visual)
HACKS = [
    ('m2t1', 'dicta y que la IA lo ordene', 'Dicta tus notas y que la IA las ordene',
     'Hablas más rápido de lo que escribes: deja que la IA ponga el orden.',
     [('Abre un documento de Google', 'Herramientas → Escribir por voz (Ctrl + Mayús + S)'),
      ('Di tus notas tal como salen', '«Reunión con el proveedor… quedamos en que…»'),
      ('Pégalas en Gemini', '«Ordénalas como minuta: acuerdos, responsable y fecha.»')],
     'termina el pedido con «Si falta algo, escribe [FALTA]»: así no completa con datos inventados.',
     'Fuente: Google (s. f.), «Escribir y editar con la voz».',
     ['En Google Docs: Herramientas → Escribir por voz (Ctrl + Mayús + S), en el navegador del computador. El pantallazo es real (01-12-2026). En Gemini también hay un botón de micrófono para dictar directo el pedido.',
      'Hazlo en vivo: dicta notas desordenadas de una reunión ficticia, pégalas en Gemini y muestra cómo marca [FALTA]. El borrador lo hace la IA; la revisión, tú.',
      'Pregunta al chat: ¿qué escribirías dictando en tu trabajo?'],
     'Dicta y que la IA ordene', 'Docs + Gemini',
     ('cap', 'cap-docs-voz.jpg', 'docs.google.com', 'Pantallazo real de Google Docs: menú Herramientas con la opción Escribir por voz')),
    ('m2t2', 'tu propio asistente', 'Tu plantilla, convertida en tu propio asistente',
     'Gemini puede guardar tus instrucciones: los Gems, que ahora se llaman «Habilidades».',
     [('Crea una habilidad', 'En Gemini: Habilidades → Crear (antes, Gems → nuevo Gem)'),
      ('Pega tu plantilla', 'Rol, restricciones y un ejemplo: tu versión 2 de la entrega'),
      ('Úsala cada vez', 'Le das los datos y responde con tu formato, siempre igual')],
     'antes de usarla en serio, pruébala con un caso difícil, como un cliente molesto o un dato que falta.',
     'Fuente: Google (s. f.), «Get started with Gems in Gemini Apps».',
     ['Real al 01-12-2026: Gemini avisa «Tus Gems ahora son habilidades» y los Gems se pueden ver hasta el 23-12-2026. El pantallazo es de la cuenta del relator (plan Pro); en una cuenta gratuita el nombre puede verse aún como Gems. Revísalo antes de la clase.',
      'Muestra una preparada antes: «Correo de seguimiento de pago» con la plantilla del tema. Es la entrega del tema convertida en herramienta de todos los días.',
      'Nada de datos reales en las instrucciones: lo que va ahí se usa en cada conversación.'],
     'Tu propio asistente', 'Habilidades (Gems) de Gemini',
     ('cap', 'cap-gemini-habilidades.jpg', 'gemini.google.com', 'Pantallazo real de Gemini: página Habilidades con el botón Crear')),
    ('m2t3', 'una presentación con Canvas', 'Tu presentación, armada por Gemini en Canvas',
     'Canvas es el espacio de trabajo de Gemini: le das tu brief y arma las láminas. Gratis.',
     [('Elige Canvas', 'En Gemini: + → Más herramientas → Canvas'),
      ('Pide la presentación', '«Crea una presentación de 6 láminas. Mensaje clave: … Audiencia: …»'),
      ('Expórtala', 'Exportar → Presentaciones, PDF o PPTX, y ahí la depuras')],
     'pídele que escriba [FALTA DATO] cuando le falte algo: en la prueba lo hizo con el responsable y la fecha.',
     'Fuente: Google (s. f.), «Create docs, apps & more with Canvas».',
     ['Probado el 01-12-2026 con el brief ficticio de Andrés: Canvas armó «Propuesta de Reserva de 30 Cajas para Bodega» y escribió [FALTA DATO] en el responsable y la fecha. Ojo: pedimos 6 láminas y entregó 7. Eso es justo lo que se depura en la entrega.',
      'Exportar ofrece Presentaciones (Google Slides), PDF y PPTX. Hazlo en vivo y muestra el menú.',
      'Es el flujo de la entrega: mensaje y audiencia primero, la IA arma, tú depuras y anotas tres arreglos.'],
     'Presentación en Canvas', 'Canvas de Gemini',
     ('cap', 'cap-canvas-presentacion.jpg', 'gemini.google.com', 'Pantallazo real de Gemini Canvas: la presentación «Reserva de 30 Cajas» con [FALTA DATO] y el menú Exportar a Presentaciones, PDF o PPTX')),
    ('m2t3', 'de esquema a láminas', 'De tu esquema a láminas, con Gamma',
     'Gamma diseña láminas a partir de un texto; tú pones el mensaje y la depuración.',
     [('Ten tu esquema listo', 'Mensaje clave y los seis títulos, ya revisados'),
      ('Pégalo en Gamma', 'Crea desde un texto: cada título, una lámina'),
      ('Depura y exporta', 'Quita el relleno, revisa cada cifra y exporta a PDF')],
     'pégale el esquema ya depurado, no un pedido vago: el plan gratuito trae 400 créditos que no se recargan.',
     'Fuente: Gamma (s. f.), «Planes y precios».',
     ['Gamma Free: 400 créditos al registrarse, que no se recargan (ayuda de Gamma, revisada el 01-12-2026); exporta a PDF, PPTX y Google Slides, y las láminas llevan su marca.',
      'Compáralo con Canvas: Gamma diseña más, pero gasta créditos; Canvas es parte de Gemini. Los dos piden lo mismo: llegar con el mensaje claro.'],
     'Esquema a láminas', 'Gamma',
     ('cap', 'cap-gamma.jpg', 'gamma.app', 'Pantallazo real de la portada de Gamma en español')),
    ('m2t4', 'de la foto a la planilla', 'De la foto a la planilla',
     'Una tabla impresa, una boleta o una pizarra: Gemini la pasa a columnas.',
     [('Sácale una foto', 'Un listado o una tabla impresa, con datos de prueba'),
      ('Súbela a Gemini', '«Pasa esta tabla a columnas para pegar en Hojas de cálculo. No agregues datos.»'),
      ('Pégala y compruébala', 'Cuenta las filas y suma una columna a mano: ¿coincide?')],
     'la IA lee imágenes, pero puede leer mal un número: compruébalo como en «El error que no avisa».',
     'Fuente: Google (s. f.), «Usa las Apps con Gemini».',
     ['Gemini acepta imágenes (+ → Subir archivos): con la foto de una tabla devuelve columnas listas para pegar en una planilla.',
      'Hazlo en vivo con una lista escrita a mano con datos inventados. Si un 8 se leyó como 3, la suma lo delata.',
      'Nunca con boletas, fichas o listados reales con nombres, RUT o montos.'],
     'De la foto a la planilla', 'Gemini',
     ('ilus', 'foto-planilla', 'Ejemplo ficticio: la lista a mano, en columnas, y la suma comprobada', 'Ilustración: una lista escrita a mano pasa por Gemini y queda como planilla, con la suma comprobada a mano')),
    ('m3t1', 'tus documentos en un podcast', 'Tus documentos, convertidos en podcast',
     'Un cuaderno de Gemini crea una conversación en audio sobre tus fuentes, en español.',
     [('Arma un cuaderno', 'En Gemini: Cuadernos → Nuevo cuaderno; sube 2 o 3 fuentes públicas'),
      ('Pide el resumen en audio', 'Dos voces conversan sobre tus fuentes; lo puedes descargar'),
      ('Escúchalo y vuelve al texto', 'Camino a la casa; después toca las citas para comprobar')],
     'solo documentos públicos o sin datos personales: nada interno de tu empresa.',
     'Fuentes: Google (s. f.), «Generate Audio Overview in NotebookLM»; Google (s. f.), «Información sobre Gemini Notebook».',
     ['Al 01-12-2026, los cuadernos (antes NotebookLM) aparecen dentro de Gemini, en la barra lateral: «Cuadernos → Nuevo cuaderno». En el cuaderno, la opción de resumen en audio genera una conversación entre dos voces sobre las fuentes, en español. Tarda unos minutos.',
      'Muéstralo con un cuaderno preparado antes de la clase (dos guías públicas) y pon 30 segundos de audio.',
      'Revisa los límites del plan gratuito antes de prometer cuántos al día.'],
     'Tus documentos en podcast', 'Cuadernos de Gemini',
     ('ilus', 'documentos-audio', 'Tres fuentes públicas, una conversación en audio', 'Ilustración: tres documentos entran a un cuaderno y salen como un resumen en audio de dos voces')),
    ('m3t2', '¿quién está detrás de esta página?', '¿Quién está detrás de esta página?',
     'Google te dice quién publica un sitio y desde cuándo, sin salir de la búsqueda.',
     [('Busca en Google', 'El dato o el nombre del sitio que quieres revisar'),
      ('Abre los tres puntos', '⋮ junto al resultado: «Más información sobre la fuente»'),
      ('Juzga la fuente', 'Autoría, fecha y respaldo: ¿alta, media o baja?')],
     'si no sabes quién publica una página, no la cites todavía: búscala por fuera, como en la lectura lateral.',
     'Fuente: Google (s. f.), «Learn more about a web page».',
     ['Pantallazo real (01-12-2026), búsqueda «ley 19628 bcn»: el panel dice «Más información sobre la fuente · BCN · Google indexó www.bcn.cl hace más de 10 años». Es lectura lateral en un clic.',
      'Hazlo en vivo con un sitio conocido y uno desconocido, y pide al chat su juicio: alta, media o baja.'],
     '¿Quién está detrás?', 'Google',
     ('cap', 'cap-google-fuente.jpg', 'google.com/search', 'Pantallazo real de Google: panel «Más información sobre la fuente» del sitio de la BCN, indexado hace más de 10 años')),
    ('m3t3', 'un informe con fuentes en minutos', 'Un informe con fuentes, en minutos',
     'Deep Research de Gemini revisa muchas páginas y entrega un informe con sus fuentes.',
     [('Actívalo', 'En Gemini: + → Más herramientas → Deep Research'),
      ('Revisa el plan', 'Te muestra qué va a buscar: ajústalo antes de empezar'),
      ('Úsalo como mapa', 'Abre las fuentes y cita las originales en tu informe')],
     'no pegues el informe tal cual: revisar muchas páginas no es haberlas leído bien.',
     'Fuente: Google (s. f.), «Use Deep Research in Gemini Apps».',
     ['Ruta real al 01-12-2026: + → Más herramientas → Deep Research (en el mismo menú está Canvas). Sin plan pagado tiene un límite de uso. Sirve al comienzo, cuando no conoces el tema.',
      'Muéstralo con un informe preparado antes (tarda varios minutos). Cada dato del informe se trata igual que cualquier respuesta: se abre la fuente y se comprueba.'],
     'Informe con fuentes', 'Gemini Deep Research',
     ('cap', 'cap-gemini-herramientas.jpg', 'gemini.google.com', 'Pantallazo real de Gemini: menú Más herramientas con Canvas y Deep Research')),
    ('m3t4', 'el chat que no queda guardado', 'El chat que no queda guardado',
     'La conversación temporal no aparece en tus recientes ni se usa para mejorar la IA de Google.',
     [('Actívala', 'En Gemini: el botón «Activar conversación temporal», arriba a la derecha'),
      ('Úsala para lo de paso', 'Se guarda 72 horas por seguridad y luego se borra'),
      ('Y anonimiza igual', 'Nombres por roles: «Paciente A», «Cliente 1»')],
     'aunque la conversación sea temporal, lo confidencial no se pega: la regla del tema sigue valiendo.',
     'Fuente: Google (2026), «Centro de privacidad de las Apps con Gemini».',
     ['Texto real de Gemini (01-12-2026): «Las conversaciones temporales no aparecen en las conversaciones recientes y no se usan para mejorar la IA de Google. Se almacenan durante 72 horas por motivos de seguridad».',
      'Muéstralo en vivo y conecta con «Guardar actividad»: con ese ajuste encendido, revisores humanos pueden leer conversaciones para mejorar el servicio.'],
     'El chat que no se guarda', 'Gemini',
     ('cap', 'cap-gemini-temporal.jpg', 'gemini.google.com', 'Pantallazo real de Gemini: conversación temporal, «¿Solo estás de paso?»')),
]

HACKS = [(i + 1,) + h for i, h in enumerate(HACKS)]
TOTAL = len(HACKS)
NUMERO = {7: 'siete', 8: 'ocho', 9: 'nueve', 10: 'diez'}


def hack(n, parte=None):
    """El hack n. parte: el bloque del plan donde se muestra (por defecto, el de su tema)."""
    h = HACKS[n - 1]
    nts = notas(*h[8], 'Se muestra al abrir la sala, en un minuto: es para usarlo en la entrega de su tema.') if parte else notas(*h[8])
    return _hack(h[0], parte or B[h[1]], f'Hack {h[0]}: {h[2]}', h[3], h[4], h[5], h[6], h[7], nts, h[11])


def hacks_de(bloque):
    """Las láminas de hack de un bloque del plan, en orden."""
    return [hack(h[0]) for h in HACKS if B[h[1]] == bloque]


def resumen():
    tarj = ''.join(f'<article class="card hk8 anim" style="--d:{k + 1}"><p class="hk8-n">{h[0]}</p><div class="hk8-txt"><p class="hk8-t">{h[9]}</p><p class="hk8-h">{h[10]}</p></div></article>'
                   for k, h in enumerate(HACKS))
    palabra = NUMERO.get(TOTAL, str(TOTAL))
    return f'''<section class="slide hack" data-titulo="Tus {palabra} hacks" data-parte="{B['ci']}">
  <header class="cab"><p class="kicker"><span class="hack-chip">⚡ Hacks de IA</span> para llevar</p><h1>Tus {palabra} hacks para mañana</h1></header>
  <div class="grid-3 hk8-grid crece">{tarj}</div>
  <div class="chat anim" style="--d:9"><svg class="i"><use href="#i-message-circle"/></svg><span>¿Cuál vas a probar primero? Escribe su número en el chat.</span></div>
  {notas('Repaso rápido de los nueve hacks, uno por tema (dos en presentaciones). Todos se pueden usar sin plan pagado; los límites cambian, así que conviene revisarlos antes de usarlos en serio.',
         'Pide en el chat el número del que van a probar primero y comenta el más votado.')}
</section>'''
