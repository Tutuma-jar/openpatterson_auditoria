//! Tanda T6 (M05): los guiones (`script.c`, `event.c`), los volúmenes (`trigger.c`), las entidades (`spawn.c`) y la
//! escena (`scene.c`) del port frente a los vectores del nativo del decomp (`tools/nativo --vectores`).
//!
//! Los vectores no están en el repo: se leen de `ORACULO_VECTORES` (la carpeta `oraculo_moh\vectores_t6`, una
//! subcarpeta por grabación con los `<función>.txt` y `entidades.txt`; su `LEEME.md` dice cómo se hacen). Sin la
//! variable o sin el disco (`OPENPATTERSON_DISC`), las pruebas se saltan con un aviso.
//!
//! Cada prueba llama a la función del port que usa el juego con los datos del nativo antes de la llamada y compara
//! lo que devuelve o deja con lo del nativo después; la de los eventos de guion corre la grabación entera en el
//! port y compara los eventos que corren sus guiones con los `Script_Run` del nativo.

use std::collections::{BTreeMap, HashMap};
use std::path::{Path, PathBuf};
use std::sync::{Arc, Mutex, OnceLock};

use oraculo::vectores::{Llamada, Valor, Vectores};

// ---------------------------------------------------------------------------------------------------------
// Vectores, disco y niveles.

/// Las corridas con vectores de `nombre` (el archivo `nombre.txt`): el nombre de la carpeta (la grabación) y la
/// carpeta.
fn vectores(nombre: &str) -> Vec<(String, PathBuf)> {
    let Some(raiz) = std::env::var_os("ORACULO_VECTORES") else {
        eprintln!("prueba saltada: falta ORACULO_VECTORES");
        return Vec::new();
    };
    if std::env::var_os("OPENPATTERSON_DISC").is_none() {
        eprintln!("prueba saltada: falta OPENPATTERSON_DISC");
        return Vec::new();
    }
    let mut out = Vec::new();
    let mut dirs: Vec<PathBuf> = std::fs::read_dir(&raiz)
        .map(|r| r.filter_map(|e| Some(e.ok()?.path())).collect())
        .unwrap_or_default();
    dirs.sort();
    for d in dirs {
        if d.join(format!("{nombre}.txt")).is_file() {
            out.push((d.file_name().unwrap().to_string_lossy().into_owned(), d));
        }
    }
    if out.is_empty() {
        eprintln!("prueba saltada: no hay vectores de {nombre}");
    }
    out
}

fn leer(dir: &Path, nombre: &str) -> Vectores {
    Vectores::de_carpeta(dir, nombre).unwrap()
}

/// La tabla de `ratan2` del disco, una vez por proceso.
fn libgte() {
    static HECHO: OnceLock<()> = OnceLock::new();
    HECHO.get_or_init(|| {
        let p = std::env::var_os("OPENPATTERSON_DISC").unwrap();
        let mut d = disc::open_path(Path::new(&p)).expect("abrir la imagen");
        game::nivel::instalar_libgte(&mut d).expect("tabla de ratan2");
    });
}

/// El escenario de una corrida (`1_1`, `arma_fija_9_4`, `level2p_12_1`: los dos últimos números), como lo monta el
/// juego, una vez por proceso.
fn escenario(corrida: &str) -> Arc<sim::escenario::Escenario> {
    static NIVELES: OnceLock<Mutex<HashMap<String, Arc<sim::escenario::Escenario>>>> =
        OnceLock::new();
    let partes: Vec<&str> = corrida.split('_').collect();
    let id = partes[partes.len().saturating_sub(2)..].join("_");
    let m = NIVELES.get_or_init(Default::default);
    if let Some(n) = m.lock().unwrap().get(&id) {
        return n.clone();
    }
    libgte();
    let p = std::env::var_os("OPENPATTERSON_DISC").unwrap();
    let mut d = disc::open_path(Path::new(&p)).expect("abrir la imagen");
    let n = game::nivel::cargar(&mut d, &id).expect("cargar el nivel");
    let esc = Arc::new(game::escenario::escenario(&n));
    m.lock().unwrap().insert(id, esc.clone());
    esc
}

/// La grabación de una corrida (`1_1` → `grabaciones/oraculo/nivel_1_1.opgrab`).
fn grabacion(corrida: &str) -> PathBuf {
    let raiz = Path::new(env!("CARGO_MANIFEST_DIR")).join("../../grabaciones/oraculo");
    let nombre = if corrida.as_bytes()[0].is_ascii_digit() {
        format!("nivel_{corrida}")
    } else {
        corrida.to_string()
    };
    raiz.join(format!("{nombre}.opgrab"))
}

// ---------------------------------------------------------------------------------------------------------
// Lectura de las llamadas.

/// La cuenta de una prueba: comparadas, saltadas por motivo y fallos.
#[derive(Default)]
struct Cuenta {
    hechas: usize,
    saltadas: BTreeMap<&'static str, usize>,
    fallos: Vec<String>,
}

impl Cuenta {
    fn saltar(&mut self, motivo: &'static str) {
        *self.saltadas.entry(motivo).or_default() += 1;
    }

    fn cerrar(self, nombre: &str, hay: bool) {
        eprintln!(
            "{nombre}: {} llamadas comparadas; saltadas {:?}",
            self.hechas, self.saltadas
        );
        let n = std::env::var("ORACULO_FALLOS")
            .ok()
            .and_then(|v| v.parse().ok())
            .unwrap_or(10);
        for f in self.fallos.iter().take(n) {
            eprintln!("  {f}");
        }
        assert!(
            self.fallos.is_empty(),
            "{nombre}: {} de {} llamadas distintas",
            self.fallos.len(),
            self.hechas
        );
        if hay {
            assert!(self.hechas > 0, "{nombre}: ninguna llamada comparada");
        }
    }
}

fn num(v: &Valor) -> i64 {
    v.numero()
        .unwrap_or_else(|| panic!("se esperaba un número: {v:?}"))
}

fn arg(l: &Llamada, n: &str) -> i64 {
    num(&l.arg(n).unwrap_or_else(|| panic!("falta el argumento {n}")).valor)
}

/// La dirección de un puntero del nativo (`ram:8016CA6C`; 0 el nulo).
fn dir(v: &Valor) -> u32 {
    match v {
        Valor::Numero(n) => *n as u32,
        Valor::Puntero(p) => p
            .strip_prefix("ram:")
            .and_then(|h| u32::from_str_radix(h, 16).ok())
            .unwrap_or_else(|| panic!("puntero sin dirección: {p}")),
        Valor::Funcion(f) => panic!("se esperaba un puntero: &{f}"),
    }
}

/// El handle de un objeto del nativo (`obj[00030002]`; 0, ninguno).
fn handle(v: &Valor) -> u32 {
    match v {
        Valor::Numero(n) => *n as u32,
        Valor::Puntero(p) => p
            .strip_prefix("obj[")
            .and_then(|r| r.strip_suffix(']'))
            .and_then(|h| u32::from_str_radix(h, 16).ok())
            .unwrap_or_else(|| panic!("no es un objeto: {p}")),
        Valor::Funcion(f) => panic!("se esperaba un objeto: &{f}"),
    }
}

/// Las entidades de una corrida del nativo: de la dirección de la definición (`EntityDef`) de cada una a su índice
/// (`entidades.txt`, sacado de la traza: `ent[i].def`) y la dirección de `entityList` (la de `ent[0]`), que sale de
/// la primera llamada con un `Entity *` y su `def`.
struct Entidades {
    por_def: HashMap<u32, u16>,
    base: Option<u32>,
}

impl Entidades {
    fn de(dir_corrida: &Path) -> Self {
        let t = std::fs::read_to_string(dir_corrida.join("entidades.txt")).expect("entidades.txt");
        let por_def = t
            .lines()
            .filter_map(|l| {
                let (i, d) = l.split_once(' ')?;
                Some((u32::from_str_radix(d, 16).ok()?, i.parse().ok()?))
            })
            .collect();
        Self {
            por_def,
            base: None,
        }
    }

    /// Aprende la base con un `Entity *` (`arg`) de `l` y su `*arg.def`.
    fn aprender(&mut self, l: &Llamada, a: &str) {
        if self.base.is_some() {
            return;
        }
        let (Some(e), Some(d)) = (l.arg(a), l.antes.get(&format!("{a}.def"))) else {
            return;
        };
        let e = dir(&e.valor);
        if e == 0 {
            return;
        }
        if let Some(&i) = self.por_def.get(&dir(d)) {
            self.base = Some(e - 8 * u32::from(i));
        }
    }

    /// El índice de la entidad en la dirección `e` (0: ninguna).
    fn indice(&self, e: u32) -> Option<u16> {
        if e == 0 {
            return None;
        }
        let b = self.base.expect("sin la base de entityList");
        assert!(e >= b && (e - b) % 8 == 0, "no es una entidad: {e:08X}");
        Some(((e - b) / 8) as u16)
    }
}

// ---------------------------------------------------------------------------------------------------------
// Eventos de los guiones (`Script_Run`).

/// Un evento que corrió un guion, en los dos lados.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
struct Evento {
    paso: u32,
    msg: i32,
    obj: Option<sim::guion::Ident>,
    ent: Option<u16>,
    envia_obj: Option<sim::guion::Ident>,
    envia_ent: Option<u16>,
    otro: Option<sim::guion::Ident>,
}

impl Evento {
    /// Lo que se compara (todo salvo el paso).
    fn clave(&self) -> impl PartialEq + std::fmt::Debug {
        (
            self.msg,
            self.obj,
            self.ent,
            self.envia_obj,
            self.envia_ent,
            self.otro,
        )
    }
}

/// Los eventos del nativo de una corrida, directos y de la cola, en su orden (`Script_Run`), con los objetos como
/// los ve el port: los jugadores por su orden de creación (`SpawnEntity` desde `CreateCameraAndPlayer`) y los
/// demás por su entidad (`Obj_PlaceAtEntity`, que coloca todo objeto que nace de una entidad).
fn eventos_nativo(dir_corrida: &Path) -> (Vec<Evento>, Vec<Evento>) {
    use sim::guion::Ident;
    let mut ents = Entidades::de(dir_corrida);
    let mut quien: HashMap<u32, Ident> = HashMap::new();
    let mut jugadores = 0;
    for l in &leer(dir_corrida, "SpawnEntity").llamadas {
        ents.aprender(l, "ent");
        if l.desde
            .as_deref()
            .is_some_and(|d| d.starts_with("CreateCamera"))
        {
            let h = num(&l.antes["vuelve.handle"]) as u32;
            quien.insert(h, Ident::Jugador(jugadores));
            jugadores += 1;
        }
    }
    for l in &leer(dir_corrida, "Obj_PlaceAtEntity").llamadas {
        ents.aprender(l, "ent");
        // El handle del objeto, de sus campos: un objeto que aún no está en la lista no tiene nombre.
        let h = num(&l.antes["p.handle"]) as u32;
        if let Some(e) = ents.indice(dir(&l.arg("ent").unwrap().valor)) {
            quien.entry(h).or_insert(Ident::Entidad(e));
        }
    }
    let ident = |h: i64| -> Option<Ident> {
        let h = h as u32;
        (h != 0).then(|| {
            quien
                .get(&h)
                .copied()
                .unwrap_or(Ident::Objeto(sim::entidad::Handle {
                    indice: (h & 0xFFFF) as u16,
                    generacion: (h >> 16) as u16,
                }))
        })
    };
    // Los mensajes directos, en el orden en que se mandan (`Msg_SendMessageDirectly`): su `MsgEvent` no lleva el
    // número del mensaje (`event.msg` queda a 0), así que cada directo de `Script_Run` toma el del primer envío
    // pendiente a su mismo objeto o entidad; los envíos a quien no tiene manejador no corren nada y se saltan.
    let mut envios = leer(dir_corrida, "Msg_SendMessageDirectly").llamadas;
    envios.sort_by_key(|l| l.n);
    let envios: Vec<(u32, u32, u32, i32)> = envios
        .iter()
        .map(|l| {
            let h = l.antes.get("obj.handle").map_or(0, |v| num(v) as u32);
            let e = dir(&l.arg("ent").unwrap().valor);
            (l.paso, h, e, num(&l.arg("msg").unwrap().valor) as i32)
        })
        .collect();
    let mut siguiente = 0;
    let (mut directos, mut cola) = (Vec::new(), Vec::new());
    // En el orden en que se entra (el número de llamada): el archivo va en el de vuelta, y un `MSG_INIT` que manda
    // un guion al crear un objeto vuelve antes que el guion que lo crea.
    let mut llamadas = leer(dir_corrida, "Script_Run").llamadas;
    llamadas.sort_by_key(|l| l.n);
    for l in &llamadas {
        let c = l.campos_antes("event");
        let g = |k: &str| c.get(k).unwrap();
        let ev = Evento {
            paso: l.paso,
            msg: g("msg") as i32,
            obj: ident(g("hObj")),
            ent: ents.indice(dir(&l.antes["event.pTrig"])),
            envia_obj: ident(g("hSender")),
            envia_ent: ents.indice(dir(&l.antes["event.senderTrig"])),
            otro: ident(g("hOther")),
        };
        match l.desde.as_deref() {
            Some("Msg_SendMessageDirectly") => {
                let h = g("hObj") as u32;
                let e = dir(&l.antes["event.pTrig"]);
                let k = envios[siguiente..]
                    .iter()
                    .position(|&(p, eh, ee, _)| {
                        p == l.paso && if h != 0 { eh == h } else { ee == e }
                    })
                    .map(|k| siguiente + k)
                    .unwrap_or_else(|| panic!("directo sin envío: llamada {} paso {}", l.n, l.paso));
                siguiente = k + 1;
                directos.push(Evento {
                    msg: envios[k].3,
                    ..ev
                });
            }
            _ => cola.push(ev),
        }
    }
    // `InitNewLife` borra los objetos (`Obj_Delete`) antes de vaciar los mensajes (`MsgSys_Shutdown`), así que el
    // guion de cada uno corre su `MSG_REMOVED`; lo que mandan (mensajes a la cola, registros) se pierde, y el port no
    // los corre (declarado en «Los guiones»). Fuera los `MSG_REMOVED` seguidos que van justo antes del `MSG_INIT`
    // del jugador de una vida nueva (paso > 0), en su mismo paso.
    let mut k = 0;
    while k < directos.len() {
        let e = directos[k];
        if e.paso > 0 && e.msg == 0 && matches!(e.obj, Some(Ident::Jugador(_))) {
            let mut i = k;
            while i > 0 && directos[i - 1].paso == e.paso && directos[i - 1].msg == 0x1A {
                i -= 1;
            }
            directos.drain(i..k);
            k = i;
        }
        k += 1;
    }
    (directos, cola)
}

/// Los eventos del port al reproducir la grabación de una corrida (como `oraculo::correr::port`), directos y de la
/// cola, de la [`sim::guion::Guiones::bitacora`].
fn eventos_port(corrida: &str) -> (Vec<Evento>, Vec<Evento>) {
    libgte();
    let p = std::env::var_os("OPENPATTERSON_DISC").unwrap();
    let mut disco = disc::open_path(Path::new(&p)).expect("abrir la imagen");
    let g = sim::Grabacion::from_bytes(&std::fs::read(grabacion(corrida)).expect("la grabación"))
        .expect("leer la grabación");
    let o = &g.arranque.partida;
    sim::guion::con_bitacora(true);
    let mut nivel = game::nivel::cargar_con(&mut disco, &g.arranque.nivel, o.armas, o.personajes)
        .expect("cargar el nivel");
    let mut mundo = game::partida::crear(&nivel, &g.arranque);
    let mut esc = game::escenario::escenario(&nivel);
    let (mut directos, mut cola) = (Vec::new(), Vec::new());
    let mut sacar = |m: &mut sim::Mundo| {
        for c in m.guiones.bitacora.iter_mut().flat_map(std::mem::take) {
            let ev = Evento {
                paso: c.paso,
                msg: c.msg,
                obj: c.obj,
                ent: c.ent,
                envia_obj: c.envia_obj,
                envia_ent: c.envia_ent,
                otro: c.otro,
            };
            if c.directo {
                directos.push(ev);
            } else {
                cola.push(ev);
            }
        }
    };
    sacar(&mut mundo);
    for c in &g.comandos {
        mundo.paso(&esc, c);
        sacar(&mut mundo);
        game::partida::seguir(&mut disco, &g.arranque, &mut nivel, &mut esc, &mut mundo)
            .expect("seguir");
        sacar(&mut mundo);
    }
    sim::guion::con_bitacora(false);
    (directos, cola)
}

/// Hasta dónde se comparan los eventos de una corrida: los del nativo antes del paso `hasta`, porque desde ahí el
/// mundo ya no es el mismo por algo de fuera de los guiones (`motivo`); con `vida`, el jugador muere en los dos lados
/// pero en pasos distintos (nativo, port), y desde ese paso el del port se corre en la diferencia.
struct Corte {
    corrida: &'static str,
    hasta: u32,
    vida: Option<(u32, u32)>,
    #[allow(dead_code)]
    motivo: &'static str,
}

/// Las corridas que no se comparan enteras. El resto, sí.
const CORTES: &[Corte] = &[
    Corte {
        corrida: "1_3",
        hasta: 420,
        vida: None,
        motivo: "MSG_OFFSCREEN: el nativo borra fuera de la vista las cajas 0x1778 (Obj_TickOffscreen); declarado \
                 «Nada se borra fuera de la vista»",
    },
    Corte {
        corrida: "4_1",
        hasta: 1718,
        vida: None,
        motivo: "el jugador muere en el nativo y no en el port: su salud difiere desde el paso 404 (combate)",
    },
    Corte {
        corrida: "4_2",
        hasta: 1576,
        vida: None,
        motivo: "MSG_HURT al objeto de la entidad 83, que solo en el port toca la bala del jugador: su camino \
                 difiere desde el paso 9",
    },
    Corte {
        corrida: "4_3",
        hasta: 790,
        vida: Some((789, 779)),
        motivo: "el jugador muere en el paso 789 en el nativo y en el 779 en el port (su salud difiere desde el 284); \
                 tras la vida nueva, el mundo ya es otro",
    },
    Corte {
        corrida: "5_1",
        hasta: 448,
        vida: None,
        motivo: "MSG_HURT al objeto de la entidad 48: la bala del jugador da en un soldado en el nativo y en el objeto \
                 en el port; el jugador va por otro sitio desde el paso 3",
    },
    Corte {
        corrida: "5_3",
        hasta: 1181,
        vida: Some((1180, 386)),
        motivo: "el jugador muere en el paso 1180 en el nativo y en el 386 en el port (su salud difiere desde el 80)",
    },
    Corte {
        corrida: "5_4",
        hasta: 908,
        vida: Some((907, 653)),
        motivo: "el jugador muere en el paso 907 en el nativo y en el 653 en el port (su salud difiere desde el 108)",
    },
    Corte {
        corrida: "7_1",
        hasta: 859,
        vida: Some((858, 899)),
        motivo: "el jugador muere en el paso 858 en el nativo y en el 899 en el port (su salud difiere desde el 264)",
    },
    Corte {
        corrida: "7_2",
        hasta: 1508,
        vida: None,
        motivo: "el jugador muere en el nativo y no en el port: su salud difiere desde el paso 114 (combate)",
    },
    Corte {
        corrida: "9_2",
        hasta: 427,
        vida: Some((426, 718)),
        motivo: "el jugador muere en el paso 426 en el nativo y en el 718 en el port (su salud difiere desde el 51)",
    },
    Corte {
        corrida: "arma_fija_9_4",
        hasta: 135,
        vida: None,
        motivo: "las entidades 11 y 12 esperan en la cola del nativo (5 soldados vivos como mucho, SpawnQueue_Push) y \
                 el port las crea; declarado «Sin límite de soldados vivos»",
    },
];

/// Cuántos pasos puede ir el port por delante del nativo (o por detrás, si es negativo) en un evento directo: el
/// nativo crea las entidades con la cola (`SpawnQueue_Step` en `Frame_IdleStep`); declarado «Nada depende del
/// tiempo de CPU».
const HOLGURA_DIRECTOS: (i64, i64) = (0, 2);

/// Lo mismo en los de la cola: el nativo corre un mensaje por cada paso libre (`MsgSys_ProcessNextMessage` en
/// `Frame_IdleStep`), así que una ráfaga de cinco acaba cuatro pasos después; y el port los corre en el paso
/// siguiente al que los manda el reloj de los guiones, que en el nativo puede caer antes de la cola del mismo
/// fotograma (un paso).
const HOLGURA_COLA: (i64, i64) = (-1, 4);

/// Compara dos listas de eventos en su orden: lo que llevan y el paso, con la holgura y la diferencia de la vida
/// nueva del corte. Devuelve cuántos cuadran y la primera diferencia.
fn comparar_eventos(
    nat: &[Evento],
    port: &[Evento],
    corte: Option<&Corte>,
    holgura: (i64, i64),
) -> (usize, Option<String>) {
    let hasta = corte.map_or(u32::MAX, |c| c.hasta);
    let esperado = |p: u32| match corte.and_then(|c| c.vida) {
        Some((n, q)) if p >= n => i64::from(p) + i64::from(q) - i64::from(n),
        _ => i64::from(p),
    };
    let hasta_port = if hasta == u32::MAX { i64::MAX } else { esperado(hasta) };
    let nat: Vec<&Evento> = nat.iter().filter(|e| e.paso < hasta).collect();
    let port: Vec<&Evento> = port.iter().filter(|e| i64::from(e.paso) < hasta_port).collect();
    let n = nat.len().min(port.len());
    for k in 0..n {
        let (a, b) = (nat[k], port[k]);
        let d = esperado(a.paso) - i64::from(b.paso);
        if a.clave() != b.clave() || !(holgura.0..=holgura.1).contains(&d) {
            return (
                k,
                Some(format!(
                    "evento {k}: nativo paso {} {:?}, port paso {} {:?}",
                    a.paso,
                    a.clave(),
                    b.paso,
                    b.clave()
                )),
            );
        }
    }
    if nat.len() != port.len() {
        let (quien, ev) = if nat.len() > n {
            ("nativo", nat[n])
        } else {
            ("port", port[n])
        };
        return (
            n,
            Some(format!(
                "evento {n}: solo en el {quien}, paso {} {:?}",
                ev.paso,
                ev.clave()
            )),
        );
    }
    (n, None)
}

/// Los eventos que corren los guiones (`Script_Run`, `Msg_SendMessageDirectly`, `MsgSys_ProcessNextMessage`,
/// `SendMessage`, `QueueMessage`, `MsgEvent_HasReceiver`, los disparadores y la creación de entidades): en cada
/// grabación, la lista de los directos y la de los de la cola, en su orden, frente a las del nativo.
#[test]
fn guiones_eventos() {
    let corridas = vectores("Script_Run");
    let mut fallos = Vec::new();
    for (corrida, d) in &corridas {
        let (nd, nc) = eventos_nativo(d);
        let (pd, pc) = eventos_port(corrida);
        // `ORACULO_EVENTOS`: una carpeta donde escribir las cuatro listas (para mirarlas con un diff).
        if let Some(dir) = std::env::var_os("ORACULO_EVENTOS") {
            let dir = Path::new(&dir);
            for (nombre, l) in [("nd", &nd), ("nc", &nc), ("pd", &pd), ("pc", &pc)] {
                let t: String = l
                    .iter()
                    .map(|e| format!("{} {:?}\n", e.paso, e.clave()))
                    .collect();
                std::fs::write(dir.join(format!("{corrida}.{nombre}.txt")), t).unwrap();
            }
        }
        let corte = CORTES.iter().find(|c| c.corrida == corrida.as_str());
        let (kd, fd) = comparar_eventos(&nd, &pd, corte, HOLGURA_DIRECTOS);
        let (kc, fc) = comparar_eventos(&nc, &pc, corte, HOLGURA_COLA);
        eprintln!(
            "{corrida}: directos {kd} de {} (port {}); cola {kc} de {} (port {})",
            nd.len(),
            pd.len(),
            nc.len(),
            pc.len()
        );
        for f in [fd, fc].into_iter().flatten() {
            eprintln!("  {f}");
            fallos.push(format!("{corrida}: {f}"));
        }
    }
    assert!(fallos.is_empty(), "{} diferencias", fallos.len());
}
