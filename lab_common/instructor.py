"""Instructor mode: the answer key is offered only while it is on.

Off when the program starts; switched on in Settings of the start screen or in View → Instructor mode of a laboratory, and off again when
the program closes. Laboratories opened from a window where it is on start with it on. An optional PIN keeps a passer-by out: only its salted
hash is stored (settings.json, "instructor_pin"); a forgotten PIN is removed by deleting that entry.

This keeps an answer key off a student's screen by accident. It is no protection: the program's code is open, and the same key follows
from the class code and the student numbers."""
from __future__ import annotations

import hashlib
import hmac
import os
import secrets
import time

from lab_common.settings import read_settings, write_settings

ENV = "PHYSICS_CAMPUS_INSTRUCTOR"                 # handed to the programs that this one starts
ROUNDS = 200_000
SHORTEST, LONGEST = 4, 32
_wrong = [0, 0.0]                                 # wrong PINs in a row, and until when the next one waits


class InstructorError(ValueError):
    """key: a text of lab_common.texts; kw: its values."""

    def __init__(self, key: str, **kw):
        super().__init__(key)
        self.key, self.kw = key, kw


def on() -> bool:
    return os.environ.get(ENV) == "1"


def _hash(pin: str, salt: bytes, rounds: int) -> str:
    return hashlib.pbkdf2_hmac("sha256", pin.encode("utf-8"), salt, rounds).hex()


def has_pin() -> bool:
    d = read_settings().get("instructor_pin")
    return isinstance(d, dict) and bool(d.get("hash"))


def check(pin: str) -> bool:
    d = read_settings().get("instructor_pin")
    try:
        return hmac.compare_digest(_hash(pin, bytes.fromhex(d["salt"]), int(d["rounds"])), str(d["hash"]))
    except (KeyError, TypeError, ValueError):
        return False


def turn_on(pin: str = "") -> None:
    """Raises InstructorError when a PIN is set and this is not it. After five wrong ones in a row each further one waits 30 s."""
    if has_pin():
        left = _wrong[1] - time.monotonic()
        if left > 0:
            raise InstructorError("in_wait", s=int(left) + 1)
        if not check(pin):
            _wrong[0] += 1
            if _wrong[0] >= 5:
                _wrong[1] = time.monotonic() + 30
            raise InstructorError("in_wrong")
    _wrong[:] = [0, 0.0]
    os.environ[ENV] = "1"


def turn_off() -> None:
    os.environ.pop(ENV, None)


def set_pin(pin: str) -> None:
    """A new PIN, or none with an empty text; only while the mode is on."""
    if not on():
        raise InstructorError("in_off")
    if not pin:
        write_settings(instructor_pin=None)
        return
    if not SHORTEST <= len(pin) <= LONGEST:
        raise InstructorError("in_length", a=SHORTEST, b=LONGEST)
    salt = secrets.token_bytes(16)
    write_settings(instructor_pin={"salt": salt.hex(), "rounds": ROUNDS, "hash": _hash(pin, salt, ROUNDS)})
