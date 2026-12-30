from __future__ import annotations

import os
import unittest
from pathlib import Path

from tests._isolation import ROOT, isolate_legacy_build as setUpModule, materialize


class IsolatedFixtureTests(unittest.TestCase):
    def test_legacy_home_and_children_are_disposable(self) -> None:
        self.assertFalse(Path.home().is_relative_to(ROOT))
        self.assertEqual(Path.cwd(), Path.home().resolve())
        self.assertTrue(Path(os.environ["QIONGLI_CONFIG_HOME"]).is_relative_to(Path.home()))
        self.assertNotIn("CARGO_TARGET_DIR", os.environ)

    def test_cache_reuses_each_target_and_stages_outside_checkout(self) -> None:
        root, first = materialize("unknown-target")
        other, second = materialize("other-target")
        self.assertEqual(first.returncode, 2, first.stderr)
        self.assertEqual(second.returncode, 2, second.stderr)
        self.assertIs(materialize("unknown-target")[1], first)
        self.assertNotEqual(other, root)
        self.assertFalse(root.is_relative_to(ROOT))
        self.assertFalse(other.is_relative_to(ROOT))
