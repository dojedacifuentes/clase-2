/* =====================================================================
   Espacio de trabajo guiado (pedido del 03-12-2026): en las salas hay unos
   11 minutos por entrega, así que la página muestra un paso a la vez, como la
   guía de calificar en Moodle: a la izquierda, qué haces y el prompt listo;
   a la derecha, solo los campos de ese paso. Las tablas largas se llenan ficha
   por ficha. Todo cabe en una pantalla, sin bajar.

   No cambia el formulario: formulario.js lo arma, lo guarda y descarga el
   Word, el PDF o la planilla; aquí solo se ordena en pasos. «Ver todo en una
   página» vuelve al formulario completo.
   ===================================================================== */
(function () {
  'use strict';

  var P = window.PLANTILLAS;
  var id = document.body.getAttribute('data-entrega');
  var entrega = P && P.entregas.filter(function (e) { return e.id === id; })[0];
  var main = document.getElementById('contenido');
  var form = document.getElementById('formulario');
  if (!entrega || !main || !form) return;
  var AY = (window.AYUDAS || {})[id] || {};
  var MINUTOS = 11;
  var HERRAMIENTAS = {
    gemini: { nombre: 'Gemini', url: 'https://gemini.google.com/app' },
    perplexity: { nombre: 'Perplexity', url: 'https://www.perplexity.ai/' },
    notebook: { nombre: 'Gemini Notebook', url: 'https://notebooklm.google.com/' }
  };

  /* Los pasos de cada entrega: qué haces (una línea), qué campos llenas y qué pasos del aula (con su prompt) lo apoyan.
     ver: un campo anterior que conviene tener a la vista; partirDe: botón para copiar ese campo y editarlo. */
  var RUTA = {
    'm2-1': { tipo: 'Editor de texto', pasos: [
      { t: 'Elige tu texto', que: 'Un correo, una minuta o un informe que tengas que escribir esta semana, y para quién es.', partes: ['para-quien'], aula: [0] },
      { t: 'Pide el borrador y ajústalo', que: 'Copia el prompt, cambia los [corchetes] por tu caso y pega aquí la versión final, ya revisada.', partes: ['texto'], aula: [1, 2] },
      { t: 'Anota lo que ajustaste', que: 'Una línea para el tono y el registro, y otra para lo que corregiste de la IA.', partes: ['tono', 'corregiste'], aula: [3], ver: 'texto' }
    ] },
    'm2-2': { tipo: 'Comparador de versiones', pasos: [
      { t: 'El texto que repites', que: 'Una respuesta, un aviso o un seguimiento que escribes seguido, y a quién va.', partes: ['texto-base'], aula: [0] },
      { t: 'Versión 1 de tu plantilla', que: 'Parte de la base del prompt: secciones, [corchetes] en lo que cambia y el nombre de cada técnica.', partes: ['version-1'], aula: [1] },
      { t: 'Pruébala', que: 'Pega la versión 1 en un chat nuevo, con datos inventados, y copia aquí lo que generó.', partes: ['texto-1'], aula: [2], ver: 'version-1' },
      { t: 'Versión 2: cambia una cosa', que: 'Parte de la versión 1 y cambia una sola cosa para arreglar lo que falló.', partes: ['version-2'], ver: 'texto-1', partirDe: 'version-1' },
      { t: 'Pruébala y compara', que: 'Mismos datos, chat nuevo: debe salir con la misma estructura y el mismo tono.', partes: ['texto-2'], aula: [3], ver: 'texto-1' }
    ] },
    'm2-3': { tipo: 'Guion de tu presentación', pasos: [
      { t: 'Audiencia y mensaje', que: 'Quién la verá, qué le importa y la frase que tu presentación tiene que probar.', partes: ['audiencia', 'mensaje'], aula: [0] },
      { t: 'Tus 6 láminas, depuradas', que: 'Pide el borrador a la IA, depúralo y escribe aquí el título y las viñetas de cada lámina.', partes: ['esquema'], aula: [1, 2], ver: 'mensaje' },
      { t: 'Nota de depuración', que: 'Tres arreglos que hiciste al borrador de la IA: lo que había y lo que hiciste.', partes: ['depuracion'], aula: [2] }
    ], final: { t: 'Arma tus láminas y súbelas', corto: 'Láminas', que: 'Descarga tu guion, conviértelo en láminas con una IA y sube al aula la presentación en PDF.' } },
    'm2-4': { tipo: 'Planilla comprobada', pasos: [
      { t: 'Tu pregunta', que: 'Algo que hoy calculas a mano en tu planilla, en una línea.', partes: ['pregunta'], aula: [0] },
      { t: 'Tabla de prueba y cálculo a mano', que: 'Arma la tabla en la planilla y anota el resultado que sacaste a mano, antes de pedir la fórmula.', partes: ['tabla-prueba', 'a-mano'], aula: [1], planilla: true },
      { t: 'Pide la fórmula', que: 'Copia el prompt, cambia los [corchetes] y pega aquí la fórmula tal como te la dio.', partes: ['formula'], aula: [2] },
      { t: 'Busca un error', que: 'Cambia un dato y mira si el resultado cambia como esperabas.', partes: ['error'], aula: [3], ver: 'a-mano' }
    ] },
    'm3-1': { tipo: 'Investigación con dos IA', pasos: [
      { t: 'Tu pregunta real', que: 'Un problema de tu sector que te conviene averiguar para tu trabajo.', partes: ['pregunta'], aula: [0] },
      { t: 'Dos preguntas específicas', que: 'Acota el tema, el lugar o el período, para que se respondan buscando.', partes: ['especificas'], aula: [1], ver: 'pregunta' },
      { t: 'Cuatro fuentes, con dos IA', que: 'Busca con Perplexity y con Gemini Notebook. Abre cada fuente y anótala en su ficha.', partes: ['fuentes'], aula: [2, 3, 4] }
    ] },
    'm3-2': { tipo: 'Contraste de fuentes', pasos: [
      { t: 'Tu pregunta', que: 'El tema o problema de tu trabajo que vas a contrastar.', partes: ['pregunta'], aula: [0] },
      { t: 'Evalúa 3 fuentes', que: 'Una ficha por fuente: autoría, fecha, respaldo y tu juicio de confiabilidad.', partes: ['fuentes'], aula: [1] },
      { t: 'Síntesis de lo respaldado', que: 'De 5 a 8 líneas, por ideas, con la fuente de cada afirmación entre paréntesis.', partes: ['sintesis'], aula: [2, 3] }
    ] },
    'm3-3': { tipo: 'Informe breve', pasos: [
      { t: 'Tus hallazgos', que: 'Lo que encontraste, cada uno con su cita en el texto: (Autor, año).', partes: ['hallazgos'], aula: [0] },
      { t: 'Un mensaje clave por hallazgo', que: 'Una frase completa que diga el resultado, no solo el tema. Va al inicio del informe.', partes: ['mensajes'], aula: [1], ver: 'hallazgos' },
      { t: 'Recomendaciones', que: 'Qué hacer, quién y cuándo; cada una sale de un hallazgo.', partes: ['recomendaciones'], aula: [2], ver: 'hallazgos' },
      { t: 'Referencias', que: 'En APA 7, todas las fuentes que citaste.', partes: ['referencias'], aula: [3] }
    ] },
    'm3-4': { tipo: 'Mapa de la información', pasos: [
      { t: 'Cinco tipos de información', que: 'Una ficha por tipo: su nombre (no su contenido), nivel, datos personales y si puede entrar a una IA gratuita.', partes: ['tipos'], aula: [0, 1] },
      { t: 'Evalúa una respuesta de IA', que: 'Pídele algo breve de tu cargo, sin datos reales, y comprueba un dato.', partes: ['respuesta'], aula: [2] },
      { t: 'Tu práctica de uso seguro', que: 'Algo concreto que harás desde mañana.', partes: ['practica'], aula: [3] }
    ] }
  };
  /* Cuándo está listo cada paso (pedido del 04-12-2026: que cada actividad quede explícita sin agregar texto largo) */
  var LISTO = {
    'm2-1': ['Dice qué texto es y quién lo lee.', 'Está la versión final, con datos inventados y nada que la IA haya agregado.',
      'Una línea sobre el tono y otra sobre lo que corregiste.'],
    'm2-2': ['Dice qué texto repites y a quién va.', 'Tiene secciones, [corchetes] en lo que cambia y el nombre de cada técnica.',
      'Pegaste lo que generó, sin retocarlo.', 'Es la versión 1 con un solo cambio.', 'Pegaste el resultado nuevo, con los mismos datos.'],
    'm2-3': ['Dice quién la verá y la frase que tiene que probar.', 'Seis láminas, cada una con un título que dice su conclusión y hasta 3 viñetas.',
      'Tres arreglos: lo que había y lo que hiciste.'],
    'm2-4': ['Tu pregunta, en una línea.', 'La tabla tiene datos inventados y anotaste el resultado a mano.',
      'Pegaste la fórmula tal como te la dio.', 'Cambiaste un dato y anotaste qué pasó.'],
    'm3-1': ['Un problema real de tu sector, en una línea.', 'Dos preguntas que se responden buscando.',
      'Cuatro fuentes, dos por cada IA, abiertas y con su enlace.'],
    'm3-2': ['Un tema de tu trabajo, en una línea.', 'Tres fichas completas; la confiabilidad calza con lo que anotaste.',
      'De 5 a 8 líneas; cada afirmación con su fuente.'],
    'm3-3': ['Cada hallazgo con su cita: (Autor, año).', 'Una frase con el resultado por cada hallazgo.',
      'Cada recomendación dice qué, quién y cuándo.', 'Todas las fuentes que citaste, en APA 7.'],
    'm3-4': ['Cinco fichas: nombre, nivel y si puede entrar a una IA gratuita.', 'Comprobaste un dato de la respuesta.',
      'Una práctica concreta para mañana.']
  };
  /* Ayuda de cada paso (pedido del 04-12-2026): un botón discreto al pie del panel explica más qué hacer.
     haz: qué haces, en orden; ojo: el error más común. El ejemplo ficticio sale de ayudas.js. */
  var AYUDA = {
    'm2-1': [
      { haz: ['Piensa en un correo, una minuta o un informe que tengas que escribir esta semana.',
        'Escribe qué texto es y para quién: su cargo y si lo tratas de usted o de tú.',
        'Agrega qué quieres lograr o cuidar con esa persona.'], ojo: 'Si no tienes uno a mano, toma el de los datos de prueba y adáptalo.' },
      { haz: ['Toca «Copiar y abrir Gemini» y pega el prompt (Ctrl + V).',
        'Cambia cada [corchete] por tu caso: tu cargo, quién lo lee, el objetivo, el tono y tus apuntes.',
        'Si algo no calza, pide un solo cambio con el 2.º prompt.', 'Cuando quede bien, pega aquí la versión final.'],
        ojo: 'Compara cada dato con tus apuntes y borra lo que la IA haya agregado por su cuenta.' },
      { haz: ['En «tono», di cómo quedó (formal, cercano…) y qué cambiaste para lograrlo.',
        'En «lo que corregiste», nombra algo que la IA agregó o equivocó y que tú arreglaste.'],
        ojo: '«Lo revisé» no basta: di qué cambió.' }
    ],
    'm2-2': [
      { haz: ['Piensa en algo que escribes varias veces por semana: la respuesta a una consulta, un aviso, una confirmación.',
        'Escribe qué texto es y a quién va.'], ojo: 'Elige uno que de verdad repitas: es la base de toda la entrega.' },
      { haz: ['Copia la base del prompt y complétala aquí.', 'Llena cada sección: rol, tarea, restricciones, ejemplos e información.',
        'Deja entre [corchetes] lo que cambia cada vez.', 'Junto a cada parte, anota el nombre de la técnica que usaste.'],
        ojo: 'Sin [corchetes] no es una plantilla: es un texto fijo.' },
      { haz: ['Abre un chat nuevo en Gemini.', 'Pega tu versión 1 y llena los [corchetes] con un caso inventado.',
        'Copia aquí lo que respondió, tal cual.'], ojo: 'No retoques el resultado: tiene que verse lo que salió.' },
      { haz: ['Mira el resultado de la versión 1: ¿qué falló o qué sobró?', 'Toca «Partir de la versión 1» para copiarla aquí.',
        'Cambia una sola cosa para arreglarlo: una regla, un ejemplo o el largo.'], ojo: 'Si cambias varias cosas, no sabrás cuál funcionó.' },
      { haz: ['Abre otro chat nuevo.', 'Pega la versión 2 con los mismos datos de la prueba anterior.',
        'Copia aquí el resultado y compáralo con el de la versión 1.'], ojo: 'Usa los mismos datos: si cambias el caso, la comparación no sirve.' }
    ],
    'm2-3': [
      { haz: ['Elige algo que tengas que presentar en tu trabajo.', 'Escribe quién lo verá y qué le importa.',
        'Resume en una frase con verbo lo que la presentación tiene que probar.'],
        ojo: 'El mensaje es una conclusión («Conviene pedir factura y guía juntas»), no un tema («Facturas»).' },
      { haz: ['Toca «Copiar y abrir Gemini» y cambia los [corchetes] por tu audiencia, tu mensaje y tus datos.',
        'Guarda el borrador que te dé, sin tocarlo.', 'Depúralo: quita lo genérico, lo que no apoya tu mensaje y cada cifra que no viene de tus datos.',
        'Escribe aquí cada lámina ya depurada: su título y hasta 3 viñetas.'],
        ojo: '«Antecedentes» o «Datos» no dicen nada: el título dice qué muestra la lámina.' },
      { haz: ['Compara el borrador de la IA con tus 6 láminas depuradas.',
        'Elige tres arreglos y anota en cada fila lo que había y lo que hiciste.'],
        ojo: 'Sé concreto: «La lámina 3 tenía un párrafo de cinco líneas; lo pasé a dos viñetas».' }
    ],
    'm2-4': [
      { haz: ['Piensa en un cálculo que hoy haces a mano en una planilla.', 'Escríbelo como pregunta, en una línea: «¿Cuánto…?», «¿Cuántos…?».'],
        ojo: 'Tiene que poder responderse con una fórmula.' },
      { haz: ['Descarga la planilla y arma una tabla de 5 a 8 filas con datos inventados.', 'Calcula el resultado a mano o con la calculadora.',
        'Anota aquí ese resultado, antes de pedir la fórmula.'], ojo: 'El resultado a mano es tu control: sin él no sabrás si la fórmula está bien.' },
      { haz: ['Toca «Copiar y abrir Gemini» y cambia los [corchetes] por tus columnas y celdas.', 'Pega aquí la fórmula tal como te la dio.',
        'Aplícala en la planilla y mira si da lo mismo que tu cálculo a mano.'], ojo: 'No pegues tu planilla en la IA: describe las columnas.' },
      { haz: ['Cambia un dato de la tabla o copia la fórmula a otra celda.', 'Mira si el resultado cambia como esperabas.',
        'Anota qué pasó, cómo lo notaste y cómo lo corregiste.'], ojo: 'Si no aparece ningún error, quita los $, copia la fórmula y mira qué cambia.' }
    ],
    'm3-1': [
      { haz: ['Piensa en un problema de tu sector que te conviene entender mejor.', 'Escríbelo como pregunta, en una línea.'],
        ojo: 'Que sea de tu trabajo, no un tema general.' },
      { haz: ['Acota tu pregunta: el tema, el lugar (Chile, oficinas pequeñas…) o el período.', 'Escribe dos preguntas que se respondan buscando información.'],
        ojo: '«¿Qué opinan…?» no se responde buscando; «¿Qué recomiendan las guías…?» sí.' },
      { haz: ['Haz tu primera pregunta en Perplexity y abre cada fuente que cita.', 'Crea un cuaderno en Gemini Notebook con fuentes que abriste y hazle la segunda pregunta.',
        'Anota cuatro fuentes, una por ficha: título, quién la publica, fecha, enlace y herramienta.'],
        ojo: 'El enlace es el de la página de origen, no el de Perplexity ni el de Notebook.' }
    ],
    'm3-2': [
      { haz: ['Elige el tema de tu trabajo que vas a contrastar; puede ser el de la entrega anterior.', 'Escríbelo como pregunta, en una línea.'],
        ojo: 'Si traes la pregunta de la entrega anterior, revisa que siga calzando.' },
      { haz: ['En cada ficha, pega el título y el enlace de una fuente.', 'Anota quién la escribe, de cuándo es y en qué se apoya.',
        'Según eso, marca su confiabilidad: alta, media o baja.'], ojo: 'Sin autor ni fecha, una fuente no es de confiabilidad alta.' },
      { haz: ['Escribe de 5 a 8 líneas, ordenadas por ideas y no fuente por fuente.', 'Pon entre paréntesis la fuente de cada afirmación: (fuente 1).',
        'Di qué queda sin respaldo o en qué no coinciden.'], ojo: 'Afirma solo lo que respalda una fuente confiable.' }
    ],
    'm3-3': [
      { haz: ['Revisa lo que encontraste en tus fuentes.', 'Escribe cada hallazgo en una o dos líneas.', 'Agrega su cita en el texto: (Autor, año).'],
        ojo: 'Sin cita no es un hallazgo: es una opinión.' },
      { haz: ['Por cada hallazgo, escribe una frase que diga el resultado.', 'Usa una frase completa, con verbo.'],
        ojo: '«La inasistencia» es un tema; el mensaje dice qué pasa con ella.' },
      { haz: ['Por cada hallazgo, propón qué hacer.', 'Di quién lo hace y para cuándo.'],
        ojo: 'Cada recomendación sale de un hallazgo, no de una idea nueva.' },
      { haz: ['Lista todas las fuentes que citaste.', 'Escríbelas en APA 7: Autor (año). Título. Sitio. Enlace.',
        'Si le pides el formato a la IA, revisa cada dato.'], ojo: 'Cada cita del texto tiene su referencia, y al revés.' }
    ],
    'm3-4': [
      { haz: ['Piensa en cinco tipos de información que manejas: avisos, fichas, planillas, correos…',
        'En cada ficha, anota el nombre del tipo, su nivel y si trae datos personales.', 'Decide si puede entrar a una IA gratuita y por qué.'],
        ojo: 'Escribe el nombre del tipo, nunca su contenido.' },
      { haz: ['Pídele a la IA algo breve de tu cargo, sin datos reales.', 'Elige un dato de la respuesta y compruébalo.',
        'Anota qué pediste, qué te dio, qué comprobaste y si viste algún riesgo.'], ojo: 'Comprueba en una fuente o con un cálculo, no preguntándole de nuevo a la IA.' },
      { haz: ['Escribe algo concreto que harás desde mañana para usar la IA con seguridad.', 'Que diga qué harás y en qué momento.'],
        ojo: '«Tener cuidado» no es una práctica: di qué harás.' }
    ]
  };
  var AYUDA_INICIO = { haz: ['Escribe tu nombre y tu cargo: salen impresos en el archivo.', 'Mira la ruta: son los pasos de esta actividad.',
    '¿No tienes un caso a mano? Abre los datos de prueba o carga el ejemplo y cámbialo por el tuyo.'],
    ojo: 'Lo que escribes se guarda en este navegador: puedes cerrar y volver.' };
  var AYUDA_FINAL = { haz: ['Revisa la lista: cada paso dice si está listo.', 'Descarga tu archivo.',
    'En el aula, entra al tema → «Entrega y revisión docente» → «Agregar entrega», adjunta el archivo y pulsa «Guardar cambios».'],
    ojo: 'Si se acaba el tiempo, descarga y sube lo que tengas: tienes un reenvío.' };

  var ruta = RUTA[id];
  if (!ruta) return;
  if (id === 'm2-3') ruta.final.ayuda = { haz: ['Descarga tu guion en PDF.', 'Súbelo a Gamma, Gemini Canvas, ChatGPT o Claude y pega el pedido.',
    'Revisa las 8 láminas: sin párrafos, letra grande y sin datos nuevos.', 'Exporta la presentación a PDF y súbela al aula.'],
    ojo: 'Al aula va la presentación, no el guion.' };
  ruta.pasos.forEach(function (p, k) {
    if (LISTO[id] && LISTO[id][k]) p.listo = LISTO[id][k];
    if (AYUDA[id] && AYUDA[id][k]) p.ayuda = AYUDA[id][k];
  });

  /* ---------- Piezas ---------- */
  function h(tag, props, hijos) {
    var el = document.createElement(tag);
    Object.keys(props || {}).forEach(function (k) {
      var v = props[k];
      if (v == null || v === false) return;
      if (k === 'class') el.className = v;
      else if (k === 'text') el.textContent = v;
      else if (k === 'html') el.innerHTML = v;
      else if (k.indexOf('on') === 0) el.addEventListener(k.slice(2), v);
      else el.setAttribute(k, v === true ? '' : v);
    });
    (hijos || []).forEach(function (c) { if (c != null) el.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return el;
  }
  function campo(clave) { return document.getElementById('f-' + clave.replace(/\./g, '-')); }
  function parteDe(pid) { return entrega.partes.filter(function (p) { return p.id === pid; })[0]; }
  function alPortapapeles(texto) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(texto);
    return new Promise(function (ok, falla) {
      var t = h('textarea', { readonly: true, class: 'fuera' });
      t.value = texto; document.body.appendChild(t); t.select();
      try { if (document.execCommand('copy')) ok(); else falla(new Error('copy')); } catch (e) { falla(e); }
      t.remove();
    });
  }
  function decir(el, texto, esError) {
    el.textContent = ''; el.classList.toggle('alerta', !!esError);
    setTimeout(function () { el.textContent = texto; }, 60);
  }

  /* ---------- Lo que ya armó formulario.js ---------- */
  var encabezado = main.querySelector('.encabezado');
  var ayudaEjemplo = main.querySelector('.ayuda-ejemplo');
  var kit = main.querySelector('#kit');
  var planillaGuiada = main.querySelector('.planilla-guiada');
  var enBlanco = main.querySelector('.en-blanco');
  var cierre = main.querySelector('.cierre');
  var donde = main.querySelector('.donde');
  var otras = main.querySelector('.otras');
  var pasoAPaso = main.querySelector('.paso-a-paso');
  var persona = form.querySelector('.persona');
  var bloques = {};
  var sinSeccion = entrega.partes.filter(function (p) { return p.tipo !== 'seccion'; });
  Array.prototype.forEach.call(form.querySelectorAll('.parte'), function (b, k) { if (sinSeccion[k]) bloques[sinSeccion[k].id] = b; });
  // En qué página va cada parte (solo la presentación tiene secciones)
  var seccionDe = {}, seccionActual = null;
  entrega.partes.forEach(function (p) { if (p.tipo === 'seccion') seccionActual = p.titulo; else seccionDe[p.id] = seccionActual; });

  /* ---------- Los pasos: 0 = antes de empezar; luego los de la ruta; al final, descargar y subir ---------- */
  var pasos = [{ t: 'Tus datos y tu caso', corto: 'Inicio', inicio: true, ayuda: AYUDA_INICIO }]
    .concat(ruta.pasos.map(function (p) { return Object.assign({ corto: p.t }, p); }))
    .concat([Object.assign({ t: 'Descarga y sube', corto: 'Descarga', final: true, ayuda: AYUDA_FINAL }, ruta.final || {})]);
  var total = pasos.length;
  var actual = 0, arrancado = false;

  // Las tablas con encabezado y más de dos filas se llenan ficha por ficha; las demás, como formulario
  function tipoDeBloque(b) {
    var tabla = b.querySelector('table.tabla');
    if (!tabla) return b.classList.contains('parte-planilla') ? 'planilla' : 'texto';
    var conRotulo = !!tabla.querySelector('.rotulo-fila');
    var filas = tabla.tBodies[0].rows.length;
    return (!tabla.classList.contains('sin-encabezado') && !conRotulo && filas > 2) ? 'fichas' : 'formulario';
  }

  /* ---------- Estructura ---------- */
  var reloj = h('button', { type: 'button', class: 'g-reloj', 'aria-live': 'off', title: 'Cuenta regresiva de la entrega' });
  var progreso = h('ol', { class: 'g-progreso', 'aria-label': 'Pasos de la entrega' });
  var vista = h('button', { type: 'button', class: 'g-vista', text: 'Ver todo en una página' });
  var barra = h('div', { class: 'g-barra' }, [progreso, h('div', { class: 'g-herr' }, [reloj, vista])]);

  var contador = h('p', { class: 'g-contador' });
  var titulo = h('h2', { class: 'g-titulo', tabindex: '-1' });
  var seccion = h('p', { class: 'g-seccion' });
  var que = h('p', { class: 'g-que' });
  var extra = h('div', { class: 'g-extra' });
  var anterior = h('button', { type: 'button', class: 'btn sec g-ant', text: '← Anterior' });
  var siguiente = h('button', { type: 'button', class: 'btn g-sig', text: 'Siguiente →' });
  var puntos = h('div', { class: 'g-puntos', 'aria-hidden': 'true' });
  var ayudaPaso = h('button', { type: 'button', class: 'g-ayuda-paso', 'aria-haspopup': 'dialog' },
    [h('span', { 'aria-hidden': 'true', text: '?' }), '¿Dudas con este paso?']);
  var panel = h('aside', { class: 'g-panel', 'aria-labelledby': 'g-titulo' }, [
    contador, titulo, seccion, que, extra,
    h('div', { class: 'g-nav' }, [ayudaPaso, anterior, siguiente])
  ]);
  titulo.id = 'g-titulo';

  var inicio = h('div', { class: 'g-inicio', 'data-paso': '0' });
  var finalB = h('div', { class: 'g-final', 'data-paso': String(total - 1) });
  var escenario = h('section', { class: 'g-escenario', 'aria-label': 'Tu trabajo' });
  var espacio = h('div', { class: 'g-espacio' }, [panel, escenario]);

  encabezado.insertAdjacentElement('afterend', barra);
  barra.insertAdjacentElement('afterend', espacio);
  escenario.appendChild(form);
  escenario.appendChild(inicio);
  escenario.appendChild(finalB);
  if (ayudaEjemplo) inicio.appendChild(ayudaEjemplo);
  if (kit) inicio.appendChild(kit);
  if (persona) { persona.setAttribute('data-paso', '0'); }
  [cierre, donde, otras].forEach(function (s) { if (s) finalB.appendChild(s); });

  // Cada bloque al paso que lo usa
  pasos.forEach(function (p, n) {
    (p.partes || []).forEach(function (pid) {
      var b = bloques[pid];
      if (!b) return;
      b.setAttribute('data-paso', String(n));
      b.setAttribute('data-ui', tipoDeBloque(b));
    });
    if (p.planilla && planillaGuiada) {
      var primero = bloques[p.partes[0]];
      planillaGuiada.setAttribute('data-paso', String(n));
      primero.parentNode.insertBefore(planillaGuiada, primero);
    }
    if (p.partes && p.partes.length === 1 && bloques[p.partes[0]] && tipoDeBloque(bloques[p.partes[0]]) === 'texto') {
      bloques[p.partes[0]].classList.add('g-grande');
    }
  });
  Array.prototype.forEach.call(form.querySelectorAll('.seccion'), function (s) { s.setAttribute('data-paso', '-1'); });

  /* ---------- Fichas: una fila a la vez ---------- */
  var fichas = {};   // pid -> { filas, actual, pestañas }
  Object.keys(bloques).forEach(function (pid) {
    var b = bloques[pid];
    if (b.getAttribute('data-ui') !== 'fichas') return;
    var filas = Array.prototype.slice.call(b.querySelector('table.tabla').tBodies[0].rows);
    var pes = h('div', { class: 'g-fichas-pes', role: 'tablist', 'aria-label': 'Fichas' });
    var f = { filas: filas, actual: 0, pes: pes, botones: [] };
    var parte = parteDe(pid);
    filas.forEach(function (tr, k) {
      var nombre = (parte.filas[k] && (parte.filas[k].nombre || parte.filas[k].titulo)) || ('Ficha ' + (k + 1));
      var bt = h('button', { type: 'button', role: 'tab', class: 'g-ficha-bt', onclick: function () { verFicha(pid, k, true); } },
        [h('span', { class: 'g-ficha-n', text: String(k + 1) }), h('span', { class: 'g-ficha-t', text: nombre })]);
      f.botones.push(bt);
      pes.appendChild(bt);
      if (tr.querySelector('.opcional')) bt.classList.add('opcional');
    });
    b.querySelector('.tabla-marco').insertAdjacentElement('beforebegin', pes);
    fichas[pid] = f;
  });
  function verFicha(pid, k, enfocar) {
    var f = fichas[pid];
    f.actual = k;
    f.filas.forEach(function (tr, i) { tr.classList.toggle('g-activa', i === k); });
    f.botones.forEach(function (b, i) { b.setAttribute('aria-selected', String(i === k)); });
    if (enfocar) { var c = f.filas[k].querySelector('textarea, select, input'); if (c) c.focus(); }
    if (arrancado) window.dispatchEvent(new Event('resize'));   // los recuadros de la ficha se miden de nuevo
    pintarNav();
  }
  Object.keys(fichas).forEach(function (pid) { verFicha(pid, 0, false); });

  /* ---------- ¿Qué tan lleno está cada paso? ---------- */
  function camposDe(n) {
    var cont = n === 0 ? [persona] : (pasos[n].partes || []).map(function (pid) { return bloques[pid]; });
    var lista = [];
    cont.forEach(function (c) {
      if (!c) return;
      Array.prototype.forEach.call(c.querySelectorAll('[data-clave]'), function (el) {
        var tr = el.closest('tr');
        lista.push({ el: el, opcional: !!(tr && tr.querySelector('.opcional')) });
      });
    });
    return lista;
  }
  function estado(n) {
    if (pasos[n].final) return null;
    var cs = camposDe(n);
    var oblig = cs.filter(function (c) { return !c.opcional; });
    var llenos = oblig.filter(function (c) { return c.el.value.trim(); }).length;
    var alguno = cs.some(function (c) { return c.el.value.trim(); });
    if (pasos[n].planilla) return alguno ? 'listo' : 'vacio';
    return oblig.length && llenos === oblig.length ? 'listo' : (alguno ? 'empezado' : 'vacio');
  }
  function estadoFila(tr) {
    var cs = Array.prototype.slice.call(tr.querySelectorAll('[data-clave]'));
    var llenos = cs.filter(function (el) { return el.value.trim(); }).length;
    return llenos === cs.length ? 'listo' : (llenos ? 'empezado' : 'vacio');
  }

  /* ---------- Barra de progreso ---------- */
  var chips = pasos.map(function (p, n) {
    var b = h('button', { type: 'button', class: 'g-chip', onclick: function () { ir(n); } }, [
      h('span', { class: 'g-chip-n', text: p.inicio ? '·' : (p.final ? '↓' : String(n)) }),
      h('span', { class: 'g-chip-t', text: p.corto })
    ]);
    progreso.appendChild(h('li', {}, [b]));
    return b;
  });
  pasos.forEach(function () { puntos.appendChild(h('span')); });

  function pintarEstados() {
    chips.forEach(function (b, n) {
      var e = estado(n);
      b.classList.toggle('listo', e === 'listo');
      b.classList.toggle('empezado', e === 'empezado');
      b.setAttribute('aria-label', 'Paso ' + n + ': ' + pasos[n].t + (e === 'listo' ? ' (listo)' : e === 'empezado' ? ' (empezado)' : ''));
    });
    Object.keys(fichas).forEach(function (pid) {
      fichas[pid].botones.forEach(function (b, i) {
        var e = estadoFila(fichas[pid].filas[i]);
        b.classList.toggle('listo', e === 'listo');
        b.classList.toggle('empezado', e === 'empezado');
      });
    });
    if (pasos[actual].final) pintarExtra(actual);
  }

  /* ---------- Panel: qué haces y el prompt de ese paso ---------- */
  function tarjetaPrompt(pa) {
    var hta = HERRAMIENTAS[pa.abrir || 'gemini'];
    var aviso = h('p', { class: 'g-aviso', role: 'status', 'aria-live': 'polite' });
    var boton = h('button', { type: 'button', class: 'btn g-copiar', text: 'Copiar y abrir ' + hta.nombre });
    boton.addEventListener('click', function () {
      var hecho = alPortapapeles(pa.prompt);
      window.open(hta.url, '_blank', 'noopener');
      hecho.then(function () { decir(aviso, 'Copiado. Pégalo en ' + hta.nombre + ' (Ctrl + V) y cambia lo que está entre [corchetes].'); },
        function () { decir(aviso, 'No se pudo copiar: selecciona el texto y cópialo con Ctrl + C.', true); });
    });
    var texto = h('pre', { class: 'g-prompt-txt', tabindex: '0' });
    texto.innerHTML = pa.prompt.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/\[([^\]]+)\]/g, '<mark>[$1]</mark>');
    return h('div', { class: 'g-prompt' }, [h('p', { class: 'g-et', text: 'Prompt para ' + hta.nombre }), texto, boton, aviso]);
  }
  function valorDe(pid) {
    var p = parteDe(pid);
    if (!p) return '';
    if (p.tipo === 'caja') { var c = campo(pid); return c ? c.value.trim() : ''; }
    if (!p.filas || !p.columnas) return '';
    var lineas = [];
    p.filas.forEach(function (fila, i) {
      var vals = [];
      p.columnas.forEach(function (col, j) { if (!col.rotulo) { var c = campo(pid + '.' + i + '.' + j); if (c && c.value.trim()) vals.push(c.value.trim()); } });
      if (vals.length) lineas.push((fila.rotulo || fila.nombre || (i + 1)) + ': ' + vals.join(' · '));
    });
    return lineas.join('\n');
  }
  function pintarExtra(n) {
    var p = pasos[n];
    extra.textContent = '';
    if (p.inicio) {
      if (entrega.bajada) extra.appendChild(h('p', { class: 'g-bajada', text: entrega.bajada }));
      // La ruta completa, de un vistazo: cada paso es un botón
      extra.appendChild(h('ol', { class: 'g-ruta', 'aria-label': 'Tu ruta' }, pasos.map(function (q, k) {
        if (q.inicio) return null;
        return h('li', {}, [h('button', { type: 'button', class: 'g-ruta-bt', onclick: function () { ir(k); } }, [
          h('span', { class: 'g-ruta-n', text: q.final ? '↓' : String(k) }), h('span', { text: q.t })])]);
      })));
      extra.appendChild(h('ul', { class: 'g-lista' }, [
        h('li', {}, ['Unos ', h('b', { text: MINUTOS + ' minutos' }), '. Se guarda solo en este navegador; nada se envía.']),
        h('li', { class: 'g-teclas', text: 'Puedes pasar de paso con las flechas ← → cuando no estás escribiendo.' })
      ]));
      return;
    }
    if (p.final) {
      var faltan = pasos.filter(function (q, k) { return !q.inicio && !q.final && estado(k) !== 'listo'; });
      extra.appendChild(h('ul', { class: 'g-check' }, pasos.map(function (q, k) {
        if (q.final) return null;
        var e = estado(k);
        return h('li', { class: e }, [h('button', { type: 'button', class: 'g-link', text: q.t, onclick: function () { ir(k); } }),
          h('span', { text: e === 'listo' ? ' · listo' : e === 'empezado' ? ' · a medias' : ' · vacío' })]);
      })));
      extra.appendChild(h('p', { class: 'g-nota', text: faltan.length ? 'Toca un paso para volver a él. Si se acaba el tiempo, descarga y sube lo que tengas: tienes un reenvío.'
        : 'Todo listo: descarga tu archivo y súbelo en el aula.' }));
      if (enBlanco) extra.appendChild(enBlanco);
      return;
    }
    if (p.listo) extra.appendChild(h('p', { class: 'g-listo' }, [h('b', { text: 'Listo cuando: ' }), p.listo]));
    if (p.ver) {
      var v = valorDe(p.ver);
      if (v) extra.appendChild(h('div', { class: 'g-ver' }, [h('p', { class: 'g-et', text: 'A la vista: ' + parteDe(p.ver).titulo.toLowerCase() }),
        h('p', { class: 'g-ver-txt', text: v })]));
    }
    if (p.partirDe) {
      var aviso = h('p', { class: 'g-aviso', role: 'status', 'aria-live': 'polite' });
      extra.appendChild(h('div', { class: 'g-partir' }, [h('button', { type: 'button', class: 'btn sec', text: 'Partir de la ' + parteDe(p.partirDe).titulo.replace('Plantilla · ', ''),
        onclick: function () {
          var de = campo(p.partirDe), a = campo(p.partes[0]);
          if (!de || !de.value.trim()) { decir(aviso, 'Primero escribe la ' + parteDe(p.partirDe).titulo.toLowerCase() + '.', true); return; }
          if (a.value.trim() && !window.confirm('Esto reemplaza lo que ya escribiste aquí. ¿Seguir?')) return;
          a.value = de.value;
          a.dispatchEvent(new Event('input', { bubbles: true }));
          a.focus();
          decir(aviso, 'Listo: ahora cambia una sola cosa.');
        } }), aviso]));
    }
    var conPrompt = (p.aula || []).map(function (k) { return (AY.pasos || [])[k]; }).filter(function (pa) { return pa && pa.prompt; });
    if (conPrompt.length) {
      // Las tres jugadas de un paso con IA, en una fila
      var hta0 = HERRAMIENTAS[conPrompt[0].abrir || 'gemini'].nombre;
      extra.appendChild(h('ol', { class: 'g-como', 'aria-label': 'Cómo se hace' }, [
        h('li', { title: 'Copia el prompt y abre ' + hta0 }, [h('b', { text: 'Copia' })]),
        h('li', { title: 'En ' + hta0 + ', cambia lo que está entre [corchetes] por tu caso' }, [h('b', { text: 'Cambia [ ]' })]),
        h('li', { title: 'Pega aquí el resultado y revísalo' }, [h('b', { text: 'Pega y revisa' })])
      ]));
    }
    if (conPrompt.length === 1) extra.appendChild(tarjetaPrompt(conPrompt[0]));
    else if (conPrompt.length > 1) {
      // Dos prompts en un paso: uno a la vez, en orden, para que el panel quepa sin bajar
      var tarjetas = conPrompt.map(tarjetaPrompt);
      var distintas = conPrompt.some(function (pa) { return (pa.abrir || 'gemini') !== (conPrompt[0].abrir || 'gemini'); });
      var pes = h('div', { class: 'g-pes', role: 'tablist', 'aria-label': 'Prompts de este paso' });
      var verPrompt = function (i) {
        tarjetas.forEach(function (t, k) { t.hidden = k !== i; });
        Array.prototype.forEach.call(pes.children, function (b, k) { b.setAttribute('aria-selected', String(k === i)); });
      };
      conPrompt.forEach(function (pa, i) {
        var nombre = (i + 1) + '.º prompt' + (distintas ? ' · ' + HERRAMIENTAS[pa.abrir || 'gemini'].nombre : (i ? ' · ajuste' : ''));
        pes.appendChild(h('button', { type: 'button', role: 'tab', class: 'g-pes-bt', text: nombre, onclick: function () { verPrompt(i); } }));
      });
      extra.appendChild(pes);
      tarjetas.forEach(function (t) { extra.appendChild(t); });
      verPrompt(0);
    }
  }

  /* ---------- Ayuda del paso: una ventana con qué hacer, un ejemplo ficticio y el error común ---------- */
  var dialogo = h('dialog', { class: 'g-dialogo', 'aria-labelledby': 'g-dialogo-t' });
  document.body.appendChild(dialogo);
  function ejemploDe(p) {
    var EJ = AY.ejemplo || {};
    var trozos = [];
    (p.partes || []).forEach(function (pid) {
      if (EJ[pid]) { trozos.push(EJ[pid]); return; }
      // En una tabla, la primera fila del ejemplo
      var fila = Object.keys(EJ).filter(function (k) { return k.indexOf(pid + '.0.') === 0; }).map(function (k) { return EJ[k]; });
      if (fila.length) trozos.push(fila.join(' · '));
    });
    var t = trozos.join('\n\n').replace(/\n{3,}/g, '\n\n');
    return t.length > 420 ? t.slice(0, 400).replace(/\s+\S*$/, '') + '…' : t;
  }
  function abrirAyuda() {
    var p = pasos[actual], a = p.ayuda;
    if (!a) return;
    dialogo.textContent = '';
    var ej = (p.inicio || p.final) ? '' : ejemploDe(p);
    var cerrarBt = h('button', { type: 'button', class: 'btn g-dialogo-ok', text: 'Entendido', onclick: function () { dialogo.close(); } });
    dialogo.appendChild(h('div', { class: 'g-dialogo-c' }, [
      h('div', { class: 'g-dialogo-arriba' }, [
        h('p', { class: 'g-et', text: p.inicio ? 'Antes de empezar' : p.final ? 'Último paso' : 'Paso ' + actual + ' de ' + (total - 2) }),
        h('button', { type: 'button', class: 'g-dialogo-x', 'aria-label': 'Cerrar', text: '×', onclick: function () { dialogo.close(); } })
      ]),
      h('h2', { class: 'g-dialogo-t', id: 'g-dialogo-t', text: p.t }),
      h('ol', { class: 'g-dialogo-haz' }, a.haz.map(function (t) { return h('li', { text: t }); })),
      ej ? h('div', { class: 'g-dialogo-ej' }, [h('p', { class: 'g-et', text: 'Ejemplo ficticio' + (AY.quien ? ' · ' + AY.quien.split(',')[0] : '') }),
        h('p', { class: 'g-dialogo-ej-t', text: ej })]) : null,
      a.ojo ? h('p', { class: 'g-dialogo-ojo' }, [h('b', { text: 'Ojo: ' }), a.ojo]) : null,
      cerrarBt
    ]));
    dialogo.showModal();
    cerrarBt.focus();
  }
  ayudaPaso.addEventListener('click', abrirAyuda);
  dialogo.addEventListener('click', function (e) { if (e.target === dialogo) dialogo.close(); });   // tocar fuera cierra

  /* ---------- Ir a un paso ---------- */
  function fichaDelPaso(n) {
    var pid = (pasos[n].partes || []).filter(function (x) { return fichas[x]; })[0];
    return pid ? fichas[pid] : null;
  }
  function pintarNav() {
    var f = fichaDelPaso(actual);
    anterior.disabled = actual === 0 && !(f && f.actual > 0);
    if (f && f.actual < f.filas.length - 1) siguiente.textContent = 'Siguiente ficha →';
    else siguiente.textContent = actual === total - 2 ? 'Descargar →' : 'Siguiente →';
    siguiente.hidden = actual === total - 1;
  }
  function ir(n, desdeAtras) {
    actual = Math.max(0, Math.min(total - 1, n));
    var p = pasos[actual];
    Array.prototype.forEach.call(document.querySelectorAll('[data-paso]'), function (el) {
      el.classList.toggle('g-activo', el.getAttribute('data-paso') === String(actual));
    });
    chips.forEach(function (b, k) { b.classList.toggle('actual', k === actual); if (k === actual) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current'); });
    Array.prototype.forEach.call(puntos.children, function (s, k) { s.className = k === actual ? 'actual' : ''; });
    contador.textContent = p.inicio ? 'Antes de empezar' : p.final ? 'Último paso' : 'Paso ' + actual + ' de ' + (total - 2);
    titulo.textContent = p.t;
    var sec = (p.partes || []).map(function (pid) { return seccionDe[pid]; }).filter(Boolean)[0];
    seccion.textContent = sec ? 'Va en: ' + sec.toLowerCase() : '';
    seccion.hidden = !sec;
    que.textContent = p.inicio ? 'Escribe tu nombre y tu cargo: van en el archivo. Si no tienes un caso a mano, abre los datos de prueba.'
      : p.final ? (p.que || 'Revisa lo que falta, descarga tu archivo y súbelo en el aula.') : p.que;
    pintarExtra(actual);
    ayudaPaso.hidden = !p.ayuda;
    var f = fichaDelPaso(actual);
    if (f && desdeAtras) verFicha(Object.keys(fichas).filter(function (k) { return fichas[k] === f; })[0], f.filas.length - 1, false);
    pintarNav();
    escenario.scrollTop = 0;
    // En el celular todo va en una columna: al cambiar de paso, se vuelve al comienzo del panel
    if (window.innerWidth <= 900 && arrancado) {
      var y = barra.getBoundingClientRect().top + window.scrollY - 8;
      if (window.scrollY > y) window.scrollTo(0, y);
    }
    // Los recuadros que estaban ocultos se miden de nuevo
    window.dispatchEvent(new Event('resize'));
    try { sessionStorage.setItem('plantillas-paso-' + id, String(actual)); } catch (e) { /* sin almacenamiento */ }
  }
  function avanzar() {
    var f = fichaDelPaso(actual);
    if (f && f.actual < f.filas.length - 1) {
      verFicha(Object.keys(fichas).filter(function (k) { return fichas[k] === f; })[0], f.actual + 1, true);
      return;
    }
    ir(actual + 1);
    titulo.focus({ preventScroll: true });
  }
  function retroceder() {
    var f = fichaDelPaso(actual);
    if (f && f.actual > 0) {
      verFicha(Object.keys(fichas).filter(function (k) { return fichas[k] === f; })[0], f.actual - 1, true);
      return;
    }
    ir(actual - 1, true);
    titulo.focus({ preventScroll: true });
  }
  siguiente.addEventListener('click', avanzar);
  anterior.addEventListener('click', retroceder);
  document.addEventListener('keydown', function (e) {
    if (!document.body.classList.contains('guiado') || dialogo.open) return;
    var t = e.target.tagName;
    if (t === 'TEXTAREA' || t === 'INPUT' || t === 'SELECT' || e.altKey || e.ctrlKey || e.metaKey) return;
    if (e.key === 'ArrowRight') { e.preventDefault(); avanzar(); }
    if (e.key === 'ArrowLeft') { e.preventDefault(); retroceder(); }
  });
  form.addEventListener('input', function () { clearTimeout(form._g); form._g = setTimeout(pintarEstados, 250); });
  form.addEventListener('change', pintarEstados);
  // Cargar el ejemplo, vaciar o traer de otra entrega cambian los campos sin escribir
  if (ayudaEjemplo) ayudaEjemplo.addEventListener('click', function () { setTimeout(pintarEstados, 120); });

  /* ---------- Cuenta regresiva (opcional) ---------- */
  var fin = 0, tic = 0;
  function mmss(s) { return Math.floor(s / 60) + ':' + ('0' + (s % 60)).slice(-2); }
  function pintarReloj() {
    if (!fin) { reloj.textContent = '⏱ ' + MINUTOS + ' min · empezar'; reloj.className = 'g-reloj'; return; }
    var s = Math.max(0, Math.round((fin - Date.now()) / 1000));
    reloj.textContent = s ? '⏱ ' + mmss(s) : '⏱ ¡Tiempo! Descarga lo que tengas';
    reloj.className = 'g-reloj corriendo' + (s <= 120 ? ' poco' : '') + (s === 0 ? ' fin' : '');
    if (!s) clearInterval(tic);
  }
  reloj.addEventListener('click', function () {
    if (fin) { fin = 0; clearInterval(tic); }
    else { fin = Date.now() + MINUTOS * 60000; tic = setInterval(pintarReloj, 1000); }
    pintarReloj();
  });
  pintarReloj();

  /* ---------- El espacio de trabajo ocupa lo que queda de la pantalla ---------- */
  function medir() {
    if (!document.body.classList.contains('guiado') || window.innerWidth <= 900) { espacio.style.removeProperty('--g-alto'); return; }
    var arriba = espacio.getBoundingClientRect().top + window.scrollY;
    espacio.style.setProperty('--g-alto', Math.max(520, window.innerHeight - arriba - 18) + 'px');
  }
  window.addEventListener('resize', function () { clearTimeout(medir._t); medir._t = setTimeout(medir, 120); });

  /* ---------- Guiado o todo en una página ---------- */
  function modo(guiado) {
    document.body.classList.toggle('guiado', guiado);
    // En la página completa, el ejemplo y el paso a paso van antes del formulario, como antes
    if (guiado) escenario.insertBefore(inicio, finalB);
    else { escenario.insertBefore(inicio, form); if (pasoAPaso) escenario.insertBefore(pasoAPaso, form); }
    medir();
    vista.textContent = guiado ? 'Ver todo en una página' : 'Volver al paso a paso';
    try { localStorage.setItem('plantillas-vista', guiado ? 'guiado' : 'todo'); } catch (e) { /* sin almacenamiento */ }
    window.dispatchEvent(new Event('resize'));
  }
  vista.addEventListener('click', function () { modo(!document.body.classList.contains('guiado')); if (document.body.classList.contains('guiado')) ir(actual); });

  var pref = null, guardadoPaso = 0;
  try { pref = localStorage.getItem('plantillas-vista'); guardadoPaso = parseInt(sessionStorage.getItem('plantillas-paso-' + id), 10) || 0; } catch (e) { /* sin almacenamiento */ }
  document.body.setAttribute('data-tipo', ruta.tipo);
  modo(pref !== 'todo');
  ir(guardadoPaso);
  arrancado = true;
  pintarEstados();

  // Para el recorrido de bienvenida (recorrido.js)
  window.GUIA = {
    id: id, entrega: entrega, pasos: pasos, ruta: ruta, minutos: MINUTOS, fichas: fichas,
    ir: function (n) { if (!document.body.classList.contains('guiado')) modo(true); ir(n); },
    actual: function () { return actual; },
    conPrompt: function () {   // el primer paso que trae un prompt
      for (var n = 1; n < total - 1; n++) {
        if ((pasos[n].aula || []).some(function (k) { return ((AY.pasos || [])[k] || {}).prompt; })) return n;
      }
      return -1;
    },
    conFichas: function () {
      for (var n = 1; n < total - 1; n++) { if ((pasos[n].partes || []).some(function (x) { return fichas[x]; })) return n; }
      return -1;
    }
  };
  document.dispatchEvent(new Event('guia-lista'));
})();
