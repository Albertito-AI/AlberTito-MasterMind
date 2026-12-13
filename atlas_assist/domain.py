"""Synthetic controls for the unweighted RIF coherence demonstration."""
import cmath
import math

DESCRIPTION = (
    "Inspect synthetic RIF angles in radians for opposite-phase cancellation "
    "and leave-one-out sensitivity. Never supply participant data."
)
SCHEMA = {
    "type": "object", "additionalProperties": False, "required": ["phases_rad"],
    "properties": {"phases_rad": {
        "type": "array", "minItems": 3, "maxItems": 512,
        "items": {"type": "number", "minimum": -1000000, "maximum": 1000000},
    }},
}
EXAMPLE = {"phases_rad": [0, math.pi, 0, math.pi]}


def _strength(total, n):
    return min(1.0, abs(total) / n)


def _sum(points):
    return complex(math.fsum(z.real for z in points), math.fsum(z.imag for z in points))


def analyse(data: dict) -> dict:
    """Doubling phases maps opposite directions onto the same axis."""
    points = [cmath.exp(1j * angle) for angle in data["phases_rad"]]
    n = len(points)
    total = _sum(points)
    direct = _strength(total, n)
    doubled = _strength(_sum([z * z for z in points]), n)
    omitted = [_strength(total - z, n - 1) for z in points]
    changes = [abs(value - direct) for value in omitted]
    most = max(changes)
    tied = [i + 1 for i, d in enumerate(changes) if math.isclose(d, most, abs_tol=1e-12)]
    return {
        "count": n,
        "coherence": direct,
        "doubled_angle_coherence": doubled,
        "leave_one_out": {
            "minimum": min(omitted), "maximum": max(omitted), "max_absolute_change": most,
            "max_change_positions_1_based": tied if most > 1e-12 else [],
        },
        "next": (
            "Compare against opposite pairs. Doubling angles reveals stronger axial alignment."
            if doubled > direct + 1e-12 else
            "Compare with equally spaced phases and inspect the omission range."
        ),
        "scope": "Unweighted synthetic controls only. Neither statistic is a clinical probability.",
    }
