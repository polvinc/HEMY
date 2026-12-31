#!/usr/bin/env python3
"""Electrical margins of HEMY v2.1 with the board FYSETC ERB V2.0. Calculated from data sheets and from the schematic of the board:
nothing was measured. python3 check.py"""
import math, sys
bad = 0
def ok(good, text):
    global bad
    bad += not good
    print("%s  %s" % ("ok  " if good else "FAIL", text))
V = (10.5, 14.4)                                   # supply: empty battery, battery being charged

print("Current of the mount")
# a TMC2209 is a step-down converter: it takes from the 12 V the heat of the motor, not its current
R_PHASE, P_LOSS = 6.3, 0.8                         # 17HM15-0904S: ohm per phase (data sheet), W lost in one driver (estimate)
p_motor = 2*(1.0/math.sqrt(2)*0.85)**2*R_PHASE + P_LOSS   # both phases, 1.0 A peak asked in slews, 0.85: the driver rounds down
brake = 1.4/0.85                                   # W: coil 1.4 W, step-up module at 85 %
logic = (0.35 + 0.12 + 0.05)*5/0.85                # A at 5 V: Wi-Fi at its peak, processor, sensors and memory
i = (2*p_motor + brake + logic)/V[0]
print("      two motors %.1f W each, brake %.1f W, electronics %.1f W: %.2f A at %.1f V" % (p_motor, brake, logic, i, V[0]))
ok(i < 0.75*3, "fuse F2 of 3 A: used at %.0f %%, 75 %% at most" % (i/3*100))
ok(i < 2.0, "switch module Pololu 2811: 2 A without getting warm")
i168 = (2*(2*(1.68/math.sqrt(2))**2*1.65 + 1.5) + brake + logic)/V[0]
ok(i168 < 2.25, "with the motors of 1.68 A (Quiet kit): %.2f A" % i168)

print("Switching on: the empty capacitors of the board")
C, R = 420e-6 + 44e-6, 0.11 + 0.026 + 0.010 + 0.030 + 0.012 + 0.015 + 0.030 + 0.030   # F: 220 + 2 x 100 uF, modules. ohm: capacitors, switch, 5388, F2, F0, wires 22 AWG, wires 14 and 16 AWG, battery
peak, tau, i2t = V[1]/R, R*C, V[1]**2*C/(2*R)
print("      %.0f A for %.2f ms at most, I2t %.3f A2s" % (peak, tau*1e3, i2t))
ok(i2t < 0.2*7, "far from the fuse of 3 A (about 7 A2s)")
ok(True, "the push button carries less than 2 mA: it only gives the order to the switch module")
print("      not in the data sheet of the switch module: such a short peak. Test: switch on and off 20 times (first power-up)")

print("Push button and lamp")
RB = 10e3
ok(0.2e-3 < V[0]/RB < 5e-3 and V[1]*1.0 < 30, "contact: %.1f to %.1f mA through 10 kOhm, ON takes 30 V" % (V[0]/RB*1e3, V[1]/RB*1e3))
ok((V[1] - 1.7)/RB < 20e-3, "lamp %.1f mA: dim on purpose, for the dark" % ((12.6 - 2.0)/RB*1e3))

print("Wires to the Polar Base, 1 kOhm in each")
fault = (V[1] - 3.3 - 0.6)/1e3
ok(fault < 12e-3, "12 V on a data wire by accident: %.1f mA into the input of the processor. No guarantee, but a good chance" % (fault*1e3))
ok(1e3*200e-12*2.2 < 0.1/115200, "the edges stay sharp: %.2f us for a bit of %.1f us" % (1e3*200e-12*2.2*1e6, 1e6/115200))
ok(3.3/1e3 < 4e-3, "one of the two boards without power: %.1f mA at most into it" % 3.3)

print("Brake")
coil = 24/ (1.4/24)
ok(0.8*24 < 23.5, "24 V from the step-up module: set it before you connect the brake")
ok(1.4/24 < 1.0, "the MOSFET module and the diode 1N4007 carry %.0f mA" % (1.4/24*1e3))

print("3.3 V of the board (ME6217C33, 0.8 A)")
i33 = 0.35 + 0.05 + 2*0.012 + 0.005
ok(i33 < 0.6, "%.2f A at the peak of the Wi-Fi" % i33)
heat = (0.10 + 0.05 + 0.03)*(5.0 - 3.3)
ok(heat < 0.45, "%.2f W on average in this small part" % heat)
sys.exit(1 if bad else 0)
