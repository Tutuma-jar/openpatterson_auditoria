unsafe extern "C" {
    /// `VectorNormal` y `VectorNormalSS` del SLUS transliteradas (`game_800169FC.c` con `parches/slus_dibujo.txt`):
    /// las que corre el juego en el nativo. Su `VectorNormal_Core` recibe los datos en `$t0`-`$t2`, así que el
    /// intérprete no puede entrar en ellas desde aquí.
    fn VectorNormal(a0: u32, a1: u32, a2: u32, a3: u32) -> u32;
    fn VectorNormalSS(a0: u32, a1: u32, a2: u32, a3: u32) -> u32;
}

/// Una MATRIX de libgte (3×3 `s16`, relleno y `t[3]` en `s32`) como 8 palabras.
fn matriz(m: &[i16; 9]) -> [u32; 8] {
    let mut w = [0u32; 8];
    for (k, &e) in m.iter().enumerate() {
        w[k / 2] |= u32::from(e as u16) << (16 * (k % 2));
    }
    w
}

/// Los 9 elementos de una MATRIX en 8 palabras, como `i32`.
fn de_matriz(w: &[u32; 8]) -> Vec<i32> {
    (0..9)
        .map(|k| i32::from((w[k / 2] >> (16 * (k % 2))) as u16 as i16))
        .collect()
}

/// Una línea de la prueba: el nombre y los números de cada parte.
fn escribe(s: &mut String, nombre: &str, partes: &[&[i32]]) {
    use std::fmt::Write as _;
    let _ = write!(s, "{nombre}");
    for p in partes {
        for x in *p {
            let _ = write!(s, " {x}");
        }
    }
    s.push('\n');
}

/// Fase T1: las funciones de matrices y vectores de libgte que el port tiene en entero (`crates/sim/src/gte.rs` y
/// `crates/libgte`). `ApplyRotMatrix` (con la matriz de giro puesta por el `SetRotMatrix` del SLUS),
/// `ApplyMatrixLV`, `MulMatrix2`, `TransposeMatrix` y `RotMatrixX` se interpretan del SLUS; `VectorNormal` y
/// `VectorNormalSS` son las del nativo. Una línea por llamada: nombre, entradas y salidas.
fn matrices(s: &mut String, azar: &mut impl FnMut() -> u32, grande: bool) {
    let mut ent = || -> i16 {
        let x = azar() as i16;
        if grande { x } else { x >> 3 }
    };
    let m: [i16; 9] = std::array::from_fn(|_| ent());
    let m2: [i16; 9] = std::array::from_fn(|_| ent());
    let v: [i16; 4] = [ent(), ent(), ent(), 0];
    let ms: Vec<i32> = m.iter().map(|&x| i32::from(x)).collect();
    let m2s: Vec<i32> = m2.iter().map(|&x| i32::from(x)).collect();
    let vs: Vec<i32> = v[..3].iter().map(|&x| i32::from(x)).collect();
    let mw = matriz(&m);
    // ApplyRotMatrix(SVECTOR *v0, VECTOR *v1), con la matriz de giro del GTE.
    let mut out = [0i32; 4];
    mips::llamar(0x8001_E5EC, &[mw.as_ptr() as u32]);
    mips::llamar(0x8001_556C, &[v.as_ptr() as u32, out.as_mut_ptr() as u32]);
    escribe(s, "ApplyRotMatrix", &[&ms, &vs, &out[..3]]);
    // ApplyMatrixLV(MATRIX *m, VECTOR *v0, VECTOR *v1): el vector en 32 bits.
    let vl: [i32; 4] = if grande {
        [azar() as i32, azar() as i32, azar() as i32, 0]
    } else {
        [(azar() as i32) >> 12, (azar() as i32) >> 12, (azar() as i32) >> 12, 0]
    };
    let mut out = [0i32; 4];
    mips::llamar(
        0x8001_63E8,
        &[mw.as_ptr() as u32, vl.as_ptr() as u32, out.as_mut_ptr() as u32],
    );
    escribe(s, "ApplyMatrixLV", &[&ms, &vl[..3], &out[..3]]);
    // MulMatrix2(MATRIX *m0, MATRIX *m1): m1 = m0 · m1.
    let mut b = matriz(&m2);
    mips::llamar(0x8001_BD08, &[mw.as_ptr() as u32, b.as_mut_ptr() as u32]);
    escribe(s, "MulMatrix2", &[&ms, &m2s, &de_matriz(&b)]);
    // TransposeMatrix(MATRIX *m0, MATRIX *m1).
    let mut b = [0u32; 8];
    mips::llamar(0x8001_BC28, &[mw.as_ptr() as u32, b.as_mut_ptr() as u32]);
    escribe(s, "TransposeMatrix", &[&ms, &de_matriz(&b)]);
    // RotMatrixX(long r, MATRIX *m): m = Rx · m.
    let a = if grande { azar() as i32 } else { (azar() as i32) >> 19 };
    let mut b = matriz(&m2);
    mips::llamar(0x8001_5FC8, &[a as u32, b.as_mut_ptr() as u32]);
    escribe(s, "RotMatrixX", &[&[a], &m2s, &de_matriz(&b)]);
    // VectorNormal(VECTOR *v0, VECTOR *v1) y VectorNormalSS(SVECTOR *v0, SVECTOR *v1). La suma de los cuadrados va
    // con `add`, que en la consola salta si se desborda: las entradas no pasan de 26 000 (3 · 26 000² < 2³¹).
    let k = if grande { 26_000u32 } else { 4_096 };
    let mut c = || (azar() % (2 * k + 1)) as i32 - k as i32;
    let vl: [i32; 4] = [c(), c(), c(), 0];
    let mut out = [0i32; 4];
    let r = unsafe { VectorNormal(vl.as_ptr() as u32, out.as_mut_ptr() as u32, 0, 0) } as i32;
    escribe(s, "VectorNormal", &[&vl[..3], &out[..3], &[r]]);
    let vs: [i16; 4] = [c() as i16, c() as i16, c() as i16, 0];
    let mut out = [0i16; 4];
    unsafe { VectorNormalSS(vs.as_ptr() as u32, out.as_mut_ptr() as u32, 0, 0) };
    let a: Vec<i32> = vs[..3].iter().map(|&x| i32::from(x)).collect();
    let b: Vec<i32> = out[..3].iter().map(|&x| i32::from(x)).collect();
    escribe(s, "VectorNormalSS", &[&a, &b]);
}
