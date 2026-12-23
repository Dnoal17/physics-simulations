from numerics.ode_solvers.poisson_2D import solver_poisson_2d
import numpy as np

# Fill the density matrix with a given density function p(x,y)
def density(p0, h, fun):

    Nx, Ny = p0.shape
    p = p0

    # Assign coordinates to each matrix element
    # Use loops instead of numpy meshgrid to support scalar functions with conditional logic (point charges, thin rings...)
    for i in range (0, Nx):
        for j in range (0,Ny):

            x = i*h
            y = j*h

            p[i,j] = fun(x,y)

    return p


# Function that builds the grid used to solve poisson equation
def build_grid(Lx, Ly, h, rho=None):

    # Find the number of points of the grid
    Nx = round(Lx / h) + 1
    Ny = round(Ly / h) + 1

    # Initialize the grid arrays for potential and charge density
    phi_0 = np.zeros((Nx,Ny))
    p = np.zeros((Nx,Ny))

    # Fill the density matrix only if a charge density function is provided
    if rho is not None:
        p = density(p, h, rho)

    return phi_0, p, h


# Obtain the electric field from a given potential
def electric_field(phi, h):

    Ex, Ey = np.gradient(-phi, h)

    return Ex, Ey


# Density distribution: Electric Dipole
def dipole_point(x, y, h, x1=0.35, y1=0.5, x2=0.65, y2=0.5, q=1000.0):
    
    # Approximate the point charge by checking if (x, y) is within the cell centered on it
    if abs(x - x1) < h / 2 and abs(y - y1) < h / 2:

        fun = q / (h**2)

    elif abs(x - x2) < h / 2 and abs(y - y2) < h / 2:

        fun = -q / (h**2)
    
    else:

        fun = 0.0

    return fun


# Density distribution: Charged ring
def ring(x, y, h, x0=0.5, y0=0.5, R=0.25, rho_0=100.0):

    r = np.sqrt((x - x0)**2 + (y - y0)**2)

    # Approximate the thin ring by checking if (x,y) is within the cell centered on it
    if abs(r - R) < h / 2:

        fun = rho_0
    
    else:

        fun = 0.0

    return fun


# Analytical solution of the laplace equation for a box with top side charged
def exact_laplace_box(Lx, Ly, h, V0):

    Nx = round(Lx / h) + 1
    Ny = round(Ly / h) + 1

    # Assign coordinates to each matrix element
    x = np.linspace(0, Lx, Nx)
    y = np.linspace(0, Ly, Ny)
    X, Y = np.meshgrid(x, y, indexing="ij")

    # Compute exact solution
    exact = V0 * np.sin(np.pi * X / Lx) * (np.sinh(np.pi * Y / Lx) / np.sinh(np.pi * Ly / Lx))

    return exact


# Analyze error between numeric calculation and exact solution
def compute_error(phi_num, phi_exact):

    diff = np.abs(phi_num - phi_exact)
    max_err = np.max(diff)
    rms_err = np.sqrt(np.mean(diff**2))

    return max_err, rms_err