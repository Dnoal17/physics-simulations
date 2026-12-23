import numpy as np
from physics import simulate
from plot import plot_angles, plot_energy, plot_trajectory,plot_phase_space, plot_sensitivity

# Physical parameters: (g, m1, m2, l1, l2)
PARAMETERS = (9.81, 1.0, 1.0, 1.0, 1.0)

# Initial values: [theta1, theta2, omega1, omega2]
Y0 = np.array([np.pi / 2, np.pi / 2, 0.0, 0.0])

# Test sensitivity to initial conditions
eps = np. array([1e-4, 0, 0, 0]) 

# Simulation parameters
t_max= 25.0
dt = 0.01

def main():

    # Run simulations
    y, t, K, V, E = simulate(Y0, PARAMETERS, t_max, dt)
    y2, t2, K2, V2, E2 = simulate(Y0 + eps, PARAMETERS, t_max, dt)

    # Plot figures
    plot_angles(t, y)
    plot_energy(t, K, V, E)
    plot_trajectory(t, y, PARAMETERS)
    plot_phase_space(y)
    plot_sensitivity(t, y, y2)

main()