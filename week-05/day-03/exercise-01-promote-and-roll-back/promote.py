"""Given code for exercise 1: cells 2 to 6 run it. It registers the retrained model once, says which version
the alias champion names on your model, and reads the class's endpoint, trainer-case-selection, which the
trainer runs. It changes no endpoint. You do not need to read it.
"""
import mlflow


def register_once(model_name: str, run_id: str) -> tuple[mlflow.MlflowClient, str]:
    """Register the run's model as a new version of your model, once, and return a client and the version.

    Args:
        model_name: your model's three-part name.
        run_id: the ID of the retrained model's run.

    Returns:
        (an MLflow client on the Unity Catalog registry, the version number registered from the run).
        A second call registers nothing new and returns the same version.
    """
    mlflow.set_registry_uri("databricks-uc")
    client = mlflow.MlflowClient()
    before = [v.version for v in client.search_model_versions(f"name='{model_name}'") if v.run_id == run_id]
    version = before[0] if before else mlflow.register_model(f"runs:/{run_id}/model", model_name).version
    return client, str(version)


def alias_line(client: mlflow.MlflowClient, model_name: str) -> str:
    """Return one line: the version that the alias champion names on your model.

    Args:
        client: an MLflow client on the Unity Catalog registry.
        model_name: your model's three-part name.

    Returns:
        Such as "champion names version 2 of course.learner_07.case_selection_model."
    """
    return f"champion names version {client.get_model_version_by_alias(model_name, 'champion').version} of {model_name}."


def endpoint_facts(endpoint: str) -> dict | None:
    """Return the endpoint as the workspace holds it, or None when no endpoint has that name.

    Args:
        endpoint: the endpoint's name, such as trainer-case-selection.

    Returns:
        {"model": the model it serves, "version": the version it serves now, "pending": the version it is
        changing to or None, "ready": READY or NOT_READY, "update": NOT_UPDATING, IN_PROGRESS or UPDATE_FAILED}.
    """
    from databricks.sdk import WorkspaceClient
    from databricks.sdk.errors import NotFound

    try:
        e = WorkspaceClient().serving_endpoints.get(endpoint)
    except NotFound:
        return None
    now = e.config.served_entities if e.config and e.config.served_entities else []
    pending = e.pending_config.served_entities if e.pending_config and e.pending_config.served_entities else []
    return {"model": now[0].entity_name if now else (pending[0].entity_name if pending else None),
            "version": str(now[0].entity_version) if now else None,
            "pending": str(pending[0].entity_version) if pending else None,
            "ready": e.state.ready.value if e.state and e.state.ready else None,
            "update": e.state.config_update.value if e.state and e.state.config_update else None}


def served(endpoint: str) -> str:
    """Return one line: the model and version the endpoint serves now, and whether it is changing.

    Args:
        endpoint: the endpoint's name, such as trainer-case-selection.

    Returns:
        Such as "The class's endpoint, trainer-case-selection, serves version 1 of
        course.trainer.case_selection_model. It is not changing."
    """
    f = endpoint_facts(endpoint)
    if f is None:
        return f"No endpoint named {endpoint}. Tell the trainer."
    head = f"The class's endpoint, {endpoint},"
    if f["version"] is None:
        return f"{head} serves no version yet. It is changing to version {f['pending']}."
    now = f"{head} serves version {f['version']} of {f['model']}."
    if f["update"] == "IN_PROGRESS":
        return f"{now} It is changing to version {f['pending']}."
    if f["update"] == "UPDATE_FAILED":
        return f"{now} Its last change failed. Tell the trainer."
    return f"{now} It is not changing."
