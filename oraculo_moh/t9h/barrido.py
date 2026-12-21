# Barrido T9 (7.º REHAZ): para cada fila T9 «igual» o «arreglado», los campos que cambia el nativo en sus vectores
# (líneas `despues` y `mem` con antes != después) y si su nombre (la última parte) sale en alguna prueba t9_*.rs.
# Lo que no sale es candidato a «dato sin comparar» y se mira a mano. Uso: python barrido.py > barrido.txt
import csv, glob, os, re, collections
REV = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
VEC = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t9'
TESTS = r'C:\Proyectos\Open Patterson\openpatterson_rust\tools\oraculo\tests'
texto = ''.join(open(f, encoding='utf-8').read() for f in glob.glob(os.path.join(TESTS, 't9_*.rs')))
RUIDO = re.compile(r'ram:|GteSave|CrtSaved|g_Scratch|ScratchPad|g_StackTop|g_Rand|rand\.semilla|psx_|sp\+|g_FreeLater|g_Heap|g_Mem|HeapFree')
filas = [x for x in csv.DictReader(open(os.path.join(REV, 'funciones.csv'), encoding='utf-8'))
         if x['tanda'] == 'T9' and x['resultado'] in ('igual', 'arreglado')]
for x in sorted(filas, key=lambda x: x['funcion']):
    f = x['funcion']
    cuenta = collections.Counter(); llamadas = 0
    for v in glob.glob(os.path.join(VEC, '*', 'vectores', f + '.txt')):
        for line in open(v, encoding='utf-8', errors='replace'):
            if line.startswith('llamada '):
                llamadas += 1; continue
            m = re.match(r'  despues \*(\S+?)=', line)
            if m:
                cuenta[re.sub(r'\[\d+\]', '[i]', m[1])] += 1; continue
            m = re.match(r'  mem (\S+?)(?: \(.*\))?: (\S+) -> (\S+)', line)
            if m and m[2] != m[3] and not RUIDO.search(m[1]):
                cuenta['mem ' + re.sub(r'\[\d+\]', '[i]', m[1])] += 1
    faltan = []
    for k, c in sorted(cuenta.items()):
        hoja = k.split('.')[-1].split(' ')[-1]
        hoja = re.sub(r'\[i\]$', '', hoja)
        if hoja and hoja not in texto:
            faltan.append(f'{k} ({c})')
    print(f"{x['id']} {f} [{x['resultado']}] {llamadas} llamadas, {len(cuenta)} campos; sin nombrar: "
          + (', '.join(faltan) if faltan else '-'))
