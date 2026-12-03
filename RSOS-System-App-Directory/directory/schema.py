from datetime import date, datetime
import re
from pydantic import BaseModel, Field, HttpUrl, field_validator
from typing import final, Literal

@final
class App:
    GENERAL:str = "General"
    SYSTEM:str = "System"
    USER:str = "User"
    UTILITY:str = "Utility"
    PACKAGE:str = "package_name"
    NAME:str = "app_name"

    def __init_subclass__(cls):
        raise TypeError(f"Cannot subclass {cls.__base__.__name__}")


PACKAGE_PATTERN = re.compile(r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+$")

APP_CATEGORIES = Literal[App.GENERAL, App.SYSTEM, App.USER, App.UTILITY]

class AppSchema(BaseModel):
    app_name: str = Field(min_length=1)
    package_name: str
    latest_version: str = Field(min_length=1)
    latest_version_code: int = Field(ge=1)
    category: APP_CATEGORIES
    is_system: bool
    release_date: date
    url: HttpUrl
    icon_url: HttpUrl

    @field_validator("release_date", mode="before")
    @classmethod
    def parse_release_date(cls, value):
        if isinstance(value, date):
            return value
        if isinstance(value, str):
            for date_format in ("%d/%m/%Y", "%Y-%m-%d"):
                try:
                    return datetime.strptime(value, date_format).date()
                except ValueError:
                    pass
        return value

    @field_validator("package_name")
    @classmethod
    def validate_package_name(cls, value: str) -> str:
        if not PACKAGE_PATTERN.fullmatch(value):
            raise ValueError("Invalid Java/Android package name")
        return value


    def __eq__(self, other: object):
        if not isinstance(other, AppSchema):
            return NotImplemented
        return self.package_name == other.package_name
