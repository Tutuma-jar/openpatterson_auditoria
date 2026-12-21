# De la traza completa de cada corrida de t6 (w_*/<g>.traza.txt): por paso, los campos del estado de los guiones
# que cambian (las banderas de cada entidad, los objetivos, el estado del nivel, los textos de los guiones y la
# alarma), a vectores_t6/<g>/estado_guiones.txt. Formato: "@ paso" y debajo "campo=valor" (como la traza).
import glob, os, re
B = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/'
CAMPOS = re.compile(r'^(ent\[\d+\]\.flags|g\.g_ObjectiveCount|g\.g_ObjectiveDone\[\d+\]|g\.g_LevelFlags|'
                    r'g\.g_bPrimaryObjectivesComplete|g\.g_ScriptTextY|g\.g_TextCount|g\.g_AlarmPoint|'
                    r'g\.g_SpawnQueueCount)=(-?\d+)$')
for d in sorted(glob.glob(B + 't6/w_*')):
    g = os.path.basename(d)[2:]
    t = glob.glob(d + '/*.traza.txt')[0]
    n = g[len('nivel_'):] if g.startswith('nivel_') else g
    out = []
    paso = None
    pendiente = []
    for l in open(t, encoding='utf-8'):
        l = l.rstrip('\n')
        if l.startswith('@ '):
            if pendiente:
                out.append('@ ' + paso)
                out.extend(pendiente)
            paso = l[2:]
            pendiente = []
            continue
        m = CAMPOS.match(l)
        if m:
            pendiente.append(l)
    if pendiente:
        out.append('@ ' + paso)
        out.extend(pendiente)
    open(B + 'vectores_t6/' + n + '/estado_guiones.txt', 'w').write('\n'.join(out) + '\n')
    print(n, len(out))
