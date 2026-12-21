#!/bin/bash
# t9f: t9_partida de cada commit anterior a ae603ac con vectores_t9 sin locutor_12_2_25 (la carpeta que se instaló
# con ae603ac: sus 216 llamadas repetidas de SoundQueue_Update no las puede comparar la prueba de antes).
R="/c/Proyectos/Open Patterson/openpatterson_rust"
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
W=$B/worktrees/T9F_sinloc
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9c\target_commits'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_VECTORES='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9f\vectores_t9_sin_locutor'
O=$B/t9f/commits_sinloc; mkdir -p $O; : > $O/resumen.txt
git -C "$R" worktree add --detach $W main > /dev/null 2>&1 || exit 9
cd $W
for c in $(git -C "$R" rev-list --reverse a367122..ae603ac~1); do
  git checkout -q --detach $c
  cargo test --profile pruebas -p oraculo --test t9_partida --no-fail-fast > $O/$c.log 2>&1
  echo "$(git log -1 --format='%h %s' $c) | t9_partida $? $(grep -o 'sound_queue_update: [0-9]* llamadas' $O/$c.log)" >> $O/resumen.txt
done
cd $B; git -C "$R" worktree remove $W
cat $O/resumen.txt
