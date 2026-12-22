# Copyright (c) 2024 ipdb development team
#
# This file is part of ipdb.
# Redistributable under the revised BSD license
# https://opensource.org/licenses/BSD-3-Clause

import os
import subprocess
import sys
import unittest

try:
    import setuptools
except ImportError:
    setuptools = None


ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SETUP_PY = os.path.join(ROOT_DIR, "setup.py")


class SetupTest(unittest.TestCase):
    @unittest.skipUnless(
        setuptools is not None and os.path.exists(SETUP_PY),
        "requires setuptools and setup.py",
    )
    def test_setup_no_unknown_distribution_options(self):
        proc = subprocess.Popen(
            [
                sys.executable,
                "-W",
                "error:Unknown distribution option:UserWarning",
                SETUP_PY,
                "--name",
            ],
            cwd=ROOT_DIR,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        stdout, stderr = proc.communicate()
        stdout_text = stdout.decode("utf-8", "replace")
        stderr_text = stderr.decode("utf-8", "replace")
        self.assertEqual(proc.returncode, 0, stderr_text)
        self.assertEqual(stdout_text.strip(), "ipdb")
