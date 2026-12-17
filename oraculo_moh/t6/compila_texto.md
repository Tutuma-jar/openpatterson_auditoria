**Cada commit compila solo.** `oraculo_moh\t6\compila\compila.sh` hace `cargo check --workspace --all-targets` en un
worktree, commit a commit, de d55c8d5 a 093c5c7. Para los dos que tocan `tools/nativo` (d55c8d5 y 0c8309a) hace
además `cargo check --all-targets` del nativo. Los 11 dan 0 (`t6\compila\resumen.txt`, un log por commit), y el
worktree se quitó al acabar.
