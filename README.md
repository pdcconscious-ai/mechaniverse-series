# The Mechaniverse: Discrete 5D Regge–Teitelboim Geometry & Induced Gravity

> **One geometric input (`†_bp`). Zero fitted parameters. Zero external anchors.**  
> **Verify the entire constant chain:** `python3 mechaniverse_verify_v12.py`

---

## Core Proposition

Standard continuum physics treats `α⁻¹`, `m_p/m_e`, `G`, `ħ`, `c`, quark/lepton mass hierarchies, and the cosmological constant as independent empirical inputs. 

The **Mechaniverse** tests whether these quantities emerge as mechanical projections of a discrete, tension-bearing 5D hyper-lattice (`R_4 ⊂ R_5`) governed by a single closed algebraic tension-to-yield input:

```text
†_bp = (2π + 1/(2 × 2²)) - (2π√2 + 1/(2 × 3²))⁻¹
     = [576π²√2 + 4π(4 + 9√2) - 143] / (288π√2 + 8)
     = 6.2963450152...
```

Under unit-scale density normalization (`m_y = 1`) and binary recursion symmetry (`Ξ = 2m_y = 2`, `N = 5`), every structural count (`N² = 25`, `(2N)² = 100`, `2N = 10`, `Ξ³ = 8`, `Ξ⁴ = 16`) and downstream observable flows strictly forward without post-hoc fitting.

---

## Anchor-Free Verification Suite (`mechaniverse_verify_v12.py`)

The standalone verification script (`mechaniverse_verify_v12.py`) uses **pure Python 3 (standard library only)** with **zero external anchors, zero SI inputs, and zero fitted parameters**, isolating all CODATA/PDG/Planck checks inside a post-hoc regression suite:

```bash
# Full console derivation across all 7 sectors + 20-point experimental regression check
python3 mechaniverse_verify_v12.py

# Export exact-precision derived values to JSON or CSV
python3 mechaniverse_verify_v12.py --json
python3 mechaniverse_verify_v12.py --csv
```

---

## Primary Predictions & Predeclared Falsifiability Criteria

| Sector / Observable | Mechaniverse Output | Experimental Benchmark | Residual / Status | Falsification Criterion |
| :--- | :--- | :--- | :--- | :--- |
| **Inverse Fine-Structure (`α_lab⁻¹`)** | `137.03599956` | `137.03599918` (CODATA 2022) | **`+2.77 ppb`** | Two-layer bulk EL (`99.84%`) + `S_wall` (`0.16%`) closure |
| **NIST vs. BIPM `G`-Split (`δ_theo`)** | `0.00023484` | `0.00023369` (NIST-14 / BIPM-07) | **`1.15e-6` diff** | Null split across matched torsion balances (`2N = 10`) |
| **Electron `g`-Factor (`g_e`)** | `2.00231930434` | `2.00231930436` (CODATA 2022) | **`-1.8e-11` rel.** | Built-in Euclidean regulator `D_E(k) = (T_0 k² + C_s λ² k⁴)⁻¹` |
| **Muon `g`-Factor (`g_μ`, FNAL)** | `2.0023318458` | `2.0023318412` (Fermilab E989) | **`+2.3 ppb`** (`55×` inside σ) | J-PARC E34 (`γ=3.01`) ≠ `+110 ppb` or TeV `g_μ` ↛ `g_e` |
| **Proton/Electron Mass (`m_p/m_e`)** | `1836.15248` (`1836.14016` PDE) | `1836.15267` (CODATA 2022) | **`-0.10 ppm`** (`-6.8 ppm` PDE) | Closed-form ansatz & 2-layer Kähler–Dirac BVP + `Cap(R_5)=50` |
| **Proton Charge Radius (`r_p`)** | `0.841253 fm` | `0.8414 ± 0.0019 fm` (CODATA) | **`+21 ppm`** vs. `4λ̄_p` | Derived from `4λ_char(1 - α_lab + 5H)` without `L_had` |
| **Weak Mixing (`sin²θ_eff`)** | `0.231462` | `0.23153 ± 0.00016` (LEP/SLD) | **`-0.43σ`** | Return-loop geometry + `4H` Z-pole coordinate tax |
| **`Z⁰` & `W±` Boson Masses** | `91.1874` / `80.3680 GeV` | `91.1876` / `80.3692 GeV` (PDG) | **`-0.11σ` / `-0.09σ`** | `-5H` Z-propagator shift & 1-loop Sirlin closure |
| **Neutrino Hierarchy & `0νββ`** | Normal (`1.43–3.84 meV`) | `< 10–15 meV` (LEGEND/nEXO) | **Strict Null** | Inverted ordering or confirmed `m_ββ > 4 meV` |
| **SPARC 175-Galaxy RAR** | `0.2146 dex` scatter | `0.2135 dex` (SPARC catalog) | **`-0.0346 dex` offset** | Zero per-galaxy fit parameters (`F(x²) = x² - 2x + 2ln(1+x)`) |
| **2-Qubit Entangling Gate Floor** | `7.646e-5` (`H`) | `~8.4e-5` (Current physical records) | **Hardware Limit** | Uncorrected physical 2Q gate sustaining error `< 7.6e-5` |
| **Strict Structural Nulls** | `θ_QCD = 0`, `r_B = 0`, `c_GW = c` | `< 10⁻¹⁰`, `< 0.036`, `< 10⁻¹⁵` | **Exact Symmetries** | Non-zero `θ_QCD`, primordial B-modes, or birefringence |

---

## Provenance Separation & Open Bridges

To maintain strict separation between closed mathematical derivations, candidate extensions, and open numerical work across Papers 1–6:
1. **Closed Anchor-Free Derivations:** `†_bp → Σ_J, λ_char, H, J, m_s, α_lab⁻¹, δ_theo, g_e`, Regge–Teitelboim induced GR + dark-matter embedding stress `τ^μν`, Stückelberg completion, and ghost elimination (verified directly in `mechaniverse_verify_v12.py`).
2. **Candidate Addendum Extensions (Isolated in Section 8 of Script):** Velocity-load capacity sharing `a_ℓ(γ)` (Paper 2) and first-row CKM unitarity / neutron beam-bottle scaling (Paper 4).
3. **Open Microscopic Bridges:** Full 3D `128³` `Z_i ∈ ℂ³` lattice `SU(3)` solver for dynamical quark pole masses, microscopic derivation of the `H K_wall` dissipative kernel, and full `CLASS`/`CAMB` `C_ℓ^TT/TE/EE` Boltzmann integration.

---

## The Six-Part Monograph Series (PDFs & Zenodo DOIs)

1. **Paper 1 (v23):** *Discrete 5D Regge–Teitelboim Geometry and Induced Gravity: Emergent Constants, Constrained Spectrum, Stückelberg Shift Invariance, and Astrophysical Bounds*  
   DOI: `10.5281/zenodo.24725955`

2. **Paper 2 (v19):** *The Electromagnetic Sector, Fine-Structure Consistency, and Universal Lepton and Nucleon g-Factors in the 5D Mechaniverse*  
   DOI: `10.5281/zenodo.24722941`

3. **Paper 3 (v19):** *Biharmonic Hadron Scaling, Quark Topology, and the Strong Sector in the 5D Mechaniverse*  
   DOI: `10.5281/zenodo.24724071`

4. **Paper 4 (v20):** *The Weak Sector, Electroweak Bosons, Higgs Breathing Mode, and Neutrino Hierarchy in the 5D Mechaniverse*  
   DOI: `10.5281/zenodo.24724675`

5. **Paper 5 (v21):** *Cosmological Constant Cancellation, Cosmic Microwave Background Thermodynamics, and Regge–Teitelboim Galactic Halos in the 5D Mechaniverse*  
   DOI: `10.5281/zenodo.24729801`

6. **Paper 6 (v26/v27):** *Quantum Hardware Limits, Hawking Re-Freezing Thermodynamics, R_5 Bell Non-Locality, and the Unified Falsifiability Matrix in the 5D Mechaniverse*  
   DOI: `10.5281/zenodo.25363939`

---

## License

The verification suite (`mechaniverse_verify_v12.py`) is released under the **MIT License**. Please cite the corresponding Zenodo DOIs when referencing the theoretical papers.
