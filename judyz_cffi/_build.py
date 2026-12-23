from cffi import FFI

JUDY_CFFI_H = "judyz_cffi/Judy_cffi.h"

ffi = FFI()
ffi.set_source("judyz_cffi._judy_cffi", None)


ffi.cdef(open(JUDY_CFFI_H).read())

# cffi_modules only puts the generated module in the wheel:
# also write it next to the sources, for editable installs.
ffi.compile()
