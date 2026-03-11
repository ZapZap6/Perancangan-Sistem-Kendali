from typing import Iterable

import matplotlib.pyplot as plt
import numpy as np
from scipy import signal


def _build_lti(num: Iterable[float], den: Iterable[float]) -> signal.TransferFunction:
    return signal.TransferFunction(num, den)


def show_bode_plot(num, den):
    system = _build_lti(num, den)
    w, mag, phase = signal.bode(system)

    fig = plt.figure("Bode Plot", figsize=(10, 7))

    ax1 = fig.add_subplot(211)
    ax1.semilogx(w, mag)
    ax1.set_title("Bode Plot")
    ax1.set_ylabel("Magnitude (dB)")
    ax1.grid(True, which="both")

    ax2 = fig.add_subplot(212)
    ax2.semilogx(w, phase)
    ax2.set_xlabel("Frekuensi (rad/s)")
    ax2.set_ylabel("Phase (degree)")
    ax2.grid(True, which="both")

    plt.tight_layout()
    plt.show()


def show_nyquist_plot(num, den):
    system = _build_lti(num, den)
    w = np.logspace(-2, 3, 1500)
    _, response = signal.freqresp(system, w=w)

    plt.figure("Nyquist Plot", figsize=(7, 7))
    plt.plot(response.real, response.imag, label="Kurva positif")
    plt.plot(response.real, -response.imag, linestyle="--", label="Cermin negatif")
    plt.plot([-1], [0], marker="x", markersize=10, label="-1 + 0j")
    plt.axhline(0)
    plt.axvline(0)
    plt.xlabel("Real")
    plt.ylabel("Imaginer")
    plt.title("Nyquist Plot")
    plt.grid(True)
    plt.legend()
    plt.axis("equal")
    plt.tight_layout()
    plt.show()


def _pad_numerator(num, den_len):
    num = list(num)
    if len(num) < den_len:
        num = [0.0] * (den_len - len(num)) + num
    return np.array(num, dtype=float)


def show_root_locus(num, den, k_min=0.0, k_max=200.0, num_points=500):
    den = np.array(den, dtype=float)
    num = _pad_numerator(num, len(den))
    k_values = np.linspace(k_min, k_max, num_points)

    roots_over_k = []
    for k in k_values:
        char_poly = den + k * num
        roots = np.roots(char_poly)
        roots_over_k.append(roots)

    roots_over_k = np.array(roots_over_k)

    plt.figure("Root Locus", figsize=(8, 6))
    for i in range(roots_over_k.shape[1]):
        plt.plot(roots_over_k[:, i].real, roots_over_k[:, i].imag)
        plt.plot(roots_over_k[0, i].real, roots_over_k[0, i].imag, "o")
        plt.plot(roots_over_k[-1, i].real, roots_over_k[-1, i].imag, "x")

    open_loop_poles = np.roots(den)
    plt.plot(open_loop_poles.real, open_loop_poles.imag, "rx", markersize=10, label="Open-loop poles")

    plt.axhline(0)
    plt.axvline(0)
    plt.xlabel("Real")
    plt.ylabel("Imaginer")
    plt.title("Root Locus untuk unity feedback")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()
