import numpy as np, math, json
from scipy import ndimage
import os
S=os.environ.get("ROOM_OUT", "/tmp/laser_room/")
d=np.load(S+"occ2.npz"); occ,xs,ys,zs=d["occ"],d["xs"],d["ys"],d["zs"]; H=0.5
free=~ndimage.binary_dilation(occ>0,iterations=1)
x0,y0,z0=xs[0]-H/2,ys[0]-H/2,zs[0]-H/2
def ok(p):
    i,j,k=int((p[0]-x0)/H),int((p[1]-y0)/H),int((p[2]-z0)/H)
    return 0<=i<occ.shape[0] and 0<=j<occ.shape[1] and 0<=k<occ.shape[2] and free[i,j,k]
c=np.array([4.5,29.15,9.25]); az,el=math.radians(326.25),math.radians(20)
dv=np.array([math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)])
up=np.array([0,0,1.0]); u=np.cross(up,dv); u/=np.linalg.norm(u); v=np.cross(dv,u)
HW,HL=8.0,16.0
def in_head(p):
    q=p-c; return abs(q@dv)<=HL/2+0.3 and abs(q@u)<=HW/2+0.3 and abs(q@v)<=HW/2+0.3
pp=c+dv*(HL/2-3.0)            # pulley plane: the prism rings, 3 mm in from the head's front face
res=[]
for ang in range(0,360,15):
    a=math.radians(ang); perp=math.cos(a)*u+math.sin(a)*v
    for s in (8.5,10,12,14,16):
        m0=pp+perp*s                     # motor pulley centre
        good=True
        for t in np.linspace(0,22,23):   # motor Ø6 body + shaft, back from the pulley plane
            for ph in np.linspace(0,2*math.pi,12,endpoint=False):
                for rr in (0,1.5,3.3):
                    p=m0-dv*t+rr*(math.cos(ph)*u+math.sin(ph)*v)
                    if in_head(p) or not ok(p): good=False;break
                if not good:break
            if not good:break
        if not good: continue
        for f in np.linspace(0,1,25):    # belt: the band between the Ø4 pulley and the Ø9 prism ring, 1.5 wide
            for side in (-1,1):
                n=np.cross(dv,perp)
                p=pp+perp*(s*f)+n*side*(2.0+(4.5-2.0)*(1-f))
                for w in (-0.75,0,0.75):
                    q=p+dv*w
                    if (not in_head(q)) and not ok(q): good=False;break
                if not good:break
            if not good:break
        if good: res.append((ang,s,(m0-dv*11).round(1).tolist()))
print(len(res),"motor positions fit with a clear belt run"); 
for r in res[:40]: print(r)
json.dump(res,open(S+"motor_fits.json","w"))
# vertical motor standing on the main board (z 0.5..22.5), its pulley level with the prism rings, a twisted O-ring belt
ring=pp
res2=[]
for X in np.arange(-14,15,1.0):
    for Y in np.arange(24,49,1.0):
        good=True
        for t in np.linspace(0.6,22.5,23):
            for ph in np.linspace(0,2*math.pi,12,endpoint=False):
                for rr in (0,1.5,3.3):
                    p=np.array([X+rr*math.cos(ph),Y+rr*math.sin(ph),t])
                    if in_head(p) or not ok(p): good=False;break
                if not good:break
            if not good:break
        if not good: continue
        pul=np.array([X,Y,ring[2]])
        if pul[2]>22.5: continue
        L=np.linalg.norm(pul-ring)
        if L<7 or L>25: continue
        for f in np.linspace(0,1,40):
            q=ring+(pul-ring)*f
            for side in (-1,1):
                n=np.cross(pul-ring,[0,0,1.0]); n/=np.linalg.norm(n)
                for w in (side*2.5,):
                    qq=q+n*w*(1-f)+n*side*1.5*f
                    if (not in_head(qq)) and not ok(qq): good=False;break
                if not good:break
            if not good:break
        if good: res2.append((float(X),float(Y),round(float(L),1)))
print(len(res2),"vertical motor spots with a clear belt run; nearest:", sorted(res2,key=lambda r:r[2])[:8])
json.dump(res2,open(S+"motor_vert.json","w"))
