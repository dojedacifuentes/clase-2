/* =====================================================================
   EXPERIENCIA · Depura la lámina (Módulo 2 · Tema 3 · Presentaciones con IA)
   Prepara la entrega «Depura una presentación de tu trabajo» (actividades/M2-AE3.md): seis
   láminas y una nota de depuración con 3 arreglos, cada uno con lo que había y lo que se hizo.
   Al centro, la lámina 5 de Camila (personaje ficticio) como podría venir en un primer borrador:
   ejemplo ficticio, armado para la clase con los problemas de las pantallas P06, P11 y P12 del
   tema (título-tema, párrafo en letra chica, [FALTA DATO], viñeta que no apoya el mensaje,
   imagen que solo decora y una cifra sin respaldo). No lo generó ninguna herramienta.
   El público los busca en el chat. Un clic en un problema (o su número) lo marca, la lámina se
   corrige en vivo y la «Nota de depuración» anota lo que había y lo que hice.
   El mensaje clave, la audiencia y la versión depurada (título 5 y sus viñetas) siguen la
   respuesta modelo de la práctica autoevaluada 1 del tema; los 12 proveedores son un dato
   ficticio que Camila consigue preguntando en Compras, para mostrar cómo se resuelve un
   [FALTA DATO] sin inventar.
   Teclas en la lámina: 1 a 6 marcan ese problema (si ya está, lo destacan) · Enter marca el
   siguiente · A alterna Antes y Después · R reinicia.
   Íconos del sprite que usa este archivo: arrow-right, message-circle, notebook-pen, rotate-ccw, upload.
   ===================================================================== */
(function () {
  'use strict';

  /* ---------- Los seis problemas, en el orden en que se leen en la lámina ---------- */
  const PROBLEMAS = [
    { n: 1, que: 'título genérico',
      habia: '«Implementación y beneficios»: un tema.', hice: 'Puse la conclusión como título.' },
    { n: 2, que: 'párrafo en letra chica',
      habia: 'Un párrafo de 7 líneas, en letra de 12.', hice: 'Lo pasé a 3 viñetas, en letra de 20.' },
    { n: 3, que: '[FALTA DATO] sin resolver',
      habia: '«[FALTA DATO] proveedores», sin resolver.', hice: 'Lo pregunté en Compras: son 12.' },
    { n: 4, que: 'viñeta que no apoya el mensaje',
      habia: '«La transformación digital es clave…»', hice: 'La borré: no apoya el mensaje.' },
    { n: 5, que: 'imagen que solo decora',
      habia: 'Una imagen de edificios que solo decora.', hice: 'La cambié por factura y guía juntas.' },
    { n: 6, que: 'cifra sin respaldo',
      habia: '«10 h de ahorro al mes», sin respaldo.', hice: 'La borré: no tengo cómo medirla.' },
  ];
  const TOTAL = PROBLEMAS.length;
  const T_MARCA = 650;   // ms que se ve marcado lo que había antes de que entre lo corregido

  const PARRAFO = [
    'La implementación de esta iniciativa requiere enviar una comunicación formal a cada uno de los ',
    ' proveedores, informando la nueva exigencia, e incorporar una línea adicional en las órdenes de compra. '
      + 'De esta manera, se optimizarán los tiempos del proceso de registro y se fortalecerá la relación con '
      + 'los proveedores, en línea con las mejores prácticas de gestión documental.',
  ];
  const PIE = {
    chat: ['message-circle', '¿Qué depurarías? Escríbelo en el chat.'],
    entrega: ['upload', 'En tu entrega: 3 arreglos como estos.'],
  };
  const ANIMACIONES = ['dp-tacha', 'dp-entra', 'dp-brilla', 'dp-pop', 'dp-pulso', 'dp-escribe', 'dp-cambio'];

  const ico = (n) => `<svg class="i" aria-hidden="true"><use href="#i-${n}"/></svg>`;
  const num = (n) => `<span class="dp-num" aria-hidden="true">${n}</span>`;

  /* ---------- Las dos imágenes de la lámina (iguales a las de la vista original) ---------- */
  const svgEdificios = (clase, oculto) => `<svg class="${clase}"${oculto ? ' hidden' : ''} viewBox="0 0 214 150" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">`
    + '<rect class="dp-s-cielo" width="214" height="150"/><circle class="dp-s-sol" cx="160" cy="34" r="16"/>'
    + '<g class="dp-s-nube"><ellipse cx="44" cy="28" rx="21" ry="7"/><ellipse cx="57" cy="22" rx="13" ry="8"/><ellipse cx="112" cy="47" rx="15" ry="5"/></g>'
    + '<path class="dp-s-grua" d="M184 130V26M150 30h60M184 26l-30 4M184 26l26 4M202 30v30M198 60h8v6h-8z"/>'
    + '<rect class="dp-s-e1" x="8" y="64" width="38" height="66"/><rect class="dp-s-e2" x="50" y="38" width="42" height="92"/>'
    + '<rect class="dp-s-e3" x="96" y="76" width="30" height="54"/><rect class="dp-s-e4" x="130" y="54" width="40" height="76"/>'
    + '<rect class="dp-s-e3" x="174" y="90" width="36" height="40"/>'
    + '<path class="dp-s-ven" d="M18 72v52M27 72v52M36 72v52M59 46v78M68 46v78M77 46v78M86 46v78M104 84v40M111 84v40M118 84v40M139 62v62M148 62v62M157 62v62M166 62v62M183 98v26M192 98v26M201 98v26"/>'
    + '<rect class="dp-s-suelo" y="130" width="214" height="20"/></svg>';
  const svgEnvio = (clase, oculto) => `<svg class="${clase}"${oculto ? ' hidden' : ''} viewBox="0 0 214 150" aria-hidden="true" focusable="false">`
    + '<rect class="dp-r-fondo" width="214" height="150"/><rect class="dp-r-atras" x="32" y="58" width="150" height="82" rx="8"/>'
    + '<g transform="rotate(7 141 60)"><rect class="dp-r-hoja" x="104" y="12" width="74" height="96" rx="6"/>'
    + '<text class="dp-r-txt" x="141" y="35" text-anchor="middle">Guía</text>'
    + '<g class="dp-r-ico" transform="translate(124 43) scale(1.4)"><path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/></g></g>'
    + '<g transform="rotate(-7 73 60)"><rect class="dp-r-hoja" x="36" y="12" width="74" height="96" rx="6"/>'
    + '<text class="dp-r-txt" x="73" y="35" text-anchor="middle">Factura</text>'
    + '<g class="dp-r-ico" transform="translate(56 43) scale(1.4)"><path d="M12 17V7"/><path d="M16 8h-6a2 2 0 0 0 0 4h4a2 2 0 0 1 0 4H8"/><path d="M4 3a1 1 0 0 1 1-1 1.3 1.3 0 0 1 .7.2l.933.6a1.3 1.3 0 0 0 1.4 0l.934-.6a1.3 1.3 0 0 1 1.4 0l.933.6a1.3 1.3 0 0 0 1.4 0l.933-.6a1.3 1.3 0 0 1 1.4 0l.934.6a1.3 1.3 0 0 0 1.4 0l.933-.6A1.3 1.3 0 0 1 19 2a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1 1.3 1.3 0 0 1-.7-.2l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.934.6a1.3 1.3 0 0 1-1.4 0l-.933-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-1.4 0l-.934-.6a1.3 1.3 0 0 0-1.4 0l-.933.6a1.3 1.3 0 0 1-.7.2 1 1 0 0 1-1-1z"/></g></g>'
    + '<rect class="dp-r-sobre" x="32" y="84" width="150" height="56" rx="8"/><path class="dp-r-v" d="M34 86 107 117 180 86"/></svg>';

  /* ---------- La lámina de Camila, con lo que había (dp-v0) y lo corregido (dp-v1) ---------- */
  const trozo = (t, foco) => `<span class="dp-hot dp-trozo" data-p="2" role="button" tabindex="${foco ? 0 : -1}" aria-pressed="false">${t}</span>`;
  const faltaDato = () => '<span class="dp-hot dp-fd" data-p="3" data-n="3" role="button" tabindex="0" aria-pressed="false">'
    + `<span class="dp-v0">[FALTA DATO]</span><span class="dp-v1" hidden>12</span>${num(3)}`
    + '<span class="dp-fd-tag" aria-hidden="true">Preguntado a Compras</span></span>';
  function lamina() {
    return `
<div class="dp-lam" role="group" aria-label="Lámina 5 de 6 de Camila: haz clic en cada problema">
  <div class="dp-l-cab">
    <button type="button" class="dp-hot dp-tit" data-p="1" data-n="1" aria-pressed="false"><span class="dp-v0">Implementación y beneficios</span><span class="dp-v1" hidden>El cambio requiere solo un correo y una línea en las órdenes de compra</span>${num(1)}</button>
    <i class="dp-barra" aria-hidden="true"></i>
  </div>
  <div class="dp-l-cuerpo">
    <div class="dp-l-txt">
      <p class="dp-par" data-n="2">${trozo(PARRAFO[0], true)}${faltaDato()}${trozo(PARRAFO[1], false)}${num(2)}</p>
      <div class="dp-lista-w" data-n="2" hidden>
        <ul class="dp-lista">
          <li style="--k:0" data-p="2">Un correo a los ${faltaDato()} proveedores</li>
          <li style="--k:1" data-p="2">Una línea nueva en las órdenes</li>
          <li style="--k:2" data-p="2">Se gana: registro sin llamadas</li>
        </ul>${num(2)}
      </div>
      <ul class="dp-extra"><li><button type="button" class="dp-hot dp-x" data-p="4" data-n="4" aria-pressed="false">La transformación digital es clave en la empresa moderna.${num(4)}</button></li></ul>
    </div>
    <div class="dp-l-lado">
      <button type="button" class="dp-hot dp-img" data-p="5" data-n="5" aria-pressed="false" aria-label="Imagen: edificios, sol y una grúa">${svgEdificios('dp-v0', false)}${svgEnvio('dp-v1', true)}${num(5)}</button>
      <button type="button" class="dp-hot dp-dato" data-p="6" data-n="6" aria-pressed="false"><b>10 h</b><span class="dp-dato-tx">de ahorro estimado al mes</span>${num(6)}</button>
    </div>
  </div>
</div>`;
  }

  function plantilla() {
    const filas = PROBLEMAS.map((p) => `<li class="dp-n-fila" data-n="${p.n}"><span class="dp-n-num">${p.n}</span>`
      + `<p class="dp-n-habia vacio"></p><p class="dp-n-hice vacio">${ico('arrow-right')}<span></span></p></li>`).join('');
    return `
<div class="dp-ctrl anim" style="--d:1" role="group" aria-label="Controles del relator">
  <div class="dp-seg" role="group" aria-label="Ver la lámina antes o después de depurarla (tecla A)">
    <button type="button" data-v="antes" aria-pressed="false">Antes</button>
    <button type="button" data-v="despues" aria-pressed="true">Después</button>
    <kbd aria-hidden="true">A</kbd>
  </div>
  <button type="button" class="btn-inst dp-reset" aria-label="Reiniciar la lámina (tecla R)" title="Reiniciar">${ico('rotate-ccw')}<kbd aria-hidden="true">R</kbd></button>
</div>
<div class="dp-main anim" style="--d:2">
  <div class="dp-izq">
    <p class="dp-rotulo"><span class="dp-cual"><b>Lámina 5 de 6</b> · Qué se necesita y qué se gana</span><span class="dp-ficticio">Ejemplo ficticio, armado para la clase</span></p>
    ${lamina()}
  </div>
  <div class="dp-nota" role="region" aria-label="Nota de depuración">
    <header class="dp-n-cab"><p class="dp-n-tit">${ico('notebook-pen')}Nota de depuración</p><p class="dp-n-cuenta"><b>0</b> de ${TOTAL}</p></header>
    <p class="dp-n-ley">Lo que había ${ico('arrow-right')} Lo que hice</p>
    <ol class="dp-n-lista">${filas}</ol>
    <p class="dp-n-pie chat" data-modo="chat">${ico(PIE.chat[0])}<span>${PIE.chat[1]}</span></p>
  </div>
</div>
<p class="sr dp-aviso" aria-live="polite"></p>`;
  }

  Experiencias.registrar('depura', {
    montar(el, ctx) {
      el.insertAdjacentHTML('beforeend', plantilla());
      const $ = (s) => el.querySelector(s);
      const $$ = (s) => Array.from(el.querySelectorAll(s));
      const main = $('.dp-main');
      const lam = $('.dp-lam');
      const tit = $('.dp-tit');
      const par = $('.dp-par');
      const listaW = $('.dp-lista-w');
      const fds = $$('.dp-fd');
      const extra = $('.dp-extra');
      const equis = $('.dp-x');
      const img = $('.dp-img');
      const dato = $('.dp-dato');
      const filas = $$('.dp-n-fila');
      const cuenta = $('.dp-n-cuenta b');
      const pie = $('.dp-n-pie');
      const aviso = $('.dp-aviso');
      const vistas = $$('.dp-seg button');
      ctx.aislar(main);

      // m: problemas marcados · pend: marcados que todavía muestran lo que había (se están tachando)
      const st = { m: new Set(), pend: new Set(), vista: 'despues', timers: new Set() };
      const quieto = () => ctx.reducido();
      const corregido = (n) => st.vista === 'despues' && st.m.has(n) && !st.pend.has(n);
      const mostrar = (nodo, si) => nodo.toggleAttribute('hidden', !si);   // sirve también para <svg>
      const visibles = (lista) => lista.filter((x) => x.getClientRects().length > 0);

      function despues(ms, fn) {
        const t = setTimeout(() => { st.timers.delete(t); fn(); }, ms);
        st.timers.add(t);
      }
      function reanimar(nodo, clase, ms = 1400) {
        if (!nodo || quieto()) return;
        nodo.classList.remove(clase);
        void nodo.getBoundingClientRect();   // reinicia la animación
        nodo.classList.add(clase);
        despues(ms, () => nodo.classList.remove(clase));
      }
      function limpiar() {
        st.timers.forEach(clearTimeout);
        st.timers.clear();
        ANIMACIONES.forEach((c) => el.querySelectorAll(`.${c}`).forEach((x) => x.classList.remove(c)));
      }
      function decir(txt) { aviso.textContent = txt; }
      function variante(nodo, nuevo) {
        nodo.querySelectorAll(':scope > .dp-v0').forEach((v) => mostrar(v, !nuevo));
        nodo.querySelectorAll(':scope > .dp-v1').forEach((v) => mostrar(v, nuevo));
      }
      // dónde se ve cada problema ahora (el [FALTA DATO] está en el párrafo o en la primera viñeta)
      function nodosDe(n) {
        if (n === 1) return [tit];
        if (n === 2) return visibles([par, listaW]);
        if (n === 3) return visibles(fds);
        if (n === 4) return [equis];
        if (n === 5) return [img];
        return [dato];
      }

      /* ---------- Pintar ---------- */
      function pintarLamina() {
        variante(tit, corregido(1));
        const enLista = corregido(2);
        mostrar(par, !enLista);
        mostrar(listaW, enLista);
        lam.classList.toggle('dp-en-lista', enLista);
        fds.forEach((f) => variante(f, corregido(3)));
        lam.classList.toggle('dp-dato-ok', corregido(3));
        mostrar(extra, !corregido(4));
        variante(img, corregido(5));
        img.setAttribute('aria-label', corregido(5)
          ? 'Imagen: la factura y la guía de despacho en el mismo envío' : 'Imagen: edificios, sol y una grúa');
        mostrar(dato, !corregido(6));
        lam.classList.toggle('dp-ver-antes', st.vista === 'antes');
        lam.querySelectorAll('[data-n]').forEach((x) => x.classList.toggle('dp-marcado', st.m.has(Number(x.dataset.n))));
        lam.querySelectorAll('.dp-hot').forEach((x) => x.setAttribute('aria-pressed', String(st.m.has(Number(x.dataset.p)))));
      }
      function pintarNota() {
        filas.forEach((f, i) => {
          const p = PROBLEMAS[i];
          const marcado = st.m.has(p.n);
          const hecho = marcado && !st.pend.has(p.n);
          const habia = f.querySelector('.dp-n-habia');
          const hice = f.querySelector('.dp-n-hice');
          f.classList.toggle('marcada', marcado);
          habia.textContent = marcado ? p.habia : '';
          habia.classList.toggle('vacio', !marcado);
          hice.querySelector('span').textContent = hecho ? p.hice : '';
          hice.classList.toggle('vacio', !hecho);
        });
        cuenta.textContent = String(st.m.size);
        const modo = st.m.size === TOTAL ? 'entrega' : 'chat';
        if (pie.dataset.modo !== modo) {
          pie.dataset.modo = modo;
          pie.className = `dp-n-pie ${modo}`;
          pie.innerHTML = `${ico(PIE[modo][0])}<span>${PIE[modo][1]}</span>`;
          reanimar(pie, 'dp-entra', 600);
        }
      }
      function pintar() {
        pintarLamina();
        pintarNota();
        vistas.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.v === st.vista)));
      }

      /* ---------- Lo corregido entra y se ilumina un momento ---------- */
      function lucir(n) {
        if (quieto() || !corregido(n)) return;
        const nuevos = {
          1: [tit.querySelector('.dp-v1')],
          2: [listaW],
          3: fds.map((f) => f.querySelector('.dp-v1')),
          5: [img.querySelector('.dp-v1')],
        }[n] || [];
        nuevos.forEach((x) => reanimar(x, 'dp-entra', 900));
        const brillan = { 1: [tit], 2: [listaW], 3: visibles(fds), 5: [img] }[n] || [];
        brillan.forEach((x) => reanimar(x, 'dp-brilla'));
      }

      /* ---------- Acciones ---------- */
      function pulsar(n) {
        lam.querySelectorAll(`[data-n="${n}"]`).forEach((x) => reanimar(x, 'dp-pulso', 800));
        reanimar(filas[n - 1], 'dp-pulso', 1200);
      }
      function marcar(n) {
        if (!PROBLEMAS[n - 1]) return;
        if (st.m.has(n)) { pulsar(n); return; }
        st.m.add(n);
        const veniaDeAntes = st.vista === 'antes';
        st.vista = 'despues';
        const p = PROBLEMAS[n - 1];
        decir(`${st.m.size} de ${TOTAL}. Problema ${n}, ${p.que}. Había: ${p.habia} Hice: ${p.hice}`
          + (st.m.size === TOTAL ? ' Están los seis: en tu entrega, la nota lleva 3 arreglos como estos.' : ''));
        if (quieto()) { pintar(); return; }
        // 1) aparece el número y se marca lo que había; 2) entra lo corregido
        st.pend.add(n);
        pintar();
        if (veniaDeAntes) reanimar(lam, 'dp-cambio', 400);
        const marcados = nodosDe(n);
        marcados.forEach((x) => { reanimar(x, 'dp-pop', 600); reanimar(x, 'dp-tacha', T_MARCA + 100); });
        reanimar(filas[n - 1].querySelector('.dp-n-habia'), 'dp-escribe', 600);
        reanimar(filas[n - 1], 'dp-pulso', 1200);
        despues(T_MARCA, () => {
          if (!st.pend.delete(n)) return;
          marcados.forEach((x) => x.classList.remove('dp-tacha'));
          pintar();
          lucir(n);
          reanimar(filas[n - 1].querySelector('.dp-n-hice'), 'dp-escribe', 600);
        });
      }
      function siguiente() {
        const p = PROBLEMAS.find((x) => !st.m.has(x.n));
        if (p) marcar(p.n);
      }
      function cambiarVista(v) {
        const nueva = v || (st.vista === 'antes' ? 'despues' : 'antes');
        if (nueva === st.vista) return;
        st.vista = nueva;
        pintar();
        reanimar(lam, 'dp-cambio', 400);
        if (nueva === 'despues') st.m.forEach(lucir);
        else st.m.forEach((n) => lam.querySelectorAll(`[data-n="${n}"]`).forEach((x) => reanimar(x, 'dp-pop', 600)));
        decir(nueva === 'antes'
          ? `Antes: el primer borrador, con ${st.m.size} de ${TOTAL} problemas marcados.`
          : `Después: la lámina con ${st.m.size} de ${TOTAL} arreglos.`);
      }
      function reiniciar() {
        limpiar();
        st.m.clear();
        st.pend.clear();
        st.vista = 'despues';
        pintar();
        reanimar(lam, 'dp-cambio', 400);
        decir(`Lámina reiniciada: 0 de ${TOTAL} problemas.`);
      }
      // al salir de la lámina: lo que se estaba corrigiendo queda corregido, sin animaciones pendientes
      function terminar() {
        limpiar();
        st.pend.clear();
        pintar();
      }

      /* ---------- Eventos ---------- */
      // un clic con el mouse no deja el foco en el botón: así Enter sigue marcando el siguiente
      const soltar = (e, nodo) => { if (e.detail > 0 && nodo && nodo.blur) nodo.blur(); };
      main.addEventListener('click', (e) => {
        const t = e.target;
        if (!(t instanceof Element)) return;
        const h = t.closest('.dp-lam [data-p]');
        if (h) { marcar(Number(h.dataset.p)); soltar(e, h); return; }
        const f = t.closest('.dp-n-fila.marcada');
        if (f) pulsar(Number(f.dataset.n));
      });
      // los trozos del párrafo y el [FALTA DATO] son botones dentro del texto: Enter o espacio los marcan
      lam.addEventListener('keydown', (e) => {
        if (e.key !== 'Enter' && e.key !== ' ') return;
        const h = e.target instanceof Element ? e.target.closest('[role="button"][data-p]') : null;
        if (!h) return;
        e.preventDefault();
        e.stopPropagation();
        marcar(Number(h.dataset.p));
      });
      $('.dp-ctrl').addEventListener('click', (e) => {
        const b = e.target instanceof Element ? e.target.closest('button') : null;
        if (!b) return;
        if (b.dataset.v) cambiarVista(b.dataset.v);
        else if (b.classList.contains('dp-reset')) reiniciar();
        soltar(e, b);
      });

      pintar();
      ctx.acciones = { marcar, siguiente, cambiarVista, reiniciar, terminar, pintar };
    },
    entrar(el, ctx) {
      if (ctx.acciones) ctx.acciones.pintar();
    },
    salir(el, ctx) {
      if (ctx.acciones) ctx.acciones.terminar();
    },
    tecla(e, el, ctx) {
      const a = ctx.acciones;
      if (!a) return false;
      const k = e.key;
      if (/^[1-6]$/.test(k)) { a.marcar(Number(k)); return true; }
      if (k === 'Enter') {
        // con el foco en un botón (llegaste con Tab), Enter lo activa
        const t = e.target;
        if (t instanceof Element && t.closest('button, a[href], [role="button"], input, select, textarea, summary')) return false;
        a.siguiente();
        return true;
      }
      if (k === 'a' || k === 'A') { a.cambiarVista(); return true; }
      if (k === 'r' || k === 'R') { a.reiniciar(); return true; }
      return false;
    },
  });
})();
