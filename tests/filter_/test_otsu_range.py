import numpy as np

from medpy.filter.image import otsu


def test_otsu_range():
    assert otsu(np.full((3, 3), 7)) == 7
    image = np.array([-30000, -29000, 29000, 30000], dtype=np.int16)
    assert otsu(image) == otsu(image.astype(float))
