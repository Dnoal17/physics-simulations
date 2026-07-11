import matplotlib.pyplot as plt
import numpy as np


import matplotlib.pyplot as plt
import numpy as np

def plot_solution(T, X, theta_0, w, name):

    X_exact = theta_0 * np.cos(w * T)

    plt.figure(figsize=(8, 5))

    plt.plot(T, X, label="RK4")
    plt.plot(T, X_exact, "--", label="Analytical")

    plt.xlabel("t (s)")
    plt.ylabel("θ (rad)")

    plt.xlim(T[0], T[-1])

    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(f"{name}.png", dpi=300, bbox_inches="tight")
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

    plt.savefig("error.png", dpi=300, bbox_inches="tight")
    plt.close()