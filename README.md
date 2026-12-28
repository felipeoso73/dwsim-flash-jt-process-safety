# dwsim-flash-jt-process-safety

[English](README.md) | [Português](README.pt.md) | [Español](README.es.md)

Isenthalpic expansion (**Joule-Thomson effect**) and Flash separation analysis in **DWSIM** for a rich natural gas mixture, integrating simulation traceability (**ISO 9001**) and process safety criteria (**ISO 45001**).

## 1. Simulation Setup

- **Simulator:** DWSIM (steady state)
- **Thermodynamic package:** Peng-Robinson (PR)
- **Feed (`FEED`):** `100 kmol/h` (`27.7778 mol/s` | `0.600904 kg/s`), `50 bar`, `313 K` (`40 °C`)
- **Flowsheet:** `FEED` → Expansion valve (`VLV-101`) → `VALVE-OUT` → Flash separator (`V-101`) → `V-OUT-101` / `L-OUT-101`

### Feed Molar Composition

| Component | Formula | Mole fraction |
| :--- | :---: | :---: |
| Methane | CH₄ | 0.78 |
| Ethane | C₂H₆ | 0.10 |
| Propane | C₃H₈ | 0.06 |
| n-Butane | n-C₄H₁₀ | 0.03 |
| n-Pentane | n-C₅H₁₂ | 0.02 |
| Nitrogen | N₂ | 0.01 |

## 2. Outlet Pressure Sweep (`VLV-101`) — `313 K` Series

| P_out (bar) | ΔP (bar) | T_out (K) | T_out (°C) | ΔT_JT (K) | Vapor frac. | Liquid frac. | Molar enthalpy (kJ/kmol) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 45 | 5 | 310.254 | 37.10 | -2.75 | 1.00 | 0.00 | -810.197 |
| 40 | 10 | 310.207 | 37.06 | -2.79 | 1.00 | 0.00 | -656.457* |
| 35 | 15 | 304.121 | 30.97 | -8.88 | 1.00 | 0.00 | -810.195 |
| 30 | 20 | 300.884 | 27.73 | -12.12 | 1.00 | 0.00 | -810.198 |
| 25 | 25 | 297.536 | 24.39 | -15.46 | 1.00 | 0.00 | -810.197 |
| 20 | 30 | 294.079 | 20.93 | -18.92 | 1.00 | 0.00 | -810.197 |
| 15 | 35 | 290.516 | 17.37 | -22.48 | 1.00 | 0.00 | -810.197 |
| 10 | 40 | 286.852 | 13.70 | -26.15 | 1.00 | 0.00 | -810.197 |
| 5 | 45 | 283.090 | 9.94 | -29.91 | 1.00 | 0.00 | -810.196 |

> **Traceability note (ISO 9001):** At `40 bar` (`*`), molar enthalpy shifted to `-656.457 kJ/kmol` compared to `≈ -810.197 kJ/kmol` across the rest of the isenthalpic series. The point is retained for solver verification and linear fits are reported with and without it.

## 3. Joule-Thomson Correlation & Plot

![Joule-Thomson Effect: T_out vs. P_out](assets/jt_curve.png)

- **All points (n = 9):** `T = 0.7091 · P + 279.7763` (`R² = 0.9913`)
- **Excluding 40 bar (n = 8):** `T = 0.6812 · P + 280.1647` (`R² = 0.9985`)

## 4. Process Safety Notes (ISO 45001)

Across `45–5 bar` at `313 K`, expansion remains single-phase vapor (`ΔT_JT = -29.91 K`). A colder reference run (`T_in = 283 K`, `P_out = 25 bar`) reached `268.632 K` (`-4.52 °C`) with `V+L` (`94.93%` vapor / `5.07%` liquid), highlighting hydrate formation risk, low-temperature material embrittlement checks, and condensate drainage in `V-101`.

## 5. Repository Layout

- `README.md` / `README.pt.md` / `README.es.md`
- `assets/jt_curve.png`
- `scripts/plot_jt.py`
- `simulation/flash_jt_rich_gas.dwxmz`
