"""Read-only Linux principal facts from the kernel account and systemd-logind."""

from __future__ import annotations

import ctypes
import ctypes.util
import grp
import os
import platform
import pwd
from dataclasses import asdict, dataclass
from datetime import datetime, timezone

from Core.Identity.local_platform_authentication import LocalPlatformPrincipal


@dataclass(frozen=True, slots=True)
class LinuxPrincipalSnapshot:
    principal_status: str
    uid: int
    username: str
    session_user: str
    is_administrator: bool
    is_remote_session: bool
    session_id: str | None
    seat_id: str | None
    display_protocol: str
    availability: bool
    reason: str
    source: str
    evidence_freshness: str
    observed_at: str
    owner_verified: bool = False

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


class LinuxLocalPrincipalProvider:
    """Resolve the effective process principal without trusting environment data."""

    PLATFORM_ID = "linux"
    SOURCE = "linux.kernel_uid+systemd_logind"

    def discover(self) -> LinuxPrincipalSnapshot:
        if platform.system() != "Linux":
            raise RuntimeError("The Linux local-principal provider can run only on Linux.")
        uid = os.getuid()
        try:
            account = pwd.getpwuid(uid)
        except KeyError as error:
            raise RuntimeError("The current Linux UID could not be resolved.") from error
        session_id = self._session_id()
        session_uid = self._session_uid(session_id) if session_id else uid
        try:
            session_user = pwd.getpwuid(session_uid).pw_name
        except KeyError as error:
            raise RuntimeError("The logind session UID could not be resolved.") from error
        return LinuxPrincipalSnapshot(
            principal_status="known",
            uid=uid,
            username=account.pw_name,
            session_user=session_user,
            is_administrator=self._is_administrator(account.pw_name, account.pw_gid),
            is_remote_session=self._session_boolean(session_id, "sd_session_is_remote") if session_id else False,
            session_id=session_id,
            seat_id=self._session_string(session_id, "sd_session_get_seat") if session_id else None,
            display_protocol=self._display_protocol(session_id),
            availability=True,
            reason="os_principal_resolved",
            source=self.SOURCE,
            evidence_freshness="current_read",
            observed_at=datetime.now(timezone.utc).isoformat(),
        )

    def read(self) -> LocalPlatformPrincipal:
        snapshot = self.discover()
        return LocalPlatformPrincipal(self.PLATFORM_ID, f"uid:{snapshot.uid}", self.SOURCE)

    @staticmethod
    def _library() -> ctypes.CDLL:
        name = ctypes.util.find_library("systemd")
        if not name:
            raise RuntimeError("libsystemd is unavailable.")
        return ctypes.CDLL(name)

    @classmethod
    def _session_id(cls) -> str | None:
        library = cls._library()
        value = ctypes.c_char_p()
        library.sd_pid_get_session.argtypes = [ctypes.c_int, ctypes.POINTER(ctypes.c_char_p)]
        library.sd_pid_get_session.restype = ctypes.c_int
        if library.sd_pid_get_session(0, ctypes.byref(value)) < 0:
            return None
        return cls._take_string(value)

    @classmethod
    def _session_uid(cls, session_id: str) -> int:
        library = cls._library()
        value = ctypes.c_uint()
        library.sd_session_get_uid.argtypes = [ctypes.c_char_p, ctypes.POINTER(ctypes.c_uint)]
        library.sd_session_get_uid.restype = ctypes.c_int
        if library.sd_session_get_uid(session_id.encode(), ctypes.byref(value)) < 0:
            raise RuntimeError("The logind session UID is unavailable.")
        return value.value

    @classmethod
    def _session_boolean(cls, session_id: str, function_name: str) -> bool:
        function = getattr(cls._library(), function_name)
        function.argtypes = [ctypes.c_char_p]
        function.restype = ctypes.c_int
        result = function(session_id.encode())
        if result < 0:
            raise RuntimeError(f"The logind session fact {function_name} is unavailable.")
        return bool(result)

    @classmethod
    def _session_string(cls, session_id: str, function_name: str) -> str | None:
        function = getattr(cls._library(), function_name)
        value = ctypes.c_char_p()
        function.argtypes = [ctypes.c_char_p, ctypes.POINTER(ctypes.c_char_p)]
        function.restype = ctypes.c_int
        if function(session_id.encode(), ctypes.byref(value)) < 0:
            return None
        return cls._take_string(value)

    @classmethod
    def _display_protocol(cls, session_id: str | None) -> str:
        if not session_id:
            return "unknown"
        session_type = cls._session_string(session_id, "sd_session_get_type")
        return session_type if session_type in {"x11", "wayland"} else "unknown"

    @staticmethod
    def _take_string(value: ctypes.c_char_p) -> str:
        result = value.value.decode() if value.value else ""
        libc = ctypes.CDLL(None)
        libc.free.argtypes = [ctypes.c_void_p]
        libc.free(value)
        return result

    @staticmethod
    def _is_administrator(username: str, primary_gid: int) -> bool:
        admin_gids = {0}
        for name in ("sudo", "wheel", "admin"):
            try:
                admin_gids.add(grp.getgrnam(name).gr_gid)
            except KeyError:
                pass
        return bool(set(os.getgrouplist(username, primary_gid)) & admin_gids)
