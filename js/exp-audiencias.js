/* =====================================================================
   EXPERIENCIA · Las mismas notas, tres audiencias (M2 · Tema 1 · Redacción y comunicación con IA)
   Al centro, las notas sueltas de Camila sobre la reunión con el Sr. Vera, proveedor de fierro.
   Al elegir quién va a leer (el Sr. Vera, quienes estuvieron o la gerenta), cada nota que ese texto
   usa vuela a su lugar en el correo, la minuta o el informe ejecutivo (las que no usa se van), se
   mueven el registro y el tono, y se numeran las marcas de su género. Abajo, lo que no se agregó.
   En el correo, un interruptor muestra el primer borrador y lo que se cambió.
   Textos tal como están en el curso (repo curso-ia-generativa-laboral): situación y respuesta modelo
   de la «Práctica autoevaluada 1 · Una reunión, tres textos» (actividades/M2-AE1.md); conceptos de
   contenido/M2/M2-AE1.md (P02, P03, P09 e «Ideas clave»). Ejemplo del curso, ficticio.
   Teclas en la lámina: 1 a 3 eligen quién lee · Enter pasa al siguiente · R vuelve a las notas ·
   A alterna primer borrador y versión final (solo en el correo).
   Íconos del sprite que usa este archivo: user, users, briefcase, sticky-note, mail, pen-line,
   clipboard-list, file-text, rotate-ccw, info, shield-check, message-circle.
   ===================================================================== */
(function () {
  'use strict';

  const ico = (n) => `<svg class="i" aria-hidden="true"><use href="#i-${n}"/></svg>`;
  /* un dato de las notas dentro de un texto (vuela desde su nota) */
  const d = (h, t) => `<span class="au-d" data-h="${h}">${t}</span>`;
  /* el número de una marca: en la esquina de un bloque, en el margen (marca que abre la línea)
     o en la línea, antes de la marca (marca a mitad de línea: así no tapa la palabra anterior) */
  const pin = (n, tipo = '') => `<i class="au-pin${tipo ? ` au-pin-${tipo}` : ''}" style="--m:${n}" aria-hidden="true">${n}</i>`;
  /* una marca del género (fucsia), una corrección del primer borrador (frambuesa) y un vacío (ámbar) */
  const m = (n, t, tipo) => `<span class="au-m" style="--m:${n}">${tipo ? pin(n, tipo) : ''}${t}</span>`;
  const x = (n, t, tipo) => `${tipo === 'linea' ? pin(n, 'linea') : ''}<span class="au-m au-x" style="--m:${n}">${tipo && tipo !== 'linea' ? pin(n, tipo) : ''}${t}</span>`;
  const falta = (conPin) => `<span class="au-m au-falta" style="--m:3">${conPin ? pin(3, 'dato') : ''}[FALTA]</span>`;

  /* ---------- Las notas de Camila, tal como están en la situación (una por línea) ---------- */
  const NOTAS = [
    ['h1', 'reunión jueves 21.'],
    ['h2', 'estaban: gerenta de administración, Sr. Vera (proveedor fierro), Camila.'],
    ['h3', '2 entregas atrasadas un día en octubre.'],
    ['h4', 'proveedor cambia horario de despacho a las 8:00.'],
    ['h5', 'Sr. Vera manda calendario de entregas de noviembre.'],
    ['h6', 'Camila actualiza planilla de pedidos.'],
    ['h7', 'revisar de nuevo a fin de mes'],
  ];
  // [giro en grados, sangría en px]: notas sueltas, no un texto
  const SUELTAS = [[-0.6, 0], [0.3, 10], [-0.35, 4], [0.5, 16], [-0.5, 2], [0.35, 12], [-0.25, 6]];

  /* ---------- Las vistas: las notas, los tres textos y el primer borrador del correo ---------- */
  const VISTAS = {
    notas: {
      aud: -1, titulo: 'Notas de Camila', ico: 'sticky-note', registro: -1, tono: -1,
      decl: ['Todavía sin decidir', 'Son notas sueltas: no tienen audiencia, registro ni tono.'],
      chips: [],
      pie: ['chat', 'message-circle', '¿Cómo le escribirías al Sr. Vera? ¿Y a la gerenta? <b>Dilo en el chat antes de elegir.</b>'],
      aviso: 'Notas de Camila, tal como las anotó en la reunión. Siete notas sueltas: son los hechos.',
      hoja: () => `<ol class="au-notas" aria-label="Notas de Camila">${NOTAS.map(([h, t], i) =>
        `<li class="au-nota" style="--i:${i};--r:${SUELTAS[i][0]}deg;--x:${SUELTAS[i][1]}px"><span class="au-nota-tx" data-h="${h}">${t}</span></li>`).join('')}</ol>`,
    },
    correo: {
      aud: 0, titulo: 'Correo', ico: 'mail', registro: 2, tono: 1,
      decl: ['Así lo declara Camila', 'Audiencia: el ejecutivo del proveedor. Registro formal, de usted; tono cordial.'],
      chips: ['Asunto', 'Saludo con dos puntos', 'Cordial y de usted'],
      pie: ['ok', 'shield-check', '<b>No se agregó nada:</b> el jueves 21, las 8:00 y el calendario de noviembre vienen de las notas.'],
      aviso: 'Correo para el Sr. Vera, el proveedor. Registro formal, de usted; tono cordial. Marcas: 1, asunto; 2, saludo con dos puntos; 3, cordial y de usted.',
      hoja: () => `
        <div class="au-asunto au-m au-mb" style="--m:1">${pin(1)}<b>Asunto:</b> Confirmación del nuevo horario de despacho</div>
        <p class="au-p">${m(2, 'Estimado Sr. Vera:', 'margen')}</p>
        <p class="au-p">${m(3, 'Le agradezco', 'margen')} la reunión del ${d('h1', 'jueves 21')}. ${m(3, 'Le confirmo')} lo acordado: los despachos a nuestra obra se harán ${d('h4', 'a las 8:00')}. Quedamos atentos al ${d('h5', 'calendario de entregas de noviembre')} que nos enviará.</p>
        <p class="au-p au-firma">${m(3, 'Saludos cordiales,')}<br>Camila Soto<br>Administración</p>`,
    },
    borrador: {
      aud: 0, titulo: 'Primer borrador', ico: 'pen-line', registro: 2, tono: 1, mal: true,
      decl: ['Lo que pidió Camila', 'Registro formal, de usted; tono cordial; asunto y saludo con dos puntos.'],
      chips: ['Sin asunto', 'Saludo con coma', 'Datos de más', 'Suena a reclamo'],
      pie: ['cambie', 'pen-line', '<b>Qué cambié:</b> puse asunto y el saludo «Estimado Sr. Vera:», quité «a partir del lunes» y «esta semana» porque no estaban en las notas, y saqué la frase de los atrasos para que no sonara a reclamo.'],
      aviso: 'Primer borrador del correo. Lo que cambió: 1, no tenía asunto; 2, saludo con coma; 3, datos que no estaban en las notas; 4, la última frase suena a reclamo.',
      hoja: () => `
        <div class="au-asunto au-vacio au-m au-x au-mb" style="--m:1">${pin(1)}<b>Asunto:</b> <i>(sin asunto)</i></div>
        <p class="au-p">${x(2, 'Hola Sr. Vera,', 'margen')} gracias por la reunión del ${d('h1', 'jueves')}. Como conversamos, ${x(3, 'a partir del lunes', 'linea')} ustedes despacharán ${d('h4', 'a las 8:00')} y nos enviarán el ${d('h5', 'calendario de noviembre')} ${x(3, 'esta semana')}. ${x(4, `A ${d('h7', 'fin de mes')} revisaremos si los ${d('h3', 'atrasos')} se repiten…`, 'linea')}</p>`,
    },
    minuta: {
      aud: 1, titulo: 'Minuta', ico: 'clipboard-list', registro: 1, tono: 0,
      decl: ['Así lo declara Camila', 'Audiencia: quienes estuvieron en la reunión. Registro neutro, tono directo.'],
      chips: ['Datos de la reunión', 'Responsable y fecha', 'Vacíos con [FALTA]'],
      pie: ['ok', 'shield-check', '<b>No se inventó nada:</b> lo que las notas no dicen queda [FALTA] y se pregunta.'],
      aviso: 'Minuta para quienes estuvieron en la reunión. Registro neutro, tono directo. Marcas: 1, datos de la reunión; 2, compromisos con responsable y fecha; 3, cuatro vacíos marcados con FALTA.',
      hoja: () => `
        <p class="au-p au-min-cab au-m au-mb" style="--m:1">${pin(1)}Reunión con el proveedor de fierro · ${d('h1', 'Jueves 21')} · Asistentes: ${d('h2', 'gerenta de administración, Sr. Vera (proveedor de fierro) y Camila Soto')}.</p>
        <p class="au-p"><b>Tema:</b> ${d('h3', 'dos entregas a la obra que llegaron un día tarde en octubre')}.</p>
        <p class="au-p"><b>Acuerdos:</b> el proveedor cambia su ${d('h4', 'horario de despacho a las 8:00')}, y la situación ${d('h7', 'se revisa de nuevo a fin de mes')}.</p>
        <div class="au-tabla-c au-m au-mb" style="--m:2">${pin(2)}<table class="au-tabla">
          <thead><tr><th>Compromiso</th><th>Responsable</th><th>Fecha</th></tr></thead>
          <tbody>
            <tr><td>Despachar a las 8:00</td><td>Sr. Vera (proveedor)</td><td>Desde ${falta(true)}</td></tr>
            <tr><td>Enviar el ${d('h5', 'calendario de entregas de noviembre')}</td><td>Sr. Vera</td><td>${falta()}</td></tr>
            <tr><td>Actualizar la ${d('h6', 'planilla de pedidos')}</td><td>Camila</td><td>${falta()}</td></tr>
            <tr><td>Revisar de nuevo las entregas</td><td>${falta()}</td><td>Fin de mes</td></tr>
          </tbody>
        </table></div>`,
    },
    informe: {
      aud: 2, titulo: 'Informe ejecutivo', ico: 'file-text', registro: 2, tono: 0,
      decl: ['Así lo declara Camila', 'Audiencia: la gerenta, que decide si sigue con el proveedor. Registro formal; tono directo.'],
      chips: ['Resultado primero', 'Por qué importa', 'Recomendación'],
      pie: ['ok', 'shield-check', '<b>No se agregó nada:</b> lo pendiente queda dicho y no hay cifras que no estén en las notas.'],
      aviso: 'Informe ejecutivo para la gerenta. Registro formal; tono directo. Marcas: 1, el resultado primero; 2, por qué importa; 3, la recomendación.',
      hoja: () => `
        <ul class="au-inf">
          <li class="au-inf-1 au-num">${m(1, '<b>Resultado:</b>', 'margen')} el proveedor de fierro se comprometió a ${d('h4', 'despachar a las 8:00')} y a enviar el ${d('h5', 'calendario de entregas de noviembre')}.</li>
          <li class="au-num">${m(2, '<b>Por qué importa:</b>', 'margen')} ${d('h3', 'en octubre, dos entregas llegaron a la obra un día tarde')}.</li>
          <li class="au-num">${m(3, '<b>Recomendación:</b>', 'margen')} seguir con el mismo proveedor en noviembre y confirmar la decisión en la ${d('h7', 'revisión de fin de mes')}, según si cumple el horario y el calendario.</li>
          <li class="au-pend"><b>Pendiente:</b> definir quién hace esa revisión y cuándo llega el calendario.</li>
        </ul>`,
    },
  };

  const AUDIENCIAS = [
    { v: 'correo', quien: 'Sr. Vera, el proveedor', genero: 'Correo', ico: 'user' },
    { v: 'minuta', quien: 'Quienes estuvieron', genero: 'Minuta', ico: 'users' },
    { v: 'informe', quien: 'La gerenta', genero: 'Informe ejecutivo', ico: 'briefcase' },
  ];
  const REGISTROS = ['Informal', 'Neutro', 'Formal'];
  const TONOS = ['Directo', 'Cordial'];
  const ORDEN = ['notas', 'correo', 'minuta', 'informe'];   // Enter recorre este orden

  /* ---------- Tiempos del vuelo (ms) ---------- */
  const VUELO = 860;
  const PASO = 55;          // entre una nota y la siguiente
  const INICIO = 90;

  Experiencias.registrar('audiencias', {
    montar(el, ctx) {
      el.insertAdjacentHTML('beforeend', `
<p class="au-ficticio">${ico('info')}<span>Ejemplo del curso, ficticio</span></p>
<div class="au-raiz">
  <div class="au-izq">
    <div class="au-izq-cab">
      <p class="au-fila-et">Audiencia <span>· quién lee</span></p>
      <button type="button" class="au-volver" aria-pressed="true" aria-label="Volver a las notas">${ico('rotate-ccw')}<span>Notas</span><kbd>R</kbd></button>
    </div>
    <div class="au-auds" role="group" aria-label="Quién va a leer">
      <span class="au-lampara" aria-hidden="true"></span>
      ${AUDIENCIAS.map((a, i) => `<button type="button" class="au-aud" data-v="${a.v}" aria-pressed="false">
        ${ico(a.ico)}
        <span class="au-aud-tx"><span class="au-aud-n">${a.quien}</span><span class="au-aud-g"><span>${a.genero}</span><kbd>${i + 1}</kbd></span></span>
      </button>`).join('')}
    </div>
    <div class="au-decide">
      <p class="au-fila-et">Registro <span>· cuánta formalidad</span></p>
      <div class="au-seg au-seg-3" data-k="registro" aria-hidden="true"><span class="au-pildora"></span>${REGISTROS.map((r) => `<span class="au-op">${r}</span>`).join('')}</div>
      <p class="au-fila-et">Tono <span>· qué actitud</span></p>
      <div class="au-seg au-seg-2" data-k="tono" aria-hidden="true"><span class="au-pildora"></span>${TONOS.map((t) => `<span class="au-op">${t}</span>`).join('')}</div>
      <div class="au-decl"><p class="au-decl-et"></p><p class="au-decl-tx"></p></div>
    </div>
  </div>
  <div class="au-doc">
    <div class="au-barra"><p class="au-barra-tit"></p><p class="au-chips"></p></div>
    <div class="au-cuerpo">
      <div class="au-interruptor" role="group" aria-label="Versión del correo" hidden>
        <button type="button" data-v="borrador" aria-pressed="false">Primer borrador</button>
        <button type="button" data-v="correo" aria-pressed="true">Versión final</button>
        <kbd>A</kbd>
      </div>
    </div>
    <p class="au-pie"></p>
  </div>
  <div class="au-capa" aria-hidden="true"></div>
  <p class="sr au-aviso" aria-live="polite"></p>
</div>`);

      const $ = (s) => el.querySelector(s);
      const raiz = $('.au-raiz');
      const auds = $('.au-auds');
      const lampara = $('.au-lampara');
      const botones = Array.from(el.querySelectorAll('.au-aud'));
      const volver = $('.au-volver');
      const segReg = $('.au-seg[data-k="registro"]');
      const segTono = $('.au-seg[data-k="tono"]');
      const declEt = $('.au-decl-et');
      const declTx = $('.au-decl-tx');
      const barraTit = $('.au-barra-tit');
      const chips = $('.au-chips');
      const cuerpo = $('.au-cuerpo');
      const interruptor = $('.au-interruptor');
      const pie = $('.au-pie');
      const capa = $('.au-capa');
      const aviso = $('.au-aviso');
      ctx.aislar(raiz);

      const st = { v: 'notas', gen: 0, anims: [], tMarcas: 0, tLimpiar: 0 };
      const quieto = () => ctx.reducido();
      const hojaActual = () => cuerpo.querySelector('.au-hoja:not(.au-sale)');

      function crearHoja(v) {
        const h = document.createElement('div');
        h.className = `au-hoja au-h-${v === 'borrador' ? 'correo au-h-borrador' : v}`;
        h.dataset.v = v;
        h.innerHTML = VISTAS[v].hoja();
        return h;
      }

      /* si una hoja no cabe, se achica entera (no debería pasar: es un resguardo) */
      function ajustar(h) {
        h.style.removeProperty('--fit');
        h.classList.remove('au-achicada');
        const alto = cuerpo.clientHeight;
        const necesita = h.scrollHeight;
        if (alto > 0 && necesita > alto + 1) {
          h.style.setProperty('--fit', String(Math.max(0.7, alto / necesita)));
          h.classList.add('au-achicada');
        }
      }

      /* ---------- Controles: quién lee, registro, tono, declaración, barra y pie ---------- */
      function ponerSeg(seg, i) {
        seg.classList.toggle('au-vacio', i < 0);
        if (i >= 0) seg.style.setProperty('--pos', String(i));
        seg.querySelectorAll('.au-op').forEach((o, k) => o.classList.toggle('au-sel', k === i));
      }
      function ponerLampara(i) {
        auds.classList.toggle('au-con', i >= 0);
        if (i < 0) return;
        const b = botones[i];
        lampara.style.setProperty('--y', `${b.offsetTop}px`);
        lampara.style.setProperty('--h', `${b.offsetHeight}px`);
      }
      function pintar(v) {
        const V = VISTAS[v];
        botones.forEach((b, i) => b.setAttribute('aria-pressed', String(i === V.aud)));
        volver.setAttribute('aria-pressed', String(v === 'notas'));
        ponerLampara(V.aud);
        ponerSeg(segReg, V.registro);
        ponerSeg(segTono, V.tono);
        el.querySelector('.au-decide').classList.toggle('au-sin', v === 'notas');
        declEt.textContent = V.decl[0];
        declTx.textContent = V.decl[1];
        barraTit.innerHTML = `<span class="au-barra-ico">${ico(V.ico)}</span><span>${V.titulo}</span>`;
        chips.classList.toggle('au-mal', !!V.mal);
        chips.classList.remove('au-marcas');      // se encienden con las marcas del texto, no antes
        chips.innerHTML = V.chips.map((c, i) => `<span class="au-chip" style="--m:${i + 1}"><i class="au-chip-n">${i + 1}</i>${c}</span>`).join('');
        pie.className = `au-pie au-pie-${V.pie[0]}`;
        pie.innerHTML = `${ico(V.pie[1])}<span>${V.pie[2]}</span>`;
        const enCorreo = v === 'correo' || v === 'borrador';
        interruptor.hidden = !enCorreo;
        interruptor.querySelectorAll('button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.v === v)));
        [barraTit, chips, pie, el.querySelector('.au-decl')].forEach((n) => {
          n.classList.remove('au-cambia');
          if (!quieto()) { void n.offsetWidth; n.classList.add('au-cambia'); }
        });
        aviso.textContent = V.aviso;
      }

      /* ---------- Marcas: se numeran una a una, en el texto y en la barra ---------- */
      function marcar(h) {
        if (!h) return;
        h.classList.remove('au-marcas');
        chips.classList.remove('au-marcas');
        void h.offsetWidth;
        h.classList.add('au-marcas');
        chips.classList.add('au-marcas');
      }

      /* ---------- El vuelo de las notas ---------- */
      function escala() {
        const r = capa.getBoundingClientRect();
        return capa.offsetWidth ? r.width / capa.offsetWidth : 1;
      }
      /* dónde está cada dato: su primer renglón, su caja y su interlineado (en px del escenario) */
      function medir(h, base, k) {
        const mapa = new Map();
        const fit = Number(getComputedStyle(h).getPropertyValue('--fit')) || 1;
        h.querySelectorAll('[data-h]').forEach((e) => {
          const rs = Array.from(e.getClientRects()).filter((q) => q.width > 0);
          if (!rs.length) return;
          const r = rs[0];
          const caja = e.getBoundingClientRect();
          const lh = parseFloat(getComputedStyle(e).lineHeight);
          mapa.set(e.dataset.h, {
            el: e, fit, multi: rs.length > 1,
            x: (r.left - base.left) / k, y: (r.top - base.top) / k, alto: r.height / k,
            bx: (caja.left - base.left) / k, w: caja.width / k,
            lh: Number.isFinite(lh) ? lh * fit : r.height / k,
          });
        });
        return mapa;
      }
      /* la copia que vuela: misma letra y, si el dato llega a dos renglones, el mismo corte de línea
         (al despegar va en un solo renglón: así ningún pedazo queda lejos del resto) */
      function parte(p, llega) {
        const s = document.createElement('span');
        s.className = 'au-v-parte';
        const t = document.createElement('span');
        t.className = 'au-v-tx';
        t.textContent = p.el.textContent;
        s.appendChild(t);
        const cs = getComputedStyle(p.el);
        s.style.fontFamily = cs.fontFamily;
        s.style.fontWeight = cs.fontWeight;
        s.style.fontStyle = cs.fontStyle;
        s.style.fontSize = `${parseFloat(cs.fontSize) * p.fit}px`;
        s.style.letterSpacing = cs.letterSpacing;
        s.style.lineHeight = `${p.lh}px`;
        s.style.top = `${-(p.lh - p.alto) / 2}px`;
        if (p.multi && llega) {
          s.style.whiteSpace = 'normal';
          s.style.width = `${p.w + 2}px`;
          s.style.left = `${p.bx - p.x}px`;
          s.style.textIndent = `${p.x - p.bx}px`;
        }
        return s;
      }
      function volar(s, t, i, gen) {
        const c = document.createElement('span');
        c.className = 'au-vuela';
        const arco = document.createElement('span');
        arco.className = 'au-arco';
        const a = parte(s, false);
        const b = parte(t, true);
        arco.append(a, b);
        c.append(arco);
        capa.appendChild(c);
        const op = { duration: VUELO, delay: INICIO + i * PASO, fill: 'both' };
        const alto = Math.min(46, 16 + Math.abs(t.y - s.y) * 0.12);
        st.anims.push(
          c.animate([{ transform: `translate(${s.x}px,${s.y}px)` }, { transform: `translate(${t.x}px,${t.y}px)` }],
            Object.assign({ easing: 'cubic-bezier(.55,0,.25,1)' }, op)),
          arco.animate([{ transform: 'translateY(0)', easing: 'cubic-bezier(.2,.6,.4,1)' },
            { transform: `translateY(${-alto}px)`, offset: 0.45, easing: 'cubic-bezier(.6,0,.8,.4)' },
            { transform: 'translateY(0)' }], op),
          a.animate([{ opacity: 1 }, { opacity: 1, offset: 0.35 }, { opacity: 0, offset: 0.72 }, { opacity: 0 }], op),
          b.animate([{ opacity: 0 }, { opacity: 0, offset: 0.35 }, { opacity: 1, offset: 0.72 }, { opacity: 1 }], op),
        );
        const vuelo = st.anims[st.anims.length - 4];
        vuelo.onfinish = () => {
          if (gen !== st.gen) return;
          t.el.classList.remove('au-espera');
          const f = c.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 220, fill: 'forwards' });
          st.anims.push(f);
          f.onfinish = () => c.remove();
        };
      }

      /* deja todo en su sitio si una transición quedó a medias */
      function terminar() {
        clearTimeout(st.tMarcas);
        clearTimeout(st.tLimpiar);
        st.anims.forEach((a) => { try { a.cancel(); } catch (err) { /* ya terminó */ } });
        st.anims = [];
        capa.textContent = '';
        cuerpo.querySelectorAll('.au-hoja.au-sale').forEach((h) => h.remove());
        const h = hojaActual();
        if (h) {
          h.classList.remove('au-entra', 'au-escribe');
          h.querySelectorAll('.au-espera, .au-aparece').forEach((e) => e.classList.remove('au-espera', 'au-aparece'));
          return h;
        }
        return null;
      }

      function ir(v) {
        if (!VISTAS[v]) return;
        const vieja = terminar();
        if (vieja && vieja.dataset.v === v) {          // la misma: vuelve a numerar las marcas
          st.v = v;
          pintar(v);
          marcar(vieja);
          return;
        }
        const gen = ++st.gen;
        st.v = v;
        const k = escala();
        const base = capa.getBoundingClientRect();
        const desde = vieja && !quieto() ? medir(vieja, base, k) : null;
        pintar(v);
        const nueva = crearHoja(v);
        cuerpo.insertBefore(nueva, interruptor);
        ajustar(nueva);
        if (!desde) {
          if (vieja) vieja.remove();
          marcar(nueva);
          return;
        }
        const hacia = medir(nueva, base, k);
        let n = 0;
        hacia.forEach((t, h) => {
          const s = desde.get(h);
          if (!s) { t.el.classList.add('au-aparece'); return; }   // dato que el texto anterior no usaba
          s.el.classList.add('au-levanta');
          t.el.classList.add('au-espera');
          volar(s, t, n, gen);
          n += 1;
        });
        // las notas que este texto no usa se van
        desde.forEach((s, h) => { if (!hacia.has(h)) (s.el.closest('.au-nota') || s.el).classList.add('au-fuera'); });
        vieja.classList.add('au-sale');
        nueva.classList.add('au-entra');
        const fin = INICIO + Math.max(0, n - 1) * PASO + VUELO;
        st.tLimpiar = setTimeout(() => { if (gen === st.gen) vieja.remove(); }, 700);
        st.tMarcas = setTimeout(() => { if (gen === st.gen) marcar(nueva); }, fin + 120);
      }

      function siguiente() {
        const v = st.v === 'borrador' ? 'correo' : st.v;
        ir(ORDEN[(ORDEN.indexOf(v) + 1) % ORDEN.length]);
      }
      function alternar() {
        if (st.v === 'correo') { ir('borrador'); return true; }
        if (st.v === 'borrador') { ir('correo'); return true; }
        return false;
      }

      /* ---------- Clics ---------- */
      raiz.addEventListener('click', (e) => {
        const t = e.target;
        if (!t || !t.closest) return;
        const b = t.closest('.au-aud');
        if (b) { ir(b.dataset.v); return; }
        if (t.closest('.au-volver')) { ir('notas'); return; }
        const s = t.closest('.au-interruptor button');
        if (s) ir(s.dataset.v);
      });

      // las notas de partida
      const inicial = crearHoja('notas');
      cuerpo.insertBefore(inicial, interruptor);
      pintar('notas');
      ajustar(inicial);
      marcar(inicial);

      ctx.acciones = {
        ir, siguiente, alternar,
        actual: () => st.v,
        // al llegar a la lámina: las notas se escriben de nuevo, o el texto vuelve a numerar sus marcas
        llegar() {
          const h = terminar();
          ponerLampara(VISTAS[st.v].aud);
          if (!h) return;
          if (quieto()) { marcar(h); return; }
          if (st.v === 'notas') {
            h.classList.remove('au-escribe');
            void h.offsetWidth;
            h.classList.add('au-escribe');
          }
          marcar(h);
        },
        // al salir: nada queda a medio vuelo
        parar() {
          const h = terminar();
          if (h) marcar(h);
        },
      };
    },
    entrar(el, ctx) { if (ctx.acciones) ctx.acciones.llegar(); },
    salir(el, ctx) { if (ctx.acciones) ctx.acciones.parar(); },
    tecla(e, el, ctx) {
      const a = ctx.acciones;
      if (!a) return false;
      // con el índice de láminas o una ventana abierta, las teclas son del motor
      const indice = document.getElementById('indice');
      if ((indice && !indice.hidden) || document.querySelector('dialog[open]')) return false;
      const k = e.key.length === 1 ? e.key.toLowerCase() : e.key;
      const mias = ['1', '2', '3', 'Enter', 'r'];
      if (e.repeat && (mias.includes(k) || (k === 'a' && /^(correo|borrador)$/.test(a.actual())))) return true;
      if (k === '1' || k === '2' || k === '3') { a.ir(AUDIENCIAS[Number(k) - 1].v); return true; }
      if (k === 'Enter') { a.siguiente(); return true; }
      if (k === 'r') { a.ir('notas'); return true; }
      if (k === 'a') return a.alternar();
      return false;
    },
  });
})();
