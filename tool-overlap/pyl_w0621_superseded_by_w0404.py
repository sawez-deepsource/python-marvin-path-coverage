"""Both PYL-W0621 (redefined-outer-name) and PYL-W0404 (reimported)
fire on the same line. Per run_pylint.py's SUPERSEDED_BY map,
W0621 is dropped (W0404 is the more specific finding).

Regression test: master vs branch should both emit exactly ONE issue
on the duplicate import line -- PYL-W0404 -- never both.
"""
# pylint: disable=missing-docstring,unused-import

import os
import os  # PYL-W0404 fires here (reimported); PYL-W0621 would too but is suppressed.
