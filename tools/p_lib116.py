P='/home/claude/p/www/index.html'
s=open(P,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old)
    assert n==cnt,('count',n,cnt,old[:90])
    s=s.replace(old,new)
def save():
    open(P,'w',encoding='utf-8').write(s)
