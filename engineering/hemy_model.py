#!/usr/bin/env python3
"""Modèle d'ingénierie de la monture HEMY v2 : transmission, couple, raideur,
électronique, suivi et autoguidage.

    python3 engineering/hemy_model.py            # chiffres + figures dans engineering/out/
    python3 engineering/hemy_model.py --no-plots # chiffres seulement

Dépendances : numpy, matplotlib. Chaque paramètre porte son origine :
  [CAO]  mesuré dans hemy-v2.0/step      [CFG]  Config.h du firmware v2.0
  [SCH]  schémas / routage EasyEDA v2.0      [DOC]  README, plan, BOM du dépôt
  [CAT]  fiche constructeur                  [HYP]  hypothèse, à mesurer
  [MES]  mesuré sur la v2.0 de l'auteur
"""
from __future__ import annotations

import argparse
import json
import math
from dataclasses import asdict, dataclass, replace
from pathlib import Path

import numpy as np

G = 9.81
SIDEREAL_DAY = 86164.0905              # s SI
SIDEREAL = 360 * 3600 / SIDEREAL_DAY   # arcsec/s SI
# La simulation de suivi compte en secondes sidérales, comme la table PEC du
# firmware : un tour de générateur d'ondes y vaut exactement 864 entrées.
S_TURN = 86400.0
S_RATE = 15.0                          # arcsec par seconde sidérale
ARCSEC = 180 / math.pi * 3600          # arcsec par rad
OUT = Path(__file__).parent / "out"


@dataclass
class Params:
    # --- Transmission -----------------------------------------------------
    motor_steps: int = 400             # [CAT] 17HM15-0904S, 0,9 deg
    microsteps: int = 64               # [CFG] AXISn_DRIVER_MICROSTEPS
    z_motor: int = 20                  # [CAO]
    z_wave: int = 70                   # [CAO]
    z_brake: int = 16                  # [CAO]
    r_harmonic: float = 100.0          # [CFG] implicite dans STEPS_PER_DEGREE
    cfg_steps_per_deg: float = 24888.889   # [CFG]
    cfg_pec_steps: int = 89600         # [CFG]
    cfg_slew: float = 1.33             # [CFG] deg/s (2,5 avant le 23/12/2026, 2,0 avant le 01/01/2027)
    cfg_accel: float = 1.1             # [CFG] SLEW_ACCELERATION_DIST, deg
    doc_slew: float = 5.0              # [DOC] plan général v2.0

    # --- Moteur et driver ---------------------------------------------------
    hold_torque: float = 0.36          # [CAT] N.m, deux phases à I nominal
    i_rated: float = 0.9               # [CAT] A/phase
    r_phase: float = 6.0               # [CAT] ohm
    l_phase: float = 12e-3             # [CAT] H
    j_rotor: float = 54e-7             # [HYP] kg.m2 (valeur d'un NEMA17 0,9 deg voisin)
    detent: float = 0.012              # [HYP] N.m
    i_peak: float = 1.0                # [CFG] IGOTO=1000 en pointage : crête (le code fait x0,7071 en efficace)
    i_track: float = 0.8               # [CFG] IRUN=800 en suivi et guidage : crête
    pullout_margin: float = 0.7        # [HYP] part utilisable du couple de décrochage

    # --- Réducteur taille 17, rapport 100 ------------------------------------
    t_rated: float = 24.0              # [CAT] CSF-17-100 / Hiwin DSC-17-100
    t_average: float = 39.0            # [CAT]
    t_repeat: float = 54.0             # [CAT]
    t_momentary: float = 108.0         # [CAT]
    k1: float = 1.0e4                  # [CAT] N.m/rad, 0..T1
    k2: float = 1.4e4                  # [CAT] T1..T2
    k3: float = 1.6e4                  # [CAT] au-delà de T2
    t1: float = 3.9                    # [CAT]
    t2: float = 12.0                   # [CAT]
    # Roulement : valeurs des unités à arbre creux Hiwin DSH / SHF-17, par analogie.
    k_moment: float = 15.4e4           # [HYP] N.m/rad, roulement réel du ZXK17 inconnu
    m_allow: float = 124.0             # [HYP] N.m, même analogie
    j_wave: float = 0.079e-4           # [CAT] kg.m2
    eta_harmonic: float = 0.65         # [HYP] basse vitesse, nuit froide
    eta_belt: float = 0.95             # [HYP]
    # Couple d'entraînement inverse. Mesuré sur l'axe DEC, moteur coupé : 3 kg à 0,30 m = 8,8 N.m,
    # moins le moteur (detent x 350 = 4,2). Le catalogue donne 2,8 N.m pour les organes nus et
    # 29 N.m pour une unité fermée à arbre creux et joints (Hiwin DSH-AH, SHF-2UH).
    backdrive: float = 4.6             # [MES] N.m, janvier 2027
    backdrive_high: float = 29.0       # [CAT] N.m, borne haute

    # --- Frein ------------------------------------------------------------
    brake_torque: float = 0.06         # [CAT] SWB-003, frottement statique
    brake_alt_torque: float = 0.32     # [CAT] SWB-004
    ra_hold_measured: float = 58.9     # [MES] N.m, axe AD frein fermé, sans glisser : 10 kg à 0,60 m
    ra_limit: float = 25.0             # [DOC] N.m permis sur l'axe AD

    # --- Géométrie --------------------------------------------------------
    ra_to_saddle: float = 0.0785       # [CAO] axe AD -> plan d'appui Vixen
    bearing_to_dec: float = 0.055      # [CAO] centre du roulement AD -> axe DEC
    mount_moment: float = 0.0707       # [CAO] kg.m, balourd propre de la monture (densités supposées)
    latitude: float = 48.0             # [HYP]

    # --- Électronique --------------------------------------------------------
    r_ilim_k: float = 33.0             # [SCH] R31
    r_vlim_k: float = 240.0            # [SCH] R32
    r_base: float = 4700.0             # [SCH] carte frein R9
    r_pulldown: float = 4700.0         # [SCH] carte frein R7
    r_collector: float = 4700.0        # [SCH] carte frein R8
    vio: float = 3.3                   # [SCH]
    # Le constructeur Telescope (Telescope.cpp:88) met M1_ENA à l'état haut dès ~0,3 s après
    # le départ du processeur ; s'y ajoute la montée de l'alimentation, non mesurée.
    boot_window: float = 0.5           # [HYP] s, frein ouvert et moteur non alimenté

    # --- Erreur périodique : amplitudes (arcsec, demi crête à crête) ------------
    # Le README donne ~+/-10 arcsec au total ; la répartition ci-dessous est supposée.
    pe_wave2: float = 6.0              # [HYP] calé pour que le total fasse ~+/-10 arcsec
    pe_wave1: float = 2.5              # [HYP] voile poulie 70T + accouplement d'Oldham
    pulley_ecc: float = 0.03e-3        # [HYP] m, excentricité pignon moteur 20T
    pe_brake: float = 0.5              # [HYP] galet du frein 16T
    pe_mesh: float = 0.4               # [HYP] engrènement courroie
    pe_micro: float = 0.4              # [HYP] non-linéarité des micropas

    # --- Autoguidage ----------------------------------------------------------
    exposure: float = 2.0              # [HYP] s
    latency: float = 0.5               # [HYP] s
    seeing: float = 0.45               # [HYP] arcsec RMS sur le centroïde pour 2 s, en 1/racine(pose)
    aggressiveness: float = 0.7        # [HYP]
    min_move: float = 0.15             # [HYP] arcsec
    guide_rate: float = 0.5            # [CFG] GR_HALF
    drift: float = 0.0                 # [HYP] arcsec/s, dérive constante (ex. 0.149 si 101:1)


@dataclass
class Payload:
    name: str
    mass: float      # kg
    radius: float    # m, plan d'appui -> centre de gravité
    length: float    # m, pour l'inertie


# Tubes types : masses, centres de gravité et longueurs sont des hypothèses [HYP].
PAYLOADS = [
    Payload("Lunette 80 mm + caméra", 6.0, 0.075, 0.45),
    Payload("Newton 150/750", 9.0, 0.120, 0.70),
    Payload("Schmidt-Cassegrain 11\"", 15.0, 0.180, 0.60),
]


# --------------------------------------------------------------------------
# 1. Transmission
# --------------------------------------------------------------------------
def drivetrain(p: Params) -> dict:
    belt = p.z_wave / p.z_motor
    total = belt * p.r_harmonic
    steps_deg = p.motor_steps * p.microsteps * total / 360
    t_wave = SIDEREAL_DAY / p.r_harmonic
    return {
        "belt_ratio": belt,
        "total_ratio": total,
        "steps_per_deg": steps_deg,
        "arcsec_per_microstep": 3600 / steps_deg,
        "steps_per_sidereal_s": steps_deg / 240,
        "periods_s": {
            "generateur_ondes_1x": t_wave,
            "generateur_ondes_2x": t_wave / 2,
            "pignon_moteur_20T": t_wave / belt,
            "galet_frein_16T": t_wave * p.z_brake / p.z_wave,
            "engrenement_courroie": t_wave / p.z_wave,
            "micropas_4_pas_entiers": t_wave / belt / (p.motor_steps / 4),
        },
        "motor_turns_per_wave_turn": belt,
        "pec_turn_s": p.cfg_pec_steps / (p.cfg_steps_per_deg / 240),
    }


def ratio_check(p: Params) -> dict:
    """Effet d'un réducteur 101:1 piloté comme un 100:1."""
    err = 1 - p.r_harmonic / (p.r_harmonic + 1)
    return {
        "relative_error": err,
        "tracking_drift_arcsec_per_s": SIDEREAL * err,
        "tracking_drift_arcmin_per_h": SIDEREAL * err * 60,
        "error_on_90deg_goto_deg": 90 * err,
        "steps_per_deg_if_101": p.cfg_steps_per_deg * (p.r_harmonic + 1) / p.r_harmonic,
    }


# --------------------------------------------------------------------------
# 2. Couple moteur en vitesse (modèle d-q du moteur pas à pas hybride)
# --------------------------------------------------------------------------
def motor_pullout(p: Params, axis_dps: float, vbus: float, i_peak: float | None = None) -> float:
    """Couple de décrochage idéal (N.m, arbre moteur) à une vitesse d'axe donnée."""
    i_peak = p.i_peak if i_peak is None else i_peak
    pole_pairs = p.motor_steps / 4
    kt = p.hold_torque / (p.i_rated * math.sqrt(2))      # N.m/A crête
    w_mech = math.radians(axis_dps) * p.z_wave / p.z_motor * p.r_harmonic
    we = w_mech * pole_pairs
    lam = kt / pole_pairs
    x, emf = we * p.l_phase, we * lam
    z2 = p.r_phase**2 + x**2
    if (x * i_peak) ** 2 + (p.r_phase * i_peak + emf) ** 2 <= vbus**2:
        return kt * i_peak                                    # limité par le courant
    # Cercle de tension : centre (d0, q0), rayon rv ; cercle de courant : rayon i_peak.
    d0, q0, rv = -emf * x / z2, -emf * p.r_phase / z2, vbus / math.sqrt(z2)
    if d0**2 + (q0 + rv) ** 2 <= i_peak**2:
        return max(0.0, kt * (q0 + rv))                       # limité par la tension seule
    c = math.hypot(d0, q0)
    if c >= i_peak + rv:
        return 0.0
    along = (i_peak**2 - rv**2 + c**2) / (2 * c)
    h = math.sqrt(max(0.0, i_peak**2 - along**2))
    return max(0.0, kt * (along * q0 + h * abs(d0)) / c)      # intersection des deux cercles


def axis_torque(p: Params, axis_dps: float, vbus: float, i_peak: float | None = None) -> float:
    """Couple utilisable en sortie d'axe (N.m), marge de décrochage comprise."""
    return (motor_pullout(p, axis_dps, vbus, i_peak) * p.pullout_margin
            * p.z_wave / p.z_motor * p.r_harmonic * p.eta_belt * p.eta_harmonic)


# --------------------------------------------------------------------------
# 3. Charge et raideur
# --------------------------------------------------------------------------
def load_case(p: Params, pl: Payload) -> dict:
    d = p.ra_to_saddle + pl.radius
    t_eq = (pl.mass * d + p.mount_moment) * G * math.cos(math.radians(p.latitude))
    # Moment de basculement sur le roulement AD : pire orientation, charge à (h, d).
    tilt = pl.mass * G * math.hypot(p.bearing_to_dec, d)
    j_load = pl.mass * d**2 + pl.mass * (pl.length**2 / 12 + (pl.radius * 0.8) ** 2 / 4)
    j_ref = (p.j_rotor * (p.z_wave / p.z_motor * p.r_harmonic) ** 2 + p.j_wave * p.r_harmonic**2)
    # Accélération firmware : vitesse atteinte sur SLEW_ACCELERATION_DIST (cfg_accel).
    acc = math.radians(p.cfg_slew**2 / (2 * p.cfg_accel))
    f_tor = math.sqrt(p.k1 / j_load) / (2 * math.pi)
    # Dérive de torsion quand le couple de gravité varie avec l'angle horaire.
    windup_rate = t_eq * (2 * math.pi / SIDEREAL_DAY) / p.k1 * ARCSEC
    return {
        "arm_m": d, "torque_eq_Nm": t_eq, "tilt_Nm": tilt,
        "tilt_margin": p.m_allow / tilt, "inertia_kgm2": j_load,
        "accel_torque_Nm": (j_load + j_ref) * acc,
        "slew_torque_Nm": t_eq + (j_load + j_ref) * acc,
        "f_torsion_Hz": f_tor, "windup_arcsec_per_min": windup_rate * 60,
        "tilt_arcsec": tilt / p.k_moment * ARCSEC,
    }


def brake(p: Params, torque: float | None = None) -> float:
    """Couple retenu en sortie AD (N.m), sans compter le frottement du réducteur."""
    torque = p.brake_torque if torque is None else torque
    return torque * p.z_wave / p.z_brake * p.r_harmonic


# --------------------------------------------------------------------------
# 4. Électronique
# --------------------------------------------------------------------------
def enable_net(p: Params, r_pullup: float | None) -> dict:
    """État du frein quand le Teensy est en haute impédance (démarrage).

    Carte frein : M1_ENA -R9- base(Q1) -R7- masse ; R8 tire l'entrée DRV103 à 3,3 V.
    Entrée haute = bobine alimentée = frein OUVERT. EN bas = driver TMC actif.
    """
    vbe = 0.65
    if r_pullup is None:
        v_en, ib = 0.0, 0.0
    else:
        i = (p.vio - vbe) / (r_pullup + p.r_base)
        ib = i - vbe / p.r_pulldown
        if ib <= 0:
            ib = 0.0
            i = p.vio / (r_pullup + p.r_base + p.r_pulldown)
        v_en = p.vio - i * r_pullup
    q1_on = ib * 50 > p.vio / p.r_collector          # hfe forcé prudent = 50
    return {"v_enable": v_en, "brake_locked": q1_on, "tmc_disabled": v_en > 0.7 * p.vio,
            "teensy_sink_mA": 0.0 if r_pullup is None else p.vio / r_pullup * 1e3}


def power(p: Params) -> dict:
    ilim = 100 / p.r_ilim_k                           # DPS1135 : I = 100 / R(kohm)
    vovp = 0.1 * p.r_vlim_k + 0.5                     # DPS1135 : V = 0,1 R(kohm) + 0,5
    copper = lambda i: 2 * (i / math.sqrt(2)) ** 2 * p.r_phase
    return {"eFuse_limit_A": ilim, "eFuse_ovp_V": vovp, "margin_at_24V_pct": (vovp / 24 - 1) * 100,
            "motor_copper_run_W": copper(p.i_track), "motor_copper_hold_W": copper(p.i_track / 2),
            "i_rms_run_A": p.i_track / math.sqrt(2)}


def boot_drop(p: Params, pl: Payload, window: float, backdrive: float) -> dict:
    """Rotation AD si le frein s'ouvre pendant `window` s, moteur non alimenté.

    Départ tube à l'horizontale, frottement sec, puis frein refermé (0,06 N.m supposés tenus
    en glissement). Pessimiste : néglige le freinage par les diodes du pont TMC5160.
    """
    ratio = p.z_wave / p.z_motor * p.r_harmonic
    lc = load_case(p, pl)
    friction = backdrive + p.detent * ratio
    j = lc["inertia_kgm2"] + p.j_rotor * ratio**2 + p.j_wave * p.r_harmonic**2
    th = w = t = 0.0
    at_close = None
    while t < 5.0 and math.degrees(th) < 90:
        if t >= window and at_close is None:
            at_close = math.degrees(th)
        hold = friction + (brake(p) if t >= window else 0.0)
        w = max(0.0, w + (lc["torque_eq_Nm"] * math.cos(th) - hold) / j * 1e-3)
        th += w * 1e-3
        t += 1e-3
        if t > window and w == 0.0:
            break
    return {"friction_Nm": round(friction, 1), "gravity_Nm": round(lc["torque_eq_Nm"], 1),
            "deg_when_brake_closes": round(math.degrees(th) if at_close is None else at_close, 1),
            "final_deg": round(math.degrees(th), 1)}


# --------------------------------------------------------------------------
# 5. Suivi, PEC du firmware et autoguidage
# --------------------------------------------------------------------------
class PeriodicError:
    def __init__(self, p: Params, rng: np.random.Generator, belt_ratio: float | None = None):
        belt = p.z_wave / p.z_motor if belt_ratio is None else belt_ratio
        tw = S_TURN / p.r_harmonic
        # Excentricité e du pignon -> e/R sur la poulie 70T -> /R_harmonique en sortie.
        r_wave = p.z_wave * 2e-3 / (2 * math.pi)
        amp_pulley = p.pulley_ecc / r_wave / p.r_harmonic * ARCSEC
        self.terms = [(p.pe_wave2, tw / 2), (p.pe_wave1, tw), (amp_pulley, tw / belt),
                      (p.pe_brake, tw * p.z_brake / p.z_wave), (p.pe_mesh, tw / p.z_wave),
                      (p.pe_micro, tw / belt / (p.motor_steps / 4))]
        self.amp_pulley = amp_pulley
        self.phase = rng.uniform(0, 2 * math.pi, len(self.terms))

    def __call__(self, t, slow_only: bool = False):
        """slow_only : composantes de plus de 60 s, les seules qu'une table PEC corrige bien."""
        return sum(a * np.sin(2 * np.pi * t / T + ph) for (a, T), ph in zip(self.terms, self.phase)
                   if T > 60 or not slow_only)


def pec_cleanup(buf: np.ndarray) -> np.ndarray:
    """Portage de Pec::cleanup() : passe-bas entier puis annulation de la dérive."""
    n = len(buf)
    b = buf.astype(int).copy()
    lround = lambda x: int(math.floor(abs(x) + 0.5) * (1 if x >= 0 else -1))
    for s in range(3, n + 3):
        i = int(b[s % n])
        j1, j4, j9, j17 = lround(i * .01), lround(i * .04), lround(i * .09), lround(i * .17)
        for off, v in ((-4, j1), (-3, j4), (-2, j9), (-1, j17), (1, j17), (2, j9), (3, j4), (4, j1)):
            b[(s + off) % n] += v
        b[s % n] -= 2 * (j1 + j4 + j9 + j17)
    ccf = b.sum() / n
    lp2 = 0
    for s in range(n):
        lp1 = lround(-s * ccf)
        b[s] += lp1 - lp2
        lp2 = lp1
    b[0] -= b.sum()
    return b


def simulate(p: Params, seed: int, pec_turns: int = 0, belt_ratio: float | None = None,
             recordings: int = 1, guide_play: bool = True) -> dict:
    """Boucle AD : erreur périodique + PEC (enregistrée puis rejouée) + autoguidage.

    pec_turns = 0 : pas de PEC ; 1 : réglage actuel (89600 pas) ; 2 : 179200 pas.
    recordings : passes d'enregistrement successives, pondérées (1 neuf + 2 anciens)/3
    comme le firmware. guide_play = False : l'autoguidage s'arrête pendant la lecture.
    La mesure porte sur 3 x 1728 s de lecture, après enregistrement.
    """
    rng = np.random.default_rng(seed)
    pe = PeriodicError(p, rng, belt_ratio)
    dt = 0.5
    as_step = 3600 / p.cfg_steps_per_deg
    n_pec = round(S_TURN / p.r_harmonic) * max(pec_turns, 1)
    settle = 300
    t_rec = n_pec * recordings if pec_turns else 0
    n = int((settle + t_rec + 3 * 1728) / dt)
    t = np.arange(n) * dt
    err_open = pe(t) + p.drift * t
    buf = np.zeros(n_pec, int)
    out = np.empty(n)
    corr = accum = pulse = 0.0
    due: list[tuple[float, float]] = []
    next_meas = p.exposure
    acc_e, acc_n = 0.0, 0
    per_dt = p.guide_rate * S_RATE * dt
    noise = rng.normal(0, p.seeing * math.sqrt(2.0 / p.exposure), n)
    for k in range(n):
        now = k * dt
        e = err_open[k] + corr
        out[k] = e
        acc_e += e
        acc_n += 1
        whole = k % 2 == 0
        sec = k // 2 - settle
        playing = pec_turns and sec >= t_rec
        if playing and whole:                         # le firmware lit l'entrée précédente
            corr += buf[(sec - 1) % n_pec] * as_step
        if now >= next_meas:
            meas = acc_e / acc_n + noise[k]
            acc_e, acc_n = 0.0, 0
            next_meas = now + p.exposure
            if abs(meas) > p.min_move and (guide_play or not playing):
                due.append((now + p.latency, -p.aggressiveness * meas))
        if due and now >= due[0][0]:
            pulse = due.pop(0)[1]
        move = max(-per_dt, min(per_dt, pulse))
        pulse -= move
        corr += move
        if pec_turns and 0 <= sec < t_rec:            # enregistrement des impulsions
            accum += move / as_step
            if not whole:
                # Pec.cpp range dans buffer[N] les pas de la seconde N-1 et rejoue
                # buffer[N-1] : le retard total est de 2 s.
                slot = (sec + 1) % n_pec
                i = int(round(accum))
                if sec >= n_pec:
                    i = int((i + int(buf[slot]) * 2) / 3)
                i = max(-127, min(127, i))
                accum -= i
                buf[slot] = i
                if (sec + 1) % n_pec == 0:
                    buf = pec_cleanup(buf)
                    accum = 0.0
    sel = t >= settle + t_rec
    tt, err = t[sel] - t[sel][0], out[sel]
    if not guide_play:
        err = err - np.polyval(np.polyfit(tt, err, 1), tt)    # une dérive lente se règle à part
    return {"t": tt, "err": err, "rms": float(np.sqrt(np.mean(err**2))), "pp": float(np.ptp(err))}


def pec_replay(p: Params, seed: int, pec_turns: int, belt_ratio: float | None = None) -> dict:
    """Erreur NON guidée après une PEC idéale de n tours : isole l'effet de la périodicité."""
    pe = PeriodicError(p, np.random.default_rng(seed), belt_ratio)
    span = S_TURN / p.r_harmonic * pec_turns
    t = np.arange(0, 4 * 1728.0, 1.0)
    f = lambda x: pe(x, slow_only=True)
    drift = (f(np.array([span]))[0] - f(np.array([0.0]))[0]) / span   # annulée par cleanup()
    tau = t % span
    resid = pe(t) - (f(tau) - drift * tau)
    raw = pe(t)
    play = t >= span
    return {"t": t, "raw": raw - raw.mean(), "resid": resid - resid[play].mean(), "play": play,
            "pp_raw": float(np.ptp(raw)), "pp_resid": float(np.ptp(resid[play]))}


# --------------------------------------------------------------------------
def run(p: Params, seeds: int = 6) -> dict:
    res: dict = {"params": asdict(p), "drivetrain": drivetrain(p), "ratio_101": ratio_check(p),
                 "power": power(p)}
    res["torque_vs_speed"] = {
        f"{v:g} V": {f"{s:g} deg/s": round(axis_torque(p, s, v), 1) for s in (0.004, 1, 2, 2.5, 4, 5)}
        for v in (12, 19, 24)}
    res["loads"] = {pl.name: load_case(p, pl) for pl in PAYLOADS}
    res["brake_Nm"] = {"SWB-003": brake(p), "SWB-004": brake(p, p.brake_alt_torque),
                       "mesuré, sans glisser": p.ra_hold_measured}
    res["boot"] = {pl.name: {f"{w:g} s, réducteur {b:g} N.m": boot_drop(p, pl, w, b)
                             for w in (0.3, p.boot_window) for b in (p.backdrive, p.backdrive_high)}
                   for pl in PAYLOADS}
    res["wind_arcsec_per_Nm"] = {k: round(ARCSEC / v, 1) for k, v in
                                 (("moins de 3,9 N.m", p.k1), ("3,9 à 12 N.m", p.k2), ("plus de 12 N.m", p.k3))}
    res["enable_net"] = {str(r): enable_net(p, r) for r in (None, 10000, 4700, 2200, 1500)}
    pe = PeriodicError(p, np.random.default_rng(0))
    res["pulley_amplitude_arcsec"] = pe.amp_pulley
    cases = {"Sans PEC": (0, None, 1), "PEC 1 tour, 1 passe": (1, None, 1),
             "PEC 1 tour, 4 passes": (1, None, 4), "PEC 2 tours, 1 passe": (2, None, 1),
             "PEC 2 tours, 4 passes": (2, None, 4), "Poulies 4:1, PEC 1 tour, 4 passes": (1, 4.0, 4)}

    def guided(q: Params, turns=0, belt=None, rec=1) -> dict:
        r = [simulate(q, s, turns, belt, rec)["rms"] for s in range(seeds)]
        return {"mean": round(float(np.mean(r)), 3), "min": round(min(r), 3), "max": round(max(r), 3)}

    res["guided_rms_arcsec"] = {k: guided(p, *v) for k, v in cases.items()}
    # Sensibilité : que gagne-t-on en supprimant une seule cause ?
    res["guided_sensitivity"] = {
        "référence": guided(p),
        "sans harmonique 2 du réducteur": guided(replace(p, pe_wave2=0)),
        "pignon moteur parfait": guided(replace(p, pulley_ecc=0)),
        "sans engrènement courroie": guided(replace(p, pe_mesh=0)),
        "sans erreur de micropas": guided(replace(p, pe_micro=0)),
        "seeing 0,2 arcsec": guided(replace(p, seeing=0.2)),
        "poses de 1 s": guided(replace(p, exposure=1.0)),
        "poses de 4 s": guided(replace(p, exposure=4.0)),
        "dérive 101:1 non corrigée": guided(replace(p, drift=0.149)),
    }
    res["pec_unguided"] = {}
    for name, (turns, belt) in {"Sans PEC": (0, None), "PEC 1 tour (actuel)": (1, None),
                                "PEC 2 tours": (2, None), "Poulies 4:1 + PEC 1 tour": (1, 4.0)}.items():
        key = "pp_raw" if turns == 0 else "pp_resid"
        ideal = [pec_replay(p, s, turns or 1, belt)[key] for s in range(20)]
        row = {"table_ideale_pp": round(float(np.mean(ideal)), 1)}
        if turns:
            real = [simulate(p, s, turns, belt, 1, guide_play=False)["pp"] for s in range(12)]
            row["table_enregistree_pp"] = round(float(np.mean(real)), 1)
        res["pec_unguided"][name] = row
    res["slew_options_Nm"] = {
        f"{v} V, {i:g} A crête, {s:g} deg/s": round(axis_torque(p, s, v, i), 1)
        for v in (12, 19) for i in (1.0, 1.25) for s in (2.5, 4.0)}
    return res


# --------------------------------------------------------------------------
def plots(p: Params) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ink, muted, grid = "#191919", "#666666", "#e7e7e7"
    c1, c2, c3 = "#257de0", "#f47230", "#00b894"
    plt.rcParams.update({"font.size": 10, "axes.edgecolor": muted, "axes.labelcolor": muted,
                         "xtick.color": muted, "ytick.color": muted, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.grid": True, "axes.axisbelow": True, "grid.color": grid,
                         "grid.linewidth": 0.8, "figure.facecolor": "#ffffff",
                         "axes.facecolor": "#ffffff", "axes.titlelocation": "left",
                         "axes.titlecolor": ink, "axes.titlesize": 11})
    OUT.mkdir(exist_ok=True)

    # Couple disponible contre vitesse
    fig, ax = plt.subplots(figsize=(8.4, 4.6))
    s = np.linspace(0.01, 6, 80)
    for v, c in ((12, c1), (19, c2), (24, c3)):
        y = [axis_torque(p, x, v) for x in s]
        ax.plot(s, y, color=c, lw=2)
        ax.annotate(f"{v} V", (s[-1], y[-1]), xytext=(5, 0), textcoords="offset points",
                    color=ink, va="center")
    need = load_case(p, PAYLOADS[-1])["slew_torque_Nm"]
    ax.axhline(need, color=ink, lw=1, ls="--")
    ax.text(0.05, need - 0.7, f"Besoin, 15 kg à 48° : {need:.1f} N.m", color=ink, va="top")
    for x, lab in ((p.cfg_slew, "Config.h"), (p.doc_slew, "plan v2.0")):
        ax.axvline(x, color=muted, lw=1, ls=":")
        ax.text(x + 0.05, 1, f"{lab}\n{x:g}°/s", color=muted, va="bottom")
    ax.set(xlabel="Vitesse d'axe (°/s)", ylabel="Couple utilisable en sortie (N.m)", ylim=(0, None),
           xlim=(0, 6.4), title="La tension d'alimentation limite la vitesse, pas le courant (modèle)")
    fig.tight_layout(); fig.savefig(OUT / "couple_vitesse.png", dpi=150); plt.close(fig)

    # PEC 1 tour contre 2 tours : table enregistrée par autoguidage, puis rejouée sans guidage
    fig, axes = plt.subplots(3, 1, figsize=(8.4, 6.6), sharex=True, sharey=True)
    raw = pec_replay(p, 3, 1)
    rows = [(raw["t"][:5184], raw["raw"][:5184], "Sans PEC", c1)]
    for turns, lab, c in ((1, "PEC sur 1 tour (89600 pas, réglage actuel)", c2),
                          (2, "PEC sur 2 tours (179200 pas)", c3)):
        r = simulate(p, 3, turns, None, 1, guide_play=False)
        rows.append((r["t"], r["err"], lab, c))
    for ax, (t, y, lab, c) in zip(axes, rows):
        ax.plot(t / 60, y, color=c, lw=1.6)
        ax.set_title(f"{lab} : {np.ptp(y):.0f}″ crête à crête")
        ax.set_ylabel("Erreur AD (″)")
    axes[-1].set_xlabel("Temps de lecture sans autoguidage (min) - simulation, amplitudes supposées")
    fig.tight_layout(); fig.savefig(OUT / "pec_1_vs_2_tours.png", dpi=150); plt.close(fig)

    # Charges contre capacités
    fig, ax = plt.subplots(figsize=(8.4, 3.8))
    names = [pl.name for pl in PAYLOADS]
    vals = [load_case(p, pl)["torque_eq_Nm"] for pl in PAYLOADS]
    ax.barh(names, vals, color=c1, height=0.5)
    for i, v in enumerate(vals):
        ax.text(v - 0.6, i, f"{v:.1f}", va="center", ha="right", color="#ffffff")
    for x in (p.ra_limit, p.t_average, p.t_repeat, p.ra_hold_measured):
        ax.axvline(x, color=muted, lw=1, ls="--")
    tops = ((p.ra_limit, f"permis {p.ra_limit:g}", "right"), (p.t_average, "moyen 39", "right"),
            (p.t_repeat, "pointe 54", "right"), (p.ra_hold_measured, "frein, mesuré ≥ 59", "left"))
    for x, lab, ha in tops:
        ax.text(x + (-0.4 if ha == "right" else 0.4 if ha == "left" else 0), 2.62, lab, ha=ha, color=muted)
    ax.grid(axis="y", visible=False)
    ax.set(xlabel="Couple de gravité maximal sur l'axe AD à 48° de latitude (N.m)", xlim=(0, 76), ylim=(-0.5, 2.9))
    fig.tight_layout(); fig.savefig(OUT / "charge_vs_capacite.png", dpi=150); plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--no-plots", action="store_true")
    ap.add_argument("--set", action="append", default=[], metavar="NOM=VALEUR",
                    help="modifie un paramètre, ex. --set pulley_ecc=1e-5")
    a = ap.parse_args()
    p = Params()
    for kv in a.set:
        k, v = kv.split("=", 1)
        if not hasattr(p, k):
            ap.error(f"paramètre inconnu : {k}")
        setattr(p, k, type(getattr(p, k))(float(v)))
    res = run(p)
    OUT.mkdir(exist_ok=True)
    (OUT / "resultats.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
    print(json.dumps({k: v for k, v in res.items() if k != "params"}, indent=1, ensure_ascii=False))
    if not a.no_plots:
        plots(p)


if __name__ == "__main__":
    main()
