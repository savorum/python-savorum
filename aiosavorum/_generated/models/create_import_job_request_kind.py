from enum import StrEnum

class CreateImportJobRequestKind(StrEnum):
    FILE = "file"
    TEXT = "text"
    URL = "url"
    URLS = "urls"

    def __str__(self) -> str:
        return str(self.value)
