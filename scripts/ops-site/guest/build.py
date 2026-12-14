import re,sys,os
R=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(R,'..','..','..'))
t=open(os.path.join(R,'Guest.tpl'),encoding='utf-8').read()
def rep(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(a,c); t=t.replace(a,b)
# remove "not ok" branch
i=t.index('<? if (!ok) { ?>'); j=t.index('<? } else { ?>')
t=t[:i]+t[j+len('<? } else { ?>'):]
rep('<? if (ph) { ?> hdp<? } ?>',' hdp')
rep('<?= nm ?>','')
for v in ['b','k','nm','en','ph']:
    rep('<?!= JSON.stringify(%s) ?>'%v,'__G.%s'%v)
# last closing scriptlet
assert t.count('<? } ?>')==1; t=t.replace('<? } ?>','')
assert '<?' not in t
shim=open(os.path.join(R,'shim.html'),encoding='utf-8').read()
rep('<head>\n','<head>\n'+shim,1)
tail=open(os.path.join(R,'tail.html'),encoding='utf-8').read()
k=t.rindex('</body>'); t=t[:k]+tail+t[k:]
for p in [('guest','s','index.html'),('guest','index.html')]: open(os.path.join(ROOT,*p),'w',encoding='utf-8').write(t)
print(len(t))
