import numpy as np

from rif.rif import ignition_probability, rif_coherence


def test_coherence_all_aligned():
    phases = np.zeros((5, 100))
    coherence = rif_coherence(phases, axis=0)
    assert np.allclose(coherence, 1.0)


def test_coherence_opposed():
    phases = np.vstack([np.zeros(100), np.pi * np.ones(100)])
    coherence = rif_coherence(phases, axis=0)
    assert np.allclose(coherence, 0.0)


def test_weighted_coherence_reduces_one_dimensional_phases():
    phases = np.array([0.0, np.pi])
    equal = rif_coherence(phases, weights=np.ones(2))
    unequal = rif_coherence(phases, weights=np.array([1.0, 3.0]))
    assert np.shape(equal) == np.shape(unequal) == ()
    assert np.isclose(equal, 0.0)
    assert np.isclose(unequal, 0.5)


def test_weight_vector_follows_negative_oscillator_axis():
    phases = np.zeros((3, 2, 4))
    phases[:, 1, 1:] = np.pi
    coherence = rif_coherence(phases, weights=np.array([1.0, 3.0]), axis=-2)
    assert coherence.shape == (3, 4)
    assert np.allclose(coherence, [1.0, 0.5, 0.5, 0.5])


def test_broadcast_weights_use_the_same_shape_for_normalisation():
    phases = np.zeros((3, 2))
    weights = np.array([[1.0, 2.0]])
    assert np.allclose(rif_coherence(phases, weights=weights), 1.0)


def test_ignition_logistic_monotonic():
    coherence = np.linspace(0, 1, 101)
    probability = ignition_probability(
        coherence,
        beta=10.0,
        threshold=0.5,
    )
    assert np.all(np.diff(probability) > 0)
