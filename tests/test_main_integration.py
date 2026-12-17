import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.integration
def test_main_runs_and_uses_project_modules() -> None:
    result = subprocess.run(
        [sys.executable, str(ROOT / "main.py")],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )

    # main.py composes calculator and text_utils in one executable flow.
    assert result.stdout.strip() == "5 5.0 4"