# RIF: Resonant Inference Field

This directory contains the installable RIF research package. The repository-level [README](../README.md) explains the project, its research limits and the public/private boundary.

## Install and test

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -U pip
python -m pip install -e '.[dev,analysis]'
pytest -q
python examples/01_simulate_and_compute_rif.py
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

## API sketch

```python
from rif.rif import rif_coherence, ignition_probability
from rif.signal import bandpass_phase
from rif.harmonics import connectome_harmonics
```

The package supplies computational research utilities and synthetic demonstrations. It does not verify source-data provenance, prove the RIF hypothesis, provide a diagnosis or constitute a medical device.

## Weighted circular coherence

The oscillator axis is the dimension over which the phases are averaged.
For two opposing phases, equal weights cancel. With weights of one and
three, the vector sum has length two and the total weight is four.

```python
import numpy as np
from rif import rif_coherence

phases = np.array([0.0, np.pi])
assert np.isclose(rif_coherence(phases, np.ones(2)), 0.0)
assert np.isclose(rif_coherence(phases, np.array([1.0, 3.0])), 0.5)
```

Pass finite real phases in radians. A one-dimensional weight vector of the
oscillator count follows the selected axis, including a negative axis.
Other weights must broadcast to the shape obtained by moving that axis
to the front. Each group must contain at least one positive weight.
Individual zero weights exclude their corresponding phases from the mean.

The function rejects empty or scalar phase inputs, non-finite or complex
values, negative weights and zero-total groups with `ValueError`. A zero
total supplies no mean. It is different from a mean of zero obtained from
two equally weighted, opposing phases. Multiplying every weight in a group
by the same positive factor leaves the mathematical result unchanged.

## Data rule

Do not commit human-subject data, protected health information, participant identifiers, consent records, private ethics material, credentials or unpublished partner data. Use approved external storage and retain only non-sensitive pointers where permitted. See [the repository boundary](../PUBLIC_PRIVATE_BOUNDARY.md).

## Licence

Original project code is licensed under the Apache License 2.0. See [LICENSE](LICENSE).
