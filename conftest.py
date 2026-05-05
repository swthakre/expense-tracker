"""Test configuration for the expense‑tracker project.

The ``utils`` package lives in the project root, but when pytest runs it does
not automatically include the repository root on ``sys.path``.  Adding the
root directory ensures that ``import utils.xxx`` works inside the test suite.
"""

import os
import sys

# Ensure the repository root (the directory containing this file) is on the
# import path.
repo_root = os.path.abspath(os.path.dirname(__file__))
if repo_root not in sys.path:
    sys.path.insert(0, repo_root)
