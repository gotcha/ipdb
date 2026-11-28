# Copyright (c) 2012-2016 Marc Abramowitz and ipdb development team
#
# This file is part of ipdb.
# Redistributable under the revised BSD license
# https://opensource.org/licenses/BSD-3-Clause

import os
import subprocess
import sys
import unittest


class ImportTest(unittest.TestCase):
    def test_import(self):
        from ipdb import set_trace, post_mortem, pm, iex, run, runcall, runeval

        set_trace  # please pyflakes
        post_mortem  # please pyflakes
        pm  # please pyflakes
        iex  # please pyflakes
        run  # please pyflakes
        runcall  # please pyflakes
        runeval  # please pyflakes

    def _run_python(self, *args):
        repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        env = os.environ.copy()
        pythonpath = env.get("PYTHONPATH", "")
        env["PYTHONPATH"] = (
            repo_root + os.pathsep + pythonpath if pythonpath else repo_root
        )
        proc = subprocess.Popen(
            [sys.executable] + list(args),
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        stdout, stderr = proc.communicate()
        return (
            proc.returncode,
            stdout.decode("utf-8", "replace"),
            stderr.decode("utf-8", "replace"),
        )

    def test_import_does_not_load_main(self):
        returncode, _, stderr = self._run_python(
            "-c",
            "import ipdb, sys; assert 'ipdb.__main__' not in sys.modules",
        )
        self.assertEqual(returncode, 0, stderr)

    def test_python_m_ipdb_no_runtime_warning(self):
        returncode, _, stderr = self._run_python(
            "-Werror::RuntimeWarning", "-m", "ipdb", "-h"
        )
        self.assertEqual(returncode, 0, stderr)
        self.assertNotIn("RuntimeWarning", stderr)
