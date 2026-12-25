# -*- coding: utf-8 -*-
"""apply_cet6.py: 落库入口 (Py_Main 不继承环境变量时用这个)."""
import os
import sys

os.environ["CET6_APPLY"] = "1"

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import add_cet6  # noqa: E402

sys.stdout.flush()
code = add_cet6.main()
sys.stdout.flush()
sys.exit(code)
