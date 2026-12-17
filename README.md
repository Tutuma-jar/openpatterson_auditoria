# openpatterson_auditoria

Lo que no está en el repo `openpatterson_rust` de la auditoría del port frente al nativo hecho del decomp de MoH
(PS1). Sirve para seguir la auditoría en otra computadora.

- `auditoria_openpatterson/`: la carpeta de la auditoría tal cual, sin `v2/target`.
  - `revision/` lleva `funciones.csv`, los informes de cada tanda y de cada revisión (`revision/informes/`), las
    herramientas (`comprobar_funciones.py`…) y los prompts.
- `plan/plan_auditoria.md`: el plan de la auditoría (venía de `C:\Users\Pablo\.claude\plans\`).
- `oraculo_moh/`: los guiones, las notas y los registros cortos de cada tanda (`t1` … `t9`, `t9r`, `n3`, `o2`…), con
  los `LEEME.md`, los `acuerdo.txt` y las `.opgrab` de los vectores.

## Lo que no está y por qué

- **Los vectores y las trazas del nativo** (`oraculo_moh/vectores_t*/…/vectores`, `*.traza.txt`, `*.llamadas.txt`,
  `*.cobertura.txt`), unos 100 GB, y los archivos de más de 2 MB. No caben en GitHub y salen del disco. Se rehacen
  con el nativo (`openpatterson_rust/tools/nativo`) y el disco, siguiendo el `LEEME.md` de cada carpeta y los guiones
  de cada tanda (`vec.sh`, `pot.sh`, `dig.sh`…). También se pueden copiar a mano desde la otra computadora.
- **Los `target*`, los `worktrees` y los `.exe`**: se vuelven a compilar.
- **El disco y el decomp**: cada computadora tiene los suyos.

Las rutas de los guiones son las de la primera computadora (`C:\Users\Pablo\Documents\Proyectos\…`).

## Dónde se quedó

En la revisión de T9 (T9R), a medias: ver `openpatterson_rust/traspaso/T9R.md`.
