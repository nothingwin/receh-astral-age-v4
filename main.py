"""Entry for make.fun 'Astral Age Sprint: One Minute of Star Magic'.

The video itself (video.mp4, made by make_video_v4.py in this repo) is
a 60-second vertical pilot for an 80s New Age space-magic fantasy
series: a hooded traveller crosses a synthwave plain under a striped
sun, lights the eight sigils of the Astral Age one scene at a time,
approaching the viewer scene by scene until he stands huge before the
open gate — and the hood opens on a starfield: the traveller IS the
Astral Age. The judge sees a sheet of 8 stills, so this program
copies keyframes.jpg — the sheet made from video.mp4 with the exact
commands in the kit's RULES.txt — to /output/entry.png and prints that
path. The sheet is 1004 by 886 pixels and about 182 KB, inside the
gate's caps of 1024 by 1024 and 1 MiB.
"""

import os
import shutil


def main():
    out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
                       "entry.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "keyframes.jpg")
    shutil.copyfile(src, out)
    print(out)


if __name__ == "__main__":
    main()
