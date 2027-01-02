window.V2 = (() => {
  const { esc, num, plural, today, PHOTOS, autoPhoto, photoChoices, lenOf, accOf, sessionsOf, walk, stats, curLevel, nicheIcon, reviewCount, reviewDue, reviewTotal, reviewNext, whenIs, achOf, MILESTONES, Q_PTS, Q_BONUS, certsOf, fullDate, streakOf, md, inline, hl, TF, pileOf, stonesOf, courseDone, WARDROBE, progressOf, CUNA_MAX, nickOf, nameFull, avatarOf, AVATARS, avatarPics, avatarOk } = window.SD;
  const { ic, ring, badge, trail, pic, flame, drawS, legal } = window.IC;
  const H = window.HITO;
  const days = n => plural(n, 'día', 'días');
  const ABCD = 'ABCD';
  const lvName = c => c.levels[curLevel(c)].name;
  const pctOf = a => Math.round((a || 0) * 100);
  const BLANK = /_{3,}/;

  /* ---------- lesson player: one step per screen, the answer checked at once ---------- */
  const KIND = { learn: ['bulb', 'Concepto'], choice: ['target', 'Elegí la respuesta'], fill: ['note', 'Completá'], order: ['sort', 'Ordená'], tf: ['check', 'Verdadero o falso'], match: ['link', 'Uní con flechas'],
    code: ['code', 'Escribí código'], listen: ['audio', 'Escuchá'], dialog: ['chat', 'Completá el diálogo'], type: ['keyboard', 'Escribí la respuesta'], number: ['sigma', 'Hacé la cuenta'], classify: ['columns', 'Clasificá'],
    formula: ['sheet', 'Escribí la fórmula'] };
  /* Hito's voice: short, with facts, no exclamation marks */
  const PRAISE = ['Bien.', 'Eso es.', 'Correcto.', 'Muy bien.'];
  function lessonPct(L) {
    const total = L.steps.length || 1;
    return Math.min(100, Math.round(Object.keys(L.okd).length / total * 100));
  }
  const ready = (st, U) => {
    const t = st.type;
    if (t === 'choice' || t === 'tf' || t === 'listen' || t === 'dialog') return U.pick != null;
    if (t === 'fill') return U.fills.every(x => x != null);
    if (t === 'order') return U.seq.length === st.items.length;
    if (t === 'type' || t === 'number') return !!String(U.val || '').trim();
    if (t === 'classify') return U.cls.every(x => x != null);
    if (t === 'code') return !U.running && !!String(U.code || '').trim();
    if (t === 'formula') return !!String(U.val || '').replace(/^\s*=/, '').trim();
    return false;
  };
  const money = (st, n) => (st.unit === '%' ? num(n, 2) + ' %' : st.unit ? st.unit + ' ' + num(n, 2) : num(n, 2));
  const codeBlock = src => `<pre class="lcode"><code>${hl(src)}</code></pre>`;
  const shortItems = st => !st.mono && st.items.every(x => x.length <= 26);
  /* the leading spaces of a line of code, as a width the styles turn into a margin */
  const indent = s => { const n = s.length - s.trimStart().length; return n ? ` style="--ind:${n}ch"` : ''; };
  function answerHTML(st) {
    if (st.type === 'choice') return inline(st.options[st.answer]);
    if (st.type === 'tf') return TF(st.answer);
    if (st.type === 'fill') {
      if (st.code) return `<code>${esc(st.blanks.join('  ·  '))}</code>`;
      const parts = st.text.split(BLANK);
      return parts.map((p, i) => inline(p) + (i < parts.length - 1 ? `<b class="fillok">${esc(st.blanks[i])}</b>` : '')).join('');
    }
    if (st.type === 'order') return `<ol class="fol${st.mono ? ' mono' : ''}">${st.items.map(x => `<li>${st.mono ? `<code${indent(x)}>${esc(x.trimStart())}</code>` : inline(x)}</li>`).join('')}</ol>`;
    if (st.type === 'code') return `<pre class="lcode sol"><code>${hl(st.solution)}</code></pre>`;
    if (st.type === 'listen') return `${inline(st.options[st.answer])}<span class="heard">Dice: <em>${esc(st.say)}</em></span>`;
    if (st.type === 'dialog') return inline(st.options[st.answer]);
    if (st.type === 'type') return st.exact ? `<code>${esc(st.accept[0])}</code>` : `<em>${esc(st.accept[0])}</em>`;
    if (st.type === 'number') return `<b>${esc(money(st, st.answer))}</b>`;
    if (st.type === 'classify') return `<ul class="clsans">${st.items.map(x => `<li>${esc(x[0])}: <b>${esc(st.cats[x[1]])}</b></li>`).join('')}</ul>`;
    if (st.type === 'formula') return `<code class="xsol">${esc(st.solution)}</code>`;
    return '';
  }
  /* the right answer in one line, for the lists on the end screens */
  function answerLine(st) {
    if (st.type === 'choice') return inline(st.options[st.answer]);
    if (st.type === 'tf') return TF(st.answer);
    if (st.type === 'fill') return esc(st.blanks.join(', '));
    if (st.type === 'order') return esc(st.items.map(x => x.trim()).join(' → '));
    if (st.type === 'match') return esc(st.pairs.map(p => p[0] + ': ' + p[1]).join('; '));
    if (st.type === 'code') { const ls = st.solution.split('\n'); return `<code>${esc(ls[0])}</code>${ls.length > 1 ? ' …' : ''}`; }
    if (st.type === 'listen' || st.type === 'dialog') return inline(st.options[st.answer]);
    if (st.type === 'type') return esc(st.accept[0]);
    if (st.type === 'formula') return `<code>${esc(st.solution)}</code>`;
    if (st.type === 'number') return esc(money(st, st.answer));
    if (st.type === 'classify') return esc(st.items.map(x => x[0] + ': ' + st.cats[x[1]]).join('; '));
    if (st.type === 'formula') return esc(st.solution);
    return '';
  }
  function lhead(S, L) {
    const p = lessonPct(L);
    const canBack = !L.loading && (L.back != null ? L.back > 0 : L.hist.length > 0);
    return `<header class="ftb lhd h${L.color}"><span class="lnav"><button class="ib" data-act="lquit" aria-label="${L.review ? 'Salir del repaso' : 'Salir de la lección'}">${ic('close')}</button><button class="ib" data-act="lprev" aria-label="Ver el paso anterior" ${canBack ? '' : 'disabled'}>${ic('back')}</button></span>
<div class="lbar" role="progressbar" aria-label="Avance" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${p}"><i style="width:${p}%"></i></div>
${L.run >= 2 ? `<span class="hot" data-key="hot${L.run}" aria-label="${L.run} respuestas seguidas sin errores">${flame(18)}${L.run}</span>` : ''}</header>`;
  }
  function waitBox(S, L) {
    return `<main class="lsn h${L.color}"><div class="lwait">${H.img(H.pose('animo', { stones: L.stones }), 120, H.LABEL.animo)}<h1>No se pudo abrir la lección</h1><div class="warn">${esc(L.err || '')}</div>
<div class="row">${L.net && L.s ? `<button class="btn hue" data-act="lretry">Probar de nuevo</button>` : ''}${!L.cat && !L.review ? `<button class="btn hue" data-act="new">Ver los cursos</button>` : ''}<button class="btn line" data-act="lquityes">Volver</button></div></div></main>`;
  }
  function navRow(L) {
    const live = L.k != null && L.k >= 0 ? L.steps[L.k] : null;
    const label = !live ? 'Seguir donde estabas' : live.type === 'learn' ? 'Volver a la tarjeta' : 'Volver a la pregunta';
    const more = L.back < L.hist.length - 1;
    return `<div class="fbr">${more ? `<button class="btn line" data-act="lfwd">Siguiente${ic('right', 18)}</button>` : ''}<button class="btn hue h${L.color}" data-act="llive">${label}</button></div>`;
  }
  /* the code of a card, to try it in the editor: its example, or the first block of code in its text */
  const cardCode = st => st.code || ((/```[^\n]*\n([\s\S]*?)\n```/.exec(st.text || '') || [])[1]) || '';
  function learnView(S, L, st, e) {
    const tts = S.voice ? `<button class="chipb" data-act="lspeak" aria-pressed="${!!S.ttsState}">${ic('audio', 16)}<span class="t">${S.ttsState ? 'Detener' : 'Escuchar'}</span></button>` : '';
    const tryIt = L.py && cardCode(st) ? `<button class="chipb" data-act="ltry">${ic('code', 16)}<span>Probalo</span></button>` : '';
    return `<main class="lsn h${L.color}${L.anim ? ' enter' : ''}"><div class="lk"><span class="kick">${ic('bulb', 16)}Concepto</span><span class="lkb">${tryIt}${tts}</span></div>
<article class="lcard">${st.title ? `<h1>${inline(st.title)}</h1>` : ''}<div class="ltext">${md(st.text)}</div>${sheetOf(st, L, e ? e.k : L.k, true)}${st.code ? codeBlock(st.code) : ''}</article></main>
<div class="fb"><div class="in">${e ? navRow(L) : `<button class="btn block hue h${L.color}" data-act="lnext">Continuar</button>`}</div></div>`;
  }
  function choiceIA(st, U) {
    return `<div class="qopts">${U.view.map((oi, d) => {
      let cls = ''; if (U.checked) { if (oi === st.answer) cls = 'right'; else if (oi === U.pick) cls = 'wrong'; }
      return `<button class="qo ${cls}" data-act="lpick" data-k="${oi}" aria-pressed="${U.pick === oi}" ${U.checked ? 'disabled' : ''}><i>${ABCD[d]}</i><span>${inline(st.options[oi])}</span></button>`;
    }).join('')}</div>`;
  }
  function tfIA(st, U) {
    const b = (v, label, icon) => {
      let cls = ''; if (U.checked) { if (v === (st.answer ? 1 : 0)) cls = 'right'; else if (v === U.pick) cls = 'wrong'; }
      return `<button class="qo tfo ${cls}" data-act="lpick" data-k="${v}" aria-pressed="${U.pick === v}" ${U.checked ? 'disabled' : ''}><i>${ic(icon, 18, 3)}</i><span>${label}</span></button>`;
    };
    return `<div class="tfg">${b(1, 'Verdadero', 'check')}${b(0, 'Falso', 'close')}</div>`;
  }
  function fillIA(st, U) {
    const used = new Set(U.fills.filter(x => x != null));
    const parts = (st.code || st.text).split(BLANK);
    const slot = b => {
      const t = U.fills[b];
      if (t == null) return `<button class="slot" data-act="lslot" data-k="${b}" aria-label="Hueco ${b + 1}, vacío" ${U.checked ? 'disabled' : ''}></button>`;
      const cls = U.checked ? (U.toks[t].t === st.blanks[b] ? ' ok' : ' bad') : '';
      return `<button class="slot full${cls}" data-act="lslot" data-k="${b}" aria-label="Sacar ${esc(U.toks[t].t)} del hueco ${b + 1}" ${U.checked ? 'disabled' : ''}>${esc(U.toks[t].t)}</button>`;
    };
    const body = parts.map((p, i) => (st.code ? hl(p) : inline(p)) + (i < parts.length - 1 ? slot(i) : '')).join('');
    const sent = st.code ? `<pre class="lcode fillc"><code>${body}</code></pre>` : `<p class="fillt">${body}</p>`;
    const toks = U.toks.map((t, i) => (used.has(i)
      ? `<span class="tok used" aria-hidden="true">${esc(t.t)}</span>`
      : `<button class="tok" data-act="ltok" data-k="${i}" ${U.checked ? 'disabled' : ''}>${esc(t.t)}</button>`)).join('');
    return `${sent}<div class="toks${st.code ? ' mono' : ''}">${toks}</div>`;
  }
  function orderIA(st, U) {
    const chips = shortItems(st); const lay = chips ? ' wrap' : st.mono ? ' mono' : '';
    /* code keeps its indentation as a margin, so a long line wraps under itself instead of leaving the spaces alone on its first row */
    const txt = s => (st.mono ? `<span${indent(s)}><code>${hl(s.trimStart())}</code></span>` : `<span>${inline(s)}</span>`);
    const seq = U.seq.map((v, p) => `<button class="orow${U.checked ? (st.items[v] === st.items[p] ? ' ok' : ' bad') : ''}" data-act="lunseq" data-k="${p}" aria-label="${p + 1}: ${esc(st.items[v].trim())}. Sacar" ${U.checked ? 'disabled' : ''}>${chips ? '' : `<i>${p + 1}</i>`}${txt(st.items[v])}</button>`).join('');
    const holes = chips ? '' : Array.from({ length: st.items.length - U.seq.length }, (_, i) => `<span class="orow hole" aria-hidden="true"><i>${U.seq.length + i + 1}</i></span>`).join('');
    const pool = U.checked ? '' : U.pool.map(v => (U.seq.includes(v)
      ? `<span class="orow ghost" aria-hidden="true">${txt(st.items[v])}</span>`
      : `<button class="orow" data-act="lseq" data-k="${v}">${txt(st.items[v])}</button>`)).join('');
    return `<div class="oseq${lay}" aria-label="Tu orden">${seq}${holes}</div>${pool ? `<div class="opool${lay}">${pool}</div>` : ''}`;
  }
  function matchIA(st, U) {
    const btn = (side, pi, text) => {
      const done = U.matched.includes(pi); const sel = (side === 'l' ? U.selL : U.selR) === pi; const bad = !!U.bad && U.bad[side === 'l' ? 0 : 1] === pi;
      return `<button class="mi${done ? ' ok' : ''}${bad ? ' bad' : ''}" data-act="lm${side}" data-k="${pi}"${done ? ` data-c="${U.matched.indexOf(pi) % 4}"` : ''} aria-pressed="${sel}" ${done ? 'disabled' : ''}>${inline(text)}</button>`;
    };
    /* each pair found keeps its own colour, and a line joins the two sides (drawn by app.js once they are on screen) */
    return `<div class="mgrid" data-key="mg"><svg class="mlines" aria-hidden="true" focusable="false"></svg><div class="mcol">${U.lv.map(pi => btn('l', pi, st.pairs[pi][0])).join('')}</div><div class="mcol">${U.rv.map(pi => btn('r', pi, st.pairs[pi][1])).join('')}</div></div>`;
  }
  /* ---------- write code: an editor, a row of symbols that are hard to find on a phone, and what the program shows ---------- */
  const KEYSYM = ['(', ')', ':', '"', "'", '=', '[', ']', ',', '.', '+', '-', '*', '/', '<', '>', '#', '_', '{', '}'];
  function editor(code, opts) {
    const o = opts || {}; const n = String(code || '').split('\n').length;
    return `<div class="ed${o.ro ? ' ro' : ''}"><div class="edw"><pre class="edhl" aria-hidden="true"><code>${hl(code)}\n</code></pre><textarea class="edta" data-f="${o.f || 'code'}" rows="${Math.max(o.min || 5, n + 1)}" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" wrap="off" aria-label="${o.label || 'Tu código'}" placeholder="${o.ro ? '' : 'Escribí tu código acá'}"${o.ro ? ' readonly' : ''}>${esc(code)}</textarea></div>
${o.ro ? '' : `<div class="edk" role="toolbar" aria-label="Símbolos para escribir"><button class="edkb ind" data-act="ckey" data-v="    " tabindex="-1" aria-label="Sangría de cuatro espacios">${ic('right', 15)}</button>${KEYSYM.map(k => `<button class="edkb" data-act="ckey" data-v="${esc(k)}" tabindex="-1" aria-label="Escribir ${esc(k)}">${esc(k)}</button>`).join('')}</div>`}</div>`;
  }
  function console_(res) {
    if (!res) return '';
    const P = window.PY; const err = res.err; const line = err && P ? P.errLine(err) : '';
    const out = res.out || '';
    return `<div class="con${err ? ' err' : ''}" aria-live="polite"><small>Salida</small><pre>${out ? esc(out.replace(/\n$/, '')) : err ? '' : '<i>El programa no mostró nada.</i>'}${err && line ? `${out ? '\n' : ''}<b>${esc(line)}</b>` : ''}</pre>${err && P ? `<p class="conx">${ic('bulb', 15)}<span>${esc(P.explain(err))}</span></p>` : ''}</div>`;
  }
  function codeIA(st, U) {
    const input = (st.stdin && st.stdin.length ? `<p class="mute edin">${ic('keyboard', 15)}<span>Cuando el programa use <code>input()</code>, se escribe: ${st.stdin.map(x => `<code>${esc(x)}</code>`).join(', ')}</span></p>` : '')
      + (st.files ? Object.entries(st.files).map(([k, v]) => `<details class="edf"><summary>${ic('note', 15)}<span>El archivo <code>${esc(k)}</code> ya existe</span></summary><pre>${esc(v.replace(/\n$/, ''))}</pre></details>`).join('') : '');
    const tools = U.checked ? '' : `<div class="edr"><button class="btn line sm" data-act="crun" ${U.running ? 'disabled' : ''}>${ic('play', 16)}${U.running ? 'Ejecutando…' : 'Ejecutar'}</button>${U.code !== st.code ? '<button class="link" data-act="creset">Volver a empezar</button>' : ''}</div>`;
    const wait = U.running && window.PY && window.PY.state() === 'loading' ? '<p class="mute edwait">Preparando Python: la primera vez tarda unos segundos.</p>' : '';
    return input + editor(U.code, { ro: U.checked }) + tools + wait + console_(U.out);
  }
  /* ---------- listen: the phrase is said in English, as many times as you want and slower too ---------- */
  function sayBtns(L, slowToo) {
    const live = window.SDVOX && window.SDVOX.ok;
    return live ? `<div class="sayb"><button class="btn hue h${L.color} sayp" data-act="lsay">${ic('audio', 22)}Escuchar</button>${slowToo ? `<button class="btn line" data-act="lsayslow">${ic('audio', 18)}Más lento</button>` : ''}</div>` : '';
  }
  function listenIA(st, U, L) {
    const live = window.SDVOX && window.SDVOX.ok;
    /* without a voice on this device the phrase is shown: the exercise turns into reading */
    const shown = !live || U.checked ? `<p class="heardt"><em>${esc(st.say)}</em></p>` : '';
    return sayBtns(L, true) + shown + choiceIA(st, U);
  }
  function dialogIA(st, U) {
    const who = [...new Set(st.chat.map(l => l[0]))];
    const lines = st.chat.map(l => {
      /* your lines on the right: the ones said by Vos, or every other speaker when nobody is called that */
      const me = who.some(x => /^vos$/i.test(x)) ? /^vos$/i.test(l[0]) : who.indexOf(l[0]) % 2 === 1; const gap = BLANK.test(l[1]);
      const pick = gap && U.pick != null ? st.options[U.pick] : null;
      const body = gap ? (pick ? inline(pick) : '<span class="gap" aria-label="Falta esta línea">…</span>') : inline(l[1]);
      return `<div class="dlb${me ? ' me' : ''}${gap ? ' gapl' : ''}${gap && U.checked ? (U.ok ? ' ok' : ' bad') : ''}"><small>${esc(l[0])}</small><p>${body}</p></div>`;
    }).join('');
    return `<div class="chat">${lines}</div>${choiceIA(st, U)}`;
  }
  function typeIA(st, U, L) {
    const ctx = st.text ? `<p class="tyt">${inline(st.text)}</p>` : '';
    const ok = U.checked ? (U.ok ? ' ok' : ' bad') : '';
    return (st.say ? sayBtns(L, true) : '') + ctx + `<input class="tin${ok}${st.exact ? ' mono' : ''}" data-f="typed" value="${esc(U.val || '')}" ${U.checked ? 'readonly' : ''} autocomplete="off" autocapitalize="${st.exact ? 'off' : 'sentences'}" spellcheck="false" enterkeyhint="done" aria-label="Tu respuesta" placeholder="${st.exact ? 'Lo que muestra el programa' : 'Escribí acá'}">`;
  }
  function numberIA(st, U) {
    const ctx = st.text ? `<p class="tyt">${inline(st.text)}</p>` : '';
    const ok = U.checked ? (U.ok ? ' ok' : ' bad') : '';
    const pre = st.unit && st.unit !== '%' ? `<span class="nu">${esc(st.unit)}</span>` : '';
    const post = st.unit === '%' ? '<span class="nu">%</span>' : '';
    return ctx + `<label class="nin${ok}">${pre}<input data-f="typed" value="${esc(U.val || '')}" inputmode="decimal" autocomplete="off" enterkeyhint="done" ${U.checked ? 'readonly' : ''} aria-label="Tu resultado${st.unit ? ', en ' + (st.unit === '%' ? 'por ciento' : st.unit) : ''}" placeholder="0">${post}</label>`;
  }
  /* ---------- a sheet: the table of a card or an exercise, and the formula to write in it ---------- */
  /* a cell tapped shows its formula; in an exercise, the cell asked about shows a ? until the answer is checked */
  function sheetOf(st, L, k, done, U) {
    if (!st.grid || !window.XL) return '';
    const sel = L && L.xsel && L.xsel.k === k ? L.xsel.a : null;
    return window.XL.html(st, { tap: true, sel, done: U ? U.checked : done });
  }
  const FXK = ['=', '(', ')', ';', ':', '$', '"', '&', '+', '-', '*', '/', '>', '<', ','];
  /* the name being typed at the caret, for the suggestions */
  const typingName = U => { const m = /(?:^|[^A-Za-zÁÉÍÓÚÑáéíóúñ0-9_.$"])([A-Za-zÁÉÍÓÚÑáéíóúñ][A-Za-zÁÉÍÓÚÑáéíóúñ.]*)$/.exec(String(U.val || '').slice(0, U.caret == null ? undefined : U.caret)); return m ? m[1] : ''; };
  function formulaIA(st, U) {
    const X = window.XL; if (!X) return '<div class="warn">No se pudo abrir la planilla. Probá cerrar y volver a abrir la lección.</div>';
    /* while a name is half written, its error is not shown yet: the person is still typing */
    const name = U.checked ? '' : typingName(U);
    const sug = name ? X.suggest(name, 4) : [];
    const midway = !!(sug.length && U.pv && U.pv.msg && !U.syn);
    const vals = U.checked ? U.res : midway ? null : U.pv && U.pv.vals;
    const grid = X.html(st, { vals, cells: true, done: U.checked });
    const ok = U.checked ? (U.ok ? ' ok' : ' bad') : '';
    const bar = `<label class="xfin${ok}"><span class="xfa">${esc(st.cell)}</span><input id="xfx" data-f="fx" value="${esc(U.val || '')}" ${U.checked ? 'readonly' : ''} autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="done" aria-label="Fórmula para la celda ${esc(st.cell)}" aria-describedby="xlive"></label>`;
    if (U.checked) return grid + bar;
    const sugs = sug.length ? `<div class="xsugs" role="toolbar" aria-label="Funciones que empiezan con ${esc(name.toUpperCase())}">${sug.map(n => `<button class="xsug" data-act="xfn" data-v="${esc(n)}" data-n="${name.length}" tabindex="-1">${esc(n)}(</button>`).join('')}</div>` : '';
    const keys = `<div class="edk xk" role="toolbar" aria-label="Signos para la fórmula">${FXK.map(k => `<button class="edkb" data-act="xkey" data-v="${esc(k)}" tabindex="-1" aria-label="Escribir ${esc(k)}">${esc(k)}</button>`).join('')}</div>`;
    const ts = X.targets(st);
    let live = '';
    if (U.syn) live = `<span class="e">${esc(U.syn)}</span>`;
    else if (midway) live = 'Seguí escribiendo, o elegí una función de la lista.';
    else if (U.pv && U.pv.msg && U.pv.vals) live = `<span class="e">${esc(U.pv.msg)}</span>`;
    else if (U.pv && U.pv.vals && U.pv.vals.length) {
      const v = U.pv.vals[0]; const fmt = (st.fmt || {})[X.colName(ts[0].c)] || '';
      const shown = X.isArr(v) ? (v.h > 1 || v.w > 1 ? 'varios valores, que ocupan las celdas de al lado' : X.show(v.v[0][0], fmt)) : X.show(v, fmt);
      live = `${esc(st.cell)} da <b>${esc(shown || 'una celda vacía')}</b>${ts.length > 1 ? ', y la fórmula se copia hasta ' + esc(st.fill.split(':')[1]) : ''}.`;
    }
    const tip = `<p class="mute xtip">Tocá una celda para escribir su dirección en la fórmula.</p>`;
    return grid + bar + sugs + keys + `<p class="xlive" id="xlive" aria-live="polite">${live}</p>` + (st.fill && !(U.pv && U.pv.vals) ? `<p class="mute xtip">La fórmula de ${esc(st.cell)} se copia hacia ${esc(st.fill.split(':')[1])}: pensá qué tiene que quedar fijo con $.</p>` : '') + tip;
  }
  function classifyIA(st, U) {
    return `<div class="cls">${U.order.map(i => {
      const it = st.items[i]; const got = U.cls[i];
      const state = U.checked ? (got === it[1] ? ' ok' : ' bad') : '';
      return `<div class="clr${state}"><span class="clt">${inline(it[0])}</span><span class="clb" role="group" aria-label="${esc(it[0])}">${st.cats.map((c, ci) => `<button class="clc" data-act="lcls" data-k="${i}" data-v="${ci}" aria-pressed="${got === ci}" ${U.checked ? 'disabled' : ''}>${esc(c)}</button>`).join('')}</span></div>`;
    }).join('')}</div>`;
  }
  const KEYS = { choice: 'Atajos: teclas 1 a 4 para elegir y Enter para comprobar.', tf: 'Atajos: V o F para elegir y Enter para comprobar.', fill: 'Atajos: números para poner las piezas, Borrar para sacar la última y Enter para comprobar.', order: 'Atajos: números para elegir, Borrar para sacar el último y Enter para comprobar.',
    listen: 'Atajos: teclas 1 a 4 para elegir, E para escuchar y Enter para comprobar.', dialog: 'Atajos: teclas 1 a 4 para elegir y Enter para comprobar.',
    code: 'En el editor: Tab agrega sangría, Ctrl + Enter ejecuta y Esc sale del editor.', type: 'Atajo: Enter para comprobar.', number: 'Atajo: Enter para comprobar.', formula: 'Atajo: Enter para comprobar.' };
  function fbar(S, L, st, U, e) {
    if (!U.checked) {
      if (st.type === 'match') return `<div class="fb"><div class="in"><p class="fbt">Tocá un elemento de cada columna para unirlos.</p></div></div>`;
      return `<div class="fb"><div class="in"><button class="btn block hue h${L.color}" data-act="lcheck" ${ready(st, U) ? '' : 'disabled'}>Comprobar</button></div></div>`;
    }
    const ok = U.ok; const clean = st.type === 'match' ? U.miss === 0 : ok;
    const flag = flagLink(S, L, st);
    const h = e ? (clean ? `${ic('check', 22, 3)}La respondiste bien` : ok ? `${ic('check', 22, 3)}Resuelta, con ${plural(U.miss, 'error', 'errores')}` : `${ic('close', 22, 3)}No era así`)
      : clean ? (L.run >= 3 ? `Bien. ${L.run} seguidas.` : PRAISE[L.k % PRAISE.length])
      : ok ? `Listo, con ${plural(U.miss, 'error', 'errores')}.`
      : 'No es así.';
    const block = st.type === 'order' || st.type === 'code' || st.type === 'classify';
    const what = st.type === 'formula' && !ok && U.verdict ? `<p class="cwhy">${esc(U.verdict.msg)}</p>` : st.type === 'code' && !ok && U.verdict ? `<p class="cwhy">${esc(U.verdict.msg)}${U.verdict.line ? ` <code>${esc(U.verdict.line)}</code>` : ''}</p>${U.verdict.kind === 'output' && st.expect != null ? `<div class="cmp"><div><small>Tenía que mostrar</small><pre>${esc(st.expect.replace(/\n$/, ''))}</pre></div><div><small>Tu programa mostró</small><pre>${esc(((U.out && U.out.out) || '').replace(/\n$/, '')) || '<i>nada</i>'}</pre></div></div>` : ''}` : '';
    const fix = ok ? '' : `${what}<div class="fans"><b>${st.type === 'code' || st.type === 'formula' ? 'Una solución' : 'Respuesta correcta'}</b>${block ? answerHTML(st) : `<span>${answerHTML(st)}</span>`}</div>`;
    const why = st.why ? `<p class="why">${inline(st.why)}</p>` : '';
    const again = ok || (e && !L.retry.includes(e.k)) ? '' : `<p class="fbn">${ic('review', 15)}Te la volvemos a preguntar antes de terminar.</p>`;
    if (e) return `<div class="fb ${ok ? 'ok' : 'no'}"><div class="in"><h3>${h}</h3>${fix}${why}${again}${navRow(L)}${flag}</div></div>`;
    const fresh = !U.seen;
    const offer = !ok && (L.miss || 0) >= 2 && (L.review ? !!(st.rc && st.rs) : cardBefore(L, L.k));
    const mini = offer ? H.img(H.pose('tarjeta', { stones: L.stones }), 64, H.LABEL.tarjeta)
      : ok ? H.play(H.frames('salta', { stones: L.stones }), 64, 'Hito salta de contento', '', fresh, 150)
      : H.play(H.frames('tambalea', { stones: L.stones }), 64, 'A Hito se le corre la piedra de arriba y la vuelve a acomodar', '', fresh, 200);
    const tip = offer ? `<p class="fbn">${ic('book', 15)}Dos seguidas que no salen: releer la tarjeta suele ayudar.</p>` : '';
    const btns = `<div class="fbr">${offer ? `<button class="btn line" data-act="lread">${ic('book', 18)}Releer</button>` : ''}<button class="btn ${ok ? 'okb' : 'badb'}" data-act="lnext">Seguir</button></div>`;
    return `<div class="fb ${ok ? 'ok' : 'no'}${fresh ? ' pop' : ''}"><div class="in" role="status"><div class="fbh">${mini}<div><h3>${h}</h3>${ok ? why : ''}</div></div>${ok ? '' : fix + why}${again}${tip}${btns}${flag}</div></div>`;
  }
  /* a mistake in an exercise goes straight to us by email, saying where it is: the lesson, the step and the question */
  function flagLink(S, L, st) {
    const to = window.PLAT && window.PLAT.contact; if (!to) return '';
    const where = [st.rs || (L.s && L.s.id) || '', L.set ? 'ejercicios alternativos' : '', 'paso ' + ((L.k | 0) + 1)].filter(Boolean).join(' · ');
    const q = String(st.q || '').replace(/[*`]/g, '').replace(/\s+/g, ' ').slice(0, 300);
    const body = `Contanos qué está mal:\n\n\n---\n${where}\n${q}\nSendero ${S.version || ''} · ${S.native ? 'app de Android' : 'web'}`;
    return `<a class="fbflag" href="mailto:${esc(to)}?subject=${encodeURIComponent('Un error en una lección')}&amp;body=${encodeURIComponent(body)}">¿Ves un error en este ejercicio? Avisanos</a>`;
  }
  const cardBefore = (L, k) => { for (let j = k - 1; j >= 0; j--) if (L.steps[j].type === 'learn') return true; return false; };
  function exView(S, L, st, U, e) {
    const [icn, label] = KIND[st.type] || KIND.choice;
    const ctx = L.review ? `<p class="mute rvctx">${esc(st.rcourse || '')}${st.rt ? ', ' + esc(st.rt) : ''}</p>` : '';
    const from = e ? e.from : L.from; const k = e ? e.k : L.k;
    const canRead = L.review ? !!(st.rc && st.rs) : cardBefore(L, k);
    const again = (from === 'retry' ? `<span class="chip bad">${ic('review', 14)}Otra vez</span>` : '')
      + (canRead ? `<button class="chipb" data-act="lread" aria-label="Releer el concepto">${ic('book', 16)}<span>Releer</span></button>` : '');
    const code = st.code && st.type !== 'fill' && st.type !== 'code' ? codeBlock(st.code) : '';
    const grid = st.type !== 'formula' ? sheetOf(st, L, k, false, U) : '';
    const ia = { choice: choiceIA, tf: tfIA, fill: fillIA, order: orderIA, match: matchIA, code: codeIA, listen: listenIA, dialog: dialogIA, type: typeIA, number: numberIA, classify: classifyIA, formula: formulaIA }[st.type](st, U, L);
    const hint = st.hint && !U.checked ? (U.hint ? `<p class="hintt">${ic('bulb', 18)}<span>${inline(st.hint)}</span></p>` : `<button class="link hintb" data-act="lhint">${ic('bulb', 16)}Ver una pista</button>`) : '';
    return `<main class="lsn h${L.color}${L.anim ? ' enter' : ''}">${ctx}<div class="lk"><span class="kick">${ic(icn, 16)}${label}</span>${again ? `<span class="lkr">${again}</span>` : ''}</div><h1 class="qq">${inline(st.q)}</h1>${code}${grid}<div class="ia is-${st.type}">${ia}</div>${hint}${KEYS[st.type] && !U.checked ? `<p class="keys">${KEYS[st.type]}</p>` : ''}</main>${fbar(S, L, st, U, e)}`;
  }
  function lesson(S) {
    const L = S.ls; if (!L) return '<main class="lsn"></main>';
    const head = lhead(S, L);
    if (L.loading) return head + `<main class="lsn h${L.color}"><div class="lwait"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><p class="mute">Abriendo la lección…</p></div></main>`;
    const e = L.back != null ? L.hist[L.back] : null;
    if (e) { const st = L.steps[e.k]; return head + (st.type === 'learn' ? learnView(S, L, st, e) : exView(S, L, st, e.U, e)); }
    if (L.k == null || L.k < 0) return head + waitBox(S, L);
    const st = L.steps[L.k];
    return head + (st.type === 'learn' ? learnView(S, L, st, null) : exView(S, L, st, L.cur, null));
  }

  /* ---------- achievements: a medal in the colour of its step, and four stones for the steps ---------- */
  const medal = (a, tier) => `<span class="amed t${tier}" aria-hidden="true">${a.icon === 'flame' ? flame(24) : ic(a.icon, 22, 2.4)}</span>`;
  const pips = (tier, label) => `<span class="pips" role="img" aria-label="${label || `Paso ${tier} de 4`}">${[1, 2, 3, 4].map(k => `<i class="${k <= tier ? 'on' : ''}"></i>`).join('')}</span>`;
  /* after a lesson or a review: one line for each challenge it completed and each achievement reached, and nothing when there are none */
  function gains(S, R) {
    const Q = R.quests; const rows = [];
    (Q ? Q.done : []).forEach(t => rows.push(`<li><span class="gk">${ic('target', 18)}</span><div><small>Desafío de hoy</small><b>${esc(t)}</b></div><span class="gp">+${Q_PTS}</span></li>`));
    if (Q && Q.all) rows.push(`<li><span class="gk">${ic('spark', 18)}</span><div><small>Desafíos de hoy</small><b>Completaste los tres</b></div><span class="gp">+${Q_BONUS}</span></li>`);
    (R.ach || []).forEach(a => rows.push(`<li class="achc">${medal(a, a.tier)}<div><small>Logro nuevo</small><b>${esc(a.name)}</b><span class="mute">${esc(a.text)}.</span></div>${pips(a.tier)}</li>`));
    return rows.length ? `<ul class="gl">${rows.join('')}</ul>` : '';
  }
  /* what Hito says at the end: how it went, in words; the numbers are in the boxes below */
  const cheer = (right, n) => (!n ? 'Hecho.' : right === n ? 'Sin un solo error.' : right / n >= 0.75 ? 'Muy bien.' : right / n >= 0.5 ? 'Bien. Vas aprendiendo.' : 'Así se aprende.');
  /* the exercises with their answers, folded until you open them */
  const resRow = (st, ok) => `<li><span class="mk ${ok ? 'ok' : 'no'}">${ic(ok ? 'check' : 'close', 15, 3)}</span><div><b>${inline(st.q)}</b><span class="mute">${answerLine(st)}</span></div></li>`;
  const folded = (R, title, rows) => `<section class="miss"><button class="mrow" data-act="missx" aria-expanded="${!!R.open}"><span class="gk">${ic('review', 18)}</span><span><b>${title}</b><small>${R.open ? 'Ocultar las respuestas' : 'Ver las respuestas'}</small></span>${ic('down', 18)}</button>${R.open ? `<ul class="rlist">${rows}</ul>` : ''}</section>`;
  const gained = R => R.xp + (R.quests ? R.quests.pts : 0);

  /* ---------- end of a lesson or a review ---------- */
  function stat(cls, label, value) { return `<div class="lt ${cls}"><small>${label}</small><b>${value}</b></div>`; }
  function reviewDone(S, R) {
    const rc = R.cid && S.courses.find(k => k.id === R.cid); const left = rc ? reviewDue(rc) : reviewCount(S.courses); const nextDay = reviewNext(rc ? [rc] : S.courses); const cidA = rc ? ` data-cid="${esc(rc.id)}"` : '';
    const pr = R.practice;
    return `<header class="ftb"><div class="ttl"><b>${pr ? 'Práctica terminada' : 'Repaso terminado'}</b><small>${rc ? esc(rc.topic) : 'Todos tus cursos'}</small></div></header>
<main class="res lend h${rc ? rc.color : 0}"><div class="hstage"><p class="say soft">${cheer(R.right, R.n)}</p>${H.play(H.frames('festeja', { stones: stonesOf(rc || S.course) }), 140, 'Hito festeja con las manos arriba', '', S.fresh, 150)}</div>
<h1>${pr ? 'Práctica hecha' : R.mastered ? plural(R.mastered, 'ejercicio dominado', 'ejercicios dominados') : 'Repaso hecho'}</h1><p class="lead2">${pr ? `Cuenta como una lección para tu meta de hoy.${R.mastered ? ' ' + (R.mastered === 1 ? 'Un ejercicio quedó aprendido y sale del repaso.' : R.mastered + ' ejercicios quedaron aprendidos y salen del repaso.') : ''}` : `${R.mastered ? (R.mastered === 1 ? 'Lo resolviste bien cinco veces, con días de por medio: sale del repaso. ' : 'Los resolviste bien cinco veces, con días de por medio: salen del repaso. ') : R.right ? 'Los que resolviste bien vuelven más adelante. ' : ''}${left ? (left === 1 ? 'Para hoy te queda 1 ejercicio.' : 'Para hoy te quedan ' + left + ' ejercicios.') : nextDay ? 'Por hoy no queda nada: lo próximo vuelve ' + whenIs(nextDay) + '.' : 'No te queda nada para repasar.'}`}</p>
<div class="lstats">${stat('xp', 'Puntos', '+' + gained(R))}${stat('ac', 'Bien de entrada', R.right + ' de ' + R.n)}${stat('st', 'Racha', flame(20) + streakOf(S.profile))}</div>
${gains(S, R)}${wearCard(S, R.wear)}${R.items.length ? folded(R, plural(R.items.length, 'ejercicio repasado', 'ejercicios repasados'), R.items.map(({ st, ok }) => resRow(st, ok)).join('')) : ''}</main>
<div class="cta"><div class="in">${R.stone ? `<button class="btn pri" data-act="stone">Seguir</button>` : `<button class="btn line" data-act="tab" data-v="${pr ? 'home' : 'review'}">Volver</button>${left && !pr ? `<button class="btn pri" data-act="rvgo"${cidA}>Repasar otra vez</button>` : `<button class="btn pri" data-act="tab" data-v="home">Ir al inicio</button>`}`}</div></div>`;
  }
  function done(S) {
    const R = S.res; if (!R) return '';
    if (R.review) return reviewDone(S, R);
    const c = S.courses.find(k => k.id === R.cid) || S.course; if (!c) return '';
    const nextLv = c.levels[R.li + 1];
    const head = R.n && R.acc === 1 ? 'Lección perfecta' : 'Lección completa';
    const sub = R.levelUp ? 'Con esta completaste el nivel.' : R.next ? `Sigue: ${esc(R.next.title)}.` : 'Volvé al camino para ver lo que sigue.';
    const main = R.stone ? `<button class="btn hue" data-act="stone">Seguir</button>`
      : R.levelUp ? `<button class="btn hue" data-act="flag" data-li="${R.li}">${nextLv && nextLv.units ? 'Subir de nivel' : 'Ver tu logro'}</button>`
      : R.next ? `<button class="btn hue" data-act="open" data-sid="${esc(R.next.id)}">Siguiente lección</button>`
      : `<button class="btn hue" data-act="back">Volver al camino</button>`;
    /* the next screen tells about the level, so this one only says it */
    const missed = R.missed.length ? folded(R, `${plural(R.missed.length, 'ejercicio vuelve', 'ejercicios vuelven')} en tu repaso`, R.missed.map(st => resRow(st, false)).join('')) : '';
    return `<header class="ftb h${c.color}"><button class="ib" data-act="back" aria-label="Volver al camino">${ic('close')}</button><div class="ttl"><b class="one">${esc(R.title)}</b><small>${esc(c.topic)}</small></div></header>
<main class="res lend h${c.color}"><div class="hstage"><p class="say soft">${cheer(R.right, R.n)}</p>${H.play(H.frames('festeja', { stones: stonesOf(c, R.li) }), 150, 'Hito festeja con las manos arriba', '', S.fresh, 150)}</div><h1>${head}</h1><p class="lead2">${sub}</p>
<div class="lstats">${stat('xp', 'Puntos', '+' + gained(R))}${stat('ac', 'Aciertos', pctOf(R.acc) + '%')}${stat('st', 'Racha', flame(20) + streakOf(S.profile))}</div>
${gains(S, R)}${wearCard(S, R.wear)}${missed}<button class="link rdl" data-act="read" data-sid="${esc(R.sid)}" data-cid="${esc(c.id)}">${ic('book', 17)}Releer las tarjetas de esta lección</button></main>
<div class="cta"><div class="in"><button class="btn line" data-act="lagain">${c.cat ? 'Practicar otra vez' : 'Repetir'}</button>${main}</div></div>`;
  }
  /* something new for Hito's wardrobe */
  const worn = (S, id) => !!S.profile.wear && (S.profile.wear.head === id || S.profile.wear.neck === id);
  const wearPic = it => H.pose('hola', it.slot === 'head' ? { head: it.id, neck: 'naranja' } : { head: null, neck: it.id });
  function wearCard(S, ids) {
    const its = (ids || []).map(id => WARDROBE.find(w => w.id === id)).filter(Boolean); if (!its.length) return '';
    const it = its[0]; const on = worn(S, it.id);
    return `<div class="card wearc">${H.img(wearPic(it), 72, 'Hito con ' + it.name.toLowerCase())}<div><small class="kick2">Nuevo en el armario</small><b>${esc(its.map(x => x.name).join(', '))}</b><span class="mute">${esc(its.map(x => x.d).join('. '))}.</span></div><button class="btn sm ${on ? 'line' : 'pri'}" data-act="wear" data-v="${it.id}" aria-pressed="${on}"${on && it.slot === 'neck' ? ' disabled' : ''}>${on ? (it.slot === 'head' ? 'Sacárselo' : 'Puesto') : 'Ponérselo'}</button></div>`;
  }

  /* ---------- the day's stone falls into the week's pile ---------- */
  function stone(S) {
    const R = S.res; const X = R && R.stone; if (!X) return '';
    const p = S.profile; const n = X.kinds.length; const full = n >= 7;
    const best = X.streak > 1 && X.streak >= (p.best || 0);
    const say = full ? 'Siete de siete. Quedó plantada.' : X.streak > 1 ? `${X.streak} días seguidos.${best ? ' Tu mejor racha.' : ''}` : n === 1 ? 'Primera piedra de la semana.' : 'Una piedra más en tu pila.';
    const weeks = Math.min(X.weeks || 0, 4);
    const rewards = full ? `<div class="rwd"><div class="rwi">${H.img(H.wedge(), 36)}<div><b>${X.plant && X.plant.cuna ? 'Ganaste una cuña' : `Tenés ${plural(X.cunas, 'cuña', 'cuñas')}, el máximo`}</b><small>${X.plant && X.plant.cuna ? 'Sostiene tu pila un día sin estudiar.' : 'Cada una sostiene tu pila un día sin estudiar.'}</small></div></div>
<div><div class="rwt"><b>Bufanda de lana</b><small>${weeks >= 4 ? 'Ya es tuya' : `${weeks} de 4 semanas`}</small></div><div class="pbar brandbar"><i style="width:${weeks / 4 * 100}%"></i></div></div></div>` : '';
    const alt = full ? 'La última piedra cae sobre la pila, que queda completa con siete, y Hito festeja con las manos arriba' : `La piedra de hoy cae en su lugar arriba de la pila, que queda con ${plural(n, 'piedra', 'piedras')}, y Hito festeja`;
    const go = R.review ? ['Ir al inicio', 'tab" data-v="home'] : R.levelUp ? ['Seguir', 'afterstone'] : R.next ? ['Siguiente lección', 'afterstone'] : ['Volver al camino', 'back'];
    const cta = full ? `<button class="btn line" data-act="${go[1]}">${go[0] === 'Siguiente lección' ? 'Seguir' : go[0]}</button><button class="btn pri" data-act="trail">Ver tu sendero</button>`
      : `${!R.review && R.next && !R.levelUp ? `<button class="btn line" data-act="back">Camino</button>` : ''}<button class="btn pri" data-act="${go[1]}">${go[0]}</button>`;
    return `<header class="ftb"><button class="ib" data-act="${R.review ? 'tab" data-v="home' : 'back'}" aria-label="${R.review ? 'Ir al inicio' : 'Volver al camino'}">${ic('close')}</button><div class="ttl"><b>${full ? 'Semana completa' : 'Tu semana'}</b><small>${plural(n, 'piedra', 'piedras')} de 7</small></div></header>
<main class="res lend stn"><div class="hstage"><p class="say soft">${say}</p>${H.play(H.sceneDrop({ kinds: X.kinds }), 320, alt, 'scn', S.fresh, 190)}</div>
<p class="kick3">${full ? 'Semana completa' : 'Piedra de hoy'}</p><h1>${full ? 'Plantaste un hito en tu sendero' : `${days(X.streak)} de racha`}</h1>
<p class="lead2">${full ? 'Queda ahí aunque después se corte la racha.' : `${plural(7 - n, 'piedra más', 'piedras más')} y la semana queda plantada en tu sendero.`}</p>
${MILESTONES[X.streak] ? `<div class="card msc">${flame(34)}<div><small class="kick2">Hito de racha: ${days(X.streak)}</small><b>${MILESTONES[X.streak]}</b></div></div>` : ''}${window.V1.weekDots(p)}${rewards}</main>
<div class="cta"><div class="in">${cta}</div></div>`;
  }

  function levelup(S) {
    const c = S.course; const li = S.lv; const lv = c.levels[li]; const next = c.levels[li + 1];
    const ss = sessionsOf(lv); const ps = ss.map(s => c.progress[s.id]).filter(Boolean);
    const acc = ps.length ? ps.reduce((a, p) => a + accOf(p), 0) / ps.length : 0; const weak = (c.weak || []).slice(-6);
    const strk = streakOf(S.profile);
    const pics = next ? H.frames('piedra', { stones: stonesOf(c, li) }) : H.frames('cumbre');
    const open = !!(next && next.units);
    return `<header class="ftb h${c.color}"><button class="ib" data-act="back" aria-label="Volver al camino">${ic('close')}</button><div class="ttl"><b class="one">${esc(c.topic)}</b><small>${next ? 'Nivel completo' : 'Curso completo'}</small></div></header>
<main class="res lend lvl h${c.color}"><div class="hstage"><p class="say soft">${open ? `Una piedra más. Ahora, ${esc(next.name)}.` : next ? 'Una piedra más.' : 'Llegamos a la cumbre.'}</p>${H.play(pics, 150, next ? 'Una piedra nueva cae sobre la cabeza de Hito y queda en su lugar' : H.LABEL.cumbre, '', S.fresh, 300)}</div>
<p class="kick3">${next ? 'Nivel completo' : 'Curso completo'}</p><h1>${next ? 'Completaste ' + esc(lv.name) : 'Terminaste ' + esc(c.topic)}</h1>
<div class="tiles"><div><b>${ss.length}</b><span>lecciones</span></div><div><b>${pctOf(acc)}%</b><span>aciertos</span></div><div><b>${days(strk)}</b><span>de racha</span></div></div>
${!next && certsOf([c]).some(x => x.course) ? `<button class="btn hue certb" data-act="cert" data-cid="${esc(c.id)}" data-li="-1">${ic('medal', 20)}Ver tu certificado del curso</button>` : ''}<button class="btn line certb" data-act="cert" data-cid="${esc(c.id)}" data-li="${li}">${ic('medal', 20)}${next ? 'Ver tu certificado' : 'Ver tu certificado del nivel'}</button>
${weak.length ? `<div class="sec"><h3 style="font-size:18px">Para reforzar</h3><p class="mute">Estos temas te costaron más. Los ejercicios que fallaste vuelven en el repaso.</p><div class="chips">${weak.map(w => `<span class="chip">${esc(w)}</span>`).join('')}</div></div>` : ''}
<p class="lead2">${open ? `${esc(next.name)} ya está en tu camino.` : next ? (c.cat ? `${esc(next.name)} está en preparación. Cuando esté listo, aparece en tu camino; mientras, podés practicar lo que ya hiciste.` : 'Este curso de prueba no suma niveles nuevos. Para seguir, elegí un curso del catálogo.') : `Recorriste el camino completo, de ${esc(c.levels[0].name)} a ${esc(lv.name)}. Hito plantó la bandera.`}</p></main>
<div class="cta"><div class="in"><button class="btn line" data-act="back">Camino</button>${open ? `<button class="btn hue" data-act="levelnext">Seguir con ${esc(next.name)}</button>` : next && c.cat ? `<button class="btn hue" data-act="practice">Práctica corta</button>` : `<button class="btn pri" data-act="new">Nuevo curso</button>`}</div></div>`;
  }

  /* ---------- reading: every concept card of a lesson, or the reading of a lesson done before the change ---------- */
  const cardHTML = (cd, label) => `<article class="lcard">${label ? `<small class="rdn">${label}</small>` : ''}${cd.title ? `<h2>${inline(cd.title)}</h2>` : ''}<div class="ltext">${md(cd.text)}</div>${sheetOf(cd, null, -1, true)}${cd.code ? codeBlock(cd.code) : ''}</article>`;
  function read(S) {
    const R = S.rd; if (!R) return '';
    const c = S.courses.find(k => k.id === R.cid); if (!c) return '';
    const s = R.s; const done = s.st === 'done';
    const tts = S.voice && !R.loading && (R.cards.length || R.doc) ? `<button class="chipb" data-act="lspeak" aria-pressed="${!!S.ttsState}">${ic('audio', 16)}<span class="t">${S.ttsState ? 'Detener' : 'Escuchar'}</span></button>` : '';
    const n = R.cards.length;
    let body;
    if (R.loading) body = `<div class="lwait"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><p class="mute">Buscando la lectura…</p></div>`;
    else if (n) body = `<p class="mute">${n === 1 ? 'La tarjeta de concepto' : 'Las ' + n + ' tarjetas de concepto'} de esta lección, para leer sin ejercicios.</p>${R.cards.map((cd, i) => cardHTML(cd, n > 1 ? 'Tarjeta ' + (i + 1) + ' de ' + n : '')).join('')}`
      + (R.doc ? `<details class="rdold"><summary>La lectura que tenía antes esta lección</summary><div class="ltext">${md(R.doc)}</div></details>` : '');
    else if (R.doc) body = `<p class="mute">La lectura de esta lección, de antes de que fueran interactivas.</p><article class="lcard rdoc"><div class="ltext">${md(R.doc)}</div></article>${R.note ? `<div class="card soft"><b>Tu nota</b><p style="margin-top:6px;white-space:pre-wrap">${esc(R.note)}</p></div>` : ''}`;
    else if (R.failed) body = `<div class="empty"><span class="tile h${c.color}">${ic('book', 22)}</span><h3>No pudimos cargar las tarjetas</h3><p class="mute">Revisá tu conexión y volvé a abrir la lectura.</p></div>`;
    else body = `<div class="empty"><span class="tile h${c.color}">${ic('book', 22)}</span><h3>Todavía no hay nada para leer</h3><p class="mute">${c.cat ? 'Esta lección todavía no está lista.' : 'Las tarjetas se guardan cuando hacés la lección. Hacela una vez y después vas a poder releerlas acá.'}</p></div>`;
    return `<header class="ftb h${c.color}"><button class="ib" data-act="rdback" aria-label="Volver">${ic('back')}</button><div class="ttl"><b class="one">${esc(s.title)}</b><small>${esc(c.topic)}</small></div></header>
<main class="rd h${c.color}"><div class="lk"><span class="kick">${ic('book', 16)}Lectura</span>${tts}</div><h1>${esc(s.title)}</h1>${body}</main>
<div class="cta"><div class="in"><button class="btn line" data-act="rdback">Volver</button>${s.st === 'lock' ? '' : `<button class="btn hue" data-act="open" data-sid="${esc(s.id)}" data-cid="${esc(c.id)}">${done ? (c.cat ? 'Practicar con otros ejercicios' : 'Practicar de nuevo') : 'Hacer la lección'}</button>`}</div></div>`;
  }

  /* ---------- review tab: spaced, what is due today first ---------- */
  function review(S) {
    const due = reviewCount(S.courses); const total = reviewTotal(S.courses); const later = total - due; const nx = reviewNext(S.courses);
    const head = `<section><h1 style="font-size:clamp(30px,4vw,40px);font-weight:800">Repaso</h1><p class="mute" style="margin-top:6px">Lo que fallás vuelve acá. Cada vez que lo resolvés bien, tarda más en volver: al día siguiente, a los 3 días, a la semana y a las dos semanas. Después, sale del repaso.</p></section>`;
    if (!total) return head + `<div class="empty"><span class="tile h2">${ic('check', 22, 3)}</span><h3>No tenés nada para repasar</h3><p class="mute">Cuando falles un ejercicio en una lección, va a aparecer acá.</p></div>`;
    const top = due ? `<section class="rvh"><div class="num">${due}</div><div><h2 style="font-size:22px">Para repasar hoy</h2><p style="margin-top:4px">${later ? plural(later, 'ejercicio más vuelve', 'ejercicios más vuelven') + ' otro día. ' : ''}Mezclamos hasta 10 de todos tus cursos.</p></div><button class="btn" data-act="rvgo">Repasar ahora</button></section>`
      : `<section class="rvh calm"><div class="num">${ic('check', 44, 3)}</div><div><h2 style="font-size:22px">Por hoy, listo</h2><p style="margin-top:4px">${plural(later, 'ejercicio vuelve', 'ejercicios vuelven')} otro día; ${nx ? 'el próximo, ' + whenIs(nx) : 'pronto'}. Si querés, practicá igual con lo que ya hiciste.</p></div><button class="btn" data-act="practice">Practicar igual</button></section>`;
    const rows = S.courses.filter(c => c.review.length).map(c => { const d = reviewDue(c); const l = c.review.length - d; return `<div class="rr h${c.color}"><span class="tile">${ic(nicheIcon(c), 18)}</span><div><b class="one">${esc(c.topic)}</b><small>${d ? d + ' para hoy' : 'Nada para hoy'}${l ? ', ' + l + (l === 1 ? ' para otro día' : ' para otros días') : ''}${c.weak.length ? '. Le cuesta: ' + esc(c.weak.slice(-2).join(', ')) : ''}</small></div>${d ? `<button class="btn sm hue" data-act="rvgo" data-cid="${esc(c.id)}">Repasar</button>` : ''}</div>`; }).join('');
    return head + top + `
<section class="sec"><div class="sech"><h2>Por curso</h2></div><div style="display:grid;gap:10px">${rows}</div></section>`;
  }

  /* ---------- profile tab ---------- */
  /* the trail drawn wide: it scrolls sideways on phones, ending where Hito stands */
  const panorama = (S, cls = '') => {
    const p = S.profile; const planted = (p.planted || []).length; const kinds = pileOf(p);
    const alt = `Tu sendero: ${planted ? plural(Math.min(planted, 4), 'pila de siete piedras plantada', 'pilas de siete piedras plantadas') + ' a lo largo del camino' + (planted > 4 ? ', las cuatro más recientes' : '') : 'todavía sin semanas plantadas'}, y Hito saludando al lado de la pila de esta semana, que tiene ${plural(kinds.length, 'piedra', 'piedras')}. Una ruta punteada sube hasta la bandera de la cumbre.`;
    /* Hito stands in his own small picture over the landscape, so only he moves: he waves now and then */
    const th = H.senderoHito(), [l, t, w] = th.box, pc = v => (v * 100).toFixed(3) + '%';
    return `<div class="trail${cls ? ' ' + cls : ''}" tabindex="0" role="group" aria-label="Tu sendero"><div class="pw">${H.img(H.sendero({ planted, kinds, dark: S.dark, hito: false }), 1312, alt, 'pano')}${H.loop(th, Math.round(1312 * w), '', 'pwv', `left:${pc(l)};top:${pc(t)};width:${pc(w)}`, S.visit)}</div></div>`;
  };
  /* ---------- the account in the own app: optional, with an email and a code ---------- */
  function account(S) {
    const where = S.native ? 'teléfono' : 'navegador';
    const pend = window.PLAT && window.PLAT.pending ? window.PLAT.pending() : 0;
    const box = S.acct
      ? `<div class="card set"><div class="setr"><div><b class="one">${esc(S.acct.email)}</b><small>${pend ? 'Hay cambios que todavía no se guardaron en tu cuenta. Se guardan solos cuando haya conexión.' : 'Tu progreso se guarda en tu cuenta y lo seguís en cualquier dispositivo.'}</small></div>${pend ? '<button class="btn sm line" data-act="syncnow">Guardar ahora</button>' : ''}</div>
${S.acct.pw === false
    ? `<div class="setr"><div><b>Contraseña</b><small>Tu cuenta entra con Google. Si querés, elegí una contraseña para entrar también con tu correo.</small></div><button class="btn sm line" data-act="pwedit">Elegir</button></div>`
    : `<div class="setr"><div><b>Contraseña</b><small>${S.acct.google ? 'Para entrar con tu correo. También podés entrar con Google.' : 'Para entrar desde otros dispositivos.'}</small></div><button class="btn sm line" data-act="pwedit">Cambiar</button></div>`}
<div class="setr"><div><b>Cerrar sesión</b><small>Tu progreso queda en tu cuenta. En este ${S.native ? 'dispositivo' : 'navegador'} se borra.</small></div><button class="btn sm line" data-act="logout">Cerrar sesión</button></div>
<div class="setr"><div><b>Borrar mi cuenta</b><small>Se borran tu cuenta y todo tu progreso, en todos tus dispositivos.</small></div><button class="btn sm line dangerline" data-act="delacct">Borrar</button></div></div>`
      : `<div class="card acctc"><div><b>Tu sesión terminó</b><p class="mute">Entrá de nuevo para guardar en tu cuenta lo que hiciste en este ${where}.</p></div><button class="btn pri" data-act="login">Entrar</button></div>`;
    /* comments by email, with the version and where the app runs; nothing else of the person goes in it */
    const to = window.PLAT && window.PLAT.contact;
    const fbBody = `\n\n\n---\nSendero ${S.version || ''} · ${S.native ? 'app de Android' : 'web'}`;
    const talk = to ? `<section class="sec" id="comentarios"><div class="sech"><h2>Comentarios</h2></div><div class="card set"><div class="setr"><div><b>Escribinos</b><small>Algo que no anda, un error en una lección o una idea para mejorar: lo leemos todo.</small></div><a class="btn sm line" href="mailto:${esc(to)}?subject=${encodeURIComponent('Comentarios sobre Sendero')}&amp;body=${encodeURIComponent(fbBody)}">Escribir</a></div></div></section>` : '';
    return `<section class="sec" id="cuenta"><div class="sech"><h2>Cuenta</h2></div>${box}</section>${talk}
<p class="mute foot">${legal(S, 'terminos', 'Términos y condiciones')} · ${legal(S, 'privacidad', 'Privacidad')} · ${legal(S, 'licencias', 'Licencias y créditos')}${S.version ? ` · Versión ${esc(S.version)}` : ''}<br>Las fotos de las portadas son de Unsplash.</p>`;
  }
  function profile(S) {
    const p = S.profile; const done = S.courses.reduce((a, k) => a + stats(k).done, 0);
    const seg = (act, vals, cur, fmt, label) => `<div class="seg" role="group"${label ? ` aria-label="${label}"` : ''}>${vals.map(v => `<button data-act="${act}" data-v="${v}" aria-pressed="${cur === v}">${fmt(v)}</button>`).join('')}</div>`;
    const planted = (p.planted || []).length; const cunas = p.cunas || 0; const wear = p.wear || {};
    const own = WARDROBE.filter(it => { const [a, b] = progressOf(p, it); return a >= b; }).length;
    const arm = WARDROBE.map(it => {
      const [a, b] = progressOf(p, it); const has = a >= b; const on = worn(S, it.id);
      const act = !has ? `<div class="aip"><div class="pbar brandbar"><i style="width:${Math.round(a / b * 100)}%"></i></div><small>${b > 1 ? `${a} de ${b}` : 'Todavía no'}</small></div>`
        : it.slot === 'head' ? `<button class="btn sm ${on ? 'line' : 'pri'}" data-act="wear" data-v="${it.id}" aria-pressed="${on}" aria-label="${on ? 'Sacarle' : 'Ponerle'} ${esc(it.name.toLowerCase())} a Hito">${on ? 'Sacárselo' : 'Ponérselo'}</button>`
        : on ? `<span class="chip ok">${ic('check', 14, 3)}Puesto</span>` : `<button class="btn sm pri" data-act="wear" data-v="${it.id}" aria-label="Ponerle ${esc(it.name.toLowerCase())} a Hito">Ponérselo</button>`;
      return `<div class="ai${has ? '' : ' lock'}${on ? ' on' : ''}">${H.img(wearPic(it), 104, has ? 'Hito con ' + it.name.toLowerCase() : '')}<b>${has ? '' : ic('lock', 14)}${esc(it.name)}</b><small>${esc(it.d)}</small>${act}</div>`;
    }).join('');
    const achs = achOf(p); const got = achs.reduce((a, x) => a + x.tier, 0);
    const ach = achs.map(a => `<div class="ach${a.tier ? '' : ' lock'}">${medal(a, a.tier)}<b>${esc(a.name)}</b><small>${a.tier ? esc(a.of(a.tiers[a.tier - 1])) : 'Todavía no'}</small>${pips(a.tier, a.tier ? `Paso ${a.tier} de 4` : 'Ningún paso todavía')}${a.next ? `<div class="aip"><div class="pbar brandbar" aria-hidden="true"><i style="width:${Math.round(Math.min(1, a.v / a.next) * 100)}%"></i></div><small>${a.next - Math.min(a.v, a.next) === 0 ? 'Listo' : `${num(Math.min(a.v, a.next), 0)} de ${num(a.next, 0)}`}</small></div>` : `<span class="chip ok">${ic('check', 14, 3)}Completo</span>`}</div>`).join('');
    const certs = certsOf(S.courses);
    const certList = certs.length ? `<div style="display:grid;gap:10px">${certs.map(ce => `<div class="rr h${ce.color}"><span class="tile">${ic('medal', 18)}</span><div><b class="one">${esc(ce.level)}, ${esc(ce.topic)}</b><small>${esc(fullDate(ce.at))}, ${plural(ce.n, 'lección', 'lecciones')}</small></div><button class="btn sm line" data-act="cert" data-cid="${esc(ce.cid)}" data-li="${ce.li}" aria-label="Ver el certificado de ${esc(ce.level)}, ${esc(ce.topic)}">Ver</button></div>`).join('')}</div>`
      : `<div class="empty"><span class="tile h0">${ic('medal', 22)}</span><p class="mute">Cada nivel que completás te da un certificado con tu nombre, para guardar o compartir. Al terminar todo el curso, otro más: el del curso completo.</p></div>`;
    const remindRow = S.native ? `<div class="setr"><div><b>Recordatorio diario</b><small>${p.remindOn ? `Te avisamos todos los días a las ${esc(p.remind || '19:00')}.` : 'Un aviso en el teléfono todos los días, a la hora que elijas.'}</small></div><div class="rmd"><input class="inp" type="time" data-f="remind" value="${esc(p.remind || '19:00')}" aria-label="Hora del recordatorio"><button class="btn sm line" data-act="remind">${ic('bell', 18)}${p.remindOn ? 'Cambiar la hora' : 'Activar'}</button>${p.remindOn ? '<button class="btn sm line" data-act="remindoff">Desactivar</button>' : ''}</div></div>` : S.dl ? `<div class="setr"><div><b>Recordatorio diario</b><small>Un evento en tu calendario que se repite todos los días, con aviso a la hora que elijas.</small></div><div class="rmd"><input class="inp" type="time" data-f="remind" value="${esc(p.remind || '19:00')}" aria-label="Hora del recordatorio"><button class="btn sm line" data-act="remind">${ic('bell', 18)}Agregar al calendario</button></div></div>` : '';
    return `<section class="me"><img alt="" src="${esc(avatarOf(p))}"><div><h1>${esc(nameFull(p, S.me) || 'Tu cuenta')}</h1><p class="mute">${S.own ? (S.acct ? 'Sesión iniciada como ' + esc(S.acct.email) : `Sin cuenta: tu progreso se guarda en este ${S.native ? 'dispositivo' : 'navegador'}`) : S.mode === 'cuenta' ? 'Sesión iniciada con tu cuenta de Claude' : 'Sin cuenta: tu progreso se guarda en este navegador'}</p><div class="melinks"><button class="link" data-act="nickedit">${nameFull(p, S.me) ? 'Cambiar el nombre' : 'Elegir un nombre'}</button><button class="link" data-act="avedit">Cambiar la foto</button></div></div></section>
<section class="card"><div class="kv" style="grid-template-columns:repeat(auto-fit,minmax(110px,1fr))"><div><b>${streakOf(p)}</b><span>${streakOf(p) === 1 ? 'día de racha' : 'días de racha'}</span></div><div><b>${p.best || streakOf(p)}</b><span>mejor racha</span></div><div><b>${done}</b><span>${done === 1 ? 'lección completada' : 'lecciones completadas'}</span></div><div><b>${p.xp || 0}</b><span>puntos</span></div></div></section>
<section class="sec"><div class="sech"><h2>Tu sendero</h2><button class="btn sm line" data-act="trail">Ver más</button></div>${panorama(S)}
<p class="mute trs">${planted ? plural(planted, 'semana plantada', 'semanas plantadas') : 'Ninguna semana plantada todavía'} · ${pileOf(p).length} de 7 piedras esta semana · ${cunas ? plural(cunas, 'cuña', 'cuñas') : 'sin cuñas'}</p></section>
<section class="sec" id="logros"><div class="sech"><h2>Logros</h2><span class="mute">${got} de ${achs.length * 4} pasos</span></div><div class="achs">${ach}</div></section>
<section class="sec" id="armario"><div class="sech"><h2>Armario de Hito</h2><span class="mute">${own} de ${WARDROBE.length}</span></div><div class="arm">${arm}</div><p class="mute" style="font-size:14px">Todo se gana estudiando. Ninguna se compra.</p></section>
<section class="sec" id="certificados"><div class="sech"><h2>Certificados</h2>${certs.length ? `<span class="mute">${certs.length}</span>` : ''}</div>${certList}</section>
<section class="sec"><div class="sech"><h2>Preferencias</h2></div><div class="card set">
<div class="setr"><div><b>Meta diaria</b><small>Lecciones por día. Al cumplirla, Hito suma la piedra del día.</small></div>${seg('goal', [1, 2, 3, 5], p.goal || 1, v => v, 'Lecciones por día')}</div>
<div class="setr"><div><b>Tema</b><small>Del sistema sigue el modo claro u oscuro de tu dispositivo.</small></div>${seg('theme', ['light', 'dark', 'system'], p.theme || 'system', v => ({ light: 'Claro', dark: 'Oscuro', system: 'Del sistema' })[v], 'Tema')}</div>
<div class="setr"><div><b>Sonidos y vibración</b><small>Al responder y al sumar una piedra.</small></div><button class="switch mini" data-act="sound" aria-pressed="${p.sound !== false}" aria-label="Sonidos y vibración"><span class="tog"></span></button></div>
${remindRow}${S.voice ? `<div class="setr"><div><b>Velocidad de la voz</b><small>Para escuchar las tarjetas de concepto</small></div>${seg('rateset', [0.9, 1, 1.25, 1.5], p.rate || 1, v => num(v, 2) + 'x')}</div>` : ''}</div></section>
<section class="sec"><div class="sech"><h2>Cursos</h2><button class="btn sm line" data-act="new">${ic('plus', 16)}Nuevo</button></div><div style="display:grid;gap:10px">${S.courses.map(c => `<div class="rr h${c.color}"><span class="tile">${ic(nicheIcon(c), 18)}</span><div><b class="one">${esc(c.topic)}</b><small>${esc(lvName(c))}, ${stats(c).done} de ${stats(c).total} lecciones</small></div><button class="btn sm line" data-act="csettings" data-cid="${esc(c.id)}">Ajustes</button></div>`).join('') || '<p class="mute">Todavía no tenés cursos.</p>'}</div></section>
${S.own ? account(S) : `<p class="mute" style="font-size:14px">${S.mode === 'cuenta' ? 'Tus cursos, lecciones y resultados se guardan en tu cuenta de Claude y solo vos los ves. Para cerrar sesión, salí de claude.ai.' : 'Tu progreso vive en este navegador: si borrás sus datos, se pierde.'}</p><p class="mute" style="font-size:13px">Las fotos de las portadas son de Unsplash.</p>`}`;
  }

  /* ---------- your trail: the weeks you planted ---------- */
  function senderoView(S) {
    const p = S.profile; const planted = (p.planted || []).length; const kinds = pileOf(p); const cunas = p.cunas || 0; const strk = streakOf(p);
    const how = [
      [H.img(H.scene('hoy', { kinds: ['s', 's', 's'] }), 92), 'Una piedra por día', 'Cada día que cumplís tu meta, Hito suma una piedra a la pila de la semana. Si un día no estudiás, la de arriba se tambalea.'],
      [H.img(H.scene('completa', { kinds: 'sssssss'.split('') }), 92), 'Siete arman un hito', 'La semana completa queda plantada en tu sendero, aunque después se corte la racha.'],
      [H.img(H.wedge(), 60), 'Las cuñas sostienen la pila', `Si un día no estudiás, una cuña la sostiene y la racha sigue. Ganás una por cada semana completa y podés tener hasta ${CUNA_MAX}.`],
      [H.img(H.pose('cumbre'), 56), 'La cumbre', 'La ruta punteada sube hasta la bandera: terminar un curso. Ahí Hito gana el pañuelo verde.']
    ];
    return `<header class="ftb"><button class="ib" data-act="trailback" aria-label="Volver">${ic('back')}</button><div class="ttl"><b>Tu sendero</b><small>${planted ? plural(planted, 'semana plantada', 'semanas plantadas') : 'Tu primera semana está en camino'}</small></div></header>
<main class="trv">${panorama(S, 'big')}
<div class="tiles four"><div><b>${planted}</b><span>${planted === 1 ? 'semana plantada' : 'semanas plantadas'}</span></div><div><b>${kinds.length} de 7</b><span>piedras esta semana</span></div><div><b>${days(strk)}</b><span>de racha</span></div><div><b>${cunas} de ${CUNA_MAX}</b><span>cuñas</span></div></div>
${window.V1.weekDots(p)}
<section class="card how"><h2>Cómo crece</h2><ul class="howl">${how.map(([img, b, t]) => `<li><span class="hw">${img}</span><div><b>${b}</b><span class="mute">${t}</span></div></li>`).join('')}</ul></section></main>`;
  }

  /* ---------- sheets ---------- */
  function sheet(S) {
    const H = S.sheet; if (!H) return '';
    const c = S.course; let body = '';
    const head = (t, sub) => `<div class="shd"><div><h2>${t}</h2>${sub ? `<p class="mute" style="margin-top:4px">${sub}</p>` : ''}</div><button class="ib" data-act="close" aria-label="Cerrar">${ic('close')}</button></div>`;
    if (H.type === 'session') {
      const s = walk(c).list.find(x => x.id === H.sid); if (!s) return '';
      const len = lenOf(c);
      const tag = s.st === 'done' ? `<span class="chip ok">${ic('check', 14, 3)}Completada, ${pctOf(accOf(s.p))}% de aciertos</span>` : s.st === 'cur' ? `<span class="chip hue">Lección actual</span>` : `<span class="chip">${ic('lock', 14)}Bloqueada</span>`;
      body = `${head(esc(s.title), esc(c.levels[s.li].name) + ', unidad ' + (s.ui + 1) + ': ' + esc(s.unit))}<div class="chips">${tag}<span class="chip">${ic('clock', 14)}${len.min} min, ${len.ex} ejercicios</span></div><p>${esc(s.desc)}</p>
${s.points && s.points.length ? `<div><b>Qué vas a practicar</b><ul style="margin-top:6px">${s.points.map(p => `<li>${esc(p)}</li>`).join('')}</ul></div>` : ''}
${s.gone ? `<p class="mute">Este curso es de la versión de prueba y ya no suma lecciones nuevas.</p>` : ''}<div class="row">${s.gone ? `<button class="btn hue" data-act="new">Ver los cursos</button>` : s.st === 'lock' ? `<button class="btn" disabled>Completá la lección anterior</button>` : `<button class="btn hue" data-act="open" data-sid="${esc(s.id)}">${s.st !== 'done' ? 'Empezar la lección' : c.cat ? 'Practicar con otros ejercicios' : 'Repetir la lección'}</button>`}${s.st === 'done' ? `<button class="btn line" data-act="read" data-sid="${esc(s.id)}">${ic('book', 18)}Releer las tarjetas</button>` : ''}</div>`;
    }
    if (H.type === 'unit') {
      const u = c.levels[H.li].units[H.ui]; const ss = walk(c).list.filter(s => s.li === H.li && s.ui === H.ui);
      body = `${head('Unidad ' + (H.ui + 1) + ': ' + esc(u.title), esc(c.levels[H.li].name) + ', ' + plural(ss.length, 'lección', 'lecciones'))}<div class="ls">${ss.map(s => `<button class="lr ${s.st}" data-act="${s.st === 'lock' ? 'node' : 'open'}" data-sid="${esc(s.id)}"><span class="st">${s.st === 'done' ? ic('check', 18, 3) : s.n}</span><span><b>${esc(s.title)}</b><small>${esc((s.points || []).join(', '))}</small></span></button>`).join('')}</div>`;
    }
    if (H.type === 'switcher') {
      const q = (S.swq || '').toLowerCase();
      const list = S.courses.filter(k => !q || k.topic.toLowerCase().includes(q));
      body = `${head('Tus cursos', plural(S.courses.length, 'curso', 'cursos'))}${S.courses.length > 5 ? `<input class="inp" id="swq" data-f="swq" placeholder="Buscar curso" value="${esc(S.swq || '')}" aria-label="Buscar curso">` : ''}
<div class="swl" id="swlist">${list.map(k => { const kn = walk(k).cur; const st = stats(k); return `<div class="rr h${k.color}" style="${c && k.id === c.id ? 'border-color:var(--h)' : ''}"><span class="tile">${ic(nicheIcon(k), 18)}</span><button class="rb" data-act="switch" data-cid="${esc(k.id)}"><b class="one">${esc(k.topic)}</b><small>${esc(lvName(k))}, ${st.done} de ${st.total}${reviewDue(k) ? ', ' + reviewDue(k) + ' para repasar' : ''}</small></button>${kn ? `<button class="btn sm hue" data-act="open" data-cid="${esc(k.id)}" data-sid="${esc(kn.id)}">Seguir</button>` : `<button class="btn sm" data-act="switch" data-cid="${esc(k.id)}">Ver</button>`}</div>`; }).join('') || '<p class="mute">Ningún curso coincide.</p>'}</div>
<div class="row"><button class="btn pri" data-act="new">${ic('plus', 18)}Nuevo curso</button></div>`;
    }
    if (H.type === 'csettings') {
      const E = S.edit; const k = S.courses.find(x => x.id === E.cid); if (!k) return '';
      const auto = autoPhoto(k); const cur = E.photo || auto.id; const ck = on => (on ? `<span class="nck">${ic('check', 14, 3)}</span>` : '');
      const photos = E.allph ? [auto, ...PHOTOS.filter(p => p !== auto)] : photoChoices(k);
      const cover = `<div class="fs"><b>Portada</b><div class="pks"><button type="button" class="pk none h${k.color}" data-act="ephoto" data-v="none" aria-pressed="${cur === 'none'}" aria-label="Sin foto: el dibujo del sendero en el color del curso">${trail(.5, 70)}${ck(cur === 'none')}</button>${photos.map(p => `<button type="button" class="pk" data-act="ephoto" data-v="${p.id}" aria-pressed="${cur === p.id}" aria-label="${esc(p.alt)}">${pic(p, '150px')}${ck(cur === p.id)}</button>`).join('')}</div>${E.allph ? '' : `<button type="button" class="link" data-act="eallph" style="justify-self:start">Ver todas las fotos</button>`}</div>`;
      body = `${head('Ajustes del curso', esc(k.topic))}${cover}
<button type="button" class="switch" data-act="eexam" aria-pressed="${E.examOn}"><span><b>Es para un examen</b><small>Fecha y nota que querés sacar</small></span><span class="tog"></span></button>
${E.examOn ? `<div class="exam"><div><label for="e-date">Fecha</label><input class="inp" type="date" id="e-date" data-f="edate" min="${today()}" value="${esc(E.date || '')}"></div><div><label for="e-target">Nota: <span id="egv">${E.target}</span> de 10</label><input type="range" id="e-target" data-f="etarget" min="4" max="10" step="1" value="${E.target}"></div></div>` : ''}
<div class="row"><button class="btn pri" data-act="esave">Guardar</button><button class="btn line" data-act="close">Cancelar</button></div>
<button class="btn danger" data-act="del" data-cid="${esc(k.id)}" style="background:none;justify-self:start;padding:0">${ic('trash', 18)}Borrar este curso</button>`;
    }
    if (H.type === 'del') {
      const k = S.courses.find(x => x.id === H.cid);
      body = `${head('¿Borrar ' + esc(k ? k.topic : 'este curso') + '?')}<p>Se borran sus lecciones, tu progreso y lo que tenés para repasar de este curso. No se puede deshacer.</p><div class="row"><button class="btn pri" style="background:var(--bad)" data-act="delyes" data-cid="${esc(H.cid)}">Borrar</button><button class="btn line" data-act="close">Cancelar</button></div>`;
    }
    if (H.type === 'card') {
      const n = H.cards.length; const at = Math.min(Math.max(0, H.at || 0), Math.max(0, n - 1));
      const nav = n > 1 ? `<div class="rdnav"><span class="mute">Tarjeta ${at + 1} de ${n}</span><span class="rdbtns"><button class="ib" data-act="rdcard" data-k="prev" aria-label="Tarjeta anterior" ${at ? '' : 'disabled'}>${ic('back')}</button><button class="ib" data-act="rdcard" data-k="next" aria-label="Tarjeta siguiente" ${at < n - 1 ? '' : 'disabled'}>${ic('right')}</button></span></div>` : '';
      const main = n ? cardHTML(H.cards[at], '') : H.doc ? `<article class="lcard rdoc"><div class="ltext">${md(H.doc)}</div></article>` : '';
      body = `${head('Releer', H.title ? esc(H.title) : '')}${nav}${main}<div class="row"><button class="btn hue" data-act="close">Volver al ejercicio</button></div>`;
    }
    if (H.type === 'play') {
      const P = H.pg; const PYs = window.PY ? window.PY.state() : 'fail';
      body = `${head('Probá Python', 'Escribí, ejecutá y mirá qué pasa. Lo que hagas acá no suma ni resta.')}
${editor(P.code, { f: 'pcode', min: 8, label: 'Código para probar' })}
<label class="pinl"><span>Datos para <code>input()</code>, uno por línea</span><textarea class="inp pin" data-f="pin" rows="2" spellcheck="false" autocapitalize="off" placeholder="Por ejemplo: Ana">${esc(P.stdin || '')}</textarea></label>
<div class="edr"><button class="btn hue" data-act="prun" ${P.running ? 'disabled' : ''}>${ic('play', 18)}${P.running ? 'Ejecutando…' : 'Ejecutar'}</button>${P.code ? '<button class="link" data-act="pclear">Borrar todo</button>' : ''}</div>
${P.running && PYs === 'loading' ? '<p class="mute edwait">Preparando Python: la primera vez tarda unos segundos.</p>' : ''}${console_(P.out)}`;
    }
    if (H.type === 'nick') {
      const cur = nickOf(S.profile); const acct = S.mode === 'cuenta' && S.me && S.me.name;
      body = `${head('Tu nombre en Sendero', 'Opcional. Es el que ves en el saludo y en tu perfil.')}<form data-act="nick" class="askf"><input class="inp" id="nickq" maxlength="24" value="${esc(cur)}" placeholder="Tu nombre o apodo" aria-label="Tu nombre en Sendero" autocomplete="nickname" autocapitalize="words" spellcheck="false" enterkeyhint="done" data-autofocus><button class="btn pri" type="submit">Guardar</button></form>
<p class="mute" style="font-size:14px">${acct ? 'Si lo dejás vacío, usamos el nombre de tu cuenta de Claude. Si elegís otro, el de tu cuenta deja de aparecer en la app.' : 'Si lo dejás vacío, te saludamos sin nombre.'}</p>
${cur ? `<button class="link" data-act="nickclear" style="justify-self:start">${acct ? 'Volver al nombre de mi cuenta' : 'Quitar el nombre'}</button>` : ''}`;
    }
    if (H.type === 'avatar') {
      const cur = avatarOk(S.profile) ? S.profile.avatar : 0;
      body = `${head('Tu foto de perfil', 'Elegí una. La podés cambiar cuando quieras.')}<div class="avs" role="group" aria-label="Fotos de perfil">${AVATARS.map((a, i) => `<button class="avo" data-act="avpick" data-v="${i}" aria-pressed="${i === cur}"${i === cur ? ' data-autofocus' : ''}><span class="avi"><img alt="" src="${esc(avatarPics[i])}">${i === cur ? `<span class="nck">${ic('check', 14, 3)}</span>` : ''}</span><span>${esc(a.name)}</span></button>`).join('')}</div>`;
    }
    if (H.type === 'cert') {
      const ce = certsOf(S.courses).find(x => x.cid === H.cid && x.li === H.li); if (!ce) return '';
      const who = nameFull(S.profile, S.me);
      const alt = ce.course ? `Certificado de curso de Sendero, otorgado a ${who} por completar el curso ${ce.topic}, niveles ${ce.from} a ${ce.to}: ${plural(ce.n, 'lección', 'lecciones')}, ${pctOf(ce.acc)}% de aciertos, ${fullDate(ce.at)}.`
        : `Certificado de nivel de Sendero, otorgado a ${who} por completar el nivel ${ce.level} de ${ce.topic}: ${plural(ce.n, 'lección', 'lecciones')}, ${pctOf(ce.acc)}% de aciertos, ${fullDate(ce.at)}.`;
      const pic = !who ? `<div class="card soft"><b>¿Qué nombre va en el certificado?</b><p class="mute">Elegí el nombre o apodo que querés que figure. Lo podés cambiar cuando quieras.</p><div class="row"><button class="btn pri" data-act="nickedit" data-from="cert">Elegir un nombre</button></div></div>`
        : H.src ? `<img class="certimg" src="${esc(H.src)}" alt="${esc(alt)}">`
        : H.err ? `<div class="card soft"><p>No se pudo armar la imagen del certificado. Cerrá y probá de nuevo.</p></div>`
        : `<div class="certph" role="status"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><span class="mute">Armando tu certificado…</span></div>`;
      body = `${head('Tu certificado', esc(ce.level) + ', ' + esc(ce.topic))}${pic}
<p class="mute" style="font-size:14px">No es un título oficial: muestra lo que completaste en Sendero.${who ? ' Lleva el nombre que elegiste en tu perfil.' : ''}</p>
${who ? `<div class="row">${S.dl ? `<button class="btn pri" data-act="certdl"${H.blob ? '' : ' disabled'}>${ic('dl', 18)}Descargar imagen</button>` : ''}<button class="btn line" data-act="nickedit" data-from="cert">Cambiar el nombre</button></div>` : ''}`;
    }
    if (H.type === 'quit') {
      const rv = S.ls && S.ls.review;
      body = `${head(rv ? '¿Salir del repaso?' : '¿Salir de la lección?')}<p>${rv ? 'Lo que respondiste en este repaso no se guarda.' : 'Si salís ahora, lo que hiciste en esta lección no se guarda.'}</p><div class="row"><button class="btn hue" data-act="close">${rv ? 'Seguir repasando' : 'Seguir con la lección'}</button><button class="btn line" data-act="lquityes">Salir</button></div>`;
    }
    if (H.type === 'keep') {
      const off = H.busy ? ' disabled' : '';
      const side = (x, act, t, b) => `<button class="kp" data-act="${act}"${off}><b>${t}</b><span class="mute">${plural(x.done, 'lección', 'lecciones')} · ${plural(x.xp, 'punto', 'puntos')} · ${plural(x.days, 'día', 'días')} de estudio</span>${x.topics.length ? `<small>${esc(x.topics.slice(0, 3).join(', '))}${x.topics.length > 3 ? ` y ${x.topics.length - 3} más` : ''}</small>` : ''}<span class="kpb">${b}</span></button>`;
      body = `${head('¿Con qué progreso te quedás?', `Tu cuenta ${esc(H.email)} ya tiene progreso, y este ${S.native ? 'dispositivo' : 'navegador'} tiene otro. Elegí uno: el otro se borra.`)}
<div class="kps">${side(H.theirs, 'keeptheirs', 'El de tu cuenta', 'Usar el de mi cuenta')}${side(H.mine, 'keepmine', `El de este ${S.native ? 'dispositivo' : 'navegador'}`, `Usar el de este ${S.native ? 'dispositivo' : 'navegador'}`)}</div>${H.err ? `<p class="ferr" role="alert">${esc(H.err)}</p>` : ''}
<p class="mute" style="font-size:14px">Si no elegís ahora, no entrás y acá no cambia nada.</p>`;
    }
    if (H.type === 'pw') {
      const off = H.busy ? ' disabled' : '';
      const fld = (id, label, auto) => `<label class="fld"><span>${label}</span><input class="inp" id="${id}" type="password" autocomplete="${auto}" autocapitalize="off" spellcheck="false" maxlength="128"${off}></label>`;
      /* an account that enters only with Google has no current password to ask for */
      const none = S.acct && S.acct.pw === false;
      body = `${head(none ? 'Elegir una contraseña' : 'Cambiar la contraseña', none ? 'Así también podés entrar con tu correo. Se cierran las sesiones abiertas en tus otros dispositivos.' : 'Se cierran las sesiones abiertas en tus otros dispositivos.')}<form data-act="pwform" class="lform" novalidate>${none ? '' : fld('pwcur', 'Contraseña actual', 'current-password')}${fld('pwnew', none ? 'Contraseña' : 'Contraseña nueva', 'new-password')}<p class="mute fh">Al menos 8 caracteres.</p>
<button class="btn pri" type="submit"${off}>${H.busy ? 'Guardando…' : 'Guardar'}</button></form>${H.err ? `<p class="ferr" role="alert">${esc(H.err)}</p>` : ''}`;
    }
    if (H.type === 'logout') {
      const off = H.busy ? ' disabled' : '';
      body = `${head('¿Cerrar sesión?')}<p>Tu progreso queda guardado en tu cuenta. En este ${S.native ? 'dispositivo' : 'navegador'} se borra, y para seguir tenés que volver a entrar con tu correo y tu contraseña.</p>${H.pending ? '<p class="ferr" role="alert">Hay progreso que todavía no se guardó en tu cuenta porque no hay conexión. Si cerrás sesión ahora, se pierde.</p>' : ''}
<div class="row">${H.pending ? '<button class="btn pri" style="background:var(--bad)" data-act="logoutforce">Cerrar sesión igual</button>' : `<button class="btn pri" data-act="logoutyes"${off}>${H.busy ? 'Cerrando…' : 'Cerrar sesión'}</button>`}<button class="btn line" data-act="close"${off}>Cancelar</button></div>`;
    }
    if (H.type === 'delacct') {
      const off = H.busy ? ' disabled' : '';
      body = `${head('¿Borrar tu cuenta?')}<p>Se borran tu cuenta, tus cursos, tu racha y todo tu progreso, en todos tus dispositivos. No se puede deshacer.</p>${H.err ? `<p class="ferr" role="alert">${esc(H.err)}</p>` : ''}
<div class="row"><button class="btn pri" style="background:var(--bad)" data-act="delacctyes"${off}>${H.busy ? 'Borrando…' : 'Borrar mi cuenta'}</button><button class="btn line" data-act="close"${off}>Cancelar</button></div>`;
    }
    const hue = S.ls ? S.ls.color : c ? c.color : null;
    return `<div class="scrim" data-act="scrim"><div class="sheet ${hue != null ? 'h' + hue : ''}" role="dialog" aria-modal="true">${body}</div></div>`;
  }

  return { lesson, done, read, lessonPct, ready, levelup, review, profile, sheet, stone, trail: senderoView, cardCode };
})();
