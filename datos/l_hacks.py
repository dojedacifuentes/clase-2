# -*- coding: utf-8 -*-
"""Tres hacks de IA para el trabajo (pedido del 01-12: «tips llamativos que puedan usar en su día a día»).
Uno al cierre de M2 · Tema 1, otro al cierre de M2 · Tema 4 y otro al cierre de M3 · Tema 1."""
from comunes import B, ico, notas, fuente


def _hack(n, parte, titulo_corto, titulo, lead, pasos, banda, fte, nts):
    etapas = []
    for k, (h3, mono) in enumerate(pasos, 1):
        clave = ' clave' if k == 3 else ''
        etapas.append(f'<article class="card etapa{clave} anim" style="--d:{k}"><p class="etapa-n">{k}</p><h3>{h3}</h3><p class="mono">{mono}</p></article>')
    flecha = '\n    <div class="etapa-flecha no-pptx" aria-hidden="true"></div>\n    '
    return f'''<section class="slide hack" data-titulo="{titulo_corto}" data-parte="{parte}">
  <header class="cab"><p class="kicker"><span class="hack-chip">⚡ Hack de IA</span> {n} de 3 · para usarlo mañana</p><h1>{titulo}</h1><p class="lead">{lead}</p></header>
  <div class="etapas crece">
    {flecha.join(etapas)}
  </div>
  <div class="banda anim" style="--d:4"><span class="ico-b">⚡</span><p>{banda}</p></div>
  {fuente(fte)}
  {nts}
</section>'''


def dictado():
    return _hack(1, B['m2t1'], 'Hack 1: dicta y que la IA lo ordene', 'Dicta tus notas y que la IA las ordene',
                 'Hablas más rápido de lo que escribes: deja que la IA ponga el orden.',
                 [('Abre un documento de Google', 'Herramientas → Escribir por voz, y toca el micrófono'),
                  ('Di tus notas tal como salen', '«Reunión con el proveedor… quedamos en que… falta ver…»'),
                  ('Pégalas en Gemini', '«Ordena estas notas como minuta: acuerdos, responsable y fecha. Si falta algo, escribe [FALTA].»')],
                 '<b>Pruébalo ahora:</b> dicta 30 segundos de lo que hiciste hoy y pídele una minuta.',
                 'Fuente: Google (s. f.), «Escribir y editar con la voz».',
                 notas('Hack para usar mañana: en Google Docs, Herramientas → Escribir por voz (funciona en el navegador del computador, con micrófono). En el celular sirve el micrófono del teclado.',
                       'Hazlo en vivo: dicta unas notas desordenadas de una reunión ficticia, pégalas en Gemini con el pedido de la lámina y muestra cómo marca [FALTA]. Es el tema 1 aplicado: el borrador lo hace la IA; la revisión, tú.',
                       'Pregunta al chat: ¿qué escribirías dictando en tu trabajo? (actas, avisos, respuestas a correos).'))


def foto_planilla():
    return _hack(2, B['m2t4'], 'Hack 2: de la foto a la planilla', 'De la foto a la planilla',
                 'Una tabla impresa, una boleta o una pizarra: la IA la pasa a columnas.',
                 [('Sácale una foto', 'Un listado o una tabla impresa, con datos de prueba'),
                  ('Súbela a Gemini', '«Pasa esta tabla a columnas para pegar en Hojas de cálculo. No agregues datos.»'),
                  ('Pégala y compruébala', 'Cuenta las filas y suma una columna a mano: ¿coincide?')],
                 '<b>La IA lee imágenes, pero puede leer mal un número:</b> compruébalo como en «El error que no avisa».',
                 'Fuente: Google (s. f.), «Usa las Apps con Gemini».',
                 notas('Hack para usar mañana: Gemini acepta imágenes; con una foto de una tabla te devuelve columnas listas para pegar en una planilla.',
                       'Hazlo en vivo con una lista impresa o escrita a mano con datos inventados. Cuenta las filas y suma una columna: si un 8 se leyó como 3, la suma lo delata.',
                       'Nunca con boletas, fichas o listados reales con nombres, RUT o montos: el cuidado de los datos es el mismo de las entregas.'))


def podcast():
    return _hack(3, B['m3t1'], 'Hack 3: tus documentos en un podcast', 'Tus documentos, convertidos en podcast',
                 'Gemini Notebook (antes NotebookLM) crea una conversación en audio sobre tus fuentes, en español.',
                 [('Arma un cuaderno', 'Sube dos o tres fuentes públicas: una guía, un PDF, una página'),
                  ('Pide el resumen en audio', 'Dos voces conversan sobre tus fuentes; lo puedes descargar'),
                  ('Escúchalo y vuelve al texto', 'Camino a la casa; después toca las citas para comprobar')],
                 '<b>Solo con documentos públicos</b>, o sin datos personales: nada interno de tu empresa.',
                 'Fuentes: Google (s. f.), «Generate Audio Overview in NotebookLM»; Google (s. f.), «Información sobre Gemini Notebook».',
                 notas('Hack para usar mañana: en el cuaderno, la opción de resumen en audio genera una conversación entre dos voces sobre las fuentes (Google lo habilitó en español). Tarda unos minutos y se puede descargar.',
                       'Muéstralo con un cuaderno preparado antes de la clase (dos guías públicas sobre un tema del curso) y pon 30 segundos de audio. Es el asistente sobre fuentes propias del tema 1: responde con tus documentos.',
                       'Si no aparece con el nombre nuevo, que busquen NotebookLM. Revisa los límites del plan gratuito antes de prometer cuántos resúmenes al día.'))
