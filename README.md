# simple_nn_utseus

A NumPy neural network package organized into data, layers, losses, training,
and utility subpackages. Based on the session-6 Python packaging exercise:
https://gitee.com/lundechen/data_engineering_master_2026_fall/blob/master/session-6/practice-1-python-packaging.md

## Install and test

```bash
python -m pip install -e .
python -m pytest -v
```

## Use

```python
from simple_nn_utseus import Dense, ReLU, predict
import numpy as np

network = [Dense(784, 64), ReLU(), Dense(64, 10)]
labels = predict(network, np.zeros((2, 784)))
assert labels.shape == (2,)
```

The top-level API re-exports the documented classes and functions. Internal
modules prefixed with `_` are implementation details by convention; Python
does not prevent explicit access. `__all__` controls star imports.

`pyproject.toml` declares metadata, dependencies and the setuptools backend.
The tests use small generated inputs and temporary CSVs; full MNIST files are
not bundled. The loader accepts numeric CSV files with or without a header.

## MNIST example

```bash
python examples/train_mnist_example.py
```

Place `mnist_train.csv` and `mnist_test.csv` in the working directory first.
The first column is the digit label and the following 784 columns are pixels.
This example trains a 784-128-64-10 network. The tutorial's full 50-epoch
MNIST run is separate from the small automated checks.

## Build

```bash
python -m pip wheel . --no-deps --wheel-dir dist
```

Distribution files can be installed locally. No upload to PyPI is needed
for this exercise.
