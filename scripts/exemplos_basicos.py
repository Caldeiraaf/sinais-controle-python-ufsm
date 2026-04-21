import numpy as np
import matplotlib.pyplot as plt
from scipy import signal


def plot_sinal_senoidal():
    t = np.linspace(0, 2, 1000)
    frequencia = 2
    x = np.sin(2 * np.pi * frequencia * t)

    plt.figure()
    plt.plot(t, x)
    plt.xlabel("Tempo [s]")
    plt.ylabel("Amplitude")
    plt.title("Sinal senoidal")
    plt.grid(True)
    plt.show()


def plot_resposta_degrau_primeira_ordem():
    numerador = [1]
    denominador = [1, 1]
    sistema = signal.TransferFunction(numerador, denominador)
    t, y = signal.step(sistema)

    plt.figure()
    plt.plot(t, y)
    plt.xlabel("Tempo [s]")
    plt.ylabel("Saida")
    plt.title("Resposta ao degrau: G(s) = 1 / (s + 1)")
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    plot_sinal_senoidal()
    plot_resposta_degrau_primeira_ordem()
