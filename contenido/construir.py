#!/usr/bin/env python3
"""Arma los niveles listos del catálogo y los verifica antes de escribir los archivos de la app.

Cursos: Python desde cero, Inglés para viajar y Finanzas personales, cada uno con 4 niveles de 12 lecciones
(Principiante, Intermedio, Avanzado y Experto). Un nivel está listo cuando sus 4 unidades están escritas; los
niveles se publican en orden, y un curso sin el primero queda como "Próximamente" en el catálogo.

Qué comprueba:
- Python: cada ejemplo de código de las tarjetas corre y muestra lo que dice la lección; en cada ejercicio,
  la respuesta marcada es correcta y ninguna otra opción también lo es (se ejecutan todas las opciones,
  todas las combinaciones de piezas y todos los órdenes posibles); en los de escribir código, la solución
  pasa y lo que ya está escrito al empezar no;
- Finanzas: cada cuenta que afirma una tarjeta o un ejercicio se rehace, y en los ejercicios con números
  solo la respuesta marcada da el resultado;
- Inglés: la ortografía de las frases en inglés, y que cada ejercicio de ordenar tenga un solo comienzo
  (la única mayúscula) y un solo final (el único punto o signo de pregunta);
- cada paso pasa por cleanStep de core.js tal como lo hará en la app, sin recortes;
- el texto sigue la voz de la marca: sin signos de exclamación ni emojis, con voseo;
- cada lección tiene los ejercicios mínimos de su curso: 2 de escribir código en Python, uno de escuchar y uno
  de diálogo o de escribir en inglés, y uno de hacer la cuenta (y como mucho un verdadero o falso) en finanzas,
  tanto entre los 8 ejercicios como entre los 8 alternativos.

Escribe cursos/catalogo.json, el archivo de cada nivel listo y una copia para revisar de cada curso en contenido/.
Uso: python3 contenido/construir.py [--ortografia] [--borrador]
  --ortografia también lista las palabras en castellano que el diccionario no conoce, para revisarlas a mano.
  --borrador revisa también los cursos a medio escribir, con las unidades que ya existen, y no escribe ningún archivo.
  --solo=py2 o --solo=py2_u1 revisa solo ese nivel o esa unidad, como borrador; los ejercicios repetidos entre niveles
  se ven recién en la revisión completa.
"""
import importlib, itertools, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from autor import run, run_ns  # noqa: E402
import tempfile  # noqa: E402

errors, manual, styled = [], [], []
SOLO = next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--solo=')), None)
DRAFT = '--borrador' in sys.argv or bool(SOLO)
BLANK = re.compile(r'_{3,}')
PERM_LIMIT = 20000

LEVELS = ['Principiante', 'Intermedio', 'Avanzado', 'Experto']
COURSES = [
    {'id': 'python', 'pre': 'py', 'rev': 'python', 'title': 'Python desde cero', 'code': True, 'en': False},
    {'id': 'ingles-viajar', 'pre': 'en', 'rev': 'ingles', 'title': 'Inglés para viajar', 'code': False, 'en': True},
    {'id': 'finanzas', 'pre': 'fi', 'rev': 'finanzas', 'title': 'Finanzas personales', 'code': False, 'en': False},
]
# one entry per level: py1 to py4 and so on, each with its 4 units
LEVEL_LIST = []
for _c in COURSES:
    for _i, _name in enumerate(LEVELS):
        _p = f'{_c["pre"]}{_i + 1}'; _slug = _name.lower()
        LEVEL_LIST.append({**_c, 'li': _i, 'level': _name, 'prefix': _p, 'mods': [f'{_p}_u{k}' for k in range(1, 5)],
                           'file': f'cursos/{_c["id"]}/{_slug}.json', 'review': f'revision-{_c["rev"]}-{_slug}.md'})
# the fewest of each kind in a lesson, among its 8 exercises and among its 8 alternatives
MINIMUM = {
    'python': lambda n: ['faltan ejercicios de escribir código (mínimo 2)'] if n['code'] < 2 else [],
    'ingles-viajar': lambda n: (['falta un ejercicio de escuchar'] if n['listen'] < 1 else []) + (['falta un diálogo o un ejercicio de escribir'] if n['dialog'] + n['type'] < 1 else []),
    'finanzas': lambda n: (['falta un ejercicio de hacer la cuenta'] if n['number'] < 1 else []) + (['hay más de un verdadero o falso'] if n['tf'] > 1 else []),
}


def bad(where, msg):
    errors.append(f'{where}: {msg}')


def norm(s):
    return s.rstrip('\n')


def lines(s):
    s = norm(s)
    return s.split('\n') if s else []


def last(s):
    ls = lines(s)
    return ls[-1] if ls else ''


def show(out, err):
    return f'error {err}' if err else repr(norm(out))


# ---------- choice: what each option claims, and whether it holds ----------
def claim_of(opt, mode):
    t = opt.replace('`', '').strip()
    if mode == 'nlines':
        return int(t)
    if 'error' in t.lower():
        return None
    if t in ('Nada', 'No muestra nada'):
        return ''
    if mode == 'lines':
        return '\n'.join(x.strip() for x in t.split(', '))
    return t


def holds(claim, out, err, mode='full'):
    if claim is None:
        return err is not None and err != 'BucleInfinito'
    if claim == 'INF':
        return err == 'BucleInfinito'
    if err:
        return False
    if mode == 'nlines':
        return len(lines(out)) == claim
    if mode == 'last':
        return last(out) == claim
    return norm(out) == claim


def safe_eval(expr, ns=None):
    try:
        return True, eval(expr, dict(ns or {}))
    except Exception as e:  # noqa: BLE001
        return False, type(e).__name__


def check_choice(w, st, chk):
    opts, ans = st['options'], st['answer']
    ok = None
    if 'claims' in chk or 'mode' in chk:
        out, err = run(st.get('code', ''), chk.get('inputs'))
        if 'claims' in chk:
            if len(chk['claims']) != len(opts):
                bad(w, 'claims y opciones no tienen el mismo largo'); return
            ok = [holds(c, out, err) for c in chk['claims']]
        else:
            ok = [holds(claim_of(o, chk['mode']), out, err, chk['mode']) for o in opts]
        if not any(ok):
            bad(w, f'ninguna opción coincide con lo que pasa: {show(out, err)}')
    elif 'opt' in chk:
        m, tg = chk['opt'], chk.get('target')
        ok = []
        for o in opts:
            src = o.replace('`', '')
            if m == 'runs':
                ok.append(run(src)[1] is None)
            elif m == 'run':
                out, err = run(src); ok.append(err is None and norm(out) == tg)
            elif m == 'eval':
                good, v = safe_eval(src); ok.append(good and str(v) == tg)
            elif m == 'type':
                good, v = safe_eval(src); ok.append(good and type(v).__name__ == tg)
            elif m == 'assign':
                ok.append(run(src + ' = 1')[1] is None)
            elif m == 'assign_bad':
                ok.append(run(src + ' = 1')[1] is not None)
            elif m == 'raises':
                ok.append(run(src)[1] is not None)
            elif m == 'ns':
                out, err, ns = run_ns(src); ok.append(err is None and type(ns.get(chk['var'])).__name__ == tg)
            else:
                bad(w, f'modo desconocido {m}'); return
    if ok is not None:
        good = [i for i, v in enumerate(ok) if v]
        if good != [ans]:
            bad(w, f'opciones que se cumplen: {[opts[i] for i in good]}; la marcada es {opts[ans]}')
        return True
    return False


def check_tf(w, st, chk):
    did = False
    if any(k in chk for k in ('claim', 'claim_last', 'err')):
        out, err = run(st.get('code', ''), chk.get('inputs'))
        if 'err' in chk and err != chk['err']:
            bad(w, f'se esperaba el error {chk["err"]} y pasó {show(out, err)}')
        if 'claim' in chk and (err is None and norm(out) == chk['claim']) != st['answer']:
            bad(w, f'la afirmación no coincide con la respuesta: {show(out, err)}')
        if 'claim_last' in chk and (err is None and last(out) == chk['claim_last']) != st['answer']:
            bad(w, f'la afirmación no coincide con la respuesta: {show(out, err)}')
        did = True
    return did


def fill_in(tpl, toks):
    parts = BLANK.split(tpl)
    return ''.join(p + (toks[i] if i < len(toks) else '') for i, p in enumerate(parts))


def passes(src, chk, limit=PERM_LIMIT):
    if chk.get('tests'):
        for inp, exp in chk['tests']:
            out, err = run(src, inp, limit)
            if err or last(out) != exp:
                return False
        return True
    if chk.get('pre_tests'):
        for pre, exp in chk['pre_tests']:
            out, err = run(pre + '\n' + src, None, limit)
            if err or norm(out) != exp:
                return False
        return True
    out, err = run(src, chk.get('inputs'), limit)
    if err:
        return False
    if 'out' in chk and norm(out) != chk['out']:
        return False
    if 'last' in chk and last(out) != chk['last']:
        return False
    return True


def check_fill(w, st, chk):
    if 'code' not in st:
        return False
    tpl = chk.get('vcode') or st['code']
    blanks = st['blanks']
    extra = [x for x in dict.fromkeys(st['extra']) if x not in blanks]
    toks = blanks + extra
    n = len(blanks)
    if len(BLANK.findall(tpl)) != n:
        bad(w, 'la cantidad de huecos de vcode no coincide'); return True
    if not any(k in chk for k in ('out', 'last', 'tests')):
        bad(w, 'falta qué tiene que mostrar el programa completo'); return True
    if not passes(fill_in(tpl, blanks), chk, 200000):
        out, err = run(fill_in(tpl, blanks), chk.get('inputs'))
        bad(w, f'con las piezas correctas no da lo esperado: {show(out, err)}'); return True
    if chk.get('vcode'):
        out, err = run(fill_in(st['code'], blanks), chk.get('inputs') or (chk['tests'][0][0] if chk.get('tests') else None))
        if err:
            bad(w, f'el código que se muestra da error con las piezas correctas: {err}')
    seen = set()
    for idx in itertools.permutations(range(len(toks)), n):
        alt = tuple(toks[i] for i in idx)
        if alt == tuple(blanks) or alt in seen:
            continue
        seen.add(alt)
        if passes(fill_in(tpl, alt), chk):
            bad(w, f'otra combinación también funciona: {alt}')
    return True


def check_order(w, st, chk):
    if not st.get('code'):
        return False
    items = st['items']
    if not passes('\n'.join(items), chk, 200000):
        out, err = run('\n'.join(items), chk.get('inputs'))
        bad(w, f'en el orden correcto no da lo esperado: {show(out, err)}'); return True
    seen = set()
    for perm in itertools.permutations(items):
        if perm == tuple(items) or perm in seen:
            continue
        seen.add(perm)
        if passes('\n'.join(perm), chk):
            bad(w, f'otro orden también funciona: {perm}')
    return True


DIAS = {'dias': ['lun', 'mar', 'mié', 'jue']}


def match_value(mode, s):
    if mode == 'eval':
        good, v = safe_eval(s); return str(v) if good else 'Error'
    if mode == 'type':
        good, v = safe_eval(s); return type(v).__name__ if good else 'Error'
    if mode == 'shows':
        out, err = run(s); return 'Da un error' if err else 'Muestra ' + norm(out)
    if mode == 'shows_value':
        good, v = safe_eval(s)
        return 'Error' if not good else ('"' + v + '"' if isinstance(v, str) else str(v))
    if mode == 'range':
        good, v = safe_eval(s); return ', '.join(map(str, v)) if good else 'Error'
    if mode == 'dias':
        good, v = safe_eval(s, DIAS); return str(v) if good else 'Error'
    raise ValueError(mode)


def check_match(w, st, chk):
    mode = chk.get('pairs_ok')
    if not mode:
        return False
    pairs = st['pairs']
    if mode == 'same_x':
        xv = lambda c: run('x = 7\n' + c + '\nprint(x)')  # noqa: E731
        for i, (l, _) in enumerate(pairs):
            for j, (_, r) in enumerate(pairs):
                if (xv(l) == xv(r)) != (i == j):
                    bad(w, f'{l} y {r} {"no " if i == j else ""}hacen lo mismo')
        return True
    for l, r in pairs:
        v = match_value(mode, l)
        if v != r:
            bad(w, f'{l} da {v!r}, no {r!r}')
    return True


# ---------- numbers: the sums of the finance course, written the Argentine way ($45.000, 12,5 %) ----------
NUM = re.compile(r'-?\d{1,3}(?:\.\d{3})+(?:,\d+)?|-?\d+(?:,\d+)?')


def num(s):
    m = NUM.search(str(s))
    return float(m.group(0).replace('.', '').replace(',', '.')) if m else None


def same_num(a, b):
    return a is not None and b is not None and abs(a - b) < 0.005


def check_calc(w, st, chk):
    if 'calc' not in chk:
        return False
    c, t = chk['calc'], st['type']
    val = lambda e: (safe_eval(e) if isinstance(e, str) else (True, e))  # noqa: E731
    if t in ('choice', 'fill'):
        good, target = val(c)
        if not good:
            bad(w, f'la cuenta {c} da error'); return True
        if t == 'choice':
            hits = [i for i, o in enumerate(st['options']) if same_num(num(o), target)]
            if hits != [st['answer']]:
                bad(w, f'la cuenta da {target:g}; opciones con ese número: {[st["options"][i] for i in hits]}; la marcada es {st["options"][st["answer"]]}')
        else:
            if len(st['blanks']) != 1:
                bad(w, 'calc en un completar con más de un hueco'); return True
            if not same_num(num(st['blanks'][0]), target):
                bad(w, f'la cuenta da {target:g} y la pieza correcta es {st["blanks"][0]}')
            for x in st['extra']:
                if same_num(num(x), target): bad(w, f'la pieza de más {x} también da {target:g}')
    elif t == 'tf':
        expr, claimed = c
        good, v = val(expr)
        if not good:
            bad(w, f'la cuenta {expr} da error'); return True
        if same_num(v, claimed) != st['answer']:
            bad(w, f'la cuenta da {v:g}, la consigna dice {claimed:g} y la respuesta marcada es {st["answer"]}')
    elif t == 'match':
        if len(c) != len(st['pairs']):
            bad(w, 'calc y pares no tienen el mismo largo'); return True
        vals = []
        for e, (l, r) in zip(c, st['pairs']):
            good, v = val(e)
            if not good or not same_num(v, num(r)):
                bad(w, f'{l}: la cuenta da {v}, el par dice {r}')
            vals.append(num(r))
        if len({round(x, 2) for x in vals if x is not None}) != len(vals):
            bad(w, 'dos pares dan el mismo número: se podrían cruzar')
    elif t == 'number':
        good, target = val(c)
        if not good:
            bad(w, f'la cuenta {c} da error'); return True
        if abs(target - st['answer']) > (st.get('tol') if st.get('tol') is not None else max(0.005, abs(st['answer']) * 0.001)):
            bad(w, f'la cuenta da {target:g} y la respuesta es {st["answer"]:g}')
    else:
        bad(w, f'calc no se usa en {t}')
    return True


# ---------- the new kinds: write code, listen, a dialog, write the answer, a number, sort into groups ----------
def tidy(s):
    """what the app compares: each line without spaces at the end, and no empty lines at the end"""
    return '\n'.join(ln.rstrip() for ln in str(s).replace('\r', '').split('\n')).rstrip('\n')


def no_comments(src):
    return '\n'.join(re.sub(r'(^|\s)#.*$', '', ln) for ln in src.split('\n'))


def code_verdict(st, src):
    """the same as PY.verdict in the app: (ok, why)"""
    if not src.strip():
        return False, 'vacío'
    d = {}
    out, err, _ = run_ns(src, st.get('stdin'), 200000, st.get('files'), st.get('tests'), d)
    if err:
        return False, f'{err} ({d.get("phase")}): {d.get("msg", "")}'
    if st.get('expect') is not None and tidy(out) != tidy(st['expect']):
        return False, f'muestra {tidy(out)!r} y se esperaba {tidy(st["expect"])!r}'
    for m in st.get('must', []):
        if not re.search(m['re'], no_comments(src)):
            return False, f'no cumple {m["re"]!r}'
    return True, ''


def check_code(w, st, chk):
    if st.get('expect') is None and not st.get('tests'):
        bad(w, 'un ejercicio de código necesita expect o tests'); return True
    ok, why = code_verdict(st, st['solution'])
    if not ok:
        bad(w, f'la solución no pasa: {why}')
    ok, _ = code_verdict(st, st['code'])
    if ok:
        bad(w, 'lo que ya está escrito al empezar ya pasa el ejercicio')
    for m in st.get('must', []):
        try:
            re.compile(m['re'])
        except re.error as e:
            bad(w, f'must {m["re"]!r} no es una expresión válida: {e}')
        check_voice(w, 'must', m['msg'])
    for k in chk.get('wrong', []):
        if code_verdict(st, k)[0]: bad(w, f'una solución equivocada también pasa: {k!r}')
    for k in chk.get('right', []):
        ok, why = code_verdict(st, k)
        if not ok: bad(w, f'otra solución correcta no pasa: {why}')
    return True


def check_dialog(w, st, chk):
    gaps = [i for i, l in enumerate(st['chat']) if BLANK.search(l[1])]
    if len(gaps) != 1:
        bad(w, 'el diálogo tiene que tener una sola línea que falta')
    if not 2 <= len(st['chat']) <= 6:
        bad(w, 'el diálogo tiene que tener de 2 a 6 líneas')
    if not 3 <= len(st['options']) <= 4:
        bad(w, 'tiene que tener 3 o 4 opciones')
    for who, line in st['chat']:
        check_voice(w, 'quién habla', who)
        check_voice(w, 'línea', line, True, True)
    return False


def check_type(w, st, chk):
    if st.get('exact') and st.get('code'):
        out, err = run(st['code'], chk.get('inputs'))
        if err:
            bad(w, f'el código da error: {err}'); return True
        if '\n' in tidy(out):
            bad(w, 'lo que muestra el programa tiene más de una línea: para escribirlo hace falta una sola')
        if tidy(out) != st['accept'][0]:
            bad(w, f'el programa muestra {tidy(out)!r} y la respuesta es {st["accept"][0]!r}')
        return True
    return False


def check_classify(w, st, chk):
    used = {x[1] for x in st['items']}
    if used != set(range(len(st['cats']))):
        bad(w, 'cada grupo tiene que tener al menos una cosa')
    if not 3 <= len(st['items']) <= 6:
        bad(w, 'tiene que tener de 3 a 6 cosas para clasificar')
    for c in st['cats']:
        check_voice(w, 'grupo', c)
    for x in st['items']:
        check_voice(w, 'cosa', x[0], True, True)
    return False


# ---------- English: spelling, and orders with one start and one end ----------
try:
    from spellchecker import SpellChecker
    EN_DICT = SpellChecker(language='en')
except Exception:  # noqa: BLE001
    EN_DICT = None
try:  # castellano de la Argentina (apt install hunspell-es; pip install spylls)
    from spylls.hunspell import Dictionary
    ES_DICT = Dictionary.from_files('/usr/share/hunspell/es_AR')
except Exception:  # noqa: BLE001
    ES_DICT = None
VOS = {'á': 'ar', 'é': 'er', 'í': 'ir'}
ES_OK = {'ticket', 'wifi', 'subte'}  # usual in Argentina, though not in the dictionary


def es_known(w):
    """a Spanish word, voseo included: hablás and completá by their infinitive (hablar, completar), fijate by fijar"""
    if ES_DICT is None:
        return True
    low = w.lower()
    if low in ES_OK or ES_DICT.lookup(w) or ES_DICT.lookup(low):
        return True
    m = re.fullmatch(r'(.+)([áéí])s?', low)
    if m and ES_DICT.lookup(m.group(1) + VOS[m.group(2)]):
        return True
    m = re.fullmatch(r'(.+?)([aei])(te|me|lo|la|le|nos|les|los|las)', low)
    return bool(m and ES_DICT.lookup(m.group(1) + m.group(2) + 'r'))

EN_OK = {'ana', 'juan', 'argentina', 'argentinian', 'buenos', 'aires', 'rosario', 'mendoza', 'wi', 'fi', 'ok', 'usb',
         'uk', 'usa', 'us', 'am', 'pm', 'smith', 'brown', 'tom', 'emma', 'ben', 'atm', 'boston', 'chicago',
         'miami', 'london', 'york', 'sydney', 'toronto', 'dublin',
         # spelled the British way (the dictionary only knows the American one)
         'colour', 'colours', 'favourite', 'centre', 'organise', 'programme', 'cheque', 'neighbour', 'realise', 'metre', 'metres', 'cv',
         'ef', 'efset'}  # EF SET, the free English test named in the last lesson
ITAL = re.compile(r'(?<![*\w])\*([^*\n]+)\*(?!\w)')
WORD = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+(?:'[A-Za-z]+)?")
I_WORDS = {'I', "I'm", "I'd", "I'll", "I've"}


def en_unknown(text, strict):
    """words that are neither English (strict: only English) nor, when not strict, Spanish"""
    if EN_DICT is None:
        return []
    out = []
    for raw in re.split(r'[-/]', text):
        for wd in WORD.findall(raw):
            low = wd.lower()
            if len(low) < 2 or low in EN_OK or not re.fullmatch(r"[a-z']+", low):
                continue
            if EN_DICT.known([low]) or EN_DICT.known([low.split("'")[0]]):
                continue
            if not strict and es_known(wd):
                continue
            out.append(wd)
    return out


def check_english(w, st, chk):
    """the course in English: every English word known, and an order with a single start and a single end"""
    texts = []
    for f in ('title', 'text', 'q', 'why', 'hint'):
        if isinstance(st.get(f), str):
            texts += [(m, True) for m in ITAL.findall(st[f])]
    texts += [(o, st['type'] == 'dialog') for o in st.get('options', [])]
    texts += [(x, False) for x in st.get('items', []) if isinstance(x, str)]
    texts += [(x[0], False) for x in st.get('items', []) if isinstance(x, list)]
    if st.get('say'):
        texts.append((st['say'], True))
    texts += [(BLANK.sub(' ', l[1]), True) for l in st.get('chat', [])]
    if st['type'] == 'type' and not st.get('exact'):
        texts += [(a, True) for a in st['accept']]
    texts += [(x, False) for p in st.get('pairs', []) for x in p]
    if st['type'] == 'fill':
        texts += [(st.get('text', ''), False)] + [(x, False) for x in st['blanks'] + st['extra']]
    for s, strict in texts:
        u = en_unknown(s, strict)
        if u: bad(w, f'palabras que el diccionario no conoce: {u} en {s!r}')
    for f in ('title', 'text', 'q', 'why', 'hint'):
        if isinstance(st.get(f), str) and not (f == 'text' and st['type'] == 'fill'):
            loose = [wd for wd in WORD.findall(ITAL.sub(' ', re.sub(r'`[^`\n]*`', ' ', st[f])))
                     if len(wd) > 1 and wd.lower() not in EN_OK and EN_DICT and EN_DICT.known([wd.lower()]) and not es_known(wd)]
            if loose: bad(w, f'{f}: palabras en inglés sin cursiva: {loose}')
    if st['type'] == 'order' and not chk.get('order_ok'):
        it = st['items']
        caps = [i for i, x in enumerate(it) if x[:1].isupper() and x.split()[0] not in I_WORDS]
        ends = [i for i, x in enumerate(it) if x.rstrip()[-1:] in '.?']
        if it[0].split()[0] in I_WORDS:
            if caps: bad(w, f'empieza con I y hay otro renglón con mayúscula: {[it[i] for i in caps]}')
        elif caps != [0]:
            bad(w, f'tiene que haber una sola mayúscula, en el primer renglón: {[it[i] for i in caps]}')
        if ends != [len(it) - 1]:
            bad(w, f'tiene que haber un solo final con punto o signo de pregunta, en el último renglón: {[it[i] for i in ends]}')


SPANISH_SEEN = {}


def spanish_words(st, en):
    """Spanish prose, for the optional spelling list"""
    for f in ('title', 'text', 'q', 'why', 'hint'):
        s = st.get(f)
        if not isinstance(s, str):
            continue
        s = re.sub(r'`[^`\n]*`', ' ', s)
        if en:
            s = ITAL.sub(' ', s)
        for wd in WORD.findall(s):
            low = wd.lower()
            if len(low) > 2:
                SPANISH_SEEN[low] = SPANISH_SEEN.get(low, 0) + 1


# ---------- the voice of the brand ----------
TUTEO = re.compile(r'\b(puedes|tienes|quieres|sabes|eres|necesitas|debes|haces|escribes|fíjate|recuerda|piensa|tú|ti|contigo)\b', re.I)
TUTEO_OK = set()
EMOJI = re.compile('[\U0001F000-\U0001FAFF☀-➿⬀-⯿️]')
LIMITS = {'q': 320, 'why': 500, 'hint': 240, 'topic': 60, 'title': 90, 'text': 900}


def prose(s):
    return re.sub(r'`[^`\n]*`', 'X', s)


def check_voice(w, field, s, en=False, loose=False):
    """en: the English in italics is left out of the question marks and of the voseo check.
    loose: an option, a pair, a line or a piece, which in the English course can be an English question"""
    if not isinstance(s, str):
        return
    if s.count('`') % 2:
        bad(w, f'{field}: comillas de código sin cerrar')
    p = prose(s)
    if '¡' in p or re.search(r'!(?!=)', p):
        bad(w, f'{field}: signo de exclamación')
    if EMOJI.search(s):
        bad(w, f'{field}: emoji')
    sp = ITAL.sub('X', p) if en else p
    if en and s.count('*') % 2:
        bad(w, f'{field}: asterisco sin pareja')
    if (sp.count('¿') != sp.count('?')) and not (en and loose and '¿' not in sp):
        bad(w, f'{field}: signos de pregunta sin pareja')
    if any('  ' in ln.strip() for ln in p.split('\n')):
        bad(w, f'{field}: doble espacio')
    for m in TUTEO.finditer(sp):
        word = m.group(1).lower()
        if word in TUTEO_OK:
            continue
        bad(w, f'{field}: "{m.group(1)}" suena a tuteo')


def check_lengths(w, st, en=False):
    for k, n in LIMITS.items():
        if isinstance(st.get(k), str) and len(st[k]) > n:
            bad(w, f'{k} tiene {len(st[k])} caracteres, el máximo es {n}')
    for o in st.get('options', []):
        if len(o) > 200: bad(w, 'una opción pasa los 200 caracteres')
    for b in st.get('blanks', []) + st.get('extra', []):
        if len(b) > 60: bad(w, 'una pieza pasa los 60 caracteres')
    for it in st.get('items', []):
        if len(it) > 200: bad(w, 'un renglón pasa los 200 caracteres')
    for p in st.get('pairs', []):
        if len(p[0]) > 80 or len(p[1]) > 80: bad(w, 'un par pasa los 80 caracteres')
        if '`' in p[0] + p[1] or (en and '*' in p[0] + p[1]): bad(w, 'los pares se muestran sin formato: no usar comillas de código ni asteriscos')
    for it in st.get('items', []) if not st.get('code') else []:
        if '`' in it or (en and '*' in it): bad(w, 'los renglones de texto se muestran sin formato al final: no usar comillas de código ni asteriscos')
    if en and st['type'] == 'fill' and '*' in st.get('text', '') + ''.join(st['blanks'] + st['extra']):
        bad(w, 'el texto de un completar se muestra en partes: no usar asteriscos')
    if len(st.get('code', '') if isinstance(st.get('code'), str) else '') > 1400:
        bad(w, 'el código pasa los 1400 caracteres')
    if len(st.get('solution', '')) > 1400: bad(w, 'la solución pasa los 1400 caracteres')
    if len(st.get('tests', '')) > 4000 or len(st.get('expect') or '') > 4000: bad(w, 'las pruebas o lo esperado pasan los 4000 caracteres')
    if len(st.get('say', '')) > 200: bad(w, 'lo que se escucha pasa los 200 caracteres')
    for l in st.get('chat', []):
        if len(l[0]) > 30 or len(l[1]) > 200: bad(w, 'una línea del diálogo es demasiado larga')
    for a in st.get('accept', []):
        if len(a) > 200: bad(w, 'una respuesta aceptada pasa los 200 caracteres')
    for c in st.get('cats', []):
        if len(c) > 30: bad(w, 'un grupo pasa los 30 caracteres')
    for x in st.get('items', []):
        if isinstance(x, list) and len(x[0]) > 80: bad(w, 'una cosa para clasificar pasa los 80 caracteres')
    for m in st.get('must', []):
        if len(m['re']) > 120 or len(m['msg']) > 160: bad(w, 'un must es demasiado largo')
    for k, v in (st.get('files') or {}).items():
        if not re.fullmatch(r'[\w-]{1,30}\.(txt|csv)', k) or len(v) > 3000: bad(w, f'el archivo {k} no sirve: nombre simple .txt o .csv y hasta 3000 caracteres')
    if len(st.get('files') or {}) > 3: bad(w, 'como mucho 3 archivos')


KEYS = {'learn': {'type', 'title', 'text', 'code'}, 'choice': {'type', 'q', 'code', 'options', 'answer', 'why', 'hint', 'topic'},
        'tf': {'type', 'q', 'code', 'answer', 'why', 'hint', 'topic'}, 'fill': {'type', 'q', 'code', 'text', 'blanks', 'extra', 'why', 'hint', 'topic'},
        'order': {'type', 'q', 'items', 'code', 'why', 'hint', 'topic'}, 'match': {'type', 'q', 'pairs', 'why', 'hint', 'topic'},
        'code': {'type', 'q', 'code', 'solution', 'expect', 'tests', 'stdin', 'files', 'must', 'why', 'hint', 'topic'},
        'listen': {'type', 'q', 'say', 'options', 'answer', 'why', 'hint', 'topic'}, 'dialog': {'type', 'q', 'chat', 'options', 'answer', 'why', 'hint', 'topic'},
        'type': {'type', 'q', 'code', 'text', 'say', 'accept', 'exact', 'why', 'hint', 'topic'},
        'number': {'type', 'q', 'code', 'text', 'answer', 'tol', 'unit', 'why', 'hint', 'topic'}, 'classify': {'type', 'q', 'cats', 'items', 'why', 'hint', 'topic'}}


def check_step(w, st, course):
    en = course['en']
    chk = st.get('_chk', {})
    extra_keys = set(st) - KEYS[st['type']] - {'_chk'}
    if extra_keys:
        bad(w, f'claves que no van: {extra_keys}')
    check_lengths(w, st, en)
    for f in ('title', 'text', 'q', 'why', 'hint'):
        if not (f == 'text' and st['type'] == 'fill'):
            check_voice(w, f, st.get(f), en)
    for o in st.get('options', []):
        check_voice(w, 'opción', o, en, True)
    for p in st.get('pairs', []):
        check_voice(w, 'par', p[0], en, True); check_voice(w, 'par', p[1], en, True)
    for it in st.get('items', []) if not st.get('code') and st['type'] == 'order' else []:
        check_voice(w, 'renglón', it, en, True)
    for a in st.get('accept', []) if not st.get('exact') else []:
        check_voice(w, 'respuesta', a, en, True)
    if st['type'] in ('type', 'number') and st.get('text'):
        check_voice(w, 'texto', st['text'], en, True)
    if st['type'] == 'fill' and 'text' in st:
        check_voice(w, 'texto', st['text'], en, True)
    if en:
        check_english(w, st, chk)
    spanish_words(st, en)
    if st['type'] == 'learn':
        if chk.get('run'):
            out, err = run(st['code'], chk.get('inputs'))
            if chk.get('inf'):
                if err != 'BucleInfinito': bad(w, f'el ejemplo tendría que ser un bucle infinito: {show(out, err)}')
            elif err:
                bad(w, f'el ejemplo da error: {err}')
            elif chk.get('out') is not None and norm(out) != chk['out']:
                bad(w, f'el ejemplo muestra {norm(out)!r}, no {chk["out"]!r}')
        for expr, exp in chk.get('facts', []):
            good, v = safe_eval(expr)
            if not good or str(v) != exp:
                bad(w, f'{expr} da {v!r}, la tarjeta dice {exp!r}')
            elif course['id'] == 'finanzas' and not any(same_num(num(x), v) for x in NUM.findall(st['text'])):
                bad(w, f'{expr} da {v!r} y ese número no aparece en la tarjeta')
        return
    for f in ('why', 'hint', 'topic'):
        if not st.get(f):
            bad(w, f'falta {f}')
    q = st['q']
    if not q.endswith(('.', '?')):
        bad(w, 'la consigna no termina en punto ni en signo de pregunta')
    if not st['why'].endswith('.'):
        bad(w, 'la explicación no termina en punto')
    if not st['hint'].endswith(('.', '?')):
        bad(w, 'la pista no termina en punto ni en signo de pregunta')
    t = st['type']
    did = False
    if t == 'choice':
        if not 3 <= len(st['options']) <= 4: bad(w, 'tiene que tener 3 o 4 opciones')
        did = check_choice(w, st, chk)
    elif t == 'tf':
        did = check_tf(w, st, chk)
    elif t == 'fill':
        did = check_fill(w, st, chk)
    elif t == 'order':
        did = check_order(w, st, chk)
    elif t == 'match':
        did = check_match(w, st, chk)
    elif t == 'code':
        did = check_code(w, st, chk)
    elif t in ('listen', 'dialog'):
        if not 3 <= len(st['options']) <= 4: bad(w, 'tiene que tener 3 o 4 opciones')
        if t == 'dialog': check_dialog(w, st, chk)
    elif t == 'type':
        did = check_type(w, st, chk)
    elif t == 'number':
        if st.get('unit') not in (None, '$', 'US$', '%'): bad(w, f'unidad desconocida: {st["unit"]}')
        if course['id'] == 'finanzas' and 'calc' not in chk: bad(w, 'un ejercicio de hacer la cuenta necesita calc')
    elif t == 'classify':
        check_classify(w, st, chk)
    did = check_calc(w, st, chk) or did
    if chk.get('verify'):
        try:
            if chk['verify']() is not True: bad(w, 'la verificación propia no se cumple')
        except Exception as e:  # noqa: BLE001
            bad(w, f'la verificación propia falló: {e!r}')
        did = True
    for expr, exp in chk.get('facts', []):
        good, v = safe_eval(expr)
        if not good or str(v) != exp: bad(w, f'{expr} da {v!r}, no {exp!r}')
        did = True
    if not did:
        manual.append(f'{w} ({t}): {q}')
    if 'code' in st and t in ('choice', 'tf', 'type', 'number') and isinstance(st.get('code'), str) and not did:
        bad(w, 'tiene código y nada lo ejecuta')


def public(st):
    return {k: v for k, v in st.items() if k != '_chk'}


# ---------- read the lessons of each level that is written ----------
PATTERN = ['learn', 'ex', 'ex'] * 4
built = []
KEYS_SEEN = {}  # what tells two exercises apart in the review, per course, across its levels


def ex_key(st):
    """the same as SD.exKey in core.js"""
    k = st.get('text') or (st['code'] if isinstance(st.get('code'), str) else '') or st.get('say') or ''
    if not k and st['type'] == 'dialog': k = '/'.join(l[1] for l in st['chat'])
    if not k and st['type'] == 'classify': k = '/'.join(x[0] for x in st['items'])
    return st['type'] + '|' + st['q'] + '|' + k


def kinds(exs):
    n = {t: 0 for t in KEYS}
    for st in exs: n[st['type']] += 1
    return n


stop = set()  # a course whose level is missing: the levels after it wait
for lv in LEVEL_LIST:
    if SOLO and not (lv['prefix'] == SOLO or SOLO.startswith(lv['prefix'] + '_')):
        continue
    mods, missing = [], []
    for m in lv['mods']:
        if SOLO and '_' in SOLO and m != SOLO:
            missing.append(m); continue
        try:
            mods.append(importlib.import_module(m))
        except ModuleNotFoundError as e:
            if e.name != m:
                raise
            missing.append(m)
    if not mods or (missing and not DRAFT) or (lv['id'] in stop and not DRAFT):
        if lv['id'] not in stop and (mods or lv['li'] == 0):
            print(f'{lv["title"]}, {lv["level"]}: falta {missing[0]}.py, queda como "Próximamente".')
        stop.add(lv['id'])
        continue
    if missing:
        print(f'{lv["title"]}, {lv["level"]}: borrador, faltan {", ".join(missing)}.')
    lessons, units = [], []
    for u in mods:
        if ITAL.search(u.UNIT) or '**' in u.UNIT or '`' in u.UNIT: bad(u.__name__, f'el nombre de la unidad se muestra sin formato: {u.UNIT!r}')
        sessions = []
        for les in u.LESSONS:
            lessons.append(les)
            sessions.append({'id': les['id'], 'title': les['title'], 'desc': les['desc'], 'points': les['points']})
        units.append({'title': u.UNIT, 'sessions': sessions})
    pre = lv['prefix']
    ids = [l['id'] for l in lessons]
    want = [f'{pre}-{i:02d}' for i in range(1, 13)]
    if (ids != want and not missing) or (missing and not set(ids) <= set(want)) or len(set(ids)) != len(ids):
        bad(lv['prefix'], f'los ids no son {pre}-01 a {pre}-12: {ids}')
    keys = KEYS_SEEN.setdefault(lv['id'], {})
    for les in lessons:
        w0 = les['id']
        if len(les['desc']) > 240: bad(w0, 'la descripción pasa los 240 caracteres')
        if len(les['title']) > 80: bad(w0, 'el título pasa los 80 caracteres')
        if not 1 <= len(les['points']) <= 4 or any(len(p) > 120 for p in les['points']): bad(w0, 'los puntos tienen que ser de 1 a 4, de hasta 120 caracteres')
        for f, v in [('título', les['title']), ('descripción', les['desc'])] + [('punto', p) for p in les['points']]:
            if ITAL.search(v) or '**' in v or '`' in v: bad(w0, f'{f}: se muestra como texto plano, sin formato: {v!r}')
        check_voice(w0, 'descripción', les['desc'], lv['en'])
        check_voice(w0, 'título', les['title'], lv['en'])
        for p in les['points']:
            check_voice(w0, 'punto', p, lv['en'])
        shape = ['learn' if s['type'] == 'learn' else 'ex' for s in les['steps']]
        if shape != PATTERN: bad(w0, f'la lección no alterna tarjeta y dos ejercicios: {shape}')
        if len(les['alt']) != 8 or any(a['type'] == 'learn' for a in les['alt']): bad(w0, 'tiene que haber 8 ejercicios alternativos')
        exs = [s for s in les['steps'] if s['type'] != 'learn']
        for what, group in (('los ejercicios', exs), ('los alternativos', les['alt'])):
            for msg in MINIMUM[lv['id']](kinds(group)):
                bad(w0, f'en {what} {msg}')
        for i, st in enumerate(les['steps']):
            check_step(f'{w0} paso {i + 1}', st, lv)
        for i, st in enumerate(les['alt']):
            check_step(f'{w0} alternativo {i + 1}', st, lv)
        for st in exs + les['alt']:
            k = ex_key(st)
            if k in keys: bad(w0, f'dos ejercicios iguales para el repaso: {st["q"]} (también en {keys[k]})')
            keys[k] = w0
    level = [{'id': l['id'], 'steps': [public(s) for s in l['steps']], 'alt': [public(s) for s in l['alt']]} for l in lessons]
    built.append({**lv, 'mods_': mods, 'lessons': lessons, 'units': units, 'level_': level, 'draft': bool(missing)})

# ---------- through core.js, the way the app will read them ----------
NODE = r"""
const fs = require('fs'), vm = require('vm');
globalThis.window = {};
vm.runInThisContext(fs.readFileSync(process.env.CORE_JS, 'utf8'));
vm.runInThisContext(fs.readFileSync(process.env.PYRUN_JS, 'utf8'));
const SD = window.SD, PY = window.PY;
const courses = JSON.parse(fs.readFileSync(0, 'utf8'));
const out = { bad: [], styled: [] };
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
/* a number the way people write it here: 45.000 or 12,5 */
const ar = n => { const [i, d] = Math.abs(n).toFixed(2).replace(/0+$/, '').replace(/\.$/, '').split('.'); return (n < 0 ? '-' : '') + i.replace(/\B(?=(\d{3})+(?!\d))/g, '.') + (d ? ',' + d : ''); };
for (const { code, level } of courses) {
const look = (w, s) => { const h = SD.inline(s); if (code && /<(em|strong)>/.test(h)) out.styled.push(w + ': ' + h); if (/[*`]/.test(h.replace(/<code>[\s\S]*?<\/code>/g, ''))) out.bad.push(w + ': quedan marcas sin convertir: ' + h); };
for (const les of level) {
  for (const [name, list] of [['paso', les.steps], ['alternativo', les.alt]]) list.forEach((st, i) => {
    const w = les.id + ' ' + name + ' ' + (i + 1);
    const c = SD.cleanStep(st, code);
    if (!c) { out.bad.push(w + ': cleanStep lo descarta'); return; }
    for (const k of ['title', 'text', 'q', 'why', 'hint', 'topic', 'options', 'answer', 'blanks', 'pairs', 'solution', 'expect', 'tests', 'stdin', 'files', 'must', 'say', 'chat', 'accept', 'cats', 'items', 'unit', 'tol'])
      if (st[k] !== undefined && st[k] !== null && !(st.type === 'order' && k === 'items') && !same(c[k], st[k])) out.bad.push(w + ': cleanStep cambia ' + k);
    if (st.type === 'fill' && st.code && !same(c.code, st.code)) out.bad.push(w + ': cleanStep cambia el código');
    if (st.type === 'fill' && !same(c.extra, st.extra.filter((x, j, a) => a.indexOf(x) === j && !st.blanks.includes(x)))) out.bad.push(w + ': cleanStep cambia las piezas de más');
    if (st.type === 'order' && (!same(c.items, st.items) || !!c.mono !== !!st.code)) out.bad.push(w + ': cleanStep cambia los renglones');
    if (st.type !== 'learn' && typeof st.code === 'string' && st.type !== 'order' && st.type !== 'fill' && (c.code || '') !== st.code) out.bad.push(w + ': cleanStep cambia el código');
    if (st.type === 'learn') { const h = SD.md(st.text) + SD.inline(st.title || ''); if (/[*`]/.test(h.replace(/<code>[\s\S]*?<\/code>/g, ''))) out.bad.push(w + ': quedan marcas sin convertir en la tarjeta'); }
    else { look(w + ' consigna', st.q); look(w + ' explicación', st.why); look(w + ' pista', st.hint); (st.options || []).forEach((o, j) => look(w + ' opción ' + (j + 1), o)); }
    /* the checks of the app, with its own regular expressions and its own way of comparing */
    if (st.type === 'code') {
      for (const m of c.must || []) {
        let re; try { re = new RegExp(m.re); } catch { out.bad.push(w + ': must no es una expresión válida en la app: ' + m.re); continue; }
        if (!re.test(PY.verdict ? st.solution.split('\n').map(l => l.replace(/(^|\s)#.*$/, '')).join('\n') : st.solution)) out.bad.push(w + ': la solución no cumple must en la app: ' + m.re);
      }
    }
    if (st.type === 'type') {
      for (const a of st.accept) if (!SD.typedOk(c, a)) out.bad.push(w + ': la app no acepta la respuesta ' + a);
      const q = SD.said(st.q + ' ' + (st.text || ''));
      if (!st.exact && st.accept.some(a => SD.said(a).length > 3 && q.includes(SD.said(a)))) out.bad.push(w + ': la consigna ya dice la respuesta');
    }
    if (st.type === 'number') {
      for (const v of [String(st.answer), ar(st.answer)]) if (!SD.numOk(c, v)) out.bad.push(w + ': la app no acepta ' + v);
      if (SD.numOk(c, String(st.answer * 1.1 + 1))) out.bad.push(w + ': la tolerancia acepta un número un 10 % más grande');
    }
  });
  for (const set of [0, 1]) {
    const steps = SD.lessonSet(les, set, code);
    if (steps.length !== 12 || steps.filter(s => s.type === 'learn').length !== 4) out.bad.push(les.id + ': el juego ' + set + ' no queda con 12 pasos');
    if (!SD.lessonOk(steps)) out.bad.push(les.id + ': el juego ' + set + ' no pasa lessonOk');
  }
}
}
console.log(JSON.stringify(out));
"""
if built:
    res = subprocess.run(['node', '-e', NODE], input=json.dumps([{'code': b['code'], 'level': b['level_']} for b in built], ensure_ascii=False),
                         capture_output=True, text=True, encoding='utf-8',
                         env={**os.environ, 'CORE_JS': os.path.join(ROOT, 'core.js'), 'PYRUN_JS': os.path.join(ROOT, 'pyrun.js')})
    if res.returncode:
        bad('node', res.stderr.strip()[:2000])
    else:
        r = json.loads(res.stdout)
        errors.extend(r['bad']); styled.extend(r['styled'])

# ---------- the catalog ----------
CATALOG = {
    'areas': [
        {'id': 'prog', 'name': 'Programación', 'icon': 'code'},
        {'id': 'idiomas', 'name': 'Idiomas', 'icon': 'lang'},
        {'id': 'negocios', 'name': 'Negocios', 'icon': 'chart'},
    ],
    'courses': [
        {'id': 'python', 'area': 'prog', 'title': 'Python desde cero', 'photo': 'python', 'py': True,
         'desc': 'Aprendé a programar en Python sin saber nada de antes: de tu primera línea de código a programas completos con funciones, archivos, clases y pruebas. Escribís y ejecutás código en la app.',
         'levels': [
             {'name': 'Principiante', 'goal': 'Escribir programas cortos que muestran datos, hacen cuentas, toman decisiones y repiten tareas.'},
             {'name': 'Intermedio', 'goal': 'Ordenar tu código con funciones y trabajar a fondo con listas, texto y diccionarios.'},
             {'name': 'Avanzado', 'goal': 'Manejar errores, usar módulos, leer y escribir archivos y crear tus propias clases.'},
             {'name': 'Experto', 'goal': 'Escribir código más claro, probarlo y armar programas completos con algoritmos clásicos.'},
         ]},
        {'id': 'ingles-viajar', 'area': 'idiomas', 'title': 'Inglés para viajar', 'photo': 'londres', 'lang': 'en',
         'desc': 'Las frases que vas a necesitar en el aeropuerto, el hotel, el restaurante y la calle, y después conversaciones de verdad: escuchás, completás diálogos y escribís en inglés.',
         'levels': [
             {'name': 'Principiante', 'goal': 'Presentarte, pedir indicaciones y resolver lo básico de un viaje.'},
             {'name': 'Intermedio', 'goal': 'Planear un viaje, moverte por la ciudad y contar lo que hiciste.'},
             {'name': 'Avanzado', 'goal': 'Comparar opciones, reclamar cuando algo sale mal y resolver temas de salud y seguridad.'},
             {'name': 'Experto', 'goal': 'Entender anuncios y conversaciones reales y arreglártelas solo en cualquier imprevisto.'},
         ]},
        {'id': 'finanzas', 'area': 'negocios', 'title': 'Finanzas personales', 'photo': 'ahorro',
         'desc': 'Armá un presupuesto, ahorrá con un objetivo y entendé cómo funcionan las tasas, la inflación, el crédito y las inversiones más comunes, con cuentas reales.',
         'levels': [
             {'name': 'Principiante', 'goal': 'Ordenar tus gastos, armar un presupuesto, ahorrar con un objetivo y entender lo básico de las deudas y la inflación.'},
             {'name': 'Intermedio', 'goal': 'Usar bien los bancos y los pagos digitales, entender tu recibo de sueldo, pedir crédito con cuidado y proteger tu plata.'},
             {'name': 'Avanzado', 'goal': 'Comparar tasas contra la inflación y conocer los instrumentos de inversión más comunes, con sus riesgos.'},
             {'name': 'Experto', 'goal': 'Planear metas grandes y el retiro, ordenar las cuentas de un emprendimiento y decidir mejor con tu plata.'},
         ]},
    ],
}
for k in CATALOG['courses']:
    mine = [b for b in built if b['id'] == k['id'] and not b['draft']]
    for b in mine:
        k['levels'][b['li']].update({'file': b['file'], 'units': b['units']})
    if not mine:
        k['soon'] = True
    check_voice('catálogo ' + k['id'], 'descripción', k['desc'])
    if len(k['desc']) > 300: bad('catálogo ' + k['id'], 'la descripción pasa los 300 caracteres')
    for l in k['levels']:
        check_voice('catálogo ' + k['id'], 'meta', l['goal'])

# ---------- report ----------
if styled:
    print('Texto con formato en ejercicios de Python (revisar que sea a propósito):')
    for s in styled: print('  ' + s)
if manual:
    print(f'\nEjercicios sin comprobación automática ({len(manual)}), revisados a mano:')
    for s in manual: print('  ' + s)
if '--ortografia' in sys.argv and ES_DICT is not None:
    unknown = sorted((w, n) for w, n in SPANISH_SEEN.items() if not es_known(w) and not EN_DICT.known([w]))
    print(f'\nPalabras en castellano que el diccionario no conoce ({len(unknown)}), para revisar a mano:')
    print('  ' + ', '.join(f'{w} ({n})' if n > 1 else w for w, n in unknown))
if (EN_DICT is None or ES_DICT is None) and any(b['en'] for b in built):
    bad('ortografía', 'faltan los diccionarios para revisar el inglés: pip install pyspellchecker spylls y apt install hunspell-es')
if errors:
    print(f'\n{len(errors)} problemas:')
    for e in errors: print('  ' + e)
    sys.exit(1)


if DRAFT:
    for b in built:
        print(f'{b["title"]}, {b["level"]}: {len(b["lessons"])} lecciones revisadas, sin problemas.')
    print('Borrador: no se escribió ningún archivo.')
    sys.exit(0)


# ---------- write ----------
def md_step(st, n):
    t = st['type']
    q = f'**{n}. {st["q"]}**'
    body = []
    if st.get('code') and isinstance(st['code'], str) and t not in ('fill', 'code'):
        body.append('```python\n' + st['code'] + '\n```')
    if t in ('choice', 'listen', 'dialog'):
        if t == 'listen': body.append(f'Se escucha: *{st["say"]}*')
        if t == 'dialog': body.append('\n'.join(f'> **{a}:** {b}' for a, b in st['chat']))
        body.append('\n'.join(f'- {"**[correcta]** " if i == st["answer"] else ""}{o}' for i, o in enumerate(st['options'])))
    elif t == 'tf':
        body.append('Respuesta: **' + ('Verdadero' if st['answer'] else 'Falso') + '**')
    elif t == 'fill':
        src = st.get('code') or st.get('text')
        fence = '```python\n' + src + '\n```' if st.get('code') else src
        body.append(fence + '\n\nPiezas correctas, en orden: ' + ', '.join(f'`{b}`' for b in st['blanks']) + '. De más: ' + ', '.join(f'`{x}`' for x in st['extra']) + '.')
    elif t == 'order':
        body.append('Orden correcto:\n\n' + ('```python\n' + '\n'.join(st['items']) + '\n```' if st.get('code') else '\n'.join(f'{i + 1}. {x}' for i, x in enumerate(st['items']))))
    elif t == 'match':
        body.append('\n'.join(f'- `{a}` con {b}' for a, b in st['pairs']))
    elif t == 'code':
        if st['code']: body.append('Ya escrito al empezar:\n\n```python\n' + st['code'] + '\n```')
        if st.get('stdin'): body.append('Datos para input(): ' + ', '.join(f'`{x}`' for x in st['stdin']))
        for k, v in (st.get('files') or {}).items(): body.append(f'Archivo `{k}`:\n\n```\n{v}\n```')
        body.append('Una solución:\n\n```python\n' + st['solution'] + '\n```')
        if st.get('expect') is not None: body.append('Tiene que mostrar:\n\n```\n' + st['expect'].rstrip('\n') + '\n```')
        if st.get('tests'): body.append('Pruebas:\n\n```python\n' + st['tests'] + '\n```')
        for m in st.get('must', []): body.append(f'Tiene que cumplir `{m["re"]}`: {m["msg"]}')
    elif t == 'type':
        if st.get('say'): body.append(f'Se escucha: *{st["say"]}*')
        if st.get('text'): body.append(st['text'])
        body.append(('Respuesta exacta: ' if st.get('exact') else 'Respuestas que valen: ') + ', '.join(f'`{a}`' for a in st['accept']))
    elif t == 'number':
        if st.get('text'): body.append(st['text'])
        body.append(f'Respuesta: **{st["answer"]:g}**' + (f' {st["unit"]}' if st.get('unit') else '') + (f' (tolerancia {st["tol"]:g})' if st.get('tol') is not None else ''))
    elif t == 'classify':
        body.append('\n'.join(f'- {x[0]}: **{st["cats"][x[1]]}**' for x in st['items']))
    body.append(f'Explicación: {st["why"]}\n\nPista: {st["hint"]}')
    return q + '\n\n' + '\n\n'.join(body)


KIND = {'choice': 'elegir', 'tf': 'verdadero o falso', 'fill': 'completar', 'order': 'ordenar', 'match': 'unir con flechas', 'code': 'escribir código',
        'listen': 'escuchar', 'dialog': 'completar el diálogo', 'type': 'escribir la respuesta', 'number': 'hacer la cuenta', 'classify': 'clasificar'}
for b in built:
    os.makedirs(os.path.dirname(os.path.join(ROOT, b['file'])), exist_ok=True)
    with open(os.path.join(ROOT, b['file']), 'w', encoding='utf-8') as f:
        f.write('[\n' + ',\n'.join(json.dumps(l, ensure_ascii=False, separators=(',', ':')) for l in b['level_']) + '\n]\n')
    # a readable copy for review
    doc = [f'# {b["title"]} · {b["level"]}', '',
           'Copia para revisar las 12 lecciones. Cada lección tiene 4 tarjetas y 8 ejercicios; los 8 ejercicios alternativos aparecen cuando la lección se repite.', '']
    for u in b['mods_']:
        doc += [f'## Unidad: {u.UNIT}', '']
        for les in u.LESSONS:
            doc += [f'### {les["id"]} · {les["title"]}', '', les['desc'], '']
            n = 0
            for st in les['steps']:
                if st['type'] == 'learn':
                    doc += [f'#### Tarjeta: {st["title"]}', '', st['text'], '']
                    if st.get('code'): doc += ['```python', st['code'], '```', '']
                else:
                    n += 1
                    doc += [f'*Ejercicio, {KIND[st["type"]]}*', '', md_step(st, n), '']
            doc += ['#### Ejercicios alternativos', '']
            for i, st in enumerate(les['alt']):
                doc += [f'*Alternativo, {KIND[st["type"]]}*', '', md_step(st, i + 1), '']
    with open(os.path.join(HERE, b['review']), 'w', encoding='utf-8') as f:
        f.write('\n'.join(doc))
with open(os.path.join(ROOT, 'cursos', 'catalogo.json'), 'w', encoding='utf-8') as f:
    json.dump(CATALOG, f, ensure_ascii=False, indent=1)
    f.write('\n')

for b in built:
    ls = b['lessons']
    total = sum(len([s for s in l['steps'] if s['type'] != 'learn']) + len(l['alt']) for l in ls)
    mine = len([m for m in manual if m.split(' ')[0].startswith(b['prefix'] + '-')])
    print(f'{b["title"]}, {b["level"]}: {len(ls)} lecciones, {sum(1 for l in ls for s in l["steps"] if s["type"] == "learn")} tarjetas, {total} ejercicios; {mine} revisados a mano.')
print('Listo.')
