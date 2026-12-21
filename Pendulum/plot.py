from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

FIGURES_DIR = Path("figures")

def _save(name):
    FIGURES_DIR.mkdir(exist_ok=True)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / name, dpi=300)
    plt.close()


def plot_angles(t, y):
    plt.figure(figsize=(8, 4))
    plt.plot(t, y[:, 0], color="#2563eb", label=r"$\theta_1(t)$")
    plt.plot(t, y[:, 1], color="#ea580c", label=r"$\theta_2(t)$")
    plt.title("Trajecotries")
    plt.xlabel("t (s)")
    plt.ylabel("θ (rad)")
    plt.legend()
    _save("angles.png")


def plot_energy(t, K, V, E):
    plt.figure(figsize=(8, 4))
    plt.plot(t, K, color="#2563eb", label="K")
    plt.plot(t, V, color="#ea580c", label="V")
    plt.plot(t, E, "--", color="black", label="E")
    plt.title("Energy Conservation")
    plt.xlabel("t (s)")
    plt.ylabel("Energy (J)")
    plt.legend(ncol=3)

    _save("energy.png")


def plot_trajectory(t, y, parameters):
    _, _, _, l1, l2 = parameters
    x1 = l1 * np.sin(y[:, 0])
    y1 = -l1 * np.cos(y[:, 0])
    x2 = x1 + l2 * np.sin(y[:, 1])
    y2 = y1 - l2 * np.cos(y[:, 1])

    plt.figure(figsize=(6.5, 6))
    plt.scatter(x2, y2, c=t, cmap="viridis", s=1.5)
    plt.plot([0, x1[0], x2[0]], [0, y1[0], y2[0]], "o-", color="black", label="t = 0")
    plt.colorbar(label="t (s)")

    limit = l1 + l2 + 0.25
    plt.xlim(-limit, limit)
    plt.ylim(-limit, limit)
    plt.gca().set_aspect("equal")

    plt.title("Double Pendulum Trajectory")
    plt.xlabel("x (m)")
    plt.ylabel("y (m)")
    plt.legend()
    _save("trajectory.png")