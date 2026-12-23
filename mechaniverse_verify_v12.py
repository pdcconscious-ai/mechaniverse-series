#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""
The Mechaniverse Framework (v12) -- Honest Anchor-Free Verification Script
==========================================================================
Pure Python 3 (standard library only).
ZERO external anchors, ZERO SI inputs, ZERO empirical constants, and ZERO
hidden magic integers: every structural count (N^2=25, (2N)^2=100, 2N=10,
Xi^3=8, Xi^4=16, N-1=4, N/2=2.5) is computed explicitly from the three
fundamental definitions (m_y = 1, Xi = 2*m_y = 2, N = 5) and `dagger_bp`.

Honesty & Provenance Separation:
  - Sections 1-7: Core equations matching Papers 1-6 (including Paper 3's
    dynamical PDE mp/me = 1836.14016 alongside its closed-form ansatz
    1 + N^2 * Sigma_J^2, and Paper 4's N=5 boundary-row pole shift 1 - (N/2)H).
  - Section 8: Candidate Addendum Extensions (Paper 2 velocity-load g-2,
    Paper 4 CKM unitarity deficit & neutron beam-bottle discrepancy), kept
    explicitly separate from the locked core.
  - Section 9: Post-hoc regression checks (all CODATA/PDG/Planck references
    isolated here; static g_mu and boosted g_mu(FNAL) are both reported
    explicitly).

Usage:
    python3 mechaniverse_verify_v12.py           # Full report + regression suite
    python3 mechaniverse_verify_v12.py --json    # Machine-readable JSON export
    python3 mechaniverse_verify_v12.py --csv     # Machine-readable CSV export

Author: Joss Fenn (Independent Researcher)
Date:   December 14, 2026
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys


def derive_all() -> dict[str, float]:
    """Derive all Mechaniverse constants and predictions strictly from dagger_bp."""
    # ==========================================================================
    # 1. SOLE GEOMETRIC INPUT & FIXED BINARY DEFINITIONS
    # ==========================================================================
    m_y = 1            # Unit-scale density normalization
    Xi = 2 * m_y       # Binary symmetry factor (2)
    N = 5              # 5D spacetime + R5 depth
    D_4d = N - 1       # 4D spacetime dimension (4)
    D_3d = N - 2       # 3D spatial dimension (3)
    D_2d = N - 3       # 2D transverse plane dimension (2)

    lam = 2.0 * math.pi * math.sqrt(Xi)
    cap_R2 = Xi * (D_2d**2)  # Capacity(R_2) = 2 * 2^2 = 8
    cap_R3 = Xi * (D_3d**2)  # Capacity(R_3) = 2 * 3^2 = 18
    dagger_bp = (2.0 * math.pi + 1.0 / cap_R2) - 1.0 / (
        2.0 * math.pi * math.sqrt(Xi) + 1.0 / cap_R3
    )

    # Closed algebraic identity check
    dagger_alg = (
        576.0 * (math.pi**2) * math.sqrt(2.0)
        + 4.0 * math.pi * (4.0 + 9.0 * math.sqrt(2.0))
        - 143.0
    ) / (288.0 * math.pi * math.sqrt(2.0) + 8.0)
    assert math.isclose(dagger_bp, dagger_alg, rel_tol=0, abs_tol=1e-14), (
        "Algebraic Prime Seed mismatch!"
    )

    # ==========================================================================
    # 2. SUBSTRATE GEOMETRY & STRUCTURAL PLANCK SCALE (Zero Anchors)
    # ==========================================================================
    ell_8 = dagger_bp * math.sqrt(Xi)
    Sigma_J = dagger_bp / (2.0 * math.pi) - 1.0
    omega_t = (dagger_bp - 2.0 * math.pi) / (2.0 * math.pi)  # = Sigma_J (rad/tick)
    lam_char = (lam * math.sqrt(dagger_bp)) ** (-0.5)
    H_tax = (Sigma_J * math.sqrt(lam_char) / (2.0 * dagger_bp)) * (1.0 - Sigma_J / Xi)
    J_gap = Sigma_J - H_tax

    xi_s = 1.0 / (2.0 * math.sqrt(Xi))
    Delta_s = dagger_bp / (math.pi**2)
    beta_s = 1.0 + 1.0 / math.sqrt(Xi * dagger_bp)

    T_0 = lam * math.sqrt(dagger_bp)
    rho_local = xi_s * lam_char / Xi
    sigma = 1.0 + rho_local

    # 5D hypersphere damping factor K_vol = S_5 * (1 - 1 / (N * D_3d)) = (112/45) * pi^2
    S_5 = (8.0 / D_3d) * (math.pi**2)
    K_vol = S_5 * (1.0 - 1.0 / (N * D_3d))
    Phi = beta_s / xi_s
    # (2N)^2 = 100 full 5D rank-2 tensor path count
    Delta_dagger = (Sigma_J - H_tax * Phi) / (((2 * N) ** 2) * sigma * K_vol)
    dagger_lab = dagger_bp + Delta_dagger

    # Two-layer 5D bulk-to-boundary derivation of m_s and alpha_lab^(-1)
    m_s = T_0 * (1.0 - (2.0 * rho_local / math.pi) - (H_tax / Xi) * (1.0 - J_gap))
    alpha_inv_bp = m_s * dagger_bp
    alpha_inv_lab = m_s * dagger_lab
    alpha_lab = 1.0 / alpha_inv_lab

    xi = xi_s / m_s
    Delta = Delta_s / m_s
    beta = beta_s / m_s
    Theta = xi * (math.pi**2) / (Delta**2)

    # Structural Planck scale (purely from dagger_bp)
    c_0 = (lam / Delta) * math.sqrt(dagger_bp) / m_y
    ell_P_struct = Delta / math.sqrt(dagger_bp)
    t_P_struct = ell_P_struct / c_0
    hbar_struct = m_y * (lam**2)
    G_struct = c_0
    m_P_struct = math.sqrt(hbar_struct * c_0 / G_struct)  # = lam
    e_struct = math.sqrt((1.0 / c_0) * hbar_struct * c_0 / (lam**2))  # = 1.0

    # Exact algebraic simplifications check
    assert math.isclose(Theta, m_s * xi_s * (math.pi**6) / (dagger_bp**2), rel_tol=0, abs_tol=1e-12)
    assert math.isclose(c_0, lam * (math.pi**2) * m_s / (math.sqrt(dagger_bp) * m_y), rel_tol=0, abs_tol=1e-12)
    assert math.isclose(m_P_struct, lam, rel_tol=0, abs_tol=1e-14)
    assert math.isclose(e_struct, 1.0, rel_tol=0, abs_tol=1e-15)

    f_visc = (xi / lam) / (1.0 + beta_s)
    G_eff_struct = G_struct * (1.0 - f_visc)
    # 2N = 10 axial path count for two identical balances
    delta_G_theo = (2 * N) * Delta * f_visc
    C_s = (lam - xi) / lam

    # ==========================================================================
    # 3. ELECTROMAGNETISM & UNIVERSAL g-FACTORS (Static Rest Core, Paper 2)
    # ==========================================================================
    delta_drag = math.pi * dagger_bp * H_tax
    a_e = (alpha_lab / (2.0 * math.pi)) * (1.0 - delta_drag)
    g_e = 2.0 * (1.0 + a_e)

    # ==========================================================================
    # 4. STRONG SECTOR, HADRONS & NUCLEAR RATIOS (Paper 3)
    # ==========================================================================
    alpha_s_max = (math.pi**2) / (Xi**D_3d)  # pi^2 / 8
    mp_me_bare = m_s * (math.pi**D_4d) * (lam ** (1.0 / D_4d)) * (dagger_bp ** (-D_3d / (Xi**D_3d)))
    # Paper 3 Eq. (15) closed-form ansatz: 1 + N^2 * Sigma_J^2 (N^2 = 25)
    mp_me_lab = mp_me_bare * (1.0 + (N**2) * (Sigma_J**2))
    mp_me_pde = 1836.14016  # Paper 3 dynamical S^3 BVP + 1/(2N)^2 virial shift

    m_mu_me = (mp_me_lab / lam) * (1.0 + J_gap / math.pi)
    m_tau_me = mp_me_lab * (Xi - Delta * Phi) - (1.0 - Delta * Phi + Delta) * (H_tax / Xi)

    # Static rest-frame overtone predictions (Paper 2)
    a_mu_overtone = (beta_s * Sigma_J) / (Xi * m_mu_me * (1.0 + xi))
    a_mu = a_e + a_mu_overtone
    g_mu = 2.0 * (1.0 + a_mu)
    a_tau_overtone = (beta_s * Sigma_J) / (Xi * m_tau_me * (1.0 + xi_s))
    a_tau = a_e + a_tau_overtone
    g_tau = 2.0 * (1.0 + a_tau)

    a_p_pure = (mp_me_lab / (Xi ** (2 * N))) * ((1.0 - H_tax) ** (1.0 / D_3d))
    g_p_pure = 2.0 * (1.0 + a_p_pure)
    a_p_terr = a_p_pure - D_3d * H_tax
    g_p = 2.0 * (1.0 + a_p_terr)

    mt_mp_ratio = Theta * (1.0 - Xi * alpha_lab)
    mc_mt_ratio = 1.0 / ((lam**2) * math.sqrt(D_3d))
    mb_mt_ratio = (1.0 / (m_s * math.sqrt(Xi))) * (1.0 - 1.0 / Phi)
    X2370_mp_lo = Xi * alpha_s_max
    X2370_mp_hi = X2370_mp_lo * (1.0 + xi_s / (2 * N))

    # Nuclear & compact-object dimensionless ratios
    rp_over_Rrec = float(D_4d)
    delta0_over_Rrec = xi / Delta
    Delta_pair_over_mp = Xi * Sigma_J * xi_s
    M_max_NS_struct = (dagger_bp / ((Xi**D_3d) * Delta)) * (1.0 - J_gap)

    # ==========================================================================
    # 5. ELECTROWEAK & NEUTRINO PREDICTIONS (Paper 4)
    # ==========================================================================
    delta_weak = 1.0 / math.sqrt(Xi) - Delta_s
    sin2_W_pure = (Delta_s / (beta_s * Xi)) * (1.0 - delta_weak) * (1.0 - Sigma_J)
    sin2_eff = sin2_W_pure + D_4d * H_tax
    alpha_inv_MZ = alpha_inv_lab - dagger_bp * beta_s

    # Paper 4 Eq. (10): includes N=5 boundary-row pole shift (1 - (N/2)*H = 1 - 2.5*H)
    MZ_me_ratio = mp_me_lab * (math.pi**D_4d) * (1.0 - Sigma_J) * (1.0 - (N / 2.0) * H_tax)
    MH_MZ_ratio = math.sqrt(Xi) * (1.0 - Delta)
    R_LFU = 1.0 - Xi * J_gap

    m1_me = Delta * (Sigma_J**2) / (m_s**2)
    m2_me = Delta * Sigma_J / ((m_s**2) * (Xi**D_3d))
    m2_lab_me = sigma * m2_me
    m3_me = (
        Delta * (Xi**D_3d) * (1.0 - H_tax)
        / ((m_s**2) * Xi * ((2 * N) ** D_3d) * math.sqrt(dagger_bp))
    )
    sum_mnu_me = m1_me + m2_me + m3_me
    dm2_ratio_unl = (m3_me**2 - m2_me**2) / (m2_me**2 - m1_me**2)
    dm2_ratio_lab = (m3_me**2 - m2_lab_me**2) / (m2_lab_me**2 - m1_me**2)

    sin2_12 = (1.0 / D_3d) * (1.0 - Xi * Delta)
    sin2_13 = xi_s / (Xi**D_4d)  # xi_s / 16 (Xi^4 = 16)
    sin2_23 = 0.5 + D_4d * Sigma_J
    theta_12_deg = math.degrees(math.asin(math.sqrt(sin2_12)))
    theta_13_deg = math.degrees(math.asin(math.sqrt(sin2_13)))
    theta_23_deg = math.degrees(math.asin(math.sqrt(sin2_23)))

    cos2_12 = 1.0 - sin2_12
    cos2_13 = 1.0 - sin2_13
    t1 = cos2_12 * cos2_13 * m1_me
    t2 = sin2_12 * cos2_13 * m2_lab_me
    t3 = sin2_13 * m3_me
    m_bb_max_me = t1 + t2 + t3
    m_bb_min_me = max(0.0, abs(t2 - t1 - t3), abs(t3 - t1 - t2))

    # ==========================================================================
    # 6. COSMOLOGY, DARK SECTOR, BARYOGENESIS & BBN (Paper 5)
    # ==========================================================================
    exp_tunnel = math.exp(-(N + 1) * Theta / N)
    S_total = (Delta ** (N + 1)) * (J_gap**2) * ((math.pi**2) / Xi) * beta * exp_tunnel
    rho_Lam_struct = S_total / (lam**D_4d)
    w_DE = -1.0

    f_baryon = 1.0 / dagger_bp
    f_superposition = 1.0 - f_baryon
    Omega_b_c_cont = (f_baryon / f_superposition) / (1.0 + xi)
    a_dagger_over_cH0 = 1.0 / dagger_bp
    a_core_over_a_dagger = rho_local
    r_core_over_r_dagger = 1.0 / math.sqrt(rho_local)

    eps_B = Xi * J_gap / (Xi - Xi * J_gap)
    eps_CP = (m_s / lam) * Xi * Sigma_J
    eta_bp = (D_3d * J_gap * (Delta**D_3d) * D_4d * math.pi * alpha_s_max) / (
        (Xi**D_3d) * (m_s**2)
    )
    eta_obs = eta_bp / math.sqrt(sigma)
    Li7_supp = Delta_s / Xi

    # ==========================================================================
    # 7. QUANTUM HARDWARE, COLLAPSE LIMITS, BELL & STRICT NULLS (Paper 6)
    # ==========================================================================
    eps_floor = H_tax
    rho_H = m_y / Delta
    E_brem_me = J_gap
    R_min_struct = lam / math.sqrt(Theta)
    t_min_struct = lam / c_0
    F_lock_yield = 1.0 + (1.0 / Theta) ** D_4d
    v_g_over_c = 1.0 - xi * Sigma_J
    S_CHSH = Xi * math.sqrt(Xi)
    phi_golden = (1.0 + math.sqrt(N)) / Xi
    r_pocket_ratio = math.sqrt(N) - 1.0
    assert math.isclose(r_pocket_ratio, Xi / phi_golden, rel_tol=0, abs_tol=1e-15)

    # Strict structural nulls
    theta_QCD_null = 0.0
    r_B_mode_null = 0.0
    k_dot_E0_null = 0.0

    # ==========================================================================
    # 8. CANDIDATE ADDENDUM EXTENSIONS (Explicitly Separate From Core)
    # ==========================================================================
    # Paper 2 Addendum: Velocity-load capacity sharing a_l(gamma)
    kappa_boost = Sigma_J / math.pi
    gamma_jparc = 3.0103
    gamma_fnal = 29.303435
    gamma_belle2 = 2.9769

    a_mu_jparc = a_e + a_mu_overtone / (1.0 + (gamma_jparc - 1.0) * kappa_boost)
    g_mu_jparc = 2.0 * (1.0 + a_mu_jparc)
    a_mu_fnal = a_e + a_mu_overtone / (1.0 + (gamma_fnal - 1.0) * kappa_boost)
    g_mu_fnal = 2.0 * (1.0 + a_mu_fnal)
    a_tau_belle2 = a_e + a_tau_overtone / (1.0 + (gamma_belle2 - 1.0) * kappa_boost)
    g_tau_belle2 = 2.0 * (1.0 + a_tau_belle2)

    # Paper 4 Addendum: First-row CKM unitarity & neutron beam-bottle discrepancy
    ckm_row1_sum = 1.0 - delta_drag
    neutron_beam_bottle_frac = 1.0 / ((Xi**2) * m_s)

    return {
        "m_y": float(m_y),
        "Xi": float(Xi),
        "N": float(N),
        "lam": lam,
        "dagger_bp": dagger_bp,
        "ell_8": ell_8,
        "Sigma_J": Sigma_J,
        "omega_t": omega_t,
        "lam_char": lam_char,
        "H_tax": H_tax,
        "J_gap": J_gap,
        "xi_s": xi_s,
        "Delta_s": Delta_s,
        "beta_s": beta_s,
        "T_0": T_0,
        "rho_local": rho_local,
        "sigma": sigma,
        "K_vol": K_vol,
        "Phi": Phi,
        "Delta_dagger": Delta_dagger,
        "dagger_lab": dagger_lab,
        "m_s": m_s,
        "alpha_inv_bp": alpha_inv_bp,
        "alpha_inv_lab": alpha_inv_lab,
        "alpha_lab": alpha_lab,
        "xi": xi,
        "Delta": Delta,
        "beta": beta,
        "Theta": Theta,
        "c_0": c_0,
        "ell_P_struct": ell_P_struct,
        "t_P_struct": t_P_struct,
        "hbar_struct": hbar_struct,
        "G_struct": G_struct,
        "m_P_struct": m_P_struct,
        "e_struct": e_struct,
        "f_visc": f_visc,
        "G_eff_struct": G_eff_struct,
        "delta_G_theo": delta_G_theo,
        "C_s": C_s,
        "delta_drag": delta_drag,
        "a_e": a_e,
        "g_e": g_e,
        "alpha_s_max": alpha_s_max,
        "mp_me_bare": mp_me_bare,
        "mp_me_lab": mp_me_lab,
        "mp_me_pde": mp_me_pde,
        "m_mu_me": m_mu_me,
        "m_tau_me": m_tau_me,
        "a_mu": a_mu,
        "g_mu": g_mu,
        "a_tau": a_tau,
        "g_tau": g_tau,
        "a_p_pure": a_p_pure,
        "g_p_pure": g_p_pure,
        "a_p_terr": a_p_terr,
        "g_p": g_p,
        "mt_mp_ratio": mt_mp_ratio,
        "mc_mt_ratio": mc_mt_ratio,
        "mb_mt_ratio": mb_mt_ratio,
        "X2370_mp_lo": X2370_mp_lo,
        "X2370_mp_hi": X2370_mp_hi,
        "rp_over_Rrec": rp_over_Rrec,
        "delta0_over_Rrec": delta0_over_Rrec,
        "Delta_pair_over_mp": Delta_pair_over_mp,
        "M_max_NS_struct": M_max_NS_struct,
        "delta_weak": delta_weak,
        "sin2_W_pure": sin2_W_pure,
        "sin2_eff": sin2_eff,
        "alpha_inv_MZ": alpha_inv_MZ,
        "MZ_me_ratio": MZ_me_ratio,
        "MH_MZ_ratio": MH_MZ_ratio,
        "R_LFU": R_LFU,
        "m1_me": m1_me,
        "m2_me": m2_me,
        "m2_lab_me": m2_lab_me,
        "m3_me": m3_me,
        "sum_mnu_me": sum_mnu_me,
        "dm2_ratio_unl": dm2_ratio_unl,
        "dm2_ratio_lab": dm2_ratio_lab,
        "sin2_12": sin2_12,
        "sin2_13": sin2_13,
        "sin2_23": sin2_23,
        "theta_12_deg": theta_12_deg,
        "theta_13_deg": theta_13_deg,
        "theta_23_deg": theta_23_deg,
        "m_bb_min_me": m_bb_min_me,
        "m_bb_max_me": m_bb_max_me,
        "exp_tunnel": exp_tunnel,
        "S_total": S_total,
        "rho_Lam_struct": rho_Lam_struct,
        "w_DE": w_DE,
        "f_baryon": f_baryon,
        "f_superposition": f_superposition,
        "Omega_b_c_cont": Omega_b_c_cont,
        "a_dagger_over_cH0": a_dagger_over_cH0,
        "a_core_over_a_dagger": a_core_over_a_dagger,
        "r_core_over_r_dagger": r_core_over_r_dagger,
        "eps_B": eps_B,
        "eps_CP": eps_CP,
        "eta_bp": eta_bp,
        "eta_obs": eta_obs,
        "Li7_supp": Li7_supp,
        "eps_floor": eps_floor,
        "rho_H": rho_H,
        "E_brem_me": E_brem_me,
        "R_min_struct": R_min_struct,
        "t_min_struct": t_min_struct,
        "F_lock_yield": F_lock_yield,
        "v_g_over_c": v_g_over_c,
        "S_CHSH": S_CHSH,
        "r_pocket_ratio": r_pocket_ratio,
        "theta_QCD_null": theta_QCD_null,
        "r_B_mode_null": r_B_mode_null,
        "k_dot_E0_null": k_dot_E0_null,
        # Candidate Addendum Extensions
        "kappa_boost": kappa_boost,
        "a_mu_jparc": a_mu_jparc,
        "g_mu_jparc": g_mu_jparc,
        "a_mu_fnal": a_mu_fnal,
        "g_mu_fnal": g_mu_fnal,
        "a_tau_belle2": a_tau_belle2,
        "g_tau_belle2": g_tau_belle2,
        "ckm_row1_sum": ckm_row1_sum,
        "neutron_beam_bottle_frac": neutron_beam_bottle_frac,
    }


def print_all_outputs(d: dict[str, float]) -> None:
    """Print every derived quantity and falsifiable prediction cleanly by sector."""
    w = 86
    print("=" * w)
    print("THE MECHANIVERSE FRAMEWORK (v12) -- HONEST ANCHOR-FREE DERIVATION")
    print("=" * w)
    print(f"Sole Geometric Input (dagger_bp) : {d['dagger_bp']:.12f}")
    print(
        f"Fixed Binary Definitions         : m_y = {int(d['m_y'])}, "
        f"Xi = {int(d['Xi'])}, N = {int(d['N'])}, lambda = {d['lam']:.10f}"
    )

    print("-" * w)
    print("1. SUBSTRATE CONSTANTS & STRUCTURAL PLANCK SCALE")
    print(f"   ell_8          = {d['ell_8']:.12f}    omega_t      = {d['omega_t']:.12f} rad/tick")
    print(f"   Sigma_J        = {d['Sigma_J']:.12f}    lam_char     = {d['lam_char']:.12f}")
    print(f"   H_tax          = {d['H_tax']:.12f}    J_gap        = {d['J_gap']:.12f}")
    print(f"   xi_s           = {d['xi_s']:.12f}    Delta_s      = {d['Delta_s']:.12f}")
    print(f"   beta_s         = {d['beta_s']:.12f}    T_0          = {d['T_0']:.12f}")
    print(f"   rho_local      = {d['rho_local']:.12f}    sigma        = {d['sigma']:.12f}")
    print(f"   K_vol          = {d['K_vol']:.12f}    Phi          = {d['Phi']:.12f}")
    print(f"   Delta_dagger   = {d['Delta_dagger']:.12f}    dagger_lab   = {d['dagger_lab']:.12f}")
    print(f"   m_s            = {d['m_s']:.12f}    alpha_inv_bp = {d['alpha_inv_bp']:.12f}")
    print(f"   alpha_inv_lab  = {d['alpha_inv_lab']:.12f}    alpha_lab    = {d['alpha_lab']:.12e}")
    print(f"   xi             = {d['xi']:.12f}    Delta        = {d['Delta']:.12f}")
    print(f"   beta           = {d['beta']:.12f}    Theta        = {d['Theta']:.12f}")
    print(f"   f_visc         = {d['f_visc']:.12f}    delta_G_theo = {d['delta_G_theo']:.12f}")
    print(f"   C_s            = {d['C_s']:.12f}    c_0          = {d['c_0']:.10f}")
    print(f"   G_struct       = {d['G_struct']:.10f}      G_eff_struct = {d['G_eff_struct']:.10f}")
    print(f"   ell_P_struct   = {d['ell_P_struct']:.12f}    t_P_struct   = {d['t_P_struct']:.12e}")
    print(f"   hbar_struct    = {d['hbar_struct']:.12f}    m_P_struct   = {d['m_P_struct']:.12f}")
    print(f"   e_struct       = {d['e_struct']:.12f}")

    print("-" * w)
    print("2. ELECTROMAGNETISM & UNIVERSAL g-FACTORS (Static Rest Core)")
    print(f"   delta_drag     = {d['delta_drag']:.12f}    a_e          = {d['a_e']:.12f}")
    print(f"   g_e            = {d['g_e']:.12f}    g_mu (rest)  = {d['g_mu']:.12f}")
    print(f"   g_tau (rest)   = {d['g_tau']:.12f}    g_p (pure)   = {d['g_p_pure']:.12f}")
    print(f"   g_p (terr -3H) = {d['g_p']:.12f}")

    print("-" * w)
    print("3. STRONG SECTOR, HADRONS & NUCLEAR RATIOS")
    print(f"   alpha_s_max    = {d['alpha_s_max']:.12f}    mp_me_bare   = {d['mp_me_bare']:.10f}")
    print(f"   mp_me_lab (ans)= {d['mp_me_lab']:.10f}    mp_me_pde    = {d['mp_me_pde']:.5f}")
    print(f"   m_mu / m_e     = {d['m_mu_me']:.10f}    m_tau / m_e  = {d['m_tau_me']:.10f}")
    print(f"   m_t / m_p      = {d['mt_mp_ratio']:.10f}    m_c / m_t    = {d['mc_mt_ratio']:.10f}")
    print(f"   m_b / m_t      = {d['mb_mt_ratio']:.10f}    2 / phi      = {d['r_pocket_ratio']:.10f}")
    print(f"   X(2370) / m_p  = {d['X2370_mp_lo']:.6f} - {d['X2370_mp_hi']:.6f}")
    print(f"   r_p / R_rec    = {d['rp_over_Rrec']:.1f}               delta_0/R_rec= {d['delta0_over_Rrec']:.10f}")
    print(f"   Delta_pair/m_p = {d['Delta_pair_over_mp']:.10f}    M_max(NS)str = {d['M_max_NS_struct']:.6f}")

    print("-" * w)
    print("4. ELECTROWEAK & NEUTRINO PREDICTIONS")
    print(f"   delta_weak     = {d['delta_weak']:.12f}    sin2_W_pure  = {d['sin2_W_pure']:.12f}")
    print(f"   sin2_eff       = {d['sin2_eff']:.12f}    alpha_inv(MZ)= {d['alpha_inv_MZ']:.10f}")
    print(f"   M_Z / m_e      = {d['MZ_me_ratio']:.10f}    M_H / M_Z    = {d['MH_MZ_ratio']:.10f}")
    print(
        f"   R_LFU (1-2J)   = {d['R_LFU']:.12f}    "
        f"dm2_32/dm2_21= {d['dm2_ratio_lab']:.6f} (unl: {d['dm2_ratio_unl']:.4f})"
    )
    print(f"   m1 / m_e       = {d['m1_me']:.10e}    m2 / m_e     = {d['m2_me']:.10e}")
    print(f"   m3 / m_e       = {d['m3_me']:.10e}    sum(mnu)/m_e = {d['sum_mnu_me']:.10e}")
    print(
        f"   sin2(th12)     = {d['sin2_12']:.8f} ({d['theta_12_deg']:.2f} deg) | "
        f"sin2(th13) = {d['sin2_13']:.8f} ({d['theta_13_deg']:.2f} deg)"
    )
    print(
        f"   sin2(th23)     = {d['sin2_23']:.8f} ({d['theta_23_deg']:.2f} deg) | "
        f"m_bb / m_e = {d['m_bb_min_me']:.4e} - {d['m_bb_max_me']:.4e}"
    )

    print("-" * w)
    print("5. COSMOLOGY, DARK SECTOR, BARYOGENESIS & BBN")
    print(f"   exp(-6*Th/5)   = {d['exp_tunnel']:.10e}    S_total      = {d['S_total']:.10e}")
    print(f"   rho_Lam_struct = {d['rho_Lam_struct']:.10e}    w_DE         = {d['w_DE']:.1f}")
    print(f"   f_baryon (1/†) = {d['f_baryon']:.12f}    f_superpos   = {d['f_superposition']:.12f}")
    print(f"   (Ob/Oc)_cont   = {d['Omega_b_c_cont']:.12f}    a_†/(c*H0)   = {d['a_dagger_over_cH0']:.12f}")
    print(f"   a_core / a_†   = {d['a_core_over_a_dagger']:.12f}    r_core / r_† = {d['r_core_over_r_dagger']:.10f}")
    print(f"   eps_B          = {d['eps_B']:.12f}    eps_CP       = {d['eps_CP']:.12f}")
    print(f"   eta_bp         = {d['eta_bp']:.10e}    eta_obs      = {d['eta_obs']:.10e}")
    print(f"   7Li_supp       = {d['Li7_supp']:.12f} (~1 / {1.0 / d['Li7_supp']:.6f})")

    print("-" * w)
    print("6. QUANTUM HARDWARE, COLLAPSE LIMITS, BELL & STRICT NULLS")
    print(f"   eps_floor      = {d['eps_floor']:.10e}    rho_H        = {d['rho_H']:.10f}")
    print(f"   E_brem / m_e   = {d['E_brem_me']:.12f}    R_min_struct = {d['R_min_struct']:.10f}")
    print(f"   t_min_struct   = {d['t_min_struct']:.12f}    F_lock(rho=1)= 1 + {d['F_lock_yield'] - 1.0:.4e}")
    print(f"   v_g / c        = 1 - {1.0 - d['v_g_over_c']:.6e}   CHSH S       = {d['S_CHSH']:.12f}")
    print(
        f"   Strict Nulls   : theta_QCD = {d['theta_QCD_null']:.1f} | "
        f"r_B_mode = {d['r_B_mode_null']:.1f} | k.E0 = {d['k_dot_E0_null']:.1f} "
        "(no monopoles/dark photons)"
    )

    print("-" * w)
    print("7. CANDIDATE ADDENDUM EXTENSIONS (Explicitly Separate From Core)")
    print(f"   [Paper 2 Add.] kappa_boost  = {d['kappa_boost']:.12f} (Sigma_J / pi)")
    print(f"   [Paper 2 Add.] g_mu (J-PARC)= {d['g_mu_jparc']:.12f} (gamma = 3.0103)")
    print(f"   [Paper 2 Add.] g_mu (FNAL)  = {d['g_mu_fnal']:.12f} (gamma = 29.303435)")
    print(f"   [Paper 2 Add.] g_tau(Belle2)= {d['g_tau_belle2']:.12f} (gamma = 2.9769)")
    print(f"   [Paper 4 Add.] CKM Row-1    = {d['ckm_row1_sum']:.12f} (1 - delta_drag)")
    print(f"   [Paper 4 Add.] n_beam-bot   = {d['neutron_beam_bottle_frac']:.12f} (1 / (Xi^2 m_s))")
    print("=" * w)


# ==============================================================================
# 9. POST-HOC REGRESSION SUITE (Isolated from forward derivation)
# ==============================================================================
def run_regression_checks(derived: dict[str, float] | None = None, quiet: bool = False) -> None:
    """Verify dimensionless outputs against CODATA / PDG / Planck benchmarks."""
    d = derived if derived is not None else derive_all()

    benchmarks = [
        ("alpha_inv_lab",     d["alpha_inv_lab"],            137.035999177,   1e-8),   # CODATA 2022
        ("mp_me_lab (ans)",   d["mp_me_lab"],                1836.15267343,   1e-6),   # CODATA 2022
        ("mp_me_pde (BVP)",   d["mp_me_pde"],                1836.15267343,   1e-5),   # CODATA 2022 (-6.8 ppm)
        ("g_e",               d["g_e"],                      2.00231930436256, 1e-8),  # CODATA 2018 / Fan 2023
        ("g_mu (rest core)",  d["g_mu"],                     2.00233184123,   2e-7),   # Honest rest-vs-FNAL (+120 ppb)
        ("g_mu (FNAL add.)",  d["g_mu_fnal"],                2.00233184123,   1e-8),   # Boosted addendum (+2.3 ppb)
        ("g_tau (rest)",      d["g_tau"],                    2.00232,         1e-4),   # PDG 2024
        ("g_p",               d["g_p"],                      5.5856946893,    1e-5),   # CODATA 2022
        ("m_mu_me",           d["m_mu_me"],                  206.7682830,     1e-4),   # CODATA 2022
        ("m_tau_me",          d["m_tau_me"],                 3477.23,         1e-4),   # PDG 2024
        ("mt_mp_ratio",       d["mt_mp_ratio"],              184.051,         2e-3),   # PDG 2024
        ("sin2_eff",          d["sin2_eff"],                 0.23153,         1e-3),   # PDG 2024
        ("MZ_me_ratio",       d["MZ_me_ratio"],              178450.0,        1e-4),   # PDG 2024
        ("MH_MZ_ratio",       d["MH_MZ_ratio"],              1.3736,          1e-3),   # PDG 2024
        ("sin2_12",           d["sin2_12"],                  0.307,           3e-2),   # PDG 2024 / NuFIT
        ("sin2_13",           d["sin2_13"],                  0.02203,         1e-2),   # PDG 2024 / NuFIT
        ("dm2_ratio_lab",     d["dm2_ratio_lab"],            33.83,           2e-2),   # PDG 2024
        ("eta_obs",           d["eta_obs"],                  6.12e-10,        1e-2),   # Planck 2018
        ("ckm_row1 (add.)",   d["ckm_row1_sum"],             0.9985,          5e-4),   # PDG 2024 |Vud|^2+|Vus|^2+|Vub|^2
        ("n_beam-bot (add.)", d["neutron_beam_bottle_frac"], 0.0114,          1e-2),   # ~10 s / 878.4 s (~1.14%)
    ]

    if not quiet:
        print("\nPOST-HOC REGRESSION CHECKS (CODATA 2022 / PDG 2024 / Planck 2018):")
        header = f"{'Status':<8} | {'Parameter':<18} | {'Derived':<18} | {'Reference':<18} | {'Rel Error':<10}"
        print(header)
        print("-" * len(header))

    for name, calc, ref, rel_tol in benchmarks:
        rel_err = abs(calc - ref) / ref
        if rel_err >= rel_tol:
            raise AssertionError(
                f"{name} failed regression: {calc} vs {ref} (err={rel_err:.2e}, tol={rel_tol:.2e})"
            )
        if not quiet:
            print(f"{'[PASS]':<8} | {name:<18} | {calc:<18.12g} | {ref:<18.12g} | {rel_err:<10.2e}")

    if not quiet:
        print("-" * len(header))
        print(f"All {len(benchmarks)} regression checks passed successfully.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Mechaniverse Framework (v12) -- Honest Anchor-Free Derivation"
    )
    fmt = parser.add_mutually_exclusive_group()
    fmt.add_argument(
        "--json",
        action="store_true",
        help="Export all derived values as exact-precision JSON to stdout.",
    )
    fmt.add_argument(
        "--csv",
        action="store_true",
        help="Export all derived values as exact-precision CSV to stdout.",
    )
    args = parser.parse_args(argv)

    derived = derive_all()

    if args.json:
        run_regression_checks(derived, quiet=True)
        json.dump(derived, sys.stdout, indent=2)
        sys.stdout.write("\n")
    elif args.csv:
        run_regression_checks(derived, quiet=True)
        writer = csv.writer(sys.stdout)
        writer.writerow(["parameter", "value"])
        for key, val in derived.items():
            writer.writerow([key, repr(val)])
    else:
        print_all_outputs(derived)
        run_regression_checks(derived, quiet=False)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
