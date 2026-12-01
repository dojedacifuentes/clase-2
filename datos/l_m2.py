# -*- coding: utf-8 -*-
"""Módulo 2 · Comunicación y redacción profesional: temas 1 a 4 (50 min). Contenido del aula (contenido/M2/*.md)."""
from comunes import B, ico, notas, fuente, seccion, pregunta, tu_entrega

T1, T2, T3, T4 = B['m2t1'], B['m2t2'], B['m2t3'], B['m2t4']


def giro(k, icono, frente, chip, chip_cls, titulo, detalle):
    return f'''<button type="button" class="giro anim" style="--d:{k}"><span class="giro-int">
      <span class="cara frente"><span class="giro-ico">{icono}</span><span class="giro-t">{frente}</span><span class="giro-pista">{ico('repeat')}Clic para girar</span></span>
      <span class="cara dorso"><span class="gs-chip {chip_cls}">{chip}</span><span class="giro-t">{titulo}</span><span class="giro-d">{detalle}</span></span>
    </span></button>'''


# ------------------------------------------------------------------ Tema 1 · Redacción y comunicación con IA
def tema1():
    return [
        seccion(T1, '05', 'Módulo 2 · Tema 1 · Aprendizaje esperado 5', 'Redacción y comunicación con IA',
                'Correos, minutas e informes con el tono justo', 'tema-redaccion.jpg',
                notas('Primer tema del módulo 2. Camila, Andrés y Rosa escriben todos los días: correos a proveedores, minutas de reuniones e informes para su jefatura.',
                      'La idea del tema: la IA hace el borrador; tú decides para quién es y lo revisas antes de enviarlo.')),
        pregunta(T1, '¿Le escribes igual a todos?', '¿Le escribes igual a tu jefatura que a un proveedor?',
                 notas('Antes de explicar: que respondan en el chat qué cambia. Recoge palabras como «más formal», «más corto», «de usted». Son justo las tres decisiones de la lámina siguiente.')),
        f'''<section class="slide" data-titulo="Tres decisiones antes de escribir" data-parte="{T1}">
  <header class="cab"><p class="kicker">Módulo 2 · Tema 1 · Antes de pedir el texto</p><h1>Tres decisiones antes de escribir</h1></header>
  <div class="grid-3 crece">
    <article class="card tarjeta-ico anim" style="--d:1"><span class="pipe-ico">{ico('users')}</span><h3>Audiencia</h3><p>Quién lo va a leer: tu jefatura, tu equipo, un proveedor, un cliente.</p></article>
    <article class="card tarjeta-ico anim" style="--d:2"><span class="pipe-ico">{ico('briefcase')}</span><h3>Registro</h3><p>Cuánta formalidad: de usted o de tú.</p></article>
    <article class="card tarjeta-ico clave anim" style="--d:3"><span class="pipe-ico">{ico('smile')}</span><h3>Tono</h3><p>La actitud: cordial, firme, neutro o de disculpa.</p></article>
  </div>
  <div class="generos anim" style="--d:4"><p><b>Correo</b> resuelve algo puntual</p><p><b>Minuta</b> registra acuerdos, con responsable y fecha</p><p><b>Informe ejecutivo</b> dice qué saber, por qué importa y qué hacer</p></div>
  <div class="banda anim" style="--d:5"><span class="ico-b">🎛️</span><p>Si no lo dices en el pedido, <b>la IA elige por ti</b> y el texto sale genérico.</p></div>
  {fuente('Fuentes: Purdue University (s. f.), «Audience»; Rodríguez-Rodríguez y García-Sánchez (s. f.).')}
  {notas('Un reclamo a un proveedor que se atrasó puede ser formal y firme sin dejar de ser cordial: el registro es el mismo y cambia el tono.',
         'Los tres géneros que más se repiten en una oficina: el correo, la minuta y el informe ejecutivo. Cada uno tiene sus partes.')}
</section>''',
        '<!--EXP:audiencias-->',
        f'''<section class="slide" data-titulo="Cómo pedirle un texto a la IA" data-parte="{T1}">
  <header class="cab"><p class="kicker">Módulo 2 · Tema 1 · El pedido completo</p><h1>Cómo pedirle un texto a la IA</h1></header>
  <div class="dos-col crece" style="--cols:minmax(0,1fr) minmax(0,1.15fr);--gap:24px;--alinea:center">
    <table class="tabla densa anim" style="--d:1">
      <tbody>
        <tr><td class="el"><span class="tag c-ceo">Rol</span></td><td>Asistente administrativa de una constructora</td></tr>
        <tr><td class="el"><span class="tag c-fr">Objetivo y género</span></td><td>Un correo para confirmar una reunión</td></tr>
        <tr><td class="el"><span class="tag c-bl">Audiencia, registro y tono</span></td><td>El ejecutivo de ventas; de usted; cordial</td></tr>
        <tr><td class="el"><span class="tag c-en">Datos</span></td><td>Día, hora, lugar, motivo y quién asiste</td></tr>
        <tr><td class="el"><span class="tag c-fu">Largo y formato</span></td><td>Máximo 80 palabras, con asunto</td></tr>
      </tbody>
    </table>
    <div class="caja-codigo anim" style="--d:2">
      <p class="cc-cab">El prompt de Camila</p>
      <p class="cc-cod">Actúa como asistente administrativa de una constructora. Redacta un correo para confirmar la reunión con el proveedor de áridos. Lo lee el ejecutivo de ventas, a quien no conozco en persona. Registro formal, de usted, tono cordial. Datos: reunión el martes 12 a las 10:00 en nuestra oficina, para revisar los plazos de entrega del próximo mes; asistirá la gerenta de administración. Máximo 80 palabras, con asunto. <span class="c">No agregues datos que no te di.</span></p>
    </div>
  </div>
  <div class="banda anim" style="--d:3"><span class="ico-b">🔁</span><p>Después, sigue conversando <b>de a un cambio</b>: «más breve», «más cordial», «quita la segunda oración».</p></div>
  {fuente('Fuente: Microsoft (2026), «Introducción a la escritura de indicaciones en Microsoft Copilot».')}
  {notas('Son las partes del prompt del módulo 1, aplicadas a un texto: el objetivo incluye el género, y el contexto incluye audiencia, registro y tono. Mientras más partes, menos hay que corregir.',
         'Fíjate en la última frase: le cierra la puerta a los datos inventados. Es la que faltaba en el borrador del gancho. Prompt de ejemplo del curso (datos ficticios).')}
</section>''',
        f'''<section class="slide" data-titulo="Antes de enviar, revisa" data-parte="{T1}">
  <header class="cab"><p class="kicker">Módulo 2 · Tema 1 · Tu firma, tu responsabilidad</p><h1>Antes de enviar, revisa</h1></header>
  <div class="grid-2 crece">
    <ul class="check anim" style="--d:1">
      <li>El objetivo se entiende en las primeras líneas.</li>
      <li>Nombres, fechas, montos y números coinciden con tus apuntes.</li>
      <li>No hay nada que la IA agregó sin que tú lo dijeras.</li>
      <li>El registro calza con la relación: de usted o de tú.</li>
    </ul>
    <ul class="check anim" style="--d:2">
      <li>El tono y el detalle son los que esa persona necesita.</li>
      <li>Oraciones breves, en voz activa; siglas explicadas.</li>
      <li>Asunto, saludo con dos puntos y despedida.</li>
      <li>Ortografía y puntuación revisadas.</li>
    </ul>
  </div>
  <div class="banda anim" style="--d:3"><span class="ico-b">⚠️</span><p><b>El error más grave es de hecho:</b> «pedido 481» cuando era el 418. Compara siempre con el original.</p></div>
  {fuente('Fuentes: Senado de Chile (2025); National Institute of Standards and Technology (2024).')}
  {notas('Es la lista de verificación del tema, basada en la guía de lenguaje claro del Senado. Úsala antes de enviar cualquier texto hecho con IA.',
         'Una coma mal puesta se perdona; una fecha o un monto equivocado generan un problema con un cliente o un proveedor. La IA puede meter esos errores con total seguridad.')}
</section>''',
        tu_entrega(T1, 2, 1, 'Un texto de tu semana, revisado antes de enviarlo',
                   'Un archivo PDF o Word, de 1 página, con tu texto en su versión final. Arriba escribe para quién es. Abajo agrega dos líneas: una sobre el tono y el registro que ajustaste y otra sobre lo que corregiste. No subas los borradores.',
                   [('45 %', 'Tono y registro ajustados a quien lee, y explicados.'),
                    ('45 %', 'Un texto claro y sin errores de datos ni de redacción.'),
                    ('10 %', 'Sin datos reales.')],
                   notas('Texto del aula, tal cual: módulo 2, tema 1, práctica evaluada «Un texto de tu semana, revisado antes de enviarlo».',
                         'Sirve un correo, una minuta o un informe que tengan que escribir esta semana, en una copia con datos inventados. En el pedido: objetivo, audiencia, registro, tono, datos, largo y «No agregues datos que no te di».')),
    ]


# ------------------------------------------------------------------ Tema 2 · Prompting avanzado para textos
def tema2():
    return [
        seccion(T2, '06', 'Módulo 2 · Tema 2 · Aprendizaje esperado 6', 'Prompting avanzado para textos',
                'Que te responda igual de bien cada vez', 'tema-prompting.jpg',
                notas('Del buen prompt al prompt confiable: el que entrega textos con la misma calidad y el mismo formato aunque cambien los datos.')),
        pregunta(T2, '¿Te responde lo mismo?', 'Si le pides lo mismo dos veces, ¿te responde lo mismo?',
                 notas('Que respondan en el chat. La respuesta es no: la misma indicación puede dar respuestas distintas. Por eso un prompt es confiable solo cuando lo probaste varias veces y con casos variados.')),
        f'''<section class="slide" data-titulo="Tres técnicas" data-parte="{T2}">
  <header class="cab"><p class="kicker">Módulo 2 · Tema 2 · Del buen prompt al prompt confiable</p><h1>Tres técnicas para que salga bien cada vez</h1></header>
  <div class="grid-3 tecnicas crece">
    <article class="card etapa anim" style="--d:1"><p class="etapa-n">1</p><h3>Ejemplos</h3><p class="tec-d">Le muestras dos o tres respuestas que ya funcionaron, y las imita.</p><p class="mono">ENTRADA: pedido 312, llega el lunes 18.<br>SALIDA: «Su pedido 312 llegará el lunes 18…»</p></article>
    <article class="card etapa anim" style="--d:2"><p class="etapa-n">2</p><h3>Restricciones</h3><p class="tec-d">Límites que puedes comprobar: largo, formato, qué no agregar.</p><p class="mono">Máximo 90 palabras. Usa solo mis datos. Si falta uno, escribe [FALTA].</p></article>
    <article class="card etapa clave anim" style="--d:3"><p class="etapa-n">3</p><h3>Encadenamiento</h3><p class="tec-d">La tarea en pasos: revisas cada resultado antes de seguir.</p><p class="mono">1 · Extrae los hechos<br>2 · Redacta con ellos<br>3 · Revisa contra criterios</p></article>
  </div>
  {fuente('Fuentes: Google (2026b), «Prompt design strategies»; OpenAI (s. f.), «Prompt engineering».')}
  {notas('Ejemplos (en inglés, few-shot): parecidos a los casos reales, variados, con el mismo formato y separados de las instrucciones. Para textos breves, partir con dos o tres.',
         'Restricciones: las mejores se pueden comprobar. «Que sea breve» no se mide; «máximo 90 palabras» se cuenta. La regla de [FALTA] le da una salida distinta de inventar.',
         'Encadenamiento: si la lista de hechos del paso 1 trae un error, lo ves antes de que se convierta en un párrafo bien escrito.')}
</section>''',
        f'''<section class="slide" data-titulo="¿Qué técnica es?" data-parte="{T2}">
  <header class="cab"><p class="kicker">Módulo 2 · Tema 2 · Vota en el chat antes de girar</p><h1>¿Qué técnica es?</h1></header>
  <div class="grid-2 gen-sn tec-giro crece">
    {giro(1, '📏', '«Máximo 80 palabras, con asunto y sin emojis.»', 'Restricciones', 'si', 'Largo, formato y lo prohibido', 'Todo se puede comprobar al leer el resultado.')}
    {giro(2, '📎', '«Estas son dos respuestas que ya enviamos: EJEMPLO 1… EJEMPLO 2…»', 'Ejemplos', 'si', 'Imita la forma', 'Con el mismo formato y separados de las instrucciones.')}
    {giro(3, '🔗', '«Primero lista solo los hechos de estas notas. Con esa lista, redacta la minuta.»', 'Encadenamiento', 'si', 'En dos pasos', 'Si la lista trae un error, lo ves antes de que quede bien redactado.')}
    {giro(4, '🚫', '«No agregues fechas, montos ni compromisos de pago que no estén en mis datos.»', 'Restricciones', 'si', 'Lo que no puede inventar', 'Así Camila evitó que el correo prometiera pagos que nadie aprobó.')}
  </div>
  {notas('Lee cada tarjeta, pide en el chat «ejemplos», «restricciones» o «encadenamiento» y gírala.',
         'La cuarta es del curso: al responder a proveedores que preguntaban por un pago, el asistente agregaba «le confirmamos que el pago se hará esta semana». Con esa restricción, el texto dice solo lo que la gerenta ya aprobó.')}
</section>''',
        f'''<section class="slide" data-titulo="Una plantilla que se reutiliza" data-parte="{T2}">
  <header class="cab"><p class="kicker">Módulo 2 · Tema 2 · Lo que guardas en tu biblioteca</p><h1>Una plantilla que se reutiliza</h1></header>
  <div class="dos-col crece" style="--cols:minmax(0,1.3fr) minmax(0,1fr);--gap:26px;--alinea:center">
    <div class="caja-codigo anim" style="--d:1">
      <p class="cc-cab">Plantilla para textos de oficina</p>
      <p class="cc-cod"><span class="h">ROL:</span> Eres <span class="c">[cargo]</span> en <span class="c">[tipo de empresa]</span>.<br><span class="h">TAREA:</span> Redacta <span class="c">[correo / aviso / minuta]</span> para <span class="c">[audiencia]</span>.<br><span class="h">RESTRICCIONES:</span> Máximo <span class="c">[número]</span> palabras. Registro <span class="c">[formal / semiformal]</span>, tono <span class="c">[cordial / neutro]</span>. Usa solo los DATOS. Si falta algo, escribe [FALTA].<br><span class="h">EJEMPLO:</span> <span class="c">[una entrada y su salida]</span><br><span class="h">DATOS:</span> <span class="c">[los datos de este caso]</span></p>
    </div>
    <div class="col">
      <div class="destacado anim" style="--d:2">{ico('info')}<p><b>Lo fijo</b>, en mayúsculas, no cambia. <b>Lo que va entre [corchetes]</b> se completa cada vez.</p></div>
      <p class="txt anim" style="--d:3">Camila convirtió su «Correo de seguimiento de pago» en plantilla: cada vez cambia solo el proveedor, la factura y la fecha que confirmó la gerenta.</p>
    </div>
  </div>
  {fuente('Fuentes: OpenAI (s. f.), «Prompt engineering»; Google (s. f.), «Cómo escribir instrucciones eficaces».')}
  {notas('Cuando un prompt funciona, se guarda como plantilla: partes fijas y campos variables. La guía de Google para Gemini marca con corchetes lo que hay que personalizar; la de OpenAI ordena el prompt en secciones (rol, instrucciones, ejemplos y datos).',
         'Ojo con la entrega: piden marcar dos técnicas dentro de la plantilla. Aquí se ven las restricciones y el ejemplo.')}
</section>''',
        f'''<section class="slide" data-titulo="De la versión 1 a la versión 2" data-parte="{T2}">
  <header class="cab"><p class="kicker">Módulo 2 · Tema 2 · Se arma paso a paso</p><h1>De la versión 1 a la versión 2</h1></header>
  <div class="grid-4 crece">
    <article class="card tarjeta-ico paso"><span class="pipe-ico">{ico('play')}</span><h3>1 · Genera</h3><p>Con la versión 1, en un chat nuevo y con datos inventados.</p></article>
    <article class="card tarjeta-ico paso"><span class="pipe-ico">{ico('search')}</span><h3>2 · Revisa</h3><p>Formato, largo, tono y registro, datos exactos y vacíos con [FALTA].</p></article>
    <article class="card tarjeta-ico paso"><span class="pipe-ico">{ico('pencil')}</span><h3>3 · Cambia una sola cosa</h3><p>Esa es tu versión 2. Si cambias varias, no sabrás cuál funcionó.</p></article>
    <article class="card tarjeta-ico clave paso"><span class="pipe-ico">{ico('scale')}</span><h3>4 · Compara</h3><p>Mismos datos, chat nuevo: ¿se mantienen la estructura, el tono y los datos?</p></article>
  </div>
  <div class="banda paso"><span class="ico-b">🧪</span><p>Un prompt es confiable cuando lo probaste varias veces, <b>no cuando salió bien una vez</b>.</p></div>
  {fuente('Fuentes: Google (2026b), «Prompt design strategies»; Microsoft (2026).')}
  {notas('Cada flecha → muestra un paso. Es el procedimiento de la entrega: versión 1, su texto, un solo cambio, versión 2 y su texto, con los mismos datos.',
         'Para probar en serio, el curso sugiere tres casos (uno simple, uno con un dato que falta y uno difícil) y dos intentos de cada uno. Para la entrega bastan las dos versiones con los mismos datos.')}
</section>''',
        tu_entrega(T2, 2, 2, 'Tu plantilla, versión 1 y versión 2',
                   'Un archivo PDF o Word, de 1 a 2 páginas, con tu plantilla en versión 1 y versión 2, con las 2 técnicas marcadas, y el texto que generó cada versión.',
                   [('45 %', 'Dos técnicas marcadas y bien aplicadas.'),
                    ('45 %', 'Textos consistentes entre las dos versiones.'),
                    ('10 %', 'Sin datos reales.')],
                   notas('Texto del aula, tal cual: módulo 2, tema 2, práctica evaluada «Tu plantilla, versión 1 y versión 2».',
                         'Conviene un texto que repitan: la respuesta a una consulta frecuente, el aviso semanal, la confirmación de un pedido o el seguimiento de un pago. Al lado de cada técnica, su nombre.')),
    ]


# ------------------------------------------------------------------ Tema 3 · Presentaciones con IA
def tema3():
    pasos = [
        ('Mensaje clave', '«Con 30 cajas de reserva evitamos atrasos en los despachos»'),
        ('Situación actual', '«Hoy pedimos cajas solo cuando se acaban»'),
        ('Problema y por qué importa', '«Este mes se atrasaron 3 despachos por falta de cajas»'),
        ('Propuesta', '«Mantener siempre 30 cajas de reserva»'),
        ('Qué se necesita y qué se gana', '«Un pedido extra al mes; menos atrasos y reclamos»'),
        ('Qué pedimos', '«Aprobar la reserva desde el próximo mes»'),
    ]
    seis = '\n    '.join(f'<li class="anim" style="--d:{k + 1}"><p class="s-n">{k + 1}</p><p class="s-f">{f}</p><p class="s-e">{e}</p></li>'
                         for k, (f, e) in enumerate(pasos))
    return [
        seccion(T3, '07', 'Módulo 2 · Tema 3 · Aprendizaje esperado 7', 'Presentaciones con IA',
                'Un mensaje, seis láminas y nada de relleno', 'tema-presentaciones.jpg',
                notas('Andrés tiene que presentarle una propuesta a su jefatura. La IA le ayuda con el esquema y el texto; el mensaje y la depuración son suyos.')),
        pregunta(T3, '¿Qué hace que una presentación aburra?', '¿Qué hace que una presentación te aburra?',
                 notas('Recoge respuestas: mucho texto, letra chica, no se entiende a dónde va, láminas de relleno. Todo eso es lo que se depura en este tema.')),
        f'''<section class="slide" data-titulo="El tema no es el mensaje" data-parte="{T3}">
  <header class="cab"><p class="kicker">Módulo 2 · Tema 3 · Antes de abrir una herramienta</p><h1>El tema no es el mensaje</h1></header>
  <div class="crece centro">
  <table class="tabla amplia anim" style="--d:1">
    <thead><tr><th>Tema</th><th>Mensaje clave: una oración con verbo</th></tr></thead>
    <tbody>
      <tr><td>Los despachos</td><td>Si mantenemos 30 cajas de reserva, <b>evitamos atrasos</b> en los despachos</td></tr>
      <tr><td>El archivo de la oficina</td><td>Un archivo ordenado por fecha y tipo de documento <b>permite encontrar</b> cualquier papel rápido</td></tr>
      <tr><td>Atención al cliente</td><td>Responder las consultas en el día <b>reduce los reclamos</b></td></tr>
    </tbody>
  </table>
  <div class="banda anim" style="--d:2"><span class="ico-b">✅</span><p><b>Tres pruebas:</b> tiene verbo, alguien podría no estar de acuerdo y cabe en una sola idea.</p></div>
  </div>
  {fuente('Fuente: Microsoft (s. f.), «Sugerencias para crear y ofrecer una presentación eficaz».')}
  {notas('Propósito, audiencia y mensaje forman el brief: se definen antes de abrir cualquier herramienta. Cada lámina tiene que apoyar el mensaje; lo que no lo apoya, sobra.',
         'Pedirle a la IA «una presentación sobre los despachos» da láminas genéricas sobre logística. Pedirle una que defienda «con 30 cajas de reserva evitamos atrasos» da láminas que defienden esa idea.')}
</section>''',
        f'''<section class="slide" data-titulo="Una historia en seis láminas" data-parte="{T3}">
  <header class="cab"><p class="kicker">Módulo 2 · Tema 3 · Una estructura posible</p><h1>Una historia en seis láminas</h1></header>
  <ol class="seis crece">
    {seis}
  </ol>
  <div class="banda anim" style="--d:7"><span class="ico-b">📖</span><p>Cada título dice la conclusión: <b>leídos en orden, cuentan la historia</b>. La última dice qué esperas de la audiencia.</p></div>
  {fuente('Fuentes: Carnegie Mellon University (s. f.), «Executive summaries»; Microsoft (s. f.), «Sugerencias para crear y ofrecer una presentación eficaz».')}
  {notas('Para quien decide sirve el hilo: qué debo saber, por qué me importa y qué debo hacer. Ejemplo de Andrés (ficticio).',
         'Andrés primero puso la propuesta en la lámina 2: su jefatura todavía no sabía cuál era el problema y la propuesta parecía un gasto. Al moverla después del problema, se entendió como la solución.')}
</section>''',
        '<!--EXP:depura-->',
        f'''<section class="slide" data-titulo="Dos caminos gratuitos" data-parte="{T3}">
  <header class="cab"><p class="kicker">Módulo 2 · Tema 3 · Herramientas</p><h1>Dos caminos gratuitos</h1></header>
  <div class="grid-2 crece">
    <article class="card camino anim" style="--d:1">
      <div class="sino-cab"><span class="ico"><img src="img/gemini.svg" alt=""></span><h2>Gemini + Google Slides</h2></div>
      <ul class="lista">
        <li>Gemini propone el esquema, el texto de cada lámina y el guion.</li>
        <li>Tú armas las láminas en Google Slides.</li>
        <li>Pídele que escriba <b>[FALTA DATO]</b> cuando le falte algo.</li>
      </ul>
    </article>
    <article class="card camino anim" style="--d:2">
      <div class="sino-cab"><span class="ico fra">{ico('presentation')}</span><h2>Gamma, plan Free</h2></div>
      <ul class="lista">
        <li>Pegas tu esquema ya revisado y diseña las láminas.</li>
        <li>400 créditos al registrarte, que no se recargan.</li>
        <li>Exporta a PDF, PPTX y Google Slides; las láminas llevan su marca.</li>
      </ul>
    </article>
  </div>
  <div class="banda anim" style="--d:3"><span class="ico-b">🧭</span><p>El método no depende de la herramienta: <b>mensaje, estructura y depuración</b>. Los planes gratuitos cambian: revisa sus límites.</p></div>
  {fuente('Fuentes: Gamma (s. f.), «Planes y precios»; Google (s. f.), «Límites de las aplicaciones de Gemini».')}
  {notas('Con Gemini, conviene llegar con el brief listo: el uso gratuito se renueva cada cierto tiempo y tiene tope semanal, así que no hay que gastar intentos en pedidos vagos.',
         'Los datos de los planes son los del curso (revisados en octubre de 2026). Si en su empresa usan otro programa con asistente, el método sirve igual.')}
</section>''',
        tu_entrega(T3, 2, 3, 'Depura una presentación de tu trabajo',
                   'Un solo PDF con tus 6 láminas. En una página antes de la primera lámina escribe tu mensaje clave y tu audiencia. En una página después de la última agrega tu nota de depuración, con 3 cosas que depuraste de lo que generó la IA (lo que había y lo que hiciste).',
                   [('45 %', 'Seis láminas que apoyan un mensaje clave.'),
                    ('45 %', 'Tres arreglos de depuración que ya no están.'),
                    ('10 %', 'Sin datos reales.')],
                   notas('Texto del aula, casi tal cual: módulo 2, tema 3, práctica evaluada «Depura una presentación de tu trabajo». El aula agrega ejemplos de arreglos: un párrafo que pasaste a viñetas o una cifra sin respaldo que borraste.',
                         'Pasos: guardar la primera versión de la IA sin tocarla, marcar lo genérico, lo que no apoya el mensaje y las cifras sin respaldo, corregir y anotar cada arreglo. Letra de 18 puntos o más y nada de párrafos.')),
    ]


# ------------------------------------------------------------------ Tema 4 · Planillas de cálculo con IA
def tema4():
    return [
        seccion(T4, '08', 'Módulo 2 · Tema 4 · Aprendizaje esperado 8', 'Planillas de cálculo con IA',
                'La IA propone la fórmula; tú la compruebas', 'tema-planillas.jpg',
                notas('Las planillas están en casi cualquier oficina: inventarios, facturas, asistencia, gastos. La IA ayuda a escribir la fórmula; el problema es que una fórmula equivocada no avisa.')),
        pregunta(T4, '¿Cómo sabes que una suma está bien?', '¿Cómo sabes que una suma de tu planilla está bien?',
                 notas('Recoge respuestas: «la reviso», «se ve razonable», «la hago con la calculadora». La última es la buena: un cálculo a mano con un resultado conocido.')),
        f'''<section class="slide" data-titulo="La IA no ve tu planilla" data-parte="{T4}">
  <header class="cab"><p class="kicker">Módulo 2 · Tema 4 · Cómo pedir la fórmula</p><h1>La IA no ve tu planilla: descríbela</h1></header>
  <div class="dos-col crece" style="--cols:minmax(0,1fr) minmax(0,1.12fr);--gap:24px;--alinea:center">
    <table class="tabla densa anim" style="--d:1">
      <tbody>
        <tr><td class="el"><span class="tag c-ceo">Programa</span></td><td>Hojas de cálculo de Google, en español</td></tr>
        <tr><td class="el"><span class="tag c-fr">Separador</span></td><td>Punto y coma, o coma</td></tr>
        <tr><td class="el"><span class="tag c-bl">Columnas y filas</span></td><td>Qué hay en cada columna y desde qué fila</td></tr>
        <tr><td class="el"><span class="tag c-en">Dónde va</span></td><td>La celda, y adónde la vas a copiar</td></tr>
        <tr><td class="el"><span class="tag c-fu">Datos sucios</span></td><td>Si puede haber espacios de más</td></tr>
      </tbody>
    </table>
    <div class="caja-codigo anim" style="--d:2">
      <p class="cc-cab">El pedido de Andrés</p>
      <p class="cc-cod">Uso Hojas de cálculo de Google en español, con punto y coma como separador. Mis datos están en A2:F7: A, código; C, categoría; F, valor total. Necesito la suma del valor total de la categoría escrita en H2. La fórmula va en I2 y la voy a copiar a I3. Puede haber espacios de más en los códigos. <span class="c">Dame solo la fórmula y explica cada argumento.</span></p>
    </div>
  </div>
  <div class="banda anim" style="--d:3"><span class="ico-b">🔒</span><p>Con tu planilla real, <b>basta con los encabezados</b>: no pegues sus datos.</p></div>
  {fuente('Fuente: Google (2026b), «Prompt design strategies».')}
  {notas('Si pides «una fórmula para sumar los EPP», la IA tiene que adivinar dónde están los datos. Decir dónde va la fórmula y adónde la vas a copiar le permite decidir qué referencias fijar con $.',
         'Avisar que los datos pueden venir sucios importa: un espacio de más o un número guardado como texto rompen las búsquedas. Pedido armado con la planilla de práctica del curso (datos ficticios de la bodega de Andrés).')}
</section>''',
        f'''<section class="slide" data-titulo="Dos funciones y un signo" data-parte="{T4}">
  <header class="cab"><p class="kicker">Módulo 2 · Tema 4 · Lo que vas a pedir</p><h1>Dos funciones y un signo</h1></header>
  <div class="crece centro">
  <table class="tabla amplia formulas anim" style="--d:1">
    <thead><tr><th>Lo que escribes</th><th>Qué hace</th></tr></thead>
    <tbody>
      <tr><td class="fx">=SUMAR.SI(C2:C7; "EPP"; F2:F7)</td><td>Suma la columna F solo en las filas cuya categoría es «EPP».</td></tr>
      <tr><td class="fx">=BUSCARV(H2; A2:F7; 6; FALSO)</td><td>Busca el código de H2 en la columna A y trae el dato de la sexta columna. <b>FALSO</b> pide la coincidencia exacta.</td></tr>
      <tr><td class="fx">$C$2:$C$7</td><td>El signo <b>$</b> fija el rango: no se corre al copiar la fórmula.</td></tr>
    </tbody>
  </table>
  </div>
  {fuente('Fuentes: Google (s. f.), «SUMAR.SI»; Google (s. f.), «BUSCARV»; Microsoft (s. f.), «Cambiar entre referencias relativas, absolutas y mixtas».')}
  {notas('Una fórmula empieza con =, usa celdas y rangos, y separa sus argumentos con punto y coma o con coma, según la configuración de la planilla.',
         'Las referencias relativas cambian al copiar y las absolutas ($) no: lo que no debe moverse se fija con $. En la lámina siguiente se ve qué pasa cuando falta.')}
</section>''',
        '<!--EXP:planilla-->',
        f'''<section class="slide" data-titulo="Comprueba antes de confiar" data-parte="{T4}">
  <header class="cab"><p class="kicker">Módulo 2 · Tema 4 · Rigor numérico</p><h1>Comprueba antes de confiar</h1></header>
  <div class="grid-4 crece">
    <article class="card tarjeta-ico anim" style="--d:1"><span class="pipe-ico">{ico('pencil')}</span><h3>A mano</h3><p>Calcula uno o dos casos. Si la fórmula da otra cosa, hay un error.</p></article>
    <article class="card tarjeta-ico anim" style="--d:2"><span class="pipe-ico">{ico('circle-dot')}</span><h3>Un extremo</h3><p>Pon un 0 o deja una celda vacía, y mira qué pasa.</p></article>
    <article class="card tarjeta-ico anim" style="--d:3"><span class="pipe-ico">{ico('refresh-cw')}</span><h3>Cambia un dato</h3><p>¿El resultado cambia justo lo que esperabas?</p></article>
    <article class="card tarjeta-ico clave anim" style="--d:4"><span class="pipe-ico">{ico('scan-eye')}</span><h3>Celda por celda</h3><p>Lee las fórmulas copiadas: ¿apuntan a las celdas correctas?</p></article>
  </div>
  <div class="banda anim" style="--d:5"><span class="ico-b">💡</span><p>La IA dentro de Sheets o Excel es de pago. Lo gratuito: <b>pedir la fórmula en el chat y comprobarla</b>.</p></div>
  {fuente('Fuentes: Panko (2000); Microsoft (s. f.), «Detectar errores en las fórmulas»; Google (s. f.), «Planes Google AI».')}
  {notas('Es el método del curso. El último paso tiene respaldo en la investigación: tras años de estudios sobre errores en planillas, la técnica que ha mostrado eficacia es la inspección celda por celda (Panko).',
         'Después de cada prueba, devuelve los datos a su valor original. Gemini en Hojas de cálculo viene con el plan Google AI Pro y Copilot en Excel con los planes pagados de Microsoft 365: por eso el camino del curso es el chat gratuito.')}
</section>''',
        tu_entrega(T4, 2, 4, 'Una fórmula para tu planilla, comprobada',
                   'Una planilla .xlsx o un enlace a tu hoja de cálculo, con la tabla de prueba y, en la misma hoja, la pregunta, la fórmula que propuso la IA, tu comprobación a mano y el error que encontraste o corregiste: qué estaba mal, cómo lo detectaste y qué cambiaste.',
                   [('45 %', 'Una fórmula que resuelve la pregunta.'),
                    ('45 %', 'Comprobación a mano y un error corregido.'),
                    ('10 %', 'Sin datos reales.')],
                   notas('Texto del aula, casi tal cual: módulo 2, tema 4, práctica evaluada «Una fórmula para tu planilla, comprobada». El aula agrega: si subes un enlace, revisa que se abra sin pedir acceso.',
                         'Si no encuentran ningún error, el aula propone provocarlo: quitar los $, copiar la fórmula, mirar qué cambió y corregirla. Es lo que hicimos en «El error que no avisa».')),
    ]


def laminas():
    return tema1() + tema2() + tema3() + tema4()
