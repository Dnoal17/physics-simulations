from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.3,
})

FIGURES_DIR = Path("figures")


def _save(name):
    FIGURES_DIR.mkdir(exist_ok=True)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / name, dpi=300)
    plt.close()


# Potential map (heatmap and equipotential lines)
def plot_potential(phi, Lx, Ly, title="Electric Potential", name="potential.png"):
    Nx, Ny = phi.shape
    x = np.linspace(0, Lx, Nx)
    y = np.linspace(0, Ly, Ny)
    X, Y = np.meshgrid(x, y, indexing="ij")

    plt.figure(figsize=(7, 5.5))
    plt.contourf(X, Y, phi, levels=40, cmap="viridis")
    plt.colorbar(label=r"$\phi$ [V]")
    plt.contour(X, Y, phi, levels=15, colors="white", linewidths=0.6, alpha=0.7)

    plt.title(title)
    plt.xlabel("x (m)")
    plt.ylabel("y (m)")
    plt.gca().set_aspect("equal")
    _save(name)


# Potential + Electric field lines 
def plot_field(phi, Ex, Ey, Lx, Ly, title="Potential and Electric Field", name="electric_field.png"):
    Nx, Ny = phi.shape
    x = np.linspace(0, Lx, Nx)
    y = np.linspace(0, Ly, Ny)
    X, Y = np.meshgrid(x, y, indexing="ij")

    plt.figure(figsize=(7, 5.5))
    plt.contourf(X, Y, phi, levels=40, cmap="coolwarm")
    plt.colorbar(label=r"$\phi$ [V]")

    # streamplot expects (y, x) indexing, so we transpose Ex and Ey
    plt.streamplot(x, y, Ex.T, Ey.T, color="black", linewidth=0.7, density=1.2)

    plt.title(title)
    plt.xlabel("x (m)")
    plt.ylabel("y (m)")
    plt.gca().set_aspect("equal")
    _save(name)


# Convergence curve for Jacobi, Gauss-Seidel or SOR
def plot_convergence(conv_dict, title="Solver Convergence", name="convergence.png"):
    plt.figure(figsize=(7.5, 4.5))

    for label, values in conv_dict.items():
        plt.plot(values, label=label)

    plt.title(title)
    plt.xlabel("Iteration")
    plt.ylabel(r"$\phi$ at control point [V]")
    plt.legend()
    _save(name)


# O(h^2) validation
def plot_error_vs_h(h_list, err_list, name="error_vs_h.png"):
    h_arr = np.array(h_list)
    err_arr = np.array(err_list)

    plt.figure(figsize=(7, 4.5))
    plt.loglog(h_arr, err_arr, "o-", label="Numerical error")

    # Reference slope O(h^2)
    ref = err_arr[0] * (h_arr / h_arr[0])**2
    plt.loglog(h_arr, ref, "--", color="black", label=r"Reference $O(h^2)$")

    plt.title("Convergence Order Verification")
    plt.xlabel("Step size h")
    plt.ylabel("Max error [V]")
    plt.legend()
    _save(name)