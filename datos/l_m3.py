# -*- coding: utf-8 -*-
"""Módulo 3 · Investigación y análisis de información: temas 1 a 4 (50 min). Contenido del aula (contenido/M3/*.md)."""
from comunes import B, ico, notas, fuente, seccion, pregunta, tu_entrega

T1, T2, T3, T4 = B['m3t1'], B['m3t2'], B['m3t3'], B['m3t4']


def contra(k, et, frase, chip, chip_cls, explica, seg=20):
    return f'''<article class="card contra-reloj anim" style="--d:{k}" data-segundos="{seg}">
      <p class="mini-et">{et}</p>
      <p class="frase">{frase}</p>
      <div class="respuesta" hidden><p class="veredicto-chip {chip_cls}">{chip}</p><p class="explica">{explica}</p></div>
    </article>'''


# ------------------------------------------------------------------ Tema 1 · Herramientas de IA para investigar
def tema1():
    return [
        seccion(T1, '09', 'Módulo 3 · Tema 1 · Aprendizaje esperado 9', 'Herramientas de IA para investigar',
                'Que te muestre de dónde lo sacó', 'tema-herramientas.jpg',
                notas('Primer tema del módulo 3. Andrés quiere saber cómo evitan otras bodegas quedarse sin cajas; Rosa, cómo confirman sus horas otros centros médicos. Para investigar con IA hay que usar herramientas que muestren sus fuentes.')),
        pregunta(T1, '¿Dónde buscas primero?', '¿Dónde buscas primero cuando necesitas averiguar algo?',
                 notas('Recoge respuestas: Google, un colega, ChatGPT, el manual. Pregunta cuántos le han preguntado algo a la IA sin saber de dónde salió la respuesta.')),
        f'''<section class="slide" data-titulo="Tres tipos de herramientas" data-parte="{T1}">
  <header class="cab"><p class="kicker">Módulo 3 · Tema 1 · Herramientas que muestran sus fuentes</p><h1>Tres tipos de herramientas para investigar</h1></header>
  <div class="grid-3 crece">
    <article class="card tarjeta-ico anim" style="--d:1"><span class="pipe-ico">{ico('search')}</span><h3>Buscador con citas</h3><p>Busca en internet en el momento y numera las páginas de donde sacó cada idea.</p><p class="ej-herr">Ej.: Perplexity</p></article>
    <article class="card tarjeta-ico anim" style="--d:2"><span class="pipe-ico">{ico('notebook-pen')}</span><h3>Asistente sobre tus fuentes</h3><p>Responde solo con los documentos que tú subes y cita dónde lo leyó.</p><p class="ej-herr">Ej.: Gemini Notebook, antes NotebookLM</p></article>
    <article class="card tarjeta-ico anim" style="--d:3"><span class="pipe-ico">{ico('message-circle')}</span><h3>Asistente general con búsqueda</h3><p>Conversa como siempre, a veces busca en la web y muestra las fuentes que usó.</p><p class="ej-herr">Ej.: Gemini, ChatGPT</p></article>
  </div>
  <div class="banda anim" style="--d:4"><span class="ico-b">🔗</span><p><b>Una cita es una pista, no una prueba:</b> ábrela y comprueba que dice eso.</p></div>
  {fuente('Fuentes: Perplexity (s. f.), «How does Perplexity work?»; Google (s. f.), «Información sobre Gemini Notebook»; Google (s. f.), «Ver fuentes relacionadas de las aplicaciones de Gemini».')}
  {notas('Un asistente sin búsqueda responde con lo que aprendió en su entrenamiento: tiene fecha de corte y no dice de dónde viene. Lo que decide cuál usar es en qué punto de la investigación estás: sin documentos, parte con el buscador con citas; con guías ya reunidas, súbelas a un asistente sobre tus fuentes.',
         'NIST advierte que la IA generativa puede inventar citas que parecen respaldar la respuesta. Gemini Notebook es la herramienta de Google que antes se llamaba NotebookLM: si no la encuentran con el nombre nuevo, que la busquen con el anterior.')}
</section>''',
        f'''<section class="slide" data-titulo="¿Qué le sirve a Rosa?" data-parte="{T1}">
  <header class="cab"><p class="kicker">Interactivo · Vota en el chat: A, B o C</p><h1>¿Qué le sirve más a Rosa?</h1><p class="lead">Tiene el reglamento del centro médico en PDF y quiere saber qué dice sobre confirmar horas.</p></header>
  <article class="card contra-reloj votacion crece anim" style="--d:1" data-segundos="20">
    <div class="opciones">
      <button type="button" class="opcion"><span class="op-l">A</span><span class="op-t">Un buscador con citas</span></button>
      <button type="button" class="opcion" data-correcta><span class="op-l">B</span><span class="op-t">Un asistente sobre fuentes propias</span></button>
      <button type="button" class="opcion"><span class="op-l">C</span><span class="op-t">Un asistente general, sin búsqueda</span></button>
    </div>
    <div class="respuesta" hidden><p class="veredicto-chip chip-si">La B</p><p class="explica">Responde a partir de ese archivo y cita la parte de donde salió. Antes de subirlo: que no traiga datos personales ni confidenciales, y que su centro lo permita.</p></div>
  </article>
  {fuente('Fuente: Google (s. f.), «Información sobre Gemini Notebook».')}
  {notas('Rosa es secretaria de un centro médico (ficticia). Lee las opciones, inicia el reloj (clic o T) y marca la que eligió la mayoría.',
         'Ojo con la condición: a un asistente sobre fuentes propias no se suben documentos de la empresa con datos personales o confidenciales. Un reglamento sin datos de pacientes puede servir si el centro lo permite; una ficha clínica, nunca.')}
</section>''',
        f'''<section class="slide" data-titulo="Del tema a la pregunta específica" data-parte="{T1}">
  <header class="cab"><p class="kicker">Módulo 3 · Tema 1 · Antes de buscar</p><h1>Del tema a la pregunta específica</h1></header>
  <div class="crece centro">
  <table class="tabla amplia anim" style="--d:1">
    <thead><tr><th>Antes: un tema general</th><th>Después: una pregunta específica</th></tr></thead>
    <tbody>
      <tr><td>¿Cómo mejorar una bodega?</td><td>¿Qué prácticas usan <b>las bodegas pequeñas</b> para evitar quedarse sin <b>insumos de embalaje</b>?</td></tr>
      <tr><td>¿Cómo ordenar los documentos?</td><td>¿Qué recomiendan las guías de archivo para nombrar y guardar <b>facturas y contratos digitales</b> en <b>una oficina pequeña</b>?</td></tr>
      <tr><td>¿Qué hacer con los pacientes que faltan?</td><td>¿Qué formas de <b>recordatorio</b> usan <b>los centros médicos pequeños</b> para que los pacientes confirmen su hora?</td></tr>
    </tbody>
  </table>
  <div class="chat anim" style="--d:2">{ico('message-circle')}<span>Escribe en el chat un tema de tu trabajo: lo acotamos entre todos.</span></div>
  </div>
  {fuente('Fuente: Bibliotecas Duoc UC (2023), «¿Cómo formular una necesidad de información?».')}
  {notas('Una pregunta específica nombra quién, qué y, cuando importa, dónde y cuándo. Al leerla sabes qué tipo de respuesta esperas y dónde buscarla. Un buen tema da para dos o tres preguntas; la entrega pide dos.',
         'Toma uno o dos temas del chat y acótalos en voz alta: agrega un criterio (lugar, período, tipo de organización) y los conceptos clave.')}
</section>''',
        f'''<section class="slide" data-titulo="Registra la fuente, no la herramienta" data-parte="{T1}">
  <header class="cab"><p class="kicker">Módulo 3 · Tema 1 · Tu registro de fuentes</p><h1>Registra la fuente, no la herramienta</h1></header>
  <div class="grid-2 sino crece">
    <article class="card si anim" style="--d:1">
      <div class="sino-cab"><span class="ico">{ico('check')}</span><h2>Así sí</h2></div>
      <ul class="lista">
        <li><b>Título</b> de la página o del documento</li>
        <li><b>Quién la publica</b></li>
        <li><b>Fecha</b> de la fuente</li>
        <li><b>Enlace</b> que abre</li>
        <li>Con qué <b>herramienta</b> la hallaste</li>
      </ul>
    </article>
    <article class="card no anim" style="--d:2">
      <div class="sino-cab"><span class="ico fra">{ico('x')}</span><h2>Así no</h2></div>
      <ul class="lista">
        <li>«Fuente: Perplexity»</li>
        <li>«Lo dijo Gemini»</li>
        <li>«Un sitio sobre bodegas»</li>
      </ul>
    </article>
  </div>
  <div class="banda anim" style="--d:3"><span class="ico-b">💡</span><p>Perplexity o Gemini son la herramienta. <b>La fuente es la página a la que lleva la cita.</b></p></div>
  {fuente('Fuentes: Perplexity (s. f.), «How does Perplexity work?»; Bibliotecas UC (2026b), «IA: citar y referenciar».')}
  {notas('Investigar sin registrar es perder trabajo: dentro de una semana no sabrás de dónde salió cada dato. Es la tabla de la entrega: cuatro fuentes, con título, quién la publica, fecha, enlace y la herramienta con que la hallaste.')}
</section>''',
        tu_entrega(T1, 3, 1, 'Una pregunta real de tu cargo',
                   'Una pregunta real de tu cargo, convertida en dos preguntas específicas sobre un problema de tu sector, y una tabla con 4 fuentes halladas con 2 herramientas de IA, con su cita. Súbelo en PDF o Word, en una página. Antes de subirlo, cambia nombres, RUT, montos y documentos de tu trabajo por datos inventados.',
                   [('45 %', 'Dos preguntas específicas de tu sector.'),
                    ('45 %', 'Dos herramientas y cuatro fuentes con su cita.'),
                    ('10 %', 'Sin datos reales.')],
                   notas('Texto del aula, tal cual: módulo 3, tema 1, práctica evaluada «Una pregunta real de tu cargo».',
                         'Dos herramientas distintas que muestren sus fuentes, como Perplexity y Gemini Notebook. Solo fuentes públicas, y abrir cada una antes de anotarla.')),
    ]


# ------------------------------------------------------------------ Tema 2 · Recopilar, validar y sintetizar
def tema2():
    return [
        seccion(T2, '10', 'Módulo 3 · Tema 2 · Aprendizaje esperado 10', 'Recopilar, validar y sintetizar',
                'Varias fuentes, una conclusión con respaldo', 'tema-contrastar.jpg',
                notas('En el módulo 1 validamos un dato. Ahora se evalúan varias fuentes, se contrastan entre sí, se descarta lo que no tiene respaldo y se sintetiza lo verificado.')),
        pregunta(T2, '¿Ya está comprobado?', 'Si tres páginas dicen lo mismo, ¿el dato ya está comprobado?',
                 notas('Que respondan sí o no en el chat. La respuesta: depende de si las tres llegaron al dato por su cuenta o se copiaron entre ellas. Lo vemos en dos láminas más.')),
        f'''<section class="slide" data-titulo="Tres preguntas a cada fuente" data-parte="{T2}">
  <header class="cab"><p class="kicker">Módulo 3 · Tema 2 · Criterios de confiabilidad</p><h1>Tres preguntas a cada fuente</h1></header>
  <div class="grid-3 crece">
    <article class="card tarjeta-ico anim" style="--d:1"><span class="pipe-ico">{ico('user-check')}</span><h3>Autoría</h3><p>¿Quién responde por la información? ¿Es una institución o una persona identificable?</p></article>
    <article class="card tarjeta-ico anim" style="--d:2"><span class="pipe-ico">{ico('calendar')}</span><h3>Fecha</h3><p>¿Cuándo se publicó o revisó? ¿Sigue vigente para tu pregunta?</p></article>
    <article class="card tarjeta-ico clave anim" style="--d:3"><span class="pipe-ico">{ico('link')}</span><h3>Respaldo</h3><p>¿De dónde sale el dato? ¿Se puede comprobar en otra fuente?</p></article>
  </div>
  <div class="banda anim" style="--d:4"><span class="ico-b">🧭</span><p>El test CRAAP suma dos más: <b>relevancia</b> (¿responde a mi pregunta?) y <b>propósito</b> (¿informa o vende?).</p></div>
  {fuente('Fuente: Meriam Library (2010), «Evaluating information: Applying the CRAAP test».')}
  {notas('CRAAP es una lista de la biblioteca de la Universidad Estatal de California en Chico, con cinco criterios. En el curso se revisan siempre tres: autoría, fecha y respaldo. El peso de cada uno depende del caso: para un monto o una norma, la fecha pesa mucho; para una definición, menos.',
         'Es la tabla de la entrega: tres fuentes, cada una con su juicio de autoría, fecha y respaldo, y su confiabilidad alta, media o baja.')}
</section>''',
        f'''<section class="slide" data-titulo="¿Alta, media o baja?" data-parte="{T2}">
  <header class="cab"><p class="kicker">Interactivo · Vota en el chat: alta, media o baja</p><h1>¿Qué tan confiable es esta fuente?</h1></header>
  <div class="grid-3 crece">
    {contra(1, 'Fuente 1', '«Una guía de un ministerio, revisada en 2025, que enlaza los documentos de donde saca cada dato.»', 'Alta', 'chip-si', 'Autoría clara, vigente y con un respaldo que se puede abrir.')}
    {contra(2, 'Fuente 2', '«El blog de una empresa que vende software de inventario, de 2019 y sin fuentes.»', 'Baja', 'chip-no', 'Busca vender, puede estar desactualizado y no dice de dónde salen sus datos.')}
    {contra(3, 'Fuente 3', '«Una nota de prensa de 2026 que menciona un estudio, sin enlace.»', 'Media', 'chip-medio', 'Sirve como pista: busca el estudio original antes de usar el dato.')}
  </div>
  {fuente('Fuentes descritas para la clase (ficticias). Criterios: Meriam Library (2010); Caulfield (2019).')}
  {notas('Lee cada fuente y haz clic en su reloj: 20 segundos para votar en el chat. Al terminar, la respuesta aparece sola.',
         'Para la tercera, el paso clave es el de SIFT: rastrear la afirmación hasta su origen. Si encuentras el estudio, citas el estudio, no la nota.')}
</section>''',
        f'''<section class="slide" data-titulo="Coincidir no basta" data-parte="{T2}">
  <header class="cab"><p class="kicker">Módulo 3 · Tema 2 · Fuentes independientes</p><h1>Coincidir no basta</h1></header>
  <div class="grid-2 sino crece">
    <article class="card no anim" style="--d:1">
      <div class="sino-cab"><span class="ico fra">{ico('copy')}</span><h2>Tres sitios, una sola fuente</h2></div>
      <div class="origen"><p class="og-fila"><span>Sitio A</span><span>Sitio B</span><span>Sitio C</span></p><p class="og-flecha" aria-hidden="true">↓ ↓ ↓</p><p class="og-fila"><span class="og-uno">El mismo informe</span></p></div>
      <p class="og-concl">Lo dicen tres veces, pero depende de uno.</p>
    </article>
    <article class="card si anim" style="--d:2">
      <div class="sino-cab"><span class="ico">{ico('git-branch')}</span><h2>Fuentes independientes</h2></div>
      <div class="origen"><p class="og-fila"><span>Una guía</span><span>Un estudio</span></p><p class="og-flecha" aria-hidden="true">↓ &nbsp; ↓</p><p class="og-fila"><span class="og-uno">Llegaron al dato por su cuenta</span></p></div>
      <p class="og-concl">Esto sí lo corrobora.</p>
    </article>
  </div>
  <div class="banda anim" style="--d:3"><span class="ico-b">🤖</span><p>El resumen de la IA <b>no es una cuarta fuente</b>: lo que cuenta son las páginas que resume.</p></div>
  {fuente('Fuentes: Okuda Benavides y Gómez-Restrepo (2005); Caulfield (2019).')}
  {notas('Triangular es combinar fuentes, métodos o personas para compensar debilidades; no exige usar exactamente tres fuentes. Si dos notas de prensa citan el mismo informe, tienes una fuente contada dos veces: lo que corrobora es llegar al informe y encontrar otra fuente que llegó a lo mismo por otro camino.',
         'Cuando las fuentes se contradicen no es un fracaso: se analiza por qué difieren y se decide a cuál dar más crédito, explicando por qué.')}
</section>''',
        f'''<section class="slide" data-titulo="Resumir no es sintetizar" data-parte="{T2}">
  <header class="cab"><p class="kicker">Módulo 3 · Tema 2 · Lo que escribes al final</p><h1>Resumir no es sintetizar</h1></header>
  <div class="grid-2 sino crece">
    <article class="card no anim" style="--d:1">
      <div class="sino-cab"><span class="ico fra">{ico('list-ordered')}</span><h2>Resumen: fuente por fuente</h2></div>
      <p class="cita-ej">«La guía del instituto dice que hay que tener una reserva. El video dice que él la calcula con el consumo semanal. La nota de prensa dice que una empresa grande usa alertas automáticas.»</p>
    </article>
    <article class="card si anim" style="--d:2">
      <div class="sino-cab"><span class="ico">{ico('layers')}</span><h2>Síntesis: por ideas</h2></div>
      <p class="cita-ej">«Las fuentes coinciden en que una bodega debe definir una reserva mínima (instituto, 2024; video, 2023; prensa, 2025). Dos proponen calcularla con el consumo semanal. Las alertas automáticas aparecen solo en empresas grandes.»</p>
    </article>
  </div>
  <div class="banda anim" style="--d:3"><span class="ico-b">✍️</span><p>La síntesis dice algo que ninguna fuente decía sola: <b>hasta dónde aplica cada hallazgo</b>. Esa conclusión es tuya.</p></div>
  {fuente('Fuente: LibreTexts Español (2022), «Sintetizar fuentes».')}
  {notas('Ejemplo del curso con las fuentes de Andrés (ficticias). Pedirle a la IA que «resuma las fuentes» y llamarlo síntesis deja el análisis sin hacer.',
         'La entrega pide una síntesis de 5 a 8 líneas, organizada por ideas, que diga en qué coinciden o difieren las fuentes, con la fuente de cada afirmación entre paréntesis.')}
</section>''',
        tu_entrega(T2, 3, 2, 'Contrasta lo que levantaste en tu trabajo',
                   'Una tabla con 3 fuentes evaluadas por autoría, fecha y respaldo, y una síntesis de 5 a 8 líneas solo con lo que quedó respaldado. Súbelo en PDF o Word, en una página. Antes de subirlo, cambia nombres, RUT, montos y documentos de tu trabajo por datos inventados.',
                   [('45 %', 'Autoría, fecha y respaldo de cada fuente.'),
                    ('45 %', 'Una síntesis por ideas, cada afirmación con su fuente.'),
                    ('10 %', 'Sin datos reales.')],
                   notas('Texto del aula, tal cual: módulo 3, tema 2, práctica evaluada «Contrasta lo que levantaste en tu trabajo».',
                         'Pueden usar las fuentes de la entrega anterior si tratan una misma pregunta. Lo que no tiene respaldo queda fuera de la síntesis.')),
    ]


# ------------------------------------------------------------------ Tema 3 · Organizar y presentar información
def tema3():
    return [
        seccion(T3, '11', 'Módulo 3 · Tema 3 · Aprendizaje esperado 11', 'Organizar y presentar información',
                'Lo esencial primero, con sus fuentes', 'tema-informe.jpg',
                notas('Un informe breve presenta hallazgos y recomendaciones a alguien que tiene que decidir. Trata un solo tema y no pasa de unas dos páginas.')),
        pregunta(T3, '¿Qué lee primero tu jefatura?', 'Tu jefatura tiene dos minutos: ¿qué debería leer primero?',
                 notas('Recoge respuestas. La buena: lo esencial, lo que encontraste y lo que recomiendas. No el detalle de cómo buscaste.')),
        f'''<section class="slide" data-titulo="La estructura del informe breve" data-parte="{T3}">
  <header class="cab"><p class="kicker">Módulo 3 · Tema 3 · En este orden</p><h1>La estructura del informe breve</h1></header>
  <div class="crece centro">
  <div class="pipeline anim" style="--d:1">
    <div class="pipe-paso final"><span class="pipe-ico">{ico('target')}</span><p class="pipe-t">1 · Mensajes clave</p><p class="pipe-d">Una frase completa por hallazgo: el resultado, no el tema</p></div>
    <div class="flecha" aria-hidden="true"><i></i></div>
    <div class="pipe-paso"><span class="pipe-ico">{ico('search')}</span><p class="pipe-t">2 · Hallazgos</p><p class="pipe-d">Lo que encontraste, cada uno con su cita</p></div>
    <div class="flecha" style="--d:1" aria-hidden="true"><i></i></div>
    <div class="pipe-paso"><span class="pipe-ico">{ico('list-checks')}</span><p class="pipe-t">3 · Recomendaciones</p><p class="pipe-d">Qué hacer, quién y cuándo</p></div>
    <div class="flecha" style="--d:2" aria-hidden="true"><i></i></div>
    <div class="pipe-paso"><span class="pipe-ico">{ico('book-open')}</span><p class="pipe-t">4 · Referencias</p><p class="pipe-d">En APA 7, todas las que citaste</p></div>
  </div>
  <div class="banda anim" style="--d:2"><span class="ico-b">⏳</span><p>Los mensajes clave <b>van al inicio, pero se escriben al final</b>, cuando ya sabes qué encontraste.</p></div>
  </div>
  {fuente('Fuentes: International Development Research Centre (s. f.), «How to write a policy brief»; Bibliotecas UC (2026a), «Guía de normas APA 7».')}
  {notas('La guía del IDRC agrega una introducción y una parte sobre lo que se investigó; la entrega pide estas cuatro, en este orden.',
         'El IDRC también recomienda títulos que informen: en vez de «Hallazgos», «Tres prácticas para no quedarse sin cajas».')}
</section>''',
        f'''<section class="slide" data-titulo="Del tema al mensaje" data-parte="{T3}">
  <header class="cab"><p class="kicker">Módulo 3 · Tema 3 · Antes y después</p><h1>Del tema al mensaje, del hallazgo a la acción</h1></header>
  <div class="crece centro">
  <table class="tabla amplia anim" style="--d:1">
    <thead><tr><th>Antes</th><th>Después</th></tr></thead>
    <tbody>
      <tr><td>«Reserva de cajas»</td><td>«Las tres fuentes revisadas coinciden en que una bodega debe definir una reserva mínima de cajas»</td></tr>
      <tr><td>«Hay que mejorar la gestión de stock»</td><td>«Definir una reserva mínima de 30 cajas medianas, calculada con el consumo de las últimas cuatro semanas, y revisarla cada lunes»</td></tr>
      <tr><td>«Comprar un sistema automático»</td><td>«No por ahora: las fuentes solo lo muestran en empresas grandes»</td></tr>
    </tbody>
  </table>
  <div class="banda anim" style="--d:2"><span class="ico-b">👉</span><p><b>Prueba del dedo:</b> para cada recomendación, señala el hallazgo de donde sale. Si no lo encuentras, sobra.</p></div>
  </div>
  {fuente('Fuente: International Development Research Centre (s. f.), «How to write a policy brief».')}
  {notas('Ejemplos del informe de Andrés en el curso (ficticio). Un mensaje clave dice qué se encontró; una recomendación es concreta (qué, quién y cuándo), creíble (sale de un hallazgo) y viable (se puede hacer con lo que hay).',
         'Una recomendación sin hallazgo detrás es una opinión: si quieren incluirla, que la presenten como una idea para investigar.')}
</section>''',
        f'''<section class="slide" data-titulo="Citar en APA 7" data-parte="{T3}">
  <header class="cab"><p class="kicker">Módulo 3 · Tema 3 · Tus referencias</p><h1>Citar en APA 7: una página, una ley y un chat</h1></header>
  <div class="grid-3 apa crece">
    <article class="card anim" style="--d:1"><p class="mini-et">Página web</p><p class="apa-ref">Bibliotecas Duoc UC. (2023). <i>¿Cómo formular una necesidad de información?</i> https://bibliotecas.duoc.cl/…</p><p class="apa-cita">En el texto: (Bibliotecas Duoc UC, 2023)</p></article>
    <article class="card anim" style="--d:2"><p class="mini-et">Ley chilena</p><p class="apa-ref">Ley No. 19628, Sobre protección de la vida privada, Agosto 18, 1999, Diario Oficial [D.O.] (Chile).</p><p class="apa-cita">En el texto: (Chile, 1999)</p></article>
    <article class="card anim" style="--d:3"><p class="mini-et">Texto generado por IA</p><p class="apa-ref">Google. (2026, 24 de octubre). <i>Título de tu chat</i> [Chat de IA generativa]. Gemini [modelo y versión]. URL de la conversación.</p><p class="apa-cita">En el texto: (Google, 2026)</p></article>
  </div>
  <div class="banda anim" style="--d:4"><span class="ico-b">📌</span><p>Un dato que hallaste con IA se cita <b>con su fuente original</b>. La IA se cita cuando usas <b>el texto que generó</b>.</p></div>
  {fuente('Fuentes: Bibliotecas UC (2026a), «Guía de normas APA 7»; Bibliotecas UC (2026b), «IA: citar y referenciar».')}
  {notas('Página web: autor o institución, fecha (o s. f.), título en cursiva, sitio y URL; si el contenido cambia seguido, la fecha en que la consultaste. Ley chilena: número, nombre, fecha de promulgación (mes, día y año) y Diario Oficial. Chat de IA: empresa, fecha, título, [Chat de IA generativa], modelo y versión, y la URL compartida.',
         'Formatos de la guía de Bibliotecas UC, tal como los enseña el aula.')}
</section>''',
        tu_entrega(T3, 3, 3, 'Un informe breve para tu jefatura',
                   'Un informe de 1 a 2 páginas con hallazgos, mensajes clave, recomendaciones y referencias. Súbelo en PDF o Word. Antes de subirlo, cambia nombres, RUT, montos y documentos de tu trabajo por datos inventados.',
                   [('45 %', 'Las cuatro partes en orden, un mensaje por hallazgo.'),
                    ('45 %', 'Todo citado en APA 7 y dos recomendaciones con qué, quién y cuándo.'),
                    ('10 %', 'Sin datos reales.')],
                   notas('Texto del aula, tal cual: módulo 3, tema 3, práctica evaluada «Un informe breve para tu jefatura».',
                         'Pueden partir de su síntesis de la entrega anterior. Si usaron un texto generado por IA, también se cita, como chat de IA generativa.')),
    ]


# ------------------------------------------------------------------ Tema 4 · Análisis crítico y privacidad
def tema4():
    return [
        seccion(T4, '12', 'Módulo 3 · Tema 4 · Aprendizaje esperado 12', 'Análisis crítico y privacidad',
                'Lo que la IA te dice y lo que tú le das', 'tema-privacidad.jpg',
                notas('Dos caras: evaluar críticamente lo que responde la IA, y cuidar lo que le entregas. Rosa trabaja con datos de salud de pacientes: el caso más delicado.')),
        pregunta(T4, '¿Qué nunca pegarías?', '¿Qué nunca pegarías en un chat de IA?',
                 notas('Recoge respuestas: RUT, fichas, sueldos, claves, la base de clientes. Las vas a ordenar en tres niveles en unas láminas más.')),
        f'''<section class="slide" data-titulo="Evalúa la respuesta: tres preguntas" data-parte="{T4}">
  <header class="cab"><p class="kicker">Módulo 3 · Tema 4 · Análisis crítico</p><h1>Evalúa la respuesta con tres preguntas</h1></header>
  <div class="etapas crece">
    <article class="card etapa anim" style="--d:1"><p class="etapa-n">1</p><h3>¿Qué sesgos puede tener?</h3><p class="mono">¿A quién representa bien y a quién deja fuera?</p></article>
    <div class="etapa-flecha no-pptx" aria-hidden="true"></div>
    <article class="card etapa anim" style="--d:2"><p class="etapa-n">2</p><h3>¿Puedo rastrearla?</h3><p class="mono">¿Sé de dónde salió cada afirmación?</p></article>
    <div class="etapa-flecha no-pptx" aria-hidden="true"></div>
    <article class="card etapa clave anim" style="--d:3"><p class="etapa-n">3</p><h3>¿Qué límites tiene?</h3><p class="mono">¿Qué no puede hacer bien, aunque lo intente?</p><p class="etapa-nota">👉 Lo que no puedes rastrear, no lo presentes como hecho.</p></article>
  </div>
  {fuente('Fuente: National Institute of Standards and Technology (2024).')}
  {notas('Validar revisa si un dato es correcto; evaluar críticamente revisa qué tan confiable es el camino por el que llegó. NIST pone estos tres frentes entre los riesgos de la IA generativa: el sesgo, la confabulación (lo que llamamos alucinación) y los problemas de integridad de la información.',
         'Camila aplicó las tres preguntas a su informe: casi todas las fuentes sobre archivo digital eran de otros países y un párrafo no tenía cita. Ajustó sus mensajes clave para decir que la evidencia chilena era escasa y sacó el párrafo sin respaldo.',
         'La entrega pide evaluar una respuesta de IA: un dato que comprobaste en una fuente confiable y un error, sesgo o riesgo que encontraste.')}
</section>''',
        f'''<section class="slide" data-titulo="Personal, sensible o confidencial" data-parte="{T4}">
  <header class="cab"><p class="kicker">Módulo 3 · Tema 4 · Lo que tú le entregas a la IA</p><h1>Dato personal, dato sensible, información confidencial</h1></header>
  <div class="grid-3 crece">
    <article class="card tarjeta-ico anim" style="--d:1"><span class="pipe-ico">{ico('id-card')}</span><h3>Dato personal</h3><p>Identifica o permite identificar a una persona, directa o indirectamente.</p><p class="ej-herr">Nombre, RUT, teléfono, correo</p></article>
    <article class="card tarjeta-ico clave anim" style="--d:2"><span class="pipe-ico">{ico('heart')}</span><h3>Dato sensible</h3><p>Un dato personal que exige más cuidado.</p><p class="ej-herr">La salud de un paciente</p></article>
    <article class="card tarjeta-ico anim" style="--d:3"><span class="pipe-ico">{ico('building-2')}</span><h3>Confidencial</h3><p>Información de la organización que solo algunas personas pueden ver.</p><p class="ej-herr">Clientes, precios, ventas, sueldos</p></article>
  </div>
  {fuente('Fuentes: Ley 19.628 (1999); Instituto Nacional de Ciberseguridad (2018).')}
  {notas('Clasificar antes de ingresar: por acceso (público, interno, confidencial) y por tipo de dato (personal, sensible). Lo confidencial y lo sensible no entran a una herramienta que la empresa no autorizó.',
         'Lo vamos a practicar ahora con las tarjetas de Camila, Andrés y Rosa.')}
</section>''',
        '<!--EXP:privacidad-->',
        f'''<section class="slide" data-titulo="Las reglas en Chile, hoy" data-parte="{T4}">
  <header class="cab"><p class="kicker">Módulo 3 · Tema 4 · La ley y tu empresa</p><h1>Las reglas en Chile, hoy</h1></header>
  <div class="grid-3 crece">
    <article class="card tarjeta-ico anim" style="--d:1"><span class="pipe-ico">{ico('scale')}</span><h3>Ley 19.628, vigente</h3><p>Tratar datos personales requiere una ley que lo autorice o el consentimiento de su titular. Y obliga a guardar secreto.</p></article>
    <article class="card tarjeta-ico clave anim" style="--d:2"><span class="pipe-ico">{ico('calendar')}</span><h3>Ley 21.719, desde el 15-10-2027</h3><p>Moderniza la 19.628 y crea la Agencia de Protección de Datos Personales. La Ley 21.855 postergó su inicio, que era el 1-12-2026.</p></article>
    <article class="card tarjeta-ico anim" style="--d:3"><span class="pipe-ico">{ico('building-2')}</span><h3>Tu empresa</h3><p>Si tiene reglas propias sobre herramientas de IA, esas mandan.</p></article>
  </div>
  <div class="banda anim" style="--d:4"><span class="ico-b">🔒</span><p>Lo confidencial y lo sensible <b>no entran a una herramienta que tu empresa no autorizó</b>.</p></div>
  {fuente('Fuentes: Ley 19.628 (1999), arts. 4 y 7; Ley 21.719 (2024); Ley 21.855 (2026); Diario Constitucional (2026).')}
  {notas('Ley 19.628, art. 4: el tratamiento de datos personales requiere que una ley lo autorice o que el titular dé su consentimiento expreso, informado y por escrito. Art. 7: quienes trabajan con datos personales deben guardar secreto, incluso después de dejar esa función.',
         '<b>Dato al día (1-12-2026):</b> la Ley 21.855, promulgada el 19-11-2026 y publicada en el Diario Oficial el 23-11-2026, posterga al 15-10-2027 la entrada en vigencia de la Ley 21.719 y amplía el consejo de la futura Agencia. El contenido del aula todavía dice que la 21.719 rige desde el 1-12-2026: está desactualizado.',
         'Ejemplo del curso: Camila quería pegar en Gemini la planilla de clientes con deuda para ordenarla. Se detuvo, armó una copia con clientes inventados y las mismas columnas, y con eso pidió la fórmula y la plantilla de correo.')}
</section>''',
        tu_entrega(T4, 3, 4, 'El mapa de la información de tu cargo',
                   'Una tabla con 5 tipos de información de tu cargo, su sensibilidad y si puede entrar a una herramienta de IA, una respuesta de IA evaluada y una práctica de uso seguro. Súbelo en PDF o Word, en una página. Antes de subirlo, cambia nombres, RUT, montos y documentos de tu trabajo por datos inventados.',
                   [('45 %', 'Cinco tipos clasificados y una respuesta de IA evaluada.'),
                    ('45 %', 'Qué entra y por qué, y una práctica segura concreta.'),
                    ('10 %', 'Sin datos reales.')],
                   notas('Texto del aula, tal cual: módulo 3, tema 4, práctica evaluada «El mapa de la información de tu cargo».',
                         'Tipos de información con nombre concreto («planilla de despachos»), sin copiar su contenido. La práctica segura tiene que ser concreta: reemplazar nombres por roles, pedir solo una plantilla o apagar el uso de los chats para entrenar; «tener cuidado» no basta.')),
    ]


def laminas():
    return tema1() + tema2() + tema3() + tema4()
