"""Read the current Windows token's opaque security identifier.

The provider translates one native account fact to the shared principal
contract.  It never returns an account name, reads credentials, or performs
authentication; the caller receives only the current token's SID.
"""

from __future__ import annotations

import ctypes
import platform
import re
from ctypes import wintypes

from Core.Identity.local_platform_authentication import LocalPlatformPrincipal


class WindowsLocalPrincipalProvider:
    """Return the current process token's SID as an opaque local principal."""

    PLATFORM_ID = "windows"
    SOURCE = "windows.token.user_sid"
    _SID_PATTERN = re.compile(r"S-\d+(?:-\d+)+\Z")

    def read(self) -> LocalPlatformPrincipal:
        if platform.system() != "Windows":
            raise RuntimeError("The Windows local-principal adapter can run only on Windows.")
        sid = self._current_token_sid()
        if not self._is_valid_sid(sid):
            raise RuntimeError("The current Windows token has an invalid security identifier.")
        return LocalPlatformPrincipal(self.PLATFORM_ID, sid, self.SOURCE)

    @classmethod
    def _is_valid_sid(cls, sid: str) -> bool:
        return bool(cls._SID_PATTERN.fullmatch(sid))

    @staticmethod
    def _current_token_sid() -> str:
        token_query = 0x0008
        token_user = 1

        class SidAndAttributes(ctypes.Structure):
            _fields_ = [("Sid", wintypes.LPVOID), ("Attributes", wintypes.DWORD)]

        advapi32 = ctypes.WinDLL("advapi32", use_last_error=True)
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel32.GetCurrentProcess.argtypes = []
        kernel32.GetCurrentProcess.restype = wintypes.HANDLE
        kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
        kernel32.CloseHandle.restype = wintypes.BOOL
        kernel32.LocalFree.argtypes = [wintypes.HLOCAL]
        kernel32.LocalFree.restype = wintypes.HLOCAL
        advapi32.OpenProcessToken.argtypes = [wintypes.HANDLE, wintypes.DWORD, ctypes.POINTER(wintypes.HANDLE)]
        advapi32.OpenProcessToken.restype = wintypes.BOOL
        advapi32.GetTokenInformation.argtypes = [
            wintypes.HANDLE, wintypes.DWORD, wintypes.LPVOID, wintypes.DWORD,
            ctypes.POINTER(wintypes.DWORD),
        ]
        advapi32.GetTokenInformation.restype = wintypes.BOOL
        advapi32.ConvertSidToStringSidW.argtypes = [wintypes.LPVOID, ctypes.POINTER(wintypes.LPWSTR)]
        advapi32.ConvertSidToStringSidW.restype = wintypes.BOOL
        token = wintypes.HANDLE()
        if not advapi32.OpenProcessToken(kernel32.GetCurrentProcess(), token_query, ctypes.byref(token)):
            raise RuntimeError("The current Windows process token could not be opened.")
        try:
            size = wintypes.DWORD()
            advapi32.GetTokenInformation(token, token_user, None, 0, ctypes.byref(size))
            if size.value == 0:
                raise RuntimeError("The current Windows token has no readable user SID.")
            buffer = ctypes.create_string_buffer(size.value)
            if not advapi32.GetTokenInformation(token, token_user, buffer, size, ctypes.byref(size)):
                raise RuntimeError("The current Windows token user SID could not be read.")
            token_user_info = ctypes.cast(buffer, ctypes.POINTER(SidAndAttributes)).contents
            sid_string = wintypes.LPWSTR()
            if not advapi32.ConvertSidToStringSidW(token_user_info.Sid, ctypes.byref(sid_string)):
                raise RuntimeError("The current Windows token SID could not be converted.")
            try:
                return sid_string.value
            finally:
                kernel32.LocalFree(sid_string)
        finally:
            kernel32.CloseHandle(token)
