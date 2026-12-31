* What stands around the board: battery, cable, saddle, mount, push button. Each case (*.cir) gives the voltages of the nodes
* bat (battery) and press, shm, shs (1 = button pressed, MOUNT shorted, SADDLE shorted).
.param VB=14.4 LB=2.2u RB=60m RLB=400 CMNT=464u IM=0.3 IS=0 DV1=0 DV5=0 DV2=0 RX=0 RX5=0 R1=470 BV=22.1 C1=2.2u C2=0.22u TO=8u RF2=33.75m I2T2=9.4 RSH=10m CSAD=1n
* 1.5 m of 14 AWG, the 15 A fuses F0 and F3, the wires through the RA axis, the inside of the battery
Lb   bat  b1  {LB}
Rb   b1   in  {RB}
Rlb  bat  b1  {RLB}
Xb   in sad mnt con lamp x1 x2 t1 t2 BOARD DV1={DV1} DV5={DV5} DV2={DV2} RX={RX} RX5={RX5} R1={R1} BV={BV} C1={C1} C2={C2} TO={TO} RF2={RF2} I2T2={I2T2}
* saddle: wires and load
Ls   sad  s1  0.5u
Rls  sad  s1  50
Rs1  s1   s2  13m
Bs   s2   0   I = {IS}*0.5*(1+tanh(4*(V(s2)-5)))
Rs2  s2   0   100k
Rcs  s2   sc  0.1
Cs   sc   0   {CSAD}
Shs  s2   ss  shs 0 SHORT
Rss  ss   0   10m
* mount: wires, 464 uF behind 0.11 ohm, electronics that take IM above 5 V
Lm   mnt  m1  0.4u
Rlm  mnt  m1  50
Rm1  m1   m2  30m
Rc   m2   mc  0.11
Cm   mc   0   {CMNT}
Bm   m2   0   I = {IM}*0.5*(1+tanh(4*(V(m2)-5)))
Shm  m2   ms  shm 0 SHORT
Rsh  ms   0   {RSH}
* push button and its lamp
Vcon con  cs  0
Sb   cs   0   press 0 CONTACT
Dl   lamp 0   LED
.model SHORT   SW(vt=0.5 vh=0 ron=1m roff=1g)
.model CONTACT SW(vt=0.5 vh=0 ron=50m roff=1g)
.option method=gear reltol=1e-3 abstol=1n vntol=1u itl4=200
