from lxml import etree
import os

def load_xml(xml_filename):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    xml_path = os.path.join(script_dir, "..", "data", xml_filename)

    if not os.path.exists(xml_path):
        print(f"❌ XML não encontrado: {xml_path}")
        return None

    return etree.parse(xml_path)


def listar_colunas(xml_tree):
    print("\nA listar todas as colunas (tags dentro de <Record>):")

    nodes = xml_tree.xpath("/Data/Record/*")

    colunas = sorted(set([node.tag for node in nodes]))

    for c in colunas:
        print(f" - {c}")

    return colunas



def contar_registos(xml_tree):
    print("\nA contar quantos registos existem no XML:")

    total = xml_tree.xpath("count(/Data/Record)")
    print(f"Total de registos: {int(total)}")

    return int(total)


if __name__ == "__main__":
    xml_name = "output.xml"
    xml_tree = load_xml(xml_name)

    if xml_tree is not None:
        listar_colunas(xml_tree)
        contar_registos(xml_tree)
