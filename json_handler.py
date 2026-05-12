import json
from pathlib import Path
from typing import Any


class JsonHandler:
    """Adaptee: manipula arquivos JSON diretamente."""

    def __init__(self, filepath: str) -> None:
        self._path = Path(filepath)
        if not self._path.exists():
            self._path.write_text("[]", encoding="utf-8")

    def load(self) -> list[dict]:
        return json.loads(self._path.read_text(encoding="utf-8"))

    def save(self, data: list[dict]) -> None:
        self._path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

    def append_record(self, record: dict) -> None:
        data = self.load()
        data.append(record)
        self.save(data)

    def delete_where(self, key: str, value: Any) -> int:
        data = self.load()
        filtered = [r for r in data if r.get(key) != value]
        removed = len(data) - len(filtered)
        self.save(filtered)
        return removed
