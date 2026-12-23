from pathlib import Path
import numpy as np
from numerics.ode_solvers.poisson_2D import solver_poisson_2d
from physics import (
    build_grid,
    electric_field,
    dipole_point,
    ring,
    exact_laplace_box,
    compute_error,
)
from plot import (
    plot_potential,
    plot_field,
    plot_convergence,
    plot_error_vs_h,
)

# All magnitudes are expressed in IS units
# Solver_poisson function can be found in numerical_methods repository

DATA_DIR = Path(__file__).parent / "data"


def main():
    DATA_DIR.mkdir(exist_ok=True)
    summary_path = DATA_DIR / "laplace_convergence_summary.txt"

    # ==========================================================
    # 1. COMPARISON WITH THE EXACT SOLUTION: Laplace box with sinusoidal top lid
    #    (Compare Jacobi, Gauss-Seidel, and SOR)
    # ==========================================================

    # Define parameters
    Lx, Ly = 1.0, 1.0
    h = 0.02
    V0 = 100.0
    omega = 1.8

    # Build the grid
    phi_0, p, h = build_grid(Lx, Ly, h)
    Nx, Ny = phi_0.shape
    x = np.linspace(0, Lx, Nx)

    # Boundary condition at top lid (y = Ly)
    phi_0[:, -1] = V0 * np.sin(np.pi * x / Lx)

    # Control point
    i_mid, j_mid = Nx // 2, Ny // 2

    # Obtain the convergence with each method (1 == Jacobi, 2 == Gauss-Seidel, 3 == SOR)
    phi_jac, conv_jac = solver_poisson_2d(1, phi_0, p, h, i_mid, j_mid, omega)
    phi_gs, conv_gs = solver_poisson_2d(2, phi_0, p, h, i_mid, j_mid, omega)
    phi_sor, conv_sor = solver_poisson_2d(3, phi_0, p, h, i_mid, j_mid, omega)

    # Compute the error between the numerical solution obtained with SOR and the exact analytic solution
    phi_exact = exact_laplace_box(Lx, Ly, h, V0)
    max_err, rms_err = compute_error(phi_sor, phi_exact)

    # Save convergence results
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("--- Laplace Box Validation ---\n")
        f.write(f"Jacobi iterations      : {len(conv_jac)}\n")
        f.write(f"Gauss-Seidel iterations: {len(conv_gs)}\n")
        f.write(f"SOR iterations         : {len(conv_sor)}\n")
        f.write(f"SOR Max error          : {max_err:.4f} V\n")
        f.write(f"SOR RMS error          : {rms_err:.4f} V\n")

    # Compute the electric field
    Ex_lap, Ey_lap = electric_field(phi_sor, h)

    # Plots (potential, electric field, convergence study)
    plot_potential(phi_sor, Lx, Ly, title="Laplace Box Potential (SOR)", name="laplace_potential.png")
    plot_field(phi_sor, Ex_lap, Ey_lap, Lx, Ly, title="Laplace Box Field (SOR)", name="laplace_field.png")
    plot_convergence(
        {"Jacobi": conv_jac, "Gauss-Seidel": conv_gs, f"SOR ($\\omega$={omega})": conv_sor},
        title="Solver Convergence (Center Point)",
        name="laplace_convergence.png",
    )

    # ==========================================================
    # 2. CONVERGENCE ORDER STUDY: Error vs h (O(h^2))
    # ==========================================================

    # Stduy how error changes when choosing different step sizes comparing with the analitical solution
    h_values = [0.05, 0.025, 0.0125]
    max_errors = []

    # Save error analysis
    with open(summary_path, "a", encoding="utf-8") as f:
        f.write("\n--- Convergence Study O(h^2) ---\n")

        # Loop over each step size
        for h_i in h_values:

            # Build the grid
            phi_0_i, p_i, h_i = build_grid(Lx, Ly, h_i)

            # Initialize and run the simulation
            Nx_i, Ny_i = phi_0_i.shape
            x_i = np.linspace(0, Lx, Nx_i)
            phi_0_i[:, -1] = V0 * np.sin(np.pi * x_i / Lx)
            phi_num_i, _ = solver_poisson_2d(3, phi_0_i, p_i, h_i, Nx_i // 2, Ny_i // 2, omega)
            phi_ex_i = exact_laplace_box(Lx, Ly, h_i, V0)

            # Compute maximum error made
            m_err, _ = compute_error(phi_num_i, phi_ex_i)
            max_errors.append(m_err)
            f.write(f"h = {h_i:.4f} | Max error = {m_err:.4f} V\n")

    # Plot
    plot_error_vs_h(h_values, max_errors, name="error_vs_h.png")

    # ==========================================================
    # 3. Charge density == Electric Dipole (grounded box)
    # ==========================================================

    # Define the density and initialize the simulation grip
    rho_dipole = lambda x, y: dipole_point(x, y, h, x1=0.35, y1=0.5, x2=0.65, y2=0.5, q=1000.0)
    phi_0_dip, p_dip, h = build_grid(Lx, Ly, h, rho=rho_dipole)

    # Run the simulation
    phi_dip, _ = solver_poisson_2d(3, phi_0_dip, p_dip, h, i_mid, j_mid, omega)
    Ex_dip, Ey_dip = electric_field(phi_dip, h)

    # Plot
    plot_potential(phi_dip, Lx, Ly, title="Electric Dipole Potential", name="dipole_potential.png")
    plot_field(phi_dip, Ex_dip, Ey_dip, Lx, Ly, title="Electric Dipole Field", name="dipole_field.png")

    # ==========================================================
    # 4. Charge density == Charged Ring (grounded box)
    # ==========================================================

     # Define the density and initialize the simulation grip
    rho_ring = lambda x, y: ring(x, y, h, x0=0.5, y0=0.5, R=0.25, rho_0=100.0)
    phi_0_ring, p_ring, h = build_grid(Lx, Ly, h, rho=rho_ring)

    # Run the simulation
    phi_ring, _ = solver_poisson_2d(3, phi_0_ring, p_ring, h, i_mid, j_mid, omega)
    Ex_ring, Ey_ring = electric_field(phi_ring, h)

    # Plot
    plot_potential(phi_ring, Lx, Ly, title="Charged Ring Potential", name="ring_potential.png")
    plot_field(phi_ring, Ex_ring, Ey_ring, Lx, Ly, title="Charged Ring Field", name="ring_field.png")


if __name__ == "__main__":
    main()