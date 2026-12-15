"""Regression coverage for KDF manifest conditions in the public pack catalog."""

import tempfile
import unittest
from pathlib import Path

import yaml

from ci.ficsit_page import ConfigurationError, _render_pack, collect_packs


class PackConditionsTest(unittest.TestCase):
    def collect(self, **fields):
        manifest = dict(ref="Example", name="Example", version="1", description="Example", contributer="Tester")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "pack.yml").write_text(yaml.safe_dump(manifest | fields), encoding="utf-8")
            return collect_packs(root)[0]

    def test_existing_mapping_and_unconditional_pack(self):
        self.assertEqual(self.collect(conditions={"hasMod": "KLib"}).required_mods, ("KLib",))
        self.assertIn("Always active", _render_pack(self.collect()))

    def test_standalone_exclusion_is_not_a_dependency(self):
        pack = self.collect(conditions=[
            {"hasMod": ["SatisfactoryPlus", "MkPlus"]},
            {"hasMod": ["MkPlus", "KLib"]},
            {"hasMod": "MkPlusSFPlus", "ifNotMatch": True},
        ])
        self.assertEqual(pack.required_mods, ("SatisfactoryPlus", "MkPlus", "KLib"))
        self.assertNotIn("MkPlusSFPlus", _render_pack(pack))

    def test_negative_only_is_conditional(self):
        pack = self.collect(conditions={"hasMod": "OldPatch", "ifNotMatch": True})
        self.assertEqual(pack.required_mods, ())
        self.assertNotIn("Always active", _render_pack(pack))

    def test_alternatives_only_share_common_requirements(self):
        for key in ("conditionBehavior", "conditionBehaivor"):
            pack = self.collect(conditions=[{"hasMod": ["A", "B"]}, {"hasMod": ["A", "C"]}], **{key: "OR"})
            self.assertEqual(pack.required_mods, ("A",))

    def test_invalid_entries_are_rejected(self):
        for conditions in ("bad", [None], [{"ifNotMatch": "true"}], [{"hasMod": 42}]):
            with self.subTest(conditions=conditions), self.assertRaises(ConfigurationError):
                self.collect(conditions=conditions)
