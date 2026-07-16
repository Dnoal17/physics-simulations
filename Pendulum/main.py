import numpy as np

from numerics.ode_solvers.rk4 import rk4_step
from system_equations import simple_pendulum, double_pendulum, parameters
from plots import plot_solution, plot_error, plot_double_pendulum, plot_energy

#===============================
# VALIDITY OF SIN(THETA) ~ THETA
#===============================

# Inicialize the global parameters
parameters["w"] = 2
t = 0.0
tf = 15
dt = 0.01
T = np.arange(0.0, tf + dt, dt)

# SMALL ANGLE: theta_0 = 0.1 rad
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


# LARGE ANGLE: theta = 1.5 rad
# Inicialize the variables
X = np.zeros(len(T))
y = np.array([1.5, 0.0])
error_2 = np.zeros(len(T))

# Iterate with RK4 Algorithm
for i, t in enumerate(T):

    X[i] = y[0]
    y = rk4_step(t, dt, y, simple_pendulum)

    # Error estimation with the exact solution
    harmonic_aprox = 1.5 * np.cos(parameters['w'] * T[i])
    error_2[i] = abs(X[i] - harmonic_aprox)

plot_solution(T, X, 1.5, parameters["w"], 'large_angle')
plot_error(T, error_1, error_2)


#===========================================
# NUMERICAL SOLUTION FOR THE DOUBLE PENDULUM
#===========================================

# Inicialize the parameters
parameters['m1'] = 1
parameters['m2'] = 1
parameters['l1'] = 1
parameters['l2'] = 1

m1, m2, l1, l2, g = (
    parameters['m1'],
    parameters['m2'],
    parameters['l1'],
    parameters['l2'], 
    9.8)

t = 0.0
tf = 20
dt = 0.01
T = np.arange(0.0, tf + dt, dt)

# Solve the double pendulum movement
X_1 = np.zeros(len(T))
X_2 = np.zeros(len(T))
V_1 = np.zeros(len(T))
V_2 = np.zeros(len(T))

U = np.zeros(len(T))
K = np.zeros(len(T))
E = np.zeros(len(T))

# Initial conditions
y = np.array([0.3, 0.5, 1.2, -0.2])

# Iterate with RK4 Algorithm
for i, t in enumerate(T):
    X_1[i] = y[0]
    V_1[i] = y[1]
    X_2[i] = y[2]
    V_2[i] = y[3]
    y = rk4_step(t, dt, y, double_pendulum)

    # Determine the energy
    U[i] = (m1 + m2)*g*l1*(1 - np.cos(y[0])) + m2*g*l2*(1 - np.cos(y[2]))
    K[i] = 0.5*(m1 + m2)*l1**2*y[1]**2 + 0.5*m2*l2**2*y[3]**2 + m2*l1*l2*y[1]*y[3]*np.cos(y[0] - y[2])

E = U + K

# Final plots
plot_double_pendulum(T, X_1, X_2)
plot_energy(T, K, U, E)