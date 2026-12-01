/* =====================================================================
   EXPERIENCIA · El error que no avisa (M2 · tema 4 · Planillas de cálculo con IA)
   Una planilla ficticia de la bodega de Andrés (personaje del curso) que calcula de verdad:
   la lámina evalúa SUMAR.SI y copia la fórmula como una planilla (al copiar, las referencias
   relativas se corren y las que llevan $ se quedan). Cuatro pasos:
     1 La pregunta: ¿cuántas unidades hay por categoría? Primero, Seguridad a mano.
     2 La fórmula de la IA: en H2 se escribe =SUMAR.SI(B2:B8;G2;C2:C8) y coincide (52).
     3 Cópiala hacia abajo: en H3 el rango baja a B3:B9 y deja fuera la fila 2 (Martillo):
       da 21 en vez de 30, sin ningún aviso. H4 también se corre, pero coincide de casualidad.
     4 Fija con $: =SUMAR.SI($B$2:$B$8;G2;$C$2:$C$8), copiada de nuevo: todo coincide.
   Al tocar H2, H3 o H4 se ve su fórmula en la barra y sus rangos con borde de color, como en
   las planillas. Comprobación extra: un clic en una celda de Unidades le suma 1 y todo se
   recalcula («cambia un dato y mira si el resultado cambia como esperabas»).
   Contenido: curso-ia-generativa-laboral, contenido/M2/M2-AE4.md (P04, P05, P09, P11, P17 e
   ideas clave) y la práctica evaluada «Una fórmula para tu planilla, comprobada»
   (actividades/M2-AE4.md). Los datos y la fórmula son un ejemplo armado para la clase.
   Teclas en la lámina: Enter siguiente paso · 1 a 4 van a un paso · A «¿Coincide con tu
   cálculo a mano?» · R reinicia.
   Íconos del sprite que usa este archivo: info, table, mouse-pointer-click, rotate-ccw,
   notebook-pen, message-circle, triangle-alert, lock, check, x.
   ===================================================================== */
(function () {
  'use strict';

  /* ---------- Datos ficticios de la bodega: filas 2 a 8 ---------- */
  const FILAS = [
    { p: 'Martillo', c: 'Herramientas', u: 9 },
    { p: 'Casco', c: 'Seguridad', u: 12 },
    { p: 'Cloro', c: 'Aseo', u: 24 },
    { p: 'Guantes', c: 'Seguridad', u: 40 },
    { p: 'Taladro', c: 'Herramientas', u: 6 },
    { p: 'Escobillón', c: 'Aseo', u: 10 },
    { p: 'Alicate', c: 'Herramientas', u: 15 },
  ];
  const CATS = ['Seguridad', 'Herramientas', 'Aseo'];          // G2, G3 y G4
  const F1 = 2;                                                // primera fila de datos
  const FN = F1 + FILAS.length - 1;                            // última fila de datos (8)
  const VISTAS = 10;                                           // la hoja muestra las filas 1 a 10
  const COLS = 'ABCDEFGH'.split('');
  const CABECERA = { A: 'Producto', B: 'Categoría', C: 'Unidades', G: 'Categoría', H: 'Unidades' };
  const SIN_FIJAR = '=SUMAR.SI(B2:B8;G2;C2:C8)';
  const FIJADA = '=SUMAR.SI($B$2:$B$8;G2;$C$2:$C$8)';
  const PASOS = ['La pregunta', 'La fórmula de la IA', 'Cópiala hacia abajo', 'Fija con $'];
  const NUM = ['ninguna', 'una', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete'];
  const ICONO_EXP = { mal: 'triangle-alert', casualidad: 'info', ok: 'check', fijo: 'lock' };

  const esc = (t) => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;');
  const ico = (n) => `<svg class="i" aria-hidden="true"><use href="#i-${n}"/></svg>`;
  const col = (l) => l.charCodeAt(0) - 64;                    // A → 1
  const letra = (n) => String.fromCharCode(64 + n);           // 1 → A
  const norm = (x) => String(x).trim().toLocaleLowerCase('es');

  /* =====================================================================
     Motor de fórmulas (el cálculo es real, no un resultado escrito a mano)
     ===================================================================== */

  /* Copiar una fórmula dFil filas más abajo: lo relativo se corre, lo que lleva $ no */
  const REF = /(\$?)([A-Z])(\$?)(\d+)/g;
  function copiar(f, dFil, dCol = 0) {
    return f.replace(REF, (m, dc, c, df, n) =>
      dc + (dc ? c : letra(col(c) + dCol)) + df + (df ? n : String(Number(n) + dFil)));
  }
  function partes(f) {
    const m = /^=([A-ZÁÉÍÓÚÑ.]+)\((.*)\)$/.exec(f || '');
    return m ? { fn: m[1], args: m[2].split(';') } : null;
  }
  /* «B2:B8», «$B$2:$B$8» o «G2» → { c1, f1, c2, f2 } */
  function rango(t) {
    const p = String(t).trim().replace(/\$/g, '').split(':').map((x) => {
      const m = /^([A-Z])(\d+)$/.exec(x);
      return m ? { c: col(m[1]), f: Number(m[2]) } : null;
    });
    if (!p[0] || p.length > 2 || (p.length === 2 && !p[1])) return null;
    const b = p[1] || p[0];
    return { c1: Math.min(p[0].c, b.c), f1: Math.min(p[0].f, b.f), c2: Math.max(p[0].c, b.c), f2: Math.max(p[0].f, b.f) };
  }
  /* Valor de una celda de la hoja, con las unidades y las fórmulas del estado */
  function valor(st, c, f) {
    const L = letra(c);
    if (f === 1) return CABECERA[L] || null;
    const r = FILAS[f - F1];
    if (r && L === 'A') return r.p;
    if (r && L === 'B') return r.c;
    if (r && L === 'C') return st.u[f - F1];
    const k = f - 2;
    if (L === 'G' && k >= 0 && k < CATS.length) return CATS[k];
    if (L === 'H' && k >= 0 && k < CATS.length && st.h[k]) return evaluar(st.h[k], st);
    return null;
  }
  function criterio(arg, st) {
    const t = String(arg).trim();
    const q = /^"(.*)"$/.exec(t);
    if (q) return q[1];
    const r = rango(t);
    if (r) return valor(st, r.c1, r.f1);
    return /^-?\d+(\.\d+)?$/.test(t) ? Number(t) : t;
  }
  function cumple(v, crit) {
    if (v === null || v === '' || crit === null || crit === '') return false;
    if (typeof crit === 'number') return typeof v === 'number' && v === crit;
    return norm(v) === norm(crit);                            // como SUMAR.SI: sin distinguir mayúsculas
  }
  /* =SUMAR.SI(intervalo; criterio; [intervalo_suma]) */
  function evaluar(f, st) {
    const p = partes(f);
    if (!p) return '#ERROR!';
    if (p.fn !== 'SUMAR.SI') return '#¿NOMBRE?';
    const r = rango(p.args[0]);
    const s = p.args[2] !== undefined ? rango(p.args[2]) : r;
    if (!r || !s || p.args.length < 2) return '#REF!';
    const crit = criterio(p.args[1], st);
    let suma = 0;
    for (let fi = r.f1; fi <= r.f2; fi++) {
      for (let ci = r.c1; ci <= r.c2; ci++) {
        if (!cumple(valor(st, ci, fi), crit)) continue;
        const v = valor(st, s.c1 + (ci - r.c1), s.f1 + (fi - r.f1));
        if (typeof v === 'number') suma += v;
      }
    }
    return suma;
  }
  /* Rangos de cada argumento; mientras se escribe, solo los que ya se cerraron con ; o ) */
  function rangosDe(t, soloCerrados) {
    const i = (t || '').indexOf('(');
    if (i < 0) return [];
    const cuerpo = t.slice(i + 1);
    const cierra = cuerpo.endsWith(')');
    const segs = (cierra ? cuerpo.slice(0, -1) : cuerpo).split(';');
    return segs.map((s, k) => (soloCerrados && !cierra && k === segs.length - 1 ? null : rango(s)));
  }
  /* El cálculo a mano: la suma de las unidades de la categoría, fila por fila */
  function aMano(st, cat) {
    const p = [];
    FILAS.forEach((r, i) => { if (r.c === cat) p.push(i); });
    return { partes: p, total: p.reduce((a, i) => a + st.u[i], 0) };
  }
  /* La fórmula en la barra, con un color por argumento (como en las planillas) */
  function barraHTML(t) {
    const i = t.indexOf('(');
    if (i < 0) return esc(t);
    const resto = t.slice(i + 1);
    const cierra = resto.endsWith(')');
    const cuerpo = cierra ? resto.slice(0, -1) : resto;
    const args = cuerpo.split(';').map((s, k) => (s
      ? `<span class="pl-k${Math.min(k, 2) + 1}">${esc(s).replace(/\$/g, () => '<b class="pl-dolar">$</b>')}</span>` : ''));
    return `${esc(t.slice(0, i + 1))}${args.join('<span class="pl-pc">;</span>')}${cierra ? ')' : ''}`;
  }
  /* De la fórmula sin $ a la fijada: los $ aparecen uno por uno */
  function conDolares(f) {
    const pos = [];
    [...f].forEach((ch, i) => { if (ch === '$') pos.push(i); });
    return pos.map((_, k) => [...f].filter((ch, i) => ch !== '$' || pos.indexOf(i) <= k).join(''));
  }
  const listaFilas = (fs) => (fs.length === 1
    ? `la fila ${fs[0]} (${FILAS[fs[0] - F1].p})`
    : `las filas ${fs.slice(0, -1).join(', ')} y ${fs[fs.length - 1]}`);

  /* ---------- Plantillas ---------- */
  function celdaHTML(L, f) {
    const a = `${L}${f}`;
    if (f === 1) return `<span class="pl-c pl-cab" data-a="${a}">${CABECERA[L] || ''}</span>`;
    const r = FILAS[f - F1];
    if (r && L === 'A') return `<span class="pl-c" data-a="${a}">${esc(r.p)}</span>`;
    if (r && L === 'B') return `<span class="pl-c" data-a="${a}">${esc(r.c)}</span>`;
    if (r && L === 'C') return `<button type="button" class="pl-c pl-num pl-u" data-a="${a}"><span class="pl-v">${r.u}</span></button>`;
    const k = f - 2;
    if (L === 'G' && k < CATS.length) return `<span class="pl-c" data-a="${a}">${CATS[k]}</span>`;
    if (L === 'H' && k < CATS.length) {
      return `<button type="button" class="pl-c pl-num pl-h" data-a="${a}"><span class="pl-mk" aria-hidden="true"></span><span class="pl-v"></span></button>`;
    }
    return `<span class="pl-c" data-a="${a}"></span>`;
  }
  function plantilla() {
    let g = '<span class="pl-esq" aria-hidden="true"></span>';
    g += COLS.map((L) => `<span class="pl-col" data-col="${L}" aria-hidden="true">${L}</span>`).join('');
    for (let f = 1; f <= VISTAS; f++) {
      g += `<span class="pl-fil" data-fil="${f}" aria-hidden="true">${f}</span>`;
      g += COLS.map((L) => celdaHTML(L, f)).join('');
    }
    const pasos = PASOS.map((p, i) => `<li><button type="button" class="pl-paso" data-n="${i + 1}" aria-label="Paso ${i + 1}: ${p}">
      <span class="pl-pn"><span>${i + 1}</span>${ico('check')}</span><span class="pl-pl">${esc(p)}</span></button></li>`).join('');
    const mano = CATS.map((cat, k) => `<li><button type="button" class="pl-m" data-k="${k}" aria-pressed="false">
      <span class="pl-m-cat">${cat}</span><span class="pl-m-ex"></span>
      <span class="pl-m-h"><small>H${k + 2}</small><b>—</b></span><span class="pl-m-mk" aria-hidden="true"></span></button></li>`).join('');
    return `
<p class="pl-rotulo">${ico('info')}<span>Ejemplo ficticio armado para la clase<br>el cálculo lo hace la lámina en vivo</span></p>
<div class="pl">
  <div class="pl-hoja anim" style="--d:1" role="group" aria-label="Planilla ficticia de la bodega de Andrés">
    <div class="pl-barra">
      <span class="pl-nombre"></span>
      <span class="pl-fx" aria-hidden="true">fx</span>
      <p class="pl-formula" aria-label="Barra de fórmulas"></p>
    </div>
    <div class="pl-grilla">${g}
      <div class="pl-capa" aria-hidden="true">
        <span class="pl-fuera"></span><span class="pl-fuera"></span><span class="pl-fuera"></span>
        <span class="pl-rango pl-r1"></span><span class="pl-rango pl-r2"></span><span class="pl-rango pl-r3"></span>
        <span class="pl-hormigas"></span><span class="pl-fantasma"></span>
        <span class="pl-activa ver"></span>
      </div>
    </div>
    <div class="pl-pie">
      <span class="pl-pesta">${ico('table')}Bodega</span>
      <p class="pl-pie-tx">${ico('mouse-pointer-click')}<span></span></p>
      <button type="button" class="pl-restaurar" hidden aria-label="Restaurar los datos originales" title="Restaurar los datos originales">${ico('rotate-ccw')}</button>
    </div>
  </div>
  <div class="pl-panel anim" style="--d:2">
    <ol class="pl-pasos">${pasos}</ol>
    <div class="inst pl-guia"></div>
    <div class="inst pl-mano">
      <button type="button" class="pl-coincide" aria-pressed="false"><span class="pl-sw" aria-hidden="true"><i></i></span><span class="pl-co-t">¿Coincide con tu cálculo a mano?</span><kbd>A</kbd></button>
      <ul class="pl-mano-filas" aria-label="Tu cálculo a mano">${mano}</ul>
    </div>
  </div>
</div>
<p class="sr pl-aviso" aria-live="polite"></p>`;
  }
  function guiaHTML(n) {
    if (n === 1) {
      return `<p class="pl-g-tx"><b>¿Cuántas unidades hay por categoría?</b> Antes de pedir la fórmula, calcula una a mano.</p>
        <p class="pl-g-chat">${ico('message-circle')}<span>En el chat: ¿cuántas hay de <b>Seguridad</b>?</span></p>
        <button type="button" class="btn-inst pl-g-ver" aria-pressed="false">${ico('notebook-pen')}<span>Ver el cálculo a mano</span></button>`;
    }
    if (n === 2) {
      const a = partes(SIN_FIJAR).args;
      return `<p class="pl-g-tx">Supón que la IA te propone esta fórmula para <b>H2</b>. Léela por partes:</p>
        <ul class="pl-g-args">
          <li><code class="pl-k1">${a[0]}</code><span>dónde mira la categoría</span></li>
          <li><code class="pl-k2">${a[1]}</code><span>qué categoría busca</span></li>
          <li><code class="pl-k3">${a[2]}</code><span>qué unidades suma</span></li>
        </ul>`;
    }
    if (n === 3) {
      return `<p class="pl-g-tx">Cópiala a <b>H3</b> y <b>H4</b>. Toca cada celda y mira cómo se movieron los rangos.</p>
        <div class="pl-g-exp"><span class="pl-g-ico"></span><p></p></div>`;
    }
    return `<p class="pl-g-tx">Lo que no debe moverse lleva <b>$</b>. <b>G2</b> va sin $: cada fila mira su categoría.</p>
      <div class="pl-g-exp"><span class="pl-g-ico"></span><p></p></div>`;
  }

  Experiencias.registrar('planilla', {
    montar(el, ctx) {
      el.insertAdjacentHTML('beforeend', plantilla());
      const $ = (s) => el.querySelector(s);
      const celda = {};
      el.querySelectorAll('.pl-grilla [data-a]').forEach((c) => { celda[c.dataset.a] = c; });
      const colH = Array.from(el.querySelectorAll('.pl-col'));
      const filH = Array.from(el.querySelectorAll('.pl-fil'));
      const grilla = $('.pl-grilla');
      const capa = $('.pl-capa');
      const rangos = Array.from(el.querySelectorAll('.pl-rango'));
      const fueras = Array.from(el.querySelectorAll('.pl-fuera'));
      const activa = $('.pl-activa');
      const hormigas = $('.pl-hormigas');
      const fantasma = $('.pl-fantasma');
      const nombre = $('.pl-nombre');
      const barra = $('.pl-formula');
      const pasosLi = Array.from(el.querySelectorAll('.pl-pasos li'));
      const guia = $('.pl-guia');
      const filasM = Array.from(el.querySelectorAll('.pl-m'));
      const coincide = $('.pl-coincide');
      const pieTx = $('.pl-pie-tx span');
      const restaurar = $('.pl-restaurar');
      const aviso = $('.pl-aviso');
      ctx.aislar($('.pl'));

      const ORIGINAL = FILAS.map((r) => r.u);
      const st = {
        paso: 1, u: ORIGINAL.slice(), h: [null, null, null], sel: 'H2', editando: null,
        vistas: new Set(), foco: null, comparar: false, retro: '', tm: [], fin: null, guiaPaso: 0,
      };
      const kDe = (a) => Number(a.slice(1)) - 2;            // H2 → 0
      const editandoEn = (a) => st.editando !== null && st.sel === a;
      const resultado = (k) => (st.h[k] && !editandoEn(`H${k + 2}`) ? evaluar(st.h[k], st) : null);

      function avisar(t) { aviso.textContent = t; }

      /* ---------- Geometría: cajas sobre la grilla (en px del escenario) ---------- */
      function caja(c1, f1, c2 = c1, f2 = f1) {
        const a = celda[letra(c1) + Math.min(f1, VISTAS)];
        const b = celda[letra(c2) + Math.min(f2, VISTAS)];
        return { x: a.offsetLeft - 1, y: a.offsetTop - 1,
          w: b.offsetLeft + b.offsetWidth - a.offsetLeft + 1, h: b.offsetTop + b.offsetHeight - a.offsetTop + 1 };
      }
      const cajaDe = (a) => caja(col(a[0]), Number(a.slice(1)));
      const holgada = (b, n) => ({ x: b.x - n, y: b.y - n, w: b.w + 2 * n, h: b.h + 2 * n });
      function ubicar(n, b, animar) {
        const salta = !animar || !n.classList.contains('ver');
        if (salta) n.classList.add('pl-sin');
        n.style.width = `${b.w}px`;
        n.style.height = `${b.h}px`;
        n.style.transform = `translate(${b.x}px,${b.y}px)`;
        if (salta) { void n.offsetWidth; n.classList.remove('pl-sin'); }
      }

      /* ---------- Pintar ---------- */
      function pintarHoja() {
        CATS.forEach((cat, k) => {
          const a = `H${k + 2}`;
          const c = celda[a];
          const v = resultado(k);
          c.querySelector('.pl-v').textContent = v === null ? '' : String(v);
          c.classList.toggle('pl-edita', editandoEn(a));
          const mano = aMano(st, cat).total;
          const marca = st.comparar && v !== null && st.vistas.has(cat) ? (v === mano ? 'si' : 'no') : '';
          if (c.dataset.marca !== marca) {
            c.dataset.marca = marca;
            c.querySelector('.pl-mk').innerHTML = marca ? ico(marca === 'si' ? 'check' : 'x') : '';
          }
          c.setAttribute('aria-label', st.h[k]
            ? `${a}: ${v === null ? 'escribiendo' : v}. Fórmula ${st.h[k]}`
            : `${a}: vacía`);
        });
        FILAS.forEach((r, i) => {
          const f = i + F1;
          const c = celda[`C${f}`];
          c.querySelector('.pl-v').textContent = st.u[i];
          c.classList.toggle('pl-cambiado', st.u[i] !== ORIGINAL[i]);
          c.setAttribute('aria-label', `C${f}: ${st.u[i]} unidades de ${r.p}. Clic para sumar 1`);
          const foco = st.foco === r.c;
          ['A', 'B', 'C'].forEach((L) => celda[L + f].classList.toggle('pl-foco', foco));
          filH[f - 1].classList.toggle('pl-foco', foco);
        });
        colH.forEach((c) => c.classList.toggle('pl-on', c.dataset.col === st.sel[0]));
        filH.forEach((c) => c.classList.toggle('pl-on', c.dataset.fil === st.sel.slice(1)));
      }
      function pintarBarra() {
        nombre.textContent = st.sel;
        const t = st.editando !== null ? st.editando : (st.h[kDe(st.sel)] || '');
        barra.innerHTML = barraHTML(t) + (st.editando !== null ? '<i class="pl-caret" aria-hidden="true"></i>' : '');
      }
      function pintarCapas(animar) {
        const mov = animar && !ctx.reducido();
        const editando = st.editando !== null;
        const t = editando ? st.editando : st.h[kDe(st.sel)];
        const rs = t ? rangosDe(t, editando) : [];
        rangos.forEach((n, k) => {
          const r = rs[k];
          if (r) { ubicar(n, caja(r.c1, r.f1, r.c2, r.f2), mov); n.classList.add('ver'); } else n.classList.remove('ver');
        });
        ubicar(activa, cajaDe(st.sel), mov);
        // filas de datos que el rango dejó fuera
        const r0 = !editando && rs[0];
        const fuera = [];
        if (r0) for (let f = F1; f <= FN; f++) if (f < r0.f1 || f > r0.f2) fuera.push(f);
        fueras.forEach((n, j) => {
          if (fuera[j]) { ubicar(n, caja(1, fuera[j], 3, fuera[j]), false); n.classList.add('ver'); } else n.classList.remove('ver');
        });
      }
      /* ¿Qué le pasa a la fórmula de la celda elegida? */
      function explicar() {
        const a = st.sel;
        const k = kDe(a);
        if (st.editando !== null) {
          return { tipo: 'fijo', html: `<b>${a}</b> · Se agregan los $ a los dos rangos. <b>G2</b> queda sin $.` };
        }
        const f = st.h[k];
        if (!f) return null;
        const [r] = rangosDe(f, false);
        if (!r) return null;
        const cat = CATS[k];
        const fijo = f.includes('$');
        const fuera = [];
        for (let fi = F1; fi <= FN; fi++) if (fi < r.f1 || fi > r.f2) fuera.push(fi);
        if (!fuera.length) {
          if (k === 0) {
            return { tipo: fijo ? 'fijo' : 'ok', html: `<b>${a}</b> · Mira las filas ${F1} a ${FN}: todas.${fijo ? ' Con $, el rango no se moverá al copiarla.' : ''}` };
          }
          return { tipo: fijo ? 'fijo' : 'ok', html: fijo
            ? `<b>${a}</b> · El rango quedó fijo en las filas ${F1} a ${FN}. Solo cambió <b>G${k + 2}</b>: cada fila mira su categoría.`
            : `<b>${a}</b> · Mira las filas ${F1} a ${FN}: todas.` };
        }
        const baja = r.f1 - F1;
        const cuanto = baja > 0 ? `bajó ${NUM[baja] || baja} ${baja === 1 ? 'fila' : 'filas'}` : 'se movió';
        const pesan = fuera.filter((fi) => FILAS[fi - F1].c === cat);
        if (pesan.length) {
          const una = pesan.length === 1;
          return { tipo: 'mal', html: `<b>${a}</b> · El rango ${cuanto}: dejó fuera ${listaFilas(pesan)}, que ${una ? 'es' : 'son'} de ${cat}. Falta en la suma y no hay ningún aviso.` };
        }
        return { tipo: 'casualidad', html: `<b>${a}</b> · El rango ${cuanto} y dejó fuera ${listaFilas(fuera)}, pero no son de ${cat}. Coincide de casualidad.` };
      }
      function pintarGuia() {
        if (st.guiaPaso !== st.paso) {
          st.guiaPaso = st.paso;
          guia.innerHTML = guiaHTML(st.paso);
          guia.classList.remove('pl-entra');
          if (!ctx.reducido()) { void guia.offsetWidth; guia.classList.add('pl-entra'); }
        }
        const ver = guia.querySelector('.pl-g-ver');
        if (ver) ver.setAttribute('aria-pressed', String(st.vistas.has(CATS[0])));
        const exp = guia.querySelector('.pl-g-exp');
        if (exp) {
          const x = explicar();
          exp.hidden = !x;
          if (x) {
            exp.className = `pl-g-exp pl-${x.tipo}`;
            exp.querySelector('.pl-g-ico').innerHTML = ico(ICONO_EXP[x.tipo]);
            exp.querySelector('p').innerHTML = x.html;
          }
        }
      }
      function pintarPanel() {
        pasosLi.forEach((li, i) => {
          const n = i + 1;
          li.classList.toggle('hecho', n < st.paso);
          li.classList.toggle('actual', n === st.paso);
          const b = li.querySelector('button');
          if (n === st.paso) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current');
        });
        pintarGuia();
        filasM.forEach((b, k) => {
          const cat = CATS[k];
          const m = aMano(st, cat);
          const visto = st.vistas.has(cat);
          b.querySelector('.pl-m-ex').innerHTML = visto
            ? `${m.partes.map((i) => (st.u[i] !== ORIGINAL[i] ? `<i class="pl-m-cambio">${st.u[i]}</i>` : st.u[i])).join(' + ')} = <b>${m.total}</b>`
            : '<span class="pl-m-q">?</span>';
          const v = resultado(k);
          b.querySelector('.pl-m-h b').textContent = v === null ? '—' : String(v);
          const marca = st.comparar && visto && v !== null ? (v === m.total ? 'si' : 'no') : '';
          if (b.dataset.marca !== marca) {
            b.dataset.marca = marca;
            b.querySelector('.pl-m-mk').innerHTML = marca ? ico(marca === 'si' ? 'check' : 'x') : '';
          }
          b.setAttribute('aria-pressed', String(st.foco === cat));
          b.setAttribute('aria-label', `${cat}: ${visto ? `a mano ${m.total}` : 'sin calcular'}; H${k + 2}: ${v === null ? 'vacía' : v}${marca ? (marca === 'si' ? ', coincide' : ', no coincide') : ''}. Clic para marcar sus filas en la hoja`);
        });
        coincide.setAttribute('aria-pressed', String(st.comparar));
        coincide.disabled = !st.h.some(Boolean);
      }
      function pintarPie() {
        restaurar.hidden = st.u.every((u, i) => u === ORIGINAL[i]);
        pieTx.textContent = st.retro || 'Cambia un dato: toca una celda de Unidades (sube en 1).';
      }
      function pintar(animar = true) {
        pintarHoja();
        pintarBarra();
        pintarCapas(animar);
        pintarPanel();
        pintarPie();
      }

      /* ---------- Efectos breves ---------- */
      function pop(a) {
        const c = celda[a];
        c.classList.remove('pl-pop');
        if (ctx.reducido()) return;
        void c.offsetWidth;
        c.classList.add('pl-pop');
      }
      function flotar(a, texto, tipo) {
        if (ctx.reducido()) return;
        const c = celda[a];
        const n = document.createElement('span');
        n.className = `pl-flota pl-flota-${tipo}`;
        n.textContent = texto;
        n.style.left = `${c.offsetLeft + c.offsetWidth - 3}px`;
        n.style.top = `${c.offsetTop - 4}px`;
        capa.appendChild(n);
        const quitar = () => n.remove();
        n.addEventListener('animationend', quitar);
        setTimeout(quitar, 3200);
      }
      function mover(n, de, a) {
        ubicar(n, cajaDe(de), false);
        n.classList.add('ver');
        void n.offsetWidth;
        ubicar(n, cajaDe(a), true);
      }

      /* ---------- Pasos ---------- */
      const BASE = {
        1: () => { st.h = [null, null, null]; st.sel = 'H2'; st.vistas = new Set(); st.foco = null; st.comparar = false; },
        2: () => { st.h = [null, null, null]; st.sel = 'H2'; st.vistas = new Set([CATS[0]]); st.foco = CATS[0]; st.comparar = true; },
        3: () => { st.h = [SIN_FIJAR, null, null]; st.sel = 'H2'; st.vistas = new Set([CATS[0]]); st.foco = CATS[0]; st.comparar = false; },
        4: () => {
          st.h = [SIN_FIJAR, copiar(SIN_FIJAR, 1), copiar(SIN_FIJAR, 2)];
          st.sel = 'H2'; st.vistas = new Set(CATS); st.foco = CATS[0]; st.comparar = true;
        },
      };
      const FINAL = {
        1: () => {},
        2: () => { st.h = [SIN_FIJAR, null, null]; st.sel = 'H2'; st.foco = CATS[0]; },
        3: () => { st.h = [SIN_FIJAR, copiar(SIN_FIJAR, 1), copiar(SIN_FIJAR, 2)]; st.sel = 'H3'; st.foco = CATS[1]; },
        4: () => { st.h = [FIJADA, copiar(FIJADA, 1), copiar(FIJADA, 2)]; st.sel = 'H3'; st.foco = CATS[1]; },
      };
      /* Termina de golpe la animación en curso (Enter, otra tecla, salir de la lámina) */
      function terminar() {
        st.tm.forEach(clearTimeout);
        st.tm = [];
        const fin = st.fin;
        st.fin = null;
        hormigas.classList.remove('ver');
        fantasma.classList.remove('ver');
        if (fin) { st.editando = null; fin(); pintar(false); }
      }
      function programar(lista, fin) {
        st.fin = fin;
        let t = 0;
        lista.forEach(([dt, fn], i) => {
          t += dt;
          st.tm.push(setTimeout(() => {
            if (i === lista.length - 1) { st.fin = null; st.tm = []; }
            fn();
          }, t));
        });
      }
      function copiarAbajo(desde) {
        return [
          // la celda copiada queda con borde punteado, por fuera del borde de la celda elegida
          [desde, () => { ubicar(hormigas, holgada(cajaDe('H2'), 5), false); hormigas.classList.add('ver'); }],
          [420, () => mover(fantasma, 'H2', 'H3')],
          [300, () => { st.h[1] = copiar(st.h[0], 1); pintar(); pop('H3'); mover(fantasma, 'H3', 'H4'); }],
          [300, () => { st.h[2] = copiar(st.h[0], 2); pintar(); pop('H4'); }],
          [380, () => {
            hormigas.classList.remove('ver');
            fantasma.classList.remove('ver');
            elegir('H3', false);
            avisar(`Copiada a H3 y H4. ${textoPlano(explicar())}`);
          }],
        ];
      }
      function irA(n, animar = true) {
        terminar();
        st.paso = n;
        st.editando = null;
        BASE[n]();
        pintar(false);
        avisar(`Paso ${n} de 4: ${PASOS[n - 1]}.`);
        if (!animar || ctx.reducido() || n === 1) {
          FINAL[n]();
          pintar(false);
          return;
        }
        if (n === 2) {
          const lista = [[350, () => { st.editando = ''; pintar(); }]];
          for (let i = 1; i <= SIN_FIJAR.length; i++) {
            const t = SIN_FIJAR.slice(0, i);
            lista.push([46, () => { st.editando = t; pintarBarra(); pintarCapas(true); }]);
          }
          lista.push([280, () => {
            st.editando = null;
            st.h[0] = SIN_FIJAR;
            pintar();
            pop('H2');
            avisar(`H2: ${SIN_FIJAR} da ${evaluar(SIN_FIJAR, st)}. A mano, Seguridad da ${aMano(st, CATS[0]).total}.`);
          }]);
          programar(lista, FINAL[2]);
        } else if (n === 3) {
          programar(copiarAbajo(450), FINAL[3]);
        } else {
          const lista = [[400, () => { st.editando = SIN_FIJAR; pintar(); }]];
          conDolares(FIJADA).forEach((t) => lista.push([170, () => { st.editando = t; pintarBarra(); pintarGuia(); }]));
          lista.push([320, () => { st.editando = null; st.h[0] = FIJADA; pintar(); pop('H2'); }]);
          programar(lista.concat(copiarAbajo(500)), FINAL[4]);
        }
      }
      function siguiente() {
        if (st.fin) { terminar(); return; }
        if (st.paso < 4) irA(st.paso + 1);
      }
      function reiniciar() {
        terminar();
        st.u = ORIGINAL.slice();
        st.retro = '';
        irA(1, false);
        avisar('Planilla reiniciada: paso 1, con los datos originales.');
      }

      /* ---------- Acciones del relator ---------- */
      const textoPlano = (x) => (x ? x.html.replace(/<[^>]+>/g, '') : '');
      function elegir(a, anunciar = true) {
        st.sel = a;
        if (st.h[kDe(a)]) st.foco = CATS[kDe(a)];
        pintar();
        if (anunciar) {
          const f = st.h[kDe(a)];
          avisar(f ? `${a}: ${f} da ${evaluar(f, st)}. ${textoPlano(explicar())}` : `${a}: vacía.`);
        }
      }
      function alternarComparar() {
        if (!st.h.some(Boolean)) return;
        st.comparar = !st.comparar;
        if (st.comparar) st.h.forEach((f, k) => { if (f) st.vistas.add(CATS[k]); });
        pintar();
        if (!st.comparar) { avisar('Comparación oculta.'); return; }
        avisar(CATS.map((cat, k) => {
          const v = resultado(k);
          const m = aMano(st, cat).total;
          return v === null ? '' : `${cat}: a mano ${m}, H${k + 2} da ${v}, ${v === m ? 'coincide' : 'no coincide'}.`;
        }).join(' '));
      }
      function verSeguridad() {
        const cat = CATS[0];
        if (st.vistas.has(cat) && st.foco === cat && st.paso === 1) { st.vistas.delete(cat); st.foco = null; }
        else { st.vistas.add(cat); st.foco = cat; }
        pintar();
        const m = aMano(st, cat);
        avisar(st.vistas.has(cat) ? `Cálculo a mano de ${cat}: ${m.partes.map((i) => st.u[i]).join(' + ')} = ${m.total}.` : 'Cálculo a mano oculto.');
      }
      function enfocar(k) {
        const cat = CATS[k];
        if (!st.vistas.has(cat)) { st.vistas.add(cat); st.foco = cat; } else st.foco = st.foco === cat ? null : cat;
        pintar();
        const m = aMano(st, cat);
        avisar(`${cat}, a mano: ${m.partes.map((i) => st.u[i]).join(' + ')} = ${m.total}.${st.foco === cat ? ' Sus filas quedan marcadas en la hoja.' : ''}`);
      }
      /* Comprobación extra: sube en 1 una celda de Unidades y todo se recalcula */
      function sumarUno(i) {
        const r = FILAS[i];
        const k = CATS.indexOf(r.c);
        const H = `H${k + 2}`;
        const antes = CATS.map((_, j) => resultado(j));
        const viejo = st.u[i];
        st.u[i] += 1;
        const despues = CATS.map((_, j) => resultado(j));
        const esperado = aMano(st, r.c).total;
        const cambio = `${r.p}: ${viejo} → ${st.u[i]}.`;
        if (despues[k] === null) st.retro = `${cambio} A mano, ${r.c} da ${esperado}.`;
        else if (despues[k] === esperado) st.retro = `${cambio} ${H} sube a ${despues[k]}, como esperabas.`;
        else if (despues[k] === antes[k]) st.retro = `${cambio} ${H} sigue en ${despues[k]}: no mira la fila ${i + F1}.`;
        else st.retro = `${cambio} ${H} sube a ${despues[k]}, pero a mano da ${esperado}.`;
        pintar();
        const c = `C${i + F1}`;
        pop(c);
        flotar(c, '+1', 'mas');
        despues.forEach((v, j) => {
          if (v !== null && antes[j] !== null && v !== antes[j]) { pop(`H${j + 2}`); flotar(`H${j + 2}`, `+${v - antes[j]}`, 'mas'); }
        });
        if (despues[k] !== null && despues[k] === antes[k]) flotar(H, 'sin cambio', 'nada');
        avisar(st.retro);
      }
      function restaurarDatos() {
        st.u = ORIGINAL.slice();
        st.retro = '';
        pintar();
        avisar('Datos originales restaurados.');
      }

      /* ---------- Clics ---------- */
      grilla.addEventListener('click', (e) => {
        const b = e.target.closest('button.pl-c');
        if (!b) return;
        if (st.fin) terminar();
        const a = b.dataset.a;
        if (a[0] === 'H') elegir(a);
        else if (a[0] === 'C') sumarUno(Number(a.slice(1)) - F1);
      });
      $('.pl-pasos').addEventListener('click', (e) => {
        const b = e.target.closest('.pl-paso');
        if (b) irA(Number(b.dataset.n));
      });
      guia.addEventListener('click', (e) => { if (e.target.closest('.pl-g-ver')) verSeguridad(); });
      filasM.forEach((b, k) => b.addEventListener('click', () => { if (st.fin) terminar(); enfocar(k); }));
      coincide.addEventListener('click', () => { if (st.fin) terminar(); alternarComparar(); });
      restaurar.addEventListener('click', restaurarDatos);

      irA(1, false);
      ctx.acciones = {
        irA, siguiente, reiniciar, alternarComparar,
        entrar: () => pintar(false),
        salir: () => {
          terminar();
          capa.querySelectorAll('.pl-flota').forEach((n) => n.remove());
          el.querySelectorAll('.pl-pop').forEach((n) => n.classList.remove('pl-pop'));
        },
        // para las pruebas: el estado y el motor de fórmulas
        estado: () => ({ paso: st.paso, h: st.h.slice(), sel: st.sel, u: st.u.slice(), comparar: st.comparar,
          resultados: CATS.map((_, k) => resultado(k)), aMano: CATS.map((c) => aMano(st, c).total), animando: !!st.fin }),
        evaluar: (f) => evaluar(f, st),
        copiar,
      };
      el.__planilla = ctx.acciones;   // solo para la página de prueba (pruebas/exp-planilla.html)
    },
    entrar(el, ctx) { if (ctx.acciones) ctx.acciones.entrar(); },
    salir(el, ctx) { if (ctx.acciones) ctx.acciones.salir(); },
    tecla(e, el, ctx) {
      const a = ctx.acciones;
      if (!a) return false;
      if (/^[1-4]$/.test(e.key)) { a.irA(Number(e.key)); return true; }
      if (e.key === 'Enter') { a.siguiente(); return true; }
      const k = e.key.toLowerCase();
      if (k === 'r') { a.reiniciar(); return true; }
      if (k === 'a') { a.alternarComparar(); return true; }
      return false;
    },
  });
})();
