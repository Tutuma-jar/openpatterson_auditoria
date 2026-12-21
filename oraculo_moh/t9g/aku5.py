# aku5.py (t9g): en los pasos con el zum de la mira (ctl.zoom > 0x190) de modos_12_2 y modos_12_3, el ángulo entre la
# guiñada del que apunta (ctl.yaw, vuelta de 2^32... en 16.16 de 4096) y la dirección al otro jugador, y la distancia.
import math, re
for g in ['modos_12_2', 'modos_12_3']:
    pasos = {}
    for l in open(f'vectores_t9/{g}/jugadores.txt', encoding='utf-8'):
        d = dict(re.findall(r'(\S+)=(-?\d+)', l))
        pasos.setdefault(int(d['paso']), {})[int(d['k'])] = d
    mins = []
    for p, js in sorted(pasos.items()):
        for k in (0, 1):
            if k not in js or 1 - k not in js: continue
            a, b = js[k], js[1 - k]
            if int(a['ctl.zoom']) <= 0x190: continue
            dx = (int(b['pos.x']) - int(a['pos.x'])) / 65536; dz = (int(b['pos.z']) - int(a['pos.z'])) / 65536
            yaw = (int(a['ctl.yaw']) / 65536 % 4096) / 4096 * 360
            rumbo = math.degrees(math.atan2(dx, dz)) % 360
            dif = min(abs(yaw - rumbo), 360 - abs(yaw - rumbo))
            mins.append((dif, p, k, round(math.hypot(dx, dz))))
    mins.sort()
    print(g, len(mins), 'pasos con zum; los más cerca de la mira (grados, paso, jugador, distancia):', mins[:3])
