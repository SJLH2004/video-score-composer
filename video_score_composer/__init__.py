# -*- coding: utf-8 -*-
"""video-score-composer: compose an original score locked to picture motion.

Two entry points:
    vsc-scan <video>     -> rhythm map (action peaks, scene boundaries, tempo)
    vsc-render <json> <wav> -> render an arrangement to 48 kHz stereo WAV
"""
__version__ = "1.1.0"
__all__ = ["__version__"]