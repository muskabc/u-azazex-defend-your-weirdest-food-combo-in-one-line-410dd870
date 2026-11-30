# Deterministic writer for the one-line food-combo defense entry.
import os

DEFENSE_LINE = "Kimchi on warm peanut butter toast: cold, crunchy, chili-garlic sour slashes hot, salty cream, so peanut butter never gets to glue your mouth shut."
TARGET_DIR = "/output"
TARGET_NAME = "entry.txt"


def to_checked_bytes(raw):
    if "\x00" in raw or "\r" in raw:
        raise ValueError("control character in entry")
    for ch in raw:
        if ord(ch) < 32:
            raise ValueError("non-printable character in entry")
    data = raw.encode("utf-8")
    if data.startswith(b"\xef\xbb\xbf"):
        raise ValueError("byte order mark is not allowed")
    decoded = data.decode("utf-8")
    if decoded.strip() == "":
        raise ValueError("blank entry")
    if len(decoded.splitlines()) != 1:
        raise ValueError("entry must occupy exactly one line")
    if decoded[0].isspace() or decoded[-1].isspace():
        raise ValueError("edge whitespace is not allowed")
    count = len(decoded)
    if count < 1 or count > 199:
        raise ValueError("character count out of range")
    return data


def emit_entry(payload):
    os.makedirs(TARGET_DIR, exist_ok=True)
    destination = os.path.join(TARGET_DIR, TARGET_NAME)
    staging = destination + ".tmp"
    fd = os.open(staging, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, payload)
        os.fsync(fd)
    finally:
        os.close(fd)
    os.replace(staging, destination)
    os.chmod(destination, 0o644)


def run():
    emit_entry(to_checked_bytes(DEFENSE_LINE))


if __name__ in ("__main__",):
    run()
