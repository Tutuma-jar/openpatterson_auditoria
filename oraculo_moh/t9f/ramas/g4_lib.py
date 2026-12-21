# Ayudas del grupo G4. Las carpetas de t9f/ven ya están copiadas en vectores_t9: se leen solo de ahí (ven=False).
import vec, struct
def calls(f):
    return vec.calls(f, ven=False)
def tally(f, preds, filt=None):
    return vec.tally(f, preds, filt=filt, ven=False)
def s32b(c, k, desp=False):
    d = c['despues'] if desp else c['antes']
    for kk, v in d.items():
        if kk.startswith(k + '['):
            b = bytes(int(x, 16) for x in str(v).split()[:4])
            return struct.unpack('<i', b)[0]
    return None
def i32(x):
    x &= 0xffffffff
    return x - (1 << 32) if x & 0x80000000 else x
