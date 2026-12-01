import math, sys, json, numpy as np, collections, itertools
S=__import__("os").environ.get("ROOM_OUT", "/tmp/laser_room/")
HW_, HL_ = 8.0, 16.0
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "search3.py")).read().split("res = []")[0].replace("W, HH, L = [float(v) for v in sys.argv[1:4]]", "W, HH, L = HW_, 8.0, HL_").replace("TH = math.radians(float(sys.argv[4]))", "TH = math.radians(24)"))
def box_pts(c, dv, u, v, n=(9,5,3)):
    return [c+a*dv+b*u+e*v for a in np.linspace(-L/2,L/2,n[0]) for b in np.linspace(-W/2,W/2,n[1]) for e in np.linspace(-HH/2,HH/2,n[2])]
def setup(c, azd, eld):
    az,el=math.radians(azd),math.radians(eld); dv=np.array([math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)]); u,v=frame(dv); return np.array(c),dv,u,v
def fits(c,dv,u,v):
    for q in box_pts(c,dv,u,v):
        i,j,k=cell(q)
        if not inb(i,j,k) or not free_m[i,j,k]: return False
    return True
def safe(c,dv,u,v):
    ex=c+dv*L/2; n=0; spread=[]
    for t in np.linspace(0,TH,5):
        for ph in np.radians(np.arange(0,360,30 if t>0 else 360)):
            r=math.cos(t)*dv+math.sin(t)*(math.cos(ph)*u+math.sin(ph)*v); kd,q=march(ex,r)
            if kd!="coat": return None
            spread.append(q)
    P=np.array(spread); return float(np.max(np.linalg.norm(P-P.mean(0),axis=1)))
def inside(c,dv,u,v,p,m=0.6):
    q=p-c; return abs(q@dv)<=L/2+m and abs(q@u)<=W/2+m and abs(q@v)<=HH/2+m

A,B=[],[]
for x in np.arange(-13,13.1,1.5):
    for y in np.arange(26.5,42,1.5):
        for z in np.arange(4.75,24,1.5):
            for eld in (-10,0,10,20,30):
                for azd in (300,309,315,320.6,326.25,331.9,337.5,343):
                    for side,az_ in (("+x",azd),("-x",(540-azd)%360)):
                        P=setup((x,y,z),az_,eld)
                        if not fits(*P): continue
                        sp=safe(*P)
                        if sp is None: continue
                        (A if side=="+x" else B).append((sp,(x,y,z),az_,eld))
print(len(A),"+x fits,",len(B),"-x fits", flush=True)
A.sort(reverse=True); B.sort(reverse=True)
pairs=[]
for a in A[:300]:
    Pa=setup(*a[1:]); pa=box_pts(*Pa,(17,9,5))
    for b in B[:300]:
        if min(a[0],b[0])<=(pairs[0][0] if pairs else 0) and len(pairs)>50: continue
        Pb=setup(*b[1:])
        if any(inside(*Pb,p) for p in pa): continue
        pairs.append((min(a[0],b[0]),a,b)); pairs.sort(key=lambda t:-t[0]); pairs=pairs[:60]
for p in pairs[:8]: print(round(p[0],1), p[1], p[2])
json.dump([(p[0],[p[1][0],list(p[1][1]),p[1][2],p[1][3]],[p[2][0],list(p[2][1]),p[2][2],p[2][3]]) for p in pairs],open(S+"pairs_any.json","w"))
