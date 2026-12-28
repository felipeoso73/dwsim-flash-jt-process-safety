from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    # Outlet pressure sweep data (FEED: 50 bar, 313 K, Peng-Robinson)
    p_out_bar = np.array([45, 40, 35, 30, 25, 20, 15, 10, 5], dtype=float)
    t_out_k = np.array([
        310.254,
        310.207,  # Traceability note: enthalpy shifted to -656.457 kJ/kmol
        304.121,
        300.884,
        297.536,
        294.079,
        290.516,
        286.852,
        283.090,
    ])
    t_in_k = 313.0
    delta_t_k = t_out_k - t_in_k

    # Linear fit: all points (n = 9)
    m_all, b_all = np.polyfit(p_out_bar, t_out_k, 1)
    pred_all = m_all * p_out_bar + b_all
    r2_all = 1.0 - np.sum((t_out_k - pred_all) ** 2) / np.sum((t_out_k - np.mean(t_out_k)) ** 2)

    # Linear fit: excluding 40 bar outlier (n = 8)
    mask = p_out_bar != 40
    m_clean, b_clean = np.polyfit(p_out_bar[mask], t_out_k[mask], 1)
    pred_clean = m_clean * p_out_bar[mask] + b_clean
    r2_clean = 1.0 - np.sum((t_out_k[mask] - pred_clean) ** 2) / np.sum(
        (t_out_k[mask] - np.mean(t_out_k[mask])) ** 2
    )

    print(f"All points (n=9):       T = {m_all:.4f}*P + {b_all:.4f}  (R^2 = {r2_all:.4f})")
    print(f"Excluding 40 bar (n=8): T = {m_clean:.4f}*P + {b_clean:.4f}  (R^2 = {r2_clean:.4f})")

    assets_dir = Path("assets")
    assets_dir.mkdir(parents=True, exist_ok=True)

    # Figure 1: T_out vs. P_out (linked from README.md)
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    ax.plot(p_out_bar, t_out_k, "o-", linewidth=2, label="DWSIM (VALVE-OUT)")
    ax.scatter([40], [310.207], s=90, zorder=5, label="40 bar (enthalpy shift note)")
    ax.plot(
        p_out_bar,
        m_clean * p_out_bar + b_clean,
        "--",
        linewidth=1.8,
        label=f"Linear fit excl. 40 bar (R²={r2_clean:.4f})",
    )
    ax.invert_xaxis()
    ax.set_xlabel("Outlet pressure, P_out (bar)")
    ax.set_ylabel("Outlet temperature, T_out (K)")
    ax.set_title("Joule-Thomson Sweep — Rich Natural Gas (FEED: 50 bar, 313 K, PR)")
    ax.grid(True, linestyle=":", alpha=0.6)
    ax.legend()
    fig.tight_layout()
    fig.savefig(assets_dir / "jt_curve.png", dpi=220)
    plt.close(fig)

    # Figure 2: Delta T_JT vs. Delta P (optional extra for repo)
    delta_p_bar = 50.0 - p_out_bar
    fig, ax = plt.subplots(figsize=(8.5, 4.5))
    ax.plot(delta_p_bar, delta_t_k, "s-", linewidth=2, label="ΔT_JT = T_out - 313 K")
    ax.set_xlabel("Pressure drop, ΔP (bar)")
    ax.set_ylabel("Temperature change, ΔT_JT (K)")
    ax.set_title("Isenthalpic Cooling Profile (VLV-101)")
    ax.grid(True, linestyle=":", alpha=0.6)
    ax.legend()
    fig.tight_layout()
    fig.savefig(assets_dir / "jt_delta_t.png", dpi=220)
    plt.close(fig)

    print("Saved assets/jt_curve.png and assets/jt_delta_t.png")


if __name__ == "__main__":
    main()
