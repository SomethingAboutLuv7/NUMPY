
from setuptools import setup, Extension
import numpy

setup(
    name='zadd',
    ext_modules=[Extension(
        'zadd',
        sources=['zadd.c'],
        include_dirs=[numpy.get_include()]
    )]
)
