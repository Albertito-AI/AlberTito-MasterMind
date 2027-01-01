import numpy as np


def _finite_real(values: np.ndarray, name: str) -> np.ndarray:
    array = np.asarray(values)
    if array.dtype.kind not in "buif" or not np.all(np.isfinite(array)):
        raise ValueError(f"{name} must be finite real numbers")
    return array.astype(np.result_type(array.dtype, np.float64), copy=False)


def rif_coherence(
    phases: np.ndarray,
    weights: np.ndarray | None = None,
    axis: int = 0,
) -> np.ndarray:
    """Compute RIF coherence as the vector strength of phases.

    Parameters
    ----------
    phases:
        Finite real phases in radians. The function reduces the selected oscillator
        axis.
    weights:
        Optional finite, real, non-negative weights. A vector matching the oscillator count
        weights that axis. Other shapes must broadcast to the phase array
        with the oscillator axis moved to the front. Each reduction must
        have at least one positive weight.
    axis:
        Axis along which oscillators are averaged.

    Returns
    -------
    np.ndarray or scalar
        Magnitude of the circular mean between zero and one. Reducing a
        one-dimensional input gives a scalar.

    Raises
    ------
    ValueError
        If phases are empty or scalar, data are complex or non-finite,
        weights are negative or incompatible, or any slice has zero weight.
    """
    phase_array = _finite_real(phases, "Phases")
    if phase_array.ndim == 0 or phase_array.size == 0:
        raise ValueError("Phases must be a non-empty array")
    phasors = np.exp(1j * phase_array)
    phasors = np.moveaxis(phasors, axis, 0)

    if weights is None:
        numerator = np.sum(phasors, axis=0)
        return np.minimum(np.abs(numerator) / phasors.shape[0], 1.0)

    weight_array = _finite_real(weights, "Weights")
    if np.any(weight_array < 0):
        raise ValueError("Weights must be non-negative")
    if weight_array.ndim == 1 and weight_array.shape[0] == phasors.shape[0]:
        shape = (weight_array.size,) + (1,) * (phasors.ndim - 1)
        weight_array = weight_array.reshape(shape)
    weight_array = np.broadcast_to(weight_array, phasors.shape)
    # A common factor cancels in each circular mean. Scale before summing
    # so large totals cannot overflow and tiny totals need no artificial floor.
    peak = np.max(weight_array, axis=0)
    if np.any(peak == 0):
        raise ValueError("Each oscillator group needs a positive total weight")
    relative = weight_array / peak
    relative /= np.sum(relative, axis=0)
    return np.minimum(np.abs(np.sum(phasors * relative, axis=0)), 1.0)


def ignition_probability(
    coherence: np.ndarray,
    beta: float = 10.0,
    threshold: float = 0.5,
) -> np.ndarray:
    """Map coherence values to a proposed ignition probability.

    The mapping uses ``1 / (1 + exp(-beta * (coherence - threshold)))``.
    """
    scaled = beta * (np.asarray(coherence) - threshold)
    return 1.0 / (1.0 + np.exp(-scaled))
