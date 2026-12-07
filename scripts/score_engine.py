#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""CLI wrapper — kept so existing docs/CI paths keep working.

The real implementation lives in ``video_score_composer/score_engine.py``
(installable via ``pip install video-score-composer``).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from video_score_composer.score_engine import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
