/* =====================================================================
   Las ocho entregas del taller 2 (módulos 2 y 3): textos y partes de cada
   plantilla. De aquí salen el formulario en línea, el Word y el PDF que se
   descargan (y la planilla de la entrega del tema 4 del módulo 2).

   Son las mismas partes de hacer_plantillas.py (las plantillas en blanco
   entrega-m2-1.docx … y entrega-m2-4.xlsx). Si cambias un texto aquí,
   cámbialo también allá.

   Cada entrega: id (el de su archivo: entrega-m2-1.html), módulo, tema y
   nombre del tema en el aula, título (el de su práctica evaluada), bajada,
   partes y aviso final. Opcionales:
   - paginas: 1 (por defecto), 2 (el aula pide de 1 a 2) o 'dos' (una
              página antes de las láminas y otra después).
   - formato: 'planilla' si se entrega una planilla .xlsx (planilla.js) en
              vez de Word o PDF.
   - copiar:  botones que copian partes para pegarlas en otra herramienta.
   - cierre:  textos propios para la sección de descarga.

   Tipos de parte:
   - caja:    un recuadro de texto. alto = alto mínimo del recuadro en cm.
              guia = texto gris que se ve mientras está vacío. lineas =
              [mínimo, máximo] de líneas que pide el aula (se cuentan en el
              ancho del archivo). comoTexto: la celda de la planilla guarda
              lo escrito como texto (una fórmula no se calcula).
              resultado: en la planilla, agrega la celda donde se aplica.
   - tabla:   columnas con encabezado y ancho en cm; una fila por elemento
              de «filas». En la columna con rotulo:true va el nombre de la
              fila (Arreglo 1, Hallazgo 1…); con prefijo:true, el nombre de
              la fila va delante de la respuesta (1., 2.); con opciones, se
              elige de una lista; con enlace:true, se espera un enlace; guia
              es el texto gris del recuadro en línea. sinEncabezado: la
              tabla no lleva fila de encabezados. Una fila opcional:true que
              queda vacía no sale en el archivo.
              En el celular cada fila se ve como tarjeta: su título es el
              rótulo, el nombre o el título de la fila.
   - seccion: un título que agrupa las partes que siguen (solo en línea);
              con salto:true, en el archivo lo que sigue parte en una
              página nueva.
   - planilla: la tabla de prueba que se llena en la planilla .xlsx.
   Una parte con soloEnLinea:true ayuda a armar la entrega, pero no va en
   el archivo.
   ===================================================================== */
(function () {
  'use strict';

  var CURSO = 'IA generativa para entornos laborales';
  var DATOS = 'cambia nombres, RUT, montos y documentos por datos inventados.';
  var EN_EL_AULA = 'en «Entrega y revisión docente» de su tema.';
  var GUIA_PLANTILLA = 'ROL: …    TAREA: …    RESTRICCIONES (técnica 1): …    EJEMPLOS (técnica 2): …    ' +
    'DATOS: [lo que cambia cada vez]';

  function filas(nombre, cuantas, opcionalesDesde) {
    var out = [];
    for (var i = 1; i <= cuantas; i++) {
      var f = { rotulo: nombre + ' ' + i };
      if (opcionalesDesde && i >= opcionalesDesde) f.opcional = true;
      out.push(f);
    }
    return out;
  }
  function numeradas(nombre, cuantas, opcionalesDesde) {
    return filas(nombre, cuantas, opcionalesDesde).map(function (f, i) {
      var g = { rotulo: (i + 1) + '.', nombre: f.rotulo };
      if (f.opcional) g.opcional = true;
      return g;
    });
  }

  window.PLANTILLAS = {
    taller: 'Taller 2',
    aula: 'formacion.empoderatech.com',
    /* La tarea «Entrega y revisión docente» de cada tema en el aula (curso 2), para ir directo a subir el archivo */
    tareas: { 'm2-1': 325, 'm2-2': 326, 'm2-3': 327, 'm2-4': 328, 'm3-1': 329, 'm3-2': 330, 'm3-3': 331, 'm3-4': 332 },
    enlaceEntrega: function (id) {
      return 'https://formacion.empoderatech.com/mod/assign/view.php?id=' + this.tareas[id] + '&action=editsubmission';
    },
    avisoWeb: 'Antes de subir: cambia nombres, RUT, montos y documentos por datos inventados. ' +
      'Con datos reales, la entrega queda en 0 puntos y se reenvía.',
    modulos: [
      { n: 2, nombre: 'Comunicación y redacción profesional' },
      { n: 3, nombre: 'Investigación y análisis de información' }
    ],
    entregas: [
      /* ---------------- Módulo 2 ---------------- */
      {
        id: 'm2-1', modulo: 2, tema: 1, temaNombre: 'Redacción y comunicación con IA',
        titulo: 'Un texto de tu semana, revisado antes de enviarlo',
        archivo: 'Texto-revisado',
        bajada: 'Tu texto de esta semana (un correo, una minuta o un informe) en su versión final, con arriba para ' +
          'quién es y abajo dos líneas: el tono y el registro que ajustaste, y lo que corregiste.',
        partes: [
          { tipo: 'caja', id: 'para-quien', alto: 0.9, titulo: 'Para quién es',
            nota: 'quién lo va a leer, y si es un correo, una minuta o un informe' },
          { tipo: 'caja', id: 'texto', alto: 13.4, titulo: 'Tu texto, en su versión final',
            nota: 'el objetivo en las primeras líneas y cada dato igual a tus apuntes' },
          { tipo: 'caja', id: 'tono', alto: 0.9, titulo: 'El tono y el registro que ajustaste',
            nota: 'una línea: cómo suena y si va de usted o de tú' },
          { tipo: 'caja', id: 'corregiste', alto: 0.9, titulo: 'Lo que corregiste',
            nota: 'una línea: por ejemplo, un dato que agregó la IA' }
        ],
        aviso: DATOS + ' Una página, en PDF o Word, ' + EN_EL_AULA + ' No subas los borradores.'
      },
      {
        id: 'm2-2', modulo: 2, tema: 2, temaNombre: 'Prompting avanzado para textos',
        titulo: 'Tu plantilla, versión 1 y versión 2',
        archivo: 'Plantilla-version-1-y-2',
        paginas: 2,
        bajada: 'Tu plantilla para un texto que repites en tu trabajo, en versión 1 y versión 2, con 2 técnicas ' +
          'marcadas (ejemplos, restricciones o encadenamiento de pasos), y el texto que generó cada versión.',
        partes: [
          { tipo: 'caja', id: 'texto-base', alto: 1.6, soloEnLinea: true, titulo: 'El texto que repites',
            nota: 'tu punto de partida: qué texto es y a quién va; sobre él armas tu plantilla' },
          { tipo: 'caja', id: 'version-1', alto: 4.6, guia: GUIA_PLANTILLA, titulo: 'Plantilla · versión 1',
            nota: 'secciones separadas, corchetes en lo que cambia y el nombre de cada técnica donde la usaste' },
          { tipo: 'caja', id: 'texto-1', alto: 3.7, titulo: 'Texto que generó la versión 1',
            nota: 'en un chat nuevo, con datos inventados' },
          { tipo: 'caja', id: 'version-2', alto: 4.6, guia: GUIA_PLANTILLA, titulo: 'Plantilla · versión 2',
            nota: 'cambia una sola cosa de la versión 1 y deja marcadas las 2 técnicas' },
          { tipo: 'caja', id: 'texto-2', alto: 3.7, titulo: 'Texto que generó la versión 2',
            nota: 'en un chat nuevo y con los mismos datos: misma estructura, mismo tono y los datos pedidos' }
        ],
        aviso: DATOS + ' De 1 a 2 páginas, en PDF o Word, ' + EN_EL_AULA
      },
      {
        id: 'm2-3', modulo: 2, tema: 3, temaNombre: 'Presentaciones con IA',
        titulo: 'Depura una presentación de tu trabajo',
        archivo: 'Paginas-de-tu-presentacion',
        paginas: 'dos',
        bajada: 'Tus 6 láminas las armas en Google Slides o Gamma Free. Aquí preparas lo que va antes y después de ' +
          'ellas en tu PDF: tu mensaje clave y tu audiencia, y tu nota de depuración.',
        partes: [
          { tipo: 'seccion', titulo: 'Página antes de tu primera lámina', nota: 'va primero en tu PDF' },
          { tipo: 'caja', id: 'audiencia', alto: 1.6, titulo: 'Audiencia',
            nota: 'quién va a ver tu presentación y qué le importa' },
          { tipo: 'caja', id: 'mensaje', alto: 1.6, titulo: 'Mensaje clave',
            nota: 'una oración con verbo que afirme algo; cada lámina debe apoyarlo' },
          { tipo: 'tabla', id: 'esquema', alto: 0.9, soloEnLinea: true, titulo: 'Esquema de tus 6 láminas',
            nota: 'una idea por lámina y un título que diga su conclusión; la última dice qué le pides a tu audiencia',
            columnas: [
              { encabezado: '', ancho: 2.4, rotulo: true },
              { encabezado: 'Título de la lámina', ancho: 15.1 }
            ],
            filas: filas('Lámina', 6) },
          { tipo: 'seccion', salto: true, titulo: 'Página después de tu última lámina', nota: 'va al final de tu PDF' },
          { tipo: 'tabla', id: 'depuracion', alto: 2.6, titulo: 'Nota de depuración',
            nota: '3 cosas que arreglaste de lo que generó la IA, como un párrafo que pasaste a viñetas o una cifra sin respaldo que borraste',
            columnas: [
              { encabezado: '', ancho: 2.4, rotulo: true },
              { encabezado: 'Lo que había', ancho: 7.55 },
              { encabezado: 'Lo que hice', ancho: 7.55 }
            ],
            filas: filas('Arreglo', 3) }
        ],
        copiar: [
          { id: 'copiar-esquema', texto: 'Copiar el esquema', partes: ['esquema'], junto: 'esquema',
            listo: 'Copiaste el esquema: pégalo en Google Slides o en Gamma para armar tus láminas.' },
          { id: 'copiar-inicio', texto: 'Copiar para la primera lámina', partes: ['audiencia', 'mensaje'],
            listo: 'Copiaste tu audiencia y tu mensaje clave: pégalos en la primera lámina de tu presentación.' },
          { id: 'copiar-cierre', texto: 'Copiar para la última lámina', partes: ['depuracion'], conTitulo: true,
            listo: 'Copiaste tu nota de depuración: pégala en la última lámina de tu presentación.' }
        ],
        cierre: {
          titulo: 'Lleva estas páginas a tu PDF',
          pasos: [
            'En tu presentación, agrega una lámina al comienzo y otra al final.',
            'Copia aquí tu audiencia y tu mensaje clave y pégalos en la primera; copia tu nota de depuración y pégala ' +
              'en la última. Usa letra de 18 puntos o más.',
            'Exporta todo junto a un solo PDF: en Google Slides, Archivo › Descargar › Documento PDF; en Gamma, ' +
              'usa la opción de exportar a PDF.'
          ],
          descargas: '¿Prefieres unir archivos PDF por tu cuenta? Descarga estas dos páginas y ponlas antes y ' +
            'después de tus láminas.'
        },
        subir: 'Adjunta tu PDF: un solo archivo con la página de tu mensaje clave y tu audiencia, tus 6 láminas ' +
          'y tu nota de depuración.',
        aviso: DATOS + ' Va todo en un solo PDF: la página del mensaje clave antes de tus 6 láminas y esta nota ' +
          'después de ellas, ' + EN_EL_AULA
      },
      {
        id: 'm2-4', modulo: 2, tema: 4, temaNombre: 'Planillas de cálculo con IA',
        titulo: 'Una fórmula para tu planilla, comprobada',
        archivo: 'Formula-comprobada',
        // Planilla guiada en Google Sheets (hacer_planilla_m24.py, subida a Drive y compartida como Lector): /copy hace una copia por estudiante
        sheets: 'https://docs.google.com/spreadsheets/d/1SzZPeHDX4PWd4d15oZO0bh268-KPdVvLstMFSEnNjUs/copy',
        formato: 'planilla',
        bajada: 'Una planilla con una tabla de prueba de datos inventados y, en la misma hoja, tu pregunta, tu ' +
          'comprobación a mano, la fórmula que propuso la IA y el error que encontraste o corregiste.',
        partes: [
          { tipo: 'caja', id: 'pregunta', alto: 0.9, titulo: 'Tu pregunta',
            nota: 'en una línea: algo que hoy respondes a mano, como cuánto suma un tipo de gasto o cuántas unidades quedan' },
          { tipo: 'planilla', id: 'tabla-prueba', columnas: 6, filas: 8, titulo: 'Tabla de prueba',
            nota: 'de 5 a 8 filas, con tus columnas y datos inventados' },
          { tipo: 'caja', id: 'a-mano', alto: 1.2, titulo: 'Tu comprobación a mano',
            nota: 'el resultado que calculaste antes de pedir la fórmula, y cómo lo sacaste' },
          { tipo: 'caja', id: 'formula', alto: 0.9, comoTexto: true, resultado: true, titulo: 'La fórmula que propuso la IA',
            nota: 'tal como te la dio; al pedirla, dile el programa, el separador, qué hay en cada columna, desde qué fila y en qué celda va' },
          { tipo: 'tabla', id: 'error', alto: 1.2, sinEncabezado: true, titulo: 'El error que encontraste o corregiste',
            nota: 'cambia un dato y mira si el resultado cambia como esperabas, o lee la fórmula en una celda copiada; ' +
              'si no hallas ninguno, quita los signos $, copia la fórmula y corrige lo que cambió',
            columnas: [
              { encabezado: '', ancho: 4, rotulo: true },
              { encabezado: '', ancho: 13.5 }
            ],
            filas: [{ rotulo: 'Qué estaba mal' }, { rotulo: 'Cómo lo detectaste' }, { rotulo: 'Qué cambiaste' }] }
        ],
        cierre: {
          titulo: 'Descarga tu planilla',
          caminos: [
            { titulo: 'Con Excel', texto: 'Abre la planilla, llena la tabla de prueba y aplica la fórmula en la celda ' +
              'de resultado. Guárdala como .xlsx y súbela.' },
            { titulo: 'Con Hojas de cálculo de Google', texto: 'Sube la planilla a tu Google Drive y ábrela con Hojas de ' +
              'cálculo de Google, o arma la misma hoja desde cero. Luego, en «Compartir», cambia el acceso general de ' +
              '«Restringido» a cualquier persona con el enlace, como lector, y copia el enlace. Pruébalo en una ventana ' +
              'de incógnito: debe abrir sin pedir acceso.' }
          ]
        },
        subir: 'Adjunta tu planilla .xlsx, o pega en el cuadro de texto el enlace de tu hoja de cálculo.',
        aviso: 'usa solo datos inventados, sin nombres, RUT, montos ni documentos reales. Sube esta planilla .xlsx, ' +
          'o el enlace de tu hoja abierto a cualquier persona con el enlace, ' + EN_EL_AULA
      },

      /* ---------------- Módulo 3 ---------------- */
      {
        id: 'm3-1', modulo: 3, tema: 1, temaNombre: 'Herramientas de IA para investigar',
        titulo: 'Una pregunta real de tu cargo',
        archivo: 'Pregunta-real-de-tu-cargo',
        bajada: 'Una pregunta real de tu cargo, convertida en dos preguntas específicas sobre un problema de tu ' +
          'sector, y una tabla con 4 fuentes halladas con 2 herramientas de IA, con su cita.',
        partes: [
          { tipo: 'caja', id: 'pregunta', alto: 1.3, titulo: 'Tu pregunta real',
            nota: 'sobre un problema de tu sector: algo que te conviene averiguar para tu trabajo' },
          { tipo: 'tabla', id: 'especificas', alto: 1.2, sinEncabezado: true, titulo: 'Dos preguntas específicas',
            nota: 'que acoten el tema, el lugar o el período y se respondan buscando información',
            columnas: [
              { encabezado: '', ancho: 2.6, rotulo: true },
              { encabezado: '', ancho: 14.9 }
            ],
            filas: filas('Pregunta', 2) },
          { tipo: 'tabla', id: 'fuentes', alto: 2.4, titulo: 'Cuatro fuentes, con su cita',
            nota: 'halladas con 2 herramientas de IA distintas; anota la página de origen, no la herramienta',
            columnas: [
              { encabezado: 'Título', ancho: 4.4, prefijo: true },
              { encabezado: 'Quién la publica', ancho: 3.3 },
              { encabezado: 'Fecha', ancho: 2 },
              { encabezado: 'Enlace', ancho: 4.6, enlace: true },
              { encabezado: 'Herramienta de IA', ancho: 3.2 }
            ],
            filas: numeradas('Fuente', 4) }
        ],
        aviso: DATOS + ' Una página, en PDF o Word, ' + EN_EL_AULA + ' Abre cada fuente antes de anotarla.'
      },
      {
        id: 'm3-2', modulo: 3, tema: 2, temaNombre: 'Recopilar, validar y sintetizar',
        titulo: 'Contrasta lo que levantaste en tu trabajo',
        archivo: 'Fuentes-contrastadas',
        bajada: 'Una tabla con 3 fuentes sobre un tema de tu trabajo, evaluadas por autoría, fecha y respaldo, y ' +
          'una síntesis de 5 a 8 líneas solo con lo que quedó respaldado.',
        partes: [
          { tipo: 'caja', id: 'pregunta', alto: 1, soloEnLinea: true, titulo: 'La pregunta que contrastas',
            nota: 'un tema o problema de tu trabajo; te ayuda a enfocar la síntesis' },
          { tipo: 'tabla', id: 'fuentes', alto: 3, titulo: 'Tres fuentes evaluadas',
            nota: 'en cada aspecto, el dato y tu juicio; la confiabilidad debe calzar con lo que anotaste',
            columnas: [
              { encabezado: 'Fuente: título y enlace', ancho: 4.6, prefijo: true, guia: 'Título    https://…' },
              { encabezado: 'Autoría: quién la escribe', ancho: 3.4 },
              { encabezado: 'Fecha', ancho: 2.4 },
              { encabezado: 'Respaldo: en qué se apoya', ancho: 4.4 },
              { encabezado: 'Confiabilidad', ancho: 2.7, opciones: ['Alta', 'Media', 'Baja'], vacio: 'Alta · media · baja' }
            ],
            filas: numeradas('Fuente', 3) },
          { tipo: 'caja', id: 'sintesis', alto: 3.6, lineas: [5, 8], titulo: 'Síntesis de lo respaldado',
            nota: 'de 5 a 8 líneas, por ideas: en qué coinciden o difieren las fuentes, con la fuente de cada afirmación entre paréntesis' }
        ],
        aviso: DATOS + ' Una página, en PDF o Word, ' + EN_EL_AULA
      },
      {
        id: 'm3-3', modulo: 3, tema: 3, temaNombre: 'Organizar y presentar información',
        titulo: 'Un informe breve para tu jefatura',
        archivo: 'Informe-breve',
        paginas: 2,
        bajada: 'Un informe de 1 a 2 páginas sobre un tema o problema de tu trabajo, con sus cuatro partes en ' +
          'orden: mensajes clave, hallazgos con su cita, recomendaciones y referencias.',
        partes: [
          { tipo: 'tabla', id: 'mensajes', alto: 1, sinEncabezado: true, titulo: 'Mensajes clave',
            nota: 'uno por hallazgo: una frase completa que diga el resultado, no solo el tema',
            columnas: [
              { encabezado: '', ancho: 2.6, rotulo: true },
              { encabezado: 'Mensaje clave', ancho: 14.9 }
            ],
            filas: filas('Hallazgo', 3, 3) },
          { tipo: 'tabla', id: 'hallazgos', alto: 2.6, sinEncabezado: true, titulo: 'Hallazgos',
            nota: 'lo que encontraste en las fuentes, con su cita en el texto, como (Autor, año)',
            columnas: [
              { encabezado: '', ancho: 2.6, rotulo: true },
              { encabezado: 'Lo que encontraste', ancho: 14.9 }
            ],
            filas: filas('Hallazgo', 3, 3) },
          { tipo: 'tabla', id: 'recomendaciones', alto: 1.5, titulo: 'Recomendaciones',
            nota: 'al menos 2, que salgan de tus hallazgos',
            columnas: [
              { encabezado: 'Qué hacer', ancho: 8.2, prefijo: true },
              { encabezado: 'Quién', ancho: 3.4 },
              { encabezado: 'Cuándo', ancho: 3.4 },
              { encabezado: 'Sale del hallazgo', ancho: 2.5 }
            ],
            filas: numeradas('Recomendación', 3, 3) },
          { tipo: 'caja', id: 'referencias', alto: 3, guia: 'Autor. (año). Título. Sitio o editorial. https://…',
            titulo: 'Referencias',
            nota: 'en APA 7, todas las que citaste; un texto de IA se cita como chat de IA generativa' }
        ],
        aviso: DATOS + ' De 1 a 2 páginas, en PDF o Word, ' + EN_EL_AULA
      },
      {
        id: 'm3-4', modulo: 3, tema: 4, temaNombre: 'Análisis crítico y privacidad',
        titulo: 'El mapa de la información de tu cargo',
        archivo: 'Mapa-de-la-informacion',
        bajada: 'Una tabla con 5 tipos de información de tu cargo, su sensibilidad y si puede entrar a una ' +
          'herramienta de IA, una respuesta de IA evaluada y una práctica de uso seguro.',
        partes: [
          { tipo: 'tabla', id: 'tipos', alto: 1.25, titulo: 'Cinco tipos de información de tu cargo',
            nota: 'con nombres concretos, como «planilla de despachos», sin copiar su contenido',
            columnas: [
              { encabezado: 'Tipo de información', ancho: 3.9, prefijo: true },
              { encabezado: 'Nivel', ancho: 3, opciones: ['Público', 'Interno', 'Confidencial'],
                vacio: 'Público · interno · confidencial' },
              { encabezado: 'Datos personales o sensibles', ancho: 3.1 },
              { encabezado: '¿Puede entrar a una IA gratuita?', ancho: 2.8 },
              { encabezado: 'Por qué: la regla que aplicas', ancho: 4.7 }
            ],
            filas: numeradas('Tipo', 5) },
          { tipo: 'tabla', id: 'respuesta', alto: 1.2, sinEncabezado: true, titulo: 'Una respuesta de IA evaluada',
            nota: 'pídele una respuesta breve sobre una tarea de tu cargo, sin datos reales',
            columnas: [
              { encabezado: '', ancho: 3.6, rotulo: true },
              { encabezado: '', ancho: 13.9 }
            ],
            filas: [
              { rotulo: 'Lo que pediste y a qué IA', alto: 1.2 },
              { rotulo: 'La respuesta', alto: 3 },
              { rotulo: 'Un dato que comprobaste y su fuente', alto: 1.3 },
              { rotulo: 'Un error, sesgo o riesgo', alto: 1.3 }
            ] },
          { tipo: 'caja', id: 'practica', alto: 1.3, titulo: 'Tu práctica de uso seguro',
            nota: 'concreta: por ejemplo, cambiar nombres por roles o apagar el uso de tus chats para entrenar' }
        ],
        aviso: DATOS + ' Una página, en PDF o Word, ' + EN_EL_AULA + ' Anota el nombre de cada tipo de información, no su contenido.'
      }
    ]
  };

  /* Lo que se repite en cada entrega: la línea de arriba del archivo y dónde se sube */
  window.PLANTILLAS.entregas.forEach(function (e) {
    e.cabecera = window.PLANTILLAS.taller + ' · Módulo ' + e.modulo + ' · Tema ' + e.tema + ' · ' + CURSO;
    if (!e.subir) {
      e.subir = 'Adjunta tu PDF o Word (' + (e.paginas === 2 ? 'de 1 a 2 páginas' : 'una página') + ').';
    }
  });
})();
