import numpy as np

from medpy.metric.histogram import kullback_leibler


def test_invalid_histograms_preserve_error_policy():
    with np.errstate(divide="ignore"):
        with np.testing.assert_raises(ValueError):
            kullback_leibler([1, 2], [1])
        assert np.geterr()["divide"] == "ignore"
        with np.testing.assert_raises(ValueError):
            kullback_leibler([1, 0], [0, 1])
        assert np.geterr()["divide"] == "ignore"
        assert kullback_leibler([1, 2], [1, 2]) == 0
