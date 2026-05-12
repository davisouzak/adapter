from typing import Any
from adapter import FileAdapter
from xml_handler import XmlHandler


class XmlFileAdapter(FileAdapter):
    """Adapta XmlHandler para a interface FileAdapter."""

    def __init__(self, filepath: str, root_tag: str = "records", item_tag: str = "record") -> None:
        self._handler = XmlHandler(filepath, root_tag, item_tag)

    def read(self) -> list[dict]:
        return self._handler.fetch_all()

    def insert(self, record: dict) -> None:
        self._handler.add_record(record)

    def remove(self, key: str, value: Any) -> bool:
        return self._handler.remove_where(key, value) > 0
