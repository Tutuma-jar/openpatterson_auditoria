#!/bin/bash
# T10R2: verificación completa sobre 1cf54ae (worktree T10R2), tools/oraculo/verificar.sh, perfil pruebas, sola.
W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T10R2
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_t10r2'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_RAIZ='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
export AUDITORIA='C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
export PERFIL=pruebas
bash $W/tools/oraculo/verificar.sh 'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t10r2\verif'
echo "salida $?" >> /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t10r2/verif/estado.txt
