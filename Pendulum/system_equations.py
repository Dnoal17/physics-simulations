import numpy as np

# Control parameters
parameters = {'w' : 0}

# HARMONIC OSCILLATOR
def harmonic_oscillator(t, y):

    # Inicialzie the output
    dy_dt= np.zeros(2)
    w = parameters['w']

    # Define the system of equations
    dy_dt[0] = y[1]
    dy_dt[1] = -y[0] * w**2

    return dy_dt

# SIMPLE PENDULUM
def simple_pendulum(t, y):

    # Inicialzie the output
    dy_dt= np.zeros(2)
    w = parameters['w']

    # Define the system of equations
    dy_dt[0] = y[1]
    dy_dt[1] = -np.sin(y[0]) * w**2

    return dy_dt