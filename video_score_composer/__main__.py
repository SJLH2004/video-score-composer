# -*- coding: utf-8 -*-
"""python -m video_score_composer {scan|render} ..."""
import sys


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help"):
        print("usage: python -m video_score_composer {scan|render} ...")
        print("  scan   <video> [--out rhythm.json]   -> rhythm map")
        print("  render <arrangement.json> <out.wav> -> render audio")
        return 0 if argv else 2
    cmd, rest = argv[0], argv[1:]
    if cmd == "scan":
        from .rhythm_scan import main as run
        return run()
    if cmd == "render":
        from .score_engine import main as run
        return run(rest)
    print("unknown command: %s" % cmd)
    return 2


if __name__ == "__main__":
    sys.exit(main())