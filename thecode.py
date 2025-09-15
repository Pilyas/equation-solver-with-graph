#!/usr/bin/env python3
"""
quadratic_plot.py
Simple quadratic equation solver + plotter.

Usage:
    python quadratic_plot.py
Prompts the user for coefficients a, b, c (French prompts preserved).
"""

from cmath import sqrt as csqrt   # handles negative discriminant (complex roots)
import numpy as np
import matplotlib.pyplot as plt


def prompt_float(prompt: str) -> float:
    """Prompt user until a valid float is entered. Returns the float."""
    while True:
        val = input(prompt).strip()
        try:
            return float(val)
        except ValueError:
            print("Veuillez entrer un nombre valide. Réessayez.")


def solve_quadratic(a: float, b: float, c: float):
    """Return the discriminant and the two roots (may be complex)."""
    d = b * b - 4 * a * c
    root_d = csqrt(d)
    x1 = (-b + root_d) / (2 * a)
    x2 = (-b - root_d) / (2 * a)
    return d, x1, x2


def plot_quadratic(a: float, b: float, c: float, x_min=-10, x_max=10, points=400):
    """Plot the quadratic function y = a*x^2 + b*x + c using matplotlib."""
    x_values = np.linspace(x_min, x_max, points)
    y_values = a * x_values**2 + b * x_values + c
    plt.figure(figsize=(8, 5))
    plt.plot(x_values, y_values, label=f"${a}x^2 + {b}x + {c}$")
    plt.axhline(0, color="black", linewidth=0.6)  # x-axis
    plt.axvline(0, color="black", linewidth=0.6)  # y-axis
    plt.grid(True)
    plt.legend()
    plt.title("Parabole : y = ax² + bx + c")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.show()


def main():
    print("=== Résolution d'une équation du second degré ===\n")

    a = prompt_float("Veuillez entrer le coefficient a (non nul) : ")
    # Ensure 'a' is not zero (not a quadratic otherwise)
    while a == 0:
        print("Le coefficient 'a' doit être différent de 0 pour une équation quadratique.")
        a = prompt_float("Veuillez entrer le coefficient a (non nul) : ")

    b = prompt_float("Veuillez entrer le coefficient b : ")
    c = prompt_float("Veuillez entrer le coefficient c : ")

    print(f"\nVotre équation : {a}*x² + {b}*x + {c} = 0")

    d, x1, x2 = solve_quadratic(a, b, c)

    # Discriminant cases (d is real number but roots may be complex)
    if d.real < 0:
        print("Discriminant < 0 : pas de solution réelle.")
        print(f"Solutions complexes : x1 = {x1}, x2 = {x2}")
    elif abs(d) < 1e-12:
        # effectively zero
        root = x1  # both roots equal
        # format as real if very close to real
        if abs(root.imag) < 1e-12:
            root = root.real
        print("Discriminant = 0 : une unique solution réelle.")
        print(f"Solution : x = {root}")
        plot_quadratic(a, b, c)
    else:
        # two distinct real roots (or complex with small imag part)
        # convert to real if imag part is negligible
        x1_out = x1.real if abs(x1.imag) < 1e-12 else x1
        x2_out = x2.real if abs(x2.imag) < 1e-12 else x2
        print("Discriminant > 0 : deux solutions réelles distinctes.")
        print(f"Solutions : x1 = {x1_out} , x2 = {x2_out}")
        plot_quadratic(a, b, c)


if __name__ == "__main__":
    main()







