import numpy as np
from physics import simulate
from plot import plot_angles, plot_energy, plot_trajectory

# Physical parameters: (g, m1, m2, l1, l2)
PARAMETERS = (9.81, 1.0, 1.0, 1.0, 1.0)

# Initial values: [theta1, theta2, omega1, omega2]
Y0 = np.array([np.pi / 2, np.pi / 2, 0.0, 0.0])

# Simulation parameters
t_max= 25.0
dt = 0.01

def main():
    y, t, K, V, E = simulate(Y0, PARAMETERS, t_max, dt)
    max_drift = np.max(np.abs(E - E[0]))
    print(f"Energía inicial: {E[0]:.6f} J")
    print(f"Deriva máxima |E(t) - E(0)|: {max_drift:.3e} J")
    plot_angles(t, y)
    plot_energy(t, K, V, E)
    plot_trajectory(t, y, PARAMETERS)

if __name__ == "__main__":
    main()