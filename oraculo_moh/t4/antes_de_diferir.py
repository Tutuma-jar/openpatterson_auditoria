# Por grabación: el primer paso en que difiere algún objeto (obj(...), objetos de tipo, sin pareja) o el jugador en
# la traza final de replay oraculo (oraculo_act.log), sin floorY; y, por función de T4, las llamadas del nativo en los
# pasos anteriores (llamadas.txt de cada corrida).
import glob, json, os, re, sys
B = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t4/'
log = sys.argv[1] if len(sys.argv) > 1 else B + 'oraculo_act.log'
lista = [l.strip() for l in open(B + 'lista.txt') if l.strip()]
primera = {}
sonido = {}
R = 'C:/Proyectos/OpenPatterson/openpatterson_rust/grabaciones/oraculo/'
for f in glob.glob(R + '*.estado'):
    cur = os.path.basename(f)[:-len('.estado')]
    if cur.startswith('shell_'):
        continue
    primera[cur] = None
    for line in open(f, encoding='utf-8', errors='replace'):
        m = re.match(r'\s+(.*?): desde el paso (\d+)', line)
        if m:
            campo, paso = m.group(1), int(m.group(2))
            if 'floorY' in campo or campo.startswith('rand') or campo.startswith('g.'):
                continue
            if campo.startswith(('obj(1402)', 'obj(1405)', 'objetos de tipo 1402', 'objetos de tipo 1405', 'jugador')):
                if primera[cur] is None or paso < primera[cur]:
                    primera[cur] = paso
        m = re.match(r'primera diferencia de sonidos: paso (\d+)', line)
        if m:
            sonido[cur] = int(m.group(1))
corridas = {}
for f in glob.glob(B + 'w_*/nivel_*.llamadas.txt') + glob.glob(B + 'extra/*/*.llamadas.txt'):
    corridas[os.path.basename(f).replace('.llamadas.txt', '')] = f
res = {}
for g, f in sorted(corridas.items()):
    lim = primera.get(g, None)
    snd = sonido.get(g, None)
    for l in open(f, encoding='utf-8'):
        paso, resto = l.split(':', 1)
        paso = int(paso)
        for par in resto.split():
            fn, n = par.rsplit('=', 1)
            if fn not in lista:
                continue
            d = res.setdefault(fn, {}).setdefault(g, [0, 0, 0])
            d[0] += int(n)
            if lim is None or paso < lim:
                d[1] += int(n)
            if snd is None or paso < snd:
                d[2] += int(n)
json.dump({'primera': primera, 'sonido': sonido, 'llamadas': res}, open(B + 'antes_de_diferir.json', 'w'), indent=0)
print('primera diferencia de objetos/jugador:', primera)
print('primera diferencia de sonidos:', sonido)
for fn in lista:
    d = res.get(fn, {})
    tot = sum(v[0] for v in d.values()); antes = sum(v[1] for v in d.values())
    gs = sum(1 for v in d.values() if v[1] > 0)
    print(f'{fn}: {tot} llamadas, {antes} antes de diferir ({gs} grabaciones)')
