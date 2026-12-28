# dwsim-flash-jt-process-safety

[English](README.md) | [Português](README.pt.md) | [Español](README.es.md)

Análise de expansão isentálpica (**efeito Joule-Thomson**) e separação Flash no **DWSIM** para uma mistura de gás natural rico, integrando rastreabilidade de simulação (**ISO 9001**) e critérios de segurança de processos (**ISO 45001**).

## 1. Configuração da simulação

- **Simulador:** DWSIM (estado estacionário)
- **Pacote termodinâmico:** Peng-Robinson (PR)
- **Alimentação (`FEED`):** `100 kmol/h` (`27.7778 mol/s` | `0.600904 kg/s`), `50 bar`, `313 K` (`40 °C`)
- **Fluxograma:** `FEED` → Válvula de expansão (`VLV-101`) → `VALVE-OUT` → Vaso de Flash (`V-101`) → `V-OUT-101` / `L-OUT-101`

### Composição molar da alimentação

| Componente | Fórmula | Fração molar |
| :--- | :---: | :---: |
| Methane | CH₄ | 0.78 |
| Ethane | C₂H₆ | 0.10 |
| Propane | C₃H₈ | 0.06 |
| n-Butane | n-C₄H₁₀ | 0.03 |
| n-Pentane | n-C₅H₁₂ | 0.02 |
| Nitrogen | N₂ | 0.01 |

## 2. Varredura de pressão de saída (`VLV-101`) — Série `313 K`

| P_out (bar) | ΔP (bar) | T_out (K) | T_out (°C) | ΔT_JT (K) | Fração vapor | Fração líquido | Entalpia molar (kJ/kmol) |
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

> **Nota de rastreabilidade (ISO 9001):** Em `40 bar` (`*`), a entalpia molar deslocou-se para `-656.457 kJ/kmol` em comparação a `≈ -810.197 kJ/kmol` no restante da série isentálpica. O ponto é mantido para verificação do *solver* e os ajustes lineares são reportados com e sem ele.

## 3. Correlação Joule-Thomson e gráfico

![Efeito Joule-Thomson: T_out vs. P_out](assets/jt_curve.png)

- **Todos os pontos (n = 9):** `T = 0.7091 · P + 279.7763` (`R² = 0.9913`)
- **Excluindo 40 bar (n = 8):** `T = 0.6812 · P + 280.1647` (`R² = 0.9985`)

## 4. Notas de segurança de processos (ISO 45001)

Na faixa de `45–5 bar` a `313 K`, a expansão permanece em fase vapor (`ΔT_JT = -29.91 K`). Uma corrida de referência mais fria (`T_in = 283 K`, `P_out = 25 bar`) atingiu `268.632 K` (`-4.52 °C`) com `V+L` (`94.93%` vapor / `5.07%` líquido), evidenciando risco de formação de hidratos, verificação de fragilização por baixa temperatura e drenagem de condensados em `V-101`.

## 5. Estrutura do repositório

- `README.md` / `README.pt.md` / `README.es.md`
- `assets/jt_curve.png`
- `scripts/plot_jt.py`
- `simulation/flash_jt_rich_gas.dwxmz`
