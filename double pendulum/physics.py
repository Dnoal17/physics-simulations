import numpy as np
import math as m
from numerics.ode_solvers.rk4 import rk4_step 

# Euler-Lagrange equations to later integrate through RK4 algorithm
def euler_lagrange(inputs, parameters):

    # Define some useful variables
    theta1, theta2, omega1, omega2 = inputs
    g, m1, m2, l1, l2 = parameters
    delta = theta1 - theta2

    # System of equations
    domega1_dt = (
        -m2 * l2 * m.sin(delta) * omega2**2
        - m2 * l1 * m.cos(delta) * m.sin(delta) * omega1**2
        + m2 * g * m.sin(theta2) * m.cos(delta)
        - (m1 + m2) * g * m.sin(theta1)
    ) / (l1 * (m1 + m2 * m.sin(delta)**2))

    domega2_dt = (
        (m1 + m2) * l1 * m.sin(delta) * omega1**2
        + m2 * l2 * m.sin(delta) * m.cos(delta) * omega2**2
        + (m1 + m2) * g * m.cos(theta1) * m.sin(delta)
    ) / (l2 * (m1 + m2 * m.sin(delta)**2))

    output = np.array([omega1, omega2, domega1_dt, domega2_dt])

    return output


# Function that evaluates kinetic, potential and total energy
def energy(inputs, parameters):

    # Define some useful variables
    theta1, theta2, omega1, omega2 = inputs
    g, m1, m2, l1, l2 = parameters
    delta = theta1 - theta2

    # Kinetic, potential and total energy
    K = (
        0.5 * (m1 + m2) * (l1 * omega1)**2
        + 0.5 * m2 * (l2 * omega2)**2
        + m2 * l2 * l1 * omega1 * omega2 * m.cos(delta)
        )

    # Zero of potential defined at the minimum hight of the pendulum
    V = (m1 + m2) * g * l1 * (1 - m.cos(theta1)) + m2 * g * l2 * (1 - m.cos(theta2))    
    
    E = K + V

    return K, V, E

# Function runing the simulations
def simulate(y0, parameters, t_max, dt):

    # Calculate the number of instants where physical quantities are to be evaluated
    n_steps = int(t_max / dt)

    # Define arrays containging physical quantities are to be stored
    t = np.zeros(n_steps + 1)
    y = np.zeros((n_steps + 1, 4))
    E = np.zeros(n_steps + 1)
    K = np.zeros(n_steps + 1)
    V = np.zeros(n_steps + 1)

    #Initialize the outputs
    y[0] = y0
    K[0], V[0], E[0] = energy(y[0], parameters)

    # Define the function derivad the way needed for the rk4 algortihm (find algorithm in numerical methods repostory)
    def derivad(t_i,y_i):

        return euler_lagrange(y_i, parameters)

    # Iterate through a loop
    for i in range(1, n_steps + 1):

        t[i] = i * dt
        y[i] = rk4_step(t[i-1], dt, y[i-1], derivad)
        K[i], V[i], E[i] = energy(y[i], parameters)

    return y, t, K, V, E