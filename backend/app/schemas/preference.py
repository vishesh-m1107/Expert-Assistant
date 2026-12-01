from typing import Literal

from pydantic import BaseModel


class PreferencesUpdate(BaseModel):
    theme: Literal["light", "dark", "system"] | None = None
    notifications: bool | None = None
    language: str | None = None