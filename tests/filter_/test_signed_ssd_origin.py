import numpy as np

from medpy.filter.image import ssd


def test_signed_ssd_origin():
    a = np.arange(6, dtype=float)
    b = np.zeros_like(a)
    signed, _ = ssd(a, b, size=3, origin=1, signed=True)
    unsigned, _ = ssd(a, b, size=3, origin=1)
    np.testing.assert_allclose(signed, unsigned)
