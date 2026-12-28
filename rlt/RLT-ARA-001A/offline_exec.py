"""Linux no-network exec guard: no new sockets except AF_UNIX, no inherited FDs."""
import ctypes as c
import errno
import os
import resource
import sys

class ArgCmp(c.Structure):
    _fields_ = [("arg", c.c_uint), ("op", c.c_int),
                ("datum_a", c.c_uint64), ("datum_b", c.c_uint64)]

def main() -> None:
    lib = c.CDLL("libseccomp.so.2", use_errno=True)
    lib.seccomp_init.argtypes = [c.c_uint32]
    lib.seccomp_init.restype = c.c_void_p
    lib.seccomp_syscall_resolve_name.argtypes = [c.c_char_p]
    lib.seccomp_rule_add_array.argtypes = [c.c_void_p, c.c_uint32, c.c_int, c.c_uint, c.POINTER(ArgCmp)]
    lib.seccomp_load.argtypes = [c.c_void_p]
    ctx = lib.seccomp_init(0x7fff0000)
    if not ctx:
        raise RuntimeError("seccomp_init failed")
    # SCMP_CMP_NE=1, AF_UNIX=1; deny other socket families.
    cmp = ArgCmp(0, 1, 1, 0)
    deny = 0x00050000 | errno.EPERM
    if lib.seccomp_rule_add_array(ctx, deny, lib.seccomp_syscall_resolve_name(b"socket"), 1, c.byref(cmp)) != 0:
        raise RuntimeError("seccomp socket rule failed")
    for name in (b"io_uring_setup", b"io_uring_enter", b"io_uring_register"):
        if lib.seccomp_rule_add_array(ctx, deny, lib.seccomp_syscall_resolve_name(name), 0, None) != 0:
            raise RuntimeError("seccomp io_uring rule failed")
    if lib.seccomp_load(ctx) != 0:
        raise RuntimeError("seccomp_load failed")
    os.closerange(3, 65536)
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    os.execvpe(sys.argv[1], sys.argv[1:], os.environ)

if __name__ == "__main__":
    main()
