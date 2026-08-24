# Linux Developer Alpha staging package

This package is verified and installed only into a user-owned prefix. The
default prefix is `~/.local`; system directories, `sudo`, credentials and
package-manager changes are outside the contract.

Commands are exposed by `install.py`: `install`, `verify`, `rollback` and
`uninstall`. Update is an explicit `install --replace` of a different verified
build. Uninstall removes product files only. Runtime state under
`${XDG_STATE_HOME:-~/.local/state}/all-is-one` is preserved by default.

This is a technical Developer Alpha staging artifact. It is not personal
acceptance and does not open the L9 gate.

Package verification proves canonical source inventory, checksums, XDG layout
and lifecycle wiring. It does not claim runtime readiness: Python/Node
dependencies and the verified common Dashboard production build remain
external prerequisites until a later accepted packaging gate supplies them.
