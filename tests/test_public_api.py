"""Check the installed package interface and CSV header handling."""
import numpy as np
import pandas as pd
import simple_nn_utseus as nn


def test_public_api_and_version():
    assert nn.__version__ == "0.1.0"
    for name in nn.__all__:
        assert hasattr(nn, name)
    assert "_utils" not in nn.__all__


def test_csv_with_header_keeps_all_samples(tmp_path):
    data = np.zeros((10, 785), dtype=int)
    data[:, 0] = np.arange(10)
    path = tmp_path / "digits.csv"
    pd.DataFrame(data, columns=["label"] + [f"pixel{i}" for i in range(784)]).to_csv(path, index=False)
    X, y, Xv, yv, Xt, yt = nn.load_mnist_from_csv(path, path, val_split=0.2)
    assert (len(X), len(Xv), len(Xt)) == (8, 2, 10)
    assert sorted(np.concatenate([y, yv]).tolist()) == list(range(10))


def test_loss_gradient_matches_finite_difference():
    logits = np.array([[0.2, -0.1, 0.4], [-0.3, 0.5, 0.1]])
    labels = np.array([2, 1])
    _, grad = nn.softmax_crossentropy_with_logits(logits, labels)
    eps = 1e-5
    for index in np.ndindex(logits.shape):
        plus, minus = logits.copy(), logits.copy()
        plus[index] += eps
        minus[index] -= eps
        lp = nn.softmax_crossentropy_with_logits(plus, labels)[0]
        lm = nn.softmax_crossentropy_with_logits(minus, labels)[0]
        assert np.isclose(grad[index], (lp - lm) / (2 * eps), atol=1e-6)
