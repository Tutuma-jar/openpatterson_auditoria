#!/bin/bash
# Verificación completa de T10R sobre 8036f68 (worktree T10R), con tools/oraculo/verificar.sh, perfil pruebas.
W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T10R
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_RAIZ='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
export AUDITORIA='C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
export PERFIL=pruebas
bash $W/tools/oraculo/verificar.sh 'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t10r\verif'
echo "salida $?" >> /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t10r/verif/estado.txt
