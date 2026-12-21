# Lector de los vectores del nativo (tools/nativo/FORMATO.md, «Vectores por función») para el barrido de ramas.
# Uso: from vec import calls; for g, c in calls('Player_SetStanding'): c['args']['port'], c['antes']['obj.vars[12]'] ...
import os, re, sys
RAIZ = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
CARPETAS = [os.path.join(RAIZ, 'vectores_t9'), os.path.join(RAIZ, 't9f', 'ven')]


def folders():
    out = []
    vistos = set()
    for base in CARPETAS:
        if not os.path.isdir(base):
            continue
        for d in sorted(os.listdir(base)):
            p = os.path.join(base, d)
            # las de ven que ya se copiaron a vectores_t9 no se cuentan dos veces
            if d not in vistos and os.path.isdir(os.path.join(p, 'vectores')):
                vistos.add(d)
                out.append((d, p, base.endswith('ven')))
    return out


def num(v):
    if v is None:
        return None
    v = v.strip()
    try:
        return int(v, 0) if not v.lstrip('-').isdigit() else int(v)
    except ValueError:
        return v


def parse(path):
    cur = None
    with open(path, encoding='utf-8', errors='replace') as f:
        for l in f:
            l = l.rstrip('\n')
            if l.startswith('llamada '):
                if cur:
                    yield cur
                m = re.match(r'llamada (\d+) paso=(-?\d+)', l)
                cur = dict(n=int(m.group(1)), paso=int(m.group(2)), desde=None, args={}, antes={}, despues={},
                           ret=None, mem={}, memlist=[])
            elif l.startswith('  ') and cur is not None:
                r = l[2:]
                if r.startswith('desde '):
                    cur['desde'] = r[6:]
                elif r.startswith('arg '):
                    nt, _, val = r[4:].partition('=')
                    cur['args'][nt.split(':')[0]] = num(val)
                elif r.startswith('vuelve='):
                    cur['ret'] = num(r[7:])
                elif r.startswith('despues *'):
                    k, _, val = r[9:].partition('=')
                    cur['despues'][k] = num(val)
                elif r.startswith('mem '):
                    x = r[4:]
                    if x.startswith('... '):
                        continue
                    nombre, _, cambio = x.rpartition(': ')
                    a, _, d = cambio.partition(' -> ')
                    cur['mem'][nombre] = (num(a), num(d))
                    cur['memlist'].append((nombre, num(a), num(d)))
                elif r.startswith('*'):
                    k, _, val = r[1:].partition('=')
                    cur['antes'][k] = num(val)
    if cur:
        yield cur


def calls(func, ven=True):
    for g, p, esven in folders():
        if esven and not ven:
            continue
        f = os.path.join(p, 'vectores', func + '.txt')
        if os.path.exists(f):
            for c in parse(f):
                c['g'] = g
                c['ven'] = esven
                yield g, c


def cobertura(func):
    """(carpeta, veces, primer_paso) de <g>.cobertura.txt."""
    out = []
    for g, p, _ in folders():
        f = os.path.join(p, g + '.cobertura.txt')
        if not os.path.exists(f):
            continue
        for l in open(f, encoding='utf-8', errors='replace'):
            s = l.split('\t')
            if s[0] == func:
                out.append((g, int(s[1]), int(s[2])))
    return out


def memk(c, pat):
    """Cambios de mem cuyo nombre casa con la regex pat."""
    return [(k, a, d) for k, a, d in c['memlist'] if re.search(pat, k)]


def tally(func, preds, filt=None, ven=True):
    """preds: dict nombre -> f(c) bool. Cuenta llamadas (que pasan filt) por predicado, y carpetas/pasos de ejemplo."""
    tot = 0
    cnt = {k: 0 for k in preds}
    ej = {k: [] for k in preds}
    for g, c in calls(func, ven):
        if filt and not filt(c):
            continue
        tot += 1
        for k, f in preds.items():
            try:
                ok = f(c)
            except Exception as e:
                ok = False
            if ok:
                cnt[k] += 1
                if len(ej[k]) < 3:
                    ej[k].append('%s@%d' % (g, c['paso']))
    print('%s: %d llamadas comparables' % (func, tot))
    for k in preds:
        print('  %-50s %6d  %s' % (k, cnt[k], ' '.join(ej[k])))
    return tot, cnt


def pasos(func, g=None):
    """{carpeta: {paso: veces}} de <g>.llamadas.txt (todas las llamadas del nativo, no solo las guardadas)."""
    out = {}
    for gg, p, _ in folders():
        if g and gg != g:
            continue
        f = os.path.join(p, gg + '.llamadas.txt')
        if not os.path.exists(f):
            continue
        d = {}
        pat = re.compile(r'(?:^|\s)' + re.escape(func) + r'=(\d+)')
        for l in open(f, encoding='utf-8', errors='replace'):
            m = pat.search(l)
            if m:
                k = int(l.split(':', 1)[0])
                d[k] = d.get(k, 0) + int(m.group(1))
        if d:
            out[gg] = d
    return out


def traza_intervalos(g, campo_re, pred):
    """Tramos [inicio, fin) de pasos en que un campo de la traza (regex sobre la clave) cumple pred(valor), por clave.
    La traza da cada campo cuando cambia."""
    for gg, p, _ in folders():
        if gg != g:
            continue
        f = os.path.join(p, gg + '.traza.txt')
        cur = {}
        out = {}
        paso = 0
        rx = re.compile(campo_re)
        for l in open(f, encoding='utf-8', errors='replace'):
            if l.startswith('@ '):
                paso = int(l[2:])
                continue
            k, _, v = l.rstrip('\n').partition('=')
            if not rx.search(k):
                continue
            try:
                v = int(v)
            except ValueError:
                continue
            on = pred(v)
            if on and k not in cur:
                cur[k] = paso
            elif not on and k in cur:
                out.setdefault(k, []).append((cur.pop(k), paso))
        for k, s in cur.items():
            out.setdefault(k, []).append((s, 10 ** 9))
        return out
    return {}
