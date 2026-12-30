import numpy as np

from medpy.filter.image import ssd


def test_integer_ssd():
    for dtype in (np.uint8, np.int16):
        x = np.array([0, 32, 255], dtype=dtype)
        y = x[::-1]
        for signed in (True, False):
            for normalized in (True, False):
                options = dict(signed=signed, normalized=normalized, size=3)
                actual = ssd(x, y, **options)
                expected = ssd(x.astype(float), y.astype(float), **options)
                for value, reference in zip(actual, expected):
                    np.testing.assert_allclose(value, reference)
