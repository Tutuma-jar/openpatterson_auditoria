"""Cuenta, por funcion de powerup.c (parte 2), las llamadas nativas comparadas que toman cada rama.

Solo lectura. Escribe cuenta2.json y un resumen en la salida estandar.
Uso: python cuenta2.py [Funcion ...]
"""
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ramas_lib import carpetas, llamadas, vuelta, cheats, cobertura, num  # noqa: E402

NO_COGE = 0x80000 | 0x20000000 | 0x100000
MUERTO = 0x20000000 | 0x100000
BORRADO = 0x80000

R = collections.defaultdict(lambda: collections.defaultdict(int))  # funcion -> rama -> n
D = collections.defaultdict(lambda: collections.defaultdict(list))  # funcion -> rama -> [carpeta:paso]
TOT = collections.defaultdict(int)  # funcion -> llamadas en vectores
COB = collections.defaultdict(dict)  # funcion -> carpeta -> llamadas nativas totales


def c(f, rama, g, l, n=1):
    R[f][rama] += n
    if len(D[f][rama]) < 12:
        D[f][rama].append(f"{g}:{l.paso}")


def lista(l, arg, despues):
    get = l.d if despues else l.a
    n = get(f"{arg}.ctl.numPowerups")
    if n is None:
        return None
    return [(get(f"{arg}.ctl.powerups[{i}].kind"), get(f"{arg}.ctl.powerups[{i}].time")) for i in range(n)]


# ---------------------------------------------------------------------------------------------
def f_update(g, l):
    f = "Powerup_Update"
    t = l.a("obj.ctl.timer")
    if t is None:
        c(f, "sin_ctl_tipado(no se compara)", g, l)
        return
    c(f, "comparadas", g, l)
    if t == -1:
        c(f, "timer==-1 (trivial)", g, l)
        return
    c(f, "B1 timer!=-1 descuenta", g, l)
    if t == 1:
        c(f, "B2 llega a 0 -> Taken", g, l)
        if l.a("obj.ctl.respawn") == -1:
            c(f, "B2a Taken borra (respawn -1)", g, l)
        else:
            c(f, "B2b Taken esconde", g, l)


def f_falling(g, l):
    f = "Powerup_UpdateFalling"
    c(f, "comparadas", g, l)
    tipado = l.a("obj.ctl.timer") is not None
    if tipado:
        c(f, "tipadas(timer comparado)", g, l)
    ond = l.despues.get("obj.onUpdate", l.antes.get("obj.onUpdate"))
    if l.paso % 32 == 0:
        c(f, "busca suelo (paso%32==0)", g, l)
        if ond is not None and "Powerup_Update" in ond and "Falling" not in ond:
            c(f, "B1 encuentra suelo y se posa", g, l)
        else:
            c(f, "no encuentra suelo (sigue cayendo)", g, l)
    elif ond is not None and "Falling" not in ond:
        c(f, "se posa sin ser paso%32 (?)", g, l)
    t = l.a("obj.ctl.timer")
    if t is not None and t != -1:
        c(f, "B2 delegada Powerup_Update descuenta (tipada)", g, l)
        if t == 1:
            c(f, "B3 delegada llega a 0 -> Taken", g, l)


def f_hidden(g, l):
    f = "Powerup_UpdateHidden"
    t = l.a("obj.ctl.timer")
    if t is None:
        c(f, "sin_ctl_tipado(no se compara)", g, l)
        return
    c(f, "comparadas", g, l)
    c(f, "B1 descuenta", g, l)
    if t == 1:
        c(f, "B2 llega a 0 -> visible, timer=life", g, l)
        lf = l.a("obj.ctl.life")
        c(f, f"B2 con life={lf}", g, l)


def f_announce(g, l):
    f = "Powerup_Announce"
    c(f, "comparadas", g, l)
    inl = l.argn("inList")
    npw = l.a("obj.ctl.numPowerups")
    nombre = l.antes.get("pickup.name")
    texto = any(x[0].startswith("g.g_Texts[") and x[0].endswith("].src") and x[2] == nombre for x in l.mem)
    if inl:
        c(f, "B1 inList!=0", g, l)
        c(f, f"B1 inList con numPowerups={npw}", g, l)
        if texto:
            c(f, "B1 inList con texto comparado", g, l)
            if npw is not None and npw != 1:
                c(f, "B1' inList, numPowerups!=1 y texto comparado (desplaza)", g, l)
    else:
        c(f, "B2 inList==0", g, l)
        if texto:
            c(f, "B2 con texto comparado", g, l)
    snd = l.a("pickup.announceSnd")
    if snd is not None and snd >= 0:
        c(f, "B3 announceSnd>=0 (voz, comparada siempre)", g, l)
        if l.a("pickup.kind") < 3:
            c(f, "B4 kind<3 tono 0x10000", g, l)
        else:
            c(f, "B5 kind>=3 tono 0x8000", g, l)
    else:
        c(f, "announceSnd<0 (sin voz)", g, l)


def f_taken(g, l):
    f = "Powerup_Taken"
    c(f, "comparadas", g, l)
    c(f, f"desde {l.desde}", g, l)
    if l.a("pickup.respawn") == -1:
        c(f, "B1 respawn -1 borra", g, l)
    else:
        c(f, "B2 esconde, timer=respawn", g, l)


def f_cantake(g, l):
    f = "Powerup_CanTake"
    c(f, "comparadas", g, l)
    if vuelta(l) == 1:
        c(f, "B1 vuelve 1", g, l)
    else:
        c(f, "B2 vuelve 0 (rechazo)", g, l)


def f_health(g, l):
    f = "Powerup_OnTouchHealth"
    c(f, "llamadas", g, l)
    if l.a("other.flags") & NO_COGE:
        c(f, "CanTake falla (trivial)", g, l)
        return
    v = vuelta(l)
    h, hm = l.a("other.health"), l.a("other.maxHealth")
    tip = l.a("obj.ctl.index") is not None
    c(f, "vivo " + ("tipada (clase segura)" if tip else "sin tipar (clase por esfera, puede saltarse)"), g, l)
    if h == hm:
        c(f, "salud llena -> 0 (rechazo)", g, l)
        return
    if v == 1:
        c(f, "B1 suma salud y Taken", g, l)
        hd = l.d("other.health")
        t, p = l.a("obj.ctl.u.fx.time"), l.a("obj.ctl.u.fx.param")
        if t is not None and p is not None:
            s = (p << 16) | (t & 0xFFFF)
            if h + s > 0x200000:
                c(f, "B2 tope 0x200000 (tipada)", g, l)
            else:
                c(f, "B1 sin tope (tipada)", g, l)
        elif hd == 0x200000:
            c(f, "B2? acaba en 0x200000 (sin tipar)", g, l)
        if l.a("obj.ctl.respawn") is not None:
            c(f, "B1 con Taken comparado (respawn tipado)", g, l)


def f_ammo(g, l):
    f = "Powerup_OnTouchAmmo"
    c(f, "llamadas", g, l)
    if l.a("other.flags") & NO_COGE:
        c(f, "CanTake falla (trivial)", g, l)
        return
    tip = l.a("obj.ctl.index") is not None
    c(f, "vivo " + ("tipada" if tip else "sin tipar"), g, l)
    if vuelta(l) == 1:
        c(f, "B1 da municion (AddAmmo) y Taken", g, l)
        cambia = any(l.a(f"other.ctl.ammo[{i}]") != l.d(f"other.ctl.ammo[{i}]") for i in range(8)
                     if l.a(f"other.ctl.ammo[{i}]") is not None)
        c(f, "B1 la municion cambia" if cambia else "B1 la municion NO cambia", g, l)


def on_touch_pot(f, otro="other"):
    def fn(g, l):
        c(f, "llamadas", g, l)
        if l.a(f"{otro}.flags") & NO_COGE:
            c(f, "CanTake falla (trivial)", g, l)
            return
        c(f, "vivas comparadas", g, l)
        v = vuelta(l)
        if v == 1:
            c(f, "B1 Grant!=NULL: Announce(inList)+Taken, vuelve 1", g, l)
            # tiempo del potenciador nuevo: positivo (vivos) o negativo (pausa)
            pos = neg = 0
            for x in l.mem:
                if ".ctl.powerups[" in x[0] and x[0].endswith(".time"):
                    b = num(x[2])
                    if b is not None and b > 0:
                        pos += 1
                    elif b is not None and b < 0:
                        neg += 1
            for k, val in l.despues.items():
                if ".ctl.powerups[" in k and k.endswith(".time"):
                    b = num(val)
                    if b is not None and b > 0:
                        pos += 1
                    elif b is not None and b < 0:
                        neg += 1
            if pos:
                c(f, "B1 con tiempo positivo (los dos vivos)", g, l)
            if neg:
                c(f, "B1 con tiempo negativo (pausa: uno muerto)", g, l)
        else:
            c(f, "B2 Grant==NULL: ShowRefused, vuelve 0", g, l)
    return fn


def f_drop(g, l, ch):
    f = "Powerup_OnTouchDrop"
    c(f, "llamadas", g, l)
    if l.a("other.flags") & NO_COGE:
        c(f, "CanTake falla (trivial)", g, l)
        return
    c(f, "vivas comparadas", g, l)
    if ch & 1:
        c(f, "B1 truco CHEAT_DROPS (anuncia al dueno)", g, l)
    v = vuelta(l)
    if v == 1:
        c(f, "B3 AddAmmo x4 + Announce + Taken (vuelve 1)", g, l)
        if ch & 1:
            c(f, "B4 vuelve 1 con truco (anuncio al dueno)", g, l)
        cambia = sum(1 for i in range(8) if l.a(f"other.ctl.ammo[{i}]") is not None
                     and l.a(f"other.ctl.ammo[{i}]") != l.d(f"other.ctl.ammo[{i}]"))
        c(f, f"B3 ranuras de municion que cambian={cambia}", g, l)
    else:
        c(f, "B2 dueno muerto: ShowRefused, vuelve 0", g, l)


def f_swap(g, l, ch):
    f = "Powerup_OnTouchSwapAmmo"
    c(f, "llamadas", g, l)
    if l.a("player.flags") & NO_COGE:
        c(f, "CanTake falla (trivial)", g, l)
        return
    c(f, "vivas comparadas", g, l)
    if ch & 1:
        c(f, "B1 truco (me = dueno)", g, l)
    v = vuelta(l)
    if v != 1:
        c(f, "B2 me muerto: ShowRefused, vuelve 0", g, l)
        return
    c(f, "aceptada (vuelve 1)", g, l)
    # cambios del jugador que lo toca (player) y del otro (mem obj[..].ctl.clip/ammo)
    for campo, rama in (("clip", "B3 cargador cambiado"), ("ammo", "B4 reserva cambiada")):
        n = sum(1 for i in range(8) if l.a(f"player.ctl.{campo}[{i}]") is not None
                and l.a(f"player.ctl.{campo}[{i}]") != l.d(f"player.ctl.{campo}[{i}]"))
        c(f, f"{rama} (ranuras de player)={n}", g, l)
        if n:
            c(f, rama, g, l)
    sl = l.d("player.ctl.slot")
    if sl is not None and l.d(f"player.ctl.ammo[{sl}]") == -1:
        c(f, "B5 player se queda sin el arma de la mano -> Holster", g, l)
    otros = [x for x in l.mem if ".ctl.ammo[" in x[0] and num(x[2]) == -1]
    if otros:
        c(f, "B6? el otro pasa a ammo -1 en alguna ranura (mem)", g, l)


def f_init_health(g, l):
    f = "Powerup_InitHealth"
    c(f, "comparadas", g, l)
    base = l.arg("pickup")
    if base and base.startswith("ram:"):
        a = int(base[4:], 16)
        if l.m(f"ram:{a + 0x24:08X}"):
            c(f, "B1 u.health escrita (comparada)", g, l)
        if l.m(f"ram:{a + 0x10:08X}"):
            c(f, "B2 life=-1 escrita (no se compara en esta prueba)", g, l)
    c(f, f"u.fx.param={l.d('pickup.u.fx.param')}", g, l)


def f_init_ammo(g, l):
    f = "Powerup_InitAmmo"
    c(f, "comparadas", g, l)
    if l.d("pickup.life") != 0:
        c(f, "B1 arma en ranuras: u.ammo, life -1", g, l)
    else:
        c(f, "B2 arma ausente: life 0, respawn -1", g, l)


def f_init_pot(f):
    def fn(g, l):
        c(f, "comparadas", g, l)
        if not l.args:
            c(f, "sin argumentos (vacia)", g, l)
            return
        c(f, "B1 time (y param) escritos", g, l)
        c(f, f"time={l.d('pickup.u.fx.time')} param={l.d('pickup.u.fx.param')}", g, l)
    return fn


def f_init_wammo(g, l):
    f = "Powerup_InitWeaponAmmo"
    c(f, "comparadas", g, l)
    w = [x for x in l.mem if x[0].startswith("g.g_Weapons[") and x[0].endswith("].ammo")]
    if w:
        c(f, "B1 arma en ranuras y g_Weapons[].ammo cambia (comparada)", g, l)
    else:
        c(f, "B1/B2 sin cambio de g_Weapons (arma ausente o mismo valor: no se compara)", g, l)


def f_droppow(g, l, ch):
    f = "Player_DropPowerup"
    c(f, "comparadas", g, l)
    if ch & 1:
        c(f, "B1 truco: potenciador al azar", g, l)
    else:
        c(f, "B2 sin truco: PICKUP_DROP", g, l)
    o = l.m("g.g_pDropOwner")
    if o is not None:
        if o[0] in ("0", "ram:00000000"):
            c(f, "B4 primer dueno (g_pDropOwner NULL -> rival)", g, l)
        else:
            c(f, "B3 dueno alterna", g, l)
    else:
        c(f, "g_pDropOwner sin cambio en mem (no se compara)", g, l)
    nuevo = None
    for x in l.mem:
        if x[0].startswith("g.g_ObjectTable[") and x[2].startswith("obj["):
            nuevo = x[2]
            break
    if nuevo is None:
        c(f, "sin recogible nuevo visible", g, l)
        return
    ctl = l.m(f"{nuevo}.ctl")
    if ctl is None or not ctl[1].startswith("ram:"):
        c(f, "PickupCtl no visible (index/model/hPlayer/timer no se comparan)", g, l)
        return
    d = int(ctl[1][4:], 16)
    idx = l.m(f"ram:{d + 4:08X}")
    c(f, f"index={idx[1] if idx else '?'}", g, l)
    if l.m(f"ram:{d + 8:08X}"):
        c(f, "B5 model escrito (comparado si el port lo tiene)", g, l)
    # DropCtl: ammo y slots (no se comparan en player_drop_powerup)
    c(f, "PickupCtl visible", g, l)


def f_showlist(g, l):
    f = "Powerups_ShowList"
    c(f, "comparadas", g, l)
    ls = lista(l, "obj", False) or []
    if not ls:
        c(f, "lista vacia", g, l)
    for _, t in ls:
        if t < 0:
            c(f, "B1 gris (time<0)", g, l)
        elif t < 0xC9:
            c(f, "B2 apagandose (0<=time<=200)", g, l)
        else:
            c(f, "B3 claro (time>200)", g, l)


def f_grant(g, l):
    f = "Powerup_Grant"
    c(f, "comparadas", g, l)
    k = l.argn("kind")
    c(f, f"kind={k}", g, l)
    malo = k in (7, 10, 11, 12, 13, 14)
    c(f, "B2 malo -> rival" if malo else "B1 bueno -> dueno (hPlayer)", g, l)
    v = l.vuelve
    if v in ("0",):
        c(f, "B5 NULL (4 ocupadas)", g, l)
        return
    npw = [x for x in l.mem if x[0].endswith(".ctl.numPowerups")]
    if npw:
        a, b = num(npw[0][1]), num(npw[0][2])
        c(f, f"B4 nuevo (numPowerups {a}->{b})", g, l)
        if a and a >= 1:
            c(f, "B4 nuevo con lista no vacia", g, l)
    else:
        c(f, "B3 renueva el que ya tiene", g, l)
    tiempos = [num(x[2]) for x in l.mem if ".ctl.powerups[" in x[0] and x[0].endswith(".time")]
    if any(t is not None and t < 0 for t in tiempos):
        c(f, "B6 alguno muerto: tiempo negativo", g, l)
    elif any(t is not None and t > 0 for t in tiempos):
        c(f, "B6' los dos vivos: tiempo positivo", g, l)
    else:
        c(f, "tiempo sin cambio en mem", g, l)
    if any(x[0].endswith("fireShift") for x in l.mem):
        c(f, "param fireShift", g, l)
    if any(x[0].endswith("damageUpShift") for x in l.mem):
        c(f, "param damageUpShift", g, l)
    if any(x[0].endswith("damageDownShift") for x in l.mem):
        c(f, "param damageDownShift", g, l)
    if any(x[0].endswith("slowShift") for x in l.mem):
        c(f, "param slowShift", g, l)
    if any(x[0].startswith("g_PushDir") for x in l.mem):
        c(f, "FORCE g_PushDir cambia", g, l)
    if any(x[0].startswith("g_CtlAxes") for x in l.mem):
        c(f, "REVERSE/RANDOM mandos cambian", g, l)


def f_expire(g, l, otro_force):
    f = "Powerup_Expire"
    c(f, "comparadas", g, l)
    k = l.argn("kind")
    c(f, f"kind={k}", g, l)
    if k in (12, 13):
        c(f, "B1 REVERSE/RANDOM -> mandos del jugador", g, l)
    elif k == 14:
        pd = l.m("g_PushDir")
        if otro_force:
            c(f, "B3 FORCE y el otro tambien: no SetPushDir(0)", g, l)
        else:
            c(f, "B2 FORCE solo: SetPushDir(0)", g, l)
        c(f, f"FORCE g_PushDir mem={pd}", g, l)
    else:
        c(f, "solo powerFlags (el port no las tiene)", g, l)


def f_pause(g, l):
    f = "Powerups_Pause"
    c(f, "comparadas", g, l)
    ls = lista(l, "obj", False) or []
    if not ls:
        c(f, "lista vacia (trivial)", g, l)
        return
    c(f, "numPowerups>0", g, l)
    if any(t > 0 for _, t in ls):
        c(f, "B1 alguno time>0 -> negativo", g, l)
    else:
        c(f, "todos ya en pausa", g, l)


def f_resume(g, l):
    f = "Powerups_Resume"
    c(f, "comparadas", g, l)
    ls = lista(l, "obj", False) or []
    if not ls:
        c(f, "lista vacia (trivial)", g, l)
        return
    c(f, "numPowerups>0", g, l)
    if any(t < 0 for _, t in ls):
        c(f, "B1 alguno time<0 -> positivo", g, l)
    else:
        c(f, "ninguno en pausa", g, l)


def f_updates(g, l):
    f = "Powerups_Update"
    c(f, "comparadas", g, l)
    ls = lista(l, "obj", False) or []
    fl = l.argn("flag")
    if not ls:
        c(f, "lista vacia (trivial)", g, l)
        return
    c(f, "con lista", g, l)
    if len(ls) >= 2:
        c(f, "dos o mas", g, l)
    corren = [p for p in ls if p[1] >= 0]
    if corren:
        c(f, "B1 alguno corre: descuenta", g, l)
    if any(t == 1 for _, t in corren) and not fl:
        c(f, "B2a llega a 0 -> Expire + hueco", g, l)
        if len(ls) >= 2:
            c(f, "B2a con dos o mas (el ultimo ocupa el hueco)", g, l)
        ks = [k for k, t in corren if t == 1]
        c(f, f"B2a Expire kind={ks}", g, l)
    if fl and corren:
        c(f, "B2b flag quita los que corren -> Expire", g, l)
        c(f, f"B2b Expire kinds={[k for k, _ in corren]}", g, l)
    if any(t == 201 for _, t in corren) and not fl:
        c(f, "B3 time==200 -> ShowList (presentacion)", g, l)


# ---------------------------------------------------------------------------------------------
SIMPLES = {
    "Powerup_Update": f_update,
    "Powerup_UpdateFalling": f_falling,
    "Powerup_UpdateHidden": f_hidden,
    "Powerup_Announce": f_announce,
    "Powerup_Taken": f_taken,
    "Powerup_CanTake": f_cantake,
    "Powerup_OnTouchHealth": f_health,
    "Powerup_OnTouchAmmo": f_ammo,
    "Powerup_InitHealth": f_init_health,
    "Powerup_InitAmmo": f_init_ammo,
    "Powerup_InitWeaponAmmo": f_init_wammo,
    "Powerups_ShowList": f_showlist,
    "Powerup_Grant": f_grant,
    "Powerups_Pause": f_pause,
    "Powerups_Resume": f_resume,
    "Powerups_Update": f_updates,
}
for _f in ("FireRate", "Achilles", "Ricochet", "DamageUp", "Freeze", "Slow", "Reverse", "Random", "Force",
           "Blink", "DamageDown", "Air"):
    SIMPLES["Powerup_OnTouch" + _f] = on_touch_pot("Powerup_OnTouch" + _f)
for _f in ("FireRate", "Achilles", "Ricochet", "DamageUp", "SwapAmmo", "Freeze", "Slow", "Reverse", "Random",
           "Force", "Blink"):
    SIMPLES["Powerup_Init" + _f] = f_init_pot("Powerup_Init" + _f)
CON_TRUCO = {
    "Powerup_OnTouchDrop": f_drop,
    "Powerup_OnTouchSwapAmmo": f_swap,
    "Player_DropPowerup": f_droppow,
}
TODAS = list(SIMPLES) + list(CON_TRUCO) + ["Powerup_Expire"]


def primer_p1(ruta):
    """Los handles de los dos jugadores (Player_Init)."""
    hs = []
    for l in llamadas(ruta, "Player_Init"):
        h = l.arg("obj")
        if h and h not in hs:
            hs.append(h)
    return hs


def traza_force(nombre, ruta, pasos, p1):
    """Por paso: powerups del jugador 0 y 1 al acabar el paso anterior (de la traza)."""
    p = os.path.join(ruta, nombre + ".traza.txt")
    pasos = sorted(set(pasos))
    out, cur, k = {}, {}, 0
    if not os.path.exists(p) or not pasos:
        return out
    pref = ("jugador.ctl.powerups", "jugador.ctl.numPowerups", f"{p1}.ctl.powerups", f"{p1}.ctl.numPowerups")
    with open(p, encoding="utf-8", errors="replace") as fh:
        for linea in fh:
            if linea.startswith("@ "):
                n = int(linea[2:])
                while k < len(pasos) and pasos[k] <= n:
                    out[pasos[k]] = dict(cur)
                    k += 1
                if k == len(pasos):
                    break
                continue
            if linea.startswith(pref):
                a, _, b = linea.strip().partition("=")
                cur[a] = num(b)
    for q in pasos[k:]:
        out[q] = dict(cur)
    return out


def main():
    pedidas = sys.argv[1:] or TODAS
    for g, ruta in carpetas():
        ch = cheats(g, ruta) or 0
        for f in pedidas:
            cb = cobertura(g, ruta, f)
            if cb is not None:
                COB[f][g] = cb
            if f == "Powerup_Expire":
                ls = list(llamadas(ruta, f))
                if not ls:
                    continue
                hs = primer_p1(ruta)
                p0 = hs[0] if hs else ""
                p1 = hs[1] if len(hs) > 1 else ""
                tr = traza_force(g, ruta, [l.paso for l in ls], p1)
                for l in ls:
                    TOT[f] += 1
                    k = 1 if l.arg("obj") != p0 else 0
                    # el otro jugador: su lista de la traza
                    pf = "jugador.ctl." if k == 1 else f"{p1}.ctl."
                    t = tr.get(l.paso, {})
                    n = t.get(pf + "numPowerups") or 0
                    otro = any(t.get(f"{pf}powerups[{i}].kind") == 14 for i in range(n))
                    f_expire(g, l, otro)
                continue
            fn = SIMPLES.get(f)
            for l in llamadas(ruta, f):
                TOT[f] += 1
                if fn:
                    fn(g, l)
                else:
                    CON_TRUCO[f](g, l, ch)
    res = {f: {"total_vectores": TOT[f], "ramas": dict(R[f]), "donde": {k: v for k, v in D[f].items()},
               "cobertura": COB[f]} for f in pedidas}
    nombre = "cuenta2.json" if not sys.argv[1:] else "cuenta2_" + "_".join(sys.argv[1:])[:80] + ".json"
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), nombre), "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1, ensure_ascii=False)
    for f in pedidas:
        print(f"== {f}: {TOT[f]} llamadas en vectores; nativas totales {sum(COB[f].values())}")
        for k in sorted(R[f]):
            dd = D[f][k]
            print(f"   {k}: {R[f][k]}   e.g. {', '.join(dd[:4])}")


if __name__ == "__main__":
    main()
