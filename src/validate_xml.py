from lxml import etree
import os

def validar_xml(xml_file, xsd_file):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    xml_path = os.path.join(script_dir, "..", "data", xml_file)
    xsd_path = os.path.join(script_dir, "..", "schemas", xsd_file)

    print(f"Procurando XML em: {os.path.abspath(xml_path)}")
    print(f"Procurando XSD em: {os.path.abspath(xsd_path)}")

    if not os.path.exists(xml_path):
        print(f"❌ Erro: O ficheiro XML não foi encontrado.")
        return False
    if not os.path.exists(xsd_path):
        print(f"❌ Erro: O ficheiro XSD não foi encontrado.")
        return False

    try:
        print("A carregar ficheiros...")
        xsd_doc = etree.parse(xsd_path)
        xml_schema = etree.XMLSchema(xsd_doc)
        xml_doc = etree.parse(xml_path)

        print("A validar...")
        is_valid = xml_schema.validate(xml_doc)

        if is_valid:
            print("\n✅ SUCESSO: O XML é válido e cumpre o Schema!")
            return True
        else:
            print("\n❌ ERRO: O XML não é válido.")
            print("Detalhes dos erros:")
            for error in xml_schema.error_log:
                print(f"  - Linha {error.line}: {error.message}")
            return False

    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return False

if __name__ == "__main__":
    # Apenas o nome dos ficheiros (o caminho é resolvido na função acima)
    arquivo_xml = "fraud_detection.xml"
    arquivo_xsd = "fraude.xsd"

    validar_xml(arquivo_xml, arquivo_xsd)