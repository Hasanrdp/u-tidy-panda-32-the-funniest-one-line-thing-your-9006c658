"""Last words of a laptop dying at 1%: a concession, not a charger plea."""

import hashlib
import os

LINE = "Tell the printer it wins. At 1%, it always knew exactly when I was weakest."
EXPECTED_SHA256 = "a4f0a14afb780942548c9e567846e360432a96edd07fe6a514349f287f26eb55"
EXPECTED_BYTES = 75


def main() -> None:
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 120
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert len(data) == EXPECTED_BYTES
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
