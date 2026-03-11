import math
from dataclasses import dataclass
from typing import Any, Dict, List

import numpy as np


@dataclass
class SystemData:
    order: int
    numerator: List[float]
    denominator: List[float]
    equation_text: str
    poles: List[complex]
    gain: float | None
    tau: float | None
    wn: float | None
    zeta: float | None
    response_type: str | None
    dominant_pole: complex | None
    stability: str


def format_complex(z: complex) -> str:
    if abs(z.imag) < 1e-10:
        return f"{z.real:.4f}"
    sign = "+" if z.imag >= 0 else "-"
    return f"{z.real:.4f} {sign} {abs(z.imag):.4f}j"


def polynomial_to_text(coeffs: List[float], var: str = "s") -> str:
    degree = len(coeffs) - 1
    terms = []

    for i, c in enumerate(coeffs):
        power = degree - i
        if abs(c) < 1e-12:
            continue

        coeff_str = f"{c:g}"

        if power == 0:
            terms.append(f"{coeff_str}")
        elif power == 1:
            terms.append(f"{coeff_str}{var}")
        else:
            terms.append(f"{coeff_str}{var}^{power}")

    return " + ".join(terms).replace("+ -", "- ") if terms else "0"


def check_stability(poles: np.ndarray) -> str:
    reals = [p.real for p in poles]
    tol = 1e-9

    if all(r < -tol for r in reals):
        return "Stabil"
    if any(r > tol for r in reals):
        return "Tidak stabil"
    return "Marginal / kritis"


def dominant_pole(poles: np.ndarray) -> complex:
    return max(poles, key=lambda p: p.real)


def analyze_order_1(a1: float, a0: float, b0: float) -> SystemData:
    if abs(a1) < 1e-12:
        raise ValueError("a1 tidak boleh 0 untuk sistem orde 1.")

    den = [a1, a0]
    num = [b0]
    poles = np.roots(den)

    gain = b0 / a0 if abs(a0) > 1e-12 else None
    tau = a1 / a0 if abs(a0) > 1e-12 else None

    return SystemData(
        order=1,
        numerator=num,
        denominator=den,
        equation_text=f"({a1:g})y'(t) + ({a0:g})y(t) = ({b0:g})x(t)",
        poles=list(poles),
        gain=gain,
        tau=tau,
        wn=None,
        zeta=None,
        response_type=None,
        dominant_pole=None,
        stability=check_stability(poles),
    )


def analyze_order_2(a2: float, a1: float, a0: float, b0: float) -> SystemData:
    if abs(a2) < 1e-12:
        raise ValueError("a2 tidak boleh 0 untuk sistem orde 2.")

    den = [a2, a1, a0]
    num = [b0]
    poles = np.roots(den)

    gain = b0 / a0 if abs(a0) > 1e-12 else None

    wn = None
    zeta = None
    response_type = None

    if a2 > 0 and a0 > 0:
        wn = math.sqrt(a0 / a2)
        zeta = a1 / (2 * math.sqrt(a0 * a2))

        if zeta < 0:
            response_type = "Tidak umum / indikasi tidak stabil"
        elif abs(zeta) < 1e-12:
            response_type = "Undamped"
        elif 0 < zeta < 1:
            response_type = "Underdamped"
        elif abs(zeta - 1) < 1e-12:
            response_type = "Critically damped"
        else:
            response_type = "Overdamped"

    return SystemData(
        order=2,
        numerator=num,
        denominator=den,
        equation_text=f"({a2:g})y''(t) + ({a1:g})y'(t) + ({a0:g})y(t) = ({b0:g})x(t)",
        poles=list(poles),
        gain=gain,
        tau=None,
        wn=wn,
        zeta=zeta,
        response_type=response_type,
        dominant_pole=None,
        stability=check_stability(poles),
    )


def analyze_order_3(a3: float, a2: float, a1: float, a0: float, b0: float) -> SystemData:
    if abs(a3) < 1e-12:
        raise ValueError("a3 tidak boleh 0 untuk sistem orde 3.")

    den = [a3, a2, a1, a0]
    num = [b0]
    poles = np.roots(den)

    gain = b0 / a0 if abs(a0) > 1e-12 else None

    return SystemData(
        order=3,
        numerator=num,
        denominator=den,
        equation_text=f"({a3:g})y'''(t) + ({a2:g})y''(t) + ({a1:g})y'(t) + ({a0:g})y(t) = ({b0:g})x(t)",
        poles=list(poles),
        gain=gain,
        tau=None,
        wn=None,
        zeta=None,
        response_type=None,
        dominant_pole=dominant_pole(poles),
        stability=check_stability(poles),
    )


def system_to_result_dict(system: SystemData) -> Dict[str, Any]:
    result: Dict[str, Any] = {
        "Orde Sistem": system.order,
        "Persamaan": system.equation_text,
        "Pembilang": polynomial_to_text(system.numerator),
        "Penyebut": polynomial_to_text(system.denominator),
        "Fungsi Alih": f"G(s) = ({polynomial_to_text(system.numerator)}) / ({polynomial_to_text(system.denominator)})",
        "Pole": [format_complex(p) for p in system.poles],
        "Stabilitas": system.stability,
    }

    if system.gain is not None:
        result["Gain K"] = round(system.gain, 6)
    if system.tau is not None:
        result["Konstanta waktu tau"] = round(system.tau, 6)
    if system.wn is not None:
        result["Frekuensi alami wn"] = round(system.wn, 6)
    if system.zeta is not None:
        result["Rasio redaman zeta"] = round(system.zeta, 6)
    if system.response_type is not None:
        result["Jenis respons"] = system.response_type
    if system.dominant_pole is not None:
        result["Pole dominan"] = format_complex(system.dominant_pole)

    return result
