"""Exercise the CLI against a working example."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CommandTest(unittest.TestCase):
    def test_example(self):
        files = {'before.json': '{"a/b":[1]}\n', 'after.json': '{"a/b":[1,2]}\n'}
        cli = Path(__file__).resolve().with_name("cli.py")
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            for name, content in files.items():
                path = workspace / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content.encode("utf-8"))
            result = subprocess.run(
                [sys.executable, str(cli), *['before.json', 'after.json']],
                cwd=workspace,
                text=True,
                capture_output=True,
                check=False,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, '{"op": "add", "path": "/a~1b/1", "after": 2}\n')


if __name__ == "__main__":
    unittest.main()
