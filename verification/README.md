# Checking the phase code

Run the [check script](check.py) from the repository root. Use Python 3.11 through 3.13
with the pinned NumPy release, or an existing compatible NumPy installation. Keep Python
assertions enabled.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

## Independent calculation

The code constructs the span from explicit charge indicators for all single cuts. It
compares physical overlaps for twelve schedules to the product of cosine factors. For
a fixed diagnostic partition into two bins it recovers the environment by singular-value
decomposition and checks the lower bound on the overlap with the desired common environment.
A constant-total-weight counterexample tests the need to handle all prefixes.

## Expected output

```text
bin size 256 minimum overlap 0.944828
bin size 256 minimum overlap 0.936644
total-weight-only code loses coherence under a hidden cut
```

The two 256-string bins are a small diagnostic example. Their measured overlaps do not
establish the existence theorem for optimal partitions. Last digits can vary slightly
by numerical linear algebra backend.

[Scientific overview](../science/README.md) · [Learning map](../learning/README.md)
· [Main page](../README.md)
