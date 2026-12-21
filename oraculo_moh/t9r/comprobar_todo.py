# Valida revision/funciones.csv (lo escribe la sesión K; lo completan las tandas).
# Uso: python comprobar_funciones.py [--repo RUTA_REPO] [--commit HASH]
#   Con --repo comprueba además que cada «archivo:línea» de equivalente_port existe en ese commit (por defecto el
#   de inventario_HEAD/commit.txt) y que la línea citada está dentro del archivo.
# Termina en «RESULTADO: OK» o «RESULTADO: FALLO (n problemas)».
import argparse
import csv
import pathlib
import re
import subprocess
import sys

REV = pathlib.Path(r"C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision")
INV_DIR = REV.parent / "v2" / "inventario_HEAD"
INV = INV_DIR / "decomp_funciones.csv"
COLS = ("id,funcion,modulo,tanda,config,tipo,archivo_decomp,equivalente_port,metodo,programa,motivo_metodo,"
        "ejecucion,resultado,prueba,commit,excepcion,revision_excepcion,revisada_por,na_confirmada,notas").split(",")
TANDA_DE = {"M13": "T1", "M02": "T2", "M01": "T3", "M04": "T4", "M03": "T5", "M05": "T6", "M06": "T7", "M07": "T8",
            "M08": "T9", "M09": "T9", "M10": "T10", "M11": "T10", "M12": "T10"}
PROGRAMAS = {"nativo_level", "nativo_level2p", "nativo_shell"}
CITA = re.compile(r"^((?:crates|tools)/[^:\s]+\.rs):(\d+)(?: \(.+\))?$")

ap = argparse.ArgumentParser()
ap.add_argument("--repo")
ap.add_argument("--commit")
ap.add_argument("--csv", default=str(REV / "funciones.csv"))
args = ap.parse_args()

fallos = []


def fallo(msg):
    fallos.append(msg)


inv = list(csv.DictReader(open(INV, encoding="utf-8")))
inv_por_id = {f["id"]: f for f in inv}
lector = csv.DictReader(open(args.csv, encoding="utf-8", newline=""))
if lector.fieldnames != COLS:
    fallo(f"columnas distintas: {lector.fieldnames}")
filas = list(lector)
if len(filas) != 2209:
    fallo(f"{len(filas)} filas, se esperan 2209")
if [f["id"] for f in filas] != [f["id"] for f in inv]:
    fallo("los ids (o su orden) no coinciden con el inventario")

lineas_archivo = {}


def lineas_de(ruta):
    if ruta not in lineas_archivo:
        try:
            out = subprocess.run(["git", "-C", args.repo, "show", f"{args.commit}:{ruta}"], capture_output=True,
                                 check=True).stdout
            lineas_archivo[ruta] = out.decode("utf-8", "replace").split("\n")
        except subprocess.CalledProcessError:
            lineas_archivo[ruta] = None
    return lineas_archivo[ruta]


if args.repo and not args.commit:
    args.commit = (INV_DIR / "commit.txt").read_text().strip()

cuenta = {}
na_si = na_no = citas = 0
for f in filas:
    fid = f["id"]
    i = inv_por_id.get(fid)
    if not i:
        continue
    for col, col_inv in (("funcion", "funcion"), ("modulo", "modulo"), ("config", "config"), ("tipo", "tipo"),
                         ("archivo_decomp", "archivo")):
        if f[col] != i[col_inv]:
            fallo(f"{fid}: {col} «{f[col]}» ≠ inventario «{i[col_inv]}»")
    na = i["modulo"] == "NA"
    conf = f["na_confirmada"]
    if na:
        if conf.startswith("sí: ") and len(conf) > 6:
            na_si += 1
            if f["metodo"] or f["tanda"] or f["programa"]:
                fallo(f"{fid}: NA confirmada con método/tanda/programa")
            continue
        if not conf.startswith("no: ") or len(conf) <= 6:
            fallo(f"{fid}: NA sin na_confirmada válida («{conf}»)")
            continue
        na_no += 1
        if f["tanda"] not in TANDA_DE.values():
            fallo(f"{fid}: NA no confirmada sin tanda válida")
    else:
        if conf:
            fallo(f"{fid}: na_confirmada rellena en una función de módulo")
        if f["tanda"] != TANDA_DE[i["modulo"]]:
            fallo(f"{fid}: tanda «{f['tanda']}», toca {TANDA_DE[i['modulo']]}")
    if f["metodo"] not in ("V", "T", "P"):
        fallo(f"{fid}: método «{f['metodo']}» no válido")
    if f["programa"] not in PROGRAMAS:
        fallo(f"{fid}: programa «{f['programa']}» no válido")
    elif not na:
        carpeta = i["carpeta"]
        esperado = ("nativo_shell" if carpeta.startswith("src/shell") else
                    "nativo_level2p" if carpeta == "src/level2p" or i["config"] == "2P" else "nativo_level")
        if f["programa"] != esperado:
            fallo(f"{fid}: programa «{f['programa']}», toca {esperado}")
    if not f["motivo_metodo"].strip():
        fallo(f"{fid}: sin motivo_metodo")
    eq = f["equivalente_port"].strip()
    if not eq:
        fallo(f"{fid}: equivalente_port vacío (usa «ninguno»)")
    elif eq == "ninguno":
        if not f["notas"].strip():
            fallo(f"{fid}: sin equivalente y sin notas")
    else:
        for parte in eq.split("; "):
            m = CITA.match(parte.strip())
            if not m:
                fallo(f"{fid}: cita mal formada «{parte}»")
                continue
            citas += 1
            if args.repo:
                ls = lineas_de(m.group(1))
                if ls is None:
                    fallo(f"{fid}: {m.group(1)} no existe en {args.commit}")
                elif not 1 <= int(m.group(2)) <= len(ls):
                    fallo(f"{fid}: {m.group(1)}:{m.group(2)} fuera del archivo ({len(ls)} líneas)")
                else:
                    # el nombre entre paréntesis (sin «Tipo::») tiene que estar en la línea citada
                    nombre = re.search(r"\((.+)\)$", parte.strip())
                    if nombre:
                        n = nombre.group(1).split("::")[-1]
                        if n not in ls[int(m.group(2)) - 1]:
                            fallo(f"{fid}: «{n}» no está en {m.group(1)}:{m.group(2)}")
    cuenta.setdefault(f["modulo"], {}).setdefault(f["metodo"], 0)
    cuenta[f["modulo"]][f["metodo"]] += 1

print(f"filas: {len(filas)}; NA confirmadas: {na_si}; NA no confirmadas: {na_no}; citas al port: {citas}"
      + (f" (comprobadas en {args.commit})" if args.repo else ""))
for m in sorted(cuenta):
    print(f"  {m}: " + ", ".join(f"{k}={v}" for k, v in sorted(cuenta[m].items())))
for m in fallos:
    print(" -", m)
if False:
    print(f" ... y {len(fallos) - 60} más")
print("RESULTADO: OK" if not fallos else f"RESULTADO: FALLO ({len(fallos)} problemas)")
sys.exit(0 if not fallos else 1)
