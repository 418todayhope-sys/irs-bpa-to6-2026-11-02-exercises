"""The done check for exercise 2. In Databricks, cell 5 of the notebook runs it: it reads the class's
endpoint from the workspace (its served model, version, size, scale to zero and state), and compares it
with what you typed in cell 2 from the endpoint's page and with the version the alias champion names;
then it reads your sentence in cell 4. Cell 3 runs `endpoint_facts` and `describe`. Without Databricks,
from the course folder:

    python3 week-05/day-01/exercise-02-read-the-class-endpoint/check.py --start
    python3 week-05/day-01/exercise-02-read-the-class-endpoint/check.py <facts.json>

reads the same facts from a JSON file (or the notebook's starting state). No endpoint is called.
"""
import json
import re
import sys
from pathlib import Path

TYPED = ["state", "served_model", "served_version", "size", "scale_to_zero", "serves_champion"]
CLASS_ENDPOINT = {"entity": "course.trainer.case_selection_model", "version": "1", "size": "Small",
                  "scale_to_zero": True, "ready": "READY", "update": "NOT_UPDATING"}  # as the trainer made it, 2026-12-04
START = {"endpoint": "trainer-case-selection", "champion": "1", "after_the_move": "", "found": CLASS_ENDPOINT,
         **{k: "" for k in TYPED}}


def plain(value: object) -> str:
    """Return a typed value as plain text: no quotes, spaces or full stop around it, in lower case."""
    return str(value).strip().strip("'\"`").strip().rstrip(".").strip().lower()


def version(value: object) -> str:
    """Return a typed version as its number: plain, with a leading word version taken off ("Version 1" gives 1)."""
    return re.sub(r"^version\s*", "", plain(value))


REASON = re.compile(r"because|since|\bpoint|still|stay|alias|touch|unchanged|not move|not change", re.I)  # a why


def yes_no(value: object) -> bool | None:
    """Return True for yes or on, False for no or off, None for anything else."""
    v = plain(value)
    return True if v in ("yes", "on", "true") else False if v in ("no", "off", "false") else None


def left(f: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        f: the facts: endpoint (its name), champion (the version the alias champion names), the six
            values typed in cell 2 (state, served_model, served_version, size, scale_to_zero,
            serves_champion), after_the_move (cell 4's sentence) and found (the endpoint as the
            workspace holds it, or None: its entity, version, size, scale_to_zero, ready and update).

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    e = f["found"]
    if e is None:
        return [f"Cell 5 could not read {f['endpoint']}. Tell the trainer. See \"If the endpoint is not ready\"."]
    out = []
    ready = "ready" if e.get("ready") == "READY" else "not ready"
    if plain(f["state"]).replace("_", " ") != ready:
        out.append("In cell 2, type the state the endpoint's page shows near the top. Step 2.")
    if plain(f["served_model"]) != plain(e.get("entity")):
        out.append("In cell 2, type the model the endpoint serves, with its three parts, as the page shows it "
                   "under Active configuration. Step 2.")
    if version(f["served_version"]) != plain(e.get("version")):
        out.append("In cell 2, type the version number the endpoint serves, beside its model. Step 2.")
    if plain(f["size"]) != plain(e.get("size")):
        out.append("In cell 2, type the endpoint's size as the page shows it: Small, Medium or Large. Step 2.")
    if yes_no(f["scale_to_zero"]) is not bool(e.get("scale_to_zero")):
        out.append("In cell 2, type yes or no: does the endpoint scale to zero? Step 2.")
    if yes_no(f["serves_champion"]) is not (str(e.get("version")) == str(f["champion"])):
        out.append("In cell 2, type yes or no: is the version it serves the number cell 1 printed for champion? "
                   "Step 2.")
    move = str(f["after_the_move"])
    served = str(e.get("version"))
    other = str(int(served) + 1) if served.isdigit() else "2"  # the version champion moves to
    if re.search(rf"^\W*(version\s*)?{other}\b|\b(serves?|serving|served|is on|loads?|uses?)\s+(the\s+)?(new\s+)?"
                 rf"(version\s*)?{other}(?!\d)", move, re.I):
        out.append(f"In cell 4, your sentence says the endpoint serves version {other} after champion moves. "
                   "Read the quote in step 4 again. Step 4.")
    elif not re.search(rf"(?<!\d){re.escape(served)}(?!\d)", move) or not REASON.search(move):
        out.append("In cell 4, say which version the endpoint serves after champion moves: its number, and why. "
                   "Step 4.")
    return out


def report(f: dict) -> str:
    """Return what the check cell prints: Done, or Not yet with each thing left."""
    out = left(f)
    if not out:
        e = f["found"]
        return (f"Done: {f['endpoint']} serves {e.get('entity')} version {e.get('version')}, size {e.get('size')}, "
                f"scale to zero {'on' if e.get('scale_to_zero') else 'off'}; moving champion does not change it.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + item for item in out])


def endpoint_facts(name: str) -> dict | None:
    """The endpoint as the workspace holds it, or None when it cannot be read."""
    from databricks.sdk import WorkspaceClient

    try:
        e = WorkspaceClient().serving_endpoints.get(name)
    except Exception:  # no endpoint of that name, or no permission to read it
        return None
    served = (e.config.served_entities if e.config and e.config.served_entities else None) or \
             (e.pending_config.served_entities if e.pending_config and e.pending_config.served_entities else [])
    first = served[0] if served else None
    return {"entity": getattr(first, "entity_name", None), "version": getattr(first, "entity_version", None),
            "size": getattr(first, "workload_size", None), "scale_to_zero": getattr(first, "scale_to_zero_enabled", None),
            "ready": e.state.ready.value if e.state and e.state.ready else None,
            "update": e.state.config_update.value if e.state and e.state.config_update else None}


def describe(name: str, e: dict | None) -> str:
    """Return what cell 3 prints: the endpoint's state and what it serves, in one line."""
    if e is None:
        return f"Cell 3 could not read {name}. Tell the trainer."
    return (f"{name}: {e.get('ready')}, update {e.get('update')}. Serves {e.get('entity')} version {e.get('version')}, "
            f"size {e.get('size')}, scale to zero {'on' if e.get('scale_to_zero') else 'off'}.")


def in_notebook(g: dict) -> str:
    """Return what the check cell prints, from the notebook's values (cell 5 passes them)."""
    if "champion" not in g:  # cell 1 not run since the last restart
        return "Not yet: 1 left.\n- Run cell 1 first: it gives what this check reads. Step 1."
    facts = {"endpoint": g["ENDPOINT"], "champion": g["champion"], "after_the_move": str(g.get("after_the_move", "")),
             "found": endpoint_facts(g["ENDPOINT"]), **{k: str(g.get(k, "")) for k in TYPED}}
    return report(facts)


if __name__ == "__main__":
    given = START if sys.argv[1:] == ["--start"] else json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(report(given))
