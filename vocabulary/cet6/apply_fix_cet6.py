# -*- coding: utf-8 -*-
"""apply_fix_cet6.py: 落库入口 (环境变量进不去 Py_Main 时用这个)."""
import os
import sys

os.environ["CET6_FIX"] = "1"

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import fix_cet6  # noqa: E402

sys.stdout.flush()
code = fix_cet6.main()
sys.stdout.flush()
os._exit(code)
