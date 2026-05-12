from typing import Any
from adapter import FileAdapter
from json_handler import JsonHandler


class JsonFileAdapter(FileAdapter):
    """Adapta JsonHandler para a interface FileAdapter."""

    def __init__(self, filepath: str) -> None:
        self._handler = JsonHandler(filepath)

    def read(self) -> list[dict]:
        return self._handler.load()

    def insert(self, record: dict) -> None:
        self._handler.append_record(record)

    def remove(self, key: str, value: Any) -> bool:
        return self._handler.delete_where(key, value) > 0
