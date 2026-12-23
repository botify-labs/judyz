_ffi, _cjudy = None, None


def _load():
    global _ffi, _cjudy
    import ctypes.util

    from ._judy_cffi import ffi

    libjudy = ctypes.util.find_library("Judy")
    if libjudy is None:
        raise ImportError(
            "libJudy not found. On Debian and Ubuntu: `apt install libjudydebian1`."
        )
    cjudy = ffi.dlopen(libjudy)
    _ffi, _cjudy = ffi, cjudy
