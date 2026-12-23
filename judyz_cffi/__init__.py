"""
CFFI loader for Judy.
"""

from importlib.metadata import version

from judyz_cffi.internal import _load

__version__ = version("judyz-cffi")

_load()

from .exceptions import JudyError  # noqa
from .judy1 import *  # noqa
from .judyl import *  # noqa
from .judysl import *  # noqa
