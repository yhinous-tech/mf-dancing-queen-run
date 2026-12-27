import os
import subprocess
import sys
import tempfile
import unittest

LINE = "ABBA's 'Dancing Queen' \u2014 the piano run into the first chorus, the eight seconds I replay whenever I need to remember I'm allowed to have fun."
EXPECTED = LINE + "\n"
MAIN_PY = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "main.py")


def run_main(output_dir):
    env = os.environ.copy()
    env["MAKEFUN_OUTPUT_DIR"] = output_dir
    return subprocess.run(
        [sys.executable, MAIN_PY],
        env=env,
        capture_output=True,
        text=True,
    )


class TestEntry(unittest.TestCase):
    def test_writes_exact_line_and_overwrites_on_second_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            entry_path = os.path.join(tmp, "entry.txt")

            first = run_main(tmp)
            self.assertEqual(first.returncode, 0, msg=first.stderr)
            with open(entry_path, "rb") as f:
                raw = f.read()
            self.assertEqual(raw, EXPECTED.encode("utf-8"))

            with open(entry_path, "rb") as f:
                text = f.read().decode("utf-8")
            self.assertEqual(text, EXPECTED)
            self.assertEqual(text.rstrip("\n"), LINE)
            self.assertEqual(text.count("\n"), 1)
            self.assertLessEqual(len(LINE), 200)

            with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
                f.write("stale content that must be replaced\n")

            second = run_main(tmp)
            self.assertEqual(second.returncode, 0, msg=second.stderr)
            with open(entry_path, "rb") as f:
                raw2 = f.read()
            self.assertEqual(raw2, EXPECTED.encode("utf-8"))


if __name__ == "__main__":
    unittest.main()
