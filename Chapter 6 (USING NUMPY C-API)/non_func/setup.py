from setuptools import setup, Extension
import numpy

module1 = Extension(
    'npufunc',
    sources=['single_type_logit.c'],
    include_dirs=[numpy.get_include()],
)

setup(
    name='npufunc',
    version='1.0',
    description='Custom NumPy ufunc for logit',
    ext_modules=[module1],
)