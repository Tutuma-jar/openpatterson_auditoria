# Comprobador final de la revisión contra el nativo. Termina en «RESULTADO: OK» o «RESULTADO: FALLO».
# Uso: python cobertura_oraculo.py
import csv
import pathlib
import sys

REV = pathlib.Path(__file__).resolve().parent
INV = REV.parent / "v2" / "inventario_HEAD" / "decomp_funciones.csv"
COLS = ("id,funcion,modulo,tanda,config,tipo,archivo_decomp,equivalente_port,metodo,programa,motivo_metodo,"
        "ejecucion,resultado,prueba,commit,excepcion,revision_excepcion,revisada_por,na_confirmada,notas").split(",")
TANDAS = [f"T{i}" for i in range(1, 11)]
PROGRAMAS = {"nativo_level", "nativo_level2p", "nativo_shell"}

fallos = []


def fallo(msg):
    fallos.append(msg)


inv = list(csv.DictReader(open(INV, encoding="utf-8")))
csv_f = REV / "funciones.csv"
if not csv_f.exists():
    print("falta funciones.csv")
    print("RESULTADO: FALLO")
    sys.exit(1)
lector = csv.DictReader(open(csv_f, encoding="utf-8"))
if lector.fieldnames != COLS:
    fallo(f"columnas distintas: {lector.fieldnames}")
filas = list(lector)
if [f["id"] for f in filas] != [f["id"] for f in inv]:
    fallo(f"los ids no coinciden con el inventario ({len(filas)} filas, {len(inv)} esperadas)")

na_mod = {f["id"] for f in inv if f["modulo"] == "NA"}
cuenta = {"ok": 0, "excepcion": 0, "na": 0}
pend_por_tanda = {}

for f in filas:
    fid = f["id"]
    na = fid in na_mod
    conf = f.get("na_confirmada", "")
    if na and conf.startswith("sí"):
        cuenta["na"] += 1
        continue
    if na and not conf.startswith("no"):
        fallo(f"{fid}: NA sin confirmar")
        continue
    t = f["tanda"]
    problemas = []
    if f["metodo"] not in ("V", "T", "P"):
        problemas.append("sin método")
    if f["programa"] not in PROGRAMAS:
        problemas.append("sin programa")
    if t not in TANDAS:
        problemas.append("sin tanda")
    if f["excepcion"]:
        if not f["revision_excepcion"].startswith("aceptada"):
            problemas.append("excepción sin aceptar por la revisora")
        else:
            cuenta["excepcion"] += 1
    else:
        if not f["ejecucion"]:
            problemas.append("sin ejecución registrada")
        if f["resultado"] not in ("igual", "arreglado"):
            problemas.append("sin resultado")
        if not f["prueba"]:
            problemas.append("sin prueba")
        if f["resultado"] == "arreglado" and not f["commit"]:
            problemas.append("arreglada sin commit")
    if not f["revisada_por"].startswith(f"{t}R"):
        problemas.append("sin revisar")
    if problemas:
        pend_por_tanda.setdefault(t or "?", []).append((fid, problemas))
    elif not f["excepcion"]:
        cuenta["ok"] += 1

for t, lst in sorted(pend_por_tanda.items()):
    fallo(f"{t}: {len(lst)} funciones pendientes (p. ej. {lst[0][0]}: {', '.join(lst[0][1])})")

# tandas cerradas: revisora con OK y el usuario lo ha probado jugando
tandas_f = REV / "tandas.csv"
cerradas = {}
if tandas_f.exists():
    for r in csv.DictReader(open(tandas_f, encoding="utf-8")):
        cerradas[r["tanda"]] = r
for t in TANDAS:
    r = cerradas.get(t)
    if not r:
        fallo(f"{t}: no está en tandas.csv")
        continue
    if r["veredicto"] != "OK":
        fallo(f"{t}: veredicto de la revisora «{r['veredicto']}»")
    if not r["jugado_usuario"].startswith("sí"):
        fallo(f"{t}: el usuario aún no lo ha probado jugando")
    for col in ("informe", "informe_revision"):
        if not r[col] or not (REV / "informes" / r[col]).exists():
            fallo(f"{t}: falta {col}")

print(f"funciones verificadas: {cuenta['ok']}; excepciones aceptadas: {cuenta['excepcion']}; "
      f"NA confirmadas: {cuenta['na']}/{len(na_mod)}")
for m in fallos:
    print(" -", m)
print("RESULTADO: OK" if not fallos else f"RESULTADO: FALLO ({len(fallos)} problemas)")
sys.exit(0 if not fallos else 1)
