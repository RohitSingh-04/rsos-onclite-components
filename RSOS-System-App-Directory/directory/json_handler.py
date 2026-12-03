from dotenv import load_dotenv
import os
import json
from .schema import AppSchema, App
from typing import Any, Literal
from pathlib import Path

load_dotenv()

JSON_FILE = os.getenv("APP_DIR_JSON_LOCATION") or "RSOS-System-App-Directory/app.json"

def _json_file_path() -> Path:
    path = Path(JSON_FILE)
    if path.is_absolute():
        return path

    module_directory = Path(__file__).resolve().parent
    candidates = (
        Path.cwd() / path,
        module_directory.parent / "app.json",
        module_directory.parent.parent / path,
    )
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return module_directory.parent / "app.json"

def read_json() -> Any:
    path = _json_file_path()
    if not path.exists():
        return []
    if path.stat().st_size == 0:
        return []
    with path.open("r", encoding="utf-8") as apps:
        return json.load(apps)

def write_json(data: list[AppSchema]):
    path = _json_file_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    serialized = [
        app.model_dump(mode="json") if isinstance(app, AppSchema) else app
        for app in data
    ]
    with path.open("w", encoding="utf-8") as apps:
        json.dump(serialized, apps, indent=2)

def get_directory():
    apps = read_json()
    app_directory = []
    #convert json dict to a list of AppSchema
    for app in apps:
        app_schema = AppSchema.model_validate_json(json.dumps(app))
        app_directory.append(app_schema)

    return app_directory

def find_one(app_data: AppSchema, app_directory: list[AppSchema]) -> int | None:
    for index, app in enumerate(app_directory):
        if app == app_data:
            return index
    return None

def find_all(app_data: AppSchema, app_directory: list[AppSchema]) -> list[int]:

    indexes = [index for index, app in enumerate(app_directory) if app == app_data]
    return indexes

def find_by(value: str, by: Literal["app_name", "package_name"]) -> AppSchema | None:

    app_directory = get_directory()
    value = value.strip()
    if by not in (App.NAME, App.PACKAGE):
        raise ValueError(f"Invalid Value for filter!\nuse {App.NAME} or {App.PACKAGE}!")
        
    for app in app_directory:
        if by == App.NAME and app.app_name == value:
            return app
        
        if by == App.PACKAGE and app.package_name == value:
            return app

    return None

def find_all_by(value: str, by: Literal["app_name", "package_name"]) -> list[AppSchema]:

    app_directory = get_directory()
    value = value.strip()
    if by not in (App.NAME, App.PACKAGE):
        raise ValueError(f"Invalid Value for filter!\nuse {App.NAME} or {App.PACKAGE}!")
    apps = []
    for app in app_directory:
        if by == App.NAME and app.app_name == value:
            apps.append(app)
        if by == App.PACKAGE and app.package_name == value:
            apps.append(app)

    return apps

    


