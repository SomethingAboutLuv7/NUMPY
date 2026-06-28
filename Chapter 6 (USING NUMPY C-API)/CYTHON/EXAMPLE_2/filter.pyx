
cimport numpy as np
import numpy as np

np.import_array()

def filter(img):
    cdef double[:, :] a = np.asarray(img, dtype=np.double)
    out = np.zeros(img.shape, dtype=np.double)
    cdef double[:, ::1] b = out
    cdef np.npy_intp i, j

    for i in range(1, a.shape[0] - 1):
        for j in range(1, a.shape[1] - 1):
            b[i, j] = (a[i, j] + .5 * (a[i-1, j] + a[i+1, j]
                        + a[i, j-1] + a[i, j+1])
                        + .25 * (a[i-1, j-1] + a[i-1, j+1]
                        + a[i+1, j-1] + a[i+1, j+1]))
    return out
