from abc import ABC, abstractmethod
from typing import Any


class FileAdapter(ABC):
    """Interface comum (Target) para operações em arquivos."""

    @abstractmethod
    def read(self) -> list[dict]:
        """Retorna todos os registros do arquivo."""

    @abstractmethod
    def insert(self, record: dict) -> None:
        """Insere um novo registro no arquivo."""

    @abstractmethod
    def remove(self, key: str, value: Any) -> bool:
        """Remove registros onde record[key] == value. Retorna True se algo foi removido."""
