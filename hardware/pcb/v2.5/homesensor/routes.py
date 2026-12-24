# Tracks, vias and ground areas. Read by build.py. Same axes: u to the right, v up.
def track(net, pts, w=0.25, layer=F_Cu):
    for a, b in zip(pts, pts[1:]):
        t = pcbnew.PCB_TRACK(board); t.SetStart(K(*a)); t.SetEnd(K(*b))
        t.SetWidth(mm(w)); t.SetLayer(layer); t.SetNet(NETS[net]); board.Add(t)


def via(net, u, v):
    x = pcbnew.PCB_VIA(board); x.SetPosition(K(u, v)); x.SetWidth(mm(0.6)); x.SetDrill(mm(0.3)); x.SetNet(NETS[net]); board.Add(x)


# light received: collector of the sensor -> pull-up -> input of the buffer
track("SENSE", [(8.6, 6.1), (4.66, 6.1)], 0.2)
track("SENSE", [(8.6, 5.0), (8.6, 4.8), (7.7, 3.9), (7.25, 3.45), (6.78, 3.45)])
# output of the buffer -> R4 (indicator), and underneath -> R3 (to the cable)
track("BUF", [(6.94, 5.15), (6.94, 4.35), (3.35, 4.35), (3.35, 3.05), (2.9, 2.6), (2.42, 2.6)])
track("BUF", [(3.35, 3.05), (3.35, 1.9)])
via("BUF", 3.35, 1.9); via("BUF", 12.4, 1.9)
track("BUF", [(3.35, 1.9), (3.65, 1.6), (11.9, 1.6), (12.2, 1.9), (12.4, 1.9)], 0.25, B_Cu)
track("BUF", [(12.4, 1.9), (12.93, 1.37), (12.93, 0.9)])
track("IND_A", [(0.78, 2.6), (0.81, 0.95)])
track("OUT", [(14.58, 0.9), (18.5, 0.9)])
# infrared emitter
track("LED_A", [(5.83, 0.8), (8.6, 0.8)])
# 5 V: short tracks on top, trunk underneath
track("+5V", [(20.5, 1.1), (20.5, 2.5)], 0.4)
track("+5V", [(4.0, 3.45), (5.12, 3.45)], 0.4)
track("+5V", [(4.0, 3.45), (4.18, 3.0), (4.18, 0.8)], 0.3)
track("+5V", [(4.18, 2.15), (4.72, 2.15)], 0.3)
track("+5V", [(6.94, 7.05), (6.94, 7.95)], 0.4)
via("+5V", 20.5, 2.5); via("+5V", 4.0, 3.45); via("+5V", 6.94, 7.95)
track("+5V", [(20.5, 2.5), (19.9, 3.1), (4.35, 3.1), (4.0, 3.45)], 0.4, B_Cu)
track("+5V", [(6.94, 3.1), (6.94, 7.95)], 0.4, B_Cu)
# ground stitching
for u, v in ((3.25, 0.75), (10.0, 0.9), (10.0, 5.5), (12.0, 3.95), (16.4, 2.3), (5.0, 7.9), (10.0, 7.8), (18.8, 4.6), (23.3, 2.6), (6.6, 2.4), (17.5, 7.6)):
    via("GND", u, v)


def zone(layer):
    z = pcbnew.ZONE(board); z.SetLayer(layer); z.SetNet(NETS["GND"])
    o = z.Outline(); o.NewOutline()
    for u, v in ((0.3, 0.3), (W - 0.3, 0.3), (W - 0.3, 7.9), (18.4, 7.9), (18.4, 8.3), (5.6, 8.3), (5.6, 7.9), (0.3, 7.9)): o.Append(K(u, v))
    z.SetLocalClearance(mm(0.2)); z.SetMinThickness(mm(0.2)); z.SetThermalReliefGap(mm(0.2)); z.SetThermalReliefSpokeWidth(mm(0.3))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL); board.Add(z)


zone(F_Cu); zone(B_Cu)
