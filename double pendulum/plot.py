from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

FIGURES_DIR = Path(__file__).parent / "figures"

# Function saving the figures
def _save(name):
    FIGURES_DIR.mkdir(exist_ok=True)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / name, dpi=300)
    plt.close()

# Plot of angles vs time
def plot_angles(t, y):
    plt.figure(figsize=(8, 4))
    plt.plot(t, y[:, 0], color="#2563eb", label=r"$\theta_1(t)$")
    plt.plot(t, y[:, 1], color="#ea580c", label=r"$\theta_2(t)$")
    plt.title("Trajecotories")
    plt.xlabel("t (s)")
    plt.ylabel("θ (rad)")
    plt.legend()
    _save("angles.png")

# Plot of the evolution of energy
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

# Plot of the trajectory of the double pendulum
def plot_trajectory(t, y, parameters):
    _, _, _, l1, l2 = parameters
    x1 = l1 * np.sin(y[:, 0])
    y1 = -l1 * np.cos(y[:, 0])
    x2 = x1 + l2 * np.sin(y[:, 1])
    y2 = y1 - l2 * np.cos(y[:, 1])

    # Color bar indicating time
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

# Plot of the trajectory in phase space
def plot_phase_space(y):
    plt.figure(figsize=(12, 5))

    # Péndulo 1
    plt.subplot(1, 2, 1)
    plt.plot(y[:, 0], y[:, 2], lw=0.8)
    plt.plot(y[0, 0], y[0, 2], "o", color="black", label="t = 0")
    plt.title(r"Phase Space: Pendulum 1")
    plt.xlabel(r"$\theta_1$ (rad)")
    plt.ylabel(r"$\omega_1$ (rad/s)")
    plt.legend()

    # Péndulo 2
    plt.subplot(1, 2, 2)
    plt.plot(y[:, 1], y[:, 3], lw=0.8)
    plt.plot(y[0, 1], y[0, 3], "o", color="black", label="t = 0")
    plt.title(r"Phase Space: Pendulum 2")
    plt.xlabel(r"$\theta_2$ (rad)")
    plt.ylabel(r"$\omega_2$ (rad/s)")
    plt.legend()

    _save("phase_space.png")

# Plot the evolution of two trajectories with a small variation in initial conditions (sensitivity to initial conditions)
def plot_sensitivity(t, y, y2):
    diff = np.abs(y2[:, 1] - y[:, 1])

    plt.figure(figsize=(8, 6))

    # Trajectory 1vs2
    plt.subplot(2, 1, 1)
    plt.plot(t, y[:, 1], label=r"$\theta_2(t)$ ($Y_0$)")
    plt.plot(t, y2[:, 1], "--", label=r"$\theta_2(t)$ ($Y_0 + \varepsilon$)")
    plt.title("Sensitivity to Initial Conditions")
    plt.ylabel(r"$\theta_2$ (rad)")
    plt.legend()

    # Logaritmic divergence
    plt.subplot(2, 1, 2)
    plt.plot(t, diff)
    plt.yscale("log")
    plt.xlabel("t (s)")
    plt.ylabel(r"$|\Delta \theta_2(t)|$ (rad)")

    _save("sensitivity.png")