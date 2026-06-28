from setuptools import setup, Extension
import numpy as np

ext = Extension(
    "example",
    sources=["example_wrapper.c"],
    include_dirs=[np.get_include()],
)
setup(name="example", ext_modules=[ext])
