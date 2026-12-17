p='T1.md'; s=open(p,encoding='utf-8').read()
i=s.index('Los registros están en ')
j=s.index('\n',i)
s=s[:i]+'Los registros están en `oraculo_moh\t1\verif_final\`.'+s[j:]
open(p,'w',encoding='utf-8').write(s)
