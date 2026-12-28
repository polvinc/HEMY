#!/usr/bin/env python3
"""PROTOTYPE, tried on simulated firmware only: a rotctld-compatible server for a HEMY in ALTAZM mode (OnStepX).
Gpredict, SatDump, Look4Sat, SatNOGS -> TCP 4533 (rotctld protocol) -> this program -> LX200 commands (TCP or serial) -> mount.
It drives the axes by SPEED (:RA :RE :Mw :Me :Mn :Ms, the commands of ASCOM MoveAxis), not by gotos, and starts the fast turn near the zenith early.
  rotctld_onstep.py --mount 192.168.0.1:9999 [--port 4533] [--az-min -180 --az-max 180]
Before: date and time known by the mount, home position given (:hF#), overhead limit 90 (:So90#)."""
import argparse, math, re, socket, socketserver, threading, time
class Link:
    """LX200 over TCP"""
    def __init__(self,host,port): self.s=socket.create_connection((host,port),5); self.s.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); self.l=threading.Lock()
    def send(self,c):
        with self.l: self.s.sendall(c.encode())
    def ask(self,c):
        with self.l:
            self.s.sendall(c.encode()); r=b''
            while not r.endswith(b'#'):
                b=self.s.recv(1)
                if not b: raise OSError('link closed')
                r+=b
        return r[:-1].decode('latin1')
    def one(self,c):
        with self.l: self.s.sendall(c.encode()); return self.s.recv(1).decode('latin1')
class Tracker:
    def __init__(self,link,clock=time.monotonic,azmin=-180,azmax=180,vmax=1.95,acc=0.8,early=True):
        self.L,self.clock,self.lo,self.hi,self.v,self.acc,self.early=link,clock,azmin,azmax,vmax,acc,early
        self.pts=[]; self.az=self.el=0.0; self.target=None; self.last=[None,None]; self.lock=threading.Lock()
    def start(self): self.L.one(':Te#'); self.L.one(':Td#')          # motors on, no star tracking
    def set(self,az,el):
        with self.lock:
            t=self.clock(); el=max(0.0,min(180.0,el)); p=self.pts
            if p and (t-p[-1][0]>10 or abs((az-p[-1][1]+180)%360-180)*math.cos(math.radians(min(el,89.9)))+abs(el-p[-1][2])>15): p.clear()
            if not p or t-p[-1][0]>0.05: p.append((t,az,el))
            self.pts=[q for q in p if t-q[0]<=12]; self.target=(az,el)
    def halt(self):
        with self.lock: self.target=None; self.pts=[]
        self.L.send(':Q#'); self.last=[None,None]
    def branch(self,az):
        """the turn of the azimuth axis (az + 360 k) nearest to where the axis is, inside its limits"""
        c=[az+360*k for k in(-2,-1,0,1,2) if self.lo<=az+360*k<=self.hi]
        return min(c,key=lambda a:abs(a-self.az)) if c else max(self.lo,min(self.hi,self.az))
    def plan(self,t):
        """where to point now, and the speed of that point. In the plane x,y = cot(el).(sin az, cos az), a satellite of constant height goes straight on"""
        P=self.pts; az,el=self.target
        if len(P)<3 or P[-1][0]-P[0][0]<1.5 or el<3 or el>90: return self.branch(az),el,0.0,0.0
        X=[(q[0]-t,math.sin(math.radians(q[1]))/math.tan(math.radians(q[2])),math.cos(math.radians(q[1]))/math.tan(math.radians(q[2]))) for q in P if 1<q[2]<89.99]
        if len(X)<3: return self.branch(az),el,0.0,0.0
        n=len(X); mt=sum(q[0] for q in X)/n; s=sum((q[0]-mt)**2 for q in X); xm,ym=[sum(q[i] for q in X)/n for i in(1,2)]
        vx,vy=[sum((q[0]-mt)*(q[i]) for q in X)/s for i in(1,2)]; x0,y0=xm-vx*mt,ym-vy*mt
        def at(d): x,y=x0+vx*d,y0+vy*d; return math.degrees(math.atan2(x,y)),math.degrees(math.atan2(1,math.hypot(x,y)))
        a0,e0=at(0); a1,e1=at(0.5); ref=self.branch(a0); fa=((a1-a0+180)%360-180)/0.5; fe=(e1-e0)/0.5
        V=math.hypot(vx,vy); dmin=abs(x0*vy-y0*vx)/V if V else 9
        if self.early and V and math.degrees(V/max(dmin,1e-6))>self.v and e0>35:      # the azimuth will have to turn faster than the axis can
            tc=-(x0*vx+y0*vy)/V**2; ac,_=at(tc); sg=1 if (y0*vx-x0*vy)>0 else -1       # sense of rotation, + = clockwise
            c=ref+sg*((sg*(ac-a0))%360) if tc>0 else ref-sg*((sg*(a0-ac))%360)          # azimuth at the top, on the same turn
            line=c-sg*self.v*0.97*tc
            if (line-ref)*sg>0 and tc>0 or (ref-line)*sg>0 and tc<=0: return line,e0,sg*self.v*0.97,fe
        return ref,e0,fa,fe
    def step(self):
        """to call 2 to 5 times a second"""
        self.az=float(self.L.ask(':GX42#')); self.el=float(self.L.ask(':GX43#'))
        with self.lock:
            if self.target is None: return
            za,ze,fa,fe=self.plan(self.clock())
        cmd=''
        for i,(pos,ref,ff,letter,plus,minus,stop) in enumerate(((self.az,za,fa,'A','w','e',':Qe#'),(self.el,ze,fe,'E','n','s',':Qn#'))):
            er=ref-pos; v=ff+math.copysign(min(1.2*abs(er),math.sqrt(2*0.7*self.acc*abs(er))),er); v=max(-self.v,min(self.v,v))
            if abs(v)<0.004 or (abs(er)<0.05 and abs(ff)<0.004):
                if self.last[i] not in(None,0): cmd+=stop
                self.last[i]=0
            else: cmd+=':R%s%.4f#:M%s#'%(letter,abs(v),plus if v>0 else minus); self.last[i]=v
        if cmd: self.L.send(cmd)
def answer(T,line):
    """one line of the rotctld protocol -> text to send back, None to close"""
    ext=line.startswith('+'); w=line.lstrip('+').split()
    if not w: return ''
    c=w[0]
    if c in('P','\\set_pos') and len(w)>=3: T.set(float(w[1].replace(',','.')),float(w[2].replace(',','.'))); return 'RPRT 0\n'
    if c in('p','\\get_pos'): return ('get_pos:\nAzimuth: %.6f\nElevation: %.6f\nRPRT 0\n' if ext else '%.6f\n%.6f\n')%(T.az%360 if T.az<0 else T.az,T.el)
    if c in('S','\\stop'): T.halt(); return 'RPRT 0\n'
    if c in('K','\\park'): T.set(0,0); return 'RPRT 0\n'
    if c in('_','\\get_info'): return 'HEMY OnStepX\n'
    if c=='\\dump_state': return '1\n2\n0.000000\n360.000000\n0.000000\n90.000000\n0\n'
    if c in('q','Q'): return None
    return 'RPRT -4\n'
def main():
    a=argparse.ArgumentParser(); a.add_argument('--mount',required=True); a.add_argument('--port',type=int,default=4533); a.add_argument('--az-min',type=float,default=-180); a.add_argument('--az-max',type=float,default=180); a=a.parse_args()
    h,p=a.mount.rsplit(':',1); T=Tracker(Link(h,int(p)),azmin=a.az_min,azmax=a.az_max); T.start()
    class H(socketserver.StreamRequestHandler):
        def handle(self):
            for l in self.rfile:
                r=answer(T,l.decode('latin1').strip())
                if r is None: return
                self.wfile.write(r.encode())
    class Srv(socketserver.ThreadingTCPServer): allow_reuse_address=True; daemon_threads=True
    threading.Thread(target=Srv(('127.0.0.1',a.port),H).serve_forever,daemon=True).start(); print('rotctld protocol on 127.0.0.1:%d'%a.port)
    while True: T.step(); time.sleep(0.3)
if __name__=='__main__': main()
