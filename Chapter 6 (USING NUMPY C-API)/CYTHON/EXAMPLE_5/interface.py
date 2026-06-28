
__all__ = ['add', 'filter2d']

import numpy as np
import numpy.ctypeslib as npct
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
    val.argtypes = [npct.ndpointer(_type, flags='aligned, contiguous'),
                    npct.ndpointer(_type, flags='aligned, contiguous'),
                    npct.ndpointer(_type, flags='aligned, contiguous, writeable'),
                    npct.c_intp]

# Set argtypes for dfilter2d
lib.dfilter2d.restype = None
lib.dfilter2d.argtypes = [npct.ndpointer(float, ndim=2, flags='aligned'),
                           npct.ndpointer(float, ndim=2, flags='aligned, contiguous, writeable'),
                           ctypes.POINTER(npct.c_intp),
                           ctypes.POINTER(npct.c_intp)]

def select(dtype):
    if dtype.char in ['?bBhHf']:
        return lib.sadd, np.single
    elif dtype.char in ['F']:
        return lib.cadd, np.csingle
    elif dtype.char in ['DG']:
        return lib.zadd, complex
    else:
        return lib.dadd, float

def add(a, b):
    requires = ['CONTIGUOUS', 'ALIGNED']
    a = np.asanyarray(a)
    func, dtype = select(a.dtype)
    a = np.require(a, dtype, requires)
    b = np.require(b, dtype, requires)
    c = np.empty_like(a)
    func(a, b, c, a.size)
    return c

def filter2d(a):
    a = np.require(a, float, ['ALIGNED'])
    b = np.zeros_like(a)
    lib.dfilter2d(a, b, a.ctypes.strides, a.ctypes.shape)
    return b
