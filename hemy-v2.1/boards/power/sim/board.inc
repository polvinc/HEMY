* The board, as in power.kicad_sch: check.py compares the values with the schematic.
* Pins: IN+ and ground of the battery side, SADDLE+, MOUNT+, CONTACT and LAMP+ of the button. X1 X2 = fuses used, T1 T2 = junctions above the case.
.subckt BOARD IN SADDLE MOUNT CONTACT LAMP X1 X2 T1 T2 DV1=0 DV5={DV1} DV2=0 RX=0 RX5={RX} R1=470 BV=22.1 C1=2.2u C2=220n TO=8u RF2=33.75m I2T2=9.4
XQ1   IN  G1 VP T1 PFET DV={DV1} RX={RX}
XQ5   IN  G1 VP T5 PFET DV={DV5} RX={RX5}
R1    G1  0  {R1}
D2    G1  VP Z12
XD1   VP  0  TVS BV={BV}
XF1   VP  SADDLE X1 FUSE RC=7.42m I2T=93 TO={TO}
XF2   VP  VF2 X2 FUSE RC={RF2} I2T={I2T2} TO={TO}
XQ2   MOUNT G2 VF2 T2 PFET DV={DV2} RX={RX}
R2    VP  CONTACT 10k
R3    CONTACT G2 10k
C1    VF2 G2 {C1}
C2    MOUNT G2 {C2}
D3    G2  VF2 Z12
R4    MOUNT LAMP 10k
R5    VF2 B3  10k
Q3    C3  B3  VP PNP3906
R6    C3  B4  10k
Q4    G2  B4  CONTACT NPN3904
.ends
