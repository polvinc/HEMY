#!/usr/bin/env python3
"""LEO passes over a site at 48 N during one year; what an alt-az mount limited in azimuth speed can follow.
Orbits: mean elements of CelesTrak (web/celestrak/amateur.csv, 27 Dec 2026) + J2 secular drift. Not SGP4: good for statistics
over a year (heights, speeds, number of passes), not to predict one pass. Standard library + numpy.
  python3 passes.py            -> passes.json and a table on the screen"""
import csv, json, math, os, sys
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
MU,RE,J2,WE=398600.4418,6378.137,1.08262668e-3,7.2921158553e-5
LAT,LON=math.radians(48.0),math.radians(2.0)
D2R=math.pi/180
VMAX,ACC=2.0,0.8            # deg/s, deg/s2: Config.h SLEW_RATE_BASE_DESIRED 2.0, SLEW_ACCELERATION_DIST 2.5 -> 2.5 s to 2 deg/s
SATS={'ISS (ZARYA)':'ISS','SAUDISAT 1C (SO-50)':'SO-50','FUNCUBE-1 (AO-73)':'AO-73','RADFXSAT (FOX-1B)':'AO-91','DIWATA-2B':'PO-101',
      'JY1SAT (JO-97)':'JO-97','ASRTU-1 (AO-123)':'AO-123','RS-44 & BREEZE-KM R/B':'RS-44','JAS-2 (FO-29)':'FO-29'}
YEAR=365.0
def elements():
    out={}
    for r in csv.DictReader(open(HERE+'/web/celestrak/amateur.csv')):
        if r['OBJECT_NAME'] in SATS:
            n=float(r['MEAN_MOTION'])*2*math.pi/86400
            out[SATS[r['OBJECT_NAME']]]=dict(n=n,a=(MU/n**2)**(1/3),e=float(r['ECCENTRICITY']),i=float(r['INCLINATION'])*D2R,
                O=float(r['RA_OF_ASC_NODE'])*D2R,w=float(r['ARG_OF_PERICENTER'])*D2R,M=float(r['MEAN_ANOMALY'])*D2R)
    return out
def enu(el,t):
    """east, north, up of the satellite seen from the site, km"""
    a,e,i,n=el['a'],el['e'],el['i'],el['n']; p=a*(1-e*e); k=1.5*J2*(RE/p)**2*n
    O=el['O']-k*math.cos(i)*t; w=el['w']+k*(2-2.5*math.sin(i)**2)*t; M=el['M']+n*t
    E=M+e*np.sin(M)*(1+e*np.cos(M))
    for _ in range(3): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(math.sqrt(1+e)*np.sin(E/2),math.sqrt(1-e)*np.cos(E/2)); r=a*(1-e*np.cos(E)); u=nu+w
    x=r*(np.cos(O)*np.cos(u)-np.sin(O)*np.sin(u)*math.cos(i)); y=r*(np.sin(O)*np.cos(u)+np.cos(O)*np.sin(u)*math.cos(i)); z=r*np.sin(u)*math.sin(i)
    th=1.7+WE*t+LON    # any sidereal angle at t=0
    X=x*np.cos(th)+y*np.sin(th); Y=-x*np.sin(th)+y*np.cos(th)      # meridian frame of the site
    f=1/298.257; C=1/math.sqrt(1-(2*f-f*f)*math.sin(LAT)**2); xs=RE*C*math.cos(LAT); zs=RE*C*(1-f)**2*math.sin(LAT)
    dx,dz=X-xs,z-zs
    return Y,-math.sin(LAT)*dx+math.cos(LAT)*dz,math.cos(LAT)*dx+math.sin(LAT)*dz
def azel(E,N,U): return np.degrees(np.unwrap(np.arctan2(E,N))),np.degrees(np.arctan2(U,np.hypot(E,N)))
def ang(a1,e1,a2,e2):
    a1,e1,a2,e2=[np.radians(q) for q in(a1,e1,a2,e2)]
    return np.degrees(np.arccos(np.clip(np.sin(e1)*np.sin(e2)+np.cos(e1)*np.cos(e2)*np.cos(a1-a2),-1,1)))
def follow(ref,dt,v=VMAX,acc=ACC,k=1.2):
    """axis with limited speed and acceleration that follows ref (position loop + speed of the reference)"""
    ff=np.gradient(ref,dt); x=np.empty_like(ref); p=ref[0]; s=float(np.clip(ff[0],-v,v))
    for i in range(len(ref)):
        x[i]=p; er=ref[i]-p
        c=ff[i]+math.copysign(min(k*abs(er),math.sqrt(2*acc*0.8*abs(er))),er); c=max(-v,min(v,c)); s+=max(-acc*dt,min(acc*dt,c-s)); p+=s*dt
    return x
def ahead(t,az,v,shift=0):
    """reference that turns at speed v around the culmination and joins the true azimuth before and after: known before the pass starts"""
    r=np.abs(np.gradient(az,t))
    if r.max()<=v: return az
    c=int(np.argmax(r)); sg=np.sign(az[-1]-az[0]) or 1; line=az[c]+sg*v*(t-t[c])+sg*v*shift*(t[1]-t[0]); d=(line-az)*sg      # before c the line is ahead (d>0)
    i=c
    while i>0 and not(d[i]>=0 and d[i-1]<0): i-=1
    j=c
    while j<len(t)-1 and not(d[j]<=0 and d[j+1]>0): j+=1
    out=az.copy(); out[i:j+1]=line[i:j+1]
    if i==0: out[:c]=np.minimum(line[:c]*sg,1e9)*sg
    return out
def loss(th,hpbw): return 12*(th/hpbw)**2
def one(el,t0,t1,dt=0.25,lead=30):
    t=np.arange(t0-lead,t1+lead,dt); E,N,U=enu(el,t); az,h=azel(E,N,U); up=(t>=t0)&(t<=t1)
    ra=np.gradient(az,dt); rh=np.gradient(h,dt); aa=np.gradient(ra,dt)
    P=dict(elmax=float(h.max()),dur=float(t1-t0),vaz=float(np.abs(ra).max()),vel=float(np.abs(rh).max()),aaz=float(np.abs(aa).max()),
           over=float((np.abs(ra)>VMAX).sum()*dt),azs=float(az[up][0]),aze=float(az[up][-1]),azmax=float(az[up].max()),azmin=float(az[up].min()))
    if P['vaz']>VMAX*0.9:
        best=None
        for sh in(range(-12,13,2) if P['elmax']>70 else (0,)):       # the turn may start a little sooner or later: keep the smallest error
            x=follow(ahead(t,az,VMAX*0.97,sh/dt),dt); m=ang(x,h,az,h)[up].max()
            if best is None or m<best[0]: best=(m,x)
        for nm,x in(('late',follow(az,dt)),('ahead',best[1])):
            er=ang(x,h,az,h)[up]; P[nm]=dict(err=float(er.max()),t5=float((er>5).sum()*dt),
                **{'db%d'%b:float(loss(er.max(),b)) for b in(60,42,30)},**{'t1db%d'%b:float((loss(er,b)>1).sum()*dt) for b in(60,42,30)})
    # equatorial: axis 1 on the celestial pole
    e,n,u=[q[up]/np.sqrt(E[up]**2+N[up]**2+U[up]**2) for q in(E,N,U)]
    X=-math.sin(LAT)*n+math.cos(LAT)*u; Z=math.cos(LAT)*n+math.sin(LAT)*u
    ha=np.degrees(np.unwrap(np.arctan2(-e,X))); P['vra']=float(np.abs(np.gradient(ha,dt)).max()); P['vde']=float(np.abs(np.gradient(np.degrees(np.arcsin(Z)),dt)).max()); P['dha']=float(ha.max()-ha.min())
    return P
def year(el):
    dt=20.0; t=np.arange(0,YEAR*86400,dt); E,N,U=enu(el,t); h=np.arctan2(U,np.hypot(E,N)); up=h>0
    s=np.flatnonzero(up[1:]&~up[:-1])+1; e=np.flatnonzero(~up[1:]&up[:-1]); e=e[e>=s[0]]; s=s[:len(e)]
    return [one(el,t[a]-dt/2,t[b]+dt/2) for a,b in zip(s,e) if b-a>=3]
def main():
    R={}
    for nm,el in elements().items():
        P=[p for p in year(el) if p['elmax']>=5]; R[nm]=P; n=len(P)
        q=lambda f:sum(1 for p in P if f(p)); hi=[p for p in P if 'ahead' in p and p['over']>0]
        print('%-7s h=%5.0f km i=%5.1f  passes/yr(>5deg) %4d  >30: %4d >60: %3d >80: %3d | vaz>2: %3d (%4.1f%%), mean %4.1f s, max %4.1f s | el speed max %.2f'%(nm,el['a']-6371,el['i']/D2R,n,q(lambda p:p['elmax']>30),q(lambda p:p['elmax']>60),q(lambda p:p['elmax']>80),len(hi),100*len(hi)/n,np.mean([p['over'] for p in hi]) if hi else 0,max([p['over'] for p in hi],default=0),max(p['vel'] for p in P)))
        for k in('late','ahead'):
            if hi: print('        %-5s err: median %4.1f  max %5.1f deg | loss max 60deg %.2f dB, 42deg %.2f dB, 30deg %.2f dB | passes with loss>1dB: 60: %d 42: %d (mean %.0f s) 30: %d (mean %.0f s) | s/yr >1 dB: 60: %.0f 42: %.0f 30: %.0f'%(k,np.median([p[k]['err'] for p in hi]),max(p[k]['err'] for p in hi),*[max(p[k]['db%d'%b] for p in hi) for b in(60,42,30)],
                sum(p[k]['db60']>1 for p in hi),sum(p[k]['db42']>1 for p in hi),np.mean([p[k]['t1db42'] for p in hi if p[k]['db42']>1] or [0]),sum(p[k]['db30']>1 for p in hi),np.mean([p[k]['t1db30'] for p in hi if p[k]['db30']>1] or [0]),*[sum(p[k]['t1db%d'%b] for p in hi) for b in(60,42,30)]))
        for a,b in((60,70),(70,80),(80,85),(85,90.1)):
            G=[p for p in hi if a<=p['elmax']<b]
            if G: print('        top %2d-%2d: %3d passes | late: err max %4.1f, loss 60/42/30deg %.1f/%.1f/%.1f dB | ahead: err max %4.1f, loss %.1f/%.1f/%.1f dB | over the top (el 0-180): err <= %.0f deg'%(a,b,len(G),*[f for k in('late','ahead') for f in(max(p[k]['err'] for p in G),*[max(p[k]['db%d'%q] for p in G) for q in(60,42,30)])],90-a))
        def wind(lo,hi_): return sum(1 for p in P if not any(p['azmin']+360*k>=lo and p['azmax']+360*k<=hi_ for k in(-2,-1,0,1,2)))
        print('        azimuth travel max %.0f deg; passes that need an unwinding on the way: stop at south +-180: %.1f%%; stop at north 0-360: %.1f%%; +-225 (450 deg): %.1f%%; 0-450: %.1f%%; +-270 (540 deg): %.1f%%'%(max(p['azmax']-p['azmin'] for p in P),*[100*wind(*w)/n for w in((-180,180),(0,360),(-225,225),(0,450),(-270,270))]))
        print('        equatorial: RA speed >2 deg/s in %d passes (%.1f%%), DEC speed max %.2f; RA travel >180: %d'%(q(lambda p:p['vra']>2),100*q(lambda p:p['vra']>2)/n,max(p['vde'] for p in P),q(lambda p:p['dha']>180)))
    json.dump(R,open(HERE+'/passes.json','w'))
if __name__=='__main__': main()
