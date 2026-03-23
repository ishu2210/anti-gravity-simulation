import matplotlib.pyplot as plt
import numpy as np

def plot_graph(k):

    distance = np.linspace(1, 100, 100)
    magnetic_force = k / (distance ** 2)

    plt.plot(distance, magnetic_force)

    plt.title("Magnetic Force vs Distance")
    plt.xlabel("Distance")
    plt.ylabel("Magnetic Force")

    plt.grid()
    plt.show()
