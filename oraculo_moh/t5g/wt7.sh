#!/bin/bash
# T5, 5.ª vuelta (E9 y huecos): cada commit compila solo, y cada mutación del JUEGO hace fallar su prueba.
# Uso: wt7.sh <commit_base> <commits...>   (el último es el que se muta)
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/t5_rehaz5
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5g
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_wt CARGO_BUILD_JOBS=2
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t5
R=$L/wt7_resumen.txt
cd $W
: > $R
t5() { cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 "$1" > $L/wt7_$2.log 2>&1; echo "$2 $? fallos=$(grep -o '[0-9]* llamadas distintas del nativo; la primera: [^;]*' $L/wt7_$2.log | head -1) aparte=$(grep -o 'se apartan por el ojo[^\"]*\|left: [0-9]*' $L/wt7_$2.log | head -1)" >> $R; git diff --name-only >> $R; git checkout -q -- .; }
cambia() { python - "$1" "$2" "$3" <<'P'
import sys
p,a,b=sys.argv[1:]
s=open(p,encoding='utf-8').read()
assert s.count(a)==1,(p,a)
open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b,1))
P
}
for c in "$@"; do git checkout -q --detach $c; cargo check --workspace --all-targets > $L/wt7_check_$c.log 2>&1; echo "check $c $?" >> $R; done
F=${@: -1}
git checkout -q --detach $F
M=crates/sim/src/mundo.rs; E=crates/sim/src/enemigo.rs; P=crates/sim/src/proyectil.rs; G=crates/sim/src/recogible.rs
# E9: el compañero oye la voz al revés.
cambia $M "            enemigo::oye_la_voz(esc, &o.c, foto, &a.c, a.anim.flags2)" "            !enemigo::oye_la_voz(esc, &o.c, foto, &a.c, a.anim.flags2)"
t5 enemy_alert_step e9_no_oye
# E9: la reserva del ojo, desde el ojo dado con otro alcance o sin campo de visión.
cambia $E "        a.ia.alcance_vista,
    )
}" "        0x7FFF,
    )
}"
t5 enemy_alert_step e9_ojo_sin_alcance
cambia $E "        b.ia.fov,
        a.pos," "        0x800,
        a.pos,"
t5 enemy_alert_step e9_ojo_sin_campo
# E8 otra vez: el primero, sin sacar, sin petición.
cambia $M "    let b = alerta.otros.pop()?;" "    let b = (!alerta.otros.is_empty()).then(|| alerta.otros.remove(0))?;"
t5 enemy_alert_step e8_el_primero
cambia $M "    let b = alerta.otros.pop()?;" "    let b = *alerta.otros.last()?;"
t5 enemy_alert_step e8_sin_sacar
cambia $M "        enemigos[k].anim.peticion |= enemigo::req::ALERTADO;" "        let _ = k;"
t5 enemy_alert_step e8_sin_peticion
# Hueco 1: el ángulo de los tiros.
cambia $E "    x.wrapping_add(rand.con_signo(i32::from(s as i16)) << 16)" "    x.wrapping_add((rand.con_signo(i32::from(s as i16)) + 1) << 16)"
t5 enemy_fire temblor_mas_uno
cambia $E "        self.cabeceo += cabeceo;" "        self.cabeceo -= cabeceo;"
t5 enemy_fire cabeceo_al_reves
# El sonido del disparo a medio volumen.
cambia $E "        let s = crate::sonido::Sonido::new(banco, muestra, Some(self.yo), self.c.pos, 0x1_0000)" "        let s = crate::sonido::Sonido::new(banco, muestra, Some(self.yo), self.c.pos, 0x8000)"
t5 enemy_fire disparo_medio_volumen
# Hueco 2: el culatazo a medio volumen y con otro azar del tono.
cambia $P "        Sonido::new(0, snd0::CULATAZO, Some(en.entidad), en.c.pos, 0x2_0000).tono(0x1_0000, 0x3333)" "        Sonido::new(0, snd0::CULATAZO, Some(en.entidad), en.c.pos, 0x1_0000).tono(0x1_0000, 0x3333)"
t5 on_damage culatazo_medio_volumen
cambia $P "        Sonido::new(0, snd0::CULATAZO, Some(en.entidad), en.c.pos, 0x2_0000).tono(0x1_0000, 0x3333)" "        Sonido::new(0, snd0::CULATAZO, Some(en.entidad), en.c.pos, 0x2_0000).tono(0x1_0000, 0x3000)"
t5 on_damage culatazo_otro_tono
# El casco o la cabeza a medio volumen.
cambia $E "                    let s = Sonido::new(0, n, Some(self.entidad), self.c.pos, 0x2_0000);" "                    let s = Sonido::new(0, n, Some(self.entidad), self.c.pos, 0x1_0000);"
t5 on_damage cabeza_medio_volumen
# La herida de una bala o una explosión la arma el juego.
cambia $P "        de_actor: matches!(p.tirador, Tirador::Enemigo(_))," "        de_actor: true,"
t5 on_damage bala_de_actor
cambia $P "        origen: unidades(if granada { p.pos } else { p.previo })," "        origen: unidades(p.pos),"
t5 on_damage bala_desde_pos
cambia $P "        dano: ex.dano,
        tipo: crate::enemigo::tipo::EXPLOSION," "        dano: ex.dano / 2,
        tipo: crate::enemigo::tipo::EXPLOSION,"
t5 on_damage explosion_medio_dano
cambia $P "        con_pieza: true,
        arma: ex.arma," "        con_pieza: false,
        arma: ex.arma,"
t5 on_damage explosion_sin_pieza
# Las piezas del arma del jugador las deja el juego.
cambia $P "            p.clase = parte::GASTADA;
        }
    }
    Some(dano)" "            let _ = p;
        }
    }
    Some(dano)"
t5 on_damage pieza_sin_gastar
cambia $P "    if let Some(p) = piezas.get_mut(ia) {
        p.clase = parte::NORMAL;
    }" "    let _ = ia;"
t5 on_damage pieza_sin_normal
# La salud del recogible sin clase.
cambia $G "    SALUD.get(usize::from(clase)).copied()" "    SALUD.get(usize::from(clase)).copied().filter(|_| clase != 2)"
t5 health_pickup salud_sin_grande
# El daño de una pieza que no golpea: no se ve en T5 (tocado_con_pieza corta antes).
cambia $E "        Some(_) => 0," "        Some((_, d)) => d,"
t5 on_damage pieza_que_no_golpea
git checkout -q --detach $F
echo FIN >> $R
