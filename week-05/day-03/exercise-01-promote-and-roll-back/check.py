"""The done check for exercise 1. In Databricks, cell 7 of the notebook runs it: it reads your model's
versions, the version champion names and the description of the new version from the workspace, and from
the notebook your prediction in cell 5 and the line cell 5 read from the class's endpoint. Without Databricks, from the course folder:

    python3 week-05/day-03/exercise-01-promote-and-roll-back/check.py --start
    python3 week-05/day-03/exercise-01-promote-and-roll-back/check.py <facts.json>

reads the same facts from a JSON file (or the notebook's starting state). No model is called.
"""
import json
import re
import sys
from pathlib import Path

START = {"model": "course.learner_NN.case_selection_model", "endpoint": "trainer-case-selection",
         "last_good": "1", "new": None, "champion": "1", "description": None, "i_expect": "",
         "endpoint_now": ""}


def reason_left(text: str | None, last_good: str, new: str = "2") -> list[str]:
    """Return what the reason on the new version still lacks.

    Args:
        text: the new version's description, or None.
        last_good: the version back in use.
        new: the new version's number, the one cell 3 printed.

    Returns:
        One line per part the reason lacks; an empty list when it has all three.
    """
    if not (text or "").strip():
        return [f"Version {new} has no reason yet. Write it on version {new}, the number cell 3 printed. Step 5."]
    out = []
    about_new = [s for s in re.split(r"[.;!?\n]", text) if re.search(rf"\b(version|v)\s*{new}\b", s, re.IGNORECASE)]
    if not any(re.search(r"\bnot\b|n't\b|\bno longer\b|\brolled back\b", s, re.IGNORECASE) for s in about_new):
        out.append(f"The reason does not say that version {new} is not in use. Step 5.")
    if not re.search(rf"\b(version|v)\s*{last_good}\b", text, re.IGNORECASE):
        out.append(f"The reason does not say which version is back in use: version {last_good}. Step 5.")
    if "deduction" not in text.lower():
        out.append("The reason does not say what the message in missed-cases.md saw: which returns the new version missed. Step 5.")
    return out


def left(f: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        f: the facts: model, endpoint (the class's), last_good (the version to roll back to), new (the
            retrained model's version, or None), champion (the version champion names on your model),
            description (the new version's description), i_expect (yes or no, typed in cell 5) and
            endpoint_now (the line cell 5 read from the class's endpoint, or empty).

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    if str(f["i_expect"]).strip().strip(".").lower() != "no":
        out.append("In cell 5, type yes or no: does the class's endpoint serve your new version now? Step 3.")
    if not str(f.get("endpoint_now") or "").strip():
        out.append("Run cell 5: it reads which version the class's endpoint serves. Step 3.")
    if f["new"] is None:
        out.append("The retrained model is not registered yet. Run cell 3. Step 2.")
        return out
    if str(f["champion"]) != str(f["last_good"]):
        out.append(f"champion names version {f['champion']}, not version {f['last_good']}. Run cell 6. Step 4.")
    out += reason_left(f["description"], str(f["last_good"]), str(f["new"]))
    return out


def report(f: dict) -> str:
    """Return what the check cell prints: Done, or Not yet with each thing left."""
    out = left(f)
    if not out:
        return (f"Done: champion names version {f['last_good']}, version {f['new']} holds your reason, "
                "and you read which version the class's endpoint serves.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + item for item in out])


def in_notebook(g: dict) -> str:
    """Return what the check cell prints, from the notebook's values and the workspace (cell 7 passes them)."""
    import mlflow
    import supply

    given = g["given"]
    mlflow.set_registry_uri("databricks-uc")
    client = mlflow.MlflowClient()
    model = given["model"]
    new = [v for v in client.search_model_versions(f"name='{model}'") if v.run_id == given["run_id"]]
    facts = {"model": model, "endpoint": given["endpoint"], "last_good": given["last_good"],
             "new": str(new[0].version) if new else None,
             "champion": supply.champion_version(client, model),
             "description": client.get_model_version(model, new[0].version).description if new else None,
             "i_expect": g.get("i_expect", ""), "endpoint_now": g.get("endpoint_now", "")}
    return report(facts)


if __name__ == "__main__":
    given = START if sys.argv[1:] == ["--start"] else json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(report(given))
