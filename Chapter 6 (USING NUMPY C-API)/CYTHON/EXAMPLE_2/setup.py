
from setuptools import setup, Extension
from Cython.Build import cythonize
import numpy

setup(
    name='myfilter',
    ext_modules=cythonize(Extension(
        'filter',
        ['filter.pyx'],
        include_dirs=[numpy.get_include()]
    ))
)
