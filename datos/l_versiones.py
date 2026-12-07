# -*- coding: utf-8 -*-
"""«Un mismo hecho, 36 mensajes»: el combinador del tema 1 (M2), rehecho el 07-12-2026.

Pedido del relator: el texto generado no se leía (letra oscura sobre tarjeta oscura) y la demostración debía verse
realista, con grado de cercanía, variantes y un mapa de empatía del público objetivo.

· Para (4) × Por (3) × Cercanía (3) = 36 textos escritos para la clase (no son resultados de una IA).
· El centro imita el canal: ventana de correo, conversación de WhatsApp o guion de llamada.
· La derecha muestra el mapa de empatía de quien lee (versión reducida) y qué significa el grado de cercanía.
· El prompt de la izquierda se arma solo con las tres elecciones y con «lo que le importa» del mapa.

Personas, empresa y datos ficticios. La obra: torre B; quien escribe: Camila Soto, jefa de terreno.
"""
import html as _h

from comunes import ico

HECHO = 'el fierro de la OC 4512 llega el jueves 10 y no el martes 8.'
REMITE = ('Camila Soto', 'jefa de terreno')

# clave, botón, a quién (prompt), nombre, cargo, iniciales, lo que le importa (prompt), mapa: piensa, le preocupa, necesita, hará
AUD = [
    ('jefatura', 'Jefatura', 'mi jefatura', 'Patricia Rojas', 'Gerenta de proyecto', 'PR',
     'decidir hoy, con el plazo y el costo a la vista',
     ('«¿Cuánto cuesta y cómo queda el plazo?»', 'Pagar una cuadrilla detenida y explicarle un atraso al cliente.',
      'Una propuesta con fecha, no solo el problema.', 'Aprobar o rechazar, hoy.')),
    ('proveedor', 'Proveedor', 'un proveedor', 'Hugo Vera', 'Ejecutivo de cuentas · Aceros del Sur', 'HV',
     'saber qué debe confirmar y para cuándo',
     ('«¿Me van a cobrar el atraso?»', 'Perder la cuenta y cargar con otro reclamo.',
      'Día, hora y lugar exactos, y qué esperas de él.', 'Confirmar el despacho por escrito.')),
    ('cliente', 'Cliente', 'una clienta', 'Marcela Lagos', 'Clienta · inmobiliaria', 'ML',
     'saber si cambia su fecha de entrega, sin códigos internos',
     ('«¿Se atrasa mi entrega?»', 'Enterarse tarde, o por otra persona.',
      'Saber si cambia su fecha, sin códigos internos.', 'Quedarse tranquila o pedir una reunión.')),
    ('equipo', 'Equipo', 'mi equipo', 'Equipo de terreno', 'Torre B · Luis Paredes, capataz', 'ET',
     'saber qué hace cada uno, qué día y a qué hora',
     ('«¿Qué hago mañana?»', 'Quedar parados o saberlo a última hora.',
      'Tareas con nombre, día y hora.', 'Reorganizar la cuadrilla.')),
]
CAN = [('correo', 'Correo', 'un correo con asunto, de máximo 80 palabras'),
       ('whatsapp', 'WhatsApp', 'un WhatsApp de máximo 3 líneas'),
       ('llamada', 'Llamada', 'un guion de llamada en 3 puntos')]
# clave, botón, cómo se dice en el prompt, nivel (1-3), qué significa
CER = [('distante', 'Distante', 'distante (de usted, formal y con contexto)', 1,
        'Casi no se conocen. De usted, con saludo y despedida completos: te presentas y das el contexto.'),
       ('cordial', 'Cordial', 'cordial (por el nombre, cortés y al grano)', 2,
        'Trabajan juntos seguido. Por el nombre, con cortesía y al grano.'),
       ('confianza', 'De confianza', 'de confianza (de tú, sin fórmulas)', 3,
        'Años trabajando juntos. De tú y sin fórmulas: lo justo para decidir.')]
INICIAL = ('jefatura', 'correo', 'cordial')

T = {
    # ------------------------------------------------------------------ JEFATURA
    ('jefatura', 'correo', 'distante'): 'Asunto: Torre B · atraso de acero: solicito aprobar nueva fecha de hormigonado\n\nEstimada Sra. Rojas:\n\nLe informo que Aceros del Sur entregará el fierro de la OC 4512 el jueves 10 y no el martes 8. Para no detener a la cuadrilla, propongo hormigonar la losa del piso 6 el martes 15 en lugar del viernes 11. El plazo del contrato no cambia.\n\n¿Podría aprobar el cambio hoy antes de las 17:00? Así alcanzo a reagendar los camiones.\n\nAtentamente,\nCamila Soto\nJefa de terreno',
    ('jefatura', 'correo', 'cordial'): 'Asunto: OC 4512 llega el jueves: propongo hormigonar el martes 15\n\nPatricia:\n\nAceros del Sur confirmó que el fierro de la OC 4512 llega el jueves 10, no el martes 8. Propongo mover el hormigonado de la losa del piso 6 del viernes 11 al martes 15. Mientras tanto, la cuadrilla trabaja en la torre A y no queda detenida.\n\n¿Lo apruebas hoy antes de las 17:00? Necesito reagendar los camiones.\n\nSaludos,\nCamila',
    ('jefatura', 'correo', 'confianza'): 'Asunto: Fierro atrasado: ¿muevo el hormigonado al martes?\n\nPati:\n\nEl fierro de la 4512 llega el jueves, no el martes. Si hormigonamos el martes 15 en vez del viernes, no perdemos días: mando la cuadrilla a la torre A.\n\n¿Me das el OK antes de las 17:00 para mover los camiones?\n\nCamila',
    ('jefatura', 'whatsapp', 'distante'): 'Buenas tardes, Sra. Rojas. Le escribe Camila Soto, de terreno. El fierro de la OC 4512 llega el jueves 10 y no el martes.\n\nLe envié un correo con la propuesta. ¿Podría revisarlo antes de las 17:00? Muchas gracias.',
    ('jefatura', 'whatsapp', 'cordial'): 'Patricia, el fierro de la OC 4512 llega el jueves, no el martes. Propongo hormigonar la losa 6 el martes 15.\n\n¿Me das el OK hoy antes de las 17:00?',
    ('jefatura', 'whatsapp', 'confianza'): 'Pati, se atrasó el fierro: llega el jueves 😬\n\n¿Muevo el hormigonado al martes 15? Necesito tu OK antes de las 5 para mover los camiones 🙏',
    ('jefatura', 'llamada', 'distante'): 'Me presento: Camila Soto, jefa de terreno de la torre B.\nEl fierro llega el jueves 10 y no el martes: propongo hormigonar el martes 15.\nLe pido su aprobación hoy antes de las 17:00; se lo confirmo por correo.',
    ('jefatura', 'llamada', 'cordial'): 'El fierro de la OC 4512 llega el jueves, no el martes.\nPropongo hormigonar la losa 6 el martes 15; la cuadrilla va a la torre A.\nNecesito tu aprobación hoy antes de las 17:00.',
    ('jefatura', 'llamada', 'confianza'): 'Se atrasó el fierro: llega el jueves.\nLo resuelvo moviendo el hormigonado al martes 15.\n¿Me das el OK ahora y aviso a los camiones?',
    # ------------------------------------------------------------------ PROVEEDOR
    ('proveedor', 'correo', 'distante'): 'Asunto: OC 4512 · confirmación de entrega el jueves 10-12\n\nEstimado Sr. Vera:\n\nTomamos nota de que la entrega de la OC 4512 se traslada del martes 8 al jueves 10 de diciembre. Le solicitamos confirmar por escrito el despacho para las 8:00 en la obra y, conforme a la orden de compra, avisar con 48 horas cualquier nuevo cambio.\n\nQuedo atenta a su confirmación.\n\nAtentamente,\nCamila Soto\nJefa de terreno',
    ('proveedor', 'correo', 'cordial'): 'Asunto: OC 4512 · entrega el jueves 10 a las 8:00\n\nHola, Hugo:\n\nRecibido el cambio: la OC 4512 llega el jueves 10 y no el martes. Para organizar la descarga, ¿me confirmas que el camión está en la obra a las 8:00?\n\nSi aparece otro atraso, avísame con 48 horas, como quedamos.\n\nSaludos,\nCamila Soto',
    ('proveedor', 'correo', 'confianza'): 'Asunto: La 4512 el jueves: que sea a las 8:00\n\nHugo:\n\nYa moví todo para recibir el fierro el jueves. Necesito el camión a las 8:00 en punto: la cuadrilla va a estar esperando.\n\nConfírmame hoy y, si algo se complica, llámame antes, no después.\n\nGracias,\nCamila',
    ('proveedor', 'whatsapp', 'distante'): 'Buenos días, Sr. Vera. Le escribe Camila Soto, de la obra torre B. Recibimos el cambio de la OC 4512 al jueves 10.\n\n¿Nos confirma el despacho a las 8:00? Gracias.',
    ('proveedor', 'whatsapp', 'cordial'): 'Hola, Hugo. Recibido: la OC 4512 llega el jueves 10.\n\n¿Me confirmas el camión a las 8:00? Gracias.',
    ('proveedor', 'whatsapp', 'confianza'): 'Hugo, quedamos en jueves entonces. Camión a las 8:00, porfa: tengo a la cuadrilla esperando.\n\n¿Confirmado? 👍',
    ('proveedor', 'llamada', 'distante'): 'Me presento y confirmo que recibimos el cambio al jueves 10.\nNecesitamos el despacho a las 8:00, en la obra.\nPido la confirmación por escrito y un aviso de 48 horas ante otro cambio.',
    ('proveedor', 'llamada', 'cordial'): 'Confirmo que la OC 4512 llega el jueves 10.\nNecesitamos el camión a las 8:00.\nSi hay otro atraso, avísame con 48 horas.',
    ('proveedor', 'llamada', 'confianza'): 'Jueves a las 8:00, ¿seguro?\nLa cuadrilla va a estar esperando ese camión.\nSi se mueve otra vez, llámame apenas lo sepas.',
    # ------------------------------------------------------------------ CLIENTE
    ('cliente', 'correo', 'distante'): 'Asunto: Torre B · una faena cambia de fecha; el plazo se mantiene\n\nEstimada Sra. Lagos:\n\nLe informamos que el hormigonado de la losa del piso 6 se realizará el martes 15 de diciembre y no el viernes 11, por un atraso de dos días en la entrega de acero. La fecha de término comprometida no cambia.\n\nEl informe semanal del viernes incluirá el detalle. Quedo a su disposición para cualquier consulta.\n\nAtentamente,\nCamila Soto\nJefa de terreno',
    ('cliente', 'correo', 'cordial'): 'Asunto: Torre B · una faena cambia de día; el plazo se mantiene\n\nHola, Marcela:\n\nUna novedad de la semana: la losa del piso 6 se hormigona el martes 15 y no el viernes 11, porque el acero llega dos días después. El plazo de entrega se mantiene.\n\nEl detalle va en el informe del viernes. Si prefieres verlo antes, te llamo.\n\nSaludos,\nCamila Soto',
    ('cliente', 'correo', 'confianza'): 'Asunto: Piso 6: hormigonamos el martes; el plazo sigue igual\n\nMarcela:\n\nPara que no te sorprenda en la visita del viernes: la losa del piso 6 se hormigona el martes 15. El acero llega dos días tarde, pero ya lo absorbimos y el plazo sigue igual.\n\nCualquier cosa, me llamas.\n\nCamila',
    ('cliente', 'whatsapp', 'distante'): 'Buenas tardes, Sra. Lagos. Le escribe Camila Soto, de la obra. Una faena del piso 6 pasa del viernes 11 al martes 15; la fecha de término no cambia.\n\nLe envío el detalle por correo.',
    ('cliente', 'whatsapp', 'cordial'): 'Hola, Marcela. Una novedad: la losa del piso 6 se hormigona el martes 15 y no el viernes. El plazo de entrega se mantiene.\n\nEl detalle va en el informe del viernes.',
    ('cliente', 'whatsapp', 'confianza'): 'Marcela, aviso corto: el piso 6 se hormigona el martes y no el viernes. El plazo sigue igual, tranquila 🙂\n\nEl viernes te lo muestro en la visita.',
    ('cliente', 'llamada', 'distante'): 'Me presento y aviso un cambio menor en el programa.\nLa losa del piso 6 pasa del viernes 11 al martes 15.\nLa fecha de término no cambia; envío el detalle por correo.',
    ('cliente', 'llamada', 'cordial'): 'Una faena del piso 6 pasa del viernes al martes 15.\nEl plazo de entrega se mantiene.\nEl detalle va en el informe del viernes.',
    ('cliente', 'llamada', 'confianza'): 'El piso 6 se hormigona el martes, no el viernes.\nEl plazo sigue igual.\n¿Lo vemos en la visita del viernes?',
    # ------------------------------------------------------------------ EQUIPO
    ('equipo', 'correo', 'distante'): 'Asunto: Torre B · cambio en el programa de la semana\n\nEstimado equipo:\n\nEl fierro de la OC 4512 llegará el jueves 10 a las 8:00 y no el martes. Por eso, el martes y el miércoles la cuadrilla de enfierradores trabajará en la torre A. El hormigonado de la losa del piso 6 queda para el martes 15, sujeto a la aprobación de gerencia.\n\nConfirmaré el programa hoy a las 17:30.\n\nAtentamente,\nCamila Soto\nJefa de terreno',
    ('equipo', 'correo', 'cordial'): 'Asunto: Hormigonado pasa al martes 15 (si se aprueba hoy)\n\nEquipo:\n\nEl fierro llega el jueves a las 8:00, no el martes. Si Patricia aprueba, hormigonamos la losa 6 el martes 15.\n\nLuis: martes y miércoles, la cuadrilla a la torre A.\nMarta: reagenda los camiones para el 15.\n\nConfirmo a las 17:30.\n\nCamila',
    ('equipo', 'correo', 'confianza'): 'Asunto: Cambio de planes: el fierro llega el jueves\n\nEquipo:\n\nSe atrasó el fierro: llega el jueves a las 8:00. Nadie queda parado: Luis, llévate a la cuadrilla a la torre A el martes y el miércoles.\n\nHormigonamos el martes 15 si Patricia da el OK. Les confirmo a las 17:30. ¡Gracias por la flexibilidad!\n\nCamila',
    ('equipo', 'whatsapp', 'distante'): 'Estimado equipo: el fierro llega el jueves 10 a las 8:00, no el martes. Martes y miércoles, la cuadrilla trabaja en la torre A.\n\nConfirmo el programa hoy a las 17:30.',
    ('equipo', 'whatsapp', 'cordial'): 'Equipo 👷 el fierro llega el jueves a las 8:00. Si se aprueba, hormigonamos el martes 15.\n\nLuis, ¿mueves la cuadrilla a la torre A martes y miércoles? Confirmo a las 17:30.',
    ('equipo', 'whatsapp', 'confianza'): 'Chiquillos, se atrasó el fierro: llega el jueves 😬 Luis, cuadrilla a la torre A mañana y el miércoles.\n\nHormigón el martes 15 si hay OK. Aviso a las 5:30 👍',
    ('equipo', 'llamada', 'distante'): 'El fierro llega el jueves 10 a las 8:00, no el martes.\nMartes y miércoles, la cuadrilla trabaja en la torre A.\nEl programa definitivo se confirma hoy a las 17:30.',
    ('equipo', 'llamada', 'cordial'): 'El fierro llega el jueves a las 8:00.\nLuis mueve la cuadrilla a la torre A martes y miércoles.\nHormigonado el martes 15 si se aprueba; confirmo a las 17:30.',
    ('equipo', 'llamada', 'confianza'): 'Se atrasó el fierro: llega el jueves a las 8:00.\nLuis, ¿te llevas la cuadrilla a la torre A?\nTe confirmo lo del martes 15 a las 5:30.',
}
assert len(T) == len(AUD) * len(CAN) * len(CER), 'faltan combinaciones'


def _parrafos(txt):
    return ''.join(f'<p>{_h.escape(p).replace(chr(10), "<br>")}</p>' for p in txt.split('\n\n'))


def _correo(a, txt):
    asunto, cuerpo = txt.split('\n\n', 1)
    asunto = asunto.replace('Asunto: ', '', 1)
    return f'''<div class="mk-barra"><i></i><i></i><i></i><span>Mensaje nuevo</span></div>
        <p class="mk-fila"><span>De</span>{REMITE[0]}</p>
        <p class="mk-fila"><span>Para</span>{a[3]}</p>
        <p class="mk-fila mk-asunto"><span>Asunto</span>{_h.escape(asunto)}</p>
        <div class="mk-cuerpo">{_parrafos(cuerpo)}</div>'''


def _whatsapp(a, txt):
    burb = txt.split('\n\n')
    b = ''.join(f'<p class="mk-burb">{_h.escape(x)}<small>16:{12 + i:02d} <b>✓✓</b></small></p>' for i, x in enumerate(burb))
    return f'''<div class="mk-wcab"><b class="mk-av">{a[5]}</b><span><strong>{a[3]}</strong><small>{a[4]}</small></span>{ico('phone')}{ico('video')}</div>
        <div class="mk-wchat"><span class="mk-dia">Hoy</span>{b}</div>
        <div class="mk-wpie"><span>Mensaje</span>{ico('send')}</div>'''


def _llamada(a, txt):
    pts = ''.join(f'<li>{_h.escape(x)}</li>' for x in txt.split('\n'))
    return f'''<div class="mk-lcab"><b class="mk-av">{a[5]}</b><span><strong>Llamada a {a[3]}</strong><small>{a[4]}</small></span><em>{ico('phone')}Guion a la vista</em></div>
        <ol class="mk-pts">{pts}</ol>
        <p class="mk-lpie">{ico('mail')}Después de cortar: un mensaje breve que deje el acuerdo por escrito.</p>'''


_MOCK = {'correo': _correo, 'whatsapp': _whatsapp, 'llamada': _llamada}


def _botones(lista, grupo, inicial):
    b = ''.join(f'<button type="button" class="cmb-op{" on" if x[0] == inicial else ""}" data-v3-opt="{x[0]}"'
                f'{" data-ini" if x[0] == inicial else ""}>{x[1]}</button>' for x in lista)
    return f'<div class="cmb-g" data-grupo="{grupo}">{b}</div>'


def _prompt(ak, fk, ck):
    a = next(x for x in AUD if x[0] == ak)
    f = next(x for x in CAN if x[0] == fk)
    c = next(x for x in CER if x[0] == ck)
    return f'Escribe {f[2]} para {a[2]}. Relación: {c[2]}. Le importa {a[6]}. Hecho: […]'


def _mapa(a, visible):
    et = (('brain', 'Piensa'), ('triangle-alert', 'Le preocupa'), ('hand-helping', 'Necesita de ti'), ('mouse-pointer-click', 'Hará al leerte'))
    celdas = ''.join(f'<div class="emp-c"><span>{ico(i)}{n}</span><p>{t}</p></div>' for (i, n), t in zip(et, a[7]))
    return f'''<div class="cmb-emp" data-emp="{a[0]}"{"" if visible else " hidden"}>
        <div class="emp-quien"><b class="mk-av">{a[5]}</b><span><strong>{a[3]}</strong><small>{a[4]}</small></span></div>
        <div class="emp-g">{celdas}</div>
      </div>'''


def _cercania(c, visible):
    puntos = ''.join('<i class="on"></i>' if k < c[3] else '<i></i>' for k in range(3))
    return (f'<div class="cmb-cer" data-cer="{c[0]}"{"" if visible else " hidden"}><p class="cer-t"><span class="cer-m">{puntos}</span>'
            f'<b>{c[1]}</b></p><p>{c[4]}</p></div>')


def cuerpo():
    """El HTML del combinador (sin cabecera ni notas)."""
    datos = {
        'a': {x[0]: {'quien': x[2], 'importa': x[6]} for x in AUD},
        'f': {x[0]: x[2] for x in CAN},
        'c': {x[0]: x[2] for x in CER},
    }
    import json
    msjs = []
    for a in AUD:
        for f in CAN:
            for c in CER:
                k = (a[0], f[0], c[0])
                oculto = '' if k == INICIAL else ' hidden'
                msjs.append(f'<div class="cmb-msj mk-{f[0]}" data-combo="{"|".join(k)}"{oculto}>\n        {_MOCK[f[0]](a, T[k])}\n      </div>')
    return f'''<div class="v3-combo cmb3 crece anim" style="--d:2" data-cmb='{_h.escape(json.dumps(datos, ensure_ascii=False), quote=False).replace("'", "&#39;")}'>
    <div class="cmb-lado">
      <p class="cmb-sit"><b>El hecho:</b> {HECHO}</p>
      <p class="mini-et">1 · Para quién</p>{_botones(AUD, 'a', INICIAL[0])}
      <p class="mini-et">2 · Por dónde</p>{_botones(CAN, 'f', INICIAL[1])}
      <p class="mini-et">3 · Con cuánta cercanía</p>{_botones(CER, 'c', INICIAL[2])}
      <p class="mini-et">El prompt se arma solo</p><p class="v3-prompt cmb-prompt">{_prompt(*INICIAL)}</p>
    </div>
    <div class="cmb-centro">
      {"".join(msjs)}
      <p class="cmb-pie">Ejemplo escrito para la clase · personas y datos ficticios</p>
    </div>
    <aside class="cmb-mapa">
      <p class="mini-et">Mapa de empatía · quién lee</p>
      {"".join(_mapa(a, a[0] == INICIAL[0]) for a in AUD)}
      <p class="mini-et">Grado de cercanía</p>
      {"".join(_cercania(c, c[0] == INICIAL[2]) for c in CER)}
    </aside>
  </div>'''
