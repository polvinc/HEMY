#!/usr/bin/env python3
"""Run the circuits of this folder with ngspice and compare them with the limits. python3 simulate.py [-v]
PROTOTYPE: simulation only, nothing measured. Needs ngspice (brew install ngspice) and numpy. Under one minute.
models.lib = parts, board.inc = the board, bench.inc = battery, cable, saddle, mount, button; one file per case."""
import os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TMP = tempfile.mkdtemp(); VERBOSE = "-v" in sys.argv
COLS = ["v(bat)", "v(in)", "v(xb.vp)", "v(xb.vf2)", "v(mnt)", "v(sad)", "v(xb.g1)", "v(xb.g2)", "v(con)", "v(lamp)", "v(m1)", "v(x1)", "v(x2)", "v(t1)", "v(t2)", "i(lb)", "i(ls)", "i(lm)", "i(v.xb.xq1.vsd)", "i(v.xb.xq2.vsd)", "i(v.xb.xf1.vm)", "i(v.xb.xf2.vm)", "i(vcon)", "v(xb.c3)", "v(xb.b4)"]
TB = 60.0        # hottest board allowed, C: the junction starts there


def run(case, tag="", **par):
    """one simulation -> dict of arrays, SI units"""
    t = open(os.path.join(HERE, case + ".cir")).read(); bench = open(os.path.join(HERE, "bench.inc")).read(); out = os.path.join(TMP, f"{case}-{tag}.txt")
    for k, v in par.items():
        pat = re.compile(rf"(\.param[^\n]*\b{k}=)[^\s]+"); src = "t" if pat.search(t) else "bench"
        if src == "t": t = pat.sub(rf"\g<1>{v}", t)
        else:
            assert pat.search(bench), (case, k); bench = pat.sub(rf"\g<1>{v}", bench)
    t = t.replace(".include bench.inc", bench)
    for f in ("models.lib", "board.inc"): t = t.replace(f".include {f}", f'.include "{HERE}/{f}"')
    t = t.replace("\n.end\n", f"\n.control\nset wr_singlescale\nset numdgt=8\nrun\nwrdata {out} {' '.join(COLS)}\nquit\n.endc\n.end\n"); cir = os.path.join(TMP, f"{case}-{tag}.cir"); open(cir, "w").write(t)
    p = subprocess.run(["ngspice", "-b", cir], capture_output=True, text=True, timeout=120); txt = p.stdout + p.stderr
    if not os.path.exists(out) or "aborted" in txt or "Timestep too small" in txt: raise SystemExit(f"{case} {tag} {par}: ngspice did not finish\n" + txt[-1500:])
    a = np.loadtxt(out); r = {c: a[:, i + 1] for i, c in enumerate(COLS)}; r["t"] = a[:, 0]
    r["v1"] = r["v(xb.vp)"] - r["v(in)"]; r["v2"] = r["v(xb.vf2)"] - r["v(mnt)"]                    # source minus drain of Q1 and Q2
    r["i1"], r["i2"] = r["i(v.xb.xq1.vsd)"], r["i(v.xb.xq2.vsd)"]; r["p1"], r["p2"] = r["v1"] * r["i1"], r["v2"] * r["i2"]
    r["i(contact)"] = r["i(vcon)"]; r["g1"], r["g2"] = r["v(xb.vp)"] - r["v(xb.g1)"], r["v(xb.vf2)"] - r["v(xb.g2)"]                # - VGS
    return r


def soa(v, tp):
    """limit of the drain current of the IPD90P04P4L-04, case at 25 C, read on figure 3 of its data sheet: lines 100 us and 1 ms. Beyond 1 ms: t^-0.6, our estimate"""
    v = max(v, 2.0); L = lambda P: np.exp(np.interp(np.log(v), np.log([p[0] for p in P]), np.log([p[1] for p in P])))
    a, b = L([(2.3, 360), (5, 360), (28, 65), (40, 33)]), L([(1.9, 270), (8, 60), (40, 2.5)]); derate = (175 - TB) / 150
    if tp <= 1e-4: return a * derate
    if tp <= 1e-3: return a * (b / a) ** np.log10(tp / 1e-4) * derate
    return b * (tp / 1e-3) ** -0.6 * derate


def pulse(r, n, t0, t1=9):
    """energy, peak power, rise of the junction and margin to the SOA of transistor n between two times. The pulse is replaced by a rectangle of the same energy and the same peak power"""
    s = (r["t"] >= t0) & (r["t"] <= t1); t, v, i, p = r["t"][s], r[f"v{n}"][s], r[f"i{n}"][s], np.clip(r[f"p{n}"][s], 0, None); E = np.trapezoid(p, t); k = p.argmax(); tp = E / max(p[k], 1e-9)
    return dict(E=E * 1e3, P=p[k], dT=r[f"v(t{n})"][s].max(), tp=tp * 1e3, soa=soa(v[k], tp) / max(i[k], 1e-3))


bad = []; rows = []
def ok(name, value, unit, limit, good):
    rows.append((name, value, unit, limit, good))
    if not good: bad.append(name)
def below(name, v, unit, lim): ok(name, v, unit, f"< {lim:g}", v < lim)
def above(name, v, unit, lim): ok(name, v, unit, f"> {lim:g}", v > lim)


J = {}
def job(key, case, **par): J[key] = (case, par)
for vb in (10.5, 14.4): job(f"on{vb}", "on", VB=vb)
LOW, HIGH = dict(DV2=0.5, C1="1.9u", C2="180n"), dict(DV2=-0.5, C1="2.42u", C2="242n", RX="0.7m")       # Q2 with its lowest or highest threshold, capacitors at the end of their tolerance
job("onlow", "on", VB=14.4, IM=1.6, **LOW); job("onhigh", "on", VB=10.5, IM=1.6, **HIGH)
for ms in (2, 10, 30, 100, 300):
    for im in (0.05, 1.6): job(f"oo{ms}-{im}", "off_on", TOFF=f"{ms}m", IM=im, **LOW)
for pr in (0, 1): job(f"rev{pr}", "reverse", PR=pr); job(f"plug{pr}", "plug", PR=pr); job(f"plugl{pr}", "plug", PR=pr, **LOW)
job("revx", "reverse", LB="4.4u", RB="25m", RLB="4k"); job("swap", "swap", DV1=0.5, DV5=-0.5); job("swap2", "swap", DV1=0.5, DV5=0.5)
for g in (50, 300):
    for cs, im in (("1n", 0.3), ("1000u", 0.05)): job(f"re{g}-{cs}", "replug", TGAP=f"{g}m", CSAD=cs, IM=im, DV1=0.5, DV5=0.5)
job("relow", "replug", TGAP="50m", LB="4.4u", RB="25m", DV1=0.5, DV5=0.5)
job("plug35", "plug", PR=0, LB="4.4u", RB="25m")
job("smon", "short_mount", RX="0.7m"); job("smpress", "short_mount", TS="0", TP="100m"); job("smpressl", "short_mount", TS="0", TP="100m", DV2=0.5); job("smpressh", "short_mount", TS="0", TP="100m", DV2=-0.5); job("smpress10", "short_mount", TS="0", TP="100m", VB=10.5); job("smplug", "short_mount", TS="0", TP="0")
job("smfast", "short_mount", TO="1u"); job("ssfast", "short_saddle", TO="1u")
for a, rf, it in ((5, "17.75m", 25), (10, "7.42m", 93)): job(f"wrong{a}", "short_mount", TS="0", TP="100m", RF2=rf, I2T2=it); job(f"wron{a}", "short_mount", RX="0.7m", RF2=rf, I2T2=it)      # a fuse of 5 or 10 A at the place of F2
for o in (0.3, 0.6, 1, 2): job(f"sm{o}", "short_mount", TS="0", TP="100m", RSH=o)
for pr in (0, 1): job(f"nf{pr}", "no_fuse", PR=pr, VB=12, RF2="100meg", IM=0, CMNT="1p")
job("ss", "short_saddle", RX5="1.5m")                                                                  # Q1 takes 6 parts of the current, Q5 takes 4
job("ssh", "short_saddle", RX="0.7m", RX5="2.2m", DV1=-0.5, DV5=-0.5); job("ss10", "short_saddle", RX="0.7m", RX5="2.2m", DV1=-0.5, DV5=-0.5, VB=10.5); job("ss1", "short_saddle", RX="0.7m", RX5=1e6)      # the last one: Q5 forgotten, or badly soldered
job("step", "load_step", RX="0.7m"); job("off", "off", IM=1.6); job("offbare", "off", IM=1.6, CMNT="1u")
for k in ("SCL", "SLG", "SCG"): job(k, "button_wires", **{k: 1})
with ThreadPoolExecutor(os.cpu_count()) as ex: R = dict(zip(J, ex.map(lambda k: run(J[k][0], k, **J[k][1]), J)))


def at(r, key, t): return float(np.interp(t, r["t"], r[key]))
def peak(r, key, t0=0, t1=9): s = (r["t"] >= t0) & (r["t"] <= t1); return float(np.abs(r[key][s]).max())


print("PROTOTYPE: simulation only, nothing measured. Models: ours, from data sheets.\n")
for k, t in (("on10.5", "10.5 V"), ("on14.4", "14.4 V"), ("onhigh", "10.5 V, 1.6 A, high threshold"), ("onlow", "14.4 V, 1.6 A, low threshold")):
    r = R[k]; q = pulse(r, 2, 0.06); vb = at(r, "v(bat)", .19)
    below(f"1 on, {t}: peak current through Q2", peak(r, "i2", .06), "A", 5); above(f"1 on, {t}: margin to the SOA of Q2", q["soa"], "x", 2)
    below(f"1 on, {t}: drop IN to MOUNT after 0.1 s", (vb - at(r, "v(mnt)", .16)) * 1e3, "mV", 250); above(f"1 on, {t}: gate of Q2, volts", at(r, "g2", .19), "V", 9)
    s = r["t"] > .061; c = r["i(contact)"][s] * 1e3; above(f"1 on, {t}: current through the contact, lowest", c.min(), "mA", 0.3); below(f"1 on, {t}: the same, highest", c.max(), "mA", 5)
r = R["on14.4"]; print(f"     14.4 V: MOUNT is up {1e3 * (r['t'][np.argmax(r['v(mnt)'] > 14.0)] - .06):.1f} ms after the button; energy in Q2 {pulse(r, 2, .06)['E']:.0f} mJ, junction +{pulse(r, 2, .06)['dT']:.0f} K")
w = [k for k in R if k.startswith("oo")]; pk = {k: peak(R[k], "i2", .2) for k in w}; k = max(pk, key=pk.get); below(f"2 off and on again after 2 to 300 ms, worst ({k[2:]}): peak current", pk[k], "A", 5); above("2 the same: margin to the SOA of Q2", min(pulse(R[k], 2, .2)["soa"] for k in w), "x", 2)
for pr in (0, 1):
    r = R[f"rev{pr}"]; n = f"3 reversed 14.4 V, button {'pressed' if pr else 'released'}"
    below(f"{n}: Q1, highest voltage", peak(r, "v1"), "V", 40); below(f"{n}: current after 20 ms", abs(at(r, "i(lb)", .02)) * 1e3, "mA", 1); above(f"{n}: the electronics of the mount see at least", r["v(m1)"].min(), "V", -0.3); above(f"{n}: SADDLE and MOUNT pads, for 3 us at most", min(r["v(sad)"].min(), r["v(mnt)"].min()), "V", -1.5); below(f"{n}: time below -0.7 V", np.trapezoid((np.minimum(r["v(sad)"], r["v(mnt)"]) < -.7) * 1.0, r["t"]) * 1e6, "us", 3); below(f"{n}: the same after 20 ms", max(0, -min(at(r, "v(sad)", .02), at(r, "v(mnt)", .02))), "V", 0.1)
below("3 reversed, cable of 3 m without losses: Q1, highest voltage", peak(R["revx"], "v1"), "V", 40)
for k in [k for k in R if k[:2] == "re" and k[2] != "v"]:
    r = R[k]; g, cs = (k[2:].split("-") + [""])[:2] if k != "relow" else ("50", ""); n = f"3c pulled out while running, back {g} ms later the wrong way" + (", 1000 uF full in the saddle" if cs == "1000u" else ", cable of 3 m without losses" if k == "relow" else ""); t0 = .149 + float(g) / 1e3; s = r["t"] > t0; q = pulse(r, 1, t0)
    above(f"{n}: the electronics of the mount see at least", r["v(m1)"][s].min(), "V", -0.3); above(f"{n}: SADDLE, for a few us", r["v(sad)"][s].min(), "V", -1.5); below(f"{n}: Q1, highest voltage", peak(r, "v1", t0), "V", 40); below(f"{n}: junction of Q1", TB + q["dT"], "C", 175); print(f"     {n}: {np.abs(r['i(lb)'][s]).max():.0f} A for some us; {r['v(xb.vp)'][s][0]:.1f} V were left behind Q1")
r = R["swap"]; q = pulse(r, 1, .15); below("3b turned round in 1 ms while running: Q1, highest voltage", peak(r, "v1", .1501), "V", 40); below("3b the same: MOUNT below ground", max(0, -r["v(mnt)"].min()), "V", 1); below("3b the same: junction of Q1", TB + q["dT"], "C", 175); print(f"     turned round while running: {peak(r, 'i1', .15):.0f} A for a moment in Q1, {q['E']:.0f} mJ")
for k, t in (("plug0", "released"), ("plug1", "pressed"), ("plugl1", "pressed, low threshold"), ("plug35", "released, cable of 3 m")):
    r = R[k]; n = f"4 hot plug 14.4 V, button {t}"
    below(f"{n}: Q1, highest voltage", peak(r, "v1"), "V", 40); below(f"{n}: Q2, highest voltage", peak(r, "v2"), "V", 40); below(f"{n}: gates", max(peak(r, "g1"), peak(r, "g2")), "V", 16); below(f"{n}: peak current through Q2", peak(r, "i2"), "A", 5)
    if VERBOSE: print(f"     {k}: IN {peak(r, 'v(in)'):.1f} V, behind Q1 {peak(r, 'v(xb.vp)'):.1f} V")
for k, t, t0 in (("smon", "while it runs", .15), ("smpress", "then button pressed", .1), ("smpressl", "then button, low threshold", .1), ("smpressh", "then button, high threshold", .1), ("smpress10", "then button, 10.5 V", .1), ("smplug", "button pressed, then plugged in", 0)):
    r = R[k]; n = f"5 short on MOUNT, {t}"; q = pulse(r, 2, t0); above(f"{n}: F2 blows (part of its I2t)", r["v(x2)"].max(), "", 1); below(f"{n}: junction of Q2", TB + q["dT"], "C", 175)
    below(f"{n}: voltage on Q2", peak(r, "v2", t0), "V", 40); below(f"{n}: behind Q1", peak(r, "v(xb.vp)", t0), "V", 40); above(f"{n}: margin to the SOA of Q2", q["soa"], "x", 1)
    print(f"     {n}: {peak(r, 'i2', t0):.0f} A, F2 opens {1e3 * (r['t'][np.argmax(r['v(x2)'] > 1)] - t0):.1f} ms after, Q2 takes {q['E']:.0f} mJ, peak {q['P']:.0f} W")
for k, t0, t in ((5, .15, "while it runs"), (5, .1, "then button pressed"), (10, .15, "while it runs"), (10, .1, "then button pressed")): r = R[f"wron{'g' if t0 == .1 else ''}{k}"]; q = pulse(r, 2, t0); print(f"     WRONG FUSE, {k} A in F2, short on MOUNT, {t}: it opens {1e3 * (r['t'][np.argmax(r['v(x2)'] > 1)] - t0):.0f} ms after, junction of Q2 {TB + q['dT']:.0f} C, margin to the SOA {q['soa']:.2f} x")
for o in (0.3, 0.6, 1, 2): q = pulse(R[f"sm{o}"], 2, .1); n = f"5 fault of {o} ohm in the mount, then button"; below(f"{n}: junction of Q2", TB + q["dT"], "C", 175); above(f"{n}: margin to the SOA of Q2", q["soa"], "x", 1.5)
for k, t in (("smfast", "MOUNT"), ("ssfast", "SADDLE")): r = R[k]; n = f"5, 6 the same, a fuse that opens 8 times faster, {t}"; below(f"{n}: behind Q1", peak(r, "v(xb.vp)", .15), "V", 40); below(f"{n}: voltage on Q1 and Q2", max(peak(r, "v1", .15), peak(r, "v2", .15)), "V", 40)
for k, t in (("ss", "14.4 V"), ("ssh", "14.4 V, high threshold"), ("ss10", "10.5 V, high threshold"), ("ss1", "14.4 V, Q5 missing")):
    r = R[k]; q = pulse(r, 1, .15); n = f"6 short on SADDLE, {t}"; above(f"{n}: F1 blows (part of its I2t)", r["v(x1)"].max(), "", 1); below(f"{n}: F2 stays good", r["v(x2)"].max(), "", 0.7); below(f"{n}: junction of Q1", TB + q["dT"], "C", 175); below(f"{n}: behind Q1", peak(r, "v(xb.vp)", .15), "V", 40); below(f"{n}: voltage on Q2", peak(r, "v2", .15), "V", 40)
    print(f"     {n}: {peak(r, 'i(ls)', .15):.0f} A, F1 opens {1e3 * (r['t'][np.argmax(r['v(x1)'] > 1)] - .15):.1f} ms after, Q1 takes {q['E']:.0f} mJ, lowest gate voltage {r['g1'][r['t'] > .1501].min():.1f} V")
r = R["step"]; s = (r["t"] > .149); above("7 saddle 0 to 7.5 A in 10 us: MOUNT stays above", r["v(mnt)"][s].min(), "V", 12.5); below("7 back to 0 in 10 us: MOUNT stays below", r["v(mnt)"][s].max(), "V", 16); below("7 the same: highest voltage behind Q1", peak(r, "v(xb.vp)", .149), "V", 26)
for k, t in (("off", "464 uF"), ("offbare", "no capacitor")):
    r = R[k]; q = pulse(r, 2, .2); below(f"8 off with 1.6 A, {t}: junction of Q2", TB + q["dT"], "C", 110); above(f"8 off with 1.6 A, {t}: margin to the SOA of Q2", q["soa"], "x", 2); below(f"8 off with 1.6 A, {t}: MOUNT after 0.3 s", abs(at(r, "v(mnt)", .5)), "V", 5.2)
for k, t in (("SCL", "CONTACT to LAMP+"), ("SLG", "LAMP+ to ground"), ("SCG", "CONTACT to ground")):
    r = R[k]; vf, m, c, l, g = (at(r, q, .19) for q in ("v(xb.vf2)", "v(mnt)", "v(con)", "v(lamp)", "v(xb.g2)")); below(f"9 button wires, {t}: hottest resistor", 1e3 * max((vf - c) ** 2, (m - l) ** 2, (g - c) ** 2) / 1e4, "mW", 60); print(f"     {t}: MOUNT is {'on' if m > 10 else 'off'}, lamp at {l:.1f} V")
a, b = R["nf0"], R["nf1"]; below("10 F2 taken out, button released: MOUNT without a load (the lamp empties it down to 2 V only)", abs(at(a, "v(mnt)", .29)), "V", 2.5); above("10 F2 taken out, button pressed: voltage across R6, the help of F2 works", at(b, "v(xb.c3)", .29) - at(b, "v(xb.b4)", .29), "V", 9)
print(f"     F2 out, 12 V: on R6 {at(b, 'v(xb.c3)', .29):.1f} V and {at(b, 'v(xb.b4)', .29):.2f} V; MOUNT {at(b, 'v(mnt)', .29):.1f} V without a load")
print(); W = max(len(r[0]) for r in rows)
for n, v, u, l, g in rows: print(f"{'ok  ' if g else 'FAIL'} {n:<{W}} {v:8.2f} {u:<2} ({l})")
print(f"\nRESULT: {len(rows) - len(bad)} of {len(rows)} checks good, {len(R)} simulations"); sys.exit(1 if bad else 0)
