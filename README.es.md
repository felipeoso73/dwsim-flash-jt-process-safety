# dwsim-flash-jt-process-safety

[English](README.md) | [Português](README.pt.md) | [Español](README.es.md)

Análisis de expansión isentálpica (**efecto Joule-Thomson**) y separación Flash en **DWSIM** para una mezcla de gas natural rico, integrando trazabilidad de simulación (**ISO 9001**) y criterios de seguridad de procesos (**ISO 45001**).

## 1. Configuración de la simulación

- **Simulador:** DWSIM (estado estacionario)
- **Paquete termodinámico:** Peng-Robinson (PR)
- **Alimentación (`FEED`):** `100 kmol/h` (`27.7778 mol/s` | `0.600904 kg/s`), `50 bar`, `313 K` (`40 °C`)
- **Topología:** `FEED` → Válvula de expansión (`VLV-101`) → `VALVE-OUT` → Separador Flash (`V-101`) → `V-OUT-101` / `L-OUT-101`

### Composición molar de alimentación

| Componente | Fórmula | Fracción molar |
| :--- | :---: | :---: |
| Methane | CH₄ | 0.78 |
| Ethane | C₂H₆ | 0.10 |
| Propane | C₃H₈ | 0.06 |
| n-Butane | n-C₄H₁₀ | 0.03 |
| n-Pentane | n-C₅H₁₂ | 0.02 |
| Nitrogen | N₂ | 0.01 |

## 2. Barrido de presión de salida (`VLV-101`) — Serie `313 K`

| P_out (bar) | ΔP (bar) | T_out (K) | T_out (°C) | ΔT_JT (K) | Fracción vapor | Fracción líquido | Entalpía molar (kJ/kmol) |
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

> **Nota de trazabilidad (ISO 9001):** En `40 bar` (`*`), la entalpía molar varió a `-656.457 kJ/kmol` frente a `≈ -810.197 kJ/kmol` en el resto de la serie isentálpica. Se conserva el punto para verificación del *solver* y se reportan los ajustes lineales con y sin él.

## 3. Correlación Joule-Thomson y gráfico

![Efecto Joule-Thomson: T_out vs. P_out](assets/jt_curve.png)

- **Todos los puntos (n = 9):** `T = 0.7091 · P + 279.7763` (`R² = 0.9913`)
- **Excluyendo 40 bar (n = 8):** `T = 0.6812 · P + 280.1647` (`R² = 0.9985`)

## 4. Criterios de seguridad de procesos (ISO 45001)

Entre `45–5 bar` a `313 K`, la expansión permanece en fase vapor (`ΔT_JT = -29.91 K`). Una corrida de referencia más fría (`T_in = 283 K`, `P_out = 25 bar`) alcanzó `268.632 K` (`-4.52 °C`) con `V+L` (`94.93%` vapor / `5.07%` líquido), destacando riesgo de formación de hidratos, fragilización por baja temperatura y drenaje de condensados en `V-101`.

## 5. Estructura del repositorio

- `README.md` / `README.pt.md` / `README.es.md`
- `assets/jt_curve.png`
- `scripts/plot_jt.py`
- `simulation/flash_jt_rich_gas.dwxmz`
