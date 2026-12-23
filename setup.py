from setuptools import setup

# pyproject.toml can't declare cffi_modules
setup(cffi_modules=["judyz_cffi/_build.py:ffi"])
