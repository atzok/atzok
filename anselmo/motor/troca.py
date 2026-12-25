# from troca import ed; ed(arquivo,[(velho,novo),...]) troca trechos que aparecem uma vez só.
def ed(p,l):
    s=open(p).read()
    for a,b in l:
        assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
    open(p,'w').write(s)
