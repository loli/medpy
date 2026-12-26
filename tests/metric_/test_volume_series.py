import numpy as np

from medpy.metric.binary import volume_change_correlation, volume_correlation


def test_volume_series_with_different_image_shapes():
    masks = [np.ones((1, n), dtype=np.uint8) for n in (1, 3, 2, 5)]
    references = [np.ones((2, n), dtype=bool) for n in (1, 3, 2, 5)]
    for metric in (volume_correlation, volume_change_correlation):
        correlation, _ = metric(masks, references)
        np.testing.assert_allclose(correlation, 1.0)
