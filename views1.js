window.V1 = (() => {
  const { esc, num, plural, today, daysUntil, PHOTOS, photoOf, photoById, lenOf, levelSize, accOf, GRADE_WORDS, sessionsOf, walk, levelDone, stats, curLevel, nicheIcon, reviewCount, reviewTotal, reviewDue, questsOf, questMonth, Q_PTS, Q_BONUS, streakOf, weekOf, todayCount, longDate, pileOf, hoursLeft, wobbly, stonesOf, courseDone, WARDROBE, nameFull, nameFirst, avatarOf } = window.SD;
  const { ic, flame, logo, lockup, trail, ring, phone, pic, legal } = window.IC;
  const H = window.HITO;
  const nichePhoto = id => PHOTOS.find(p => p.niche === id) || photoById('sendero');
  const first = S => nameFirst(S.profile, S.me);
  const pct = c => { const st = stats(c); return st.total ? Math.round(st.done / st.total * 100) : 0; };
  const lvName = c => c.levels[curLevel(c)].name;
  /* a level done whose next one has no lessons yet; a course from before the catalog also ends at its first lesson never saved */
  const readyLv = c => { const i = c.levels.findIndex((lv, li) => levelDone(c, li) && c.levels[li + 1] && !c.levels[li + 1].units); return i < 0 && !c.cat ? walk(c).end : i; };
  const cap = s => s.charAt(0).toUpperCase() + s.slice(1);
  /* a level done whose next one has no lessons yet: coming soon in a course of the catalog, never in a course from before it */
  const soonTitle = (c, li) => (c.cat ? esc(c.levels[li + 1].name) + ', próximamente' : 'Fin de este curso de prueba');
  const lockLv = c => (c.cat
    ? `<div class="lock-lv"><span class="tile">${ic('clock', 20)}</span><div><b>${c.per} lecciones, próximamente</b><small>Estamos escribiendo este nivel. Cuando esté listo, aparece acá.</small></div></div>`
    : `<div class="lock-lv"><span class="tile">${ic('lock', 20)}</span><div><b>Sin lecciones nuevas</b><small>Este curso es de la versión de prueba y ya no suma lecciones.</small></div></div>`);
  const lockChip = c => (c.cat ? ic('clock', 14) + 'Próximamente' : ic('lock', 14) + 'Bloqueado');
  const NAV = [['home', 'Inicio', 'home'], ['course', 'Camino', 'route'], ['review', 'Repaso', 'review'], ['profile', 'Perfil', 'user']];
  const avatarSrc = S => esc(avatarOf(S.profile));

  /* ---------- shell: sidebar on laptops, switcher + tabs on phones ---------- */
  function shell(S, body) {
    const rc = reviewCount(S.courses); const c = S.course;
    const items = S.courses.map(k => `<button class="cl h${k.color}" data-act="switch" data-cid="${esc(k.id)}" aria-current="${!!c && k.id === c.id && S.tab === 'course'}"><span class="tile">${ic(nicheIcon(k), 18)}</span><span><b class="one">${esc(k.topic)}</b><small>${esc(lvName(k))}, ${pct(k)}%</small></span></button>`).join('');
    const sb = `<aside class="sb"><div class="logo">${lockup(30)}</div>
<nav class="nav">${NAV.map(([id, l, i]) => `<button class="ni" data-act="tab" data-v="${id}" aria-current="${S.tab === id ? 'page' : 'false'}">${ic(i, 20)}${l}${id === 'review' && rc ? `<span class="n">${rc}</span>` : ''}</button>`).join('')}</nav>
<div class="sbh"><span>Tus cursos</span><span>${S.courses.length}</span></div><div class="cls">${items}</div>
<button class="btn line sm" data-act="new">${ic('plus', 18)}Nuevo curso</button>
<button class="acc" data-act="tab" data-v="profile"><img alt="" src="${avatarSrc(S)}"><span><b class="one">${esc(nameFull(S.profile, S.me) || 'Tu cuenta')}</b><small>${S.own ? (S.acct ? esc(S.acct.email) : S.native ? 'Guardado en este dispositivo' : 'Guardado en este navegador') : S.mode === 'cuenta' ? 'Cuenta de Claude' : 'Guardado en este navegador'}</small></span></button></aside>`;
    const tb = `<header class="tb">${c ? `<button class="sw h${c.color}" data-act="switcher" aria-label="Cambiar de curso"><span class="tile sm">${ic(nicheIcon(c), 16)}</span><span><b class="one">${esc(c.topic)}</b><small>${esc(lvName(c))}, ${pct(c)}%</small></span>${ic('down', 18)}</button>` : `<div class="logo" style="flex:1">${lockup(28)}</div>`}
<button class="streak" data-act="trail" aria-label="Racha: ${plural(streakOf(S.profile), 'día', 'días')}. Ver tu sendero">${flame()}${streakOf(S.profile)}</button><button class="av" data-act="tab" data-v="profile" aria-label="Tu cuenta"><img alt="" src="${avatarSrc(S)}"></button></header>`;
    const tabs = `<nav class="tabs">${NAV.map(([id, l, i]) => `<button class="tab" data-act="tab" data-v="${id}" aria-current="${S.tab === id ? 'page' : 'false'}">${ic(i, 22)}<span>${l}</span>${id === 'review' && rc ? `<span class="dot">${rc > 99 ? '99+' : rc}</span>` : ''}</button>`).join('')}</nav>`;
    return `<div class="shell">${sb}<div>${tb}<main class="view" data-key="${S.tab === 'course' && c ? 'course:' + esc(c.id) : S.tab}">${body}</main></div>${tabs}</div>`;
  }

  /* ---------- welcome / sign in ---------- */
  function welcome(S) {
    let acct;
    if (S.view === 'boot') acct = `<button class="btn pri block" disabled>${S.own ? 'Cargando…' : 'Conectando tu cuenta…'}</button>`;
    else if (S.own) acct = S.acct
      ? `<div class="who"><img alt="" src="${avatarSrc(S)}"><div><b>${esc(nameFull(S.profile, S.me) || 'Tu cuenta')}</b><small>Sesión iniciada como ${esc(S.acct.email)}</small></div></div><button class="btn pri block" data-act="start">Empezar</button>`
      : `<button class="btn pri block" data-act="start">Empezar</button><button class="btn line block" data-act="login">Ya tengo una cuenta</button><p class="mute" style="font-size:14px">No hace falta una cuenta para empezar. Cuando quieras, guardás tu progreso con tu correo.</p><p class="mute legalnote">Al tocar Empezar, aceptás los ${legal(S, 'terminos', 'Términos y condiciones')} y la ${legal(S, 'privacidad', 'Política de privacidad')}.</p>`;
    else if (S.mode === 'cuenta') acct = `<div class="who"><img alt="" src="${avatarSrc(S)}"><div><b>${esc(nameFull(S.profile, S.me) || 'Tu cuenta de Claude')}</b><small>Sesión iniciada con tu cuenta de Claude</small></div></div>
<button class="btn pri block" data-act="start">${first(S) ? 'Continuar como ' + esc(first(S)) : 'Continuar'}</button><button class="link" data-act="nickedit" style="justify-self:start;margin-top:-10px">${S.profile.nick ? 'Cambiar el nombre' : 'Usar otro nombre'}</button><p class="mute" style="font-size:14px">Tus cursos y tu progreso se guardan en tu cuenta. Nadie más los ve.</p>`;
    else acct = `<div class="warn">No hay una cuenta de Claude conectada en esta vista, así que tu progreso se va a guardar solo en este navegador. Para tenerlo en tu cuenta, abrí la página en claude.ai con tu sesión iniciada.</div><button class="btn dark block" data-act="start">Seguir en este navegador</button>`;
    return `<div class="wel"><div class="wel-l"><div class="logo" style="padding:0">${lockup(40)}</div>
<div class="whito">${H.play(H.frames('saluda'), 104, H.LABEL.saluda, '', !!S.fresh)}<p class="say">Hola. Soy Hito: te marco el próximo paso.</p></div>
<h1>Aprendé paso a paso, unos minutos por día</h1><p class="lead">Elegís un curso y seguís un camino de lecciones cortas: una idea por vez y, enseguida, ejercicios para practicarla.</p>
<ul class="feat"><li><span class="tile h1">${ic('route', 20)}</span><div><b>Un mapa por curso</b><span>Unidades y lecciones que avanzan de a poco, nivel por nivel.</span></div></li>
<li><span class="tile h2">${ic('bulb', 20)}</span><div><b>Lecciones de pocos minutos</b><span>Tarjetas cortas y ejercicios para elegir, completar, ordenar y unir, con la respuesta al instante.</span></div></li>
<li><span class="tile h3">${ic('review', 20)}</span><div><b>Repaso que se adapta</b><span>Lo que fallás vuelve hasta que lo domines.</span></div></li></ul>
<div class="acct">${acct}</div></div><div class="wel-r">${pic(photoById('cumbres'), '(max-width:860px) 100vw, 50vw', 'wph', true)}${trail(.5, 560, 'big')}${phone({})}</div></div>`;
  }

  /* ---------- choosing a course from the catalog ---------- */
  const setupCourse = S => (S.cat ? S.cat.courses.find(k => k.id === S.form.course) || null : null);
  const ownOf = (S, k) => (k ? S.courses.find(c => c.cat === k.id) || null : null);
  /* the levels from the one you start at, and the lessons they hold; a level still being written counts as a full one */
  function setupSummary(S) {
    const k = setupCourse(S); if (!k) return { path: [], total: 0 };
    const from = Math.max(0, k.levels.findIndex(l => l.name === S.form.start));
    const path = k.levels.slice(from); const per = Math.max(0, ...k.levels.map(levelSize)) || 12;
    return { path, total: path.reduce((a, l) => a + (l.units ? levelSize(l) : per), 0) };
  }
  function calcLine(S) {
    const F = S.form;
    if (!F.examOn) return '';
    if (!F.date) return `<div class="calc" id="calc">Elegí la fecha del examen para calcular tu ritmo.</div>`;
    const d = daysUntil(F.date); const { total } = setupSummary(S);
    if (d < 1) return `<div class="calc" id="calc">La fecha tiene que ser posterior a hoy.</div>`;
    return `<div class="calc" id="calc">Faltan <b>${plural(d, 'día', 'días')}</b>. Ritmo sugerido: <b>${plural(Math.ceil(total / d), 'lección', 'lecciones')} por día</b>.</div>`;
  }
  function summaryHTML(S) {
    const k = setupCourse(S); if (!k) return '<b class="one">Elegí un curso</b>';
    if (ownOf(S, k)) return `<b class="one">${esc(k.title)}</b>Ya lo estás haciendo`;
    if (k.soon) return `<b class="one">${esc(k.title)}</b>Próximamente`;
    const { path, total } = setupSummary(S); const min = lenOf({ length: 'media' }).min;
    const ready = path.reduce((a, l) => a + (l.units ? levelSize(l) : 0), 0);
    return `<b class="one">${esc(k.title)}</b>${plural(path.length, 'nivel', 'niveles')}, ${ready < total ? plural(ready, 'lección lista', 'lecciones listas') : total + ' lecciones'} de ${min} min`;
  }
  /* a course you already have opens; a new one needs a level that is ready, and an exam date after today */
  function setupOk(S) {
    const k = setupCourse(S); const F = S.form; if (!k) return false;
    if (ownOf(S, k)) return true;
    const l = k.levels.find(x => x.name === F.start);
    return !k.soon && !!(l && l.units) && (!F.examOn || (!!F.date && daysUntil(F.date) >= 1));
  }
  const STARTS = { Principiante: ['bars1', 'Lo veo por primera vez'], Intermedio: ['bars2', 'Ya conozco lo básico'], Avanzado: ['bars3', 'Quiero profundizar'] };
  function setup(S) {
    const F = S.form; const cat = S.cat; const k = setupCourse(S); const own = ownOf(S, k);
    const head = `<header class="ftb">${S.courses.length ? `<button class="ib" data-act="tab" data-v="${S.tab || 'home'}" aria-label="Cancelar">${ic('close')}</button>` : `<div class="logo" style="padding:0 4px">${logo(34)}</div>`}<div class="ttl"><b>Nuevo curso</b><small>${S.courses.length ? plural(S.courses.length, 'curso activo', 'cursos activos') : 'Tu primer curso'}</small></div></header>`;
    const intro = `<div><h1>Elegí un curso</h1><p class="mute" style="margin-top:8px">Cada curso es un camino de lecciones cortas, nivel por nivel.</p></div>`;
    if (!cat || !k) return head + `<main class="setup">${intro}${S.catErr ? `<div class="warn">No pudimos cargar los cursos. Revisá tu conexión y probá de nuevo.</div><div><button class="btn pri" data-act="catretry">Probar de nuevo</button></div>`
      : `<div class="lwait" role="status"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><p class="mute">Cargando los cursos…</p></div>`}</main>`;
    const opt = (act, v, on, icon, b, s, off) => `<button type="button" class="opt" data-act="${act}" data-v="${v}" aria-pressed="${on}"${off ? ' disabled' : ''}><span class="oi">${ic(icon, 20)}</span><b>${b}</b><small>${s}</small></button>`;
    const areas = `<fieldset class="fs"><legend>Área</legend><div class="ngrid three">${cat.areas.map(a => `<button type="button" class="nopt" data-act="area" data-v="${esc(a.id)}" aria-pressed="${F.niche === a.id}">${pic(nichePhoto(a.id), '(max-width:600px) 34vw, 260px')}<span class="nn">${ic(a.icon, 16)}${esc(a.name)}</span>${F.niche === a.id ? `<span class="nck">${ic('check', 14, 3)}</span>` : ''}</button>`).join('')}</div></fieldset>`;
    const card = x => {
      const on = x.id === k.id; const ready = x.levels.filter(l => l.units).length;
      const meta = ownOf(S, x) ? `<span class="chip ok">${ic('check', 14, 3)}Ya lo estás haciendo</span>`
        : x.soon ? `<span class="chip">${ic('clock', 14)}Próximamente</span>`
        : `<span class="chip">${plural(x.levels.length, 'nivel', 'niveles')}</span>${ready < x.levels.length ? `<span class="chip">${ready === 1 ? 'El primero, listo' : plural(ready, 'listo', 'listos')}</span>` : ''}`;
      return `<button type="button" class="copt" data-act="pickc" data-v="${esc(x.id)}" aria-pressed="${on}"><span class="cph">${pic(photoById(x.photo) || nichePhoto(x.area), '96px')}</span><span class="ctx"><b>${esc(x.title)}</b><small>${esc(x.desc)}</small><span class="cm">${meta}</span></span>${on ? `<span class="nck">${ic('check', 14, 3)}</span>` : ''}</button>`;
    };
    const list = cat.courses.filter(x => x.area === F.niche);
    const courses = `<fieldset class="fs"><legend>Curso</legend><div class="cgl">${list.map(card).join('')}</div></fieldset>`;
    let rest;
    if (own) rest = `<div class="calc">Ya tenés este curso: seguís desde donde lo dejaste.</div>`;
    else if (k.soon) rest = `<div class="calc">Estamos terminando de escribir este curso. Mientras tanto, podés empezar otro.</div>`;
    else rest = `<fieldset class="fs"><legend>¿Desde qué nivel arrancás?</legend><div class="ogrid three">${k.levels.filter(l => STARTS[l.name]).map(l => opt('lvl', l.name, F.start === l.name, STARTS[l.name][0], l.name, l.units ? STARTS[l.name][1] : 'Próximamente', !l.units)).join('')}</div></fieldset>
<fieldset class="fs"><legend>Tu meta diaria</legend><p class="hint">Lecciones por día, para todos tus cursos. Cada día que la cumplís, Hito suma una piedra a tu semana.</p><div class="seg" role="group" aria-label="Lecciones por día" style="justify-self:start">${[1, 2, 3, 5].map(v => `<button type="button" data-act="fgoal" data-v="${v}" aria-pressed="${(F.goal || 1) === v}">${v}</button>`).join('')}</div></fieldset>
<fieldset class="fs"><legend>Examen</legend><button type="button" class="switch" data-act="exam" aria-pressed="${F.examOn}"><span><b>Es para un examen</b><small>Te mostramos la cuenta regresiva y el ritmo para llegar con todo hecho.</small></span><span class="tog"></span></button>
${F.examOn ? `<div class="exam"><div><label for="f-date">Fecha del examen</label><input class="inp" type="date" id="f-date" data-f="date" min="${today()}" value="${esc(F.date)}"></div>
<div><label for="f-target">Nota que querés sacar</label><div class="grade"><strong id="gv">${F.target}</strong><span class="mute">de 10, <span id="gw">${GRADE_WORDS[F.target]}</span></span></div><input type="range" id="f-target" data-f="target" min="4" max="10" step="1" value="${F.target}"></div></div>${calcLine(S)}` : ''}</fieldset>`;
    return head + `<main class="setup">${intro}${areas}${courses}${rest}</main>
<div class="sbar"><div class="in"><div class="txt" id="sum">${summaryHTML(S)}</div><button class="btn pri" data-act="create" id="createbtn" ${setupOk(S) ? '' : 'disabled'}>${own ? 'Ir a tu curso' : 'Empezar curso'}</button></div></div>`;
  }

  /* ---------- the week: one stone per day you meet your goal, seven make a cairn ---------- */
  const daysTxt = n => plural(n, 'día', 'días');
  const DAYNAME = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo'];
  function weekDots(p) {
    return `<div class="wkd" role="list" aria-label="Tu semana">${weekOf(p).map((d, i) => {
      const cls = d.stone ? 's' : d.wedge ? 'w' : d.now ? 'now' : '';
      const say = d.stone ? 'piedra puesta' : d.wedge ? 'sostenido con una cuña' : d.now ? 'hoy, falta la piedra' : d.future ? 'todavía no llegó' : 'sin piedra';
      const dot = d.stone ? ic('check', 14, 3.2) : d.wedge ? H.img(H.wedge(), 20) : '';
      return `<div class="wday${d.now ? ' today' : ''}" role="listitem" aria-label="${DAYNAME[i]}: ${say}"><span aria-hidden="true">${d.l}</span><i class="wd ${cls}" aria-hidden="true">${dot}</i></div>`;
    }).join('')}</div>`;
  }
  /* what the pile is doing now */
  function weekState(p) {
    const t = weekOf(p).find(d => d.now); const n = pileOf(p).length;
    if (n >= 7) return 'completa';
    if (t.stone) return 'hecha';
    if (t.wedge) return 'cuna';
    if (wobbly(p)) return 'tambalea';
    return 'hoy';
  }
  function weekCard(S) {
    const p = S.profile; const kinds = pileOf(p); const strk = streakOf(p); const goal = p.goal || 1; const tc = todayCount(p);
    const state = weekState(p); const left = Math.max(1, goal - tc); const cunas = p.cunas || 0;
    const c = S.course; const nx = c ? walk(c).cur : null; const len = c ? lenOf(c) : null;
    /* a short practice needs exercises already done; otherwise the next lesson is the way to save the day */
    const canPractice = reviewTotal(S.courses) >= 3 || (!!c && stats(c).done > 0);
    const sleep = state === 'hoy' && !tc && !strk;
    const say = {
      hoy: sleep ? `Te ${left === 1 ? 'falta' : 'faltan'} ${plural(left, 'lección', 'lecciones')} para la meta de hoy.` : tc ? `Te ${left === 1 ? 'falta' : 'faltan'} ${plural(left, 'lección', 'lecciones')} para la piedra de hoy.` : 'Falta la piedra de hoy.',
      tambalea: 'Se tambalea. Todavía llegás.',
      hecha: strk > 1 && strk >= (p.best || 0) ? `${strk} días seguidos. Tu mejor racha.` : strk > 1 ? `${strk} días seguidos.` : 'La de hoy ya está.',
      cuna: 'Una cuña sostiene la de hoy.',
      completa: 'Siete de siete. Quedó plantada.'
    }[state];
    const alt = {
      hoy: sleep ? 'Hito duerme al lado de la pila de la semana' : `Hito señala la pila de la semana: ${plural(kinds.length, 'piedra', 'piedras')} y, arriba, el lugar de la de hoy punteado`,
      tambalea: 'La piedra de arriba de la pila se tambalea y Hito levanta las manos para atajarla',
      hecha: `Hito contento al lado de la pila de la semana, con ${plural(kinds.length, 'piedra', 'piedras')}`,
      cuna: 'Hito al lado de la pila, sostenida hoy por una cuña',
      completa: 'Hito festeja con las manos arriba al lado de la pila completa de siete piedras'
    }[state];
    const pic = H.sceneLoop(state === 'cuna' ? 'hoy' : state, { kinds, sleep });
    const hrs = hoursLeft(); const hrsTxt = hrs < 1 ? 'Queda menos de una hora' : hrs === 1 ? 'Queda 1 hora' : `Quedan ${hrs} horas`;
    const lessonLine = nx ? `<div class="wkl"><small>Lección ${nx.n} · ${len.min} min</small><b>${esc(nx.title)}</b></div>`
      : canPractice ? `<div class="wkl"><small>Práctica corta · 3 min</small><b>Cinco ejercicios de lo que ya hiciste</b></div>` : '';
    const cunaBtn = cunas ? `<button class="btn line block" data-act="cuna">${H.img(H.wedge(), 33)}Usar una cuña · te ${cunas === 1 ? 'queda 1' : 'quedan ' + cunas}</button>` : '';
    let body;
    if (state === 'tambalea') body = `<div class="wkt"><h3>Tu pila se tambalea</h3><p class="mute">${hrsTxt} para sumar la de hoy. ${cunas ? 'Si hoy no podés, una cuña la sostiene hasta mañana.' : canPractice ? 'Una práctica corta también cuenta para tu meta.' : 'Con una lección alcanza.'}</p></div>
<div class="wkb">${canPractice ? `<button class="btn pri block" data-act="practice">Práctica corta · 3 min</button>` : nx ? `<button class="btn pri block" data-act="sumar">Lección ${nx.n} · ${len.min} min</button>` : ''}${cunaBtn}</div>`;
    else if (state === 'completa') body = `${weekDots(p)}<div class="wkt"><h3>Plantaste un hito en tu sendero</h3><p class="mute">Queda ahí aunque después se corte la racha.</p></div><div class="wkb"><button class="btn pri block" data-act="trail">Ver tu sendero</button></div>`;
    else if (state === 'hecha') body = `${weekDots(p)}<p class="mute wkn">${tc > goal ? `Hoy hiciste ${plural(tc, 'lección', 'lecciones')} y la piedra es una por día.` : 'Una piedra por día.'}${kinds.length < 7 ? ` Con ${plural(7 - kinds.length, 'más', 'más')}, la semana queda plantada en tu sendero.` : ''}</p>${nx ? `<div class="wkb"><button class="btn line block" data-act="sumar">Seguir con ${esc(nx.title)}</button></div>` : ''}`;
    else if (state === 'cuna') body = `${weekDots(p)}<p class="mute wkn">Tu pila aguanta hasta mañana. Si estudiás hoy igual, la cuña vuelve.</p>${lessonLine}<div class="wkb"><button class="btn pri block" data-act="sumar">Sumar la de hoy</button></div>`;
    else body = `${weekDots(p)}${lessonLine}${nx || canPractice ? `<div class="wkb"><button class="btn pri block" data-act="sumar">Sumar la de hoy</button></div>` : `<div class="wkb"><button class="btn pri block" data-act="tab" data-v="course">Ver el camino</button></div>`}`;
    return `<section class="card wk"><div class="wkh"><h2>Tu semana</h2>${strk ? `<span class="chip brand fire">${flame(16)}${daysTxt(strk)}</span>` : ''}</div>
<div class="wks${state === 'tambalea' ? ' night' : ''}"><p class="say">${say}</p>${H.loop(pic, 300, alt, 'wkp', '', S.visit)}</div>${body}
<div class="wkf"><span class="mute">${H.img(H.wedge(), 27)}${cunas ? plural(cunas, 'cuña', 'cuñas') : 'Sin cuñas'}</span><button class="link" data-act="trail">Tu sendero</button></div></section>`;
  }
  function notice(S) {
    const N = S.notice; if (!N) return '';
    const x = `<button class="ib" data-act="noticex" aria-label="Cerrar aviso">${ic('close', 20)}</button>`;
    if (N.type === 'held') return `<section class="note">${H.img(H.wedge(), 42)}<div><b>${N.n === 1 ? 'Una cuña sostuvo tu pila' : N.n + ' cuñas sostuvieron tu pila'}</b><small>${N.n === 1 ? 'Ayer no hubo lección' : `Hubo ${N.n} días sin lección`} y tu racha sigue. Hoy, otra piedra.</small></div>${x}</section>`;
    if (N.type === 'planted') return `<section class="note">${H.img(H.pose('festeja'), 44)}<div><b>Plantaste un hito en tu sendero</b><small>Una semana completa. Queda ahí aunque después se corte la racha.</small></div><button class="btn sm line" data-act="trail">Ver</button>${x}</section>`;
    if (N.type === 'news') return `<section class="note news">${H.img(H.pose('hola'), 44)}<div><b>Nuevo en Sendero: cursos listos</b><small>Las lecciones ahora vienen escritas de antemano y abren al instante. Lo que hiciste en la versión de prueba queda guardado.</small></div><button class="btn sm line" data-act="news">Ver</button>${x}</section>`;
    if (N.type === 'acct') return `<section class="note">${H.img(H.pose('hola'), 44)}<div><b>Guardá tu progreso</b><small>Con una cuenta no lo perdés si cambiás de ${S.native ? 'teléfono' : 'navegador'}, y lo seguís en otros dispositivos.</small></div><button class="btn sm line" data-act="login">Crear cuenta</button><button class="ib" data-act="acctlater" aria-label="Ahora no">${ic('close', 20)}</button></section>`;
    if (N.type === 'items') { const names = N.ids.map(id => (WARDROBE.find(w => w.id === id) || {}).name).filter(Boolean); return `<section class="note">${H.img(H.pose('hola', { head: N.ids.find(id => (WARDROBE.find(w => w.id === id) || {}).slot === 'head') || null }), 44)}<div><b>Nuevo en el armario</b><small>${esc(names.join(', '))}.</small></div><button class="btn sm line" data-act="armario">Ver</button>${x}</section>`; }
    return '';
  }

  /* ---------- the day's three challenges: on the home screen, and after a lesson with the ones it completed ---------- */
  const QICON = { lessons: 'book', ok: 'note', xp: 'spark', run: 'target', perfect: 'check', rev: 'review' };
  function quests(S, now, all) {
    const p = S.profile; const qs = questsOf(p, reviewCount(S.courses)); const done = qs.filter(q => q.ok).length; const m = questMonth(p);
    const row = q => `<li class="qi${q.ok ? ' ok' : ''}${now && now.includes(q.t) ? ' now' : ''}"><span class="qk">${q.ok ? ic('check', 16, 3) : ic(QICON[q.k] || 'target', 16)}</span><div><b>${esc(q.t)}</b><div class="pbar brandbar" aria-hidden="true"><i style="width:${Math.round(q.a / q.n * 100)}%"></i></div></div><small>${q.ok ? `<span class="sr">Hecho, </span>+${Q_PTS}` : `${q.a} de ${q.n}`}</small></li>`;
    const sub = all ? `Completaste los tres: +${Q_BONUS} puntos extra.` : done === 3 ? 'Completaste los tres. Mañana hay otros.' : `+${Q_PTS} puntos cada uno y +${Q_BONUS} si hacés los tres.`;
    return `<section class="card qc"><div class="qch"><h2>Desafíos de hoy</h2><span class="chip${done === 3 ? ' ok' : ''}">${done} de 3</span></div><p class="mute qs">${sub}</p><ul class="ql">${qs.map(row).join('')}</ul>${m && !now ? `<p class="mute qm">${m === 1 ? 'Este mes completaste los tres un día.' : `Este mes completaste los tres en ${m} días.`}</p>` : ''}</section>`;
  }

  /* ---------- home ---------- */
  function home(S) {
    const c = S.course; const nx = c ? walk(c).cur : null; const st = c ? stats(c) : null; const rl = c ? readyLv(c) : -1; const rp = c ? photoOf(c) : null;
    const resume = c ? `<section class="resume h${c.color}${rp ? ' ph' : ''}">${pic(rp, '(max-width:600px) 100vw, 560px', 'rimg', true)}<div class="rt"><div><small>Seguí con ${esc(c.topic)}</small><h2 style="margin-top:6px">${nx ? esc(nx.title) : rl >= 0 ? soonTitle(c, rl) : 'Completaste el camino'}</h2>${nx ? `<p style="margin-top:6px">${esc(c.levels[nx.li].name)}, unidad ${nx.ui + 1}: ${esc(nx.unit)}</p>` : ''}</div>
<div style="display:grid;gap:8px"><div class="pbar"><i style="width:${pct(c)}%"></i></div><small>${st.done} de ${st.total} lecciones</small></div>
<div>${nx ? `<button class="btn white" data-act="open" data-cid="${esc(c.id)}" data-sid="${esc(nx.id)}">${ic('play', 18)}${st.done ? 'Continuar' : 'Empezar'}</button>` : rl >= 0 && st.done ? `<button class="btn white" data-act="practice">Práctica corta</button>` : rl >= 0 ? `<button class="btn white" data-act="new">Ver los cursos</button>` : `<button class="btn white" data-act="new">Nuevo curso</button>`}</div></div>${rp ? '' : trail(pct(c) / 100, 190, 'rs')}</section>` : '';
    const cards = S.courses.map(k => { const kn = walk(k).cur; const ks = stats(k); const kp = photoOf(k); return `<article class="cc h${k.color}"><button class="cov${kp ? ' ph' : ''}" data-act="switch" data-cid="${esc(k.id)}" tabindex="-1" aria-hidden="true">${kp ? pic(kp, '(max-width:600px) 100vw, 380px') : trail(pct(k) / 100, 104)}<span class="ct">${ic(nicheIcon(k), 22)}</span></button><div class="cb"><button class="top" data-act="switch" data-cid="${esc(k.id)}"><span><b>${esc(k.topic)}</b><small>${esc(k.nicheName)}, ${esc(lvName(k))}</small></span></button>
<div class="pbar"><i style="width:${pct(k)}%"></i></div><p class="nx">${kn ? `Sigue: <b>${esc(kn.title)}</b>` : readyLv(k) >= 0 ? `<b>${soonTitle(k, readyLv(k))}</b>` : '<b>Camino completo</b>'}<br>${ks.done} de ${ks.total} lecciones${k.exam ? ', examen en ' + plural(Math.max(0, daysUntil(k.exam.date)), 'día', 'días') : ''}</p>
<div class="act">${kn ? `<button class="btn hue sm" data-act="open" data-cid="${esc(k.id)}" data-sid="${esc(kn.id)}">Continuar</button>` : ''}<button class="btn sm" data-act="switch" data-cid="${esc(k.id)}">Ver camino</button></div></div></article>`; }).join('');
    const exams = S.courses.filter(k => k.exam && daysUntil(k.exam.date) >= 0).sort((a, b) => daysUntil(a.exam.date) - daysUntil(b.exam.date));
    const rc = reviewCount(S.courses);
    return `<section class="hello"><div><h1>Hola${first(S) ? ', ' + esc(first(S)) : ''}</h1><p>${esc(cap(longDate()))}</p></div><button class="btn line sm" data-act="new">${ic('plus', 18)}Nuevo curso</button></section>
${notice(S)}<div class="hgrid"${c ? '' : ' style="grid-template-columns:minmax(0,1fr)"'}>${resume}${weekCard(S)}</div>
${S.courses.length ? quests(S) : ''}
${rc ? `<section class="cnext" style="background:var(--brandsoft)"><span class="tile" style="background:var(--brand)">${ic('review', 20)}</span><div><b>${plural(rc, 'ejercicio para repasar hoy', 'ejercicios para repasar hoy')}</b><small>Los que fallaste, justo antes de que se te olviden.</small></div><button class="btn pri sm" data-act="tab" data-v="review">Repasar</button></section>` : ''}
<section class="sec"><div class="sech"><h2>Tus cursos</h2><span class="mute">${plural(S.courses.length, 'curso', 'cursos')}</span></div><div class="cgridh">${cards}<button class="cc new" data-act="new"><span class="tile">${ic('plus', 22)}</span><b>Nuevo curso</b><span>Elegí otro del catálogo</span></button></div></section>
${exams.length ? `<section class="sec"><div class="sech"><h2>Exámenes</h2></div><div class="exl">${exams.map(k => { const ks = stats(k); const d = daysUntil(k.exam.date); return `<div class="exr h${k.color}"><div class="d">${d}<small>${d === 1 ? 'día' : 'días'}</small></div><div><b class="one">${esc(k.topic)}</b><small class="mute">${esc(k.exam.date.split('-').reverse().join('/'))}, meta ${k.exam.target}/10${ks.grade != null ? ', vas en ' + num(ks.grade) : ''}${ks.pace ? ', ' + plural(ks.pace, 'lección', 'lecciones') + ' por día' : ''}</small></div><button class="btn sm line" data-act="switch" data-cid="${esc(k.id)}">Ver</button></div>`; }).join('')}</div></section>` : ''}`;
  }

  /* ---------- course: map ---------- */
  const OFF = [0, 52, 76, 52, 0, -52, -76, -52];
  function unitNodes(S, c, ss, k) {
    const RH = 124, TOP = 40; const H = TOP + RH * ss.length;
    const pts = ss.map((s, i) => [Math.round(OFF[(s.n - 1) % 8] * k), TOP + RH * i + RH / 2, s]);
    let line = '';
    for (let i = 0; i < pts.length - 1; i++) {
      const [ax, ay] = pts[i], [bx, by, bs] = pts[i + 1], my = (ay + by) / 2; const on = bs.st !== 'lock';
      line += `<path d="M${ax},${ay} C${ax},${my} ${bx},${my} ${bx},${by}" fill="none" stroke="${on ? 'var(--h)' : 'var(--bg3)'}" stroke-width="${on ? 6 : 5}" stroke-linecap="round" ${on ? '' : 'stroke-dasharray="1 12"'}/>`;
    }
    const anyDone = Object.keys(c.progress).length > 0;
    const html = pts.map(([x, y, s]) => {
      const r = (s.st === 'cur' ? 40 : 34) * (k < 1 ? .9 : 1); const g = s.st === 'cur' ? 22 : 14;
      const lab = `${esc(s.title)}${s.st === 'done' ? `<small>${Math.round(accOf(s.p) * 100)}% de aciertos</small>` : s.st === 'cur' ? `<small>${lenOf(c).min} min, ${lenOf(c).ex} ejercicios</small>` : ''}`;
      const pos = x > 0 ? `right:calc(50% - ${x - r - g}px);width:calc(50% + ${x - r - g - 4}px);text-align:right` : `left:calc(50% + ${x + r + g}px);width:calc(50% - ${x + r + g + 4}px)`;
      const inner = s.st === 'done' ? ic('check', 28, 3) : s.st === 'cur' ? `${ic('play', 28)}<span class="bub">${anyDone ? 'Seguí acá' : 'Empezar'}</span>` : s.n;
      return `<button class="nd ${s.st}" style="left:calc(50% + ${x}px);top:${y}px" data-act="node" data-sid="${esc(s.id)}" aria-label="Lección ${s.n}: ${esc(s.title)}">${inner}</button><span class="nl ${s.st === 'lock' ? 'lock' : ''}" style="top:${y}px;${pos}">${lab}</span>`;
    }).join('');
    return `<div class="nodes" style="height:${H}px"><svg width="1" height="${H}" aria-hidden="true">${line}</svg>${html}</div>`;
  }
  function mapView(S, c, list) {
    const k = (window.innerWidth || 800) < 420 ? .74 : 1;
    return `<div class="path">${c.levels.map((lv, li) => {
      const ss = list.filter(s => s.li === li); const done = levelDone(c, li); const next = c.levels[li + 1];
      const head = `<div class="lvh"><div><h2>${esc(lv.name)}</h2>${lv.goal ? `<p>${esc(lv.goal)}</p>` : ''}</div><span class="chip ${done ? 'ok' : ''}">${lv.units ? (done ? ic('check', 14, 3) + 'Completo' : ss.filter(s => s.st === 'done').length + ' de ' + ss.length) : lockChip(c)}</span></div>`;
      if (!lv.units) return head + lockLv(c);
      const units = lv.units.map((u, ui) => {
        const us = ss.filter(s => s.ui === ui); const st = us.every(s => s.st === 'done') ? 'done' : us.some(s => s.st === 'cur') ? 'on' : '';
        return `<div class="ub ${st}"><div><small>Unidad ${ui + 1}${st === 'done' ? ', completa' : ''}</small><b>${esc(u.title)}</b></div><button class="ib" data-act="unit" data-li="${li}" data-ui="${ui}" aria-label="Temas de la unidad">${ic('list', 20)}</button></div>${unitNodes(S, c, us, k)}`;
      }).join('');
      const ready = done && next && !next.units; const last = !next;
      const mpic = last ? (done ? H.pose('cumbre') : H.pose('mira', { stones: stonesOf(c, li) })) : H.pose(done ? 'bien' : 'mira', { stones: done ? stonesOf(c, li + 1) : stonesOf(c, li) });
      const ms = `<div class="ms ${ready || (last && done) ? 'ready' : done ? 'done' : ''}"><span class="msh${done ? '' : ' off'}">${H.img(mpic, 92)}</span><b>${last ? (done ? 'Cumbre alcanzada' : 'Final del camino') : done ? (ready ? soonTitle(c, li) : esc(next.name) + ' desbloqueado') : 'Al terminar: ' + esc(next.name)}</b>${ready || (last && done) ? `<button class="btn hue" data-act="flag" data-li="${li}">Ver tu logro</button>` : ''}</div>`;
      return head + units + ms;
    }).join('')}</div>`;
  }
  function listView(S, c, list) {
    return `<div class="path">${c.levels.map((lv, li) => {
      const ss = list.filter(s => s.li === li);
      const head = `<div class="lvh"><h2>${esc(lv.name)}</h2><span class="chip">${lv.units ? ss.filter(s => s.st === 'done').length + ' de ' + ss.length : lockChip(c)}</span></div>`;
      if (!lv.units) return head + lockLv(c);
      return head + `<div class="ls">${lv.units.map((u, ui) => `<div class="lsu">Unidad ${ui + 1}: ${esc(u.title)}</div>` + ss.filter(s => s.ui === ui).map(s => `<button class="lr ${s.st}" data-act="${s.st === 'lock' ? 'node' : 'open'}" data-sid="${esc(s.id)}"><span class="st">${s.st === 'done' ? ic('check', 18, 3) : s.st === 'lock' ? ic('lock', 16) : s.n}</span><span><b>${esc(s.title)}</b><small>${esc(s.desc)}</small></span>${s.st === 'done' ? `<span class="chip ok">${Math.round(accOf(s.p) * 100)}%</span>` : s.st === 'cur' ? `<span class="chip hue">Siguiente</span>` : ''}</button>`).join('')).join('')}</div>`;
    }).join('')}</div>`;
  }
  function examCard(c, st) {
    if (!c.exam) return '';
    const d = st.days;
    return `<div class="card"><h3>Examen</h3><div style="display:flex;align-items:baseline;gap:8px"><b style="font-size:36px;font-weight:800;letter-spacing:-.03em">${d > 0 ? d : d === 0 ? 'Hoy' : 'Pasó'}</b>${d > 0 ? `<span class="mute">${d === 1 ? 'día' : 'días'}, el ${esc(c.exam.date.split('-').reverse().join('/'))}</span>` : ''}</div>
<p>Meta <b>${c.exam.target}/10</b>. ${st.grade != null ? `Tus aciertos proyectan <b>${num(st.grade)}</b>${st.grade >= c.exam.target ? ', vas por encima.' : '.'}` : 'Todavía no hay lecciones hechas para proyectar.'}</p>${st.pace ? `<p class="mute">Ritmo para llegar: ${plural(st.pace, 'lección', 'lecciones')} por día.</p>` : ''}</div>`;
  }
  function course(S) {
    const c = S.course;
    if (!c) return `<div class="empty"><h3>Todavía no tenés cursos</h3><p class="mute">Elegí un curso para empezar tu camino.</p><button class="btn pri" data-act="new">Elegir un curso</button></div>`;
    const { list, cur } = walk(c); const st = stats(c); const rl = readyLv(c); const rv = reviewDue(c); const cp = photoOf(c);
    const next = cur ? `<div class="cnext h${c.color}"><span class="tile">${ic('play', 20)}</span><div><small>Siguiente lección</small><b class="one">${esc(cur.title)}</b></div><button class="btn hue sm" data-act="open" data-sid="${esc(cur.id)}">${st.done ? 'Continuar' : 'Empezar'}</button></div>`
      : rl >= 0 ? `<div class="cnext h${c.color}"><span class="tile">${ic('flag', 20)}</span><div><small>${levelDone(c, rl) ? 'Nivel completo' : 'Versión de prueba'}</small><b>${soonTitle(c, rl)}</b></div>${st.done ? `<button class="btn hue sm" data-act="practice">Practicar</button>` : `<button class="btn hue sm" data-act="new">Ver los cursos</button>`}</div>` : '';
    const old = c.cat ? '' : `<div class="warn">Este curso es de la versión de prueba: guarda lo que hiciste, pero ya no suma lecciones nuevas. <button class="link" data-act="new">Ver los cursos del catálogo</button></div>`;
    const cl = curLevel(c); const hs = stonesOf(c, cl); const nextLv = c.levels[cl + 1];
    const hcard = `<div class="card hlv">${H.img(H.pose(courseDone(c) ? 'cumbre' : 'hola', { stones: hs }), 78, courseDone(c) ? H.LABEL.cumbre : `Hito con ${plural(hs, 'piedra', 'piedras')} arriba de la cabeza`)}<div><small class="kick2">Hito crece con vos</small><b>${courseDone(c) ? 'En la cumbre' : 'Nivel ' + esc(c.levels[cl].name)}</b><span class="mute">${courseDone(c) ? 'Terminaste el camino: Hito plantó la bandera.' : nextLv ? 'Al completarlo suma otra piedra.' : 'Al completarlo llega a la cumbre.'}</span></div></div>`;
    const rail = `${cur ? `<div class="card h${c.color}"><h3>Siguiente lección</h3><p><b>${esc(cur.title)}</b></p><p class="mute" style="font-size:14px">${esc(cur.desc)}</p><button class="btn hue" data-act="open" data-sid="${esc(cur.id)}">${ic('play', 18)}${st.done ? 'Continuar' : 'Empezar'}</button></div>` : ''}
${hcard}${examCard(c, st)}<div class="card"><div class="kv"><div><b>${st.done}</b><span>lecciones completadas</span></div><div><b>${st.acc == null ? '-' : Math.round(st.acc * 100) + '%'}</b><span>de aciertos</span></div><div><b>${rv}</b><span>para repasar hoy</span></div></div>${rv ? `<button class="btn line sm" data-act="rvgo" data-cid="${esc(c.id)}">${ic('review', 18)}Repasar este curso</button>` : ''}</div>`;
    return `<section class="ctop h${c.color}"><div class="ccov${cp ? ' ph' : ''}">${cp ? pic(cp, '(max-width:1280px) 100vw, 980px', 'ph', true) : trail(pct(c) / 100, 150)}</div><span class="tile xl">${ic(nicheIcon(c), 34)}</span><div class="chead"><div><h1>${esc(c.topic)}</h1><p>${esc(c.nicheName)}, nivel ${esc(lvName(c))}</p></div><button class="btn line sm" data-act="csettings">${ic('sliders', 18)}Ajustes</button></div></section>
<section class="cbar h${c.color}"><div class="pw"><div class="pbar"><i style="width:${pct(c)}%"></i></div><span>${st.done} de ${st.total} lecciones${st.acc != null ? ', ' + Math.round(st.acc * 100) + '% de aciertos' : ''}${c.exam && st.days >= 0 ? ', examen en ' + plural(st.days, 'día', 'días') : ''}</span></div>
<div class="seg" role="group" aria-label="Vista"><button data-act="mode" data-v="map" aria-pressed="${S.cmode !== 'list'}">${ic('map', 16)} Mapa</button><button data-act="mode" data-v="list" aria-pressed="${S.cmode === 'list'}">${ic('list', 16)} Lista</button></div></section>
${old}${next}<div class="cgrid h${c.color}"><div>${S.cmode === 'list' ? listView(S, c, list) : mapView(S, c, list)}</div><aside class="rail">${rail}</aside></div>`;
  }

  return { shell, welcome, setup, home, course, setupCourse, setupSummary, calcLine, summaryHTML, setupOk, weekDots, quests };
})();
