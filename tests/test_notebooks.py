"""The generated notebooks must run and print what the example programs print."""

import json
import subprocess
import sys

import pytest

from conftest import EXAMPLES

sys.path.insert(0, str(EXAMPLES.parent / "scripts"))
import make_notebooks  # noqa: E402


@pytest.fixture(scope="module")
def folder(tmp_path_factory):
    target = tmp_path_factory.mktemp("notebooks") / "out"
    make_notebooks.build(target)
    return target


def test_every_example_has_a_notebook():
    lessons = {example for example, *_ in make_notebooks.LESSONS.values()}
    assert lessons == {path.stem for path in EXAMPLES.glob("*.py")}


@pytest.mark.parametrize("number", make_notebooks.LESSONS)
def test_notebook_runs_like_the_program(number, folder, run_example):
    example, page, _, _ = make_notebooks.LESSONS[number]
    cells = json.loads((folder / f"{page}.ipynb").read_text(encoding="utf-8"))["cells"]
    code = "\n".join("".join(c["source"]) for c in cells if c["cell_type"] == "code")
    run = subprocess.run([sys.executable, "-"], input=code, cwd=folder, capture_output=True,
                         text=True, encoding="utf-8")
    assert run.returncode == 0, run.stderr
    assert run.stdout.startswith(run_example(f"{example}.py"))
    assert "Not started yet" in run.stdout  # the exercise at the end is still a stub
