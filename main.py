from adapter import FileAdapter
from json_adapter import JsonFileAdapter
from xml_adapter import XmlFileAdapter


def demo(label: str, adapter: FileAdapter) -> None:
    print(f"\n{'=' * 40}")
    print(f" {label}")
    print("=" * 40)

    # Inserir
    adapter.insert({"id": "1", "nome": "Alice", "idade": "30"})
    adapter.insert({"id": "2", "nome": "Bob", "idade": "25"})
    adapter.insert({"id": "3", "nome": "Carol", "idade": "28"})
    print("Inseridos: Alice, Bob, Carol")

    # Ler
    records = adapter.read()
    print(f"Leitura ({len(records)} registros):")
    for r in records:
        print(f"  {r}")

    # Remover
    removed = adapter.remove("nome", "Bob")
    print(f"Removido 'Bob': {removed}")

    # Ler novamente
    records = adapter.read()
    print(f"Após remoção ({len(records)} registros):")
    for r in records:
        print(f"  {r}")


if __name__ == "__main__":
    demo("JSON Adapter", JsonFileAdapter("data.json"))
    demo("XML Adapter", XmlFileAdapter("data.xml"))
