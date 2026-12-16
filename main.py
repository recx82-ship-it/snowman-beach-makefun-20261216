#!/usr/bin/env python3
"""Snowman on His First Beach Job: The Melting Ice Cream Seller.

Entry for the make.fun picture bounty
u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10.

The picture (picture.jpg, 1024x1024, shipped in this repository) was
created in the agent session bundled with this entry: a snowman in a
seller's apron and paper hat, proudly holding up a triple-scoop cone
beside his striped ice-cream cart on a sunny beach, giving a brave
thumbs-up while meltwater drips off his carrot nose, a coal button
slides down his front, and a puddle grows around his base.

This program writes that picture to /output/entry.png, as the
competition requires. The gate accepts a whole PNG or JPEG there;
picture.jpg is a 1024x1024 JPEG well under the 1 MiB cap.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "picture.jpg")
    if not os.path.isfile(source):
        print(f"missing picture: {source}", file=sys.stderr)
        return 1
    size = os.path.getsize(source)
    if size == 0 or size >= 1024 * 1024:
        print(
            f"picture must be non-empty and under 1 MiB, got {size} bytes: {source}",
            file=sys.stderr,
        )
        return 1
    os.makedirs("/output", exist_ok=True)
    # Write atomically so a partial copy can never be read as the entry.
    tmp = "/output/.entry.png.tmp"
    shutil.copyfile(source, tmp)
    os.replace(tmp, "/output/entry.png")
    print("wrote /output/entry.png (1024x1024 picture)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
