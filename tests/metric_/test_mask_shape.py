import numpy as np

from medpy.metric.binary import dc, jc


def test_mask_shape():
    mask = np.ones((2, 1), dtype=bool)
    for metric in (dc, jc):
        with np.testing.assert_raises(ValueError):
            metric(mask, mask.T)
        assert metric(mask, mask.copy()) == 1.0
