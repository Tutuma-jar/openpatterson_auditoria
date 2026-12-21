# rep.py: reemplazos exactos que respetan CRLF. Uso desde Python: from rep import rep; rep(ruta, a, b)
def rep(p, a, b, n=1):
    s = open(p, encoding='utf-8', newline='').read()
    crlf = '\r\n' in s
    if crlf:
        a = a.replace('\n', '\r\n'); b = b.replace('\n', '\r\n')
    c = s.count(a)
    if c != n:
        raise SystemExit(f'{p}: {c} veces en vez de {n}:\n{a[:200]}')
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, b))
