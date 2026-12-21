# Para cada fila T9 «igual»/«arreglado»: cuántas llamadas encienden una voz (bit nuevo en g_KeyOnMask) y qué campos de
# g_Voices cambian; los valores de snd, bank, baseVolume, pitch, pitchRand, flags y range que quedan.
import csv, glob, os, re, collections
REV = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
VEC = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t9'
filas = [x for x in csv.DictReader(open(os.path.join(REV, 'funciones.csv'), encoding='utf-8'))
         if x['tanda'] == 'T9' and x['resultado'] in ('igual', 'arreglado')]
for x in sorted(filas, key=lambda x: x['funcion']):
    f = x['funcion']; n = con = 0; campos = collections.Counter(); vals = collections.defaultdict(collections.Counter)
    for v in glob.glob(os.path.join(VEC, '*', 'vectores', f + '.txt')):
        enc = False
        for line in open(v, encoding='utf-8', errors='replace'):
            if line.startswith('llamada '):
                n += 1; con += enc; enc = False; continue
            m = re.match(r'  mem g\.g_KeyOnMask: (\d+) -> (\d+)', line)
            if m and int(m[2]) & ~int(m[1]): enc = True
            m = re.match(r'  mem g\.g_Voices\[\d+\]\.(\w+): (\S+) -> (\S+)', line)
            if m:
                campos[m[1]] += 1
                if m[1] in ('snd','bank','baseVolume','pitch','pitchRand','flags','range','volRand','loop','fadeN'): vals[m[1]][m[3]] += 1
        con += enc
    if campos:
        print(f"{f} [{x['resultado']}] {n} llamadas, {con} encienden voz; campos: {dict(campos)}")
        for k, c in vals.items(): print(f"    {k}: {dict(c.most_common(6))}")
