# archivo: cobertura.py
"""Prueba de cobertura: unión de módulos = inventario, sin solapes, límites de tamaño y contraste del inventario.

Uso: python -I cobertura.py --salida DIR --decomp DIR"""
import argparse, collections, csv, glob, os, re, sys

LIMITE = 6000


def leer(p):
    with open(p, encoding='utf-8', newline='') as fh:
        return list(csv.DictReader(fh))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--salida', required=True); ap.add_argument('--decomp', required=True)
    a = ap.parse_args(); fallos = []
    for tipo, inv_csv in (('funciones', 'decomp_funciones.csv'), ('docs', 'decomp_docs.csv'), ('port', 'port_fn.csv')):
        inv = leer(os.path.join(a.salida, inv_csv))
        ids = [r['id'] for r in inv]
        if len(ids) != len(set(ids)):
            fallos.append('%s: ids repetidos en el inventario' % tipo)
        todos = set(ids)
        if tipo == 'port':
            todos = {r['id'] for r in inv if r['prueba'] == 'no' and not r['citas']}
        visto = collections.Counter(); por_mod = {}
        for p in sorted(glob.glob(os.path.join(a.salida, 'modulos', '*_%s.csv' % tipo))):
            m = os.path.basename(p).split('_')[0]
            rows = leer(p); por_mod[m] = rows
            for r in rows:
                visto[r['id']] += 1
        union = set(visto)
        solapes = [i for i, c in visto.items() if c > 1]
        faltan = todos - union; sobran = union - todos
        print('== %s: inventario %d (a repartir %d), suma de módulos %d, unión %d, solapes %d, faltan %d, sobran %d'
              % (tipo, len(ids), len(todos), sum(visto.values()), len(union), len(solapes), len(faltan), len(sobran)))
        for m, rows in sorted(por_mod.items()):
            if not rows:
                continue
            lin = sum(int(r['lineas']) for r in rows)
            nota = ''
            if tipo in ('funciones', 'port') and m != 'NA' and lin > LIMITE:
                nota = '  > %d' % LIMITE; fallos.append('%s %s: %d líneas' % (tipo, m, lin))
            print('   %s: %d filas, %d líneas%s' % (m, len(rows), lin, nota))
        if solapes or faltan or sobran or sum(visto.values()) != len(todos):
            fallos.append('%s: la unión no es el inventario o hay solapes' % tipo)
        if tipo == 'funciones':
            mal = [r['id'] for r in inv if (r['modulo'] == 'NA') != (r['estado'] == 'no aplica')]
            if mal:
                fallos.append('funciones: estado «no aplica» y módulo NA no coinciden en %d filas' % len(mal))
    # contraste del inventario con un recuento ingenuo de cabeceras en la columna 0
    inv = leer(os.path.join(a.salida, 'decomp_funciones.csv'))
    have = collections.defaultdict(set)
    for r in inv:
        have[r['archivo']].add(int(r['linea']))
    cab = re.compile(r'^[A-Za-z_][\w \*]*\(.*\)\s*\{\s*$')
    nada = re.compile(r'^(if|for|while|switch|typedef|struct|union|enum)\b')
    sueltas = []
    for base in ('src', 'include'):
        for dp, dn, fn in os.walk(os.path.join(a.decomp, base)):
            for f in fn:
                if f.endswith(('.c', '.h')):
                    full = os.path.join(dp, f); p = os.path.relpath(full, a.decomp).replace(chr(92), '/')
                    for k, l in enumerate(open(full, encoding='utf-8', errors='replace').read().split(chr(10))):
                        if cab.match(l) and not nada.match(l) and (k + 1) not in have[p]:
                            sueltas.append('%s:%d %s' % (p, k + 1, l.strip()[:80]))
    print('== contraste: cabeceras en la columna 0 que no están en el inventario: %d (deben ser solo variantes #ifndef PORTABLE)' % len(sueltas))
    for s in sueltas:
        print('   ', s)
    # prompts
    for p in sorted(glob.glob(os.path.join(a.salida, 'modulos', 'M*_funciones.csv'))):
        m = os.path.basename(p).split('_')[0]
        if not os.path.exists(os.path.join(a.salida, 'prompts', m + '.md')):
            fallos.append('falta el prompt de %s' % m)
    print('== RESULTADO:', 'OK' if not fallos else 'FALLA')
    for f in fallos:
        print('   ', f)
    sys.exit(1 if fallos else 0)


if __name__ == '__main__':
    main()
