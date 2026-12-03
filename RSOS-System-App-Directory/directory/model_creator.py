from .schema import AppSchema
from datetime import date
from pydantic import ValidationError
import traceback

def create_app_schema(app_name: str, package_name: str, latest_version: str, latest_version_code: int, category: str, is_system: bool, release_date: date, url: str, icon_url: str) -> AppSchema:
    try:
        return AppSchema(app_name=app_name, package_name=package_name, latest_version=latest_version, latest_version_code=latest_version_code, category=category, is_system=is_system, release_date=release_date, url=url, icon_url=icon_url)

    except ValidationError:
        traceback.print_exc()