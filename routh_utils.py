from typing import List, Tuple

import numpy as np


def routh_hurwitz_table(coeffs: List[float]) -> Tuple[np.ndarray, int, str]:
    coeffs = [float(c) for c in coeffs]
    n = len(coeffs) - 1
    cols = (n + 2) // 2

    table = np.zeros((n + 1, cols), dtype=float)

    table[0, : len(coeffs[0::2])] = coeffs[0::2]
    table[1, : len(coeffs[1::2])] = coeffs[1::2]

    eps = 1e-6

    for i in range(2, n + 1):
        if abs(table[i - 1, 0]) < eps:
            table[i - 1, 0] = eps

        for j in range(cols - 1):
            a = table[i - 1, 0]
            b = table[i - 2, 0]
            c = table[i - 2, j + 1]
            d = table[i - 1, j + 1]

            table[i, j] = ((a * c) - (b * d)) / a

        if np.allclose(table[i, :], 0.0, atol=eps):
            order_aux = n - i + 1
            prev_row = table[i - 1, :]
            aux = []
            power = order_aux

            for val in prev_row:
                if power >= 0:
                    aux.append(val * power)
                    power -= 2

            table[i, : len(aux)] = aux

    first_col = table[:, 0]
    signs = np.sign(np.where(np.abs(first_col) < eps, eps, first_col))
    sign_changes = int(np.sum(signs[:-1] * signs[1:] < 0))

    if sign_changes == 0:
        stability = "Stabil"
    else:
        stability = f"Tidak stabil, ada {sign_changes} akar di ruas kanan bidang-s"

    return table, sign_changes, stability


def routh_table_to_string(coeffs: List[float], table: np.ndarray) -> str:
    degree = len(coeffs) - 1
    lines = []

    for i, row in enumerate(table):
        power = degree - i
        row_text = "\t".join(f"{value:.6g}" for value in row)
        lines.append(f"s^{power}\t{row_text}")

    return "\n".join(lines)
