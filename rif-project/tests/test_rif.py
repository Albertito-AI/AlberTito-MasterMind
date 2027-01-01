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


def test_coherence_is_independent_of_weight_units():
    phases = np.array([0.0, np.pi])
    for scale in (1e-300, 1e-15, 1.0, 1e300):
        weights = np.array([scale, 3 * scale])
        assert np.isclose(rif_coherence(phases, weights), 0.5)
        assert np.isclose(rif_coherence(np.zeros(2), weights), 1.0)


def test_aligned_finite_weights_can_have_an_unrepresentable_sum():
    for weights in (np.array([1e308, 1e308]), np.array([2**62, 2**62])):
        with np.errstate(over="raise", invalid="raise"):
            assert rif_coherence(np.zeros(2), weights) == 1.0


def test_each_slice_has_its_own_scale_and_zero_entries_can_be_ignored():
    phases = np.array([[0.0, np.pi], [np.pi, 0.0]])
    weights = np.array([[1e-300, 0.0], [3e-300, 1e308]])
    assert np.allclose(rif_coherence(phases, weights), [0.5, 1.0])


def test_reordering_and_rotating_phases_preserve_coherence():
    phases = np.array([0.2, 1.8, 4.5])
    weights = np.array([2.0, 1.0, 4.0])
    expected = rif_coherence(phases, weights)
    assert np.isclose(rif_coherence(phases[::-1] + 0.75, weights[::-1]), expected)


def test_invalid_weights_raise_instead_of_reporting_spurious_coherence():
    phases = np.array([0.0, np.pi])
    for value in (-1.0, np.nan, np.inf, -np.inf, 1j):
        with np.testing.assert_raises(ValueError):
            rif_coherence(phases, np.array([value, 1.0]))
    for invalid in (np.zeros(2), np.ones(3), np.zeros(())):
        with np.testing.assert_raises(ValueError):
            rif_coherence(phases, invalid)
    with np.testing.assert_raises(ValueError):
        rif_coherence(np.zeros((2, 2)), np.array([[0, 1], [0, 2]]))


def test_invalid_phases_and_axes_raise():
    for value in (np.nan, np.inf, -np.inf, 1j):
        with np.testing.assert_raises(ValueError):
            rif_coherence(np.array([value, 0.0]))
    for invalid in (np.array(0.0), np.empty(0), np.empty((2, 0))):
        with np.testing.assert_raises(ValueError):
            rif_coherence(invalid)
    with np.testing.assert_raises(ValueError):
        rif_coherence(np.ones(2), axis=1)


def test_rounding_of_aligned_phases_does_not_exceed_one():
    phases = np.repeat(np.linspace(-8.0, 8.0, 2000)[None, :], 7, axis=0)
    for weights in (None, np.ones(7)):
        values = rif_coherence(phases, weights)
        assert np.all(values <= 1.0)
        assert np.allclose(values, 1.0)
