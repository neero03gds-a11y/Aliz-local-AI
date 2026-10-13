"""Standalone stdlib-only child, launched with Python -I -S.

Reads one bounded configuration from stdin, then only reads pinned regular files
and emits bounded JSON reports. No project imports, networking or repair logic.
Separate process does not imply OS user/sandbox isolation.
"""
from hashlib import sha256
import json
import math
import os
import stat
import sys
import time

MAX_FILES = 32
MAX_FILE_BYTES = 8 * 1024 * 1024
MAX_SCAN_BYTES = 32 * 1024 * 1024


def scan(pins):
    total = 0
    for index, (path, expected) in enumerate(pins):
        try:
            fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW)
            with os.fdopen(fd, 'rb') as stream:
                before = os.fstat(stream.fileno())
                if not stat.S_ISREG(before.st_mode) or before.st_size > MAX_FILE_BYTES:
                    return False, 'invalid_file', index
                digest = sha256()
                size = 0
                while chunk := stream.read(65536):
                    size += len(chunk)
                    total += len(chunk)
                    if size > MAX_FILE_BYTES or total > MAX_SCAN_BYTES:
                        return False, 'scan_limit', index
                    digest.update(chunk)
                after = os.fstat(stream.fileno())
                current = os.stat(path, follow_symlinks=False)
                def stamp(value):
                    return value.st_dev, value.st_ino, value.st_size, value.st_mtime_ns, value.st_ctime_ns
                if stamp(before) != stamp(after) or stamp(after) != stamp(current):
                    return False, 'file_changed_during_read', index
                if digest.hexdigest() != expected:
                    return False, 'digest_mismatch', index
        except FileNotFoundError:
            return False, 'missing_file', index
        except OSError:
            return False, 'unreadable_file', index
    return True, 'matching_pins', None


def main():
    raw = sys.stdin.buffer.read(65537)
    if len(raw) > 65536:
        return 2
    config = json.loads(raw)
    if set(config) != {'pins', 'interval', 'parent_pid'}:
        return 2
    pins, interval, parent = config['pins'], config['interval'], config['parent_pid']
    if (type(pins) is not list or not 1 <= len(pins) <= MAX_FILES
            or type(interval) not in (int, float) or not math.isfinite(interval)
            or not 0.1 <= interval <= 10 or type(parent) is not int or parent < 1):
        return 2
    for item in pins:
        if (type(item) is not list or len(item) != 2 or type(item[0]) is not str
                or not os.path.isabs(item[0]) or len(item[0]) > 4096
                or type(item[1]) is not str or len(item[1]) != 64
                or any(c not in '0123456789abcdef' for c in item[1])):
            return 2
    failure = None
    sequence = 0
    while os.getppid() == parent:
        outcome = failure or scan(pins)
        if not outcome[0]:
            failure = outcome  # Restoring bytes cannot clear an observed failure.
        sequence += 1
        print(json.dumps({'version': 1, 'sequence': sequence, 'checked': time.monotonic(),
                          'ok': outcome[0], 'reason': outcome[1], 'file_index': outcome[2]},
                         separators=(',', ':')), flush=True)
        time.sleep(interval)
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, TypeError):
        raise SystemExit(2)
