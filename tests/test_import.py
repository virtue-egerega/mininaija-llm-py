"""Smoke test: is the project installed into the environment correctly?

If this fails, every other test will fail too, with more confusing errors.
Fix the setup first (run `uv sync`), then look at anything else.
"""

import unittest
from pathlib import Path


class TestPackageImport(unittest.TestCase):
    def test_package_imports(self):
        # The import itself is the test: it only succeeds if `uv sync` installed
        # the project. With the src/ layout, Python can't find the package just
        # because we happen to be standing in the repo folder.
        import mininaija_llm

        self.assertEqual(mininaija_llm.__name__, "mininaija_llm")

    def test_package_comes_from_src(self):
        # Guards against importing a stale or stray copy from somewhere else:
        # the package we test must be the one we're editing in src/.
        import mininaija_llm

        package_dir = Path(mininaija_llm.__file__).resolve().parent
        self.assertEqual(package_dir.parent.name, "src")
        self.assertEqual(package_dir.name, "mininaija_llm")


if __name__ == "__main__":
    unittest.main()
