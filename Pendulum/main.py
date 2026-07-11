import numpy as np

from numerics.ode_solvers.rk4 import rk4_step
from system_equations import harmonic_oscillator, simple_pendulum, parameters
from plots import plot_solution, plot_error

# Inicialize the global parameters
parameters["w"] = 2
t = 0.0
tf = 15
dt = 0.01
T = np.arange(0.0, tf + dt, dt)

#=====================================
# SMALL ANGLE (theta_0 = 0.1 rad)
#=====================================

# Inicialize the variables
X = np.zeros(len(T))
y = np.array([0.1, 0.0])
error_1 = np.zeros(len(T))

# Iterate through all the steps and solve numerically
for i, t in enumerate(T):
    X[i] = y[0]
    y = rk4_step(t, dt, y, simple_pendulum)

    # Error estimation with the exact solution
    harmonic_aprox = 0.1 * np.cos(parameters['w'] * T[i])
    error_1[i] = abs(X[i] - harmonic_aprox)

plot_solution(T, X, 0.1, parameters["w"], 'small_angle')


#=====================================
# NOT SMALL ANGLE (theta = 1.5 rad)
#=====================================

# Inicialize the variables
X = np.zeros(len(T))
y = np.array([1.5, 0.0])
error_2 = np.zeros(len(T))

for i, t in enumerate(T):
    X[i] = y[0]
    y = rk4_step(t, dt, y, simple_pendulum)

    # Error estimation with the exact solution
    harmonic_aprox = 1.5 * np.cos(parameters['w'] * T[i])
    error_2[i] = abs(X[i] - harmonic_aprox)

plot_solution(T, X, 1.5, parameters["w"], 'large_angle')

plot_error(T, error_1, error_2)