"""Turn the Start Here examples into notebooks that run in the browser (JupyterLite).

    python scripts/make_notebooks.py                    # writes build/notebooks/
    pip install -r requirements-lab.txt
    cd build && jupyter lite build --contents notebooks --output-dir ../site/lab --no-sourcemaps

The Python files in examples/ stay the only source: notebooks are generated, never edited or
committed. A new cell starts at every `# --8<--` marker, so the cells match the snippets that
the lesson pages show. Only the standard library is needed.
"""

import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
SITE = "https://robonn-club.github.io/guidebook/start-here"

# lesson number: (example, page, title, function of the exercise)
LESSONS = {
    1: ("bayes_filter_1d", "1-bayes-filter", "Where am I? The Bayes filter", "update_two_sensors"),
    2: ("kalman_filter_1d", "2-kalman-filter", "The Kalman filter", "kf_step"),
    3: ("ekf_localization", "3-ekf-localization", "Localizing a real robot: the EKF", "bearing_jacobian"),
    4: ("particle_filter", "4-particle-filter", "The particle filter", "inject_random_particles"),
    5: ("occupancy_grid", "5-occupancy-grid", "What is around me? Occupancy grids", "update_cell"),
    6: ("plan_and_follow", "6-plan-and-follow", "How do I get there? A* and pure pursuit", "octile_distance"),
}
MARKER = re.compile(r"^# --8<-- \[(?:start|end):\w+\]\n", flags=re.M)
DOCSTRING = re.compile(r'\A""".*?"""\n', flags=re.S)


def cells_of(source):
    """Split a Python file at its snippet markers and drop the module docstring."""
    parts = MARKER.split(DOCSTRING.sub("", source))
    return [part.strip("\n") for part in parts if part.strip()]


def notebook(number):
    example, page, title, function = LESSONS[number]
    cells = []

    def add(kind, text):
        cell = dict(id=f"cell-{len(cells)}", cell_type=kind, metadata={},
                    source=text.splitlines(keepends=True))
        cells.append(cell | (dict(outputs=[], execution_count=None) if kind == "code" else {}))

    add("markdown", f"# {number} · {title}\n\n"
        f"This is the program of [Lesson {number}]({SITE}/{page}/), ready to run and change. "
        "Click a cell and press **Shift + Enter** to run it, or choose *Run → Run All Cells*. "
        "The first cell takes a while, because your browser loads Python first.\n\n"
        "Your changes stay in this browser. Nothing is sent to us.")
    source = (EXAMPLES / f"{example}.py").read_text(encoding="utf-8")
    summary = source.splitlines()[0].strip('"')
    add("code", "import sys\n\nimport numpy as np\n\n"
        f'__doc__ = "{summary}"\n'
        f'sys.argv = ["{example}.py"]  # add options here, as you would after the file name')
    for part in cells_of(source):
        add("code", part)

    stub = cells_of((EXAMPLES / f"exercises/lesson_{number}.py").read_text(encoding="utf-8"))
    add("markdown", f"## Exercise\n\nFill in the function, run its cell, then run the check below it. "
        f"The [lesson page]({SITE}/{page}/#exercises) explains the task and has the solution.")
    add("code", "\n\n\n".join(stub))
    add("code", f"from check import check\n\ncheck({number}, {function});")
    return dict(nbformat=4, nbformat_minor=5, cells=cells, metadata=dict(
        kernelspec=dict(name="python", display_name="Python (Pyodide)", language="python"),
        language_info=dict(name="python")))


def build(target):
    """Write the notebooks and the Python files they import into an empty folder."""
    target = Path(target)
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    for number, (_, page, _, _) in LESSONS.items():
        text = json.dumps(notebook(number), ensure_ascii=False, indent=1)
        (target / f"{page}.ipynb").write_text(text + "\n", encoding="utf-8")
    for source in [*EXAMPLES.glob("*.py"), EXAMPLES / "exercises/check.py"]:
        shutil.copy(source, target)


if __name__ == "__main__":
    build(ROOT / "build/notebooks")
    print(f"{len(LESSONS)} notebooks written to build/notebooks", file=sys.stderr)
