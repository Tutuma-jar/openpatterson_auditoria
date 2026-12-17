import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
old = """            s.push('\\n');
        }
    }
    std::fs::write(archivo, s)"""
assert old in s, 'old'
new = """            s.push('\\n');
        }
        matrices(&mut s, &mut azar, grande);
    }
    std::fs::write(archivo, s)"""
s = s.replace(old, new, 1)
extra = open(sys.argv[2], encoding='utf-8').read()
marca = "type Interpretada = extern"
assert marca in s
s = s.replace(marca, extra + "\n" + marca, 1)
s = s.replace("""/// `--sdk-prueba N:archivo`: N entradas al azar (xorshift desde `semilla`) de las funciones de libgte que tienen
/// equivalente en el port""", """/// `--sdk-prueba N:archivo`: N entradas al azar (xorshift desde `semilla`) de las funciones de libgte que tienen
/// equivalente en el port (desde T1, también las de [`matrices`])""", 1)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
