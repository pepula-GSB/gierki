import re,numpy as np
def dec(s):
    v=[tuple(map(int,q.split(','))) for q in s.split()]; return np.cumsum(v,axis=0)
def heights():
    R=[]
    for n,l in enumerate(open('raw_h.txt')):
        m=re.match(r'(\d{4})(.*) (\d+)$',l.strip()); v=[int(m[1])]
        for t in re.findall(r'\((-?\d+)\)|([a-z])',m[2]): v.append(v[-1]+(int(t[0]) if t[0] else ord(t[1])-109))
        assert len(v)==53 and sum(v)==int(m[3]),(n,len(v),sum(v),m[3]); R.append(v)
    assert len(R)==53; return np.array(R)/10
def buildings():
    B=[];c=0
    for l in open('raw_b.txt'):
        l=l.strip()
        if l[0]=='#': assert c==int(l[1:]),(len(B),c,l); c=0; continue
        k,r=l.split(' ',1); p=dec(r); c+=int((p[:,0]*3+p[:,1]).sum()); B.append((k,p/10))
    return B
def roads():
    R=[];c=0
    for l in open('raw_r.txt'):
        l=l.strip()
        if l[0]=='#': assert c==int(l[1:]),(c,l); continue
        a,b=l.split('|'); p=dec(b); c+=int((p[:,0]*3+p[:,1]).sum()); f=a.split(';'); R.append((f[0],f[1],p/10))
    return R
def areas():
    A=[]
    for l in open('raw_a.txt'):
        k,b=l.strip().split('|'); p=dec(b); assert (p[0]==p[-1]).all(),(k,p[0],p[-1]); A.append((k,p/10))
    return A
if __name__=='__main__':
    h=heights();print(h.min(),h.max(),h[26,26]);print(len(buildings()),len(roads()),len(areas()))
    for t,n,p in roads():
        if n: print(n,p[0],p[-1], 'min dist0',np.hypot(*p.T).min().round(1))
