import numpy as np

# Control parameters
parameters = {'w' : 0}

# HARMONIC OSCILLATOR
def harmonic_oscillator(t, y):

    # theta     = y[0]
    # dtheta_dt = y[1]

    # Inicialzie the output and parameters
    dy_dt= np.zeros(2)
    w = parameters['w']

    # Define the system of equations
    dy_dt[0] = y[1]
    dy_dt[1] = -y[0] * w**2

    return dy_dt

# SIMPLE PENDULUM
def simple_pendulum(t, y):

    # theta     = y[0]
    # dtheta_dt = y[1]

    # Inicialzie the output and parameters
    dy_dt= np.zeros(2)
    w = parameters['w']

    # Define the system of equations
    dy_dt[0] = y[1]
    dy_dt[1] = -np.sin(y[0]) * w**2

    return dy_dt

# DOUBLE PENDULUM
def double_pendulum(t, y):

    # theta_1     = y[0]
    # dtheta_1_dt = y[1]
    # theta_2     = y[2]
    # dtheta_2_dt = y[3]

    dy_dt = np.zeros(4)

    m1 = parameters['m1']
    m2 = parameters['m2']
    l1 = parameters['l1']
    l2 = parameters['l2']
    g = 9.8

    # Define the system of equations
    dy_dt[0] = y[1]

    dy_dt[1] = (-g*(2*m1 + m2)*np.sin(y[0]) - m2*g*np.sin(y[0] - 2*y[2])
        - 2*m2*np.sin(y[0] - y[2]) * (l2*y[3]**2 + l1*y[1]**2*np.cos(y[0] - y[2]))) / (
        l1*(2*m1 + m2 - m2*np.cos(2*y[0] - 2*y[2])))

    dy_dt[2] = y[3]

    dy_dt[3] = (2*np.sin(y[0] - y[2]) * (l1*y[1]**2*(m1 + m2)
            + g*(m1 + m2)*np.cos(y[0]) + l2*m2*y[3]**2*np.cos(y[0] - y[2]))) / (
            l2*(2*m1 + m2 - m2*np.cos(2*y[0] - 2*y[2])))
    
    return dy_dt