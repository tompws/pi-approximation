import numpy as np
import matplotlib.pyplot as plt
import os

project_root = os.path.dirname(os.path.dirname(__file__))
docs_path = os.path.join(project_root, "docs")

def montecarlo_pi(num_points: int = 10_000, plot: bool = True) -> float:
    """
    Approxime pi avec la méthode de Monte Carlo et optionnellement affiche les points.

    Args:
        num_points (int): nombre de points aléatoires.
        plot (bool): si True, affiche un graphique.

    Returns:
        float: estimation de pi.
    """
    # Génération des points aléatoires dans [0,2] x [0,2]
    x = np.random.uniform(0, 2, num_points)
    y = np.random.uniform(0, 2, num_points)

    # Détection des points dans le cercle
    inside = (x - 1)**2 + (y - 1)**2 <= 1

    # Estimation de pi
    pi_estimate = inside.sum() / num_points * 4

    # Plot si demandé
    if plot:
        plt.figure(figsize=(6, 6))
        plt.scatter(x[inside], y[inside], color="skyblue", s=1, label="Dans le cercle")
        plt.scatter(x[~inside], y[~inside], color="salmon", s=1, label="Hors du cercle")

        # Cercle de référence
        circle = plt.Circle((1, 1), 1, color="black", fill=False, linewidth=2)
        plt.gca().add_patch(circle)

        plt.xlim(0, 2)
        plt.ylim(0, 2)
        plt.gca().set_aspect("equal")
        plt.title(f"Approximation de π : {pi_estimate:.6f} avec {num_points} points")
        plt.legend()
        os.makedirs(docs_path, exist_ok=True)
        plt.savefig(os.path.join(docs_path, "montecarlo_plot.png"))
        plt.show()


    return pi_estimate


if __name__ == "__main__":
    pi_value = montecarlo_pi(num_points=20000, plot=True)
    print(f"Estimation finale de pi : {pi_value}")



