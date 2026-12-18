# -*- coding: utf-8 -*-
"""
Single source of truth for Methanol-Water Packed Absorption Column Design (Group 9).
Notation: HCMUT Lecture Ch. 5 (PGS.TS. Tran Tan Viet) + Perry's Chemical Engineers' Handbook (9th ed.).
"""
import json
import math
import os
from scipy import integrate
import numpy as np

# ==============================================================================
# 1. INPUT PARAMETERS
# ==============================================================================
V_0 = 18000.0          # Nm3/h at 0 C, 101.325 kPa
V_m = 22.414           # Nm3/kmol
P_0 = 101.325          # kPa
T_0 = 273.15           # K
P = 120.0              # kPa (1.2 bar)
T = 303.15             # K (30 C)
R_gas = 8.31446        # kJ/(kmol.K)

y_1 = 0.025            # inlet MeOH mole fraction (bottom)
y_2 = 0.001            # outlet MeOH mole fraction (top)
x_2 = 0.0              # pure water inlet mole fraction (top)
X_2 = 0.0

H_OG = 1.0             # m (given HTU)
w_tk = 1.2             # m/s (design gas velocity)

M_MeOH = 32.04         # kg/kmol
M_H2O = 18.015         # kg/kmol
M_tr = 29.0            # kg/kmol (inert carrier gas ~ air)

rho_H2O_30 = 995.7     # kg/m3 (water at 30 C)
rho_L1 = 980.0         # kg/m3 (~10 wt% MeOH at 30 C; Perry Table 2-57 gives 981.5 at 20 C)
mu_L_cP = 0.90         # cP (~10 wt% MeOH at 30 C; ~0.80 cP pure water, ~1.0 cP 10% MeOH)
nu_L_cSt = mu_L_cP / (rho_L1 / 1000.0)  # cSt

# ==============================================================================
# 2. EQUILIBRIUM (Perry's Table 2-23 & Table 2-120)
# ==============================================================================
# Table 2-120: T=300 K -> Ps=18.682 kPa; T=315 K -> Ps=38.692 kPa
P_s_30 = math.exp(
    math.log(18.682)
    + (math.log(38.692) - math.log(18.682)) * (1.0 / T - 1.0 / 300.0) / (1.0 / 315.0 - 1.0 / 300.0)
)
gamma_inf = 1.575      # Approved Checkpoint 1 (from Perry Table 2-23 H(25C)=0.263 atm & Table 2-120)
H = gamma_inf * P_s_30 # kPa
m = H / P              # dimensionless (y* = m * x)

def y_star_from_x(x):
    return m * x

def Y_star_from_X(X):
    x = X / (1.0 + X)
    ys = m * x
    return ys / (1.0 - ys)

def X_from_Y_star(Ys):
    ys = Ys / (1.0 + Ys)
    xs = ys / m
    return xs / (1.0 - xs)

# ==============================================================================
# 3. MATERIAL BALANCE (Req 1, 2, 3)
# ==============================================================================
G_1 = V_0 / V_m                    # kmol/h total inlet gas
G_tr = G_1 * (1.0 - y_1)           # kmol/h inert gas
Y_1 = y_1 / (1.0 - y_1)
Y_2 = y_2 / (1.0 - y_2)

G_hap_thu = G_tr * (Y_1 - Y_2)     # kmol/h MeOH absorbed
G_hap_thu_kg = G_hap_thu * M_MeOH  # kg/h
G_hap_thu_tpd = G_hap_thu_kg * 24.0 / 1000.0
G_hap_thu_tpy = G_hap_thu_kg * 8000.0 / 1000.0

MeOH_in_G1 = G_1 * y_1             # kmol/h
MeOH_out_G2 = G_tr * Y_2           # kmol/h
MeOH_out_G2_kg = MeOH_out_G2 * M_MeOH
G_2 = G_tr + MeOH_out_G2           # kmol/h total outlet gas

# Minimum solvent (Req 2)
x_1_max = y_1 / m                  # equilibrium with y_1
X_1_max = x_1_max / (1.0 - x_1_max)
L_tr_min = G_tr * (Y_1 - Y_2) / (X_1_max - X_2)  # kmol/h
L_tr_min_kg = L_tr_min * M_H2O
ratio_min = L_tr_min / G_tr

# Helper for NTU at any f
def compute_for_f(f_val):
    L_tr_v = f_val * L_tr_min
    L_tr_kg_v = L_tr_v * M_H2O
    ratio_v = L_tr_v / G_tr
    A_v = L_tr_v / (m * G_tr)
    S_v = 1.0 / A_v
    X_1_v = X_2 + (G_tr / L_tr_v) * (Y_1 - Y_2)
    x_1_v = X_1_v / (1.0 + X_1_v)
    wt_pct_v = (G_hap_thu_kg / (L_tr_kg_v + G_hap_thu_kg)) * 100.0

    # Exact integral N_OG
    def integrand(y):
        Y = y / (1.0 - y)
        X = X_2 + (G_tr / L_tr_v) * (Y - Y_2)
        x = X / (1.0 + X)
        ys = m * x
        if abs((1.0 - y) - (1.0 - ys)) < 1e-12:
            omylm = 1.0 - y
        else:
            omylm = ((1.0 - ys) - (1.0 - y)) / math.log((1.0 - ys) / (1.0 - y))
        return omylm / ((1.0 - y) * (y - ys))

    N_OG_exact, _ = integrate.quad(integrand, y_2, y_1)
    N_OG_dilute, _ = integrate.quad(
        lambda y: 1.0 / (y - m * ((X_2 + (G_tr / L_tr_v) * (y / (1.0 - y) - Y_2)) / (1.0 + X_2 + (G_tr / L_tr_v) * (y / (1.0 - y) - Y_2)))),
        y_2, y_1
    )
    # Colburn / Kremser (dilute straight lines)
    N_OG_colburn = math.log((1.0 - S_v) * (y_1 / y_2) + S_v) / (1.0 - S_v)

    # Slide P50 log-mean driving force
    ys_1 = m * x_1_v
    ys_2 = m * x_2
    dy_lm = ((y_1 - ys_1) - (y_2 - ys_2)) / math.log((y_1 - ys_1) / (y_2 - ys_2))
    N_OG_lm = (y_1 - y_2) / dy_lm

    return {
        "f": f_val,
        "L_tr": L_tr_v,
        "L_tr_kg": L_tr_kg_v,
        "L_tr_over_G_tr": ratio_v,
        "A": A_v,
        "S": S_v,
        "X_1": X_1_v,
        "x_1": x_1_v,
        "wt_pct": wt_pct_v,
        "N_OG_exact": N_OG_exact,
        "N_OG_dilute": N_OG_dilute,
        "N_OG_colburn": N_OG_colburn,
        "N_OG_lm": N_OG_lm,
        "Z_tt": N_OG_exact * H_OG,
    }

sens_f = [compute_for_f(fv) for fv in (1.2, 1.3, 1.5)]
op = sens_f[2]  # f = 1.5
L_tr = op["L_tr"]
L_tr_kg = op["L_tr_kg"]
X_1 = op["X_1"]
x_1 = op["x_1"]
A_abs = op["A"]
S_strip = op["S"]

L_1_kg = L_tr_kg + G_hap_thu_kg        # kg/h bottom solution
Q_L2_m3h = L_tr_kg / rho_H2O_30        # m3/h top water
Q_L1_m3h = L_1_kg / rho_L1             # m3/h bottom solution

# ==============================================================================
# 4. EQUILIBRIUM & OPERATING TABLE (Req 4)
# ==============================================================================
X_grid = np.linspace(0.0, X_1, 7)
curve_table = []
for Xv in X_grid:
    xv = Xv / (1.0 + Xv)
    Y_op = Y_2 + (L_tr / G_tr) * (Xv - X_2)
    y_op = Y_op / (1.0 + Y_op)
    Ys = Y_star_from_X(Xv)
    ys = y_star_from_x(xv)
    curve_table.append({
        "X": float(Xv), "x": float(xv),
        "Y_lv": float(Y_op), "y_lv": float(y_op),
        "Y_star": float(Ys), "y_star": float(ys),
        "dY": float(Y_op - Ys),
    })

# ==============================================================================
# 5. PACKED HEIGHT (Req 5)
# ==============================================================================
N_OG = op["N_OG_exact"]
Z_tt = N_OG * H_OG
Z_tk_raw = 1.2 * Z_tt                  # 20% safety factor
Z_tk = round(Z_tk_raw * 2.0) / 2.0     # round to nearest 0.5 m -> check!
if Z_tk < Z_tk_raw - 0.15:
    Z_tk += 0.5
n_beds = 2
Z_bed = Z_tk / n_beds

# ==============================================================================
# 6. COLUMN DIAMETER, EFFICIENCY, THERMAL EFFECT, REGENERATION (Req 6 & 7)
# ==============================================================================
Q_G1_m3h = V_0 * (T / T_0) * (P_0 / P)
Q_G1_m3s = Q_G1_m3h / 3600.0
M_G1 = y_1 * M_MeOH + (1.0 - y_1) * M_tr
rho_G1 = (P * M_G1) / (R_gas * T)

A_tt = Q_G1_m3s / w_tk
D_tt = math.sqrt(4.0 * A_tt / math.pi)
D = 2.3                                # standardized m
A_thuc = math.pi * D**2 / 4.0
w_thuc = Q_G1_m3s / A_thuc
F_factor = w_thuc * math.sqrt(rho_G1)

# Outlet gas (top)
Q_G2_m3h = Q_G1_m3h * (G_2 / G_1)
Q_G2_m3s = Q_G2_m3h / 3600.0
M_G2 = y_2 * M_MeOH + (1.0 - y_2) * M_tr
rho_G2 = (P * M_G2) / (R_gas * T)
w_2 = Q_G2_m3s / A_thuc

# Recovery efficiency & emission concentration
eta_Y = (Y_1 - Y_2) / Y_1 * 100.0
eta_y = (y_1 - y_2) / y_1 * 100.0
C_out_mg_Nm3 = (MeOH_out_G2_kg * 1e6) / (G_2 * V_m)

# Thermal effect (Mục 6.3, using Slide P34 t = t_d + (q*M_y)/(c*M_x)*(X - X_d))
dH_vap_MeOH = 37.20    # kJ/mol (Perry Table 2-120 at 303.15 K)
dH_mix_MeOH = 7.30     # kJ/mol (dilute aqueous mixing)
dH_abs = dH_vap_MeOH + dH_mix_MeOH  # 44.50 kJ/mol = MJ/kmol
Q_abs_MJh = G_hap_thu * dH_abs
Q_abs_kW = Q_abs_MJh / 3.6
Cp_L = 3.98            # kJ/(kg.K) (~10 wt% MeOH, Perry Table 2-82 ~0.95 cal/g.C)
Cp_G = 29.5            # kJ/(kmol.K)
# Slide P34: q [kJ/kg MeOH] = dH_abs*1000 / M_MeOH
q_kJ_kg = dH_abs * 1000.0 / M_MeOH
dT_liquid = (q_kJ_kg * M_MeOH / (Cp_L * M_H2O)) * (X_1 - X_2)  # exact slide P34 formula!
dT_liq_gas = (Q_abs_MJh * 1000.0) / (L_1_kg * Cp_L + G_1 * Cp_G)

# Preliminary distillation regeneration (Mục 7)
rec_dist = 0.995
D_dist_kg = G_hap_thu_kg * rec_dist / 0.995 # 99.5 wt% MeOH product
B_dist_kg = L_1_kg - D_dist_kg
D_dist_kmol = (D_dist_kg * 0.995) / M_MeOH
R_dist = 1.2
V_dist_kmol = (R_dist + 1.0) * D_dist_kmol
Q_reb_kW = V_dist_kmol * 40.66 / 3.6       # water latent heat ~40.66 MJ/kmol
Q_cond_kW = V_dist_kmol * 35.2 / 3.6       # MeOH latent heat ~35.2 MJ/kmol

# ==============================================================================
# 7. PACKING SELECTION & WETTING (Req 8)
# ==============================================================================
G_prime = (G_1 * M_G1) / (3600.0 * A_thuc)   # kg/(m2.s)
L_prime = L_1_kg / (3600.0 * A_thuc)         # kg/(m2.s)
F_LG = (L_prime / G_prime) * math.sqrt(rho_G1 / (rho_L1 - rho_G1))
MWR_top = Q_L2_m3h / A_thuc                  # m3/(m2.h)
MWR_bot = Q_L1_m3h / A_thuc                  # m3/(m2.h)

# ==============================================================================
# 8. DISTRIBUTOR & MIST ELIMINATOR (Req 9)
# ==============================================================================
# Perry p. 14-71: K_D = 0.707, ideal 60-100 pts/m2, h = 100-150 mm
K_D = 0.707
g_acc = 9.81
# Search best integer layout: 9 troughs x 32 holes = 288 holes (69.3 pts/m2), d_0 = 2.5 mm
dist_candidates = []
for n_D in [260, 270, 288, 300, 320, 360]:
    for d_mm in [2.2, 2.4, 2.5, 2.6, 2.8, 3.0]:
        A_0 = math.pi * (d_mm / 1000.0)**2 / 4.0
        q_hole = (Q_L2_m3h / 3600.0) / n_D
        v_hole = q_hole / (K_D * A_0)
        h_mm = (v_hole**2 / (2.0 * g_acc)) * 1000.0
        h_60_mm = h_mm * (0.6**2)
        if 100.0 <= h_mm <= 150.0 and 60.0 <= n_D / A_thuc <= 100.0:
            dist_candidates.append((n_D, round(n_D / A_thuc, 1), d_mm, round(v_hole, 3), round(h_mm, 1), round(h_60_mm, 1)))

# Pick n_D = 288 (9 troughs x 32 holes), d_0 = 2.5 mm
n_D_sel = 288
d_0_mm = 2.5
A_0_sel = math.pi * (d_0_mm / 1000.0)**2 / 4.0
q_hole_top = (Q_L2_m3h / 3600.0) / n_D_sel
v_hole_top = q_hole_top / (K_D * A_0_sel)
h_top_mm = (v_hole_top**2 / (2.0 * g_acc)) * 1000.0
h_top_60_mm = h_top_mm * (0.6**2)

q_hole_bot = (Q_L1_m3h / 3600.0) / n_D_sel
v_hole_bot = q_hole_bot / (K_D * A_0_sel)
h_bot_mm = (v_hole_bot**2 / (2.0 * g_acc)) * 1000.0

# Mist eliminator: Perry Eq. (14-223), K = 0.1067 m/s
K_SB = 0.1067
v_max_demist = K_SB * math.sqrt((rho_H2O_30 - rho_G2) / rho_G2)
v_tk_demist = 0.75 * v_max_demist
pct_vmax_demist = (w_2 / v_max_demist) * 100.0

# ==============================================================================
# 9. FLOODING & PRESSURE DROP GPDC (Req 10, Perry Fig 14-55 & 14-56)
# ==============================================================================
C_s_ms = w_thuc * math.sqrt(rho_G1 / (rho_L1 - rho_G1))
C_s_fts = C_s_ms * 3.28084

# Digitized Perry Fig 14-55 (random) & Fig 14-56 (structured) at F_LG ~ 0.01
fig55_dP = np.array([0.05, 0.10, 0.25, 0.50, 1.00, 1.50])
fig55_CP = np.array([0.55, 0.77, 1.13, 1.53, 1.93, 2.15])

fig56_dP = np.array([0.10, 0.25, 0.50, 1.00, 1.50])
fig56_CP = np.array([0.80, 1.15, 1.55, 1.95, 2.15])

def gpdc_eval(name, a_m2m3, eps_pct, Fp_m1, is_struct=False):
    Fp_ft1 = Fp_m1 / 3.28084
    CP = C_s_fts * (Fp_ft1**0.5) * (nu_L_cSt**0.05)
    dP_flood_inH2O_ft = 0.115 * (Fp_ft1**0.7)  # Kister & Gill flooding dP
    dP_arr = fig56_dP if is_struct else fig55_dP
    CP_arr = fig56_CP if is_struct else fig55_CP
    # Log-log linear interpolation / slight extrapolation
    log_dP = np.log10(dP_arr)
    CP_flood = float(np.interp(math.log10(dP_flood_inH2O_ft), log_dP, CP_arr))
    pct_flood = (CP / CP_flood) * 100.0
    w_flood = w_thuc / (CP / CP_flood)

    # Operating dP (in H2O/ft)
    if CP <= CP_arr[0]:
        # Low-load quadratic scaling below lowest curve
        dP_inH2O_ft = dP_arr[0] * (CP / CP_arr[0])**2
    else:
        dP_inH2O_ft = 10.0 ** float(np.interp(CP, CP_arr, log_dP))
    dP_Pa_m = dP_inH2O_ft * 83.31 * 9.80665
    dP_bed_kPa = dP_Pa_m * Z_tk / 1000.0
    return {
        "name": name, "a": a_m2m3, "eps": eps_pct, "Fp_m1": Fp_m1, "Fp_ft1": round(Fp_ft1, 1),
        "CP": round(CP, 3), "dP_flood_in": round(dP_flood_inH2O_ft, 2),
        "CP_flood": round(CP_flood, 2), "pct_flood": round(pct_flood, 1),
        "w_flood": round(w_flood, 2), "dP_Pa_m": round(dP_Pa_m, 0),
        "dP_bed_kPa": round(dP_bed_kPa, 2)
    }

packings = [
    gpdc_eval("Raschig sứ 50 mm", 92, 74, 213, False),
    gpdc_eval("Pall ring kim loại 50 mm", 105, 96, 89, False),
    gpdc_eval("Mellapak 250Y (SS316L)", 250, 98, 66, True),
]
dP_total_kPa = packings[2]["dP_bed_kPa"] + 0.15 + 0.10 + 0.15

results = {
    "inputs": {"V_0": V_0, "P": P, "T": T, "y_1": y_1, "y_2": y_2, "H_OG": H_OG, "w_tk": w_tk},
    "eq": {"P_s_30": P_s_30, "gamma_inf": gamma_inf, "H": H, "m": m},
    "balance": {
        "G_1": G_1, "G_tr": G_tr, "G_2": G_2, "Y_1": Y_1, "Y_2": Y_2,
        "G_hap_thu": G_hap_thu, "G_hap_thu_kg": G_hap_thu_kg,
        "G_hap_thu_tpd": G_hap_thu_tpd, "G_hap_thu_tpy": G_hap_thu_tpy,
        "MeOH_in_G1": MeOH_in_G1, "MeOH_out_G2": MeOH_out_G2, "MeOH_out_G2_kg": MeOH_out_G2_kg,
        "x_1_max": x_1_max, "X_1_max": X_1_max, "L_tr_min": L_tr_min, "L_tr_min_kg": L_tr_min_kg,
        "ratio_min": ratio_min, "L_tr": L_tr, "L_tr_kg": L_tr_kg, "L_tr_over_G_tr": op["L_tr_over_G_tr"],
        "A": A_abs, "S": S_strip, "X_1": X_1, "x_1": x_1, "wt_pct": op["wt_pct"],
        "L_1_kg": L_1_kg, "Q_L2_m3h": Q_L2_m3h, "Q_L1_m3h": Q_L1_m3h,
    },
    "sens_f": sens_f,
    "curve_table": curve_table,
    "height": {
        "N_OG_exact": N_OG, "N_OG_dilute": op["N_OG_dilute"],
        "N_OG_colburn": op["N_OG_colburn"], "N_OG_lm": op["N_OG_lm"],
        "Z_tt": Z_tt, "Z_tk_raw": Z_tk_raw, "Z_tk": Z_tk, "n_beds": n_beds, "Z_bed": Z_bed,
    },
    "column": {
        "Q_G1_m3h": Q_G1_m3h, "Q_G1_m3s": Q_G1_m3s, "M_G1": M_G1, "rho_G1": rho_G1,
        "A_tt": A_tt, "D_tt": D_tt, "D": D, "A_thuc": A_thuc, "w_thuc": w_thuc, "F_factor": F_factor,
        "Q_G2_m3s": Q_G2_m3s, "rho_G2": rho_G2, "w_2": w_2,
        "eta_Y": eta_Y, "eta_y": eta_y, "C_out_mg_Nm3": C_out_mg_Nm3,
    },
    "thermal": {
        "dH_abs": dH_abs, "Q_abs_MJh": Q_abs_MJh, "Q_abs_kW": Q_abs_kW,
        "dT_liquid": dT_liquid, "dT_liq_gas": dT_liq_gas,
    },
    "regen": {
        "D_dist_kg": D_dist_kg, "B_dist_kg": B_dist_kg, "V_dist_kmol": V_dist_kmol,
        "Q_reb_kW": Q_reb_kW, "Q_cond_kW": Q_cond_kW,
    },
    "hydraulics": {
        "G_prime": G_prime, "L_prime": L_prime, "F_LG": F_LG,
        "MWR_top": MWR_top, "MWR_bot": MWR_bot,
        "C_s_ms": C_s_ms, "C_s_fts": C_s_fts, "nu_L_cSt": nu_L_cSt,
        "packings": packings, "dP_total_kPa": dP_total_kPa,
    },
    "internals": {
        "dist_candidates": dist_candidates,
        "n_D": n_D_sel, "pts_m2": n_D_sel / A_thuc, "d_0_mm": d_0_mm,
        "v_hole_top": v_hole_top, "h_top_mm": h_top_mm, "h_top_60_mm": h_top_60_mm,
        "v_hole_bot": v_hole_bot, "h_bot_mm": h_bot_mm,
        "v_max_demist": v_max_demist, "v_tk_demist": v_tk_demist, "pct_vmax_demist": pct_vmax_demist,
    }
}

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out_dir = os.path.join(BASE_DIR, "output")
os.makedirs(out_dir, exist_ok=True)
out_json = os.path.join(out_dir, "calc_results.json")
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print(json.dumps(results, indent=2, ensure_ascii=False))
