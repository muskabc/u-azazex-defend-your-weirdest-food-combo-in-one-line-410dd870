# Deterministic writer for the one-line food-combo defense entry.
import os

DEFENSE_LINE = "Kimchi on warm peanut butter toast: cold, crunchy, chili-garlic sour slashes hot, salty cream, so peanut butter never gets to glue your mouth shut."
TARGET_DIR = "/output"
TARGET_NAME = "entry.txt"


def to_checked_bytes(raw):
    data = raw.encode("utf-8")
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
    with open(destination, "wb") as handle:
        handle.write(payload)


def run():
    emit_entry(to_checked_bytes(DEFENSE_LINE))


if __name__ in ("__main__",):
    run()
