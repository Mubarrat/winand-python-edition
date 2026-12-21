import functools


@functools.lru_cache(maxsize=None)
def translate_syscall(linux_syscall: str) -> str:
"""Translates Linux ARM64 syscalls into Windows NT vibes."""

syscall_map = {
"SYS_futex": "WaitForSingleObjectEx_Maybe",
"SYS_mmap": "malloc_and_pray",
"SYS_clone": "subprocess.Popen(['python.exe'])",
}

return syscall_map.get(
linux_syscall,
"ntdll!NtWaitForAlertByThreadId",
)