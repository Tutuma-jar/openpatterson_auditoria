#!/bin/bash
# t9e: los commits uno a uno y luego la verificación completa de db6df94, sin nada más a la vez.
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
bash $B/t9e/commits.sh 2d14da7 > $B/t9e/commits.out 2>&1
rm -rf $B/t9c/verif_t9e
bash $B/t9c/verif_wt.sh db6df94 t9e nativo > $B/t9e/verif.out 2>&1
cat $B/t9e/commits/resumen.txt; cat $B/t9c/verif_t9e/estado.txt
