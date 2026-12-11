"""Tests for image similarity metrics."""

import numpy as np
import pytest

from medpy.metric import mutual_information


@pytest.mark.parametrize(
    "image",
    [
        np.array([[-20000, 20000], [20000, -20000]], dtype=np.int16),
        np.array([[False, True], [True, False]]),
    ],
)
def test_mutual_information_two_levels(image):
    # An image with two equally frequent levels shares one bit with itself.
    assert mutual_information(image, image, bins=2) == pytest.approx(1.0)
