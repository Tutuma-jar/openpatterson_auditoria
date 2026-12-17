"""Reparto de la cobertura de la auditoría v2 (C1-C7) y su comprobación.

Uso: python -I cobertura_v2.py --port <repo> --base 27c43e0
Lee v2/inventario_HEAD (generado por auditoria.py sobre HEAD) y escribe v2/cobertura/:
  Cx_funciones.csv     funciones del decomp de los módulos de cada C
  Cx_port_tocadas.csv  fn del port (no pruebas) tocadas desde --base, asignadas al módulo que más citan
Termina con RESULTADO: OK si los repartos son una partición exacta y hay un prompt por sesión.
"""
import argparse, collections, csv, os, re, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
INV = os.path.join(AQUI, 'inventario_HEAD')
OUT = os.path.join(AQUI, 'cobertura')

GRUPOS = {
    'C1': ['M01', 'M02'],
    'C2': ['M03', 'M04'],
    'C3': ['M05', 'M06'],
    'C4': ['M07', 'M13', 'NA'],   # NA: solo las fn del port que citan funciones NA
    'C5': ['M08', 'M09'],
    'C6': ['M10', 'M11', 'M12'],
    'C7': ['SIN_CITA'],
}
SESIONES = ['V1', 'V2', 'V3', 'V4', 'V5', 'V6', 'V7'] + list(GRUPOS)


def leer(p):
    with open(p, encoding='utf-8', newline='') as fh:
        return list(csv.DictReader(fh))


def escribir(p, filas, cols):
    with open(p, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction='ignore')
        w.writeheader()
        w.writerows(filas)


def lineas_cambiadas(port, base, head):
    diff = subprocess.run(['git', '-C', port, 'diff', '-U0', f'{base}..{head}', '--', 'crates', 'tools'],
                          capture_output=True, text=True, encoding='utf-8', errors='replace', check=True).stdout
    ch = collections.defaultdict(set)
    f = None
    for l in diff.split('\n'):
        if l.startswith('+++ '):
            f = l[6:].strip() if l.startswith('+++ b/') else None
            continue
        m = re.match(r'@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@', l)
        if m and f:
            a, n = int(m.group(1)), int(m.group(2) if m.group(2) is not None else 1)
            if n == 0:          # solo borrado: cuenta la línea donde estaba
                ch[f].add(a)
            for x in range(a, a + n):
                ch[f].add(x)
    return ch


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--port', required=True)
    ap.add_argument('--base', default='27c43e0')
    a = ap.parse_args()
    head = open(os.path.join(INV, 'commit.txt'), encoding='utf-8').read().strip()
    os.makedirs(OUT, exist_ok=True)
    fallos = []

    # Funciones del decomp
    dec = leer(os.path.join(INV, 'decomp_funciones.csv'))
    modulos_dec = collections.defaultdict(set)
    for r in dec:
        modulos_dec[r['funcion']].add(r['modulo'])
    en_modulos = [r for r in dec if r['modulo'] != 'NA']
    vistos = collections.Counter()
    cols_dec = list(dec[0].keys())
    print('== funciones del decomp por sesión ==')
    for c, mods in GRUPOS.items():
        filas = [r for r in en_modulos if r['modulo'] in mods]
        for r in filas:
            vistos[r['id']] += 1
        if c != 'C7':
            escribir(os.path.join(OUT, f'{c}_funciones.csv'), filas, cols_dec)
        est = collections.Counter(r['estado'] for r in filas)
        print(f'  {c} ({"+".join(mods)}): {len(filas)} filas, {sum(int(r["lineas"]) for r in filas)} líneas;',
              dict(est))
    sol = [k for k, v in vistos.items() if v > 1]
    falt = [r['id'] for r in en_modulos if vistos[r['id']] == 0]
    print(f'  total en módulos {len(en_modulos)}; repartidas {len(vistos)}; solapes {len(sol)}; sin sesión {len(falt)}')
    if sol or falt or len(vistos) != len(en_modulos):
        fallos.append('reparto de funciones del decomp')

    # Fn del port tocadas
    ch = lineas_cambiadas(a.port, a.base, head)
    port = [r for r in leer(os.path.join(INV, 'port_fn.csv')) if r['prueba'] == 'no']
    tocadas = collections.defaultdict(list)
    n_tocadas = 0
    for r in port:
        ini, fin = int(r['linea']), int(r['fin'])
        cambiadas = sum(1 for x in range(ini, fin + 1) if x in ch[r['archivo']])
        if not cambiadas:
            continue
        n_tocadas += 1
        cuenta = collections.Counter()
        for cita in r['citas'].split():
            for m in modulos_dec.get(cita, ()):
                cuenta[m] += 1
        if cuenta:
            # el módulo más citado; NA solo si no cita ningún módulo auditable
            utiles = {m: k for m, k in cuenta.items() if m != 'NA'}
            mod = max(sorted(utiles), key=lambda m: utiles[m]) if utiles else 'NA'
        else:
            mod = 'SIN_CITA'
        fila = dict(r, modulo_asignado=mod, lineas_cambiadas=cambiadas)
        for c, mods in GRUPOS.items():
            if mod in mods:
                tocadas[c].append(fila)
                break
        else:
            fallos.append(f'fn sin sesión: {r["id"]} ({mod})')
    cols = ['id', 'crate', 'archivo', 'linea', 'fin', 'lineas', 'lineas_cambiadas', 'fn', 'citas', 'modulo_asignado']
    print(f'== fn del port tocadas desde {a.base} (no pruebas): {n_tocadas} ==')
    suma = 0
    for c in GRUPOS:
        filas = tocadas[c]
        suma += len(filas)
        escribir(os.path.join(OUT, f'{c}_port_tocadas.csv'), filas, cols)
        por_mod = collections.Counter(f['modulo_asignado'] for f in filas)
        print(f'  {c}: {len(filas)} fn, {sum(int(f["lineas"]) for f in filas)} líneas;', dict(por_mod))
    ids = [f['id'] for c in GRUPOS for f in tocadas[c]]
    if suma != n_tocadas or len(set(ids)) != len(ids):
        fallos.append('reparto de fn del port tocadas')
    print(f'  suma {suma}; únicas {len(set(ids))}')

    # Prompts
    pr = os.path.join(AQUI, 'prompts')
    faltan = [s for s in SESIONES if not os.path.exists(os.path.join(pr, s + '.md'))]
    print(f'== prompts: {len(SESIONES) - len(faltan)} de {len(SESIONES)}', ('faltan ' + ', '.join(faltan)) if faltan else '')
    if faltan:
        fallos.append('prompts')

    print('== RESULTADO:', 'OK' if not fallos else 'FALLA: ' + '; '.join(fallos))
    sys.exit(1 if fallos else 0)


if __name__ == '__main__':
    main()
