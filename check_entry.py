#!/usr/bin/env python3
import os
import shutil
import subprocess
import tempfile
from pathlib import Path


def main():
    source = Path(__file__).with_name("main.py")
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        copied_main = temp_path / "main.py"

        # Only the temporary copy is rewritten; main.py remains untouched.
        contents = source.read_text()
        copied_main.write_text(contents.replace("/output", temp_dir))

        subprocess.run(["python3", str(copied_main)], cwd=temp_dir, check=True)

        entry = (temp_path / "entry.txt").read_text()
        assert 1 <= len(entry) <= 140, f"entry.txt length out of range: {len(entry)}"
        assert not entry.isspace(), "entry.txt must not be whitespace-only"

    print("OK")


if __name__ == "__main__":
    main()
