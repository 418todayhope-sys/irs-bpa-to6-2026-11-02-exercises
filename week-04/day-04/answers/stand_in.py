"""Run one of Thursday's exercise notebooks with no Databricks, against a stand-in for Spark.

    uv run --no-project --python 3.12 --with duckdb==1.4.3 --with pandas==3.1.1 --with scikit-learn==1.5.2 --with shap==0.46.0 --with matplotlib==3.9.2 --with numpy==2.1.3 python week-04/day-04/answers/stand_in.py exercise-01-three-features

Run it from the course folder. It loads the week's five tables into DuckDB, an in-process SQL
database, under the same names as in Databricks (course.returns.model_train and the rest, from
week-04/setup/day-01-course-data.py), and gives each notebook a `spark` with the two calls
Thursday's cells use: spark.table(name) and its toPandas(). scikit-learn then fits and counts as it
does in Databricks, and SHAP computes the pushes. Each chart is drawn to memory and not shown
(matplotlib's Agg backend). It runs every code cell of the exercise's starting notebook (its check prints
Not yet), and of the answer's notebook (its check prints Done:), and it ends with that Done: line. Nothing is sent to a model or to
Databricks. The run in Databricks is still a trainer gap: only that run shows what toPandas()
returns there, which scikit-learn the class's compute has, and that SHAP is on it.
"""
import contextlib
import io
import json
import os
import sys
import warnings
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")   # draw each chart to memory: no window opens

import duckdb
import pandas as pd

DAY = Path(__file__).resolve().parents[1]
COURSE = DAY.parents[1]
SETUP = COURSE / "week-04" / "setup" / "day-01-course-data.py"


class Frame:
    """The part of a Spark DataFrame that Thursday's cells use, over a pandas table."""

    def __init__(self, data: pd.DataFrame) -> None:
        self.data = data

    @property
    def columns(self) -> list[str]:
        return list(self.data.columns)

    def count(self) -> int:
        return len(self.data)

    def toPandas(self) -> pd.DataFrame:
        """Return a copy, as Spark does: an empty label is None, an empty amount is NaN."""
        data = self.data.copy()
        for name in data.columns:
            if not pd.api.types.is_numeric_dtype(data[name]):
                data[name] = data[name].astype(object).where(data[name].notna(), None)
        return data


class Spark:
    """The stand-in session: Databricks' three-part names over one DuckDB database."""

    def __init__(self) -> None:
        self.db = duckdb.connect()

    def sql(self, statement: str) -> Frame:
        result = self.db.execute(statement)
        return Frame(result.df() if result.description else pd.DataFrame())

    def table(self, name: str) -> Frame:
        return self.sql(f"SELECT * FROM {name}")


STAND_IN = Spark()


def load_tables() -> None:
    """Load the five week 4 tables from the setup's own generator."""
    course = {"__name__": "course_data"}
    exec(SETUP.read_text(encoding="utf-8"), course)
    db = STAND_IN.db
    db.execute("ATTACH ':memory:' AS course")
    db.execute("CREATE SCHEMA course.returns")
    tables = {"model_returns": (course["RETURN_COLUMNS"], course["returns"]()),
              "model_features": (course["FEATURE_COLUMNS"], course["feature_rows"]())}
    tables.update({name: (course["FEATURE_COLUMNS"], course["set_rows"](name)) for name in course["SETS"]})
    kinds = {"INT": "Int64", "STRING": "object", "DOUBLE": "float64"}
    for name, (columns, rows) in tables.items():
        data = pd.DataFrame([[r[c] for c, _, _ in columns] for r in rows], columns=[c for c, _, _ in columns])
        data = data.astype({c: kinds[k] for c, k, _ in columns})
        db.register("_rows", data)
        db.execute(f"CREATE TABLE course.returns.{name} AS SELECT * FROM _rows")
        db.unregister("_rows")


def run(notebook: Path) -> str:
    """Run every code cell of one notebook in order, in its own folder, and return what it printed."""
    # A cell that starts with % is a Databricks magic, such as `%pip install shap`: here the library is
    # already in the uv environment, so the cell is skipped.
    cells = ["".join(c["source"]) for c in json.loads(notebook.read_text(encoding="utf-8"))["cells"]
             if c["cell_type"] == "code" and not "".join(c["source"]).lstrip().startswith("%")]
    names = {"spark": STAND_IN, "__name__": "__main__"}
    here = os.getcwd()
    out = io.StringIO()
    os.chdir(notebook.parent)
    try:
        with contextlib.redirect_stdout(out):
            for cell in cells:
                exec(compile(cell, str(notebook), "exec"), names)
    finally:
        os.chdir(here)
    return out.getvalue()


if __name__ == "__main__":
    exercise = sys.argv[1]
    # scikit-learn 1.5.2 with a newer SciPy warns about a solver option it no longer needs; the fit is the same.
    warnings.filterwarnings("ignore", message="Unknown solver options: iprint")
    warnings.filterwarnings("ignore", message=".*FigureCanvasAgg is non-interactive.*")
    load_tables()
    for label, path in (("start", DAY / exercise / "exercise.ipynb"), ("answer", DAY / "answers" / exercise / "exercise.ipynb")):
        printed = run(path)
        print(f"== {label}: {path.relative_to(COURSE).as_posix()}")
        print(printed.rstrip())
    # The answer's last printed line may be its optional cell's; say again what its check printed.
    done = [line for line in printed.splitlines() if line.startswith("Done:")]
    if not done:
        sys.exit("The answer's check did not print Done:")
    print("== the answer's check")
    print(done[-1])
