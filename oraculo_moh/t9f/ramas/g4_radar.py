from g4_lib import *
def ring(c):
    return [(k,d) for k,(a,d) in c['mem'].items() if k.startswith('g_RadarRing+0x') and int(k[14:].split()[0],16)%0x18==4]
def seg(k): return (int(k[14:].split()[0],16)%0x300)//0x18
h=lambda c: c['antes']['obj.health']>>16
tally('Radar_Draw',{
 'salud<32 (segmentos negros)': lambda c: h(c)<32,
 'salud<16 (negros en la segunda mitad, i>=16)': lambda c: h(c)<16,
 'con palabras del anillo cambiadas (comparadas)': lambda c: len(ring(c))>0,
 'negro comparado (0x2801_0101)': lambda c: any(d==0x28010101 for k,d in ring(c)),
 'negro comparado en segmento >=16': lambda c: any(d==0x28010101 and seg(k)>=16 for k,d in ring(c)),
 'color comparado en segmento >=16 (degradado bajando)': lambda c: any(d!=0x28010101 and seg(k)>=16 for k,d in ring(c)),
 'color comparado en segmento <16': lambda c: any(d!=0x28010101 and seg(k)<16 for k,d in ring(c)),
 'g_Paused (sin anillo)': lambda c: False,
 'maxHealth != 32<<16': lambda c: c['antes']['obj.maxHealth']!=32<<16,
})
