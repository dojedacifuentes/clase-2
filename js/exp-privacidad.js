/* =====================================================================
   EXPERIENCIA · ¿Puede entrar a la IA? (módulo 3, tema 4 «Análisis crítico y privacidad»)
   Un mazo de 8 tarjetas con tipos de información de Camila, Andrés y Rosa (personajes ficticios
   del curso) y tres cajas: Público, Interno y Confidencial. El relator muestra una tarjeta, el chat
   vota en qué caja va y si puede entrar a una herramienta de IA gratuita, y con otro Enter la
   tarjeta vuela a su caja y aparecen su nivel, sus datos personales o sensibles, la decisión y la
   regla. Si el relator registra el voto del chat (1 a 3 o clic en una caja) y no calza, la tarjeta
   rebota en esa caja y se va a la correcta. Al vaciar el mazo: la regla del curso, cuatro prácticas
   de uso seguro y la entrega del tema.
   Contenido: curso-ia-generativa-laboral, contenido/M3/M3-AE4.md (P07, P08, P09, P13, P14, P15,
   P16 e «Ideas clave») y actividades/M3-AE4.md (práctica autoevaluada 1 y práctica evaluada
   «El mapa de la información de tu cargo»). Niveles: INCIBE (2018). Dato personal y dato
   sensible (la salud): Ley 19.628. Ajuste de actividad de Gemini: Google (2026), con la redacción
   del curso (P16). Las tarjetas son casos ficticios armados para la clase.
   Teclas en la lámina: Enter muestra o clasifica la tarjeta y pasa a la siguiente · 1 a 3
   clasifican en Público, Interno o Confidencial lo que votó el chat · R reinicia · Esc cierra una
   tarjeta reabierta. Un clic en una tarjeta ya clasificada vuelve a mostrar su decisión.
   Íconos del sprite que usa este archivo: globe, building-2, lock, clock, truck, clipboard-list,
   mail, tags, calendar-check, scale, banknote, circle-check, eye-off, circle-x, id-card,
   shield-alert, shield-check, message-circle, arrow-right, rotate-ccw, users, hand, file-text,
   settings, upload.
   ===================================================================== */
(function () {
  'use strict';

  /* ---------- Las tres cajas (niveles de acceso, INCIBE) ---------- */
  const NIVELES = {
    publico: { k: '1', t: 'Público', sub: 'Lo puede ver cualquiera', ico: 'globe' },
    interno: { k: '2', t: 'Interno', sub: 'Solo la empresa', ico: 'building-2' },
    confidencial: { k: '3', t: 'Confidencial', sub: 'Solo algunas personas', ico: 'lock' },
  };
  const ORDEN = ['publico', 'interno', 'confidencial'];
  const DECISION = {
    entra: { t: 'Entra', ico: 'circle-check' },
    sin: { t: 'Solo sin datos o anonimizada', ico: 'eye-off' },
    no: { t: 'No entra', ico: 'circle-x' },
  };
  const DATOS = {
    personal: { t: 'Dato personal', ico: 'id-card' },
    sensible: { t: 'Dato sensible', ico: 'shield-alert' },
  };
  const LUGAR = { Camila: 'constructora', 'Andrés': 'bodega', Rosa: 'centro médico' };

  /* ---------- El mazo: tipos de información, no su contenido (casos ficticios) ----------
     Cada decisión aplica el criterio del curso (P13 y P14) a una herramienta de IA gratuita
     que la empresa no autorizó. */
  const CARTAS = [
    { quien: 'Rosa', ico: 'clock', t: 'Horario de atención del centro médico', corto: 'Horario de atención',
      d: 'Publicado en la web del centro', nivel: 'publico', datos: null, dec: 'entra',
      regla: 'Es público: ya lo puede ver cualquiera.',
      salida: 'Puedes pedirle un aviso con ese horario.' },
    { quien: 'Andrés', ico: 'truck', t: 'Planilla de despachos de la semana', corto: 'Planilla de despachos',
      d: 'Productos, cantidades y fechas, sin clientes', nivel: 'interno', datos: null, dec: 'sin',
      regla: 'Es interna: entra solo sin detalles que identifiquen a la empresa.',
      salida: 'O úsala en una herramienta que la empresa autorizó.' },
    { quien: 'Rosa', ico: 'clipboard-list', t: 'Ficha clínica de un paciente', corto: 'Ficha clínica',
      d: 'Nombre, diagnóstico y tratamiento', nivel: 'confidencial', datos: 'sensible', de: 'salud del paciente', dec: 'no',
      regla: 'La salud es un dato sensible: no entra a una herramienta que la empresa no autorizó.',
      salida: 'Ni con el nombre tapado: el resto puede identificar al paciente.' },
    { quien: 'Camila', ico: 'mail', t: 'Correo de un proveedor', corto: 'Correo de un proveedor',
      d: 'Trabaja por su cuenta: trae su RUT y su teléfono', nivel: 'interno', datos: 'personal', de: 'del proveedor', dec: 'sin',
      regla: 'Su RUT y su teléfono son datos personales: no pegues datos de terceros.',
      salida: 'Pide la respuesta sin sus datos y agrégalos tú después.' },
    { quien: 'Andrés', ico: 'tags', t: 'Lista de precios negociada con un cliente', corto: 'Precios negociados',
      d: 'Solo la ven Andrés, su jefatura y el área comercial', nivel: 'confidencial', datos: null, dec: 'no',
      regla: 'Es confidencial: no entra a una herramienta que la empresa no autorizó.',
      salida: 'Pide solo la fórmula y aplícala tú en la planilla.' },
    { quien: 'Rosa', ico: 'calendar-check', t: 'Plantilla de correo para recordar horas', corto: 'Plantilla de recordatorio',
      d: 'Con espacios en blanco, sin datos de pacientes ni del centro', nivel: 'interno', datos: null, dec: 'entra',
      regla: 'Es interna, pero no trae datos de nadie ni del centro: puede entrar.',
      salida: 'Rosa completa los datos después, en el sistema del centro.' },
    { quien: 'Andrés', ico: 'scale', t: 'Una ley publicada en la BCN', corto: 'Ley publicada en la BCN',
      d: 'Para pedirle un resumen en palabras simples', nivel: 'publico', datos: null, dec: 'entra',
      regla: 'Es pública: está en el sitio de la Biblioteca del Congreso Nacional.',
      salida: 'Igual revisa el resumen contra el texto de la ley.' },
    { quien: 'Camila', ico: 'banknote', t: 'Remuneraciones del equipo de la obra', corto: 'Remuneraciones',
      d: 'Nombre, RUT y sueldo de cada trabajador', nivel: 'confidencial', datos: 'personal', de: 'de cada trabajador', dec: 'no',
      regla: 'Son confidenciales y traen datos personales: no entran.',
      salida: 'Pide la fórmula con datos inventados, sin pegar la planilla.' },
  ];
  const N = CARTAS.length;

  const ROBO = 640;          // ms: la tarjeta sale del mazo y se da vuelta
  const VUELO = 980;         // ms: vuela derecho a su caja
  const VUELO_REBOTE = 1800; // ms: pasa por la caja que votó el chat, rebota y sigue a la suya
  const ATERRIZA = 0.84;     // en qué parte del vuelo entra a la caja

  const esc = (t) => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
  const ico = (n, cls = '') => `<svg class="i${cls ? ` ${cls}` : ''}" aria-hidden="true"><use href="#i-${n}"/></svg>`;
  const ava = (quien) => `<span class="pv-ava" aria-hidden="true">${quien.charAt(0)}</span>`;
  const minus = (s) => s.charAt(0).toLowerCase() + s.slice(1);

  function textoDatos(c) {
    return c.datos ? `${minus(DATOS[c.datos].t)}, ${c.de}` : 'sin datos personales';
  }

  /* ---------- Plantillas ---------- */
  function htmlInicio() {
    return `<div class="pv-inicio">
      <p class="pv-ini-t">${N} tipos de información de Camila, Andrés y Rosa</p>
      <p class="pv-ini-d">Para cada uno, vota en el chat: <b>¿en qué caja va?</b> y <b>¿puede entrar a una herramienta de IA gratuita que su empresa no autorizó?</b></p>
      <ul class="pv-quienes">${Object.keys(LUGAR).map((q) => `<li>${ava(q)}<span><b>${q}</b> · ${LUGAR[q]}</span></li>`).join('')}</ul>
      <div class="pv-ini-pie">
        <button type="button" class="btn-inst primario pv-btn-sig">Mostrar la primera tarjeta <kbd>Enter</kbd></button>
        <p class="pv-nota">Personajes y casos ficticios, armados para la clase.</p>
      </div>
    </div>`;
  }

  function htmlCarta(c, i) {
    return `<button type="button" class="pv-carta" data-i="${i}" aria-label="${esc(`Clasificar: ${c.t} (Enter)`)}">
      <span class="pv-cara">
        <span class="pv-c-top">${ava(c.quien)}<span class="pv-c-quien"><b>${c.quien}</b> · ${LUGAR[c.quien]}</span><span class="pv-c-ico">${ico(c.ico)}</span></span>
        <span class="pv-c-t">${esc(c.t)}</span>
        <span class="pv-c-d">${esc(c.d)}</span>
      </span>
      <span class="pv-dorso-carta" aria-hidden="true"><span>?</span></span>
    </button>`;
  }

  function htmlVotando(i) {
    const c = CARTAS[i];
    return `<div class="pv-votando">
      ${htmlCarta(c, i)}
      <div class="pv-voto">
        <p class="pv-voto-et">${ico('message-circle')}Vota en el chat</p>
        <div class="pv-q">
          <p class="pv-q-t"><span class="pv-q-n">1</span>¿En qué caja va?</p>
          <p class="pv-q-ops">${ORDEN.map((n) => `<span class="pv-op pv-${n}"><kbd>${NIVELES[n].k}</kbd>${NIVELES[n].t}</span>`).join('')}</p>
        </div>
        <div class="pv-q">
          <p class="pv-q-t"><span class="pv-q-n">2</span>¿Puede entrar a una IA gratuita?</p>
          <p class="pv-q-ops"><span class="pv-op pv-entra">Sí</span><span class="pv-op pv-sin">Solo sin datos</span><span class="pv-op pv-no">No</span></p>
        </div>
        <div class="pv-voto-pie">
          <p class="pv-nota">Las dos respuestas en un mensaje: el número y sí, no o sin datos.</p>
          <button type="button" class="btn-inst primario pv-btn-clasif">Clasificar <kbd>Enter</kbd></button>
        </div>
      </div>
    </div>`;
  }

  function htmlVeredicto(i, st) {
    const c = CARTAS[i];
    const n = NIVELES[c.nivel];
    const dec = DECISION[c.dec];
    const voto = st.votos[i];
    let lineaVoto = '';
    if (voto) {
      const calza = voto === c.nivel;
      lineaVoto = `<p class="pv-ver-voto ${calza ? 'pv-ok' : 'pv-mal'}">${ico(calza ? 'circle-check' : 'circle-x')}<span>El chat votó <b>${NIVELES[voto].t}</b>: ${calza ? '¡calza!' : 'no calza'}</span></p>`;
    }
    const ultima = st.i === N - 1;
    let botones;
    if (st.fase === 'resumen') {
      botones = `<button type="button" class="btn-inst primario pv-btn-volver">Volver al resumen <kbd>Enter</kbd></button>`;
    } else {
      const otra = st.ver !== null && st.ver !== st.i;
      botones = `${otra ? '<button type="button" class="btn-inst pv-btn-volver">Volver <kbd>Esc</kbd></button>' : ''}
        <button type="button" class="btn-inst primario pv-btn-sig">${ultima ? 'Ver el resumen' : 'Siguiente tarjeta'} <kbd>Enter</kbd></button>`;
    }
    return `<div class="pv-ver pv-${c.nivel}">
      <div class="pv-ver-dec pv-${c.dec}">
        <p class="pv-ver-dec-et">¿Entra a una IA gratuita?</p>
        ${ico(dec.ico, 'pv-ver-dec-ico')}
        <p class="pv-ver-dec-t">${dec.t}</p>
      </div>
      <div class="pv-ver-cuerpo">
        <p class="pv-ver-cab"><span class="pv-ver-doc">${ico(c.ico)}<span>${esc(c.t)}</span></span><span class="pv-ver-quien">${ava(c.quien)}${c.quien}</span></p>
        <p class="pv-ver-tags">
          <span class="pv-nivel pv-${c.nivel}">${ico(n.ico)}${n.t}</span>
          ${c.datos
    ? `<span class="pv-dato pv-${c.datos}">${ico(DATOS[c.datos].ico)}${DATOS[c.datos].t} · ${c.de}</span>`
    : '<span class="pv-dato pv-ninguno">Sin datos personales</span>'}
        </p>
        <p class="pv-ver-regla">${esc(c.regla)}</p>
        <p class="pv-ver-salida">${ico('arrow-right')}<span>${esc(c.salida)}</span></p>
        <div class="pv-ver-pie">${lineaVoto}<span class="pv-ver-btns">${botones}</span></div>
      </div>
    </div>`;
  }

  function htmlResumen() {
    return `<div class="pv-res">
      <section class="pv-res-regla">
        <p class="pv-res-et">${ico('shield-check')}La regla del curso</p>
        <p class="pv-res-frase">Lo confidencial y lo sensible no entran a una herramienta que la empresa no autorizó.</p>
        <p class="pv-res-manda">Si tu empresa tiene reglas propias, esas mandan.</p>
        <p class="pv-res-entrega">${ico('upload')}<span><b>Tu entrega:</b> este mapa, con 5 tipos de información de tu cargo.</span></p>
      </section>
      <section class="pv-res-uso">
        <p class="pv-res-et">Uso seguro</p>
        <ul class="pv-practicas">
          <li>${ico('users')}<p><b>Anonimiza:</b> cambia los nombres por roles, como «Cliente A» o «Paciente 1».</p></li>
          <li>${ico('hand')}<p><b>No pegues datos de terceros:</b> ni de clientes ni de pacientes.</p></li>
          <li>${ico('file-text')}<p><b>Pide solo una plantilla,</b> con espacios en blanco, y complétala tú.</p></li>
          <li>${ico('settings')}<p><b>Ajusta la privacidad:</b> en Gemini, apaga el ajuste de actividad («Guardar actividad» o «Conservar la actividad», según la traducción) o usa conversaciones temporales, para que tus chats no se usen para mejorar el servicio.</p></li>
        </ul>
      </section>
    </div>`;
  }

  function htmlChip(i, nueva) {
    const c = CARTAS[i];
    const dec = DECISION[c.dec];
    return `<li><button type="button" class="pv-chip pv-${c.dec}${nueva ? ' pv-nueva' : ''}" data-i="${i}" aria-pressed="false" title="${esc(`${c.t} · ${dec.t}`)}">
      ${ico(dec.ico)}<span class="pv-chip-t">${esc(c.corto)}</span><span class="sr">: ${dec.t}. Ver su decisión</span></button></li>`;
  }

  function plantilla() {
    return `
<div class="pv-herr">
  <p class="pv-prog"><span class="pv-prog-n">0 de ${N}</span><span class="pv-pips" aria-hidden="true">${CARTAS.map(() => '<i></i>').join('')}</span></p>
  <button type="button" class="btn-inst pv-reset" aria-label="Reiniciar el mazo (tecla R)" title="Reiniciar el mazo (R)">${ico('rotate-ccw')}<kbd>R</kbd></button>
</div>
<div class="pv">
  <div class="pv-mesa">
    <button type="button" class="pv-mazo"><span class="pv-pila"></span><span class="pv-mazo-t"></span></button>
    <div class="pv-escena"></div>
  </div>
  <div class="pv-cajas">
    ${ORDEN.map((n) => `<div class="pv-caja pv-${n}" data-nivel="${n}">
      <span class="pv-ranura" aria-hidden="true"></span>
      <button type="button" class="pv-caja-cab" aria-disabled="true">
        <kbd>${NIVELES[n].k}</kbd>
        <span class="pv-caja-nom">${NIVELES[n].t}</span>
        <span class="pv-caja-sub">${NIVELES[n].sub}</span>
        <span class="pv-caja-ico">${ico(NIVELES[n].ico)}</span>
      </button>
      <ul class="pv-caja-lista" aria-label="Tarjetas en ${NIVELES[n].t}"></ul>
    </div>`).join('')}
  </div>
  <p class="sr pv-aviso" aria-live="polite"></p>
</div>`;
  }

  Experiencias.registrar('privacidad', {
    montar(el, ctx) {
      el.insertAdjacentHTML('beforeend', plantilla());
      const $ = (s) => el.querySelector(s);
      const raiz = $('.pv');
      const escena = $('.pv-escena');
      const mazo = $('.pv-mazo');
      const pila = $('.pv-pila');
      const mazoT = $('.pv-mazo-t');
      const aviso = $('.pv-aviso');
      const progN = $('.pv-prog-n');
      const pips = Array.from(el.querySelectorAll('.pv-pips i'));
      const cajas = Object.fromEntries(Array.from(el.querySelectorAll('.pv-caja')).map((c) => [c.dataset.nivel, c]));
      ctx.aislar(raiz);

      const nuevo = () => ({ fase: 'inicio', i: -1, hechas: [], votos: {}, ver: null, ocupado: false, pasos: [], anims: [] });
      let st = nuevo();
      const quieto = () => ctx.reducido();

      /* ---------- Tiempos: todo lo pendiente se puede adelantar de una vez (Enter, salir, R) ---------- */
      function programar(ms, fn) {
        const p = { fn };
        p.id = setTimeout(() => {
          const k = st.pasos.indexOf(p);
          if (k >= 0) st.pasos.splice(k, 1);
          fn();
        }, ms);
        st.pasos.push(p);
      }
      function apurar() {
        const pend = st.pasos;
        st.pasos = [];
        pend.forEach((p) => clearTimeout(p.id));
        pend.forEach((p) => p.fn());
        st.anims.forEach((a) => { try { a.finish(); } catch (err) { /* ya terminó */ } });
        st.anims = [];
        raiz.querySelectorAll('.pv-vuelo, .pv-pop').forEach((n) => n.remove());
        ORDEN.forEach((n) => cajas[n].classList.remove('pv-recibe', 'pv-rechaza'));
        st.ocupado = false;
      }
      function reanimar(nodo, clase, ms) {
        nodo.classList.remove(clase);
        void nodo.offsetWidth;
        nodo.classList.add(clase);
        programar(ms, () => nodo.classList.remove(clase));
      }

      /* posición de un nodo dentro de .pv, en px del escenario de 1280 × 720 (sin la escala de la pantalla) */
      function rectRel(nodo) {
        const b = raiz.getBoundingClientRect();
        const r = nodo.getBoundingClientRect();
        const k = b.width / (raiz.offsetWidth || 1) || 1;
        return { x: (r.left - b.left) / k, y: (r.top - b.top) / k, w: r.width / k, h: r.height / k };
      }

      function avisar(t) { aviso.textContent = t; }
      function verActual() {
        if (st.ver !== null) return st.ver;
        return st.fase === 'revelado' ? st.i : null;
      }
      function textoVeredicto(i) {
        const c = CARTAS[i];
        const voto = st.votos[i];
        const pre = voto ? `El chat votó ${NIVELES[voto].t}: ${voto === c.nivel ? 'calza' : 'no calza'}. ` : '';
        return `${pre}${c.t}: ${minus(NIVELES[c.nivel].t)}, ${textoDatos(c)}. ${DECISION[c.dec].t}. ${c.regla} ${c.salida}`;
      }

      /* ---------- Pintar ---------- */
      function pintarEscena(animar) {
        escena.classList.remove('pv-sale');
        const v = verActual();
        let html;
        if (v !== null) html = htmlVeredicto(v, st);
        else if (st.fase === 'inicio') html = htmlInicio();
        else if (st.fase === 'votando') html = htmlVotando(st.i);
        else html = htmlResumen();
        escena.innerHTML = html;
        raiz.classList.toggle('pv-fin', st.fase === 'resumen');
        if (animar && !quieto() && escena.firstElementChild) escena.firstElementChild.classList.add('pv-anima');
      }
      function pintarMazo() {
        const quedan = st.fase === 'inicio' ? N : Math.max(0, N - st.i - 1);
        const capas = Math.min(quedan, 5);
        pila.innerHTML = Array.from({ length: capas }, (_, k) => `<i class="pv-dorso${k === capas - 1 ? ' pv-tope' : ''}" style="--n:${k}">${k === capas - 1 ? '<span>?</span>' : ''}</i>`).join('');
        pila.classList.toggle('pv-vacia', !quedan);
        mazoT.innerHTML = quedan ? `Quedan <b>${quedan}</b>` : 'Mazo vacío';
        const puede = quedan > 0 && (st.fase === 'inicio' || st.fase === 'revelado');
        mazo.setAttribute('aria-disabled', String(!puede));
        mazo.classList.toggle('pv-espera', !puede);
        mazo.setAttribute('aria-label', quedan
          ? `Mazo: quedan ${quedan} tarjetas.${puede ? ' Mostrar la siguiente (Enter)' : ''}`
          : 'Mazo vacío');
      }
      function pintarCajas(nueva = -1) {
        const v = verActual();
        const votando = st.fase === 'votando';
        ORDEN.forEach((n) => {
          const caja = cajas[n];
          const lista = caja.querySelector('.pv-caja-lista');
          const idx = st.hechas.filter((i) => CARTAS[i].nivel === n);
          lista.innerHTML = idx.map((i) => htmlChip(i, i === nueva)).join('');
          lista.querySelectorAll('.pv-chip').forEach((b) => {
            b.setAttribute('aria-pressed', String(Number(b.dataset.i) === v));
          });
          caja.classList.toggle('pv-elegible', votando);
          const cab = caja.querySelector('.pv-caja-cab');
          cab.setAttribute('aria-disabled', String(!votando));
          cab.setAttribute('aria-label', votando
            ? `Clasificar en ${NIVELES[n].t}: ${minus(NIVELES[n].sub)} (tecla ${NIVELES[n].k})`
            : `Caja ${NIVELES[n].t}: ${minus(NIVELES[n].sub)}. ${idx.length} tarjetas`);
        });
        if (nueva >= 0) programar(700, () => raiz.querySelectorAll('.pv-chip.pv-nueva').forEach((b) => b.classList.remove('pv-nueva')));
      }
      function pintarHerr() {
        progN.textContent = `${st.hechas.length} de ${N}`;
        pips.forEach((p, i) => {
          const hecha = st.hechas.includes(i);
          p.className = hecha ? `pv-hecha pv-${CARTAS[i].nivel}` : '';
          if (st.fase === 'votando' && st.i === i) p.classList.add('pv-actual');
        });
      }
      function pintarTodo(animar) {
        pintarEscena(animar);
        pintarMazo();
        pintarCajas();
        pintarHerr();
      }

      /* ---------- Mostrar una tarjeta: sale del mazo y se da vuelta ---------- */
      function mostrar(i) {
        apurar();
        const tope = pila.querySelector('.pv-tope');
        const r0 = tope ? rectRel(tope) : null;
        st.fase = 'votando';
        st.i = i;
        st.ver = null;
        pintarTodo(true);
        const c = CARTAS[i];
        avisar(`Tarjeta ${i + 1} de ${N}: ${c.t}, de ${c.quien}. ${c.d}. Vota en el chat: ¿en qué caja va y puede entrar a una IA gratuita?`);
        const carta = escena.querySelector('.pv-carta');
        if (!r0 || !carta || quieto()) return;
        const r1 = rectRel(carta);
        const dx = r0.x + r0.w / 2 - (r1.x + r1.w / 2);
        const dy = r0.y + r0.h / 2 - (r1.y + r1.h / 2);
        const s = r0.w / r1.w;
        st.ocupado = 'robo';
        st.anims.push(carta.animate([
          { transform: `translate(${dx}px, ${dy}px) scale(${s}) perspective(1400px) rotateY(180deg)` },
          { offset: 0.55, transform: `translate(${dx * 0.3}px, ${dy * 0.3 - 26}px) scale(${(s + 1) / 2}) perspective(1400px) rotateY(80deg)` },
          { transform: 'translate(0px, 0px) scale(1) perspective(1400px) rotateY(0deg)' },
        ], { duration: ROBO, easing: 'cubic-bezier(.25,.7,.25,1)' }));
        programar(ROBO, () => { st.ocupado = false; });
      }

      /* ---------- Clasificar: la tarjeta vuela a su caja (y si el voto no calza, rebota antes) ---------- */
      function pop(caja, ok) {
        const p = document.createElement('span');
        p.className = `pv-pop ${ok ? 'pv-ok' : 'pv-mal'}`;
        p.setAttribute('aria-hidden', 'true');
        p.innerHTML = `${ico(ok ? 'circle-check' : 'circle-x')}${ok ? '¡Calza!' : 'No calza'}`;
        caja.appendChild(p);
        programar(1400, () => p.remove());
      }
      function aterrizar(i, voto, animado) {
        const c = CARTAS[i];
        const caja = cajas[c.nivel];
        pintarEscena(true);
        pintarCajas(animado ? i : -1);
        pintarMazo();
        pintarHerr();
        if (animado && !quieto()) {
          reanimar(caja, 'pv-recibe', 900);
          if (voto === c.nivel) pop(caja, true);
        }
        avisar(textoVeredicto(i));
      }
      function clasificar(voto) {
        if (st.fase !== 'votando') return false;
        apurar();
        const i = st.i;
        const c = CARTAS[i];
        st.fase = 'revelado';
        st.hechas.push(i);
        if (voto) st.votos[i] = voto; else delete st.votos[i];
        st.ver = null;
        const carta = escena.querySelector('.pv-carta');
        const destino = cajas[c.nivel];
        const errada = voto && voto !== c.nivel ? cajas[voto] : null;
        if (!carta || quieto()) { aterrizar(i, voto, false); return true; }

        const a = rectRel(carta);
        const v = carta.cloneNode(true);
        v.classList.add('pv-vuelo');
        v.removeAttribute('aria-label');
        v.setAttribute('aria-hidden', 'true');
        v.tabIndex = -1;
        Object.assign(v.style, { left: `${a.x}px`, top: `${a.y}px`, width: `${a.w}px`, height: `${a.h}px` });
        raiz.appendChild(v);
        carta.style.visibility = 'hidden';
        escena.classList.add('pv-sale');

        const hacia = (caja) => {
          const r = rectRel(caja.querySelector('.pv-ranura'));
          return { dx: r.x + r.w / 2 - (a.x + a.w / 2), dy: r.y + r.h / 2 - (a.y + a.h / 2), s: Math.max(0.26, Math.min(0.5, r.w / a.w)) };
        };
        const C = hacia(destino);
        const t = (dx, dy, rot, s) => `translate(${dx}px, ${dy}px) rotate(${rot}deg) scale(${s})`;
        let frames;
        let dur;
        if (errada) {
          const W = hacia(errada);
          dur = VUELO_REBOTE;
          frames = [
            { transform: t(0, 0, 0, 1) },
            { offset: 0.12, transform: t(W.dx * 0.05, -20, -4, 1.03) },
            { offset: 0.38, transform: t(W.dx, W.dy - 46, 3, W.s) },
            { offset: 0.44, transform: t(W.dx - 12, W.dy - 40, -6, W.s) },
            { offset: 0.5, transform: t(W.dx + 12, W.dy - 40, 6, W.s) },
            { offset: 0.56, transform: t(W.dx, W.dy - 46, 0, W.s) },
            { offset: 0.7, transform: t((W.dx + C.dx) / 2, Math.min(W.dy, C.dy) - 120, -5, C.s * 1.12) },
            { offset: 0.9, transform: t(C.dx, C.dy - 34, 2, C.s), opacity: 1 },
            { transform: t(C.dx, C.dy + 12, 0, C.s * 0.9), opacity: 0 },
          ];
          programar(dur * 0.4, () => { reanimar(errada, 'pv-rechaza', 700); pop(errada, false); });
        } else {
          dur = VUELO;
          frames = [
            { transform: t(0, 0, 0, 1) },
            { offset: 0.2, transform: t(C.dx * 0.06, -20, -4, 1.03) },
            { offset: 0.82, transform: t(C.dx, C.dy - 34, 3, C.s), opacity: 1 },
            { transform: t(C.dx, C.dy + 12, 0, C.s * 0.9), opacity: 0 },
          ];
        }
        st.ocupado = 'vuelo';
        st.anims.push(v.animate(frames, { duration: dur, easing: 'cubic-bezier(.45,.05,.3,1)', fill: 'forwards' }));
        programar(dur * ATERRIZA, () => { st.ocupado = false; aterrizar(i, voto, true); });
        programar(dur + 30, () => v.remove());
        return true;
      }

      /* ---------- Resumen, revisar una tarjeta clasificada y reiniciar ---------- */
      function resumen() {
        apurar();
        st.fase = 'resumen';
        st.ver = null;
        pintarTodo(true);
        avisar('Resumen. La regla del curso: lo confidencial y lo sensible no entran a una herramienta que la empresa no autorizó; si tu empresa tiene reglas propias, esas mandan. Uso seguro: anonimiza con roles, no pegues datos de terceros, pide solo una plantilla y, en Gemini, apaga el ajuste de actividad o usa conversaciones temporales, para que tus chats no se usen para mejorar el servicio.');
      }
      function revisar(i) {
        if (st.fase !== 'revelado' && st.fase !== 'resumen') return;
        apurar();
        if (verActual() === i) {
          if (st.fase !== 'resumen') return;
          st.ver = null;   // en el resumen, otro clic en la misma tarjeta vuelve al resumen
        } else {
          st.ver = st.fase === 'revelado' && i === st.i ? null : i;
        }
        pintarEscena(true);
        pintarCajas();
        avisar(st.ver === null && st.fase === 'resumen' ? 'Resumen.' : textoVeredicto(i));
      }
      function cerrarRevision() {
        if (st.ver === null) return false;
        apurar();
        st.ver = null;
        pintarEscena(true);
        pintarCajas();
        avisar(st.fase === 'resumen' ? 'Resumen.' : textoVeredicto(st.i));
        return true;
      }
      function siguiente() {
        if (st.ocupado === 'vuelo') { apurar(); return; }
        if (st.ocupado === 'robo') return;     // un Enter doble no clasifica antes de que vote el chat
        if (st.fase === 'inicio') mostrar(0);
        else if (st.fase === 'votando') clasificar(null);
        else if (st.fase === 'revelado') { if (st.i < N - 1) mostrar(st.i + 1); else resumen(); }
        else if (st.fase === 'resumen') cerrarRevision();
      }
      function votar(nivel) {
        if (st.fase !== 'votando' || !NIVELES[nivel]) return false;
        if (st.ocupado === 'vuelo') return true;
        return clasificar(nivel);
      }
      function reiniciar() {
        apurar();
        st = nuevo();
        pintarTodo(true);
        avisar(`Mazo reiniciado: ${N} tarjetas. Enter muestra la primera.`);
      }

      /* ---------- Clics ---------- */
      raiz.addEventListener('click', (e) => {
        const t = e.target;
        if (!t || !t.closest) return;
        const b = t.closest('button');
        if (b && e.detail) b.blur();     // con el mouse, el foco no se queda en el botón: Enter sigue siendo «siguiente»
        if (t.closest('.pv-mazo')) { if (!mazo.classList.contains('pv-espera')) siguiente(); return; }
        if (t.closest('.pv-carta')) { if (st.fase === 'votando' && !st.ocupado) clasificar(null); return; }
        if (t.closest('.pv-btn-clasif')) { if (!st.ocupado) clasificar(null); return; }
        if (t.closest('.pv-btn-volver')) { cerrarRevision(); return; }
        if (t.closest('.pv-btn-sig')) { siguiente(); return; }
        const caja = t.closest('.pv-caja');
        if (!caja) return;
        if (st.fase === 'votando') { votar(caja.dataset.nivel); return; }
        const chip = t.closest('.pv-chip');
        if (chip) revisar(Number(chip.dataset.i));
      });
      const btnReset = $('.pv-reset');
      btnReset.addEventListener('click', (e) => { if (e.detail) btnReset.blur(); reiniciar(); });

      ctx.acciones = {
        siguiente,
        votar,
        reiniciar,
        escape: cerrarRevision,
        pausar: apurar,
        llegar() {
          raiz.classList.remove('pv-llega');
          if (quieto()) return;
          void raiz.offsetWidth;
          raiz.classList.add('pv-llega');
          programar(1200, () => raiz.classList.remove('pv-llega'));
        },
      };
      pintarTodo(false);
    },
    entrar(el, ctx) { if (ctx.acciones) ctx.acciones.llegar(); },
    salir(el, ctx) { if (ctx.acciones) ctx.acciones.pausar(); },
    tecla(e, el, ctx) {
      const a = ctx.acciones;
      if (!a) return false;
      // con el índice de láminas o una ventana abierta, las teclas son del motor
      const indice = document.getElementById('indice');
      if ((indice && !indice.hidden) || document.querySelector('dialog[open]')) return false;
      const k = e.key.length === 1 ? e.key.toLowerCase() : e.key;
      if (k === 'Enter') {
        const t = e.target;
        // un botón de la lámina que tiene el foco del teclado (Tab) se activa con Enter, como cualquier botón
        if (t && t.closest && t.closest('button') && el.contains(t)) return false;
        if (!e.repeat) a.siguiente();
        return true;
      }
      if (k === '1' || k === '2' || k === '3') return a.votar(ORDEN[Number(k) - 1]);
      if (k === 'r') { if (!e.repeat) a.reiniciar(); return true; }
      if (k === 'Escape') return a.escape();
      return false;
    },
  });
})();
