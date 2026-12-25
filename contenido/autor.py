"""Piezas para escribir lecciones y el verificador que las prueba.

Cada ejercicio se escribe con una de estas funciones. Los argumentos que empiezan con
una palabra de control (out, last, tests, inputs, verify, calc...) no van a la app: los usa
construir.py para ejecutar el código o rehacer las cuentas y confirmar que la respuesta
marcada es correcta y que ninguna otra opción también lo es.

calc, en los cursos con números: en una opción múltiple o un completar, la cuenta que da la
respuesta; en un verdadero o falso, (cuenta, número que afirma la consigna); en unir pares,
una cuenta por par que tiene que dar el número de la derecha.
order_ok: en inglés, deja pasar un ordenar que a propósito no empieza con mayúscula o no
termina con punto.
"""
import contextlib, io, itertools, sys, warnings

BT = lambda s: s[1:-1] if len(s) > 1 and s[0] == '`' and s[-1] == '`' else s


def C(title, text, code=None, run=True, out=None, inputs=None, facts=None, inf=False):
    """tarjeta: una idea, con un ejemplo de código opcional. facts: cuentas que el texto afirma, como (expresión, resultado)"""
    d = {'type': 'learn', 'title': title, 'text': text}
    if code: d['code'] = code.strip('\n')
    d['_chk'] = {'run': run if code else False, 'out': out, 'inputs': inputs, 'facts': facts or [], 'inf': inf}
    return d


def _ex(kind, q, why, hint, topic, **kw):
    d = {'type': kind, 'q': q}
    chk = {k: kw.pop(k) for k in list(kw) if k in CHECKS}
    d.update({k: v for k, v in kw.items() if v is not None})
    d.update({'why': why, 'hint': hint, 'topic': topic, '_chk': chk})
    if 'code' in d and isinstance(d['code'], str): d['code'] = d['code'].strip('\n')
    return d


CHECKS = {'mode', 'claims', 'opt', 'target', 'var', 'claim', 'claim_last', 'err', 'inputs', 'out', 'last', 'tests', 'vcode', 'pre_tests', 'verify', 'pairs_ok', 'facts',
          'calc', 'order_ok'}


def CH(q, options, answer, why, hint, topic, code=None, **chk):
    return _ex('choice', q, why, hint, topic, code=code, options=options, answer=answer, **chk)


def TF(q, answer, why, hint, topic, code=None, **chk):
    return _ex('tf', q, why, hint, topic, code=code, answer=answer, **chk)


def FI(q, blanks, extra, why, hint, topic, code=None, text=None, **chk):
    return _ex('fill', q, why, hint, topic, code=code, text=text, blanks=blanks, extra=extra, **chk)


def OR(q, items, why, hint, topic, code=False, **chk):
    d = _ex('order', q, why, hint, topic, items=items, **chk)
    if code: d['code'] = True
    return d


def MA(q, pairs, why, hint, topic, **chk):
    return _ex('match', q, why, hint, topic, pairs=pairs, **chk)


def L(id, title, desc, points, steps, alt):
    return {'id': id, 'title': title, 'desc': desc, 'points': points, 'steps': steps, 'alt': alt}


# ---------- running code ----------
class Limit(Exception):
    pass


def run(code, inputs=None, limit=200000):
    out, err, _ = run_ns(code, inputs, limit)
    return out, err


def run_ns(code, inputs=None, limit=200000):
    """runs a program the way a person would see it in a terminal: what input() asks and what you type
    also show up. Returns (stdout, exception name or None). Loops are cut after 200 000 lines."""
    buf = io.StringIO(); feed = list(inputs or [])

    def fake_input(prompt=''):
        if not feed: raise EOFError('sin datos de entrada')
        v = feed.pop(0); buf.write(str(prompt) + v + '\n'); return v

    count = [0]

    def tracer(frame, event, arg):
        if event == 'line':
            count[0] += 1
            if count[0] > limit: raise Limit()
        return tracer

    ns = {'__name__': '__main__', 'input': fake_input}
    err = None
    old = sys.gettrace()
    with contextlib.redirect_stdout(buf), warnings.catch_warnings():
        warnings.simplefilter('ignore')
        try:
            compiled = compile(code, '<lección>', 'exec')
            sys.settrace(tracer)
            try:
                exec(compiled, ns)
            finally:
                sys.settrace(old)
        except Limit:
            err = 'BucleInfinito'
        except BaseException as e:  # the programs are our own lessons
            err = type(e).__name__
    return buf.getvalue(), err, ns
