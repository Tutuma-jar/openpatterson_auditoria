"""Lector de los vectores por funcion del nativo (tools/nativo/FORMATO.md, «Vectores por funcion»).

Solo lectura. Uso: from ramas_lib import carpetas, llamadas, cheats
"""
import os
import re

RAIZ = r"C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh"
VECT = os.path.join(RAIZ, "vectores_t9")
VEN = os.path.join(RAIZ, "t9f", "ven")

# Campos que no interesan nunca (se saltan para ir deprisa).
_SALTA = re.compile(r"^\s+\*\w+\.(vars|parts|scriptBytes|render|chan|ai|def)[\.\[]")


def carpetas():
    """(nombre, ruta) de cada carpeta de vectores: las de vectores_t9 y las nuevas de t9f/ven."""
    out = []
    for base in (VECT, VEN):
        if not os.path.isdir(base):
            continue
        for n in sorted(os.listdir(base)):
            p = os.path.join(base, n)
            if any(n == x[0] for x in out):
                continue  # ya copiada a vectores_t9
            if os.path.isdir(os.path.join(p, "vectores")):
                out.append((n, p))
    return out


def num(v):
    if v is None:
        return None
    try:
        return int(v)
    except ValueError:
        return None


class Llamada:
    __slots__ = ("n", "paso", "desde", "args", "antes", "vuelve", "despues", "mem")

    def __init__(self, n, paso):
        self.n, self.paso = n, paso
        self.desde = None
        self.args = {}
        self.antes = {}
        self.vuelve = None
        self.despues = {}
        self.mem = []  # (nombre sin direccion, antes, despues)

    def a(self, campo):
        """Numero antes (campo como 'obj.ctl.timer')."""
        return num(self.antes.get(campo))

    def d(self, campo):
        """Numero despues (el de antes si no cambio)."""
        v = self.despues.get(campo, self.antes.get(campo))
        return num(v)

    def arg(self, nombre):
        return self.args.get(nombre)

    def argn(self, nombre):
        return num(self.args.get(nombre))

    def m(self, nombre):
        """(antes, despues) de una palabra de mem por nombre exacto, o None."""
        for x in self.mem:
            if x[0] == nombre:
                return x[1], x[2]
        return None

    def mem_con(self, sub):
        return [x for x in self.mem if sub in x[0]]


def llamadas(ruta_carpeta, funcion):
    p = os.path.join(ruta_carpeta, "vectores", funcion + ".txt")
    if not os.path.exists(p):
        return
    cur = None
    with open(p, encoding="utf-8", errors="replace") as f:
        for linea in f:
            if linea.startswith("llamada "):
                if cur is not None:
                    yield cur
                m = re.match(r"llamada (\d+) paso=(\d+)", linea)
                cur = Llamada(int(m.group(1)), int(m.group(2)))
                continue
            if cur is None or not linea.startswith("  "):
                continue
            if _SALTA.match(linea):
                continue
            s = linea[2:].rstrip("\n")
            if s.startswith("*"):
                k, _, v = s[1:].partition("=")
                cur.antes[k] = v
            elif s.startswith("despues *"):
                k, _, v = s[9:].partition("=")
                cur.despues[k] = v
            elif s.startswith("mem "):
                r = s[4:]
                k, _, rest = r.partition(": ")
                k = k.split(" (")[0]
                a, _, b = rest.partition(" -> ")
                cur.mem.append((k, a, b))
            elif s.startswith("arg "):
                k, _, v = s[4:].partition("=")
                cur.args[k.split(":")[0]] = v
            elif s.startswith("vuelve="):
                cur.vuelve = s[7:]
            elif s.startswith("desde "):
                cur.desde = s[6:]
    if cur is not None:
        yield cur


def vuelta(l):
    v = l.vuelve
    if v is None:
        return None
    n = num(v)
    return n if n is not None else 1


_cheats = {}


def cheats(nombre, ruta):
    """g_GameOpts.cheatsOn de la traza (primera aparicion)."""
    if nombre in _cheats:
        return _cheats[nombre]
    p = os.path.join(ruta, nombre + ".traza.txt")
    v = None
    if os.path.exists(p):
        with open(p, encoding="utf-8", errors="replace") as f:
            for i, linea in enumerate(f):
                if linea.startswith("g.g_GameOpts.cheatsOn="):
                    v = num(linea.strip().split("=", 1)[1])
                    break
                if i > 200000:
                    break
    if v is None and nombre.startswith("tipo_"):
        v = 1  # tipo_* son las corridas pot_* (con --trucos 0x1) sin traza
    _cheats[nombre] = v
    return v


def cobertura(nombre, ruta, funcion):
    """Llamadas totales de `funcion` en la corrida (de <g>.cobertura.txt), o None."""
    p = os.path.join(ruta, nombre + ".cobertura.txt")
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8", errors="replace") as f:
        for linea in f:
            t = linea.split()
            if t and t[0] == funcion:
                for x in t[1:]:
                    n = num(x)
                    if n is not None:
                        return n
    return None
