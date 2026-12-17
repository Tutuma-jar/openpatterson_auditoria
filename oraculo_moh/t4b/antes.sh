#!/bin/bash
# Quita cada arreglo de la rehechura de T4 en un worktree aparte (en HEAD) y corre su prueba.
# e1: el perro como el soldado en al_nacer (lo de antes). e2: por_tipo da el jugador aunque esté muerto.
R=C:/Users/Pablo/Documents/Proyectos/openpatterson_rust
W=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/worktrees
L=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t4b/antes
mkdir -p $L
export CARGO_BUILD_JOBS=2 CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target_t4b
export OPENPATTERSON_DISC="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/vectores_t4
for v in e1 e2; do
  git -C $R worktree remove --force $W/t4b_$v 2>/dev/null
  git -C $R worktree add --detach $W/t4b_$v HEAD > /dev/null 2>&1
  python C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t4b/quitar.py $v $W/t4b_$v/crates/sim/src/enemigo.rs
  ( cd $W/t4b_$v && git diff --stat && cargo test --release -p oraculo --test t4_m04 -- --nocapture personaje_al_nacer anim_cmd_get_quadrant; cargo run --release -p replay -- todas "$OPENPATTERSON_DISC" grabaciones ) > $L/$v.log 2>&1
  echo "$v $?"
done
( cd $R && cargo test --release -p oraculo --test t4_m04 -- --nocapture personaje_al_nacer anim_cmd_get_quadrant ) > $L/head.log 2>&1; echo "head $?"
echo HECHO
