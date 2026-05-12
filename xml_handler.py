import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any


class XmlHandler:
    """Adaptee: manipula arquivos XML diretamente."""

    def __init__(self, filepath: str, root_tag: str = "records", item_tag: str = "record") -> None:
        self._path = Path(filepath)
        self._root_tag = root_tag
        self._item_tag = item_tag
        if not self._path.exists():
            root = ET.Element(root_tag)
            ET.ElementTree(root).write(self._path, encoding="unicode", xml_declaration=True)

    def _parse(self) -> ET.Element:
        return ET.parse(self._path).getroot()

    def _write(self, root: ET.Element) -> None:
        tree = ET.ElementTree(root)
        ET.indent(tree, space="  ")
        tree.write(self._path, encoding="unicode", xml_declaration=True)

    def fetch_all(self) -> list[dict]:
        root = self._parse()
        return [
            {child.tag: child.text for child in item}
            for item in root.findall(self._item_tag)
        ]

    def add_record(self, record: dict) -> None:
        root = self._parse()
        item = ET.SubElement(root, self._item_tag)
        for key, value in record.items():
            field = ET.SubElement(item, key)
            field.text = str(value)
        self._write(root)

    def remove_where(self, key: str, value: Any) -> int:
        root = self._parse()
        targets = [
            item for item in root.findall(self._item_tag)
            if item.findtext(key) == str(value)
        ]
        for item in targets:
            root.remove(item)
        if targets:
            self._write(root)
        return len(targets)
