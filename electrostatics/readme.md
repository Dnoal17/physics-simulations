# Electrostatics

`Python 3` · `NumPy` · `Matplotlib`

> - **EN** — Numerical solver and visualization of the 2D Laplace and Poisson equations using a custom finite-difference solver (`solver_poisson_2d`) from [`numerical-methods`](https://github.com/Dnoal17/numerical-methods). Compares Jacobi, Gauss–Seidel, and SOR convergence, verifies the $O(h^2)$ order of accuracy and computes electrostatic potentials and fields for a Laplace box, an electric dipole, and a charged ring.
> - **CA** — Resolució numèrica i visualització de les equacions de Laplace i Poisson en 2D mitjançant un algorisme de diferències finites propi (`solver_poisson_2d`) del repositori [`numerical-methods`](https://github.com/Dnoal17/numerical-methods). Compara la convergència de Jacobi, Gauss–Seidel i SOR, verifica l'ordre de precisió $O(h^2)$ i calcula el potencial i el camp electrostàtic per a una caixa de Laplace, un dipol elèctric i un anell carregat.
> - **ES** — Resolución numérica y visualización de las ecuaciones de Laplace y Poisson en 2D mediante un algoritmo de diferencias finitas propio (`solver_poisson_2d`) del repositorio [`numerical-methods`](https://github.com/Dnoal17/numerical-methods). Compara la convergencia de Jacobi, Gauss–Seidel y SOR, verifica el orden de precisión $O(h^2)$ y calcula el potencial y el campo electrostático para una caja de Laplace, un dipolo eléctrico y un anillo cargado.

---

## Structure / Estructura

| File | Description |
| :--- | :--- |
| `physics.py` | Grid setup (`build_grid`), Dirichlet boundary conditions, charge density distributions, `solver_poisson_2d` wrapper, and electric field calculation ($\vec{E} = -\nabla \phi$). |
| `plot.py` | Plotting routines for potentials, equipotentials, electric field streamlines, and convergence analysis. |
| `main.py` | Simulation parameters, solver selection, and execution entry point. |

---