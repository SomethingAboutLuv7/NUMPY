
__all__ = ['add', 'filter2d']

import numpy as np
import ctypes, os

_path = os.path.dirname(os.path.abspath(__file__))
lib = ctypes.CDLL(os.path.join(_path, 'zadd.dll'))

# Set argtypes for add functions
_typedict = {'zadd': complex, 'sadd': np.single,
             'cadd': np.csingle, 'dadd': float}

for name in _typedict.keys():
    val = getattr(lib, name)
    val.restype = None
    _type = _typedict[name]
    val.argtypes = [np.ctypeslib.ndpointer(_type, flags='aligned, contiguous'),
                    np.ctypeslib.ndpointer(_type, flags='aligned, contiguous'),
                    np.ctypeslib.ndpointer(_type, flags='aligned, contiguous, writeable'),
                    np.ctypeslib.c_intp]

# Set argtypes for dfilter2d explicitly
lib.dfilter2d.restype = None
lib.dfilter2d.argtypes = [
    np.ctypeslib.ndpointer(float, flags='aligned, contiguous'),
    np.ctypeslib.ndpointer(float, flags='aligned, contiguous, writeable'),
    ctypes.POINTER(ctypes.c_ssize_t),
    ctypes.POINTER(ctypes.c_ssize_t)
]

def add(a, b):
    a = np.ascontiguousarray(a)
    b = np.ascontiguousarray(b)
    c = np.empty_like(a)
    if a.dtype == complex:
        lib.zadd(a, b, c, a.size)
    elif a.dtype == np.csingle:
        lib.cadd(a, b, c, a.size)
    elif a.dtype == float:
        lib.dadd(a, b, c, a.size)
    elif a.dtype == np.single:
        lib.sadd(a, b, c, a.size)
    else:
        raise ValueError("Unsupported dtype: {}".format(a.dtype))
    return c

def filter2d(a):
    a = np.ascontiguousarray(a, dtype=float)
    b = np.zeros_like(a)
    lib.dfilter2d(a, b, a.ctypes.strides, a.ctypes.shape)
    return b
