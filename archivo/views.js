window.V = (() => {
  const { esc, num, plural, today, daysUntil, LEVELS, NICHES, METHODS, LENGTHS, GRADE_WORDS, levelPath, perLevel, need, sessionsOf, walk, levelDone, stats, curLevel, md } = window.SD;
  const A = window.ART;
  const brand = () => `<div class="brand">${A.peakMark()}<span class="bn">Sendero</span></div>`;
  const avatar = S => `<button class="av" data-act="profile" aria-label="Tu cuenta"><img alt="" src="${esc(S.me?.avatarUrl || '')}"></button>`;
  const first = S => (S.me?.name || '').split(' ')[0];

  function topSimple(S, extra = '') {
    return `<header class="top"><div class="wrap">${brand()}<div class="sp"></div>${extra}${S.me ? avatar(S) : ''}</div></header>`;
  }

  /* ---------- welcome / account ---------- */
  function welcome(S) {
    let acct;
    if (S.view === 'boot') acct = `<button class="btn red wide" disabled>Conectando tu cuenta…</button>`;
    else if (S.mode === 'cuenta') acct = `<div class="acct"><img alt="" src="${esc(S.me.avatarUrl)}"><div><b>${esc(S.me.name || 'Tu cuenta de Claude')}</b><small>Sesión iniciada con tu cuenta de Claude</small></div></div>
      <button class="btn red wide" data-act="start">${first(S) ? 'Continuar como ' + esc(first(S)) : 'Continuar'}</button>
      <p class="note">Tu progreso se guarda en tu cuenta. Nadie más lo ve.</p>`;
    else acct = `<div class="warn">No hay una cuenta de Claude conectada en esta vista, así que tu progreso se va a guardar solo en este navegador. Para tenerlo en tu cuenta, abrí la página en claude.ai con tu sesión iniciada.</div>
      <button class="btn wide" data-act="start">Seguir en este navegador</button>`;
    const noAI = S.view !== 'boot' && !S.sample ? `<div class="warn">Esta vista no puede pedirle lecturas a Claude. Abrila desde claude.ai para generar contenido.</div>` : '';
    return `<header class="top"><div class="wrap">${brand()}</div></header>
<main class="wel"><div class="wel-pic">${A.mountain({ progress: .46 })}</div>
<div class="wel-txt"><h1>Aprendé un tema, sesión por sesión</h1>
<ol class="steps"><li><b>1</b><span>Elegís el tema, tu nivel, cómo te gusta estudiar y si tenés un examen.</span></li>
<li><b>2</b><span>Cada parada del mapa es una lectura escrita para vos, lista para leer.</span></li>
<li><b>3</b><span>Cerrás cada sesión con 5 preguntas. Completás el tramo y subís de nivel.</span></li></ol>
${acct}${noAI}</div></main>`;
  }

  /* ---------- setup ---------- */
  function setupSummary(S) {
    const F = S.form; const path = levelPath(F.start); const per = perLevel({ start: F.start, exam: F.examOn && F.date ? { date: F.date } : null });
    const len = LENGTHS.find(l => l.id === F.length);
    return { path, per, total: path.length * per, len };
  }
  function calcLine(S) {
    const F = S.form;
    if (!F.examOn) return '';
    if (!F.date) return `<div class="calc" id="calc">Elegí la fecha del examen para calcular tu ritmo.</div>`;
    const d = daysUntil(F.date); const { total } = setupSummary(S);
    if (d < 1) return `<div class="calc" id="calc">La fecha tiene que ser posterior a hoy.</div>`;
    const pace = Math.ceil(total / d);
    return `<div class="calc" id="calc">Faltan <b>${plural(d, 'día', 'días')}</b>. Ritmo sugerido: <b>${plural(pace, 'sesión', 'sesiones')} por día</b>. Para avanzar en el mapa vas a necesitar <b>${F.target >= 8 ? 4 : 3} de 5</b> en cada examen.</div>`;
  }
  function summaryHTML(S) {
    const F = S.form; const { path, per, total, len } = setupSummary(S);
    return `<b>${esc(F.topic.trim() || 'Elegí un tema')}</b>${plural(path.length, 'nivel', 'niveles')}, ${total} sesiones de ${len.min} min`;
  }
  function previewHTML(S) {
    const F = S.form; const { path, per } = setupSummary(S);
    return `<div class="prevpic">${A.mountain({ progress: 0, zones: path.length, seed: 11, label: F.topic.trim().slice(0, 22) })}</div>
<div class="prevtxt"><b>${esc(F.topic.trim() || 'Tu tema')}</b><span class="mute">De ${path[0]} a ${path[path.length - 1]}: ${plural(path.length, 'tramo', 'tramos')} de ${per} sesiones.</span>
${F.examOn && F.date ? `<span class="mute">Examen el ${esc(F.date.split('-').reverse().join('/'))}, meta ${F.target}/10.</span>` : ''}</div>`;
  }
  function setup(S) {
    const F = S.form; const niche = NICHES.find(n => n.id === F.niche);
    const opt = (act, v, on, b, s) => `<button type="button" class="opt" data-act="${act}" data-v="${v}" aria-pressed="${on}"><b>${b}</b>${s ? `<small>${s}</small>` : ''}</button>`;
    const ok = F.topic.trim().length > 1 && (!F.examOn || (F.date && daysUntil(F.date) >= 1));
    return `${topSimple(S, S.courses.length ? `<button class="link" data-act="tomap">Cancelar</button>` : '')}
<main class="wrap setup"><form id="setupf" autocomplete="off" onsubmit="return false">
<h1>¿Qué querés aprender?</h1><p class="mute">Con esto armamos tu camino. Podés tener varios temas a la vez.</p>
<fieldset class="fld"><legend class="lbl">Área</legend><div class="chips">${NICHES.map(n => `<button type="button" class="chip" data-act="niche" data-v="${n.id}" aria-pressed="${F.niche === n.id}">${n.name}</button>`).join('')}</div></fieldset>
<fieldset class="fld"><legend class="lbl"><label for="f-topic">Tema</label></legend><p class="hint">Cuanto más concreto, mejor arma el camino.</p>
<input class="inp" id="f-topic" data-f="topic" maxlength="80" value="${esc(F.topic)}" placeholder="Por ejemplo: ${esc(niche && niche.topics[0] || 'Historia del jazz')}">
${niche && niche.topics.length ? `<div class="chips sugg">${niche.topics.map(t => `<button type="button" class="chip sm" data-act="sugg" data-v="${esc(t)}">${esc(t)}</button>`).join('')}</div>` : ''}</fieldset>
<fieldset class="fld"><legend class="lbl">¿Desde qué nivel arrancás?</legend><p class="hint">El camino sube desde ahí hasta Experto.</p><div class="opts three">
${opt('lvl', 'Principiante', F.start === 'Principiante', 'Principiante', 'Lo veo por primera vez')}${opt('lvl', 'Intermedio', F.start === 'Intermedio', 'Intermedio', 'Ya conozco lo básico')}${opt('lvl', 'Avanzado', F.start === 'Avanzado', 'Avanzado', 'Quiero profundizar')}</div></fieldset>
<fieldset class="fld"><legend class="lbl">¿Cómo te gusta estudiar?</legend><p class="hint">Cambia cómo se escriben las lecturas.</p><div class="opts">${METHODS.map(m => opt('method', m.id, F.method === m.id, m.name, m.d)).join('')}</div></fieldset>
<fieldset class="fld"><legend class="lbl">Largo de cada lectura</legend><div class="opts three">${LENGTHS.map(l => opt('length', l.id, F.length === l.id, l.name + ', ' + l.min + ' min', 'Unas ' + num(l.words, 0) + ' palabras')).join('')}</div></fieldset>
<fieldset class="fld"><legend class="lbl">¿Es para un examen?</legend><div class="opts">${opt('exam', 'no', !F.examOn, 'No, aprendo por mi cuenta', 'Sin fecha: avanzás a tu ritmo')}${opt('exam', 'si', F.examOn, 'Sí, tengo fecha', 'Ajustamos el ritmo y la exigencia')}</div>
${F.examOn ? `<div class="examrow"><div><label class="lbl" for="f-date">Fecha del examen</label><input class="inp" type="date" id="f-date" data-f="date" min="${today()}" value="${esc(F.date)}"></div>
<div><label class="lbl" for="f-target">Nota que querés sacar</label><div class="grade"><strong id="gv">${F.target}</strong><span class="mute">de 10, <span id="gw">${GRADE_WORDS[F.target]}</span></span></div><input type="range" id="f-target" data-f="target" min="4" max="10" step="1" value="${F.target}"></div></div>${calcLine(S)}` : ''}</fieldset>
</form><aside class="prev" id="prev">${previewHTML(S)}</aside></main>
<div class="sumbar"><div class="in"><div class="txt" id="sum">${summaryHTML(S)}</div><button class="btn red" data-act="create" id="createbtn" ${ok ? '' : 'disabled'}>Armar mi camino</button></div></div>`;
  }

  /* ---------- planning ---------- */
  function planning(S) {
    const P = S.plan; const c = P.c; const lv = c.levels[P.li];
    const st = k => (P.step > k ? 'ok' : P.step === k ? 'on' : '');
    return `${topSimple(S)}<main class="wrap plan"><div class="prevpic">${A.mountain({ progress: P.li / c.levels.length + (P.n / c.per) / c.levels.length, zones: c.levels.length, seed: 11, label: c.topic.slice(0, 22) })}</div>
<div><h1>Trazando el tramo ${esc(lv.name)} de ${esc(c.topic)}</h1>
<p class="mute" style="margin-top:12px">Claude arma ${c.per} sesiones en ${c.per / 3} unidades, con los temas y el orden para estudiarlos. Suele tardar menos de un minuto.</p>
<ul class="plog"><li class="${st(0)}"><i></i>Pensando el recorrido</li><li class="${st(1)}"><i></i>Sesiones trazadas: ${Math.min(P.n, c.per)} de ${c.per}</li><li class="${st(2)}"><i></i>Guardando ${S.mode === 'cuenta' ? 'en tu cuenta' : 'en este navegador'}</li></ul>
<div class="bar"><i style="width:${Math.round(Math.min(1, P.n / c.per) * 100)}%"></i></div>
${P.err ? `<div class="warn" style="margin-top:16px">${esc(P.err)}</div><div style="display:flex;gap:12px;margin-top:12px;flex-wrap:wrap"><button class="btn red" data-act="plan-retry">Probar de nuevo</button><button class="btn ghost" data-act="plan-cancel">Volver</button></div>`
        : `<button class="link" data-act="stop" style="margin-top:8px">Cancelar</button>`}</div></main>`;
  }

  /* ---------- map ---------- */
  function band(S, c, li, list) {
    const lv = c.levels[li]; const ss = list.filter(s => s.li === li); const done = levelDone(c, li);
    const isCur = curLevel(c) === li; const locked = !lv.units;
    const rows = [{ t: 'gap', h: li === 0 ? 84 : 36 }];
    if (!locked) { let u = -1; ss.forEach(s => { if (s.ui !== u) { rows.push({ t: 'unit', h: 58, s }); u = s.ui; } rows.push({ t: 's', h: 104, s }); }); }
    else rows.push({ t: 'ghost', h: 330 });
    rows.push({ t: 'flag', h: 132 });
    const H = rows.reduce((a, r) => a + r.h, 0); let acc = 0;
    rows.forEach(r => { r.y = H - acc - r.h / 2; acc += r.h; });
    const X = n => 50 + 25 * Math.sin(n * .95);
    const pts = [[50, H, true]]; let html = '';
    const next = c.levels[li + 1];
    rows.forEach((r, ri) => {
      if (r.t === 'gap' && li === 0) html += `<span class="start" style="left:50%;top:${r.y}px">Inicio</span>`;
      if (r.t === 's') {
        const s = r.s; const x = X(s.n); pts.push([x, r.y, s.st !== 'lock']);
        const off = s.st === 'cur' ? 11 : 9; const right = x < 50;
        const small = s.st === 'done' ? `Examen ${s.p.best}/5` : s.st === 'cur' ? (s.n === 1 ? 'Empezá acá' : 'Seguís acá') : '';
        html += `<button class="node ${s.st}" style="left:${x}%;top:${r.y}px" data-act="node" data-sid="${esc(s.id)}" aria-label="Sesión ${s.n}: ${esc(s.title)}">${s.st === 'done' ? A.check() : s.n}</button>
<span class="nlab ${s.st === 'lock' ? 'lock' : ''}" style="top:${r.y}px;${right ? `left:${x + off}%;max-width:${100 - x - off - 3}%` : `right:${100 - x + off}%;max-width:${x - off - 3}%;text-align:right`}">${esc(s.title)}${small ? `<small>${small}</small>` : ''}</span>`;
      }
      if (r.t === 'unit') {
        const prev = pts[pts.length - 1][0]; const nx = X(r.s.n); const side = (prev + nx) / 2 < 50 ? 'right:16px;left:auto' : 'left:16px';
        html += `<span class="unit" style="top:${r.y}px;${side}"><b>Unidad ${r.s.ui + 1}</b>${esc(r.s.unit)}</span>`;
      }
      if (r.t === 'ghost') {
        for (let k = 0; k < 5; k++) { const y = r.y + r.h / 2 - (k + .5) * r.h / 5; const x = 50 + 22 * Math.sin((k + li * 3) * 1.1); pts.push([x, y, false]); html += `<span class="node ghost" style="left:${x}%;top:${y}px"></span>`; }
        html += `<p class="ghostnote" style="top:${r.y}px">${A.lock()}<br>${c.per} sesiones. Se arman cuando llegues, según cómo te fue antes.</p>`;
      }
      if (r.t === 'flag') {
        pts.push([50, r.y, done]);
        const ready = done && next && !next.units; const last = !next;
        const text = last ? (done ? 'Cumbre alcanzada' : 'Cumbre: ' + lv.name) : (done ? (ready ? 'Subí a ' + next.name : next.name + ' desbloqueado') : 'Paso a ' + next.name);
        html += `<button class="flag ${ready || (last && done) ? 'ready' : ''}" style="left:50%;top:${r.y}px" data-act="flag" data-li="${li}" ${done ? '' : 'disabled'}><span class="pole">${A.flagIcon(ready || (last && done) ? '#fff' : 'currentColor')}</span><span class="t">${esc(text)}</span></button>`;
      }
    });
    const cnt = locked ? `<span class="cnt">${A.lock()}</span>` : `<span class="cnt">${ss.filter(s => s.st === 'done').length} de ${ss.length}</span>`;
    return `<section class="band b${LEVELS.indexOf(lv.name) + 1}" aria-label="${esc(lv.name)}"><div class="band-h"><div><h2>${esc(lv.name)}</h2>${lv.goal ? `<p>${esc(lv.goal)}</p>` : ''}</div>${cnt}</div>
<div class="trail" style="height:${H}px"><svg viewBox="0 0 100 ${H}" preserveAspectRatio="none" aria-hidden="true">${A.contours(H, li * 7 + 3)}${A.trail(pts)}</svg>${html}</div></section>`;
  }
  function sideCards(S, c, st, cur) {
    const lv = c.levels[curLevel(c)];
    const ex = c.exam ? `<div class="card"><h3>Examen</h3>${st.days > 0 ? `<div class="big">${plural(st.days, 'día', 'días')}</div><p class="mute">hasta el ${esc(c.exam.date.split('-').reverse().join('/'))}</p>` : `<div class="big">${st.days === 0 ? 'Hoy' : 'Pasó'}</div>`}
<p>Meta: <b>${c.exam.target}/10</b>. ${st.grade != null ? `Tus exámenes dan <b>${num(st.grade)}</b>${st.grade >= c.exam.target ? ', vas por encima.' : (Math.abs(c.exam.target - st.grade - 1) < .05 ? ', te falta 1 punto.' : ', te faltan ' + num(c.exam.target - st.grade) + ' puntos.')}` : 'Todavía no hay exámenes para proyectar.'}</p>
${st.pace ? `<p class="mute">Para llegar: ${plural(st.pace, 'sesión', 'sesiones')} por día.</p>` : ''}</div>` : '';
    return `${cur ? `<div class="card"><h3>Sigue</h3><p><b>${esc(cur.title)}</b></p><p class="mute">${esc(c.levels[cur.li].name)}, unidad ${cur.ui + 1}: ${esc(cur.unit)}</p><button class="btn red" data-act="open" data-sid="${esc(cur.id)}">Continuar</button></div>` : ''}
<div class="card"><h3>${esc(c.topic)}</h3><p class="mute">Nivel actual: ${esc(lv.name)}</p><div class="bar"><i style="width:${Math.round(st.done / st.total * 100)}%"></i></div><p class="mute">${st.done} de ${st.total} sesiones</p></div>
${ex}<div class="card"><div class="kv"><div><b>${S.profile.streak?.n || 0}</b><span>días de racha</span></div><div><b>${st.avg == null ? '-' : num(st.avg)}</b><span>promedio de 5</span></div><div><b>${S.profile.xp || 0}</b><span>puntos</span></div></div></div>`;
  }
  function map(S) {
    const c = S.course; const { list, cur } = walk(c); const st = stats(c);
    const strip = c.exam
      ? `<div><b>${st.days > 0 ? plural(st.days, 'día', 'días') : st.days === 0 ? 'Hoy' : 'Pasó'}</b><span>al examen</span></div><div><b>${st.grade == null ? '-' : num(st.grade)}/10</b><span>meta ${c.exam.target}</span></div><div><b>${st.pace ? st.pace + ' por día' : '-'}</b><span>ritmo</span></div>`
      : `<div><b>${st.done}/${st.total}</b><span>sesiones</span></div><div><b>${S.profile.streak?.n || 0}</b><span>días de racha</span></div><div><b>${st.avg == null ? '-' : num(st.avg)}</b><span>promedio de 5</span></div>`;
    const lvDone = c.levels.findIndex((lv, li) => levelDone(c, li) && c.levels[li + 1] && !c.levels[li + 1].units);
    const ready = lvDone >= 0;
    const ctaBtn = cur ? `<button class="btn red" data-act="open" data-sid="${esc(cur.id)}"><span>${cur.n === 1 ? 'Empezar' : 'Continuar'}: ${esc(cur.title)}</span></button>`
      : ready ? `<button class="btn red" data-act="flag" data-li="${lvDone}"><span>Subí a ${esc(c.levels[lvDone + 1].name)}</span></button>` : '';
    return `<header class="top mapbar"><div class="wrap">${brand()}<button class="crs" data-act="courses"><span>${esc(c.topic)}</span>${A.chev()}</button><div class="sp"></div><span class="streak" title="Días seguidos estudiando">${A.flame()}${S.profile.streak?.n || 0}</span>${avatar(S)}</div></header>
<main class="wrap mapgrid"><div><div class="strip">${strip}</div>
<div class="map">${c.levels.map((_, li) => band(S, c, li, list)).reverse().join('')}</div></div>
<aside class="side">${sideCards(S, c, st, cur)}</aside></main>
${ctaBtn ? `<div class="cta mobile-cta">${ctaBtn}</div>` : ''}`;
  }

  /* ---------- reader ---------- */
  function genBox(S) {
    const R = S.rd; const len = LENGTHS.find(l => l.id === S.course.length);
    if (R.err) return `<div class="warn">${esc(R.err)}</div><div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:10px"><button class="btn red" data-act="regen">${R.md ? 'Escribir de nuevo' : 'Probar de nuevo'}</button><button class="btn ghost" data-act="tomap">Volver al mapa</button></div>`;
    if (!R.gen) return '';
    const w = R.md ? R.md.split(/\s+/).filter(Boolean).length : 0;
    return `<div class="gen"><span class="dot"></span><span style="flex:1">${w ? `Escribiendo: <b class="nowrap">${w} de ~${len.words}</b> palabras` : 'Claude está preparando la lectura. Puede tardar unos segundos.'}</span><button class="link" data-act="stop">Detener</button></div>`;
  }
  function endBox(S) {
    const R = S.rd; const c = S.course;
    if (R.gen || !R.md || R.err) return '';
    return `<div class="endbox"><h3>Examen de la sesión</h3><p>5 preguntas sobre esta lectura. Para avanzar necesitás ${need(c)} bien.</p>
${R.qerr ? `<p>${esc(R.qerr)}</p>` : ''}<button class="btn" data-act="quiz" ${R.qwait ? 'disabled' : ''}>${R.qwait ? 'Preparando las preguntas…' : R.qerr ? 'Probar de nuevo' : 'Hacer el examen'}</button></div>
<div class="ask"><b>¿Te quedó una duda?</b><form data-act="ask"><input class="inp" id="askq" maxlength="300" placeholder="Escribí tu duda" aria-label="Tu pregunta"><button class="btn" type="submit" ${R.asking ? 'disabled' : ''}>Preguntar</button></form><div class="ans" id="ans">${R.ans ? md(R.ans) : ''}</div></div>
<p style="margin-top:18px"><button class="link" data-act="regen">Reescribir esta lectura</button></p>`;
  }
  function reader(S) {
    const R = S.rd; const s = R.s; const c = S.course; const len = LENGTHS.find(l => l.id === c.length);
    return `<div class="rd-prog" id="rdp"></div><header class="top"><div class="wrap"><button class="icon" data-act="tomap" aria-label="Volver al mapa">${A.back()}</button><div style="flex:1;min-width:0;line-height:1.25"><b style="display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(c.topic)}</b><span class="mute" style="font-size:14px">${esc(c.levels[s.li].name)}, sesión ${s.n}</span></div></div></header>
<main class="rd"><div class="rd-head"><div class="rd-meta"><span class="tag">Unidad ${s.ui + 1}: ${esc(s.unit)}</span><span class="tag">${len.min} min de lectura</span>${s.p && s.p.best >= need(c) ? `<span class="tag ok">Aprobada, ${s.p.best}/5</span>` : ''}</div><h1>${esc(s.title)}</h1>${s.desc ? `<p class="mute" style="font-size:17px">${esc(s.desc)}</p>` : ''}</div>
<div id="gen">${genBox(S)}</div><article class="art" id="art">${md(R.md)}</article><div id="end">${endBox(S)}</div></main>`;
  }

  /* ---------- quiz ---------- */
  function quiz(S) {
    const Q = S.qz; const q = Q.qs[Q.i]; const L = 'ABCD';
    const segs = Q.qs.map((_, k) => `<i class="${k < Q.answers.length ? (Q.answers[k] ? 'ok' : 'no') : k === Q.i ? 'now' : ''}"></i>`).join('');
    const opts = q.options.map((o, k) => {
      let cls = ''; if (Q.checked) { if (k === q.answer) cls = 'right'; else if (k === Q.pick) cls = 'wrong'; }
      return `<button class="qz-opt ${cls}" data-act="pick" data-k="${k}" aria-pressed="${Q.pick === k}" ${Q.checked ? 'disabled' : ''}><i>${L[k]}</i><span>${esc(o)}</span></button>`;
    }).join('');
    const right = Q.checked && Q.pick === q.answer;
    const fb = Q.checked ? `<h3>${right ? 'Correcto' : 'La respuesta era la ' + L[q.answer]}</h3>${q.why ? `<p>${esc(q.why)}</p>` : ''}` : '';
    return `<header class="top"><div class="wrap"><button class="icon" data-act="quitquiz" aria-label="Salir del examen">${A.close()}</button><div class="segs" aria-hidden="true">${segs}</div><span class="nowrap" style="font-weight:700">${Q.i + 1} de 5</span></div></header>
<main class="qz"><p class="mute">Sesión ${Q.s.n}: ${esc(Q.s.title)}</p><h1 class="qz-q">${esc(q.q)}</h1><div class="qz-opts">${opts}</div></main>
<div class="fb ${Q.checked ? (right ? 'ok' : 'no') : ''}"><div class="in">${fb}<button class="btn wide ${Q.checked ? '' : 'red'}" data-act="${Q.checked ? 'next' : 'check'}" ${Q.pick == null ? 'disabled' : ''}>${Q.checked ? (Q.i < 4 ? 'Seguir' : 'Ver resultado') : 'Comprobar'}</button></div></div>`;
  }

  /* ---------- result ---------- */
  function result(S) {
    const R = S.res; const c = S.course; const L = 'ABCD';
    const head = R.passed ? (R.score === 5 ? '¡Perfecto!' : 'Sesión aprobada') : 'Casi: repasá y probá otra vez';
    const sub = R.passed ? `Sumaste ${R.xp} puntos.${R.next ? ' Se desbloqueó la sesión ' + R.next.n + ': ' + esc(R.next.title) + '.' : ''}` : `Para avanzar necesitás ${need(c)} de 5. Abajo tenés las que fallaste con su explicación.`;
    const lv = R.levelUp ? `<div class="card" style="border-color:var(--red)"><h3>Completaste el tramo ${esc(c.levels[R.s.li].name)}</h3>${c.levels[R.s.li + 1] ? `<p class="mute">Ya podés subir a ${esc(c.levels[R.s.li + 1].name)}.</p><button class="btn red" data-act="flag" data-li="${R.s.li}">Subir a ${esc(c.levels[R.s.li + 1].name)}</button>` : `<p class="mute">Era el último tramo del camino.</p><button class="btn red" data-act="flag" data-li="${R.s.li}">Ver la cumbre</button>`}</div>` : '';
    const items = R.qs.map((q, k) => `<li><span class="mk ${R.answers[k] ? 'ok' : 'no'}">${R.answers[k] ? A.check('#fff', 16) : '×'}</span><div><b>${esc(q.q)}</b>${R.answers[k] ? `<span class="mute">${esc(q.options[q.answer])}</span>` : `<span>Respondiste ${L[R.picks[k]]}. Correcta: ${L[q.answer]}, ${esc(q.options[q.answer])}.</span>${q.why ? `<p class="mute" style="margin-top:4px">${esc(q.why)}</p>` : ''}`}</div></li>`).join('');
    return `${topSimple(S)}<main class="res"><div class="score"><strong>${R.score}</strong><span>de 5</span></div><h1>${head}</h1><p style="font-size:17px">${sub}</p>${lv}
<ul class="rlist">${items}</ul></main>
<div class="cta"><div style="display:flex;gap:10px;max-width:560px;margin:0 auto">${R.passed ? `<button class="btn ghost" data-act="reread" style="flex:1">Releer</button><button class="btn red" data-act="tomap" style="flex:2">Volver al mapa</button>`
        : `<button class="btn ghost" data-act="reread" style="flex:1">Releer la lectura</button><button class="btn red" data-act="retry" style="flex:1" ${R.wait ? 'disabled' : ''}>${R.wait ? 'Preparando…' : 'Otras 5 preguntas'}</button>`}</div></div>`;
  }

  /* ---------- level up ---------- */
  function levelup(S) {
    const c = S.course; const li = S.lv; const lv = c.levels[li]; const next = c.levels[li + 1];
    const ss = sessionsOf(lv); const ps = ss.map(s => c.progress[s.id]).filter(Boolean);
    const avg = ps.length ? ps.reduce((a, p) => a + p.best, 0) / ps.length : 0;
    const weak = (c.weak || []).slice(-6);
    return `${topSimple(S)}<main class="res"><div class="lvup">${A.mountain({ progress: (li + 1) / c.levels.length, zones: c.levels.length, seed: 5 })}</div>
<h1>${next ? 'Completaste ' + esc(lv.name) : 'Llegaste a la cumbre de ' + esc(c.topic)}</h1>
<div class="kv"><div><b>${ss.length}</b><span>sesiones</span></div><div><b>${num(avg)}</b><span>promedio de 5</span></div><div><b>${S.profile.xp || 0}</b><span>puntos</span></div></div>
${weak.length ? `<div><p><b>Para reforzar</b></p><p class="mute">El próximo tramo empieza retomando lo que más te costó.</p><div class="chips" style="margin-top:8px">${weak.map(w => `<span class="tag">${esc(w)}</span>`).join('')}</div></div>` : ''}
${next ? `<p>El tramo ${esc(next.name)} se arma ahora, a partir de lo que ya estudiaste.</p>` : `<p>Completaste todos los tramos, de ${esc(c.levels[0].name)} a ${esc(lv.name)}.</p>`}</main>
<div class="cta"><div style="display:flex;gap:10px;max-width:560px;margin:0 auto"><button class="btn ghost" data-act="tomap" style="flex:1">Mapa</button>${next ? `<button class="btn red" data-act="levelgo" style="flex:2">Trazar ${esc(next.name)}</button>` : `<button class="btn red" data-act="new" style="flex:2">Aprender otro tema</button>`}</div></div>`;
  }

  /* ---------- sheets ---------- */
  function sheet(S) {
    const H = S.sheet; if (!H) return '';
    const c = S.course; let body = '';
    if (H.type === 'session') {
      const s = walk(c).list.find(x => x.id === H.sid); if (!s) return '';
      const tag = s.st === 'done' ? `<span class="tag ok">Aprobada, ${s.p.best}/5</span>` : s.st === 'cur' ? `<span class="tag red">Sesión actual</span>` : `<span class="tag">${A.lock()} Bloqueada</span>`;
      body = `${tag}<h2>${esc(s.title)}</h2><p>${esc(s.desc)}</p><p class="mute">${esc(c.levels[s.li].name)}, unidad ${s.ui + 1}: ${esc(s.unit)}</p>
${s.points && s.points.length ? `<div><b>Qué vas a ver</b><ul>${s.points.map(p => `<li>${esc(p)}</li>`).join('')}</ul></div>` : ''}
<div class="row">${s.st === 'lock' ? `<button class="btn" disabled>Completá la sesión anterior</button>` : `<button class="btn red" data-act="open" data-sid="${esc(s.id)}">${s.st === 'done' ? 'Volver a leer' : 'Empezar la lectura'}</button>`}<button class="btn ghost" data-act="close">Cerrar</button></div>`;
    }
    if (H.type === 'courses') {
      body = `<h2>Tus temas</h2><div class="clist">${S.courses.map(k => { const st = stats(k); return `<button class="citem" data-act="switch" data-cid="${esc(k.id)}" aria-current="${k.id === c?.id}"><b>${esc(k.topic)}</b><span class="mute nowrap">${esc(k.levels[curLevel(k)].name)}</span><div class="bar"><i style="width:${Math.round(st.done / st.total * 100)}%"></i></div><span class="mute" style="font-size:13px">${st.done} de ${st.total} sesiones</span></button>`; }).join('')}</div>
<div class="row"><button class="btn red" data-act="new">Nuevo tema</button><button class="btn ghost" data-act="close">Cerrar</button></div>`;
    }
    if (H.type === 'profile') {
      const done = S.courses.reduce((a, k) => a + stats(k).done, 0);
      body = `<div class="acct" style="border:0;padding:0"><img alt="" src="${esc(S.me?.avatarUrl || '')}" style="width:56px;height:56px"><div><h2>${esc(S.me?.name || 'Tu cuenta')}</h2><small>${S.mode === 'cuenta' ? 'Sesión iniciada con tu cuenta de Claude' : 'Sin cuenta: guardado en este navegador'}</small></div></div>
<div class="kv"><div><b>${S.profile.streak?.n || 0}</b><span>días de racha</span></div><div><b>${done}</b><span>sesiones aprobadas</span></div><div><b>${S.profile.xp || 0}</b><span>puntos</span></div></div>
<p class="note">${S.mode === 'cuenta' ? 'Tus temas, lecturas y resultados se guardan en tu cuenta y solo vos los ves. Para cerrar sesión, salí de claude.ai.' : 'Tu progreso vive en este navegador. Si borrás los datos del navegador, se pierde.'}</p>
${S.courses.length ? `<div class="clist">${S.courses.map(k => `<div class="citem"><b>${esc(k.topic)}</b><button class="link" data-act="del" data-cid="${esc(k.id)}">Borrar</button></div>`).join('')}</div>` : ''}
<div class="row"><button class="btn ghost" data-act="close">Cerrar</button></div>`;
    }
    if (H.type === 'del') {
      const k = S.courses.find(x => x.id === H.cid);
      body = `<h2>¿Borrar ${esc(k ? k.topic : 'este tema')}?</h2><p>Se borran sus lecturas, exámenes y tu progreso. No se puede deshacer.</p><div class="row"><button class="btn red" data-act="delyes" data-cid="${esc(H.cid)}">Borrar</button><button class="btn ghost" data-act="close">Cancelar</button></div>`;
    }
    return `<div class="scrim" data-act="scrim"><div class="sheet" role="dialog" aria-modal="true">${body}</div></div>`;
  }

  return { welcome, setup, planning, map, reader, quiz, result, levelup, sheet, genBox, endBox, summaryHTML, previewHTML, calcLine, setupSummary };
})();
