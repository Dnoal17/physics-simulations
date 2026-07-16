import matplotlib.pyplot as plt
import os
import numpy as np
from matplotlib.animation import FuncAnimation

def plot_solution(T, X, theta_0, w, name):

    X_exact = theta_0 * np.cos(w * T)

    plt.figure(figsize=(8, 5))

    plt.plot(T, X, label = "Simple pendulum")
    plt.plot(T, X_exact, "--", label = "Harmonic aproximation")

    plt.xlabel("t (s)")
    plt.ylabel("θ (rad)")

    plt.xlim(T[0], T[-1])

    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(os.path.join("figures", f"{name}.png"), dpi=300, bbox_inches="tight")
    plt.close()

def plot_error(T, error_1, error_2):

    plt.figure(figsize=(8, 5))

    plt.plot(T, error_1, label = 'Small angle')
    plt.plot(T, error_2, label = 'Large angle')

    plt.xlabel('t (s)')
    plt.ylabel('Error (rad)')

    plt.xlim(T[0], T[-1])
    
    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(os.path.join("figures", "error.png"), dpi=300, bbox_inches="tight")
    plt.close()

def plot_double_pendulum(T, X_1, X_2):

    plt.figure(figsize=(8, 5))

    plt.plot(T, X_1, label = "θ_1")
    plt.plot(T, X_2, "--", label = "θ_2")

    plt.xlabel("t (s)")
    plt.ylabel("θ (rad)")

    plt.xlim(T[0], T[-1])

    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(os.path.join("figures", "double_pendulum.png"), dpi=300, bbox_inches="tight")
    plt.close()

def plot_energy(T, K, U, E):

    plt.figure(figsize=(8, 5))

    plt.plot(T, U, label = "Potencial")
    plt.plot(T, K, label = "Kinetic")
    plt.plot(T, E, label = "Energy")

    plt.xlabel("t (s)")
    plt.ylabel("E (J)")

    plt.xlim(T[0], T[-1])

    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(os.path.join("figures", "energy.png"), dpi=300, bbox_inches="tight")
    plt.close()