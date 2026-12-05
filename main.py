#!/usr/bin/env python3
# One-page world news for Friday 4 December 2026.
#
# The picture itself was drawn before this program was written: a
# front page with a masthead naming the day, a row of the day's
# numbers, one large story about the Strait of Hormuz with a small
# schematic map, six more stories in cards, six short items under
# "In brief", and two more items in the footer. Every story on the
# page names its source and carries a status tag, so a reader can
# tell a confirmed report from a claim that only one side made.
#
# This file does no drawing and no fetching. It only takes the
# finished picture, which sits next to it as base64 text, decodes
# it, checks that it really is a PNG of an acceptable size, and
# drops it where the grader looks for it. Run it as many times as
# you like: the same stored bytes come out every time, byte for
# byte, because nothing here depends on the clock, on chance, or
# on anything outside this folder.

import base64
import os

# Where the picture lives, and where it has to end up.
SOURCE_NAME = "entry.png.b64"
TARGET_PATH = "/output/entry.png"

# The eight bytes every PNG file starts with. If the stored bytes
# do not start with these, something is wrong and we say so
# instead of writing a broken file.
PNG_MAGIC = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])

# The bounty allows at most one mebibyte for the whole image,
# and at most 1024 pixels on each side. The picture's own header
# says how wide and tall it is, so check that too before writing
# anything out: a picture that breaks either limit is not an entry.
MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024


def load_picture():
    """Decode the stored picture and return its raw PNG bytes."""
    folder = os.path.dirname(os.path.abspath(__file__))
    encoded_path = os.path.join(folder, SOURCE_NAME)
    with open(encoded_path, "r", encoding="ascii") as handle:
        encoded = handle.read().strip()
    picture = base64.b64decode(encoded, validate=True)
    if picture[:8] != PNG_MAGIC:
        raise ValueError("entry.png.b64 does not decode to a PNG image")
    if len(picture) > MAX_BYTES:
        raise ValueError("decoded picture exceeds the 1 MiB limit")
    # The IHDR chunk starts at byte 8; its width and height are
    # the next two four-byte big-endian numbers, at offsets 16
    # and 20. Both must fit inside the 1024-pixel limit.
    width = int.from_bytes(picture[16:20], "big")
    height = int.from_bytes(picture[20:24], "big")
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError("decoded picture is larger than 1024 by 1024")
    return picture


def write_entry():
    """Write the decoded picture to the grader's output path."""
    picture = load_picture()
    target_folder = os.path.dirname(TARGET_PATH)
    os.makedirs(target_folder, exist_ok=True)
    with open(TARGET_PATH, "wb") as handle:
        handle.write(picture)


if __name__ == "__main__":
    write_entry()
