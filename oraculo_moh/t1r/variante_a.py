import subprocess,re
def old(path,a,b):
    s=subprocess.run(['git','show','9e3cd07:'+path],capture_output=True,text=True,encoding='utf-8').stdout.splitlines()
    return '\n'.join(s[a-1:b])+'\n'
p='crates/libgte/src/lib.rs'; t=open(p,encoding='utf-8').read()
for f in ['ratan2','raiz12','raiz0']:
    t=t.replace('pub fn %s('%f,'#[allow(dead_code)]\npub fn %s_nuevo('%f,1)
i=t.index('#[cfg(test)]')
t=t[:i]+'// ANTES (9e3cd07)\n'+old(p,63,88)+old(p,106,137)+t[i:]
open(p,'w',encoding='utf-8').write(t)
p='crates/sim/src/gte.rs'; t=open(p,encoding='utf-8').read()
for f in ['rot_yxz','rot_xyz']:
    t=t.replace('pub fn %s('%f,'#[allow(dead_code)]\npub fn %s_nuevo('%f,1)
o=old(p,23,70).replace('pub(crate) fn','pub fn')
t=t+'\n// ANTES (9e3cd07)\n'+o
open(p,'w',encoding='utf-8').write(t)
